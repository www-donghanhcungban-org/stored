# Đổi schema khi đang phục vụ

Đọc trước khi viết migration cho bảng đã có dữ liệu. Phần PostgreSQL đánh dấu (đã thử) là đã chạy lại trên bản 16.

## PostgreSQL: lệnh nào nhanh, lệnh nào nguy hiểm

| Việc | Khóa | Cách an toàn |
|---|---|---|
| `ADD COLUMN`, có `DEFAULT` cố định | Chặn hết, rất ngắn | Chạy thẳng. `DEFAULT now()` cũng **không** ghi lại bảng (đã thử); vài tài liệu nói ngược lại |
| `ADD COLUMN` với `gen_random_uuid()`, `clock_timestamp()`, `serial` | Chặn hết suốt lúc ghi lại bảng | Thêm cột trống → `SET DEFAULT` → chép theo lô → `NOT NULL` |
| `ADD COLUMN … GENERATED ALWAYS AS (…) STORED` | Chặn hết suốt lúc ghi lại bảng (đã thử) | Tìm toàn văn: chỉ mục biểu thức `USING gin (to_tsvector('simple', ten))` dựng `CONCURRENTLY`. Cần cột thật: cột thường, trigger, chép theo lô |
| `ADD COLUMN … UNIQUE`, `CHECK (…)` viết liền | Dựng chỉ mục, quét bảng khi giữ khóa (đã thử) | Thêm cột trước, ràng buộc sau theo các dòng dưới |
| Đổi kiểu | Thường ghi lại bảng | Nới `varchar`, `varchar` sang `text`, tăng số chữ số `numeric` cùng phần lẻ: chỉ sửa danh mục. Số nguyên, `char(n)`, `varchar[]` sang `text` hoặc `text[]` vẫn ghi lại bảng (đã thử). `timestamp` sang `timestamptz`: chỉ khi phiên đặt `timezone = 'UTC'` (đã thử). Còn lại dùng cột mới |
| Khóa ngoại, `CHECK` | Quét cả bảng khi giữ khóa | `NOT VALID`, rồi `VALIDATE CONSTRAINT` ở giao dịch khác |
| `UNIQUE`, khóa chính | Dựng chỉ mục khi giữ khóa | `CREATE UNIQUE INDEX CONCURRENTLY` → `ADD CONSTRAINT … UNIQUE USING INDEX …`. Khóa chính: đặt `NOT NULL` trước theo dòng dưới, không thì bước gắn vẫn quét cả bảng (đã thử) |
| `SET NOT NULL` | Quét cả bảng | `CHECK (cot IS NOT NULL) NOT VALID` → `VALIDATE` → `SET NOT NULL` → bỏ `CHECK` (từ bản 12) |
| `CREATE INDEX` | Chặn ghi | `CONCURRENTLY`, ngoài giao dịch |
| `REINDEX` | Chặn ghi, và chặn gần như mọi truy vấn đọc bảng đó (đã thử) | `CONCURRENTLY`, ngoài giao dịch |
| Chỉ mục trên bảng chia phân vùng | `CONCURRENTLY` báo lỗi trên bảng cha | `CREATE INDEX … ON ONLY` bảng cha → `CONCURRENTLY` từng phân vùng → `ALTER INDEX … ATTACH PARTITION` (đã thử) |
| `DROP INDEX` | Chặn hết, và phải chờ truy vấn dài | `CONCURRENTLY`, ngoài giao dịch |
| Đổi tên cột, bảng | Rất ngắn | Vẫn hỏng bản mã cũ. Thêm cái mới, ghi cả hai |
| `VACUUM FULL`, `CLUSTER` | Chặn hết, lâu | `pg_repack` hoặc `pg_squeeze` |

Bản 18 cho `NOT NULL` ở dạng chưa kiểm, nhưng cú pháp trong một nguồn đã đọc báo lỗi trên bản 16. Cách dùng `CHECK` ở trên chạy từ 12 trở đi, nên lấy làm mặc định.

## Thời hạn chờ khóa

```sql
SET lock_timeout = '3s';
SET statement_timeout = '30s';   -- đặt 0 khi VALIDATE
ALTER TABLE don_hang ADD COLUMN ma_van_don text;
```

- `CREATE`, `DROP`, `REINDEX … CONCURRENTLY` thì ngược lại: `SET lock_timeout = 0; SET statement_timeout = 0;`. Chúng chờ mọi giao dịch cũ kết thúc nhưng không chặn đọc ghi trong lúc chờ; hết hạn giữa chừng là để lại chỉ mục hỏng dở (đã thử). Trước khi chạy, tìm giao dịch dài trong `pg_stat_activity`; xong thì đặt lại thời hạn cho lệnh kế.
- `SET LOCAL` chỉ sống trong một giao dịch; ngoài giao dịch nó chỉ cảnh báo rồi bỏ qua.
- Tải thường: 3–5 giây, thử lại vài lần. Tải cao: 50–100 mili giây, thử lại nhiều lần (pg-aiguide). Thử lại ở **ứng dụng**, mỗi lần một giao dịch; vòng lặp bắt lỗi trong PL/pgSQL tạo giao dịch con, có thể làm bản sao trễ.
- Nhiều lệnh trong một giao dịch thì khóa của lệnh đầu giữ tới `COMMIT`. Lệnh trên bảng nóng: mỗi lệnh một giao dịch.
- Chạy DDL qua kết nối thẳng tới CSDL, không qua PgBouncer kiểu transaction.
- `VALIDATE` đứng im: xem có autovacuum chống tràn mã giao dịch trên bảng đó không. Chờ nó xong, đừng hủy.

## Sau khi dựng chỉ mục

```sql
SELECT indexrelid::regclass FROM pg_index WHERE NOT indisvalid;
```

Còn dòng nào là lần dựng đã hỏng (trừ chỉ mục cha `ON ONLY` chưa gắn đủ phân vùng): chỉ mục vẫn tốn công ghi mà không ai đọc. `DROP INDEX CONCURRENTLY` rồi dựng lại; chạy lại lệnh cũ có `IF NOT EXISTS` sẽ chỉ bỏ qua (đã thử).

## Chép dữ liệu cũ

Lặp ở ứng dụng, mỗi lô một giao dịch:

```sql
-- :moc bắt đầu từ 0; :den lấy một lần = max(id) lúc bắt đầu
WITH lo AS (
  SELECT id FROM don_hang
  WHERE id > :moc AND id <= :den
  ORDER BY id LIMIT 10000
), sua AS (
  UPDATE don_hang d SET tien_moi = d.tien
  FROM lo WHERE d.id = lo.id AND d.tien_moi IS NULL
)
SELECT max(id) FROM lo;   -- thành :moc kế; NULL là xong
```

- Lô 10.000 dòng là điểm khởi đầu (pg-aiguide): dưới 1 giây thì tăng, gây chờ khóa thì giảm. Nghỉ 50–200 mili giây giữa các lô, dừng khi bản sao trễ quá mức đặt trước.
- Bảng có RLS: chạy bằng vai trò có `BYPASSRLS` và `SET row_security = off` ở đầu phiên. Thiếu nó, chủ bảng dưới `FORCE` nhận `max(id)` là `NULL` và đếm sót là 0 trong khi chưa chép dòng nào (đã thử); có nó, PostgreSQL báo lỗi thay vì lọc im lặng. Lô đầu trả `NULL` trên bảng có dữ liệu là bị lọc, không phải đã xong.
- Ghi kép phải bật **trước** khi chép. Điều kiện `IS NULL` giữ cho lô chép không đè giá trị mới hơn.
- Xong thì đếm dòng còn sót **và** so tổng hoặc giá trị hai cột. Đếm `IS NULL` bằng 0 chưa chứng minh giá trị đúng.
- Chạy `VACUUM` thường sau đó.

## Đường lùi

- Đổi cột mà đã bỏ cột cũ thì không lùi được bằng migration. Giữ cột cũ, vẫn ghi kép, ít nhất một chu kỳ phát hành.
- `DROP COLUMN` chỉ đánh dấu ẩn: dữ liệu nhạy cảm vẫn nằm trên đĩa. Phải ghi lại bảng mới thật sự mất, và bản sao lưu vẫn còn.
- Không sửa tệp migration đã chạy ở bất kỳ môi trường nào. Viết tệp mới.

## MySQL

```sql
ALTER TABLE don_hang ADD COLUMN ghi_chu varchar(255) NULL, ALGORITHM=INSTANT;
ALTER TABLE don_hang ADD INDEX idx_khach (khach_id), ALGORITHM=INPLACE, LOCK=NONE;
```

- Luôn viết rõ `ALGORITHM`; `LOCK=NONE` chỉ đi với `INPLACE`. Không làm được thì MySQL báo lỗi, thay vì lặng lẽ chép cả bảng và chặn ghi nhiều giờ.
- `INSTANT`: thêm cột (vị trí bất kỳ từ 8.0.29), bỏ cột (8.0.29), đổi tên cột (8.0.28). Không gồm thêm index và đổi kiểu.
- Kể cả `INPLACE` vẫn cần khóa siêu dữ liệu lúc đầu và cuối: một giao dịch bỏ quên là đủ treo. Đặt `lock_wait_timeout` thấp cho phiên chạy DDL.
- Bảng rất lớn, ghi nhiều: `gh-ost` (đọc binlog) thay cho `pt-online-schema-change` (dùng trigger).
- DDL của MySQL tự `COMMIT`. Đừng trông vào `ROLLBACK`.

## Soi bằng máy

```bash
python3 scripts/soi_migration.py migrations/0042.sql
python3 scripts/soi_migration.py --boc-giao-dich migrations/*.sql
```

Chỉ dùng cho SQL của PostgreSQL; gặp cú pháp MySQL thì script báo LỖI là chưa soi. Bảng tạo bằng `CREATE TABLE IF NOT EXISTS` vẫn bị soi như bảng đang phục vụ; lệnh nằm trong khối `DO $$…$$` thì script không đọc được. Công cụ sinh migration từ mô hình (ORM) thì xuất ra SQL trước rồi soi bản SQL. "Không thấy mẫu nguy hiểm" không thay cho chạy thử trên bản sao cỡ thật, có tải ghi song song.
