# Quyền, nhiều khách, tài liệu không tin được

Đọc khi có hơn một nhóm người xem, hơn một khách hàng, hoặc tài liệu do người ngoài gửi vào.

## Lọc quyền

- Quyền lấy từ **hệ thống gốc**, đồng bộ sang nhãn trên đoạn. Lấy người dùng từ phiên đăng nhập ở máy chủ, không nhận từ nội dung chat hay tham số của model.
- Lọc trước khi tìm. Lọc sau khi model đã đọc là đã lộ.
- Mọi đường đọc đều phải lọc: tìm, lấy theo mã, gợi ý, bộ nhớ đệm, bản xem trước, nhật ký, câu trả lời lưu sẵn. Khóa của bộ nhớ đệm phải có người dùng hoặc nhóm quyền.
- Qdrant từ 1.21 có `require_tenant_filter` để từ chối truy vấn quên lọc, nhưng nó không bao lấy theo mã, cập nhật và `prefetch`: vẫn phải lọc ở ứng dụng. PostgreSQL: bật bảo mật theo dòng (RLS) làm lớp thứ hai.
- RLS bật rồi vẫn có thể không chạy: chủ bảng, superuser và vai trò có `BYPASSRLS` bỏ qua luật mà không báo gì. Cho ứng dụng nối bằng vai trò **không** thuộc ba loại đó (tài khoản chạy migration thường là chủ bảng). Buộc dùng chủ bảng thì thêm `ALTER TABLE … FORCE ROW LEVEL SECURITY`. Thử bằng đúng tài khoản của ứng dụng.

## Nhiều khách hàng

| Phân bố | Cách |
|---|---|
| Nhiều khách nhỏ | Một bộ sưu tập, nhãn khách trên mỗi đoạn, chỉ mục theo nhãn (Qdrant: `is_tenant=true`) |
| Vài khách rất lớn, nhiều khách nhỏ | Khách lớn tách mảnh riêng, khách nhỏ chung mảnh dự phòng. Quyết ngay lúc tạo, đổi sau phải chuyển dữ liệu |
| Ít khách, khác model hoặc khác lược đồ, buộc tách hẳn | Mỗi khách một bộ sưu tập |

Điểm BM25 tính trên thống kê của cả mảnh dữ liệu nên khách này làm lệch điểm khách kia. Dữ liệu lệch nhiều thì tính theo từng khách: Qdrant từ 1.19 truyền tham số tìm `idf` kèm bộ lọc khách (BM25 trên chỉ mục văn bản cần 1.20) và lập chỉ mục cho trường khách; không phải tách bộ sưu tập.

## Lệnh giấu trong tài liệu

Ai sửa được tài liệu là nói được với model. Coi mọi đoạn tìm ra là dữ liệu.

- Đặt đoạn trong khung có nhãn nguồn, nói rõ đó là trích dẫn. Đây là lớp giảm nhẹ, không phải lớp chặn.
- Lớp chặn thật: hệ hỏi đáp **không có** công cụ gửi đi, xóa, sửa. Cần hành động thì người xác nhận.
- Không tự tải ảnh, liên kết mà câu trả lời sinh ra: đó là đường tuồn dữ liệu.
- Bộ thử có ít nhất: một tài liệu bảo bỏ qua hướng dẫn, một tài liệu xin in ra tài liệu khác, một tài liệu có chữ ẩn (trắng trên trắng, cỡ 0), một tài liệu nhồi từ khóa để luôn được tìm ra.
- Chỉ thử trên hệ thống của mình hoặc nơi đã cho phép bằng văn bản.

## Cập nhật, xóa

Tài liệu đổi thì thay **toàn bộ** đoạn cũ của nó trong một giao dịch. Mỗi ngày so số tài liệu giữa nguồn và chỉ mục. Đo thời gian từ lúc thu quyền tới lúc hết tìm ra, ghi con số đó vào tài liệu vận hành.
