# Truy cập từ xa

Đọc khi cần vào máy hoặc dịch vụ từ nơi khác.

## Chọn đường hẹp nhất

| Ai cần vào | Dùng |
|---|---|
| Chỉ mình tôi, từ máy của tôi | VPN riêng (WireGuard, Tailscale). Không mở cổng nào |
| Vài người quen | VPN riêng, mỗi người một danh tính, luật theo người |
| Người lạ, dịch vụ web | Đường hầm hoặc proxy có HTTPS **và** lớp đăng nhập phía trước |
| Cần màn hình của máy đó | Phần mềm điều khiển xa, đi qua VPN |

Mở cổng thẳng trên router là lựa chọn cuối. Địa chỉ khó đoán không phải là bảo vệ.

## Tailscale

- Tailnet mới **cho hết**, bỏ phần `acls` cũng cho hết. Muốn chặn: mở tệp chính sách, xóa luật cho hết ở **cả hai** cú pháp (`grants` có `"src": ["*"], "dst": ["*"]`; `acls` có `"dst": ["*:*"]`) rồi viết luật hẹp thay vào. Hai phần [được phép nằm chung một tệp](https://tailscale.com/docs/features/access-control/grants), nên đừng tin mẫu chặn hết bằng `acls` rỗng ([mẫu](https://tailscale.com/kb/1192/acl-samples)) khi trong tệp còn `grants` cho hết. Cấu hình mới nên viết bằng grants theo khuyến nghị của họ.
- Bắt đầu bằng luật: người nào, tới máy nào, cổng nào. Thử từ một thiết bị **không** được phép, phải bị từ chối.
- `serve` chỉ trong tailnet; [`funnel` đưa ra internet công khai](https://tailscale.com/kb/1223/funnel). Cùng một cổng thì lệnh chạy sau thắng. Kiểm trạng thái sau khi đổi.
- Khóa máy [mặc định hết hạn sau 180 ngày](https://tailscale.com/kb/1028/key-expiry), hết hạn là mất kết nối. Máy chủ không người trực: gắn tag khi đăng ký (tag tắt hết hạn) hoặc tắt riêng cho máy đó và ghi lại.
- Giữ một đường vào dự phòng trước khi đổi luật: bàn phím tại chỗ hoặc bảng điều khiển nhà cung cấp.

## Điều khiển màn hình

[RustDesk](https://github.com/rustdesk/rustdesk) với máy chủ của mình: cổng tối thiểu là [TCP 21115–21117 **và UDP 21116**](https://rustdesk.com/docs/en/self-host/) (thiếu UDP thì máy không đăng ký được); [21118 và 21119 đóng nếu không dùng bản web](https://rustdesk.com/docs/en/self-host/rustdesk-server-oss/install/). Bật `ufw` trên VPS thì cho phép cổng SSH đang dùng **trước** `ufw enable`; lệnh mẫu ở trang đó không có dòng này, chép nguyên dễ tự khóa mình ở ngoài. Mật khẩu mạnh hoặc bấm đồng ý từng phiên. Người ngồi máy phải biết khi đang bị xem. Công ty thì có danh sách phần mềm được phép và chặn phần còn lại ([hướng dẫn của CISA](https://www.cisa.gov/resources-tools/resources/guide-securing-remote-access-software)).

Người dùng kể có "nhân viên ngân hàng", "công an", "hỗ trợ kỹ thuật" gọi bảo cài: đây là dấu hiệu lừa đảo. Khuyên cúp máy. Đã lỡ cài thì theo thứ tự ([tắt máy để cắt phiên trước](https://www.oag.ca.gov/consumers/general/tech-support-scams), rồi mới dọn):

1. **Ngắt mạng hoặc tắt máy ngay.** Gỡ phần mềm lúc còn mạng là để kẻ gian ngồi trong máy suốt lúc gỡ.
2. Dùng điện thoại hay máy khác gọi ngân hàng bằng số in trên thẻ để khóa giao dịch.
3. Đổi mật khẩu email, ngân hàng **từ máy khác**.
4. Gỡ phần mềm điều khiển, quét mã độc. Chưa sạch thì không đăng nhập lại trên máy đó.
5. Giữ ảnh chụp cuộc gọi, tin nhắn để trình báo.

## Mở một dịch vụ ra ngoài

1. Xác định: ứng dụng công khai, hay truy cập riêng có đăng nhập.
2. Chỉ một dịch vụ, một tên miền. Bảng quản trị và CSDL không đi kèm.
3. HTTPS, lớp đăng nhập trước ứng dụng, giới hạn tốc độ.
4. Quét từ mạng ngoài: chỉ thấy cổng định mở. Chưa đăng nhập thì không thấy cả trang lỗi của ứng dụng.
5. Ghi ngày hết hạn cho đường hầm "tạm". Biết lệnh tắt khẩn.

Đường hầm tự dựng: [frp](https://github.com/fatedier/frp), cần máy chủ có IP công khai. Cloudflare Tunnel không cần mở cổng vào; đọc [tài liệu hiện hành](https://developers.cloudflare.com/tunnel/get-started/index.md) vì lệnh đổi theo thời gian, và nhớ rằng tạo đường hầm **chưa** có nghĩa là đã có đăng nhập.

## Phiên agent từ điện thoại

Người vào được phiên agent là người chạy được lệnh trên máy.

- Dùng tính năng từ xa chính thức của công cụ trước.
- Tự dựng: nghe trên địa chỉ VPN, không nghe `0.0.0.0`; thêm đăng nhập của ứng dụng, vì ở trong mạng riêng chưa đủ.
- Máy chạy agent tách khỏi dữ liệu riêng. Có cách khóa ngay khi mất điện thoại.

## Trang chủ dịch vụ

[Homepage](https://github.com/gethomepage/homepage) hoặc [Glance](https://github.com/glanceapp/glance), đặt sau proxy có đăng nhập ([Homepage cũng khuyên vậy](https://gethomepage.dev/installation/)). Khai đúng tên máy được phép, không dùng `*`. Khóa API để ở máy chủ, cấu hình trong git không chứa khóa. Trang chủ công khai là bản đồ cho người tấn công.

## Android

[scrcpy](https://github.com/Genymobile/scrcpy) qua cáp, không cần root. Xong thì tắt gỡ lỗi USB và thu hồi máy đã cho phép. Đừng bật gỡ lỗi qua mạng ở nơi công cộng.
