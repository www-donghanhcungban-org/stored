<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Y tế, phòng khám, nha khoa (2 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Doclab: landing bệnh viện/phòng khám HTML/CSS/JS với tab, thẻ chuyên khoa và hiện dần khi cuộn (7/10)

**Là khuôn chuẩn cho:** khuôn landing phòng khám nhiều chuyên khoa: hero nền ảnh, dịch vụ, giới thiệu có tab, duyệt theo chuyên khoa, bài viết, footer

[liên kết](https://github.com/codewithsadee/doclab) · `codewithsadee/doclab` · license: MIT (LICENSE: Copyright 2022 Sadee) · ★ 137 (2026-12-18) · đọc mã tại `2e80bf4b`

**Vì sao hay:**

- index.html dùng section có aria-label hoặc aria-labelledby (hero, service, about-label, listing-label, blog) và tiêu đề rõ như "Browse by specialist".
- style.css đặt token trong :root: bảng màu xanh teal (verdigris, midnight-green, ming), font Oswald cho tiêu đề và Rubik cho thân, thang headline-lg/md/sm, --section-padding 120px, --radius-12.
- Thẻ chuyên khoa .listing-card viền 2px màu nhạt đổi sang verdigris khi hover/focus-visible; tab ở khối about đổi nền .tab-btn.active; thẻ blog trượt lớp phủ bằng ::after khi hover/focus-within.
- script.js (93 dòng) hiện dần phần tử có data-reveal (left/right/bottom) bằng getBoundingClientRect so với innerHeight/1.15, CSS tương ứng dịch translateX/Y 50px rồi về 0.

**Học được:**

- Dùng :focus-visible và :focus-within song song với :hover để thẻ thân thiện bàn phím.
- Hiệu ứng reveal chỉ bằng data-attribute + một hàm cuộn nhỏ, dễ thay bằng IntersectionObserver.
- Màu xanh teal trên nền sáng gợi cảm giác sạch/y tế; cặp Oswald + Rubik tạo phân cấp.

**Cách áp dụng:** Đọc index.html (section listing), assets/css/style.css (khối CUSTOM PROPERTY, .listing-card, [data-reveal]) và assets/js/script.js. Dùng cho trang phòng khám đa khoa hoặc đặt lịch theo chuyên khoa; thay nội dung và ảnh.

**Tránh/giới hạn:** Ảnh và logo Doclab là tài sản riêng của tác giả, không sao chép thương hiệu hay ảnh. Hàm reveal chạy trên mọi sự kiện scroll (chưa throttle, chưa tôn trọng prefers-reduced-motion); không có form đặt lịch thật; nội dung mẫu; tên màu kiểu "middle-blue-green\_40" khó bảo trì.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `index.html`, `assets/css/style.css`, `assets/js/script.js`.

Nguồn ghim: [index.html](<https://github.com/codewithsadee/doclab/blob/2e80bf4bda924222a785cb8ac1a0c3217d7de61e/index.html>), [assets/css/style.css](<https://github.com/codewithsadee/doclab/blob/2e80bf4bda924222a785cb8ac1a0c3217d7de61e/assets/css/style.css>), [assets/js/script.js](<https://github.com/codewithsadee/doclab/blob/2e80bf4bda924222a785cb8ac1a0c3217d7de61e/assets/js/script.js>).

## Hospital-Website: landing bệnh viện React + TypeScript + Tailwind, dữ liệu trong Consts (5/10)

**Là khuôn chuẩn cho:** landing bệnh viện một trang: header/điều hướng, giới thiệu có số liệu, dịch vụ, bác sĩ, đánh giá, footer, dựng bằng Vite

[liên kết](https://github.com/RomanLetodiani/Hospital-Website) · `RomanLetodiani/Hospital-Website` · license: Không có LICENSE (mọi quyền được giữ) · ★ 22 (2026-12-18) · đọc mã tại `accc81f2`

**Vì sao hay:**

- src/Components/Main/Main.tsx ghép bốn khối Home, Services, Doctors, Reviews trong một container m-auto max-w-[1250px] px-5 md:px-16.
- SectionWrapper.tsx là component 10 dòng bọc mỗi section bằng id và pt-24 md:pt-32, bảo đảm khoảng cách và neo điều hướng đồng nhất.
- Shared/Consts.ts gom dữ liệu: danh sách link, số liệu (500+ bác sĩ, 20k+ bệnh nhân, 24/7 cấp cứu), chuyên khoa, bác sĩ, đánh giá; tailwind.config.js định primary #128ef3, secondary #75c6fc, background #f7f7f7 và breakpoint riêng xs..xl.
- Hooks/useMediaQuery.ts là hook matchMedia nhỏ dùng để đổi bố cục theo kích thước màn hình trong JS.

**Học được:**

- Bọc section bằng một SectionWrapper để thống nhất khoảng cách và id neo.
- Tách dữ liệu (chuyên khoa, bác sĩ, số liệu) khỏi giao diện để đổi nội dung bệnh viện nhanh.
- Đặt tên token màu theo vai (primary, secondary, background) trong tailwind.config.js.

**Cách áp dụng:** Đọc src/Components/Main/Main.tsx, SectionWrapper.tsx, Shared/Consts.ts và tailwind.config.js. Dùng làm khung landing phòng khám nhỏ; thêm form đặt lịch và trang chi tiết bác sĩ.

**Tránh/giới hạn:** Repo không có LICENSE nên chỉ tham khảo bố cục, không sao chép mã, ảnh bác sĩ hay logo. Mới là landing một trang, chưa có đặt lịch, đa ngôn ngữ, SEO hay kiểm thử; useMediaQuery gắn listener resize không dùng addEventListener change của MediaQueryList.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `src/Components/Main/Main.tsx`, `src/Components/Main/SectionWrapper.tsx`, `src/Components/Shared/Consts.ts`, `tailwind.config.js`, `src/Hooks/useMediaQuery.ts`.

Nguồn ghim: [src/Components/Main/Main.tsx](<https://github.com/RomanLetodiani/Hospital-Website/blob/accc81f2c74b34e96ba435977bc599c4ff50e9e3/src/Components/Main/Main.tsx>), [src/Components/Main/SectionWrapper.tsx](<https://github.com/RomanLetodiani/Hospital-Website/blob/accc81f2c74b34e96ba435977bc599c4ff50e9e3/src/Components/Main/SectionWrapper.tsx>), [src/Components/Shared/Consts.ts](<https://github.com/RomanLetodiani/Hospital-Website/blob/accc81f2c74b34e96ba435977bc599c4ff50e9e3/src/Components/Shared/Consts.ts>), [tailwind.config.js](<https://github.com/RomanLetodiani/Hospital-Website/blob/accc81f2c74b34e96ba435977bc599c4ff50e9e3/tailwind.config.js>).
