<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Dịch vụ địa phương, doanh nghiệp nhỏ (2 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## GymWebsite: landing phòng tập một trang thuần HTML/CSS với hero, lớp học, lịch học dạng bảng và bảng giá ba gói (7/10)

**Là khuôn chuẩn cho:** khuôn trang phòng tập/gym nhỏ: header cố định đen-đỏ, hero, giới thiệu, dịch vụ, lớp học, banner kêu gọi, lịch tuần, thư viện ảnh, bảng giá gói tháng và liên hệ

[liên kết](https://github.com/mian-ali/GymWebsite) · `mian-ali/GymWebsite` · license: MIT (LICENCE.md, Copyright 2021 Ali Ahmad) · ★ 142 (2026-12-18) · đọc mã tại `be586430`

**Vì sao hay:**

- index.html có chuỗi section cố định: home, about, service, classes, start-today, schedule, gallery, price-package, contact; hiệu ứng vào khung gán bằng lớp wow (flash, slideInLeft/Right, bounceInUp) kèm data-wow-delay.
- Lịch học (section schedule) là bảng .table gồm ngày, giờ, tên lớp và phòng; bảng giá gồm ba hộp có price-tag ($59/$69 mỗi tháng) và danh sách quyền lợi (wifi, tháng một, không giới hạn giờ, phòng thay đồ) kèm nút Join Now.
- css/style.css (942 dòng) dùng phông Oswald, header fixed nền #000 với màu nhấn đỏ #c11325 và menu trượt từ phải (translateX(100%) → 0), có ba mốc responsive 991/767/550px.
- README tóm tắt phần: HOME, ABOUT, SERVICES, CLASSES, SCHEDULE, PRICE; LEARN.md ghi đây khởi đầu là dự án học đường gắn với một ứng dụng thể hình.

**Học được:**

- Thứ tự section của trang phòng tập: lớp học → lịch → bảng giá → liên hệ, mỗi mục là một lý do để đăng ký.
- Bảng giá ba gói rõ giá/tháng và quyền lợi, nút hành động lặp ở mỗi gói.
- Lịch tuần trình bày bằng bảng đơn giản dễ chỉnh tay.

**Cách áp dụng:** Đọc index.html và css/style.css. Dùng thứ tự section và bảng giá cho phòng tập, yoga, võ thuật hoặc câu lạc bộ có lịch lớp; thay màu nhấn, ảnh và nội dung.

**Tránh/giới hạn:** Mẫu đơn giản, chất lượng mã ở mức học tập (CSS nhập phông qua @import, nhiều chữ Lorem Ipsum, link nút trống). Nguồn ảnh trong images/ không rõ nên không sao chép ảnh. Thư viện wow.min.js và animate.css là mã bên thứ ba có giấy phép riêng.

Điểm: nổi tiếng 1/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `README.md`, `LEARN.md`, `LICENCE.md`, `index.html`, `css/style.css`.

Nguồn ghim: [README.md](<https://github.com/mian-ali/GymWebsite/blob/be586430be5136954ec574dbae2c4d0fc6f5ca48/README.md>), [LEARN.md](<https://github.com/mian-ali/GymWebsite/blob/be586430be5136954ec574dbae2c4d0fc6f5ca48/LEARN.md>), [index.html](<https://github.com/mian-ali/GymWebsite/blob/be586430be5136954ec574dbae2c4d0fc6f5ca48/index.html>), [css/style.css](<https://github.com/mian-ali/GymWebsite/blob/be586430be5136954ec574dbae2c4d0fc6f5ca48/css/style.css>).

## Orion-Ink: site studio xăm cuộn điện ảnh React + GSAP + WebGL, nạp trễ các section và tự giảm hiệu ứng theo cấu hình máy (5/10)

**Là khuôn chuẩn cho:** khuôn site tiệm/studio có thương hiệu mạnh: hero video sang shader WebGL, phần tác phẩm, đặt lịch hai bước bằng modal, chân trang; hiệu năng có ngân sách theo hạng máy

[liên kết](https://github.com/VedantGupta19402/Orion-Ink) · `VedantGupta19402/Orion-Ink` · license: Không có LICENSE (mọi quyền được giữ) · ★ 18 (2026-12-18) · đọc mã tại `ae5cbbe2`

**Vì sao hay:**

- README mô tả bốn section (Hero, Work, Booking, Archive), chọn stack React 19 + Vite + Tailwind 4 + GSAP ScrollTrigger + Lenis + React Three Fiber với shader GLSL tự viết, và ghi sơ đồ thư mục src/.
- src/App.jsx nạp Section1 và Section2 ngay, còn Section3/Section4 qua lazyWithPreload và DeferredSection với rootMargin 1200px/1400px và placeholder min-h cố định, nên chỉ mount khi người dùng sắp cuộn tới.
- src/lib/performance.js quy hồ sơ thiết bị (cảm ứng, bộ nhớ, số lõi, viewport) thành thông số: maxDpr, webglDpr, webglSegments (128/176/256), noiseFps, cursorEnabled; Lenis cũng chỉnh touchMultiplier theo isLowEnd.
- Section3/BookingModal.jsx là modal đặt lịch hai bước (chọn ngày, chọn giờ từ 10:00 AM đến 5:00 PM) có hoạt ảnh GSAP vào/ra, và SiteNotice.jsx là toast phát qua sự kiện window thay cho một store chung.

**Học được:**

- Hiệu ứng nặng nên có ngân sách theo hạng thiết bị, giảm DPR, số phân đoạn và FPS cho máy yếu.
- Section dưới màn hình nạp trễ, giữ chỗ bằng chiều cao để không giật bố cục.
- Luồng đặt lịch ngắn (ngày, giờ, xác nhận) trong modal để hành động chính của tiệm luôn gần.

**Cách áp dụng:** Đọc README.md, src/App.jsx, src/lib/performance.js và src/components/Section3/BookingModal.jsx. Dùng ý tưởng nạp trễ + hồ sơ hiệu năng cho studio, salon, tiệm có hình ảnh mạnh; thay shader, phông và nội dung.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách tổ chức, không sao chép mã, shader, nội dung hay asset. Ít sao (18); hiệu ứng WebGL và grain nặng, cần tự đánh giá truy cập và hiệu năng trước khi dùng.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `src/App.jsx`, `src/lib/performance.js`, `src/components/DeferredSection.jsx`, `src/components/Section3/BookingModal.jsx`, `src/components/SiteNotice.jsx`, `src/index.css`.

Nguồn ghim: [README.md](<https://github.com/VedantGupta19402/Orion-Ink/blob/ae5cbbe2a573dd75fda8bca5019ca431007c7dc1/README.md>), [src/App.jsx](<https://github.com/VedantGupta19402/Orion-Ink/blob/ae5cbbe2a573dd75fda8bca5019ca431007c7dc1/src/App.jsx>), [src/lib/performance.js](<https://github.com/VedantGupta19402/Orion-Ink/blob/ae5cbbe2a573dd75fda8bca5019ca431007c7dc1/src/lib/performance.js>), [src/components/DeferredSection.jsx](<https://github.com/VedantGupta19402/Orion-Ink/blob/ae5cbbe2a573dd75fda8bca5019ca431007c7dc1/src/components/DeferredSection.jsx>), [src/components/Section3/BookingModal.jsx](<https://github.com/VedantGupta19402/Orion-Ink/blob/ae5cbbe2a573dd75fda8bca5019ca431007c7dc1/src/components/Section3/BookingModal.jsx>), [src/components/SiteNotice.jsx](<https://github.com/VedantGupta19402/Orion-Ink/blob/ae5cbbe2a573dd75fda8bca5019ca431007c7dc1/src/components/SiteNotice.jsx>), [src/index.css](<https://github.com/VedantGupta19402/Orion-Ink/blob/ae5cbbe2a573dd75fda8bca5019ca431007c7dc1/src/index.css>).
