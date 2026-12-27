---
name: kho-may-tinh-ca-nhan
description: "Lo máy tính cá nhân và máy ở nhà: chọn và cài ứng dụng, sao lưu và thử khôi phục tệp của mình, đồng bộ, dọn ổ đĩa, mật khẩu và mã khôi phục, vào máy từ xa, VPN riêng, mở dịch vụ ở nhà ra ngoài, trang chủ homelab, xem phiên agent từ điện thoại, đóng gói app desktop. Dùng khi người dùng hỏi nên cài app gì, máy đầy, sợ mất dữ liệu, muốn vào máy ở nhà khi đi xa, chia sẻ dịch vụ tự host, phát hành app Electron hoặc macOS. Backup VPS, máy chủ chạy web cho người khác dùng kho-devops; khóa lộ, máy chủ bị xâm nhập dùng kho-bao-mat. Keywords: backup, restic, Syncthing, KeePassXC, Tailscale, RustDesk, tunnel, homelab, Homepage, scrcpy, disk cleanup, Electron, notarization."
---

# Máy tính cá nhân và truy cập từ xa

Hai rủi ro lớn nhất là **mất dữ liệu** và **lộ quyền vào máy**. Lo hai việc đó trước mọi tiện ích.

## Chọn nhánh

| Việc | Đọc |
|---|---|
| Sao lưu, khôi phục, đồng bộ, dọn ổ, mật khẩu, USB cài máy | [Tệp và bí mật](references/tep-va-bi-mat.md) |
| Vào máy từ xa, VPN, mở dịch vụ, trang chủ, phiên agent từ điện thoại | [Truy cập từ xa](references/truy-cap-tu-xa.md) |
| Chụp màn hình, bộ nhớ tạm, mở nhanh, đọc sách, xem phim; phát hành app của mình | [Ứng dụng](references/ung-dung.md) |

Máy chủ chạy dịch vụ cho người khác dùng: chuyển sang skill `kho-devops`.

## Quy trình

1. **Hỏi việc, không hỏi app.** Hệ điều hành và phiên bản, khó chịu cụ thể, máy của ai (cá nhân hay công ty), dữ liệu nào không được mất.
   Xong khi: nói được một câu "đang mất gì, muốn thành gì".
2. **Xem đồ có sẵn của máy.** Nhiều việc đã có trong hệ điều hành. Chỉ cài khi thiếu đúng thứ cần.
   Xong khi: biết rõ thứ có sẵn thiếu điều gì.
3. **Chọn một, có lý do loại hai cái còn lại.** Kiểm trang chính thức, chữ ký, giấy phép (có loại cấm dùng thương mại), commit gần nhất, quyền ứng dụng xin.
   Xong khi: nêu được quyền rộng nhất nó cần và vì sao.
4. **Chừa đường lùi trước khi đụng tới tệp.** Lệnh xóa, đồng bộ, ghi ổ, đổi quyền: sao lưu trước, chạy thử hoặc liệt kê trước, đọc lại đúng thiết bị và đường dẫn.
   Xong khi: đã khôi phục thử được một tệp.
5. **Làm hẹp rồi mở rộng.** Một thư mục, một máy, một dịch vụ. Quyền tối thiểu, mặc định đóng.
   Xong khi: việc ban đầu chạy trên phạm vi thử.
6. **Kiểm từ phía ngược lại.** Sao lưu thì khôi phục ra chỗ khác và so; từ xa thì thử từ mạng ngoài khi chưa đăng nhập; app thì gỡ và cài lại trên máy sạch.
   Xong khi: có đầu ra của phép thử đó.

## Bẫy

- Đồng bộ **không phải** sao lưu. [Tài liệu Syncthing nói thẳng](https://docs.syncthing.net/users/faq.html) nó không hợp làm sao lưu: xóa nhầm sẽ xóa khắp nơi. Bật giữ bản cũ cũng không cứu được tệp bị xóa ngay trên máy đó.
- `restic check` mặc định chỉ kiểm cấu trúc, [không đọc dữ liệu đã lưu](https://restic.readthedocs.io/en/stable/045_working_with_repos.html). Cần `--read-data` hoặc `--read-data-subset`.
- Tailnet mới của Tailscale [cho mọi thiết bị nói chuyện với nhau](https://tailscale.com/kb/1018/acls); bỏ phần `acls` cũng vẫn là cho hết. Nhiều bài viết, kể cả một skill nguồn, ghi ngược là mặc định chặn.
- Ghi nhầm ổ khi tạo USB hoặc định dạng. Rút ổ ngoài khác, đối chiếu dung lượng trước khi bấm.
- Khóa và dữ liệu đã mã hóa nằm cùng một chỗ. Mất chỗ đó là mất cả hai.
- Ảnh chụp màn hình tự tải lên mạng; che chữ bằng làm mờ thay vì khối đặc.
- Cấp quyền điều khiển toàn máy cho năm tiện ích nhỏ.
- Kẻ gian gọi điện dụ cài đúng loại phần mềm điều khiển từ xa hợp pháp. Có dấu hiệu đó thì dừng hướng dẫn cài và nói rõ; đã lỡ cài thì **ngắt mạng trước**, gỡ sau ([thứ tự](references/truy-cap-tu-xa.md#điều-khiển-màn-hình)).

## Kiểm trước khi báo xong

- [ ] Có bản sao lưu ngoài máy đang sửa, và đã khôi phục thử, so bằng [scripts/so_thu_muc.py](scripts/so_thu_muc.py) (chỉ so nội dung; quyền của khóa SSH và script thì xem riêng).
- [ ] Từ mạng ngoài chỉ thấy đúng cổng định mở.
- [ ] Biết cách gỡ, tắt khẩn, thu hồi một máy hoặc một người.
- [ ] Không có mật khẩu hay khóa trong lệnh, ảnh, tệp cấu hình đã chia sẻ.
- [ ] Nói rõ phần nào chưa thử trên máy thật.

## Cần người quyết

Xóa hẳn dữ liệu; ghi đè ổ; vào máy của người khác; mở dịch vụ ra internet; cài phần mềm lên máy công ty; mua chứng chỉ, dịch vụ; phát hành app cho người dùng.

## Giao lại

Đã cài gì, từ đâu, quyền đã cấp, cách gỡ; bản sao lưu nằm đâu, lần khôi phục thử gần nhất; cổng đang mở và cách tắt.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
