<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Trò chơi, esports (5 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## GameHive: landing esports một trang HTML/CSS/JS thuần với khung cắt góc clip-path (7/10)

**Là khuôn chuẩn cho:** khuôn landing esports/giải đấu: hero, lịch trận sắp tới dạng thẻ hai đội, tin tức, chân trang; không phụ thuộc framework

[liên kết](https://github.com/codingstella/Gaming-website) · `codingstella/Gaming-website` · license: MIT · ★ 126 (2026-12-18) · đọc mã tại `01b0aaba`

**Vì sao hay:**

- assets/css/style.css (1104 dòng) chia mục bằng chú thích #CUSTOM PROPERTY, #RESET, #REUSED STYLE, #HEADER, #HERO, #UPCOMING, #NEWS, #FOOTER, #MEDIA QUERIES; :root khai báo màu HSL (--bg-purple, --bg-oxford-blue), cỡ chữ --fontSize-1..8, --section-spacing, --transition-1/2.
- Bộ --clip-path-1..9 (polygon) dùng lại cho nút, thẻ trận (.upcoming-card.left/right .card-meta) và chân trang, tạo nét góc vát đặc trưng game mà không cần ảnh nền.
- script.js (121 dòng) dùng thuộc tính data-\* làm móc: data-reveal (left/right/bottom) + lớp .revealed khi getBoundingClientRect().top < innerHeight/1.1; data-btn lưu toạ độ chuột vào --top/--left cho hiệu ứng ripple; data-cursor là con trỏ tùy biến.
- index.html có section kèm aria-labelledby/aria-label, ảnh có width/height và loading="lazy", preload ảnh hero; menu mobile bật bằng data-nav-toggler.

**Học được:**

- Đặt toàn bộ màu, cỡ chữ, khoảng cách, clip-path và easing thành biến :root rồi chỉ tham chiếu biến.
- Dùng data-attribute làm móc JS (reveal, nav, cursor) thay vì class kiểu dáng để tách hành vi khỏi giao diện.
- Cho thẻ đối đầu hai đội đối xứng bằng modifier left/right đổi clip-path thay vì viết hai khối CSS.
- Mở trang bằng hero có ảnh preload và nút CTA rõ, phần còn lại là các section ngắn có tiêu đề hiện dần theo cuộn.

**Cách áp dụng:** Đọc assets/css/style.css (phần :root, #UPCOMING) và assets/js/script.js. Dùng khung biến + clip-path + reveal bằng data-attribute cho landing đội/giải esports, câu lạc bộ game hoặc trang sự kiện thi đấu; lịch trận có thể nối với dữ liệu thật thay cho HTML tĩnh.

**Tránh/giới hạn:** Chỉ là trang tĩnh: thẻ đội, tin tức đều gõ tay trong HTML, chưa có dữ liệu động. Reveal dựa trên sự kiện scroll không throttle, không tôn trọng prefers-reduced-motion; con trỏ tùy biến cần kiểm tra bàn phím/cảm ứng. Ảnh, logo đội và tên thuộc tác giả nên không sao chép; thẻ meta title còn ghi Unigine (chép từ mẫu khác).

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `README.md`, `style-guide.md`, `index.html`, `assets/css/style.css`, `assets/js/script.js`.

Nguồn ghim: [index.html](<https://github.com/codingstella/Gaming-website/blob/01b0aaba18053708f53ae9826c769e1ea6610dec/index.html>), [assets/css/style.css](<https://github.com/codingstella/Gaming-website/blob/01b0aaba18053708f53ae9826c769e1ea6610dec/assets/css/style.css>), [assets/js/script.js](<https://github.com/codingstella/Gaming-website/blob/01b0aaba18053708f53ae9826c769e1ea6610dec/assets/js/script.js>), [LICENSE](<https://github.com/codingstella/Gaming-website/blob/01b0aaba18053708f53ae9826c769e1ea6610dec/LICENSE>).

## Game website: landing game phong cách điện ảnh Vite + React + GSAP ScrollTrigger (6/10)

**Là khuôn chuẩn cho:** khuôn landing giới thiệu game/nền tảng game kiểu trang thương hiệu: hero chuyển video, tiêu đề chữ từng từ hiện 3D, cuộn kể chuyện

[liên kết](https://github.com/sanidhyy/game-website) · `sanidhyy/game-website` · license: MIT · ★ 169 (2026-12-18) · đọc mã tại `37e0588a`

**Vì sao hay:**

- src/app.tsx chỉ ghép Navbar, Hero, About, Features, Story, Contact, Footer; mỗi mục một component trong src/components, hằng số điều hướng/mạng xã hội/video gom ở src/constants/index.ts.
- hero.tsx quản lý 4 video qua currentIndex/upcomingVideoIndex, đếm loadedVideos để hiển thị màn tải, hiệu ứng bằng useGSAP + ScrollTrigger.
- animated-title.tsx dựng gsap.timeline với scrollTrigger (start "100 bottom", toggleActions "play none none reverse") và stagger 0.02 cho các .animated-word chuyển từ opacity 0 sang translate3d/rotateX/rotateY 0, có ctx.revert() khi unmount.
- src/index.css dùng Tailwind v4 (@import "tailwindcss", khối @theme) khai báo bảng màu --color-blue-\*, --color-violet-300, --color-yellow-300 và 5 font tự host qua @font-face woff2.

**Học được:**

- Tách dữ liệu tĩnh (liên kết, video) khỏi component để đổi nội dung không đụng giao diện.
- Bọc animation GSAP trong gsap.context/useGSAP và revert khi unmount để tránh rò rỉ.
- Dùng @theme của Tailwind v4 làm nơi duy nhất khai báo token màu và font.
- Hero nhiều video nên có màn tải đếm số video đã sẵn sàng thay vì để trống.

**Cách áp dụng:** Đọc src/components/hero.tsx, animated-title.tsx và src/index.css. Dùng khuôn hero video + tiêu đề hiện từng từ cho landing game, studio hoặc sản phẩm giải trí cần cảm giác điện ảnh; thay video bằng tài nguyên của mình.

**Tránh/giới hạn:** Tên font zentry và mục Nexus cho thấy phong cách bám theo thương hiệu Zentry nên giữ nguyên là rủi ro bản quyền/thương hiệu: không sao chép tên, hình, video, font hay đoạn chữ. Video tải từ máy chủ ngoài (VIDEO\_LINKS), nặng trên mạng yếu; trong phần đã đọc chưa thấy xử lý prefers-reduced-motion. Font General Sans nạp thêm từ fonts.cdnfonts.com.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `LICENSE`, `src/app.tsx`, `src/components/hero.tsx`, `src/components/animated-title.tsx`, `src/constants/index.ts`, `src/index.css`.

Nguồn ghim: [src/app.tsx](<https://github.com/sanidhyy/game-website/blob/37e0588af6132c5f213411ecad455ccec750dbe8/src/app.tsx>), [src/components/hero.tsx](<https://github.com/sanidhyy/game-website/blob/37e0588af6132c5f213411ecad455ccec750dbe8/src/components/hero.tsx>), [src/components/animated-title.tsx](<https://github.com/sanidhyy/game-website/blob/37e0588af6132c5f213411ecad455ccec750dbe8/src/components/animated-title.tsx>), [src/index.css](<https://github.com/sanidhyy/game-website/blob/37e0588af6132c5f213411ecad455ccec750dbe8/src/index.css>).

## Moonrise: landing máy chủ Minecraft trên Jekyll, cấu hình bằng một file YAML (6/10)

**Là khuôn chuẩn cho:** khuôn trang giới thiệu máy chủ game cộng đồng: IP bấm để chép, trạng thái online, nhúng Discord, tự đổi màu khi máy chủ offline

[liên kết](https://github.com/coffeebank/moonrise) · `coffeebank/moonrise` · license: MIT · ★ 124 (2026-12-18) · đọc mã tại `b002d22d`

**Vì sao hay:**

- docs/\_config.yml gom mọi thứ cần đổi: serverName, serverDescription, serverIP, discordInvite, discordServerID, discordChannelID, menu siteNav; người dùng fork không cần sửa HTML.
- docs/\_includes/serverstatus.js gọi api.mcsrvstat.us (chọn nhánh bedrock bằng cấu hình), có handleErrors ẩn khối trạng thái và hiện lại tên logo khi lỗi.
- docs/\_layouts/home.html dùng lớp Tailwind, khối "Play Now" hiển thị IP mono-space với select-all và data-clipboard để chép một chạm, kèm widgetbot nhúng kênh Discord.
- docs/assets/styles.css rất gọn (110 dòng): biến :root cho màu, nền gradient mờ, transition chung; README liệt kê tính năng và hướng dẫn fork lên GitHub Pages.

**Học được:**

- Cho cộng đồng game một "file cấu hình duy nhất" để dựng trang bằng cách fork.
- Đặt hành động chính (chép IP) lên đầu trang thay vì để người chơi tìm.
- Gọi API trạng thái phía trình duyệt và xử lý lỗi bằng cách ẩn khối thay vì hiện lỗi.

**Cách áp dụng:** Đọc docs/\_config.yml, docs/\_layouts/home.html và docs/\_includes/serverstatus.js. Dùng cách cấu hình YAML + trạng thái trực tiếp cho trang máy chủ game, clan hoặc cộng đồng Discord nhỏ chạy trên GitHub Pages.

**Tránh/giới hạn:** Phụ thuộc dịch vụ ngoài (mcsrvstat.us, widgetbot) có thể đổi hoặc ngừng; README ghi PWA "coming soon" nên chưa có. Mẫu thiết kế đơn giản, tự thêm kiểm tra tương phản và nhãn truy cập. Logo và ảnh trong docs/media thuộc tác giả nên không sao chép.

Điểm: nổi tiếng 0/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE.md`, `README.md`, `docs/_config.yml`, `docs/_layouts/home.html`, `docs/_includes/serverstatus.js`, `docs/assets/styles.css`.

Nguồn ghim: [docs/\_config.yml](<https://github.com/coffeebank/moonrise/blob/b002d22d59f2f4c1b75642f1b00d931f6025228d/docs/_config.yml>), [docs/\_layouts/home.html](<https://github.com/coffeebank/moonrise/blob/b002d22d59f2f4c1b75642f1b00d931f6025228d/docs/_layouts/home.html>), [docs/\_includes/serverstatus.js](<https://github.com/coffeebank/moonrise/blob/b002d22d59f2f4c1b75642f1b00d931f6025228d/docs/_includes/serverstatus.js>), [docs/assets/styles.css](<https://github.com/coffeebank/moonrise/blob/b002d22d59f2f4c1b75642f1b00d931f6025228d/docs/assets/styles.css>), [LICENSE.md](<https://github.com/coffeebank/moonrise/blob/b002d22d59f2f4c1b75642f1b00d931f6025228d/LICENSE.md>).

## Legends landing page: trang game React + Swiper cuộn dọc kiểu fullpage có chi tiết nhân vật (5/10)

**Là khuôn chuẩn cho:** khuôn landing game dạng từng "màn" toàn khung hình cuộn dọc có hiệu ứng mờ, thẻ nhân vật trượt ngang và lớp chi tiết nhân vật

[liên kết](https://github.com/trananhtuat/legends-landing-page) · `trananhtuat/legends-landing-page` · license: Không có LICENSE (mặc định bảo lưu mọi quyền) · ★ 113 (2026-12-18) · đọc mã tại `1ef9b9f3`

**Vì sao hay:**

- src/pages/Home.jsx dựng Swiper dọc (direction vertical, mousewheel, effect fade, speed 1000) với bốn màn Welcome, Champion, Trailer, Credit, mỗi màn nhận isActive để bật hoạt ảnh vào.
- src/components/home-section/HomeSection.jsx bọc Section/SectionContent nhận bgImage, className và contentClassName nên các màn dùng chung một khung.
- Champion.jsx lồng Swiper ngang (slidesPerView auto, grabCursor, nested) để duyệt thẻ nhân vật; dữ liệu nhân vật gom ở src/assets/dummy.js (tên, vai trò, độ khó, mô tả, id video, nền) và ChampionDetail dựng từ cùng mảng.
- Kiểu dáng SCSS theo BEM lồng (welcome\_\_info, welcome\_\_img) với biến trong src/scss/\_variables.scss ($main-color vàng #d0a85c, $body-bg #0f0f0f, $border-radius, mốc mobile/tablet).

**Học được:**

- Truyền isActive từ Swiper xuống từng màn để chỉ chạy hoạt ảnh vào khi màn đang hiển thị.
- Giữ một mảng dữ liệu nhân vật làm nguồn cho cả thẻ và trang chi tiết.
- Dùng Swiper lồng (dọc ngoài, ngang trong) khi cần cả cuộn từng màn lẫn băng chuyền.

**Cách áp dụng:** Đọc src/pages/Home.jsx, src/components/home-section/champion/Champion.jsx và src/assets/dummy.js. Dùng cách ghép màn fullpage + băng chuyền cho landing game, giới thiệu nhân vật hoặc trang phim/trailer.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách tổ chức, không sao chép mã, nội dung hay asset. Nội dung và hình nhân vật là tài sản của nhà phát hành game gốc (không có quyền dùng); README chỉ tham chiếu video hướng dẫn, không có test; cuộn bằng bánh xe chặn cuộn trang thông thường, cần kiểm tra bàn phím và cảm ứng.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `src/pages/Home.jsx`, `src/components/home-section/HomeSection.jsx`, `src/components/home-section/champion/Champion.jsx`, `src/components/home-section/welcome/welcome.scss`, `src/assets/dummy.js`, `src/scss/_variables.scss`.

Nguồn ghim: [src/pages/Home.jsx](<https://github.com/trananhtuat/legends-landing-page/blob/1ef9b9f3d2431144bc07ae65da2c8abdda77605d/src/pages/Home.jsx>), [src/components/home-section/HomeSection.jsx](<https://github.com/trananhtuat/legends-landing-page/blob/1ef9b9f3d2431144bc07ae65da2c8abdda77605d/src/components/home-section/HomeSection.jsx>), [src/components/home-section/champion/Champion.jsx](<https://github.com/trananhtuat/legends-landing-page/blob/1ef9b9f3d2431144bc07ae65da2c8abdda77605d/src/components/home-section/champion/Champion.jsx>), [src/assets/dummy.js](<https://github.com/trananhtuat/legends-landing-page/blob/1ef9b9f3d2431144bc07ae65da2c8abdda77605d/src/assets/dummy.js>).

## GameX: landing esports HTML/CSS có giải đấu, đội, thiết bị và bản tin (5/10)

**Là khuôn chuẩn cho:** khuôn landing esports đủ bộ mục: giới thiệu, giải đấu (giải thưởng, người thắng gần nhất), thư viện ảnh, đội, thiết bị, đăng ký nhận tin

[liên kết](https://github.com/codewithsadee/gamex) · `codewithsadee/gamex` · license: Không có LICENSE (mặc định bảo lưu mọi quyền) · ★ 101 (2026-12-18) · đọc mã tại `244de182`

**Vì sao hay:**

- index.html chia section có id: hero, about, tournament (tiêu đề "Gaming tournaments", khối Prize pool và Last winners), gallery, team (Active Team Members), gears, newsletter.
- assets/css/style.css (1779 dòng) mở bằng :root màu raisin-black/orange, ba font (Refault tự host, Oswald, Poppins), --section-padding và bốn --polygon-1..4 dùng cho clip-path của nút và thẻ.
- CSS chia theo chú thích #HEADER, #HERO, #ABOUT, #TOURNAMENT, #GALLERY, #TEAM, #GEARS, #NEWSLETTER, #FOOTER và các breakpoint 420/575/768/1024/1200 viết mobile-first.
- script.js (48 dòng) chỉ bật/tắt menu bằng data-nav-open-btn, data-nav-close-btn và lớp phủ, toàn trang gần như tĩnh.

**Học được:**

- Khi ngành có cấu trúc cố định (giải, đội, thiết bị) hãy lập sẵn mỗi mục một section có id và chú thích CSS tương ứng.
- Dùng vài đa giác clip-path làm nhận diện thay cho ảnh trang trí.
- Viết CSS mobile-first, chỉ thêm khác biệt ở breakpoint lớn.

**Cách áp dụng:** Đọc index.html (các section) và phần :root, #TOURNAMENT trong assets/css/style.css. Dùng khung mục cho trang giải đấu, câu lạc bộ game hoặc cửa hàng thiết bị chơi game.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách tổ chức, không sao chép mã, nội dung hay asset. Font Refault, ảnh và tên đội thuộc tác giả. Trang tĩnh, chưa có dữ liệu động hoặc xử lý biểu mẫu newsletter thật.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `index.html`, `assets/css/style.css`, `assets/js/script.js`.

Nguồn ghim: [index.html](<https://github.com/codewithsadee/gamex/blob/244de1829b8ad4249fcf160fc8cdaa4cc25db7ba/index.html>), [assets/css/style.css](<https://github.com/codewithsadee/gamex/blob/244de1829b8ad4249fcf160fc8cdaa4cc25db7ba/assets/css/style.css>), [assets/js/script.js](<https://github.com/codewithsadee/gamex/blob/244de1829b8ad4249fcf160fc8cdaa4cc25db7ba/assets/js/script.js>), [README.md](<https://github.com/codewithsadee/gamex/blob/244de1829b8ad4249fcf160fc8cdaa4cc25db7ba/README.md>).
