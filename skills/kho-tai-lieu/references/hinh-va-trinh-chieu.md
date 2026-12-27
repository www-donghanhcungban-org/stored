# Sơ đồ, slide, PDF

## Có cần sơ đồ không

Hỏi: người đọc hiểu hơn so với một đoạn văn tốt không? Danh sách thì dùng gạch đầu dòng, so sánh thuộc tính thì dùng bảng, một ô thì viết một câu.

## Vẽ

1. Viết câu hỏi mà hình trả lời. Hai câu hỏi thì hai hình.
2. Chọn dạng theo điều thay đổi: ai gọi ai theo thời gian → tuần tự; vòng đời một vật, chờ, thử lại, hủy → trạng thái; rẽ nhánh quyết định → lưu đồ; bảng và khóa → ER; ranh giới, nơi chạy → kiến trúc.
3. Ngân sách mỗi hình: tối đa 9 ô, 12 mũi tên, 2 ô được nhấn màu (diagram-design). Vượt thì tách tổng quan và chi tiết.
4. Hai ô luôn đi cùng nhau thì gộp. Mũi tên ai cũng đoán ra thì bỏ.
5. Mũi tên có động từ. Đường liền và đường đứt phải có chú thích.
6. Tên ô trùng tên thật trong mã, để tìm được.
7. Mở ảnh đã xuất ra và nhìn: nhãn đè đường, mũi tên chui sau ô khác, chữ quá nhỏ trên điện thoại.

Mặc định là Mermaid vì nằm trong Markdown và so được khác biệt:

```mermaid
sequenceDiagram
    participant K as Khách
    participant A as API
    participant T as Cổng thanh toán
    K->>A: tạo đơn (khóa chống trùng)
    A->>T: yêu cầu thu tiền
    T-->>A: webhook, có thể tới hai lần
    A-->>K: trạng thái đơn
```

Trong lưu đồ Mermaid, nhãn có ngoặc (cả trên mũi tên) phải bọc nháy kép: `A["tạo (đơn)"]`; không dùng `end` viết thường làm tên ô. Trong sơ đồ tuần tự, ngoặc và hai chấm để trần được, nhưng dấu chấm phẩy làm lỗi kể cả khi có nháy: viết [`#59;`](https://mermaid.js.org/syntax/sequenceDiagram.html) hoặc đổi câu. Dựng thử hình trước khi giao. Bố cục phức tạp thì D2 hoặc SVG tự vẽ. Luôn có một câu mô tả hình cho người không thấy hình.

Dạy một luồng cho người mới: vẽ ba hình liên tiếp, mỗi hình thêm **một** phần, thay cho một hình đủ mọi thứ.

## Slide

1. Người nghe phải quyết gì sau buổi này; bao nhiêu phút; đọc hay nghe.
2. Viết 8–12 tiêu đề trước, mỗi tiêu đề là một kết luận trọn câu. Đọc riêng tiêu đề phải thành lập luận.
3. Mỗi trang một ý, bằng chứng ngay dưới. Hai ý thì tách.
4. Số nào cũng có nguồn và ngày. Số không có nguồn thì bỏ, đừng để AI điền.
5. Xuất ra ảnh từng trang và nhìn: tràn chữ, chữ dưới 18 pt, dấu tiếng Việt lỗi phông.
6. Phụ lục cho câu hỏi sâu.

Khoảng một phút mỗi trang là mốc đề xuất; tập thử có bấm giờ.

## PDF và tệp hàng loạt

- Tách dữ liệu khỏi mẫu. Thử ba bộ: ngắn nhất, dài nhất, rỗng.
- Nhúng phông đủ dấu. Chép chữ từ PDF ra và so: nhiều PDF nhìn đúng mà chép ra lỗi.
- Bảng dài: lặp hàng tiêu đề, không để hàng tổng rơi sang trang riêng.
- Đối soát số tệp vào và ra, và mở ngẫu nhiên vài tệp.
- Che thông tin thì xóa chữ bên dưới, xóa cả thông tin ẩn của tệp. Ảnh chữ ký không phải chữ ký số.
