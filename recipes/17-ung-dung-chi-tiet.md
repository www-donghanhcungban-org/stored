# 17 · Ứng dụng máy tính, truy cập từ xa và trang chủ dịch vụ theo từng loại việc

Ba hạng mục `desktop-utility`, `app-launcher`, `remote-access` tách thành 16 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung: [trang nhóm 17](17-ung-dung-co-san.md); tự host dịch vụ: [devops mục 8](11-devops-chi-tiet.md#8-một-máy-chủ-hoặc-paas-tự-host). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Kho chưa cài các ứng dụng này. Tải từ trang chính thức, kiểm chữ ký, và luôn xét đồ có sẵn của hệ điều hành trước.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Việc hằng ngày | [1 Chụp, quay màn hình](#1-chụp-và-quay-màn-hình) · [2 Bộ nhớ tạm, phím tắt](#2-lịch-sử-bộ-nhớ-tạm-và-phím-tắt) · [3 Mở nhanh](#3-tìm-và-mở-nhanh) · [4 Tinh chỉnh máy](#4-chỉnh-màn-hình-chuột-thanh-menu) · [5 Sách, phim](#5-đọc-sách-và-xem-phim) |
| Tệp và bí mật | [6 Dọn ổ đĩa](#6-dọn-ổ-đĩa-và-tệp-trùng) · [7 Đồng bộ](#7-đồng-bộ-tệp-giữa-các-máy) · [8 Gửi tệp](#8-gửi-tệp-một-lần) · [9 Mật khẩu, mã hóa](#9-mật-khẩu-và-tệp-mã-hóa) · [10 USB cài máy](#10-tạo-usb-cài-máy) |
| Vào từ xa | [11 Điều khiển máy tính](#11-điều-khiển-máy-tính-từ-xa) · [12 Android](#12-điều-khiển-và-quay-màn-hình-android) · [13 Mở dịch vụ](#13-đưa-dịch-vụ-trong-nhà-ra-ngoài) · [14 Phiên agent từ xa](#14-trông-phiên-agent-từ-điện-thoại) · [15 Trang chủ dịch vụ](#15-trang-chủ-cho-các-dịch-vụ) |
| Phát hành app của mình | [16 Phát hành app desktop](#16-đóng-gói-và-tự-cập-nhật-app-desktop) |

**Thứ tự:** mất dữ liệu và lộ quyền là hai rủi ro lớn nhất, nên làm [mục 9](#9-mật-khẩu-và-tệp-mã-hóa) và [mục 7](#7-đồng-bộ-tệp-giữa-các-máy) trước khi cài tiện ích cho đẹp.

## Việc hằng ngày

### 1. Chụp và quay màn hình

1. **Chuẩn bị:** dùng để làm gì: báo lỗi, hướng dẫn, trình bày; máy gì.
2. **Bắt đầu từ:** đồ có sẵn của máy. Thêm chú thích: [flameshot-org/flameshot](../35-desktop-productivity-apps/README.md#nt-flameshot) (Linux là chính, Wayland còn hạn chế), [ShareX/ShareX](../35-desktop-productivity-apps/README.md#anhkysuai-2026-11-23-sharex-sharex) (Windows). Ảnh động ngắn: [NickeManarin/ScreenToGif](../35-desktop-productivity-apps/README.md#anhkysuai-2026-11-23-nickemanarin-screentogif). macOS, có dòng lệnh: [jsattler/BetterCapture](../35-desktop-productivity-apps/README.md#nt-bettercapture) (cần macOS 15.2 trở lên).
3. **Làm:** đặt phím tắt → lưu vào thư mục riêng → **tắt tự tải lên mạng** → che thông tin bằng khối đặc, không làm mờ → tên tệp có ngày.
4. **Đạt khi:** từ lúc thấy lỗi tới có ảnh chú thích dưới 20 giây; không ảnh nào tự lên mạng.
5. **Bàn giao:** cấu hình xuất ra tệp.
6. **Theo dõi:** dung lượng thư mục ảnh.

**Hay hỏng:** ảnh có mật khẩu, tên khách nằm trên dịch vụ công khai; làm mờ chữ vẫn đọc lại được; quay cả màn thông báo riêng.

### 2. Lịch sử bộ nhớ tạm và phím tắt

1. **Chuẩn bị:** liệt kê thao tác lặp trong một ngày.
2. **Bắt đầu từ:** macOS: [p0deje/Maccy](../35-desktop-productivity-apps/README.md#n2-maccy), bỏ qua nội dung mà ứng dụng đánh dấu nhạy cảm. Windows có sẵn (Win+V).
3. **Làm:** giới hạn số mục và thời gian giữ → loại trừ trình quản lý mật khẩu → tập 3 phím tắt, dùng một tuần rồi mới thêm.
4. **Đạt khi:** chép mật khẩu từ trình quản lý rồi mở lịch sử không thấy.
5. **Bàn giao:** danh sách phím tắt.
6. **Theo dõi:** quyền ứng dụng xin thêm sau mỗi lần cập nhật.

**Hay hỏng:** lịch sử đồng bộ lên mây; 40 phím tắt không nhớ cái nào; ứng dụng gõ tắt đọc được mọi phím.

### 3. Tìm và mở nhanh

1. **Chuẩn bị:** việc mở ứng dụng, tìm tệp, tính nhanh hiện mất mấy bước.
2. **Bắt đầu từ:** Spotlight hoặc tìm kiếm của Windows. Cần plugin, nhiều hệ điều hành: [Wox-launcher/Wox](../13-dev-stack-devops/README.md#anhkysuai-2026-11-23-wox-launcher-wox) (GPL).
3. **Làm:** cài lõi → 2 plugin cần thật → giới hạn thư mục được lập chỉ mục → đo bộ nhớ lúc rảnh.
4. **Đạt khi:** mở được ứng dụng bằng 3–4 phím; chỉ mục không chứa thư mục mật.
5. **Bàn giao:** danh sách plugin.
6. **Theo dõi:** plugin bỏ hoang.

**Hay hỏng:** plugin lạ chạy với toàn quyền của bạn; lập chỉ mục cả ổ mạng làm máy chậm.

### 4. Chỉnh màn hình, chuột, thanh menu

1. **Chuẩn bị:** khó chịu cụ thể nào; phiên bản hệ điều hành.
2. **Bắt đầu từ:** màn ngoài trên macOS: [MonitorControl/MonitorControl](../35-desktop-productivity-apps/README.md#anhkysuai-2026-11-23-monitorcontrol-monitorcontrol); thiết bị Logitech: [AprilNEA/OpenLogi](../35-desktop-productivity-apps/README.md#anhkysuai-2026-11-23-aprilnea-openlogi); thanh menu: [jordanbaird/Ice](../35-desktop-productivity-apps/README.md#anhkysuai-2026-11-23-jordanbaird-ice) (mã mới nhất từ 2025 khi kho đọc, nên thử trên bản macOS của bạn trước).
3. **Làm:** xem cài đặt hệ thống trước → cài **một** thứ → dùng một tuần → giữ hoặc gỡ.
4. **Đạt khi:** hết đúng khó chịu ban đầu; gỡ ra máy về như cũ.
5. **Bàn giao:** danh sách đã cài và lý do.
6. **Theo dõi:** hỏng sau khi nâng hệ điều hành.

**Hay hỏng:** cấp quyền điều khiển toàn máy cho năm tiện ích; [Caldis/Mos](../35-desktop-productivity-apps/README.md#anhkysuai-2026-11-23-caldis-mos) có giấy phép phi thương mại, đừng triển khai cho công ty.

### 5. Đọc sách và xem phim

1. **Chuẩn bị:** định dạng đang có, thiết bị đọc, cần đồng bộ vị trí đọc không.
2. **Bắt đầu từ:** kho sách: [kovidgoyal/calibre](../35-desktop-productivity-apps/README.md#anhkysuai-2026-11-23-kovidgoyal-calibre); đọc nhiều máy: [readest/readest](../35-desktop-productivity-apps/README.md#anhkysuai-2026-11-23-readest-readest) hoặc [koodo-reader/koodo-reader](../35-desktop-productivity-apps/README.md#anhkysuai-2026-11-23-koodo-reader-koodo-reader); máy đọc mực điện tử: [koreader/koreader](../35-desktop-productivity-apps/README.md#anhkysuai-2026-11-23-koreader-koreader). Phim: [videolan/vlc](../35-desktop-productivity-apps/README.md#anhkysuai-2026-11-23-videolan-vlc), macOS: [iina/iina](../35-desktop-productivity-apps/README.md#anhkysuai-2026-11-23-iina-iina).
3. **Làm:** gom về một thư viện → sửa tên, tác giả → sao lưu cả ghi chú và đánh dấu → thử mở trên từng thiết bị.
4. **Đạt khi:** đổi máy vẫn còn ghi chú; PDF công thức đọc được.
5. **Bàn giao:** thư viện, bản sao lưu.
6. **Theo dõi:** dung lượng, định dạng lạ.

**Hay hỏng:** đổi định dạng rồi xóa bản gốc; ghi chú chỉ nằm trong ứng dụng, không xuất được; máy chủ sách mở ra internet không mật khẩu.

## Tệp và bí mật

### 6. Dọn ổ đĩa và tệp trùng

1. **Chuẩn bị:** **sao lưu trước**; xem thư mục nào to nhất.
2. **Bắt đầu từ:** công cụ lưu trữ của hệ điều hành; macOS: [tw93/Mole](../35-desktop-productivity-apps/README.md#anhkysuai-2026-11-23-tw93-mole); tìm trùng: [qarmin/czkawka](../35-desktop-productivity-apps/README.md#anhkysuai-2026-11-23-qarmin-czkawka).
3. **Làm:** liệt kê, chưa xóa → bắt đầu từ bộ nhớ đệm và tệp tải về → trùng thì so nội dung, không so tên → chuyển vào thùng rác, chờ một tuần → mới xóa hẳn.
4. **Đạt khi:** ứng dụng và dự án vẫn chạy; khôi phục được một tệp đã xóa thử.
5. **Bàn giao:** ghi thư mục nào hay phình.
6. **Theo dõi:** đầy lại thì tìm nguyên nhân thay vì dọn tiếp.

**Hay hỏng:** xóa ảnh "gần giống" hàng loạt; dọn bộ nhớ đệm rồi mất phiên đăng nhập và dữ liệu chưa đồng bộ; xóa trong thư mục đồng bộ là xóa ở mọi máy.

### 7. Đồng bộ tệp giữa các máy

1. **Chuẩn bị:** thư mục nào, máy nào hay tắt, ai được sửa.
2. **Bắt đầu từ:** [syncthing/syncthing](../08-awesome-lists-learning/README.md#6c526-tự-host--nhà-thông-minh), đồng bộ thẳng giữa các máy.
3. **Làm:** một thư mục thử → chọn chiều đồng bộ → bật giữ phiên bản cũ → loại trừ thư mục tạm, `node_modules`, tệp CSDL đang mở → thêm máy bật thường xuyên.
4. **Đạt khi:** sửa cùng một tệp ở hai máy khi mất mạng ra tệp xung đột, không mất bản nào.
5. **Bàn giao:** sơ đồ máy và thư mục, cách bỏ một máy.
6. **Theo dõi:** tệp xung đột, máy lâu không kết nối.

**Hay hỏng:** coi đồng bộ là sao lưu, trong khi [chính tài liệu Syncthing nói nó không hợp làm sao lưu](https://docs.syncthing.net/users/faq.html): xóa nhầm sẽ xóa khắp nơi. Sao lưu riêng: [devops mục 14](11-devops-chi-tiet.md#14-backup-và-khôi-phục).

### 8. Gửi tệp một lần

1. **Chuẩn bị:** dung lượng, người nhận có cài được gì không, có mật không.
2. **Bắt đầu từ:** [schollz/croc](../35-desktop-productivity-apps/README.md#anhkysuai-2026-11-23-schollz-croc): hai bên dùng chung một mã.
3. **Làm:** nén → gửi mã qua **kênh khác** với kênh gửi tệp → nhận → so mã băm nếu quan trọng.
4. **Đạt khi:** người nhận mở được, mã băm khớp.
5. **Bàn giao:** không để lại bản trên máy chủ trung gian.
6. **Theo dõi:** không cần.

**Hay hỏng:** gửi liên kết và mật khẩu trong cùng một email; liên kết công khai không hạn; người nhận mở tệp chạy được từ người lạ.

### 9. Mật khẩu và tệp mã hóa

1. **Chuẩn bị:** danh sách tài khoản quan trọng nhất: email, ngân hàng, tên miền.
2. **Bắt đầu từ:** tệp mật khẩu ngoại tuyến: [keepassxreboot/keepassxc](../35-desktop-productivity-apps/README.md#n2-keepassxc); mã hóa thư mục trên ổ mây: [cryptomator/cryptomator](../35-desktop-productivity-apps/README.md#n2-cryptomator); ảnh và mã xác thực mã hóa: [ente/ente](../35-desktop-productivity-apps/README.md#anhkysuai-2026-11-23-ente-ente).
3. **Làm:** mật khẩu chính dài, chưa dùng ở đâu → đổi mật khẩu 5 tài khoản quan trọng nhất trước → bật xác thực nhiều lớp → in mã khôi phục, cất hai nơi → **thử mở lại** trên máy khác.
4. **Đạt khi:** mất điện thoại và máy tính cùng lúc vẫn vào lại được; người thân biết phải tìm ở đâu.
5. **Bàn giao:** phong bì khôi phục.
6. **Theo dõi:** tài khoản lộ, mật khẩu dùng lại.

**Hay hỏng:** quên mật khẩu chính là mất hết; tệp mật khẩu và khóa mở nằm cùng một ổ mây; mã khôi phục chụp ảnh để trong máy.

### 10. Tạo USB cài máy

1. **Chuẩn bị:** USB trống, tệp ảnh từ trang chính thức, mã băm.
2. **Bắt đầu từ:** [pbatard/rufus](../35-desktop-productivity-apps/README.md#anhkysuai-2026-11-23-pbatard-rufus) trên Windows.
3. **Làm:** kiểm mã băm → rút hết ổ ngoài khác → chọn **đúng** thiết bị theo dung lượng → ghi → thử khởi động.
4. **Đạt khi:** khởi động được trên máy đích.
5. **Bàn giao:** nhãn dán ngày và phiên bản.
6. **Theo dõi:** làm lại khi có bản mới.

**Hay hỏng:** ghi đè nhầm ổ cứng ngoài chứa ảnh gia đình; tải ảnh hệ điều hành từ trang chia sẻ.

## Vào từ xa

### 11. Điều khiển máy tính từ xa

1. **Chuẩn bị:** ai cần vào máy nào, khi nào; có cần xin phép người ngồi máy không.
2. **Bắt đầu từ:** [rustdesk/rustdesk](../11-browser-computer-use-sandbox/README.md#anhkysuai-2026-11-23-rustdesk-rustdesk) với máy chủ của mình. Cổng tối thiểu [21115–21117, cổng 21118 và 21119 đóng nếu không dùng bản web](https://rustdesk.com/docs/en/self-host/rustdesk-server-oss/install/).
3. **Làm:** chỉ cho vào qua VPN nếu được → mật khẩu cố định mạnh hoặc bấm đồng ý từng phiên → khóa máy chủ dán vào máy khách → danh sách phần mềm điều khiển xa **được phép**, chặn cái còn lại, đúng hướng của [CISA](https://www.cisa.gov/resources-tools/resources/guide-securing-remote-access-software) → nhật ký phiên.
4. **Đạt khi:** từ mạng ngoài không thấy cổng thừa; thu hồi một máy có hiệu lực ngay.
5. **Bàn giao:** danh sách máy, người, cách thu hồi.
6. **Theo dõi:** phiên ngoài giờ, phần mềm điều khiển lạ.

**Hay hỏng:** kẻ gian gọi điện dụ cài đúng loại phần mềm này; mật khẩu 6 số dùng chung; quên gỡ khỏi máy của người nghỉ việc.

**Cần người quyết:** vào máy của nhân viên hoặc khách.

### 12. Điều khiển và quay màn hình Android

1. **Chuẩn bị:** cáp USB, bật gỡ lỗi, máy thuộc về bạn.
2. **Bắt đầu từ:** [Genymobile/scrcpy](../11-browser-computer-use-sandbox/README.md#anhkysuai-2026-11-23-genymobile-scrcpy), không cần root.
3. **Làm:** nối cáp → chấp nhận khóa trên điện thoại → điều khiển, quay → xong thì tắt gỡ lỗi, thu hồi máy đã cho phép.
4. **Đạt khi:** thao tác trơn; sau buổi làm chế độ gỡ lỗi đã tắt.
5. **Bàn giao:** lệnh hay dùng.
6. **Theo dõi:** danh sách máy đã cho phép.

**Hay hỏng:** bật gỡ lỗi qua mạng ở quán cà phê; quay phải mã OTP; cắm vào máy tính lạ rồi bấm "luôn cho phép".

### 13. Đưa dịch vụ trong nhà ra ngoài

1. **Chuẩn bị:** ai cần vào; có thể chỉ dùng VPN không.
2. **Bắt đầu từ:** VPN riêng trước. Cần đường hầm qua máy chủ có IP công khai: [fatedier/frp](../08-awesome-lists-learning/README.md#6c55-container--devops); cần luật theo từng yêu cầu: [octelium/octelium](../36-self-hosting-homelab/README.md#n2-octelium) (cụm máy chủ AGPL).
3. **Làm:** chỉ mở đúng một dịch vụ → xác thực giữa hai đầu → HTTPS → lớp đăng nhập phía trước → giới hạn tốc độ → quét từ mạng ngoài.
4. **Đạt khi:** quét chỉ thấy cổng định mở; chưa đăng nhập không thấy cả trang lỗi của ứng dụng.
5. **Bàn giao:** sơ đồ, cách tắt khẩn.
6. **Theo dõi:** lần đăng nhập lạ, phiên bản phần mềm đường hầm.

**Hay hỏng:** mở cả bảng quản trị và CSDL; đường hầm tạm thời sống ba năm; tin rằng địa chỉ khó đoán là đủ.

**Cần người quyết:** mở bất cứ thứ gì của công ty ra internet.

### 14. Trông phiên agent từ điện thoại

1. **Chuẩn bị:** agent có quyền gì trên máy; mất điện thoại thì sao.
2. **Bắt đầu từ:** tính năng từ xa chính thức của công cụ đang dùng. Tự dựng thì đọc [orseni/claude-remote-hub](../01-ai-coding-agents/README.md#n2-claude-remote-hub) để học cách ghi mô hình bảo mật.
3. **Làm:** chỉ nghe trên địa chỉ VPN → thêm lớp đăng nhập của ứng dụng, đừng chỉ dựa vào mạng riêng → máy chạy agent tách khỏi dữ liệu riêng → thử ngắt mạng, phiên còn sống.
4. **Đạt khi:** thiết bị khác trong mạng riêng không vào được khi chưa đăng nhập.
5. **Bàn giao:** cách khóa khi mất máy.
6. **Theo dõi:** phiên mở lâu, lệnh lạ.

**Hay hỏng:** [thsangyk-oss/sremote](../13-dev-stack-devops/README.md#ch-s-remote) chỉ lọc địa chỉ mạng, không có đăng nhập, nên ai trong mạng đều chạy được lệnh; cổng nghe ở mọi địa chỉ.

### 15. Trang chủ cho các dịch vụ

1. **Chuẩn bị:** danh sách dịch vụ, ai được thấy.
2. **Bắt đầu từ:** [gethomepage/homepage](../33-reliability-observability-operations/README.md#anhkysuai-gethomepage-homepage) hoặc [glanceapp/glance](../33-reliability-observability-operations/README.md#anhkysuai-glanceapp-glance); muốn cả quản ứng dụng: [IceWhaleTech/CasaOS](../32-platform-delivery-engineering/README.md#anhkysuai-icewhaletech-casaos).
3. **Làm:** đặt sau proxy có đăng nhập, vì [Homepage khuyên đặt sau proxy có xác thực hoặc VPN](https://gethomepage.dev/installation/) → khai đúng tên máy được phép, không dùng `*` → khóa API để ở máy chủ → cấu hình trong git.
4. **Đạt khi:** chưa đăng nhập không thấy tên dịch vụ; mất máy dựng lại được từ git.
5. **Bàn giao:** cấu hình không chứa khóa.
6. **Theo dõi:** liên kết chết; dịch vụ không ai mở 3 tháng thì tắt.

**Hay hỏng:** trang chủ công khai là bản đồ cho kẻ tấn công; tiện ích hiện số liệu riêng cho khách.

## Phát hành app của mình

### 16. Đóng gói và tự cập nhật app desktop

1. **Chuẩn bị:** chứng chỉ ký, hệ điều hành, kênh phát hành. Chọn khung: [frontend mục 17](01-frontend-chi-tiet.md#17-app-desktop-bằng-web).
2. **Bắt đầu từ:** Electron: [electron-userland/electron-builder](../35-desktop-productivity-apps/README.md#nt-electron-builder); macOS gốc: [sparkle-project/Sparkle](../35-desktop-productivity-apps/README.md#nt-sparkle).
3. **Làm:** ký ở CI, khóa không nằm trong repo → macOS thêm bước chứng thực của Apple → bản cập nhật phải kiểm chữ ký → [không bật Node cho nội dung ngoài, bật cách ly ngữ cảnh, kiểm nơi gửi mọi tin IPC](https://www.electronjs.org/docs/latest/tutorial/security) → phát hành 5% trước → có đường lùi.
4. **Đạt khi:** cài, cập nhật, gỡ sạch trên máy trắng; tệp cập nhật bị sửa một byte thì bị từ chối.
5. **Bàn giao:** quy trình ký, nơi giữ khóa, cách thu hồi bản lỗi.
6. **Theo dõi:** tỷ lệ cập nhật xong, lỗi sập theo phiên bản, hạn chứng chỉ.

**Hay hỏng:** mất khóa ký cập nhật là mất đường tới người dùng cũ; hướng dẫn người dùng tắt cảnh báo bảo mật; cập nhật ép khi đang làm việc.

**Cần người quyết:** mua chứng chỉ và phát hành bản chính thức.

## Nguồn và giới hạn

Syncthing, RustDesk, Homepage, Electron đọc ngày 27/12/2026; hướng dẫn CISA (6/2023) đọc bản PDF phần khuyến nghị. Trang chứng thực của Apple không trả nội dung nên không trích. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo.

Chi tiết: [mục 35](../35-desktop-productivity-apps/README.md), [mục 36](../36-self-hosting-homelab/README.md). Quyền quản trị máy chủ: [bảo mật mục 10](09-bao-mat-chi-tiet.md#10-quyền-quản-trị-và-truy-cập-máy-chủ).
