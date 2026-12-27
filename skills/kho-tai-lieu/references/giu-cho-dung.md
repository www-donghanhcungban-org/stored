# Giữ tài liệu đúng với mã

Đọc khi có nhiều trang cũ, hoặc khi dựng kiểm tự động cho tài liệu.

## Tìm trang đã cũ

Trang viết đúng lúc trước vẫn đọc như đúng sau khi mã đã đổi. Dựa vào git, đừng dựa vào giọng văn.

Lập bảng ghép, mỗi dòng một tài liệu; nhiều đường dẫn mã thì cách nhau bằng dấu phẩy:

```text
docs/gioi-han-tan-suat.md <- src/rate-limiter.js
docs/dang-nhap.md <- src/auth/, src/session.js
```

```bash
python3 scripts/tai_lieu_cu.py bang.txt --repo .
```

Kết quả một trong ba: `cũ` (mã đổi sau tài liệu), `mới`, `không biết`. **Không biết không phải là mới**: xảy ra khi clone nông, đường dẫn trong bảng gõ sai hoặc không còn, hoặc hai nhánh rời nhau. Clone nông thì `git fetch --unshallow`, đường dẫn sai thì sửa bảng, rồi chạy lại. Mã thoát: 1 có trang cũ, 2 chạy sai; chỉ có `không biết` vẫn thoát 0, nên trong CI phải in danh sách ra.

`cũ` cũng chưa chắc sai: mã có thể chỉ đổi định dạng. **`mới` cũng chưa chắc đúng**: nó chỉ nói tài liệu được chạm sau hoặc cùng lúc với mã, kể cả khi chỉ sửa lỗi gõ (riêng commit chỉ đổi tên tài liệu thì script đã bỏ qua). Trang quan trọng (cài đặt, bảo mật, thanh toán) vẫn rà từng khẳng định dù báo `mới`.

Với trang `cũ`: script in kèm commit sửa nội dung cuối của tài liệu. Chạy `git diff <commit đó> -- <đường dẫn mã>` rồi so từng khẳng định. Đừng tự lấy commit từ `git log -1` của trang: trang vừa đổi tên thì đó là commit đổi tên, khác biệt sẽ ra rỗng.

## Rà một trang cũ

1. Liệt kê khẳng định kiểm được: lệnh, cờ, đường dẫn, giá trị mặc định, tên hàm, thứ tự bước.
2. Mỗi khẳng định: tìm trong mã. Không còn thì sai, không tìm ra thì hỏi người biết.
3. Chạy lệnh.
4. Trang có nhật ký sửa thì thêm dòng mới nói **vì sao** đổi, giữ dòng cũ.
5. Không sửa được ngay: đặt cảnh báo ở đầu trang kèm ngày, hoặc gỡ và chuyển hướng. Trang sai còn hại hơn không có trang.

## Hàng rào trong CI

| Kiểm | Bắt được |
|---|---|
| Khối mã được biên dịch, kiểm kiểu hoặc chạy theo mã hiện tại | Đổi tên hàm, đổi tham số |
| Mọi thứ công khai có mục tra cứu và ngược lại | Mục thiếu, mục chết |
| Liên kết và neo nội bộ | Đổi tiêu đề, đổi tên tệp |
| Đường dẫn cũ có chuyển hướng | Liên kết từ ngoài bị gãy |
| Thuật ngữ, lỗi gõ | Hai từ cho một khái niệm |

- Ví dụ nên lấy từ tệp thật đã có test, tài liệu chỉ trích đoạn. Ẩn phần nhập khẩu và thiết lập, đừng xóa: bản đầy đủ mới là bản được kiểm.
- Khối không phải mã (lệnh shell, kết quả in ra) đánh dấu rõ để công cụ bỏ qua có chủ ý.
- Liên kết ra ngoài chạy theo lịch riêng, không chặn PR: trang người khác chập chờn sẽ làm mọi PR đỏ.
- Bật luật mới trên kho cũ: chỉ áp cho tệp đang sửa, dọn dần. 400 cảnh báo cũ nghĩa là không ai đọc cảnh báo mới.
- Luật văn phong tiếng Anh áp lên tiếng Việt chỉ gây nhiễu; viết bảng thuật ngữ riêng.

## Tài liệu đi cùng tính năng

PR đổi hành vi người dùng thấy mà không đổi tài liệu thì hỏi lại ở review. Lập bảng phủ: mỗi tính năng có trang làm, trang tra chưa. Tính năng trong mã mà không có trang nào trỏ tới là chỗ trống cần ghi vào việc phải làm, không lặng lẽ bỏ qua.
