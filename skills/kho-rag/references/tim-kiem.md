# Tìm kiếm: chỉ mục, tìm lai, rerank, đổi model

Đọc khi viết hoặc chỉnh phần tìm. Kiểm phiên bản đang cài trước khi dùng tham số: số phiên bản dưới đây theo tài liệu đọc cuối tháng 12/2026.

## Chọn kho

Đã có PostgreSQL và dưới vài triệu đoạn: pgvector. Lọc phức tạp, nhiều khách, vượt quá RAM một máy: Qdrant hoặc Milvus. Dưới 20 nghìn đoạn: vét cạn cũng đủ nhanh, chưa cần chỉ mục.

## pgvector (từ 0.8.0)

```sql
CREATE EXTENSION IF NOT EXISTS vector;
CREATE TABLE doan (
  id         bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tai_lieu   text NOT NULL,
  noi_dung   text NOT NULL,
  khach_id   bigint NOT NULL,
  embedding  halfvec(1536) NOT NULL
);
-- nạp dữ liệu xong mới dựng chỉ mục
CREATE INDEX CONCURRENTLY ON doan USING hnsw (embedding halfvec_cosine_ops);
CREATE INDEX CONCURRENTLY ON doan (khach_id);
```

```sql
BEGIN;
SET LOCAL hnsw.ef_search = 100;                 -- mặc định 40, phải >= LIMIT
SET LOCAL hnsw.iterative_scan = strict_order;   -- trước 1.0 mặc định tắt, có WHERE thì cần dòng này
SELECT id, noi_dung FROM doan
WHERE khach_id = $2
ORDER BY embedding <=> $1::halfvec(1536) LIMIT 50;
COMMIT;
```

- `halfvec` giảm nửa dung lượng, mất rất ít recall. Chỉ mục HNSW giới hạn 2.000 chiều với `vector`, 4.000 với `halfvec`.
- Từ 1.0.0 (12/2026) quét lặp bật sẵn ở `strict_order` và cần PostgreSQL 15 trở lên. `relaxed_order` cho recall cao hơn nhưng thứ tự có thể lệch: bọc trong CTE `MATERIALIZED` rồi `ORDER BY khoang_cach + 0` trước khi gộp RRF; thiếu `+ 0` thì PostgreSQL 17 trở lên bỏ qua lần sắp này. Bật rồi vẫn thiếu dòng: tăng `hnsw.max_scan_tuples` (mặc định 20.000), không đỡ thì tăng `hnsw.scan_mem_multiplier` (mặc định 1).
- Câu lọc theo khoảng cách (`WHERE embedding <=> … < x`) có thể chậm đi khi lên 1.0: đưa điều kiện đó ra ngoài CTE `MATERIALIZED`.
- Toán tử phải khớp chỉ mục: `halfvec_cosine_ops` đi với `<=>`. Lệch thì không dùng chỉ mục, chỉ chậm chứ không báo lỗi. Xem bằng `EXPLAIN (ANALYZE, BUFFERS)`.
- Bộ lọc giữ lại rất ít dòng (dưới khoảng 10 nghìn): để B-tree lọc trước. Cột ít giá trị: chỉ mục HNSW riêng từng giá trị (`WHERE loai = 'x'`). Nhiều giá trị, dữ liệu lớn: phân vùng.
- So với vét cạn: `SET LOCAL enable_indexscan = off;` rồi chạy cùng câu.
- Chậm mà CPU rảnh: chỉ mục không còn nằm trọn trong RAM.
- Không để embedding `NULL` hoặc vector toàn 0.

## Qdrant

- Trường nào lọc thì tạo chỉ mục payload **trước khi** nạp. Thiếu nó, HNSW không đi qua được các điểm bị lọc.
- So `exact=true` với tìm thường. Kém thì tăng `hnsw_ef` tới khi recall ngừng tăng, rồi mới dựng lại. Trước 1.21: tăng `ef_construct` (200) rồi `m` (32). Từ 1.21: đặt `indexing_effort: high` rồi `m`, vì mảnh từ 30.000 điểm dựng bằng PiPNN bỏ qua `ef_construct` (trừ khi đặt `indexing_algorithm: hnsw`).
- Nén nhị phân phải kèm chấm lại (`rescore`) và lấy dư 2–4 lần; bỏ bước chấm lại thì chất lượng rơi mạnh.
- Chỉ mục văn bản không bật `scoring` chỉ để lọc, không xếp hạng. BM25 trên chỉ mục văn bản cần bản 1.20 trở lên.

## Tìm lai

Dùng khi câu hỏi trộn ý với mã số, tên riêng, số điều khoản. Chỉ có mã lỗi hoặc số văn bản thì tìm từ khóa là đủ.

1. Mỗi bên lấy 100 ứng viên. Bước sau không thể cứu đoạn chưa từng lọt vào.
2. Gộp theo thứ hạng, không cần thư viện:

   ```python
   def rrf(danh_sach, k=60):
       diem = {}
       for ds in danh_sach:
           for hang, ma in enumerate(ds, 1):
               diem[ma] = diem.get(ma, 0) + 1 / (k + hang)
       return sorted(diem, key=diem.get, reverse=True)
   ```

   `k` nhỏ thì ưu tiên đầu bảng hơn (Qdrant mặc định 2, nhiều nơi dùng 60). Thứ tự chỉnh: gộp có hơn từng bên không → chọn `k` → sau cùng mới tới trọng số, tất cả theo bộ câu.
3. Rerank 50–100 đoạn còn 5–10. Trước khi thêm, tính thử: nếu xếp hoàn hảo thì điểm tăng bao nhiêu. Khoảng đó nhỏ thì quay lại sửa bước lấy ứng viên.
4. Kết quả trùng lặp: gộp theo tài liệu, hoặc MMR bắt đầu ở mức đa dạng 0,5.

### Tiếng Việt

- PostgreSQL không có cấu hình tiếng Việt. Dùng `to_tsvector('simple', …)` và một cột bỏ dấu để bắt câu gõ không dấu; chữ `đ` phải đổi riêng vì tách dấu Unicode không đổi nó.
- `ts_rank` của PostgreSQL không dùng độ hiếm của từ trên toàn kho nên **không phải BM25**; lấy nó làm mốc BM25 thì mốc có thể yếu, làm vector trông tốt hơn thật. Cần BM25 thì cài tiện ích `pg_textsearch` (PostgreSQL 17 trở lên, phải khai `shared_preload_libraries`): `CREATE INDEX doan_bm25 ON doan USING bm25 (noi_dung) WITH (text_config = 'simple')`, sắp bằng `ORDER BY noi_dung <@> to_bm25query($1, 'doan_bm25') LIMIT 100` (điểm âm, càng thấp càng khớp). Câu hỏi truyền bằng tham số thì phải nêu tên chỉ mục như vậy. Không cài được thì gọi đúng tên mốc là `ts_rank`.
- Chuẩn hóa NFC cả tài liệu lẫn câu hỏi. PDF hay trả về dạng tổ hợp.
- "hợp đồng", "bảo hiểm" là từ ghép hai âm tiết: tách từ rồi nối bằng `_`, hoặc lập chỉ mục cặp âm tiết liền nhau. Đo cả hai cách, đừng giả định cách nào hơn.

## Model nhúng

- Đọc hướng dẫn model: nhiều model cần tiền tố khác nhau cho câu hỏi và cho đoạn. Quên tiền tố là lỗi im lặng.
- Thử 3 model trên bộ câu của mình. Bảng xếp hạng tiếng Anh không nói gì về văn bản tiếng Việt.
- Tinh chỉnh model là bước cuối, sau khi đã đổi model và chỉnh cách tìm.

### Đổi model khi đang chạy

1. Thêm cột hoặc bộ sưu tập mới; đọc vẫn dùng cũ.
2. Ghi đồng thời vào cả hai **trước khi** nhúng bù.
3. Nhúng bù. Tài liệu vừa sửa hoặc xóa phải thắng bản nhúng bù cũ; nếu không, tài liệu đã xóa sẽ sống lại.
4. Đếm đủ số đoạn, chấm bộ câu trên bản mới.
5. Đổi model của câu hỏi và chỗ đọc **cùng một lúc**. Giữ bản cũ và ghi đồng thời qua thời gian theo dõi rồi mới gỡ.
