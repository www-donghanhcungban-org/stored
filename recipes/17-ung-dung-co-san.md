# 17 · Ứng dụng có sẵn và tự host

**Đích:** chọn được công cụ dùng lâu, dữ liệu là của bạn, và rời đi được khi cần.

Gồm các hạng mục: `desktop-utility`, `app-launcher`, cùng phần ứng dụng tự host của `devops` và `backend`.

> Làm một việc cụ thể: xem [ứng dụng máy tính và truy cập từ xa theo 16 loại việc](17-ung-dung-chi-tiet.md) (chụp màn hình, mật khẩu, đồng bộ, điều khiển máy, trang chủ dịch vụ).

## Thế nào là đạt

| Kiểm | Ngưỡng | Cách đo | Căn cứ |
|---|---|---|---|
| Rời đi được | Xuất toàn bộ dữ liệu ra định dạng mở, đã thử nhập lại | Làm thật với dữ liệu mẫu **trước** khi chuyển sang | Đề xuất |
| Còn sống | Có bản phát hành và xử lý lỗi bảo mật gần đây; không chỉ một người giữ khóa | Đọc lịch sử, không nhìn số sao | Đề xuất |
| Quyền | Biết app xin quyền gì và vì sao | Bảng quyền hệ điều hành, theo dõi kết nối mạng | Đề xuất |
| Khôi phục | Dựng lại trên máy trống từ backup | Diễn tập | [Google SRE](https://sre.google/sre-book/data-integrity/) |
| Không phơi ra mạng | Trang quản trị chỉ vào được qua VPN hoặc lớp đăng nhập | Thử từ mạng di động | Đề xuất |
| Nguồn cài | Từ kho chính thức, có chữ ký hoặc mã băm | Đối chiếu | Đề xuất |

## Làm theo thứ tự

1. **Viết 3 việc phải làm được** và 1 điều không chấp nhận. Tính năng khác là phụ.
2. **Xét đồ đang có trước.** Hệ điều hành hoặc dịch vụ đang trả tiền có thể đã đủ.
3. **Chọn 2 ứng viên**, dùng thật mỗi cái một tuần với bản sao dữ liệu.
4. **Tính công nuôi:** cập nhật, backup, vá lỗi, người thay bạn khi bạn vắng. Tự host email và kho mật khẩu là hai việc nặng nhất.
5. **Dựng tối thiểu:** một máy, container ghim phiên bản, proxy có HTTPS, backup tự động ra nơi khác.
6. **Chuyển dần**, giữ hệ cũ ở chế độ chỉ đọc cho tới khi diễn tập khôi phục xong.
7. **Lịch bảo trì hằng tháng:** đọc ghi chú phát hành, backup, cập nhật, kiểm nhanh, có đường lùi.

### Tự viết app desktop

Chỉ khi cần chạm hệ thống sâu hoặc chạy ngoại tuyến; còn lại web là đủ. Ký và chứng thực bản cài, cập nhật có chữ ký, xin quyền đúng lúc cần. Nhẹ thì [tauri-apps/tauri](../13-dev-stack-devops/README.md#ch-tauri), cần đồng nhất trình duyệt thì [electron/electron](../13-dev-stack-devops/README.md#chuyen-electron). Cập nhật trên macOS: [sparkle-project/Sparkle](../35-desktop-productivity-apps/README.md#nt-sparkle).

## Công cụ tối thiểu

| Cần | Chọn | Ghi chú |
|---|---|---|
| Proxy và HTTPS tự động | [caddyserver/caddy](../32-platform-delivery-engineering/README.md#chuyen-caddy) | |
| Lớp đăng nhập chung | [authelia/authelia](../34-backend-data-identity-integration/README.md#anhkysuai-authelia-authelia) | |
| Tệp và lịch | [nextcloud/server](../36-self-hosting-homelab/README.md#anhkysuai-nextcloud-server) | |
| Ảnh | [immich-app/immich](../36-self-hosting-homelab/README.md#chuyen-immich) | Không phải backup; giữ thêm bản gốc |
| Mật khẩu | [dani-garcia/vaultwarden](../36-self-hosting-homelab/README.md#anhkysuai-dani-garcia-vaultwarden) | Mất là mất hết: diễn tập khôi phục trước khi dùng thật |
| Backup | [restic/restic](../09-engineering-checklists/README.md#operations-recovery-cost-evidence) | Giữ khóa mã hóa ở nơi khác |
| Theo dõi | [louislam/uptime-kuma](../36-self-hosting-homelab/README.md#chuyen-uptime-kuma) | |
| Bộ nhớ tạm trên macOS | [p0deje/Maccy](../35-desktop-productivity-apps/README.md#n2-maccy) | Bỏ qua trình quản lý mật khẩu |

## Sai hay gặp

- Tự host 20 dịch vụ trong một cuối tuần, tháng sau không cái nào được cập nhật.
- Dùng thẻ `latest`, một sáng nâng cấp hỏng dữ liệu.
- Backup nằm cùng ổ đĩa.
- Mở cổng cơ sở dữ liệu ra internet.
- Chọn theo ảnh chụp đẹp, đến lúc rời đi mới biết không xuất được.

## Câu giao việc

> Tôi cần [3 việc], cho [số] người, máy [cấu hình], tôi dành được [số] giờ mỗi tháng. So 2 phương án tự host với 1 dịch vụ trả phí: công nuôi, cách rời đi, rủi ro mất dữ liệu, license. Khuyên thẳng nếu tôi không nên tự host. Nếu nên: tệp compose ghim phiên bản, backup hằng đêm ra nơi khác, và kịch bản khôi phục tôi chạy được.

## Nguồn và giới hạn

Phần lớn là thực hành tổng hợp, chưa chạy đo trong kho. Chi tiết: [mục 35](../35-desktop-productivity-apps/README.md), [mục 36](../36-self-hosting-homelab/README.md).
