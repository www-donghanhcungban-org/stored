# Ứng dụng

Đọc khi chọn tiện ích hằng ngày hoặc phát hành app máy tính của mình. Danh sách lấy từ hồ sơ trong kho, chưa cài thử; kiểm phiên bản hệ điều hành ở trang gốc.

## Chọn nhanh

| Việc | Có sẵn trước | Khi cần thêm | Để ý |
|---|---|---|---|
| Chụp, chú thích | Công cụ chụp của máy | [Flameshot](https://github.com/flameshot-org/flameshot) (Linux), [ShareX](https://github.com/ShareX/ShareX) (Windows) | Tắt tự tải lên; che bằng khối đặc |
| Ảnh động ngắn | | [ScreenToGif](https://github.com/NickeManarin/ScreenToGif) (Windows) | Ẩn thông báo trước khi quay |
| Lịch sử bộ nhớ tạm | Win+V | [Maccy](https://github.com/p0deje/Maccy) (macOS) | Chép thử mật khẩu, lịch sử không được thấy |
| Mở nhanh | Spotlight, tìm kiếm Windows | [Wox](https://github.com/Wox-launcher/Wox) | Plugin chạy với quyền của bạn |
| Sáng tối màn ngoài | | [MonitorControl](https://github.com/MonitorControl/MonitorControl) (macOS) | Thử với đúng màn hình đang có |
| Kho sách | | [calibre](https://github.com/kovidgoyal/calibre) | Giữ tệp gốc khi đổi định dạng |
| Đọc sách nhiều máy | | [Readest](https://github.com/readest/readest), [KOReader](https://github.com/koreader/koreader) cho máy mực điện tử | Ghi chú xuất ra được không |
| Xem phim | Trình phát của máy | [VLC](https://github.com/videolan/vlc), [IINA](https://github.com/iina/iina) (macOS) | |

Cài **một** thứ, dùng một tuần, rồi giữ hoặc gỡ. Ghi lại đã cài gì và vì sao. Sau mỗi lần nâng hệ điều hành thì kiểm lại các tiện ích có quyền sâu.

Trước khi khuyên cho công ty: đọc giấy phép. Ví dụ theo hồ sơ trong kho, Mos (chỉnh cuộn chuột trên macOS) không cho dùng thương mại.

## Đóng gói app của mình

1. **Khung.** Đã có web và cần nhiều hệ: Electron. Chỉ macOS và cần đúng chất: SwiftUI, AppKit.
2. **Biên an toàn của Electron** ([danh sách chính thức](https://www.electronjs.org/docs/latest/tutorial/security)): không bật Node cho nội dung ngoài, bật cách ly ngữ cảnh, giữ sandbox, đặt CSP, kiểm nơi gửi của **mọi** tin IPC, không mở liên kết lạ bằng `shell.openExternal` khi chưa kiểm.
3. **IPC hẹp.** Mỗi việc một kênh có kiểm đầu vào ở tiến trình chính. Không đưa nguyên `ipcRenderer` ra trang.
4. **Ký.** Ký ở CI, khóa nằm trong kho bí mật. macOS cần thêm bước chứng thực của Apple.
5. **Cập nhật.** [electron-builder](https://github.com/electron-userland/electron-builder) hoặc [Sparkle](https://github.com/sparkle-project/Sparkle) cho macOS. Bản cập nhật phải kiểm chữ ký: sửa một byte thì phải bị từ chối.
6. **Phát dần.** 5% trước (đề xuất), xem lỗi sập, rồi mới mở hết. Giữ sẵn cách dừng phát.
7. **Thử trên máy trắng.** Cài, cập nhật từ bản cũ, gỡ sạch, chạy không mạng, chạy với tài khoản không có quyền quản trị.

Đúng chất macOS: thanh menu đầy đủ lệnh và phím tắt chuẩn, cửa sổ đổi cỡ được và nhớ vị trí, menu chuột phải, theo cỡ chữ, độ tương phản và "giảm chuyển động" của hệ thống, nhãn cho trình đọc màn hình. Lệnh chỉ nằm trên thanh công cụ mà không có ở menu là thiếu.

- Mất khóa ký cập nhật là mất đường tới người dùng cũ. Cất bản dự phòng ngoài CI.
- Đừng viết hướng dẫn bảo người dùng tắt cảnh báo bảo mật để cài.
- Đừng ép khởi động lại khi người dùng đang làm việc.
