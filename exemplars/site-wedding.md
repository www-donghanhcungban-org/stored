<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Cưới hỏi, sự kiện cá nhân (5 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## wedding-website: trang cưới một trang kiểu hero toàn màn, lịch sự kiện, bản đồ, RSVP có mã mời ghi thẳng vào Google Sheets (8/10)

**Là khuôn chuẩn cho:** khuôn trang cưới tĩnh chạy miễn phí: hero có điều hướng, lời mời, mốc sự kiện, ảnh đính hôn, video nền, bản đồ, RSVP gửi dữ liệu sang Google Apps Script, nút thêm vào lịch

[liên kết](https://github.com/rampatra/wedding-website) · `rampatra/wedding-website` · license: GPL-3.0 (LICENSE: GNU General Public License v3) · ★ 1.859 (2026-12-18) · đọc mã tại `ee75a270`

**Vì sao hay:**

- index.html chia section theo thứ tự hero, invitation, intro, events, instagram, eng-pics, video-bg, map, rsvp; hiệu ứng vào khung gán bằng lớp wp1..wp8 qua jQuery Waypoints (fadeInLeft/Right/Up khi cuộn tới 75%).
- sass/partials/\_colors.scss gom biến màu (nền section sáng #fff / nhạt #f8f9fd, nhấn vàng #e8ca6f, đường kẻ #E6E9EA) và sass/styles.scss 900 dòng biên dịch bằng gulp thành styles.min.css.
- js/scripts.js xử lý biểu mẫu RSVP: kiểm mã mời bằng băm MD5 phía client, rồi $.post tới Google Apps Script để ghi hàng vào Google Sheets, cuối cùng mở modal cảm ơn có nút Add to Calendar.
- README liệt kê chủ đích: lưu RSVP bằng Google Sheets, email cảnh báo khi có người xác nhận, nút đặt Uber, video venue; không cần máy chủ hay cơ sở dữ liệu, host bằng GitHub Pages.

**Học được:**

- Trang cưới không backend: biểu mẫu gửi vào Google Sheets qua Apps Script thay cho máy chủ riêng.
- Mã mời giúp giới hạn người trả lời RSVP, nhưng băm phía client chỉ là rào mềm, cần kiểm ở nơi nhận dữ liệu.
- Thứ tự section của trang cưới: lời mời, sự kiện theo mốc, ảnh, bản đồ, RSVP.

**Cách áp dụng:** Đọc index.html, sass/partials/\_colors.scss, js/scripts.js và gulpfile.js. Dùng thứ tự section và luồng RSVP cho thiệp cưới, tiệc, lễ kỷ niệm tĩnh.

**Tránh/giới hạn:** GPL-3.0 là giấy phép copyleft: dùng mã cho dự án phát hành lại phải theo GPL, nên thường chỉ tham khảo bố cục, không sao chép mã. Mã mời và URL Apps Script đang nằm trong js/scripts.js, không đưa bí mật vào mã phía client; stack cũ (Bootstrap 3.3.1, jQuery 1.11.2, gulp); ảnh và nội dung đám cưới là của tác giả.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `README.md`, `LICENSE`, `index.html`, `sass/partials/_colors.scss`, `js/scripts.js`, `gulpfile.js`.

Nguồn ghim: [README.md](<https://github.com/rampatra/wedding-website/blob/ee75a270e460436935f9a3a931c4e1d6621153d6/README.md>), [index.html](<https://github.com/rampatra/wedding-website/blob/ee75a270e460436935f9a3a931c4e1d6621153d6/index.html>), [sass/partials/\_colors.scss](<https://github.com/rampatra/wedding-website/blob/ee75a270e460436935f9a3a931c4e1d6621153d6/sass/partials/_colors.scss>), [js/scripts.js](<https://github.com/rampatra/wedding-website/blob/ee75a270e460436935f9a3a931c4e1d6621153d6/js/scripts.js>), [gulpfile.js](<https://github.com/rampatra/wedding-website/blob/ee75a270e460436935f9a3a931c4e1d6621153d6/gulpfile.js>).

## undangan: thiệp cưới online HTML/Bootstrap có màn chào theo tên khách, đếm ngược, sáng/tối tự động, nhạc nền và lời chúc (8/10)

**Là khuôn chuẩn cho:** khuôn thiệp cưới một trang: màn mở thiệp ghi tên khách từ tham số URL, đếm ngược ngày cưới, thư viện ảnh, mừng cưới (chuyển khoản/QRIS), sổ lời chúc có xác nhận tham dự

[liên kết](https://github.com/dewanakl/undangan) · `dewanakl/undangan` · license: MIT (LICENSE, Copyright 2023 dewana_kl) · ★ 831 (2026-12-18) · đọc mã tại `99e7c2d1`

**Vì sao hay:**

- index.html dựng theo các section nối tiếp (home, bride, wedding-date, gallery, quà mừng, comment) với data-aos fade-right/left/down cho từng khối; mỗi thẻ quà (chuyển khoản, QRIS, địa chỉ nhận quà) là một collapse Bootstrap.
- css/common.css và css/guest.css gắn giao diện theo html[data-bs-theme] (dark/light) cho navbar mờ (backdrop-filter: blur), nút nổi trong suốt, lớp bg-theme-auto/text-theme-auto; chữ trang trí dùng .font-esthetic (Sacramento) tách khỏi chữ thân Josefin Sans.
- js/common/theme.js giữ bảng đổi màu meta theme-color giữa sáng/tối và chế độ auto theo hệ điều hành; js/common/language.js ánh xạ ngôn ngữ trình duyệt sang mã quốc gia cho 18 ngôn ngữ.
- js/app/guest/guest.js tách module theo vai (video, image, audio, progress, comment) và đếm ngược tính bằng khoảng cách tới data-time ở body, cập nhật căn theo giây tròn.

**Học được:**

- Màn chào ghi tên khách lấy từ tham số URL biến mỗi liên kết gửi đi thành một thiệp riêng.
- Thiệp cưới tách theo từng khối cuộn dọc, mỗi khối một việc (cặp đôi, ngày giờ, ảnh, mừng cưới, lời chúc).
- Hỗ trợ sáng/tối và nhiều ngôn ngữ ngay trong thiệp, kèm preloader có thanh tiến trình cho ảnh/video/nhạc.

**Cách áp dụng:** Đọc index.html, css/guest.css, js/app/guest/guest.js và js/common/theme.js. Dùng cho thiệp cưới, thiệp sinh nhật hay lễ kỷ niệm: giữ khối mở thiệp theo tên khách, đếm ngược, mừng cưới và sổ lời chúc; thay ảnh, phông, văn bản.

**Tránh/giới hạn:** Ảnh trong dự án lấy từ Pixabay (README ghi nguồn) nên kiểm lại điều khoản từng ảnh, không sao chép ảnh hay nhạc nền mẫu. Tính năng lời chúc cần backend riêng (data-url, data-key) hoặc dịch vụ thử; README cảnh báo nhánh phiên bản 4 còn đang phát triển, nên bám bản 3.14.0.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `README.md`, `index.html`, `css/common.css`, `css/guest.css`, `js/app/guest/guest.js`, `js/common/theme.js`, `js/common/language.js`, `LICENSE`.

Nguồn ghim: [README.md](<https://github.com/dewanakl/undangan/blob/99e7c2d141858455a96ed1af58a129cea002c3b0/README.md>), [index.html](<https://github.com/dewanakl/undangan/blob/99e7c2d141858455a96ed1af58a129cea002c3b0/index.html>), [css/common.css](<https://github.com/dewanakl/undangan/blob/99e7c2d141858455a96ed1af58a129cea002c3b0/css/common.css>), [css/guest.css](<https://github.com/dewanakl/undangan/blob/99e7c2d141858455a96ed1af58a129cea002c3b0/css/guest.css>), [js/app/guest/guest.js](<https://github.com/dewanakl/undangan/blob/99e7c2d141858455a96ed1af58a129cea002c3b0/js/app/guest/guest.js>), [js/common/theme.js](<https://github.com/dewanakl/undangan/blob/99e7c2d141858455a96ed1af58a129cea002c3b0/js/common/theme.js>), [js/common/language.js](<https://github.com/dewanakl/undangan/blob/99e7c2d141858455a96ed1af58a129cea002c3b0/js/common/language.js>).

## sakeenah: nền tảng thiệp cưới React + Vite + Tailwind v4 nhiều đám cưới trên một bản triển khai, có hệ chuyển động dùng chung và i18n (8/10)

**Là khuôn chuẩn cho:** khuôn thiệp cưới dạng ứng dụng: cấu hình mỗi đám cưới là dữ liệu (tên, lịch từng nghi lễ, bản đồ), trang theo tính năng, lời chúc lưu cơ sở dữ liệu, chuyển động giảm theo reduced-motion

[liên kết](https://github.com/sakeenah-wedding/template) · `sakeenah-wedding/template` · license: Apache-2.0 (LICENSE: Apache License Version 2.0, Copyright 2024-present mrofisr) · ★ 220 (2026-12-18) · đọc mã tại `eab94c07`

**Vì sao hay:**

- src/config/config.js gom toàn bộ nội dung một đám cưới thành một object có chú thích từng khoá (tiêu đề, tên hai bên, ngày, maps\_embed, agenda gồm nhiều nghi lễ với giờ bắt đầu/kết thúc), nên đổi thiệp chỉ cần đổi dữ liệu.
- src/lib/motion.js là nguồn duy nhất cho thời lượng (fast 0.2, base 0.5, slow 0.8), easing và các preset fade/fadeUp/scaleIn; hook useMotionPreset thu về chỉ còn độ mờ khi người dùng bật reduced motion.
- src/features/ chia theo tính năng (invitation, events, gifts, location, wishes), hero.jsx đếm ngược và lấy tên khách từ localStorage; src/lib/i18n.jsx tra khoá dạng 'hero.days' trong locales en.json/id.json.
- src/index.css khai báo @theme inline ánh xạ token ngữ nghĩa (--color-background, --color-primary, --color-border...) với phông Outfit và Instrument Serif; phía server, wishes.schema.js dùng zod giới hạn tên 100 ký tự, lời chúc 500 ký tự và enum ATTENDING/NOT\_ATTENDING/MAYBE.

**Học được:**

- Đặt mọi thời lượng, easing và preset chuyển động vào một module dùng chung, kèm nhánh reduced-motion.
- Tách nội dung đám cưới ra cấu hình để một mã nguồn phục vụ nhiều thiệp.
- Kiểm dữ liệu lời chúc/RSVP bằng schema ở server, không tin biểu mẫu phía client.

**Cách áp dụng:** Đọc src/config/config.js, src/features/invitation/components/hero.jsx, src/lib/motion.js và src/index.css. Dùng cho dịch vụ thiệp cưới hoặc sự kiện có nhiều khách hàng; thay token, phông và văn bản.

**Tránh/giới hạn:** Giao diện hướng thiệp cưới Hồi giáo (ngữ cảnh văn hoá Indonesia): kiểm lại nội dung, câu chữ và hình ảnh trước khi dùng cho thị trường khác, không sao chép ảnh hay chữ mẫu. Cần PostgreSQL và Hono phía sau, chưa đọc phần triển khai Cloudflare Workers.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `README.md`, `LICENSE`, `src/config/config.js`, `src/features/invitation/components/hero.jsx`, `src/lib/motion.js`, `src/lib/i18n.jsx`, `src/index.css`, `src/server/features/wishes/wishes.schema.js`.

Nguồn ghim: [README.md](<https://github.com/sakeenah-wedding/template/blob/eab94c072d818f2627bf75e2456d88816da5eeff/README.md>), [src/config/config.js](<https://github.com/sakeenah-wedding/template/blob/eab94c072d818f2627bf75e2456d88816da5eeff/src/config/config.js>), [src/features/invitation/components/hero.jsx](<https://github.com/sakeenah-wedding/template/blob/eab94c072d818f2627bf75e2456d88816da5eeff/src/features/invitation/components/hero.jsx>), [src/lib/motion.js](<https://github.com/sakeenah-wedding/template/blob/eab94c072d818f2627bf75e2456d88816da5eeff/src/lib/motion.js>), [src/lib/i18n.jsx](<https://github.com/sakeenah-wedding/template/blob/eab94c072d818f2627bf75e2456d88816da5eeff/src/lib/i18n.jsx>), [src/index.css](<https://github.com/sakeenah-wedding/template/blob/eab94c072d818f2627bf75e2456d88816da5eeff/src/index.css>), [src/server/features/wishes/wishes.schema.js](<https://github.com/sakeenah-wedding/template/blob/eab94c072d818f2627bf75e2456d88816da5eeff/src/server/features/wishes/wishes.schema.js>).

## simple-wedding-invitation: landing thiệp cưới Bulma với hero phủ lớp màu, đếm ngược, giờ giấc, bản đồ và nút WhatsApp xác nhận (7/10)

**Là khuôn chuẩn cho:** khuôn thiệp cưới một trang nhỏ gọn: hero có lớp phủ màu hồng và tiêu đề viết tay nghiêng, đếm ngược, thời gian và địa điểm, thông tin cặp đôi, xác nhận tham dự qua WhatsApp

[liên kết](https://github.com/retros-id/simple-wedding-invitation) · `retros-id/simple-wedding-invitation` · license: MIT (LICENSE, Copyright 2020 Daeng M. Feisal) · ★ 310 (2026-12-18) · đọc mã tại `fc084ab1`

**Vì sao hay:**

- index.html có các section hero, regular-section, Waktu (thời gian), lokasi (địa điểm), tentang-pasangan (về cặp đôi) và rsvp; RSVP chỉ là hai nút liên kết api.whatsapp.com kèm sẵn nội dung tin nhắn, không cần backend.
- css/menikah.css phủ lớp linear-gradient màu #996E6D (65% trong suốt) lên ảnh hero với background-attachment: fixed, tiêu đề dùng Rouge Script cỡ 5rem xoay -2deg, chữ thân Raleway.
- Hero chứa ngay danh sách đếm ngược Hari/Jam/Menit/Detik; js/menikah.js chỉ lo burger menu, cuộn mượt tới neo và nút lên đầu trang, nên tổng JS tự viết dưới 60 dòng.
- README ghi rõ các phần: thông tin chính, đếm ngược, giờ và nơi, thêm vào Google Calendar, chỉ đường Google Maps, nhắn WhatsApp; host trên Netlify.

**Học được:**

- Thiệp cưới không cần backend: xác nhận tham dự đi qua liên kết WhatsApp có nội dung dựng sẵn.
- Lớp phủ màu trên ảnh nền cố định cho hero đọc được chữ dù đổi ảnh.
- Một cặp phông (chữ viết tay cho tiêu đề, sans cho thân) đủ tạo cá tính cho thiệp.

**Cách áp dụng:** Đọc index.html, css/menikah.css và js/menikah.js. Dùng bố cục hero + đếm ngược + địa điểm + RSVP cho thiệp cưới hoặc tiệc đơn giản; đổi màu nhấn và ảnh hero.

**Tránh/giới hạn:** Còn nhiều phần giữ chỗ trong mã (ngày đếm ngược 2020 viết cứng trong script nhúng, tên [Nama Tempat]), cần sửa khi dùng. Ảnh hero lấy từ picsum, hoa văn Freepik ghi trong README, không sao chép ảnh hay vector. Dùng Bulma/jQuery bản cũ.

Điểm: nổi tiếng 1/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `README.md`, `LICENSE`, `index.html`, `css/menikah.css`, `js/menikah.js`.

Nguồn ghim: [README.md](<https://github.com/retros-id/simple-wedding-invitation/blob/fc084ab1bd3de79b1614d49128fc5e0461ce7c33/README.md>), [index.html](<https://github.com/retros-id/simple-wedding-invitation/blob/fc084ab1bd3de79b1614d49128fc5e0461ce7c33/index.html>), [css/menikah.css](<https://github.com/retros-id/simple-wedding-invitation/blob/fc084ab1bd3de79b1614d49128fc5e0461ce7c33/css/menikah.css>), [js/menikah.js](<https://github.com/retros-id/simple-wedding-invitation/blob/fc084ab1bd3de79b1614d49128fc5e0461ce7c33/js/menikah.js>).

## wedding-invitation-website: thiệp cưới HTML/CSS/JS thuần có hero ảnh chạy parallax, dòng thời gian nghi lễ và hiện dần khi cuộn (7/10)

**Là khuôn chuẩn cho:** khuôn thiệp cưới một trang thuần HTML/CSS/JS: tiêu đề cỡ lớn, hero ảnh cuộn ngang theo parallax, dòng thời gian nghi lễ, mục du lịch và lưu trú, lời hứa, hiện dần khi cuộn

[liên kết](https://github.com/archakNath/wedding-invitation-website) · `archakNath/wedding-invitation-website` · license: MIT (LICENSE, Copyright 2022 Archak Nath) · ★ 72 (2026-12-18) · đọc mã tại `1b549022`

**Vì sao hay:**

- index.html điều hướng bằng neo (OUR STORY, TRAVEL & STAY, PROMISES), menu di động chỉ dùng checkbox#check và nhãn, đóng menu qua hàm myFunction() đặt lại checked.
- style.css khai báo biến :root (--h1-size: 7rem, --horizontal-margin-spacing: 6rem, hai mức xám) và dùng phông Cinzel/Quicksand; lớp .reveal/.reveal.active tạo hiệu ứng hiện dần.
- main.js làm parallax bằng cách nghe scroll rồi gán backgroundPositionX/Y theo window.pageYOffset nhân hệ số, và reveal() so getBoundingClientRect().top với chiều cao cửa sổ trừ 150px để thêm lớp active.
- README nêu mẫu Wix làm cảm hứng, ảnh lưu Firebase Storage, bố cục responsive và nút hover; toàn bộ chỉ ba file HTML, CSS, JS.

**Học được:**

- Hiện dần khi cuộn có thể làm bằng một hàm nhỏ so vị trí phần tử với chiều cao cửa sổ, không cần thư viện.
- Điều hướng di động bằng checkbox + nhãn không cần JS cho phần mở menu.
- Dòng thời gian nghi lễ (ceremony, reception) cho thiệp có nhiều sự kiện.

**Cách áp dụng:** Đọc index.html, style.css và main.js. Dùng làm xuất phát cho thiệp cưới tĩnh rất nhẹ; thay phông, màu và ảnh.

**Tránh/giới hạn:** Hệ số parallax trong main.js trừ cố định 3100 và 4800 px nên vỡ khi đổi độ dài trang; ảnh lấy từ Firebase của tác giả và theo mẫu Wix, không sao chép ảnh hay bố cục chi tiết của mẫu Wix.

Điểm: nổi tiếng 1/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `README.md`, `LICENSE`, `index.html`, `style.css`, `main.js`.

Nguồn ghim: [README.md](<https://github.com/archakNath/wedding-invitation-website/blob/1b549022cf61c1ac4a9092fa65d5bc615b2de3bd/README.md>), [index.html](<https://github.com/archakNath/wedding-invitation-website/blob/1b549022cf61c1ac4a9092fa65d5bc615b2de3bd/index.html>), [style.css](<https://github.com/archakNath/wedding-invitation-website/blob/1b549022cf61c1ac4a9092fa65d5bc615b2de3bd/style.css>), [main.js](<https://github.com/archakNath/wedding-invitation-website/blob/1b549022cf61c1ac4a9092fa65d5bc615b2de3bd/main.js>).
