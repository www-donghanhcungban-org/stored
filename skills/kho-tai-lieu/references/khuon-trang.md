# Khuôn từng loại trang

Đọc đúng mục đang cần. Dự án đã có quy ước (thư mục, tên tệp, cách đánh số) thì theo quy ước đó.

## README

1. Một câu: làm gì, cho ai. Ảnh hoặc kết quả mẫu.
2. Chạy thử: khối lệnh chép được, phiên bản cần có, kết quả sẽ thấy.
3. Khi nào dùng, khi nào **không**, giới hạn đã biết.
4. Khi hỏng: hai, ba lỗi hay gặp ở bước chạy thử, báo lỗi nguyên văn → làm gì.
5. Đi tiếp: liên kết tới hướng dẫn, tra cứu, góp ý.
6. Giấy phép. Không có tệp giấy phép nghĩa là người khác không được phép dùng lại.

Huy hiệu tối đa ba, đặt sau câu đầu.

## Hướng dẫn làm một việc

Tên trang là việc người ta gõ tìm: "Chuyển khóa API sang khóa mới". Giả định người đọc có nghề.

```text
Kết quả: sau trang này, …
Cần có: quyền …, phiên bản …
1. (điều kiện, nếu có) rồi mệnh lệnh. Một câu một lệnh.
   Sẽ thấy: …
Hoàn tác: …
Khi hỏng: <báo lỗi nguyên văn> → nguyên nhân → làm gì
```

Câu mệnh lệnh dưới khoảng 20 từ, câu thường dưới khoảng 25 từ (pstack). Có ba cách làm thì viết cách nên dùng.

## Bài học cho người mới

Một con đường duy nhất, không rẽ nhánh. Mỗi bước có kết quả nhìn thấy. Giải thích một mệnh đề rồi liên kết đi chỗ khác. Kết thúc bằng "bạn vừa làm được gì" và việc kế tiếp.

## Tra cứu

Mỗi mục cùng một cấu trúc: chữ ký, tham số (kiểu, mặc định, giới hạn), trả về, lỗi, một ví dụ. Khô và đủ. "Chuỗi tối đa 256 ký tự, khớp `^[a-z-]+$`" mới là câu tra cứu; "tên của mục" thì không.

Kiểm phủ hai chiều: mọi thứ công khai có mục, và mọi mục còn tồn tại trong mã.

## Giải thích

Một chủ đề có ranh giới: lịch sử, ràng buộc, phương án đã bỏ. Đây là chỗ duy nhất được nêu quan điểm.

## Ghi quyết định (ADR)

Tìm quy ước sẵn có trước (`docs/adr`, `.adr-dir`), đánh số tiếp, giữ bộ tiêu đề của dự án. Mới hoàn toàn thì: trạng thái, ngày, bối cảnh, quyết định, phương án đã xét kèm lý do bỏ, hệ quả **cả xấu**, điều kiện xét lại. Đổi ý thì viết bản mới thay thế, bản cũ chỉ đổi dòng trạng thái.

## Nhật ký thay đổi

Viết từ phía người dùng. Thay đổi phá vỡ lên đầu kèm việc phải làm. Nhóm: thêm, đổi, sắp bỏ, đã bỏ, sửa, bảo mật. Không dán lịch sử commit.

## Mô tả PR

Người duyệt đọc trong một phút: vì sao, đổi gì người dùng thấy, đã kiểm thế nào, chỗ cần nhìn kỹ. Nhật ký chạy và bảng số để ở liên kết.

## Đề xuất, đặc tả

Trước khi viết: ai duyệt, muốn họ quyết gì, có mẫu nào không. Xin bối cảnh thô (không cần sắp xếp), rồi hỏi 5–10 câu vào chỗ trống. Viết phần khó nhất trước, phần tóm tắt sau cùng. Đề nghị và con số quyết định nằm trong nửa trang đầu.

## Cho agent đọc

- Chỉ ghi điều không thấy được khi mở repo: quy ước ngầm, lý do, lệnh hay sai. Thứ đã có trong `package.json` hay `--help` thì để nguyên ở đó.
- Nói việc cần làm; lệnh cấm chỉ dành cho lan can cứng và kèm việc thay thế.
- Mỗi bước có điều kiện xong kiểm được và vét cạn: "mọi model đã sửa đều có migration" tốt hơn "cập nhật migration".
- Phần chỉ một nhánh cần thì đẩy sang tệp riêng, và câu dẫn phải nói **khi nào** mở tệp đó.
- Thử xóa từng câu: hành vi không đổi thì xóa thật.
- Điều bắt buộc phải thành hook hoặc CI, đừng để ở văn bản.
