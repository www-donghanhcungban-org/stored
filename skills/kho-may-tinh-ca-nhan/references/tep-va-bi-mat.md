# Tệp và bí mật

Đọc khi sao lưu, đồng bộ, dọn ổ, quản mật khẩu hoặc tạo USB cài máy.

## Sao lưu

Đích là quy tắc 3-2-1-1-0: 3 bản, 2 loại nơi chứa, 1 bản ở nơi khác, 1 bản không sửa được, 0 lỗi khi khôi phục thử. Ở nhà, bản tối thiểu: máy + ổ ngoài rút ra sau khi chép + một nơi trên mây đã mã hóa.

1. Liệt kê thứ không tạo lại được: ảnh, giấy tờ, mã, khóa, ghi chú. Ứng dụng và hệ điều hành thì cài lại.
2. Mức mất chịu được (một ngày hay một giờ) quyết định lịch chạy.
3. Chạy với [restic](https://github.com/restic/restic). Mật khẩu kho để trong tệp quyền 600 hoặc trình quản lý khóa của máy, không gõ thẳng vào lệnh.

```bash
export RESTIC_REPOSITORY=/media/ten/o-ngoai/restic
export RESTIC_PASSWORD_FILE=~/.config/restic/mat-khau
restic init
restic backup ~/TaiLieu ~/Anh --exclude node_modules
restic check --read-data-subset=1/5
restic restore latest --target ~/khoi-phuc-thu
```

`RESTIC_REPOSITORY` là ổ **ngoài**, `sftp:` hoặc `s3:`, không phải ổ đang sao lưu. Tệp mật khẩu quyền 600, người dùng tự tạo. Kiểm `1/5` tuần này thì tuần sau `2/5`.

`restic restore` dựng lại cả đường dẫn đầy đủ bên dưới thư mục đích. Tìm đúng thư mục con rồi so:

```bash
python3 scripts/so_thu_muc.py ~/TaiLieu ~/khoi-phuc-thu/home/ten/TaiLieu --bo-qua node_modules
```

Tệp sửa sau lúc sao lưu sẽ hiện "KHÁC", đó là bình thường; xem danh sách chứ đừng chỉ xem mã thoát. Script không so thư mục rỗng, quyền, chủ sở hữu, ngày giờ: khóa SSH và script thì kiểm quyền riêng.

- `--read-data-subset` nhận `n/t` (chia nhóm, chạy đủ t lần là hết), `x%` hoặc dung lượng như `10G`. `--read-data` đọc tất cả, tốn băng thông.
- `forget --prune` xóa thật. Chạy `--dry-run` trước, xem còn những mốc nào.
- Chống mã độc xóa bản sao: nơi chứa có khóa đối tượng. Chế độ tuân thủ của S3 thì **không ai xóa được trước hạn**, kể cả chủ tài khoản, nên thử với hạn ngắn trước; dọn bản cũ phải hợp với hạn đó.
- Mật khẩu kho sao lưu mất thì bản sao vô dụng. Cất một bản ngoài máy.

## Đồng bộ

[Syncthing](https://github.com/syncthing/syncthing): một thư mục thử → chọn chiều → bật giữ bản cũ trên **mọi** máy ([chỉ cất khi thay đổi đến từ máy khác](https://docs.syncthing.net/users/versioning.html), sửa hay xóa ngay trên máy đó thì không) → loại `node_modules`, tệp tạm, tệp CSDL đang mở → thêm một máy bật thường xuyên. Đạt khi sửa cùng tệp ở hai máy lúc mất mạng ra tệp xung đột và không mất bản nào. Vẫn cần sao lưu riêng.

## Dọn ổ

1. Sao lưu, rồi xem thư mục nào to nhất. Chỉ liệt kê.
2. Theo thứ tự an toàn: tệp tải về cũ → bộ đệm công cụ dựng → ảnh container không dùng → tệp trùng.
3. Trùng thì so **nội dung**, không so tên. Công cụ: [czkawka](https://github.com/qarmin/czkawka). Ảnh "gần giống" thì người nhìn.
4. Chuyển vào thùng rác, chờ một tuần, mới xóa hẳn.
5. Đầy lại nhanh thì tìm thứ đang sinh ra tệp.

Đừng dọn trong thư mục đang đồng bộ: xóa ở đây là xóa ở mọi máy. Đừng chép lệnh xóa đệ quy có biến chưa kiểm.

## Mật khẩu

- Trình quản lý: [KeePassXC](https://github.com/keepassxreboot/keepassxc) nếu muốn một tệp ngoại tuyến. Mã hóa thư mục trên mây: [Cryptomator](https://github.com/cryptomator/cryptomator).
- Đổi trước: email chính, ngân hàng, tên miền, nơi chứa mã, tài khoản điện thoại.
- Xác thực nhiều lớp: khóa vật lý hoặc passkey trước, ứng dụng mã sau, SMS cuối cùng. Luôn đăng ký **hai** cách vào.
- In mã khôi phục, cất hai nơi. Chụp ảnh để trong điện thoại thì mất máy là mất cả.
- Thử: "mất điện thoại và máy tính cùng lúc, tôi vào lại email bằng cách nào". Không trả lời được là chưa xong.

AI không cần và không nên thấy mật khẩu. Hướng dẫn người dùng tự nhập.

## USB cài máy

Tải ảnh từ trang chính thức → so mã băm → rút hết ổ ngoài khác → chọn thiết bị theo **dung lượng và tên** → ghi → thử khởi động. Trên Windows dùng [Rufus](https://github.com/pbatard/rufus). Mọi thứ trên USB sẽ mất, nên hỏi lại một lần trước khi ghi.

## Gửi tệp một lần

[croc](https://github.com/schollz/croc) mã hóa giữa hai đầu. Gửi mã qua **kênh khác** với kênh đã hẹn gửi tệp. Quan trọng thì so mã băm.
