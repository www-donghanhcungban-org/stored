# Truy vấn chậm, khóa, kết nối

## Tìm đúng thứ cần sửa

Xếp theo **tổng** thời gian, không theo câu chậm nhất: câu 5 mili giây chạy một triệu lần thường nặng hơn câu 5 giây chạy mười lần.

```sql
SELECT calls, round(total_exec_time) AS tong_ms, round(mean_exec_time::numeric, 2) AS tb_ms, rows, query
FROM pg_stat_statements ORDER BY total_exec_time DESC LIMIT 20;
```

| Dấu hiệu | Thường là |
|---|---|
| Rất nhiều lần gọi, mỗi lần nhanh, ít dòng | N+1 từ ứng dụng. Thêm index không giúp; gộp truy vấn |
| Ít lần gọi, đọc nhiều khối, trả ít dòng | Quét cả bảng, thiếu index |
| Ghi chậm, nhiều lần hủy giao dịch, deadlock | Tranh khóa, giao dịch dài |
| Mọi thứ cùng chậm | Hết kết nối, đĩa đầy, giao dịch bỏ quên giữ cả hệ thống |

`EXPLAIN (ANALYZE, BUFFERS)` chạy thật câu lệnh: với lệnh ghi phải bọc `BEGIN … ROLLBACK`. Đọc theo thứ tự: số dòng đoán lệch số dòng thật hơn 10 lần (chạy `ANALYZE`) → `Rows Removed by Filter` lớn → `loops` lớn → `external merge` (thiếu `work_mem`).

N+1 hay ẩn trong bộ xuất dữ liệu: `SerializerMethodField` của DRF, thuộc tính của mô hình có truy vấn bên trong, vòng lặp ở mẫu giao diện. Viết test khóa số truy vấn cho đường nóng, ví dụ `assertNumQueries` với 1 rồi với 20 bản ghi, hai số phải bằng nhau.

## Index

- Cột so bằng trước, cột khoảng hoặc sắp xếp sau: `(khach_id, trang_thai, tao_luc DESC)`.
- PostgreSQL **không** tự tạo index cho khóa ngoại. Thiếu nó, xóa một dòng ở bảng cha quét cả bảng con. MySQL thì tự tạo.
- Hàng đợi, xóa mềm: index có điều kiện `WHERE trang_thai = 'cho'`. Khi `ON CONFLICT` dựa vào index loại này phải nhắc lại điều kiện: `ON CONFLICT (email) WHERE xoa_luc IS NULL DO NOTHING` (đã thử trên bản 16).
- `UNIQUE` cho nhiều `NULL` cùng tồn tại. Từ PostgreSQL 15 có `NULLS NOT DISTINCT`.
- Chống đặt trùng khoảng thời gian: `EXCLUDE USING gist (phong_id WITH =, khoang WITH &&)` với kiểu khoảng `[)`, cần `btree_gist`. Mã ứng dụng không tự làm đúng được việc này.
- Cột hay đổi (`trang_thai`, `sua_luc`) mà có index thì mất cập nhật tại chỗ (HOT), bảng phình.
- Index "không ai dùng": xem số liệu đã gom từ bao giờ, và có ai dùng ở **bản sao** không, vì bản sao đếm riêng. Người duyệt rồi mới bỏ.

## Tranh chấp

Chọn nấc thấp nhất đủ dùng:

1. Một câu có điều kiện, kiểm số dòng đổi: `UPDATE kho SET ton = ton - 2 WHERE id = 7 AND ton >= 2`.
2. Chèn trước, ràng buộc duy nhất quyết.
3. `SELECT … ORDER BY id FOR UPDATE` cho nhiều dòng. **Luôn cùng thứ tự**: khóa tài khoản gửi rồi tới tài khoản nhận là deadlock khi hai người chuyển cho nhau.
4. Cột phiên bản khi người sửa mở màn hình lâu.
5. `SERIALIZABLE`, chỉ khi ứng dụng chạy lại được **cả** giao dịch.

Chạy lại khi gặp: PostgreSQL `40001`, `40P01`; MySQL lỗi `1213`. Chạy lại từ đầu, kể cả phần đọc. Không có tác dụng ra ngoài nằm trong giao dịch.

Khóa theo tên (`pg_advisory_xact_lock`) hợp cho việc chỉ một nơi chạy; bản theo phiên không dùng được qua PgBouncer kiểu transaction.

## Kết nối

- Tổng kết nối = số máy × số tiến trình × cỡ bể. Đây là phép nhân hay bị quên khi tăng số bản ứng dụng, và khi triển khai thì bản cũ cùng bản mới sống song song.
- Bể mỗi CSDL bắt đầu khoảng `lõi × 2` rồi đo. Tăng `max_connections` thường chỉ làm chậm hơn. Mỗi nguồn cho một công thức khác nhau, nên chỉ dùng làm điểm xuất phát.
- `idle_in_transaction_session_timeout = '30s'` cho vai trò của ứng dụng: một giao dịch bỏ quên giữ khóa và chặn dọn rác của cả CSDL.
- Qua PgBouncer kiểu transaction thì mất: `SET` mức phiên, bảng tạm, `LISTEN`, khóa tên theo phiên, và câu chuẩn bị sẵn có tên ở cấu hình cũ. Xem bản PgBouncer và cách tắt ở trình điều khiển trước khi sửa mã.
- DDL, `pg_dump`, báo cáo dài: đi kết nối thẳng.
- Đọc ở bản sao ngay sau khi ghi sẽ thấy dữ liệu cũ. Đường đọc lại sau khi ghi thì về máy chính.

## Kiểu dữ liệu

Tiền `numeric` hoặc số nguyên; thời gian `timestamptz`; chuỗi `text` cộng `CHECK`; khóa `bigint GENERATED ALWAYS AS IDENTITY`. Mã lộ ra ngoài: thêm cột UUID riêng. PostgreSQL 18 có sẵn `uuidv7()`. Trạng thái hay đổi: `text` cộng `CHECK` hoặc bảng tra, không dùng `ENUM`. `CHECK (gia > 0)` cho qua `NULL`, phải kèm `NOT NULL`.

## MySQL khác ở đâu

- Mặc định `REPEATABLE READ` có khóa khoảng trống. `INSERT … ON DUPLICATE KEY UPDATE` song song trên các khóa gần nhau hay deadlock: chạy lại lỗi `1213`, hoặc cho **phiên đó** dùng `READ COMMITTED`.
- Trong một giao dịch, `SELECT` thường đọc ảnh chụp cũ còn `SELECT … FOR UPDATE` đọc bản mới nhất. Trộn hai loại cho kết quả lệch nhau.
- `utf8` là bản 3 byte; dùng `utf8mb4`. Đối chiếu mặc định `utf8mb4_0900_ai_ci` coi `má` và `ma` là **bằng nhau**: tên đăng nhập, mã, từ khóa tiếng Việt cần `_as_cs` hoặc `_bin`.
- So cột chuỗi với số (`WHERE dien_thoai = 912345678`) bỏ qua index. Truyền đúng kiểu.
- Khóa chính ngẫu nhiên làm vỡ trang dữ liệu. `BIGINT` tự tăng làm khóa chính, UUID để `BINARY(16)` ở cột duy nhất.
- `TIMESTAMP` hết hạn năm 2038; dùng `DATETIME` và luôn lưu UTC.
