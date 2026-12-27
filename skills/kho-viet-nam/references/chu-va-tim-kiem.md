# Chữ và tìm kiếm

Đọc khi so khớp, tìm, lọc trùng, sắp xếp dữ liệu tiếng Việt.

## Ba lớp, đừng trộn

| Lớp | Dùng để | Làm gì |
|---|---|---|
| Lưu | Giữ đúng điều người dùng nhập | NFC, gộp khoảng trắng (ô nhiều dòng thì giữ xuống dòng: `nhieu_dong=True`); chứng từ thì giữ thêm bản gốc |
| Khóa so khớp | Lọc trùng, tìm chính xác | Hoa thường như nhau, dấu thanh dời về cuối tiếng: "hoà" = "hòa" ≠ "hoá" |
| Khóa không dấu | Tìm khi gõ không dấu | Tách NFD, xóa dấu, đổi riêng đ → d và chữ nhìn giống đ (Ð U+00D0, Ɖ U+0189) |

Không dùng NFKC cho dữ liệu lưu: nó đổi cả ký hiệu ("½", "①", chữ toàn khổ) chứ không chỉ dấu.

Lọc trùng khách hàng thì **đừng** dùng khóa không dấu làm kết luận: "Nguyễn Thị Hoa" và "Nguyễn Thị Hòa" là hai người. Nó chỉ gợi ý cặp cần xem.

## Xếp hạng

1. Đúng dấu.
2. Truy vấn gõ không dấu, văn bản có dấu.
3. Truy vấn có dấu nhưng văn bản lệch dấu: vẫn hiện, xếp cuối.

Gõ "dang" ra cả "Đặng" và "Đằng"; gõ "Đặng" thì "Đặng" đứng trước. Hàm `xep` làm đúng ba bậc này cho danh sách nhỏ, và là bộ đối chiếu khi chuyển sang CSDL.

## PostgreSQL

- Hai cột phụ sinh từ một hàm: `ten_khoa` và `ten_khong_dau`; chỉ mục ba-gram (`pg_trgm`) trên cột không dấu.
- `unaccent` xử lý được đ hay không tùy tệp luật đang cài. Chạy `SELECT unaccent('Đặng đứng')` trên **chính máy chủ đó** trước khi tin. Khóa tính ở ứng dụng phải ra đúng như vậy cho cả "Ð" (U+00D0).
- `unaccent()` không được khai là `IMMUTABLE`, nên không dùng thẳng trong chỉ mục hay cột sinh. Tính khóa ở ứng dụng thì dễ kiểm và giống nhau ở mọi nơi.
- Sắp xếp: dùng collation ICU `vi-x-icu`, không dùng `C`. Kiểm bằng a, ă, â, b, d, đ, e, ê. Đổi collation thì phải dựng lại chỉ mục.

## Máy tìm kiếm và vector

- Tách từ giúp cụm "học sinh" không khớp rời "học" và "sinh". Cùng một bộ tách cho lúc lập chỉ mục và lúc tìm.
- Tìm theo nghĩa không cứu được mã hàng, số hiệu văn bản, tên riêng. Giữ tìm theo chữ bên cạnh.
- Người dùng gõ không dấu rất nhiều. Đưa ít nhất một phần ba bộ thử là truy vấn không dấu (tỷ lệ đề xuất, thay bằng tỷ lệ thật trong nhật ký).

## Tệp và mã hóa

- Tên tệp từ macOS có thể ở dạng tách dấu. Chuẩn hóa trước khi so hoặc ghép đường dẫn.
- CSV cho Excel trên Windows: ghi UTF-8 **có BOM**, nếu không dấu dễ vỡ khi bấm đúp.
- Chữ kiểu "NguyÔn" hay "Tiáº¿ng" là sai bảng mã. "NguyÔn" thường là TCVN3, phải chuyển bằng bảng; "Ã¡" là UTF-8 bị đọc thành Latin-1. Sửa ở khâu đọc, đừng thay từng ký tự.
- Cắt chuỗi theo byte có thể cắt giữa một chữ. Đếm theo ký tự hiển thị nếu người dùng thấy giới hạn.
- SMS có dấu dùng bảng mã 16 bit nên mỗi tin chứa ít chữ hơn hẳn, tốn nhiều tin hơn. Tính tiền trước khi bật dấu.

## Chuyển dữ liệu cũ

Đếm trước: bao nhiêu dòng khác bản chuẩn hóa, bao nhiêu cặp đụng nhau ở ràng buộc duy nhất. Xem 20 dòng. Ghi theo lô, giữ cột cũ cho tới khi kiểm xong. Cặp đụng nhau thì người xem, không tự gộp.
