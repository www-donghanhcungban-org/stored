<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Làm đẹp, spa, salon, mỹ phẩm (1 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Glow Labs: website tiệm chăm sóc da MERN với luồng đặt lịch, add-on và biểu mẫu đồng ý (6/10)

**Là khuôn chuẩn cho:** website spa/tiệm chăm sóc da thật: trang chủ minh họa kệ mỹ phẩm động, danh sách liệu trình, chọn ngày giờ, giỏ hàng add-on, thanh toán, khu khách hàng và quản trị lịch

[liên kết](https://github.com/amamenko/GlowLabs) · `amamenko/GlowLabs` · license: MIT (LICENSE: Copyright 2021 Avraham Mamenko) · ★ 131 (2026-12-18) · đọc mã tại `d93271c6`

**Vì sao hay:**

- README mô tả bối cảnh thật: tiệm nhỏ thay Square Appointments và WaiverForever bằng ứng dụng MERN tự dựng gồm đặt lịch, quản lý khách/nhân viên và POS, có bản demo và video.
- components/availability/AvailabilityRouter.js tách luồng thành hai bước route con: chọn ngày (Availability) rồi giờ ưa thích (/timepreference); cây thư mục còn có shopping\_cart, add\_ons, checkout và admin/AdminSchedule.
- Trang chủ components/landing\_page/LandingPage.js dựng splash minh họa gồm kệ trên/kệ dưới với các món (kem, chai, gương, cây) chuyển động bằng react-spring; mỗi liệu trình và add-on (GuaSha, LEDTherapy, Microcurrent...) là một thư mục component riêng.
- Khu tài khoản có hồ sơ khách với biểu mẫu đồng ý nhiều trang (ConsentForm Page1..7) và quy trình chăm sóc da sáng/tối.

**Học được:**

- Chia luồng đặt lịch thành các bước route rõ ràng: ngày, giờ, add-on, thanh toán, xác nhận.
- Mô hình add-on dạng thẻ có thông báo thêm/gỡ độc lập cho dịch vụ spa.
- Biểu mẫu đồng ý/tiền sử da nhiều trang cho dịch vụ có rủi ro sức khỏe.
- Minh họa thương hiệu bằng các món đồ thật (kệ mỹ phẩm) thay ảnh stock.

**Cách áp dụng:** Đọc README.md, Client/src/components/availability/AvailabilityRouter.js và landing\_page/LandingPage.js; đối chiếu cây components/checkout và admin. Dùng luồng đặt lịch + add-on cho spa hoặc salon.

**Tránh/giới hạn:** Giao diện cũ (React class/Redux, react-spring renderprops, mỗi action một tệp) và hoạt ảnh TopAnimationTopShelf.js đặt vị trí bằng phần trăm cứng theo từng mốc độ rộng và theo Safari, khó bảo trì và không responsive thật. Logo, tên và ảnh Glow Labs không sao chép; nội dung biểu mẫu đồng ý mang tính pháp lý/y tế riêng của tiệm. Chỉ đọc phần khách đặt lịch, chưa đọc server GraphQL.

Điểm: nổi tiếng 0/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE.txt`, `README.md`, `Client/src/components/availability/AvailabilityRouter.js`, `Client/src/components/landing_page/LandingPage.js`, `Client/src/components/landing_page/TopAnimationTopShelf.js`.

Nguồn ghim: [README.md](<https://github.com/amamenko/GlowLabs/blob/d93271c699e569627987a560bf89e3e2f8ff61a3/README.md>), [Client/src/components/availability/AvailabilityRouter.js](<https://github.com/amamenko/GlowLabs/blob/d93271c699e569627987a560bf89e3e2f8ff61a3/Client/src/components/availability/AvailabilityRouter.js>), [Client/src/components/landing\_page/LandingPage.js](<https://github.com/amamenko/GlowLabs/blob/d93271c699e569627987a560bf89e3e2f8ff61a3/Client/src/components/landing_page/LandingPage.js>), [Client/src/components/landing\_page/TopAnimationTopShelf.js](<https://github.com/amamenko/GlowLabs/blob/d93271c699e569627987a560bf89e3e2f8ff61a3/Client/src/components/landing_page/TopAnimationTopShelf.js>).
