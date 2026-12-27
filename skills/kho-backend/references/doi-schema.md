# Đổi schema khi đang phục vụ

Đọc trước khi viết migration cho bảng đã có dữ liệu. Phần PostgreSQL đánh dấu (đã thử) là đã chạy lại trên bản 16.

## PostgreSQL: lệnh nào nhanh, lệnh nào nguy hiểm

| Việc | Khóa | Cách an toàn |
|---|---|---|
| `ADD COLUMN`, có `DEFAULT` cố định | Chặn hết, rất ngắn | Chạy thẳng. `DEFAULT now()` cũng **không** ghi lại bảng (đã thử); vài tài liệu nói ngược lại |
| `ADD COLUMN` với `gen_random_uuid()`, `clock_timestamp()`, `serial` | Chặn hết suốt lúc ghi lại bảng | Thêm cột trống → chép theo lô → `SET DEFAULT` → `NOT NULL` |
| Đổi kiểu | Thường ghi lại bảng | Nới `varchar`, đổi sang `text`, tăng số chữ số `numeric` cùng phần lẻ: chỉ sửa danh mục. `timestamp` sang `timestamptz`: chỉ khi phiên đặt `timezone = 'UTC'` (đã thử). Còn lại dùng cột mới |
| Khóa ngoại, `CHECK` | Quét cả bảng khi giữ khóa | `NOT VALID`, rồi `VALIDATE CONSTRAINT` ở giao dịch khác |
| `UNIQUE`, khóa chính | Dựng chỉ mục khi giữ khóa | `CREATE UNIQUE INDEX CONCURRENTLY` → `ADD CONSTRAINT … UNIQUE USING INDEX …` |
| `SET NOT NULL` | Quét cả bảng | `CHECK (cot IS NOT NULL) NOT VALID` → `VALIDATE` → `SET NOT NULL` → bỏ `CHECK` (từ bản 12) |
| `CREATE INDEX` | Chặn ghi | `CONCURRENTLY`, ngoài giao dịch |
| Đổi tên cột, bảng | Rất ngắn | Vẫn hỏng bản mã cũ. Thêm cái mới, ghi cả hai |
| `VACUUM FULL`, `CLUSTER` | Chặn hết, lâu | `pg_repack` hoặc `pg_squeeze` |

Bản 18 cho `NOT NULL` ở dạng chưa kiểm, nhưng cú pháp trong một nguồn đã đọc báo lỗi trên bản 16. Cách dùng `CHECK` ở trên chạy từ 12 trở đi, nên lấy làm mặc định.

## Thời hạn chờ khóa

```sql
SET lock_timeout = '3s';
SET statement_timeout = '30s';   -- bỏ dòng này khi dựng CONCURRENTLY hoặc VALIDATE
ALTER TABLE don_hang ADD COLUMN ma_van_don text;
```

- Tải thường: 3–5 giây, thử lại vài lần. Tải cao: 50–100 mili giây, thử lại nhiều lần (pg-aiguide). Thử lại ở **ứng dụng**, mỗi lần một giao dịch; vòng lặp bắt lỗi trong PL/pgSQL tạo giao dịch con, có thể làm bản sao trễ.
- Nhiều lệnh trong một giao dịch thì khóa của lệnh đầu giữ tới `COMMIT`. Lệnh trên bảng nóng: mỗi lệnh một giao dịch.
- Chạy DDL qua kết nối thẳng tới CSDL, không qua PgBouncer kiểu transaction.
- `VALIDATE` đứng im: xem có autovacuum chống tràn mã giao dịch trên bảng đó không. Chờ nó xong, đừng hủy.

## Sau khi dựng chỉ mục

```sql
SELECT indexrelid::regclass FROM pg_index WHERE NOT indisvalid;
```

Còn dòng nào là lần dựng đã hỏng: chỉ mục vẫn tốn công ghi mà không ai đọc. `DROP INDEX CONCURRENTLY` rồi dựng lại; chạy lại lệnh cũ có `IF NOT EXISTS` sẽ chỉ bỏ qua (đã thử).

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

Chỉ dùng cho SQL của PostgreSQL. Công cụ sinh migration từ mô hình (ORM) thì xuất ra SQL trước rồi soi bản SQL. "Không thấy mẫu nguy hiểm" không thay cho chạy thử trên bản sao cỡ thật, có tải ghi song song.
