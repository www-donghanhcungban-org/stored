<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Portfolio, agency, nhiếp ảnh, thiết kế (35 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Hugo Blox Kit: trang chủ ghép từ block cấu hình bằng YAML (9/10)

**Là khuôn chuẩn cho:** khuôn trang chủ portfolio/hồ sơ nhà sáng tạo dựng từ danh sách block (hero, portfolio, tech-stack, kinh nghiệm, liên hệ, CTA), mỗi block có manifest và tùy chọn thiết kế

[liên kết](https://github.com/HugoBlox/kit) · `HugoBlox/kit` · license: MIT · ★ 9.822 (2026-12-18) · đọc mã tại `68cbf335`

**Vì sao hay:**

- templates/dev-portfolio/content/\_index.md (255 dòng) là trang type: landing, chỉ liệt kê block theo thứ tự: dev-hero, portfolio, tech-stack, resume-experience, collection, contact-info, cta-card; đổi bố cục = đổi thứ tự YAML.
- Mỗi block là thư mục trong modules/blox/blox/ (32 block) có manifest.json (id, category, tags, license) và block.html/component.jsx; dev-hero/block.html (472 dòng) chỉ nhận style trong danh sách trắng "centered" hoặc "split" và ép kiểu an toàn cho mọi tham số.
- modules/blox/assets/css/config/theme.css khai báo thang màu Tailwind v4 qua @theme (--color-gray-50..950, slate, zinc, neutral, kèm --color-hb-dark rgb(23 24 28)) để chủ đề đổi màu chính mà không sửa block.
- Thẻ tính năng features/component.jsx dùng cặp light/dark trên cùng class (ring-gray-200 dark:ring-gray-700, hover:ring-primary-300) và dev-hero có aria-label cho nút cuộn, alt avatar lấy từ hồ sơ tác giả.

**Học được:**

- Mô hình hóa trang thành mảng block có manifest, mỗi block đọc nội dung từ front matter, thiết kế từ nhóm design riêng.
- Mọi tùy chọn thiết kế phải có danh sách giá trị hợp lệ và giá trị mặc định (centered/split).
- Giữ màu ở token chủ đề (primary-\*), component chỉ dùng tên vai trò + biến thể dark:.
- Tách template theo ngành (dev-portfolio, link-in-bio, resume, saas-landing-page) dùng chung module block.

**Cách áp dụng:** Đọc templates/dev-portfolio/content/\_index.md rồi modules/blox/blox/dev-hero/block.html và portfolio/README.md. Dùng ý tưởng block + manifest để dựng hệ trang chủ cho studio, nhiếp ảnh gia, nghệ sĩ trong bất kỳ SSG nào.

**Tránh/giới hạn:** Không sao chép ảnh, avatar, tên và nội dung mẫu. Khung phụ thuộc Hugo + module Go và hệ block riêng, khó trích lẻ; license MIT của Lore Labs nên giữ thông báo bản quyền. Chưa đọc phần dựng module/CI.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `templates/dev-portfolio/content/_index.md`, `modules/blox/blox/dev-hero/block.html`, `modules/blox/blox/dev-hero/manifest.json`, `modules/blox/blox/features/component.jsx`, `modules/blox/assets/css/config/theme.css`, `LICENSE.md`.

Nguồn ghim: [templates/dev-portfolio/content/\_index.md](<https://github.com/HugoBlox/kit/blob/68cbf3353012a6f962093df1dac3ed571df7b93d/templates/dev-portfolio/content/_index.md>), [modules/blox/blox/dev-hero/block.html](<https://github.com/HugoBlox/kit/blob/68cbf3353012a6f962093df1dac3ed571df7b93d/modules/blox/blox/dev-hero/block.html>), [modules/blox/blox/features/component.jsx](<https://github.com/HugoBlox/kit/blob/68cbf3353012a6f962093df1dac3ed571df7b93d/modules/blox/blox/features/component.jsx>), [modules/blox/assets/css/config/theme.css](<https://github.com/HugoBlox/kit/blob/68cbf3353012a6f962093df1dac3ed571df7b93d/modules/blox/assets/css/config/theme.css>).

## vCard: portfolio một trang sidebar + tab thuần HTML/CSS/JS (9/10)

**Là khuôn chuẩn cho:** khuôn trang portfolio cá nhân sáng tạo kiểu danh thiếp: sidebar thông tin cố định, năm tab (About, Resume, Portfolio, Blog, Contact), lọc dự án theo danh mục, không framework

[liên kết](https://github.com/codewithsadee/vcard-personal-portfolio) · `codewithsadee/vcard-personal-portfolio` · license: MIT · ★ 8.194 (2026-12-18) · đọc mã tại `927f09a6`

**Vì sao hay:**

- index.html (1200 dòng) tách rõ aside.sidebar và năm article có thuộc tính data-page (about, resume, portfolio, blog, contact); điều hướng bằng nút navbar-link có data-nav-link, không cần router.
- Lọc dự án khai báo bằng dữ liệu: mỗi li.project-item mang data-filter-item và data-category (vd "web design"); script.js dùng hàm filterFunc, một bộ lọc cho cả dãy nút lẫn select trên mobile (data-select-item).
- style.css đặt token ở :root: màu hsl đặt tên (--orange-yellow-crayola hsl(45,100%,72%), --eerie-black-1, --jet), thang cỡ chữ --fs-1..--fs-8 (24px đến 11px), năm mức bóng --shadow-1..5, hai thời lượng --transition-1/2.
- Responsive mobile-first bằng 5 mốc min-width (450, 580, 768, 1024, 1250px) trong style.css 1881 dòng; ảnh dự án và blog có loading="lazy" và alt riêng; form liên hệ giữ nút gửi disabled tới khi các data-form-input hợp lệ.

**Học được:**

- Dùng thuộc tính data-\* làm móc cho JS (data-page, data-filter-item, data-category) để tách giao diện khỏi logic.
- Đặt toàn bộ màu/cỡ chữ/bóng/transition thành biến :root có tên, rồi chỉ tham chiếu biến trong component.
- Bố cục portfolio cá nhân: sidebar hồ sơ cố định + vùng nội dung đổi tab; trên mobile sidebar thu gọn có nút mở thêm.
- Bộ lọc danh mục dùng một hàm dùng chung cho nút (desktop) và select (mobile).

**Cách áp dụng:** Đọc assets/css/style.css phần :root rồi index.html phần article.portfolio và script.js hàm filterFunc. Bắt chước cấu trúc sidebar + tab và bộ lọc data-category cho portfolio nhiếp ảnh, thiết kế, kiến trúc sư; thay token màu bằng bảng màu riêng.

**Tránh/giới hạn:** Không sao chép ảnh, avatar, logo khách hàng, tên và nội dung mẫu. Điều hướng chỉ là nút (button) không có URL/hash cho từng tab nên không chia sẻ/SEO được từng mục; phụ thuộc Ionicons và Poppins từ CDN. License MIT: giữ thông báo bản quyền khi dùng phần lớn mã.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `index.html`, `assets/css/style.css`, `assets/js/script.js`, `LICENSE`.

Nguồn ghim: [index.html](<https://github.com/codewithsadee/vcard-personal-portfolio/blob/927f09a6ef894a24cc8aef7a2e51f8e93ac306f7/index.html>), [assets/css/style.css](<https://github.com/codewithsadee/vcard-personal-portfolio/blob/927f09a6ef894a24cc8aef7a2e51f8e93ac306f7/assets/css/style.css>), [assets/js/script.js](<https://github.com/codewithsadee/vcard-personal-portfolio/blob/927f09a6ef894a24cc8aef7a2e51f8e93ac306f7/assets/js/script.js>).

## devportfolio: portfolio Astro một trang điều khiển bằng một file config (9/10)

**Là khuôn chuẩn cho:** khuôn trang portfolio một trang tối giản: hero, giới thiệu, dự án, kinh nghiệm, học vấn, toàn bộ nội dung nằm trong một file config.ts

[liên kết](https://github.com/RyanFitzgerald/devportfolio) · `RyanFitzgerald/devportfolio` · license: MIT · ★ 5.010 (2026-12-18) · đọc mã tại `852d650f`

**Vì sao hay:**

- src/pages/index.astro chỉ 39 dòng: ghép 7 component (Header, Hero, About, Projects, Experience, Education, Footer) và đọc title/description SEO từ siteConfig.
- src/config.ts (92 dòng) là nguồn nội dung duy nhất: name, accentColor "#1d4ed8", social, skills, projects[{name,description,link,skills}], experience, education.
- Section tự ẩn khi dữ liệu rỗng: Header.astro tính hasProjects/hasExperience/hasEducation và chỉ render link điều hướng tương ứng; header cố định chỉ hiện từ md và thêm bg-white/80 backdrop-blur-sm khi cuộn quá 100px.
- Một màu nhấn truyền khắp site qua style inline và biến --accent-color (Footer.astro hover:text-[var(--accent-color)]); global.css chỉ 5 dòng, phần còn lại là tiện ích Tailwind v4; CLAUDE.md mô tả kiến trúc cho agent.

**Học được:**

- Dồn mọi nội dung và màu nhấn vào một object cấu hình có kiểu; component chỉ đọc, không nhúng chữ.
- Điều kiện hiển thị theo dữ liệu: không có dữ liệu thì section và link menu cùng biến mất.
- Một phông đơn sắc (IBM Plex Mono) làm bản sắc, thay vì nhiều lớp trang trí.
- Viết CLAUDE.md ngắn nêu quyết định kiến trúc để agent sửa đúng chỗ.

**Cách áp dụng:** Đọc src/config.ts, src/pages/index.astro, src/components/Header.astro. Bắt chước mô hình config + component độc lập cho portfolio freelancer hoặc trang giới thiệu cá nhân nhỏ trên Astro/Tailwind.

**Tránh/giới hạn:** Không sao chép tên, ảnh, liên kết sản phẩm và văn bản mẫu của tác giả (có ref link quảng cáo). Phông tải từ Google Fonts; chưa kiểm contrast/focus; không có i18n, không có trang con. License MIT (LICENSE.md).

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/config.ts`, `src/pages/index.astro`, `src/components/Header.astro`, `src/components/Footer.astro`, `src/styles/global.css`, `CLAUDE.md`, `LICENSE.md`.

Nguồn ghim: [src/config.ts](<https://github.com/RyanFitzgerald/devportfolio/blob/852d650fb0a8cf0c98f874af5a56a0a9b7d7d4b7/src/config.ts>), [src/pages/index.astro](<https://github.com/RyanFitzgerald/devportfolio/blob/852d650fb0a8cf0c98f874af5a56a0a9b7d7d4b7/src/pages/index.astro>), [src/components/Header.astro](<https://github.com/RyanFitzgerald/devportfolio/blob/852d650fb0a8cf0c98f874af5a56a0a9b7d7d4b7/src/components/Header.astro>), [CLAUDE.md](<https://github.com/RyanFitzgerald/devportfolio/blob/852d650fb0a8cf0c98f874af5a56a0a9b7d7d4b7/CLAUDE.md>).

## vivek9patel.github.io: portfolio mô phỏng desktop Ubuntu bằng Next.js (8/10)

**Là khuôn chuẩn cho:** khuôn trang portfolio trải nghiệm lạ: desktop giả lập với màn khởi động, khóa màn hình, dock, cửa sổ ứng dụng, trong đó các ứng dụng chứa CV/dự án/kỹ năng

[liên kết](https://github.com/vivek9patel/vivek9patel.github.io) · `vivek9patel/vivek9patel.github.io` · license: MIT · ★ 4.329 (2026-12-18) · đọc mã tại `df42a171`

**Vì sao hay:**

- apps.config.js (115 dòng) khai báo mỗi ứng dụng bằng object {id, title, icon, disabled, favourite, desktop\_shortcut, screen}; thêm ứng dụng mới chỉ thêm một dòng cấu hình.
- tailwind.config.js định nghĩa bảng màu đặt tên riêng (ub-orange #E95420, ub-lite-abrgn #77216F, ub-drk-abrgn #2C001E, ub-grey #111111) cho nền, chữ (ubt-\*) và viền (ubb-orange).
- components/ubuntu.js giữ trạng thái booting\_screen, screen\_locked, shutDownScreen, bg\_image\_name và lưu/đọc bằng localStorage (bg-image, booting\_screen, shut-down, screen-locked) nên trải nghiệm nhớ lựa chọn; components/screen/desktop.js còn lưu frequentApps và new\_folders.
- components/apps/vivek.js chia ứng dụng 'About' thành 5 màn (about, education, skills, projects, resume) và nhớ màn cuối đã xem; components/SEO/Meta.js đặt description, keywords, robots, theme-color #E95420 và itemProp để trang động vẫn có metadata.

**Học được:**

- Registry ứng dụng khai báo bằng mảng cấu hình, giao diện sinh từ đó.
- Lưu trạng thái giao diện ở localStorage để người xem quay lại thấy đúng nơi đã dừng.
- Dùng bảng màu đặt tên theo thương hiệu mô phỏng trong Tailwind thay vì mã rời.
- Gói nội dung CV vào một 'ứng dụng' có điều hướng con.

**Cách áp dụng:** Đọc apps.config.js, components/ubuntu.js, tailwind.config.js và components/apps/vivek.js. Dùng ý tưởng registry + trạng thái nhớ cho portfolio sáng tạo/showcase cần chủ đề trải nghiệm; ít hợp trang cần SEO sâu từng mục.

**Tránh/giới hạn:** Không sao chép icon Yaru, hình nền, logo Ubuntu/Chrome/Spotify/VS Code (nhãn hiệu và tài sản bên thứ ba), tên và nội dung tác giả. Mô phỏng desktop khó dùng bằng bàn phím/trình đọc màn hình (chưa kiểm a11y) và nặng trên mobile; mã class component React cũ, Tailwind mode jit đời cũ. License MIT.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `apps.config.js`, `tailwind.config.js`, `components/ubuntu.js`, `components/apps/vivek.js`, `components/SEO/Meta.js`, `LICENSE`.

Nguồn ghim: [apps.config.js](<https://github.com/vivek9patel/vivek9patel.github.io/blob/df42a171d42789a576de91cf83fc48b85dbfbc00/apps.config.js>), [tailwind.config.js](<https://github.com/vivek9patel/vivek9patel.github.io/blob/df42a171d42789a576de91cf83fc48b85dbfbc00/tailwind.config.js>), [components/ubuntu.js](<https://github.com/vivek9patel/vivek9patel.github.io/blob/df42a171d42789a576de91cf83fc48b85dbfbc00/components/ubuntu.js>), [components/apps/vivek.js](<https://github.com/vivek9patel/vivek9patel.github.io/blob/df42a171d42789a576de91cf83fc48b85dbfbc00/components/apps/vivek.js>), [components/SEO/Meta.js](<https://github.com/vivek9patel/vivek9patel.github.io/blob/df42a171d42789a576de91cf83fc48b85dbfbc00/components/SEO/Meta.js>).

## react-resume-template: resume một trang Next.js với điều hướng theo section (8/10)

**Là khuôn chuẩn cho:** khuôn trang resume/portfolio cá nhân một trang: hero ảnh nền, giới thiệu, timeline, kỹ năng, portfolio, lời giới thiệu, liên hệ, nội dung tách khỏi component

[liên kết](https://github.com/tbakerx/react-resume-template) · `tbakerx/react-resume-template` · license: MIT · ★ 2.149 (2026-12-18) · đọc mã tại `49ce16c0`

**Vì sao hay:**

- src/pages/index.tsx ghép Header, Hero, About, Resume, Portfolio, Testimonials, Contact, Footer; Header nạp bằng dynamic import ssr:false vì phụ thuộc DOM.
- src/data/data.tsx (373 dòng) chứa toàn bộ nội dung; id section lấy từ hằng SectionId (hero, about, contact, portfolio, resume, skills, stats, testimonials) và kiểu ở dataDef.ts nên sửa dữ liệu không đụng component.
- Layout/Section.tsx dùng một khuôn đệm 'px-4 py-16 md:py-24 lg:px-8' và khung mx-auto max-w-screen-lg cho mọi section, có tùy chọn noPadding.
- hooks/useNavObserver.tsx dùng IntersectionObserver (threshold 0.1, rootMargin '0px 0px -70% 0px') để tô sáng mục menu hiện tại; Layout/Page.tsx đặt description, og:title, og:url, twitter:title; tailwind.config.js định nghĩa keyframes typing/blink cho hiệu ứng gõ chữ.

**Học được:**

- Gom id section vào một hằng as const dùng chung cho menu, anchor và observer.
- Một component Section bao mọi khối để khoảng cách dọc và độ rộng nhất quán.
- Theo dõi section hiện tại bằng IntersectionObserver với rootMargin âm thay vì lắng nghe scroll.
- Đặt metadata og/twitter trong một component Page.

**Cách áp dụng:** Đọc src/data/data.tsx và dataDef.ts, rồi Layout/Section.tsx và hooks/useNavObserver.tsx. Dùng cho trang CV/portfolio cá nhân hoặc trang giới thiệu đội nhỏ cần menu bám theo section.

**Tránh/giới hạn:** Không sao chép ảnh, nội dung và tên tác giả. Chỉ có aria-label cho nút menu (ít thuộc tính a11y khác), chưa kiểm contrast; Next pages router bản cũ. License MIT.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/pages/index.tsx`, `src/data/data.tsx`, `src/data/dataDef.ts`, `src/components/Layout/Section.tsx`, `src/components/Layout/Page.tsx`, `src/hooks/useNavObserver.tsx`, `tailwind.config.js`, `LICENSE`.

Nguồn ghim: [src/pages/index.tsx](<https://github.com/tbakerx/react-resume-template/blob/49ce16c0dd1b382edc1ec2cef6120345776d19b9/src/pages/index.tsx>), [src/data/data.tsx](<https://github.com/tbakerx/react-resume-template/blob/49ce16c0dd1b382edc1ec2cef6120345776d19b9/src/data/data.tsx>), [src/components/Layout/Section.tsx](<https://github.com/tbakerx/react-resume-template/blob/49ce16c0dd1b382edc1ec2cef6120345776d19b9/src/components/Layout/Section.tsx>), [src/hooks/useNavObserver.tsx](<https://github.com/tbakerx/react-resume-template/blob/49ce16c0dd1b382edc1ec2cef6120345776d19b9/src/hooks/useNavObserver.tsx>).

## portfolYOU (theme Jekyll portfolio) (8/10)

**Là khuôn chuẩn cho:** khuôn trang portfolio cá nhân tĩnh (Jekyll) với chủ đề sáng/tối bằng một mixin Sass, thẻ dự án và dòng thời gian lấy từ file dữ liệu

[liên kết](https://github.com/yousinix/portfolYOU) · `yousinix/portfolYOU` · license: MIT (LICENSE, Youssef Raafat 2019) · ★ 1.172 (2026-12-18) · đọc mã tại `7a3e795d`

**Vì sao hay:**

- \_sass/\_theme.scss định nghĩa một mixin duy nhất `themed($property, $light-value, $dark-value)` sinh cả hai nhánh `[data-theme="light"]` và `[data-theme="dark"]`; các lớp .text-themed, .bg-themed, .navbar-themed đều dùng lại mixin đó.
- assets/js/theme.js chọn chủ đề theo thứ tự: giá trị lưu trong localStorage, rồi `(prefers-color-scheme: dark)`, rồi mặc định sáng, và lắng nghe thay đổi của hệ điều hành.
- \_sass/\_variables.scss chỉ 12 dòng: 8 màu kiểu Bootstrap ($primary #007bff ...), $text-black, $text-white và $rounded-borders: 15px; \_sass/\_theme-dark.scss đặt thang nền tối $dark-100/300/600/900.
- Nội dung tách khỏi giao diện: docs/\_data/timeline.yml (from/to/title), skills, social-media và bộ sưu tập docs/\_projects/\*.md; \_includes/projects/project-card.html gắn id theo `{{ project_id }}-name` và hiển thị công nghệ bằng badge-pill.
- \_includes/head.html tạo title/description (cắt `truncate: 160`) và thẻ og:title/og:description/og:image từ front matter hoặc site.author.image.

**Học được:**

- Gom mọi thuộc tính phụ thuộc chủ đề vào một mixin nhận cặp giá trị sáng/tối, thay vì lặp hai khối CSS.
- Chủ đề: lưu lựa chọn người dùng, nếu không có thì theo hệ điều hành, và đặt thuộc tính data-theme lên thẻ html bằng script nạp ở head để tránh nhấp nháy.
- Trang portfolio dùng collection (\_projects) cho dự án và file YAML cho dòng thời gian/kỹ năng để người dùng chỉ sửa dữ liệu.
- Thẻ dự án là một include nhận biến (tên, mô tả, công cụ, ảnh) và dùng lại ở trang chủ lẫn trang dự án.

**Cách áp dụng:** Đọc \_sass/\_theme.scss và assets/js/theme.js trước, rồi \_includes/projects/project-card.html. Bắt chước mixin chủ đề và cơ chế chọn chủ đề cho một site portfolio/giới thiệu cá nhân dạng tĩnh; dữ liệu đặt ở \_data.

**Tránh/giới hạn:** Không sao chép ảnh, logo, văn bản mẫu và nội dung bài viết/dự án giả. Phụ thuộc CDN Bootstrap 4.6.0, Font Awesome 5.15.4 và animate.css 3.7.0 trong head.html (bản cũ). Không thấy xử lý prefers-reduced-motion (đã grep \_sass, không có). License MIT: giữ thông báo bản quyền.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `_sass/_variables.scss`, `_sass/_theme.scss`, `_sass/_theme-dark.scss`, `assets/js/theme.js`, `_includes/head.html`, `_includes/landing.html`, `_includes/projects/project-card.html`, `docs/_data/timeline.yml`.

Nguồn ghim: [\_sass/\_theme.scss](<https://github.com/yousinix/portfolYOU/blob/7a3e795d385e2dcd5bcd284f4862e1314efd1336/_sass/_theme.scss>), [assets/js/theme.js](<https://github.com/yousinix/portfolYOU/blob/7a3e795d385e2dcd5bcd284f4862e1314efd1336/assets/js/theme.js>), [\_includes/projects/project-card.html](<https://github.com/yousinix/portfolYOU/blob/7a3e795d385e2dcd5bcd284f4862e1314efd1336/_includes/projects/project-card.html>), [\_sass/\_variables.scss](<https://github.com/yousinix/portfolYOU/blob/7a3e795d385e2dcd5bcd284f4862e1314efd1336/_sass/_variables.scss>).

## React Portfolio (nhiều trang, chuyển trang tự dựng, con trỏ tùy biến) (8/10)

**Là khuôn chuẩn cho:** khuôn portfolio nhiều trang (home/about/portfolio/contact) nền tối, chuyển trang bằng lớp CSS và dữ liệu nằm trong một file content\_option.js

[liên kết](https://github.com/ubaimutl/react-portfolio) · `ubaimutl/react-portfolio` · license: MIT (LICENSE, Ubai Mutl 2021) · ★ 1.172 (2026-12-18) · đọc mã tại `ceb60ff0`

**Vì sao hay:**

- src/content\_option.js gom toàn bộ nội dung: meta, introdata (3 dòng chữ gõ), dataabout, `worktimeline`, skills (name + value), dataportfolio; trang chỉ map dữ liệu.
- src/app/routes.jsx tự cài chuyển trang: `const TRANSITION_MS = 400`, giữ trang cũ với lớp page-exit và trang mới với page-enter(-active), dọn sau timeout, không cần thư viện hoạt ảnh.
- src/index.css định nghĩa bộ biến `--bg-color`, `--primary-color`, `--text-color`, `--overlay-color` ở :root và ghi đè trong `[data-theme="light"]`; themetoggle đặt `data-theme` lên html và lưu localStorage.
- pages/portfolio/index.jsx dựng lưới `po_item` (ảnh + lớp nội dung hiện khi hover) và mỗi trang có Helmet title "Portfolio | tên" riêng; index.html có theme-color và preload font Raleway/Marcellus.

**Học được:**

- Chuyển trang bằng cặp lớp enter/exit + timeout khớp hằng số CSS.
- Biến màu theo mặt nền/chữ/lớp phủ, đổi chủ đề chỉ đổi giá trị biến.
- Mỗi trang có metadata riêng qua Helmet.
- Dữ liệu portfolio nằm trong một module JS thay vì CMS.

**Cách áp dụng:** Đọc src/app/routes.jsx, src/index.css và src/content\_option.js; bắt chước cách chuyển trang và biến màu cho portfolio nhiếp ảnh/thiết kế cần vài trang riêng.

**Tránh/giới hạn:** Ảnh unsplash và tên mẫu là của bên khác, không sao chép. Một số thuộc tính dùng click trên div (themetoggle là div có onClick, không phải button) nên chưa đạt a11y bàn phím; con trỏ tùy biến (components/cursor) phát hiện thiết bị bằng userAgent. Chưa kiểm chạy thật. License MIT.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/content_option.js`, `src/app/routes.jsx`, `src/index.css`, `src/components/themetoggle/index.jsx`, `src/pages/portfolio/index.jsx`, `src/components/cursor/index.jsx`, `index.html`.

Nguồn ghim: [src/app/routes.jsx](<https://github.com/ubaimutl/react-portfolio/blob/ceb60ff0b3786a4be66841978906648d21808830/src/app/routes.jsx>), [src/index.css](<https://github.com/ubaimutl/react-portfolio/blob/ceb60ff0b3786a4be66841978906648d21808830/src/index.css>), [src/content\_option.js](<https://github.com/ubaimutl/react-portfolio/blob/ceb60ff0b3786a4be66841978906648d21808830/src/content_option.js>), [src/pages/portfolio/index.jsx](<https://github.com/ubaimutl/react-portfolio/blob/ceb60ff0b3786a4be66841978906648d21808830/src/pages/portfolio/index.jsx>).

## Hugo Profile (theme portfolio mobile-first, đa ngôn ngữ) (8/10)

**Là khuôn chuẩn cho:** khuôn trang portfolio một trang Hugo điều khiển hoàn toàn bằng cấu hình: mỗi section bật/tắt riêng, có i18n và màu sáng/tối cấu hình được

[liên kết](https://github.com/gurusabarish/hugo-profile) · `gurusabarish/hugo-profile` · license: MIT (LICENSE, Guru Sabarish 2021) · ★ 1.093 (2026-12-18) · đọc mã tại `5fc40a91`

**Vì sao hay:**

- layouts/index.html chỉ gọi lần lượt 7 partial section (hero, about, experience, education, projects, achievements, contact); projects.html bọc bằng `if .Site.Params.projects.enable` nên mỗi section bật/tắt từ cấu hình.
- layouts/partials/head.html khai báo biến CSS màu (vd --background-color-dark mặc định #18191a lấy từ `.Site.Params.color.darkmode.backgroundColor`); static/css/theme.css chỉ gán lại biến trong lớp .dark.
- Đa ngôn ngữ thật: exampleSite/hugo.yaml có en/es/fr với menu và params riêng, `defaultContentLanguageInSubdir: false`; thư mục i18n/ chứa en.toml, es.toml, fr.toml và partial language-switcher.
- Thẻ dự án (projects.html) dùng lưới Bootstrap `col-lg-4 col-md-6`, `h-100`, ảnh có alt = tiêu đề, badge công nghệ và chân thẻ chỉ hiện khi có link/featured; dự án lấy từ cấu hình lẫn từ content/projects.
- static/css/index.css có breakpoint `@media all and (max-width:768px)`; font tải bằng preconnect + preload + `media=print onload` để không chặn render.

**Học được:**

- Mỗi section trang chủ là một partial bọc `enable` + tiêu đề lấy từ params hoặc i18n, để người dùng cuối chỉ sửa cấu hình.
- Màu theme đi qua biến CSS sinh từ params ở head, chế độ tối chỉ đổi biến.
- Nội dung đa ngôn ngữ đặt ở params theo từng ngôn ngữ, chuỗi giao diện ở i18n/\*.toml.
- Tải font không chặn render (preload + onload) kèm thẻ noscript dự phòng.

**Cách áp dụng:** Đọc layouts/index.html, rồi layouts/partials/sections/projects.html và layouts/partials/head.html; so với exampleSite/hugo.yaml. Bắt chước cấu trúc partial-theo-section và params màu cho theme Hugo của một portfolio/studio nhỏ.

**Tránh/giới hạn:** Không sao chép ảnh, nội dung mẫu (Isabella...), logo. Kho kèm bản minify Bootstrap 5, Font Awesome 6 và viewer trong static/ (thư viện bên thứ ba, license riêng). Chỉ có 3 breakpoint ở CSS tùy biến, phần lớn responsive dựa vào Bootstrap. Chưa kiểm hành vi chạy thật.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `layouts/index.html`, `layouts/partials/sections/projects.html`, `layouts/partials/head.html`, `static/css/theme.css`, `static/css/index.css`, `exampleSite/hugo.yaml`.

Nguồn ghim: [layouts/index.html](<https://github.com/gurusabarish/hugo-profile/blob/5fc40a91d6bab447e6e8685e05bbf47f39b214dd/layouts/index.html>), [layouts/partials/sections/projects.html](<https://github.com/gurusabarish/hugo-profile/blob/5fc40a91d6bab447e6e8685e05bbf47f39b214dd/layouts/partials/sections/projects.html>), [layouts/partials/head.html](<https://github.com/gurusabarish/hugo-profile/blob/5fc40a91d6bab447e6e8685e05bbf47f39b214dd/layouts/partials/head.html>), [exampleSite/hugo.yaml](<https://github.com/gurusabarish/hugo-profile/blob/5fc40a91d6bab447e6e8685e05bbf47f39b214dd/exampleSite/hugo.yaml>).

## Cleanfolio (portfolio React điều khiển bằng một file dữ liệu) (8/10)

**Là khuôn chuẩn cho:** khuôn trang portfolio một trang React nhỏ gọn: toàn bộ nội dung nằm trong một file JS, section rỗng tự ẩn, chủ đề sáng/tối theo hệ điều hành

[liên kết](https://github.com/rjshkhr/cleanfolio) · `rjshkhr/cleanfolio` · license: MIT (LICENSE, Raj Shekhar 2021) · ★ 828 (2026-12-18) · đọc mã tại `d8b1b55a`

**Vì sao hay:**

- src/portfolio.js gom header, about, projects, skills, contact thành các hằng số; chú thích ngay trong file nói rõ không có dự án/kỹ năng thì section tương ứng không hiện.
- src/App.js ghép main gồm About, Projects, Skills, Contact, kèm ScrollToTop và Footer; lớp chủ đề đặt ở gốc bằng `className={`${themeName} app`}`.
- src/contexts/theme.js khởi tạo chủ đề từ `(prefers-color-scheme: dark)`, lắng nghe thay đổi và lưu lựa chọn vào localStorage.
- src/components/Projects/Projects.css dùng lưới tự co giãn `grid-template-columns: repeat(auto-fit, minmax(18em, 1fr))`, max-width 1100px, khoảng cách 2em, không cần media query cho lưới.
- Cấu trúc mỗi component là một thư mục có .js + .css riêng (Header, Navbar, ProjectContainer, ScrollToTop...), 35 file không kể ảnh.

**Học được:**

- Một file dữ liệu duy nhất cho nội dung, component chỉ đọc và tự ẩn khi mảng rỗng.
- Lưới thẻ dự án bằng auto-fit/minmax thay vì breakpoint cứng.
- Chủ đề dùng Context + lớp gốc, mặc định theo hệ điều hành.
- Mỗi component một thư mục, CSS cạnh JS.

**Cách áp dụng:** Đọc src/portfolio.js rồi src/App.js và src/components/Projects/Projects.css. Dùng làm khung cho portfolio freelancer/lập trình viên cần ra trang nhanh với ít file.

**Tránh/giới hạn:** Không sao chép ảnh, tên mẫu (John Smith), văn bản lorem. Dùng Create React App/yarn cũ nên cần nâng khi tái dùng. Chưa thấy a11y đặc biệt (grep aria/alt chưa kiểm kỹ). License MIT: giữ thông báo.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/portfolio.js`, `src/App.js`, `src/contexts/theme.js`, `src/components/Projects/Projects.css`, `src/components/Projects/Projects.js`.

Nguồn ghim: [src/portfolio.js](<https://github.com/rjshkhr/cleanfolio/blob/d8b1b55a7eb2407815159bef83d710f7319a2282/src/portfolio.js>), [src/App.js](<https://github.com/rjshkhr/cleanfolio/blob/d8b1b55a7eb2407815159bef83d710f7319a2282/src/App.js>), [src/contexts/theme.js](<https://github.com/rjshkhr/cleanfolio/blob/d8b1b55a7eb2407815159bef83d710f7319a2282/src/contexts/theme.js>), [src/components/Projects/Projects.css](<https://github.com/rjshkhr/cleanfolio/blob/d8b1b55a7eb2407815159bef83d710f7319a2282/src/components/Projects/Projects.css>).

## Developer Portfolio (React, 16 bảng màu theme, 13 file dữ liệu) (8/10)

**Là khuôn chuẩn cho:** khuôn trang portfolio nhiều section (về tôi, học vấn, kỹ năng, kinh nghiệm, dự án, thành tích, dịch vụ, đánh giá, blog, liên hệ) với bộ theme đổi bằng một dòng cấu hình

[liên kết](https://github.com/hhhrrrttt222111/developer-portfolio) · `hhhrrrttt222111/developer-portfolio` · license: Apache-2.0 (LICENSE) · ★ 728 (2026-12-18) · đọc mã tại `fbb3b053`

**Vì sao hay:**

- src/pages/Main/Main.js xếp 13 component theo thứ tự Navbar, Landing, About, Education, Skills, Experience, Projects, Achievement, Services, Testimonials, Blog, Contacts, Footer; có thêm trang /blog và /projects trong App.js.
- src/theme/theme.js xuất mỗi theme là một object (primary, primary400, primary600, primary80/50/30, secondary, tertiary kèm biến thể alpha) và cả ảnh minh họa theo màu; src/data/themeData.js chọn bằng một dòng `theme: orangeThemeDark` từ 16 theme (8 màu x sáng/tối).
- src/data/ có 13 file (projectsData, experienceData, skillsData, testimonialsData...); mỗi dự án có tags, code, demo, image và mảng được map ra thẻ.
- Landing.js dùng breakpoint của Material UI (`t.breakpoints.down('sm')`) trong makeStyles; public/index.html có description, og:\*, twitter:card đầy đủ.

**Học được:**

- Tách palette thành object có thang độ đậm và biến thể alpha, chọn theme ở một file.
- Mỗi loại nội dung một file dữ liệu, component chỉ map.
- Bố cục portfolio đầy đủ: thứ tự section phản ánh luồng thuyết phục (giới thiệu, bằng chứng, dịch vụ, liên hệ).
- Thành phần lặp lại (Card cho Experience/Education/Achievement) dùng chung khuôn.

**Cách áp dụng:** Đọc src/pages/Main/Main.js, src/theme/theme.js, src/data/themeData.js và src/data/projectsData.js. Dùng thứ tự section và cách đặt tên palette cho portfolio/agency cá nhân cần nhiều mục.

**Tránh/giới hạn:** Style trộn Material UI makeStyles khai báo trong thân component (tạo lại mỗi lần render) và console.log ở App.js, không nên bắt chước. Ảnh SVG minh họa theo theme là tài sản của tác giả: không sao chép. Dùng react-router v5, CRA cũ. License Apache-2.0: giữ NOTICE/thông báo.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/App.js`, `src/pages/Main/Main.js`, `src/theme/theme.js`, `src/data/themeData.js`, `src/data/projectsData.js`, `src/components/Projects/Projects.js`, `src/components/Projects/Projects.css`, `src/components/Landing/Landing.js`, `public/index.html`.

Nguồn ghim: [src/pages/Main/Main.js](<https://github.com/hhhrrrttt222111/developer-portfolio/blob/fbb3b053a617abb946a36abb4af574182e57f4a2/src/pages/Main/Main.js>), [src/theme/theme.js](<https://github.com/hhhrrrttt222111/developer-portfolio/blob/fbb3b053a617abb946a36abb4af574182e57f4a2/src/theme/theme.js>), [src/data/themeData.js](<https://github.com/hhhrrrttt222111/developer-portfolio/blob/fbb3b053a617abb946a36abb4af574182e57f4a2/src/data/themeData.js>), [src/data/projectsData.js](<https://github.com/hhhrrrttt222111/developer-portfolio/blob/fbb3b053a617abb946a36abb4af574182e57f4a2/src/data/projectsData.js>).

## Astro Sphere (portfolio + blog Astro tối giản) (8/10)

**Là khuôn chuẩn cho:** khuôn trang portfolio + blog Astro với content collection có schema, hiệu ứng nền sao/hạt cho chủ đề tối và hiện dần theo thứ tự

[liên kết](https://github.com/markhorn-dev/astro-sphere) · `markhorn-dev/astro-sphere` · license: MIT (LICENSE, Mark Horn 2024) · ★ 697 (2026-12-18) · đọc mã tại `f7e3a40f`

**Vì sao hay:**

- src/content/config.ts định nghĩa 4 collection (work, blog, projects, legal) bằng zod; `work` có dateStart và `dateEnd: z.union([z.coerce.date(), z.string()])` để ghi "Present"; blog/projects có tags, draft, demoUrl, repoUrl.
- src/pages/index.astro lấy 3 bài/3 dự án mới nhất đã lọc draft và sắp theo ngày, rồi dựng hero + danh sách; nền chia theo chủ đề (`dark:block` cho sao, `block dark:hidden` cho hạt).
- public/js/animate.js thêm lớp `show` cho từng phần tử `.animate` cách nhau `index * 150` ms và chạy lại ở sự kiện astro:after-swap (ViewTransitions).
- public/js/theme.js tắt tạm mọi transition (`transition: none !important`) khi đổi chủ đề rồi lưu vào localStorage, tránh nhấp nháy từng phần tử.
- BaseHead.astro có canonical, Open Graph, Twitter card, sitemap, RSS, preload font; Header/Drawer dùng aria-label cho nút (theme, search, rss, drawer); src/consts.ts gom SITE/LINKS/SOCIALS.

**Học được:**

- Content collection + schema zod cho từng loại nội dung, lọc draft và sắp xếp ngay ở trang.
- Hiện dần theo thứ tự bằng một script nhỏ (150ms mỗi bước) thay cho thư viện chuyển động.
- Đổi chủ đề: vô hiệu hóa transition trong khoảnh khắc đổi.
- Gom hằng số site (tiêu đề, link, social) vào một file consts.

**Cách áp dụng:** Đọc src/content/config.ts, src/pages/index.astro và public/js/animate.js + theme.js. Bắt chước schema và cách dựng trang chủ cho portfolio/blog của một người sáng tạo; chuyển động nền chỉ dùng khi hợp thương hiệu.

**Tránh/giới hạn:** Hiệu ứng nền (sao, thiên thạch, particles) chạy liên tục và không thấy xử lý prefers-reduced-motion (đã grep src và public/js). Không sao chép font Atkinson, ảnh, bài viết mẫu, tên tác giả. License MIT: giữ thông báo.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/content/config.ts`, `src/pages/index.astro`, `src/components/BaseHead.astro`, `src/components/Header.astro`, `src/consts.ts`, `public/js/animate.js`, `public/js/theme.js`, `tailwind.config.mjs`.

Nguồn ghim: [src/content/config.ts](<https://github.com/markhorn-dev/astro-sphere/blob/f7e3a40f20e1267d7fbbb7b6dd868df1845e1d82/src/content/config.ts>), [src/pages/index.astro](<https://github.com/markhorn-dev/astro-sphere/blob/f7e3a40f20e1267d7fbbb7b6dd868df1845e1d82/src/pages/index.astro>), [public/js/animate.js](<https://github.com/markhorn-dev/astro-sphere/blob/f7e3a40f20e1267d7fbbb7b6dd868df1845e1d82/public/js/animate.js>), [src/components/BaseHead.astro](<https://github.com/markhorn-dev/astro-sphere/blob/f7e3a40f20e1267d7fbbb7b6dd868df1845e1d82/src/components/BaseHead.astro>).

## Portfolio HTML thuần (CommunityPro) (8/10)

**Là khuôn chuẩn cho:** khuôn trang portfolio một trang HTML/CSS/JS thuần: hero, lưới dự án, chân trang, chủ đề sáng/tối bằng biến CSS, menu hamburger

[liên kết](https://github.com/CommunityPro/portfolio-html) · `CommunityPro/portfolio-html` · license: MIT (LICENSE, Communitypro 2022) · ★ 673 (2026-12-18) · đọc mã tại `6a3ea3f1`

**Vì sao hay:**

- src/css/style.css mở đầu bằng khối :root token: --primary-color #ffcd42, --bg-primary, --text-color, --card-background, --shadow, ba bề rộng --width-small 600px / --width-medium 1100px / --width-large 1300px; khối `[data-theme="dark"]` ghi đè đúng các biến đó.
- src/index.html chia rõ `<header id="hero">` gồm nav + `section.header-container`, rồi `<section id="projects" class="project-container container">` và `<footer id="footer">`; head có og:\*/twitter:\* và Metatags.md hướng dẫn tạo thẻ meta.
- src/js/script.js xử lý hamburger (toggle lớp active, đóng menu khi bấm link) và công tắc chủ đề `data-theme` có lưu cho lần sau; CSS responsive ở 1000px (lưới 2 cột) và 670px (menu cố định trượt từ phải `right: -100vw`).
- src/css/utilities.css tách tiện ích dùng lại (`.container` max-width: var(--width-medium), `.btn` bo 30px, .btn-primary/secondary) khỏi style.css.

**Học được:**

- Tách style.css (bố cục) và utilities.css (container, nút).
- Token màu + bề rộng trong :root, chủ đề tối chỉ ghi đè biến.
- Menu di động bằng position fixed + chuyển right, không cần thư viện.
- Kèm tài liệu hướng dẫn thẻ meta cho người dùng cuối.

**Cách áp dụng:** Đọc src/index.html, src/css/style.css (khối biến) và src/js/script.js. Dùng làm điểm khởi đầu cho trang một trang tĩnh của freelancer, không cần bước build.

**Tránh/giới hạn:** Đây là mẫu cộng đồng: nav có link `#` giả, breakpoint 768 để trống, hai hàm switchTheme trùng tên trong script.js, ảnh logo/profile thay bằng của bạn. Menu và công tắc chủ đề thiếu aria. License MIT: giữ thông báo.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/index.html`, `src/css/style.css`, `src/css/utilities.css`, `src/js/script.js`, `Metatags.md`.

Nguồn ghim: [src/index.html](<https://github.com/CommunityPro/portfolio-html/blob/6a3ea3f1a087475dc0081d7b8d9ebcc880e3616a/src/index.html>), [src/css/style.css](<https://github.com/CommunityPro/portfolio-html/blob/6a3ea3f1a087475dc0081d7b8d9ebcc880e3616a/src/css/style.css>), [src/css/utilities.css](<https://github.com/CommunityPro/portfolio-html/blob/6a3ea3f1a087475dc0081d7b8d9ebcc880e3616a/src/css/utilities.css>), [src/js/script.js](<https://github.com/CommunityPro/portfolio-html/blob/6a3ea3f1a087475dc0081d7b8d9ebcc880e3616a/src/js/script.js>).

## WowFolio (portfolio HTML/CSS/JS thuần, BEM, một biến màu RGB) (8/10)

**Là khuôn chuẩn cho:** khuôn trang portfolio một trang thuần với hệ rem 62,5%, tên lớp BEM và toàn bộ màu nhấn sinh từ một biến RGB

[liên kết](https://github.com/rammcodes/WowFolio) · `rammcodes/WowFolio` · license: MIT (LICENSE, Ram Maheshwari 2023) · ★ 595 (2026-12-18) · đọc mã tại `a18a1635`

**Vì sao hay:**

- style.css đặt `--themeColor: 29, 161, 242;` ở :root (định dạng R,G,B) để dùng cho cả rgb() lẫn rgba() với độ trong suốt khác nhau; đổi màu thương hiệu chỉ sửa một dòng.
- Hệ cỡ chữ: `html { font-size: 62.5% }` rồi giảm 60%, 58%, 56% ở 1200px/900px/600px (comment ghi 75em, 56.25em, 37.5em); mọi kích thước sau đó tính theo rem.
- index.html chia `header.main-header`, `#home-hero`, `#about`, `.skills-showcase`, `#projects`, `#contact`, `footer.main-footer`; tên lớp BEM như `main-header__sm-menu--active`.
- script.js dựng menu toàn màn hình mobile bằng trễ lần lượt cho 4 link (0,5s; 0,8s; 1,1s; 1,4s) và đảo lại khi đóng.

**Học được:**

- Biến màu dạng thành phần RGB cho phép tạo biến thể trong suốt mà không thêm token.
- Đặt html 62,5% rồi co dần theo breakpoint để cả trang co giãn.
- BEM đặt tên theo khối + trạng thái.
- Menu mobile xuất hiện lần lượt bằng transition-delay.

**Cách áp dụng:** Đọc style.css (đầu file), index.html rồi script.js. Dùng khi cần trang portfolio/landing tĩnh không build và một màu thương hiệu dễ đổi.

**Tránh/giới hạn:** Chỉ có 1 biến (không có chủ đề tối), script.js lặp lại thao tác từng link thay vì vòng lặp, ảnh dùng alt chung chung. Font PT Sans nạp từ Google, ảnh/logo không sao chép. License MIT: giữ thông báo.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `style.css`, `index.html`, `script.js`.

Nguồn ghim: [style.css](<https://github.com/rammcodes/WowFolio/blob/a18a1635363c7127b81ad68cf5dd0c2afc86a034/style.css>), [index.html](<https://github.com/rammcodes/WowFolio/blob/a18a1635363c7127b81ad68cf5dd0c2afc86a034/index.html>), [script.js](<https://github.com/rammcodes/WowFolio/blob/a18a1635363c7127b81ad68cf5dd0c2afc86a034/script.js>).

## Space Portfolio (Next.js 14, nền vũ trụ, chuyển động Framer) (8/10)

**Là khuôn chuẩn cho:** khuôn trang portfolio tối giàu hiệu ứng: hero có video nền, canvas sao, các biến thể chuyển động dùng lại, thẻ dự án đơn giản

[liên kết](https://github.com/sanidhyy/space-portfolio) · `sanidhyy/space-portfolio` · license: MIT (LICENSE, Sanidhya Kumar Verma 2024) · ★ 553 (2026-12-18) · đọc mã tại `a97fc010`

**Vì sao hay:**

- app/page.tsx ghép đúng 4 section (Hero, Skills, Encryption, Projects) trong `flex flex-col gap-20`; mỗi section là component riêng ở components/main, phần con ở components/sub.
- lib/motion.ts xuất sẵn các biến thể Framer Motion (`slideInFromLeft(delay)`, slideInFromRight, slideInFromTop) với dịch chuyển 100px, thời lượng 0.5s, nên mọi phần tử vào theo cùng một ngôn ngữ chuyển động.
- components/main/hero.tsx đặt `<video autoPlay muted loop>` nền (blackhole.webm) với z âm; app/layout.tsx đặt nền #030014, themeColor cùng giá trị và StarsCanvas dùng chung cho mọi trang.
- components/sub/project-card.tsx: toàn thẻ là một Link `rel="noreferrer noopener"`, ảnh có alt = tiêu đề, viền #2A0E61, tiêu đề text-2xl; dữ liệu danh sách nằm ở constants/index.ts.

**Học được:**

- Tách biến thể chuyển động thành hàm nhận delay để cả trang dùng một bộ.
- Trang chủ chỉ là danh sách section; nội dung và ảnh nằm ở constants.
- Nền động (video + canvas sao) đặt ở layout, nội dung đặt trên với z-index.
- Thẻ dự án là một link bao toàn thẻ, giữ rel an toàn.

**Cách áp dụng:** Đọc app/page.tsx, lib/motion.ts, components/main/hero.tsx, components/sub/project-card.tsx. Dùng làm mẫu bố cục + chuyển động cho portfolio/landing của studio sáng tạo cần cảm giác điện ảnh.

**Tránh/giới hạn:** Không thấy prefers-reduced-motion (đã grep app/ và components/), video nền autoPlay tốn băng thông. Không sao chép video, ảnh, logo kỹ năng, nội dung thương hiệu. Màu viết cứng dạng mã hex trong className, chưa có token đặt tên. License MIT: giữ thông báo.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `app/page.tsx`, `app/layout.tsx`, `app/globals.css`, `lib/motion.ts`, `components/main/hero.tsx`, `components/sub/project-card.tsx`, `constants/index.ts`.

Nguồn ghim: [app/page.tsx](<https://github.com/sanidhyy/space-portfolio/blob/a97fc010e773b4d8ebe75316db49c7ac68539f7e/app/page.tsx>), [lib/motion.ts](<https://github.com/sanidhyy/space-portfolio/blob/a97fc010e773b4d8ebe75316db49c7ac68539f7e/lib/motion.ts>), [components/main/hero.tsx](<https://github.com/sanidhyy/space-portfolio/blob/a97fc010e773b4d8ebe75316db49c7ac68539f7e/components/main/hero.tsx>), [components/sub/project-card.tsx](<https://github.com/sanidhyy/space-portfolio/blob/a97fc010e773b4d8ebe75316db49c7ac68539f7e/components/sub/project-card.tsx>).

## chanhdai.com: portfolio Next.js dạng panel kẻ đường với dữ liệu theo tính năng (7/10)

**Là khuôn chuẩn cho:** khuôn trang portfolio kiêm blog cá nhân: các panel có đường kẻ viền, dữ liệu mỗi mục (dự án, kinh nghiệm, số liệu) tách thành module riêng, kèm JSON-LD và llms.txt

[liên kết](https://github.com/ncdai/chanhdai.com) · `ncdai/chanhdai.com` · license: MIT (kèm TRADEMARK.md loại trừ tài sản thương hiệu) · ★ 2.459 (2026-12-18) · đọc mã tại `85c6801f`

**Vì sao hay:**

- AGENTS.md ghi bản đồ thư mục: src/features/ gồm doc, blog, portfolio, sponsor, bookmark; dữ liệu portfolio ở src/features/portfolio/data/ (projects.tsx, experiences.tsx, education.ts, awards.tsx, numbers.ts).
- components/panel.tsx định nghĩa Panel/PanelHeader/PanelTitle bằng data-slot và class 'screen-line-top screen-line-bottom border-x border-x-line': mọi section giống nhau về khung và đường kẻ; title dùng text-3xl tracking-tight text-balance.
- src/styles/globals.css (705 dòng) khai báo @theme inline ánh xạ token ngữ nghĩa (--color-background, --color-line, --color-link, --color-surface, --color-code...) vào biến CSS, thêm @custom-variant supports-timeline-scroll cho hiệu ứng gắn với cuộn có kiểm tra @supports.
- Số liệu động qua numbers.json do một script đồng bộ ghi, numbers.ts ghi chú chỉ sửa bằng pnpm numbers:sync; app/ có sitemap.ts, robots.ts, manifest.webmanifest, nhóm route (llms), (rss), og và src/config/json-ld.ts cho Person.

**Học được:**

- Tạo component khung (Panel) dùng data-slot để mọi section nhất quán, thay vì lặp class.
- Tổ chức dữ liệu theo tính năng (features/portfolio/data) tách khỏi component.
- Ánh xạ token ngữ nghĩa qua @theme inline để chuyển sáng/tối.
- Phát nội dung cho máy: JSON-LD Person, RSS, llms, sitemap, robots, OG.

**Cách áp dụng:** Đọc AGENTS.md, src/features/portfolio/components/panel.tsx, src/styles/globals.css và src/config/json-ld.ts. Dùng khuôn panel + dữ liệu theo tính năng cho portfolio, hồ sơ nghệ sĩ hoặc trang studio nhỏ có blog.

**Tránh/giới hạn:** TRADEMARK.md loại trừ khỏi MIT: tên, handle, tên miền chanhdai/ncdai, logo/wordmark (cả SVG), avatar và chân dung; không sao chép các thứ này, chỉ ghi "Based on" nếu cần. Có quảng cáo Carbon và dữ liệu nhà tài trợ cần gỡ. Repo kiêm shadcn registry nên lớn, chưa đọc phần registry.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `AGENTS.md`, `TRADEMARK.md`, `src/features/portfolio/components/panel.tsx`, `src/features/portfolio/data/numbers.ts`, `src/features/portfolio/data/projects.tsx`, `src/styles/globals.css`, `LICENSE`.

Nguồn ghim: [AGENTS.md](<https://github.com/ncdai/chanhdai.com/blob/85c6801fb40b8b00740d3d017a1742b10d375f01/AGENTS.md>), [TRADEMARK.md](<https://github.com/ncdai/chanhdai.com/blob/85c6801fb40b8b00740d3d017a1742b10d375f01/TRADEMARK.md>), [src/features/portfolio/components/panel.tsx](<https://github.com/ncdai/chanhdai.com/blob/85c6801fb40b8b00740d3d017a1742b10d375f01/src/features/portfolio/components/panel.tsx>), [src/styles/globals.css](<https://github.com/ncdai/chanhdai.com/blob/85c6801fb40b8b00740d3d017a1742b10d375f01/src/styles/globals.css>).

## vscode-portfolio: portfolio dạng cửa sổ IDE có theme và command palette (7/10)

**Là khuôn chuẩn cho:** khuôn trang portfolio lập trình viên dựng như giao diện VS Code: activity bar, explorer, tab, status bar, command palette, 12 theme đổi được

[liên kết](https://github.com/itsnitinr/vscode-portfolio) · `itsnitinr/vscode-portfolio` · license: MIT · ★ 1.270 (2026-12-18) · đọc mã tại `8862ca26`

**Vì sao hay:**

- Toàn bộ nội dung cá nhân gom ở portfolio.config.ts (profile, routes, extensions, project); app/sitemap.ts và manifest đọc lại từ đây, lọc route /settings khỏi sitemap.
- styles/themes.css (472 dòng): mỗi theme chỉ khai báo bảng màu gốc; các token dẫn xuất (--text-muted, --border, --list-active-bg: rgba(var(--accent-color-rgb), 0.16)) tính chung cho [data-theme] nên thêm theme chỉ cần màu nền gốc.
- lib/themes.ts liệt kê 12 theme (10 dark, 2 light) với id/type; lib/bootScript.ts chạy inline trước khi vẽ để áp theme từ localStorage, tránh nháy sai màu.
- components/ActivityBar.tsx dùng nav aria-label="Activity bar", aria-pressed, aria-current="page"; CommandPalette.tsx là role="dialog" aria-modal; styles/globals.css có khối prefers-reduced-motion: reduce.

**Học được:**

- Chia token thành màu gốc theo theme và token dẫn xuất tính chung bằng rgba(var(--fg-rgb), alpha).
- Script nhỏ chạy trong head để áp theme trước first paint.
- Dựng giao diện lạ (IDE) vẫn giữ vai trò ARIA đúng cho nav, dialog, nút bật tắt.
- Mỗi component một CSS module, kèm file config trung tâm cho nội dung.

**Cách áp dụng:** Đọc styles/themes.css, lib/themes.ts, lib/bootScript.ts và components/ActivityBar.tsx. Dùng cơ chế theme + boot script cho portfolio hoặc trang công cụ cần nhiều giao diện; chỉ mượn ý tưởng IDE nếu đối tượng là lập trình viên.

**Tránh/giới hạn:** Không sao chép tên, nội dung, ảnh tác giả; tên và biểu tượng VS Code/GitHub là nhãn hiệu của bên khác, màu theme gắn tên (Dracula, Nord...) có license riêng chưa kiểm. Mô phỏng IDE tốn công trên mobile (chỉ thấy vài mốc max-width 480-640px). AGENTS.md trong repo là khối tự sinh của Next, không phải luật dự án.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `portfolio.config.ts`, `styles/themes.css`, `lib/themes.ts`, `lib/bootScript.ts`, `components/ActivityBar.tsx`, `components/CommandPalette.tsx`, `app/sitemap.ts`, `styles/globals.css`, `LICENSE`.

Nguồn ghim: [portfolio.config.ts](<https://github.com/itsnitinr/vscode-portfolio/blob/8862ca269bdf06caebef6dc960b168cfe4bc17d1/portfolio.config.ts>), [styles/themes.css](<https://github.com/itsnitinr/vscode-portfolio/blob/8862ca269bdf06caebef6dc960b168cfe4bc17d1/styles/themes.css>), [lib/themes.ts](<https://github.com/itsnitinr/vscode-portfolio/blob/8862ca269bdf06caebef6dc960b168cfe4bc17d1/lib/themes.ts>), [lib/bootScript.ts](<https://github.com/itsnitinr/vscode-portfolio/blob/8862ca269bdf06caebef6dc960b168cfe4bc17d1/lib/bootScript.ts>), [components/ActivityBar.tsx](<https://github.com/itsnitinr/vscode-portfolio/blob/8862ca269bdf06caebef6dc960b168cfe4bc17d1/components/ActivityBar.tsx>).

## theodorusclarence.com (bản cũ: website cá nhân Next.js + Tailwind) (7/10)

**Là khuôn chuẩn cho:** khuôn website cá nhân/blog Next.js với màu chủ đạo là biến RGB trong Tailwind, chế độ tối theo class và trang chủ có mục nổi bật (blog, dự án, shorts)

[liên kết](https://github.com/theodorusclarence/theodorusclarence.com) · `theodorusclarence/theodorusclarence.com` · license: GPL-3.0 (LICENSE) · ★ 821 (2026-12-18) · đọc mã tại `60e77f19`

**Vì sao hay:**

- tailwind.config.js khai báo `primary` 200-500 dạng `rgb(var(--tw-clr-primary-200) / <alpha-value>)` và `darkMode: 'class'`; globals.css đặt giá trị gốc `--tw-clr-primary-200: 219 255 0;` kèm chú thích hex, đổi bảng màu ở một nơi mà vẫn dùng được độ trong suốt.
- tailwind.config.js còn có màu `dark: '#0e1111'` và keyframes `flicker`, `tilt` cho chữ hiệu ứng neon/nghiêng.
- globals.css nạp Inter bản variable (weight 100 900) với `font-display: optional` và unicode-range chỉ latin, giảm dịch bố cục.
- src/pages/index.tsx lấy featured posts/projects/shorts từ lib/mdx.server, dùng `InView` của react-intersection-observer để chạy hiệu ứng khi cuộn tới, và ghép BlogCard, ProjectCard, ShortsCard; components/ chia theo nhóm (buttons, content, layout, links, images, table).

**Học được:**

- Màu chủ đạo là biến dạng thành phần RGB để Tailwind vẫn hỗ trợ alpha.
- Font variable subset + font-display optional.
- Trang chủ gom nội dung nổi bật từ nhiều loại (blog, dự án, shorts) bằng một hàm lấy featured.
- Chia components theo vai trò (buttons, content, layout, links).

**Cách áp dụng:** Đọc tailwind.config.js, src/styles/globals.css rồi src/pages/index.tsx. Bắt chước cách khai báo primary bằng biến RGB và nạp font cho site cá nhân/blog.

**Tránh/giới hạn:** Tác giả ghi đây là repo cũ, thiết kế mới đóng nguồn; license GPL-3.0 (copyleft), chỉ học khuôn không chép mã vào dự án đóng. Kèm Prisma/Spotify/Cloudinary, không cần cho portfolio. Không sao chép nội dung, ảnh, thương hiệu. Chỉ đọc 3 file mã chính, chưa kiểm a11y.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `tailwind.config.js`, `src/styles/globals.css`, `src/pages/index.tsx`.

Nguồn ghim: [tailwind.config.js](<https://github.com/theodorusclarence/theodorusclarence.com/blob/60e77f197368a03f93808f615d91a0b74199b7aa/tailwind.config.js>), [src/styles/globals.css](<https://github.com/theodorusclarence/theodorusclarence.com/blob/60e77f197368a03f93808f615d91a0b74199b7aa/src/styles/globals.css>), [src/pages/index.tsx](<https://github.com/theodorusclarence/theodorusclarence.com/blob/60e77f197368a03f93808f615d91a0b74199b7aa/src/pages/index.tsx>).

## Portfolio Template (HTML/CSS thuần, chú trọng ngữ nghĩa và focus) (7/10)

**Là khuôn chuẩn cho:** khuôn trang portfolio tĩnh một trang có ngữ nghĩa ARIA landmark, focus chỉ hiện cho người dùng bàn phím và thang cỡ chữ bằng biến

[liên kết](https://github.com/nisarhassan12/portfolio-template) · `nisarhassan12/portfolio-template` · license: GPL-3.0 (LICENSE.md); images/LICENSE.txt ghi MIT · ★ 731 (2026-12-18) · đọc mã tại `f3ed8859`

**Vì sao hay:**

- index.html dùng landmark rõ ràng: `<header class="header" role="banner" id="top">`, nav role=navigation, `<main role="main">`, footer role=contentinfo; thứ tự work, clients, about, contact.
- index.js cài lớp `user-is-tabbing` lên body khi phím Tab được bấm và gỡ khi chuột bấm, để chỉ hiện viền focus cho người dùng bàn phím; nút Back to Top hiện/ẩn bằng visibility+opacity.
- index.css khai báo thang chữ bằng biến (`--font-size-small: 1.8rem` ... `--font-size-large: 5.5rem`, `--font-size-huge: 7.5rem`), line-height 1.7/1.2 và bảng màu (--pink #ff3258, --white #f0e9f2).
- Ảnh dự án đều có thẻ img kèm alt, icon mạng xã hội có alt và title; kho có 3 file mã (index.html 275 dòng, index.css 613 dòng, index.js 43 dòng).

**Học được:**

- Landmark và role đặt rõ trên header/main/footer.
- Kỹ thuật focus chỉ cho bàn phím bằng lớp trên body.
- Thang chữ và line-height đặt thành biến.
- Trang portfolio tĩnh gọn trong 3 file.

**Cách áp dụng:** Đọc index.html (đầu và cấu trúc), index.js rồi khối :root của index.css. Bắt chước focus bàn phím và landmark cho mọi trang portfolio tĩnh.

**Tránh/giới hạn:** Alt trùng/sai (hai ảnh đều ghi "Project 1", ảnh about alt rỗng), một số alt kiểu Company 1/3 lặp lại: không bắt chước. License mã GPL-3.0 (copyleft; images/LICENSE.txt ghi MIT cho thư mục ảnh); font HK Grotesk và Jost kèm file riêng, không sao chép; ảnh/logo khách hàng giả là tài sản riêng.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `index.html`, `index.css`, `index.js`, `LICENSE.md`, `images/LICENSE.txt`.

Nguồn ghim: [index.html](<https://github.com/nisarhassan12/portfolio-template/blob/f3ed88590be4f2b68ef952430d42cb3b0476b745/index.html>), [index.css](<https://github.com/nisarhassan12/portfolio-template/blob/f3ed88590be4f2b68ef952430d42cb3b0476b745/index.css>), [index.js](<https://github.com/nisarhassan12/portfolio-template/blob/f3ed88590be4f2b68ef952430d42cb3b0476b745/index.js>).

## Portfolio 3D (Three.js + GSAP, phòng 3D cuộn theo trang) (7/10)

**Là khuôn chuẩn cho:** khuôn trang giới thiệu sáng tạo có cảnh 3D: lớp Experience (Three.js) tách module, tải tài nguyên có preloader, cuộn trang điều khiển camera bằng GSAP ScrollTrigger

[liên kết](https://github.com/andrewwoan/abigail-bloom-portolio-bokoko33) · `andrewwoan/abigail-bloom-portolio-bokoko33` · license: MIT (LICENSE.md, Andrew Woan 2023) · ★ 543 (2026-12-18) · đọc mã tại `3402ac0a`

**Vì sao hay:**

- Experience/ tổ chức như một engine nhỏ: Experience.js là singleton (`static instance`) nối Sizes, Time, Resources, Camera, Renderer, Theme, World, Preloader; Controls chỉ khởi tạo sau sự kiện `enablecontrols` của preloader.
- Experience/Utils/Sizes.js tính pixelRatio `Math.min(window.devicePixelRatio, 2)` và chia thiết bị mobile/desktop ở ngưỡng 968px, phát sự kiện switchdevice để cảnh đổi bố cục.
- Experience/World/Controls.js nối ASScroll (cuộn mượt) với `ScrollTrigger.scrollerProxy`, mỗi section điều khiển timeline GSAP riêng; Preloader.js tạo `new GSAP.timeline()` cho phần giới thiệu và tách chữ thành span để hiện từng ký tự.
- style.css đặt token chủ đề bằng biến (`--color-background-light: #FAF4E5`, hồng/xanh lá/xanh dương) và lớp .light-theme/.dark-theme gán lại, transition 0,5s cho nền/chữ.

**Học được:**

- Tách cảnh 3D thành lớp có singleton và phát sự kiện (resize, switchdevice, worldready).
- Giới hạn pixelRatio ở 2 và chia mobile/desktop theo ngưỡng.
- Cuộn trang đồng bộ timeline bằng scrollerProxy.
- Preloader che thời gian tải tài nguyên, chỉ bật điều khiển khi sẵn sàng.

**Cách áp dụng:** Đọc Experience/Experience.js, Experience/Utils/Sizes.js, Experience/World/Controls.js. Chỉ nên bắt chước kiến trúc khi trang cần cảnh 3D tương tác; trang thông thường dùng mẫu nhẹ hơn.

**Tránh/giới hạn:** Đây là bản dựng lại thiết kế của một tác giả khác (ghi trong mô tả), nên không sao chép thiết kế, mô hình 3D (.glb), ảnh, văn bản; chỉ học kiến trúc. Đã không đọc tài nguyên nhị phân. Nặng, cần dự phòng cho thiết bị yếu và prefers-reduced-motion (chưa thấy). License MIT: giữ thông báo.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `Experience/Experience.js`, `Experience/Utils/Sizes.js`, `Experience/Preloader.js`, `Experience/World/Controls.js`, `style.css`, `index.html`.

Nguồn ghim: [Experience/Experience.js](<https://github.com/andrewwoan/abigail-bloom-portolio-bokoko33/blob/3402ac0a989a38b7f9a221ee968836e223062e0d/Experience/Experience.js>), [Experience/Utils/Sizes.js](<https://github.com/andrewwoan/abigail-bloom-portolio-bokoko33/blob/3402ac0a989a38b7f9a221ee968836e223062e0d/Experience/Utils/Sizes.js>), [Experience/World/Controls.js](<https://github.com/andrewwoan/abigail-bloom-portolio-bokoko33/blob/3402ac0a989a38b7f9a221ee968836e223062e0d/Experience/World/Controls.js>), [style.css](<https://github.com/andrewwoan/abigail-bloom-portolio-bokoko33/blob/3402ac0a989a38b7f9a221ee968836e223062e0d/style.css>).

## aulianza.id (website cá nhân Next.js chia theo module) (7/10)

**Là khuôn chuẩn cho:** khuôn website cá nhân Next.js + Tailwind chia module theo tính năng (about, blog, contact, chat...), layout phản hồi theo trang và SEO cấu hình tập trung

[liên kết](https://github.com/aulianza/aulianza.id) · `aulianza/aulianza.id` · license: GPL-3.0 (LICENSE) · ★ 528 (2026-12-18) · đọc mã tại `e80405a8`

**Vì sao hay:**

- src/modules/ có thư mục theo tính năng (about, blog, chat, cmdpallete, contact...), mỗi cái có components/ và index.ts re-export (vd modules/contact/index.ts chỉ `import Contact from './components/Contact'`); Contact.tsx ghép SocialMediaList, BookACall, ContactForm.
- Nội dung tĩnh ở src/common/constant/ tách riêng (about.ts, careers.ts, education.ts, stacks.tsx, menu.tsx...), menu là mảng MenuItemProps có `isShow`.
- tailwind.config.js bật `darkMode: 'class'`, màu `dark: '#121212'`, `light: '#fafafa'` và biến font qua `var(--onestSans-font)`; globals.css lặp lại `--color-dark/--color-light` cho lớp .dark/.light.
- Layout (common/components/layouts/index.tsx) quyết định header đầy trang theo đường dẫn (blog, learn, playground) và ẩn nút chat ở /guestbook; next-seo.config.js cấu hình canonical, og:image 3 kích thước (800x600, 1200x630, 1600x900) và twitter card.
- Card.tsx dùng nền `hsla(0, 0%, 100%, 0.05)` kèm viền inset cùng độ trong suốt, kiểu thẻ kính mờ tối.

**Học được:**

- Chia theo tính năng: module/<tên>/components + index.ts.
- Constant tách khỏi component; menu là dữ liệu.
- SEO mặc định đặt trong một file next-seo.config.js với og:image nhiều kích thước.
- Thẻ kính mờ bằng nền trắng 5% + viền inset.

**Cách áp dụng:** Đọc src/modules/contact/\*, src/common/constant/menu.tsx, tailwind.config.js, next-seo.config.js. Dùng để tổ chức site cá nhân/blog của người làm sáng tạo khi có nhiều tính năng.

**Tránh/giới hạn:** License GPL-3.0 (copyleft): chỉ học cấu trúc, không chép mã vào dự án đóng. Repo kèm Prisma/Firebase/chat/AI nên phức tạp hơn nhu cầu portfolio; không sao chép ảnh, nội dung, thương hiệu tác giả. Chưa kiểm a11y.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `src/modules/contact/index.ts`, `src/modules/contact/components/Contact.tsx`, `src/common/constant/menu.tsx`, `src/common/components/layouts/index.tsx`, `src/common/components/elements/Card.tsx`, `src/common/styles/globals.css`, `tailwind.config.js`, `next-seo.config.js`.

Nguồn ghim: [src/modules/contact/components/Contact.tsx](<https://github.com/aulianza/aulianza.id/blob/e80405a8f5aeb87b0446ed60955310701044f88f/src/modules/contact/components/Contact.tsx>), [tailwind.config.js](<https://github.com/aulianza/aulianza.id/blob/e80405a8f5aeb87b0446ed60955310701044f88f/tailwind.config.js>), [next-seo.config.js](<https://github.com/aulianza/aulianza.id/blob/e80405a8f5aeb87b0446ed60955310701044f88f/next-seo.config.js>), [src/common/components/layouts/index.tsx](<https://github.com/aulianza/aulianza.id/blob/e80405a8f5aeb87b0446ed60955310701044f88f/src/common/components/layouts/index.tsx>).

## Devfolio (Gatsby + Tailwind, trang một cột tối giản) (7/10)

**Là khuôn chuẩn cho:** khuôn trang cá nhân tối giản kiểu tài liệu: tiêu đề section ở cột trái, nội dung bên phải, dữ liệu trong gatsby-config

[liên kết](https://github.com/RyanFitzgerald/devfolio) · `RyanFitzgerald/devfolio` · license: MIT (LICENSE.md, Ryan Fitzgerald 2020) · ★ 489 (2026-12-18) · đọc mã tại `66a7342a`

**Vì sao hay:**

- src/components/section/index.jsx là một wrapper duy nhất (tiêu đề + nội dung) với bảng lớp Tailwind gom thành object `classes`: `md:flex`, tiêu đề `md:max-w-150`, chữ `uppercase tracking-widest text-sm text-gray-600`, nội dung `md:pl-20`; mọi section dùng lại.
- src/pages/index.jsx đọc about/projects/experience/skills từ siteMetadata và chỉ dựng section khi dữ liệu có; mục blog chỉ hiện `{!noBlog && <SectionBlog posts={posts} />}`.
- gatsby-config.js chú thích rõ trường bắt buộc/tùy chọn (`// Optional: List your projects, they must have name and description`), nên người dùng chỉ sửa một file.
- tailwind.config.js rất nhỏ: chỉ thêm breakpoint `xs: '480px'`; src/components/seo/index.jsx dùng Helmet tạo title dạng "trang | tên site", description và og:title.

**Học được:**

- Một component Section làm khuôn cho mọi khối nội dung, lớp CSS gom thành object cho dễ đọc.
- Section chỉ render khi dữ liệu tồn tại.
- Giữ cấu hình Tailwind tối thiểu, đặt kiểu bài viết trong @layer base (.blog-content).
- SEO là một component nhận title/description, ghép với tên site.

**Cách áp dụng:** Đọc src/components/section/index.jsx, src/pages/index.jsx rồi gatsby-config.js. Bắt chước khuôn cột trái-phải và dữ liệu một file cho trang cá nhân hoặc CV trực tuyến.

**Tránh/giới hạn:** Gatsby/Tailwind phiên bản cũ (có `fields: [frontmatter___date]` kiểu Gatsby 3-4), cần nâng khi tái dùng. Sao 489 (<500). Không sao chép tên, văn bản lorem, ảnh. Không có chủ đề tối. License MIT: giữ thông báo.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/components/section/index.jsx`, `src/components/section-projects/index.jsx`, `src/pages/index.jsx`, `src/components/seo/index.jsx`, `gatsby-config.js`, `tailwind.config.js`, `src/css/index.css`.

Nguồn ghim: [src/components/section/index.jsx](<https://github.com/RyanFitzgerald/devfolio/blob/66a7342adace2f6872443eaf0ab673f0a9bed322/src/components/section/index.jsx>), [src/pages/index.jsx](<https://github.com/RyanFitzgerald/devfolio/blob/66a7342adace2f6872443eaf0ab673f0a9bed322/src/pages/index.jsx>), [gatsby-config.js](<https://github.com/RyanFitzgerald/devfolio/blob/66a7342adace2f6872443eaf0ab673f0a9bed322/gatsby-config.js>), [tailwind.config.js](<https://github.com/RyanFitzgerald/devfolio/blob/66a7342adace2f6872443eaf0ab673f0a9bed322/tailwind.config.js>).

## Portfolio Next.js điều khiển bằng file cấu hình + token HSL (7/10)

**Là khuôn chuẩn cho:** khuôn trang portfolio/blog cá nhân: toàn bộ nội dung nằm trong src/config/\*.ts, trang chủ ghép từ các thẻ lặp

[liên kết](https://github.com/iAmCorey/coreychiu-portfolio-template) · `iAmCorey/coreychiu-portfolio-template` · license: MIT (đọc LICENSE: giữ dòng bản quyền và thông báo MIT khi dùng lại mã) · ★ 459 (2026-12-18) · đọc mã tại `170f9e20`

**Vì sao hay:**

- src/config/infoConfig.ts gom nội dung bằng `export * from './career'`, './projects', './education'...; page.tsx chỉ import `headline, introduction, projects, techIcons` nên đổi nội dung không đụng JSX.
- src/app/page.tsx: hero lưới `grid-cols-1 md:grid-cols-2` (chữ trái, IconCloud phải), danh sách dự án `grid-cols-1 gap-x-8 gap-y-12 sm:grid-cols-2 md:grid-cols-3`.
- Career.tsx dùng `<dl>` với `<dt className="sr-only">Company</dt>` và `aria-label` cho khoảng ngày: thẻ kinh nghiệm có ngữ nghĩa cho trình đọc màn hình.
- src/styles/tailwind.css định nghĩa token HSL `--primary: 171 70% 40%`, `--radius: 0.75rem` cho cả :root và .dark; layout.tsx đặt title template `%s - ${name}` và link RSS trong metadata.

**Học được:**

- Tách nội dung ra src/config (một file/mảng mỗi mục) để trang chỉ là ghép thẻ
- Token màu dạng HSL không đơn vị trong :root/.dark, một màu nhấn duy nhất
- Thẻ danh sách dùng dl/dt sr-only thay cho div thuần
- Metadata dùng title template + RSS alternates; có sitemap.ts, robots.ts, feed/route.ts

**Cách áp dụng:** Mở src/app/page.tsx rồi src/config/infoConfig.ts và src/styles/tailwind.css. Bắt chước cách tách cấu hình và thẻ Career/Education cho trang giới thiệu cá nhân hay freelancer.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu (tên, bài viết, dự án của tác giả). Có analytics, GitHub snake, tweet grid phụ thuộc dịch vụ ngoài; icon cloud và logo công ty là tài sản riêng của tác giả. Chưa kiểm test và hiệu năng.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/app/page.tsx`, `src/app/layout.tsx`, `src/components/home/Career.tsx`, `src/styles/tailwind.css`, `src/config/infoConfig.ts`.

Nguồn ghim: [src/app/page.tsx](<https://github.com/iAmCorey/coreychiu-portfolio-template/blob/170f9e201cdd54f5ccacfaf387bf73eecbdf6ade/src/app/page.tsx>), [src/app/layout.tsx](<https://github.com/iAmCorey/coreychiu-portfolio-template/blob/170f9e201cdd54f5ccacfaf387bf73eecbdf6ade/src/app/layout.tsx>), [src/components/home/Career.tsx](<https://github.com/iAmCorey/coreychiu-portfolio-template/blob/170f9e201cdd54f5ccacfaf387bf73eecbdf6ade/src/components/home/Career.tsx>), [src/styles/tailwind.css](<https://github.com/iAmCorey/coreychiu-portfolio-template/blob/170f9e201cdd54f5ccacfaf387bf73eecbdf6ade/src/styles/tailwind.css>), [src/config/infoConfig.ts](<https://github.com/iAmCorey/coreychiu-portfolio-template/blob/170f9e201cdd54f5ccacfaf387bf73eecbdf6ade/src/config/infoConfig.ts>).

## Portfolio dev tối với Reveal framer-motion và font co theo màn hình (7/10)

**Là khuôn chuẩn cho:** khuôn trang portfolio một trang nền tối: Hero, About, Skills, Projects, Contact, Footer với cuộn hiện dần

[liên kết](https://github.com/shubh73/devfolio) · `shubh73/devfolio` · license: MIT (đọc LICENSE: giữ dòng bản quyền và thông báo MIT khi dùng lại mã), LICENSE.md ghi bản quyền 2022 của tác giả · ★ 453 (2026-12-18) · đọc mã tại `5b0b0dad`

**Vì sao hay:**

- pages/index.js xếp section theo thứ tự `<Hero> <About1> <Skills> <About2> <Projects> <Contact>` rồi `<Footer>`: một trang, thứ tự kể chuyện cố định.
- tailwind.config.js ghi đè toàn bộ bảng màu: `purple: "#8b31ff"`, indigo light/dark, hai thang gray light 1-4 và dark 1-5; thêm breakpoint `xs: "475px"`.
- styles/globals.scss co cỡ chữ gốc theo màn hình: 14px từ 320, 15px từ 768, 16px từ 1024, 18px từ 1536, 22px từ 2000: cả layout rem co theo.
- components/Reveal/Reveal.js bọc con bằng motion.div `initial {opacity 0, y 4rem}`, `whileInView`, `viewport={{ once: true }}`, ease [0.5,0,0,1].
- Loader.module.scss dùng `@media (prefers-reduced-motion: reduce)` để ẩn thanh tiến trình: có xử lý giảm chuyển động.

**Học được:**

- Bọc mọi section trong một Reveal dùng lại, chạy một lần (once: true)
- Co cỡ chữ gốc html theo breakpoint thay vì sửa từng text-size
- Bảng màu tự đặt thay màu mặc định Tailwind để cả trang chỉ có một tím + thang xám
- Tôn trọng prefers-reduced-motion trong loader

**Cách áp dụng:** Đọc pages/index.js, components/Reveal/Reveal.js và styles/globals.scss. Dùng cho portfolio lập trình viên/sáng tạo cần cảm giác nền tối, nhấn tím.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu (tên, bài viết, dự án của tác giả). Có Cursor tùy biến, SoundBar/âm thanh và Meteors trang trí: bật âm mặc định là xấu cho UX, nên bỏ. Dùng pages router và framer-motion cũ. Không sao chép tên 'calibre' font nếu không có giấy phép.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `pages/index.js`, `tailwind.config.js`, `styles/globals.scss`, `components/Reveal/Reveal.js`, `components/Loader/Loader.module.scss`.

Nguồn ghim: [pages/index.js](<https://github.com/shubh73/devfolio/blob/5b0b0dad6ee3c3eb68c9b26fff5115211155a228/pages/index.js>), [tailwind.config.js](<https://github.com/shubh73/devfolio/blob/5b0b0dad6ee3c3eb68c9b26fff5115211155a228/tailwind.config.js>), [styles/globals.scss](<https://github.com/shubh73/devfolio/blob/5b0b0dad6ee3c3eb68c9b26fff5115211155a228/styles/globals.scss>), [components/Reveal/Reveal.js](<https://github.com/shubh73/devfolio/blob/5b0b0dad6ee3c3eb68c9b26fff5115211155a228/components/Reveal/Reveal.js>), [components/Loader/Loader.module.scss](<https://github.com/shubh73/devfolio/blob/5b0b0dad6ee3c3eb68c9b26fff5115211155a228/components/Loader/Loader.module.scss>).

## Portfolio backend: token chữ clamp, kiểm tương phản, chuyển chế độ (7/10)

**Là khuôn chuẩn cho:** khuôn site portfolio có hệ token chữ co giãn, kiểm tương phản bằng script và công tắc 'chế độ' bằng link thật

[liên kết](https://github.com/randifajar/developer-portfolio) · `randifajar/developer-portfolio` · license: MIT (LICENSE, bản quyền 2026 Randi Fajar Wicaksono) · ★ 452 (2026-12-18) · đọc mã tại `38684d56`

**Vì sao hay:**

- src/app/globals.css khai thang chữ bằng clamp có thành phần rem, vd `--text-display-hero: clamp(2.5rem, 1.6rem + 4vw, 4.5rem)`, rồi `--text-body: 1rem`, `--text-meta: 0.875rem`: chín bậc theo thứ bậc nội dung.
- docs/design/v2/tokens.css ghi 'ĐÃ ĐO': 93 cặp màu kiểm, ngưỡng nội bộ 4.8 (cao hơn AA 4.5) và ngưỡng 3.3 chỉ cho viền điều khiển/focus; scripts/check-contrast.ts in cả ma trận (import `NON_TEXT_SCOPE`).
- src/components/layout/mode-switch.tsx dùng link thật cho ba chế độ (Overall/Backend/Infrastructure), `aria-current="page"`, nhãn ngắn 'Infra' dưới 640 px để khớp tên truy cập; route (modes)/backend, (modes)/infrastructure có opengraph-image.
- Có e2e/accessibility.spec.ts, sitemap.ts, robots.ts, workflows smoke-check và release-audit: kiểm tra chất lượng nằm trong CI.

**Học được:**

- Đo tương phản bằng script thay vì mắt, đặt ngưỡng nội bộ cao hơn chuẩn
- Thang chữ clamp có thành phần rem để zoom chữ vẫn hoạt động
- Công tắc chế độ là link thật, đánh dấu bằng aria-current và hình dạng
- Mỗi route có ảnh OG riêng

**Cách áp dụng:** Đọc docs/design/v2/tokens.css đầu file, scripts/check-contrast.ts và mode-switch.tsx. Dùng khi cần portfolio nghiêm ngặt về a11y và có nhiều 'góc nhìn' cho cùng một hồ sơ.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu (tên, bài viết, dự án của tác giả). Repo có kho tài liệu quy trình và CLAUDE.md riêng của tác giả; không sao chép nội dung/kế hoạch đó. Font Geist/Archivo có giấy phép OFL riêng. Chưa chạy test hay CI.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/app/globals.css`, `docs/design/v2/tokens.css`, `scripts/check-contrast.ts`, `src/components/layout/mode-switch.tsx`.

Nguồn ghim: [src/app/globals.css](<https://github.com/randifajar/developer-portfolio/blob/38684d562e0ed9a07a52f82e9986023a0853dba0/src/app/globals.css>), [docs/design/v2/tokens.css](<https://github.com/randifajar/developer-portfolio/blob/38684d562e0ed9a07a52f82e9986023a0853dba0/docs/design/v2/tokens.css>), [scripts/check-contrast.ts](<https://github.com/randifajar/developer-portfolio/blob/38684d562e0ed9a07a52f82e9986023a0853dba0/scripts/check-contrast.ts>), [src/components/layout/mode-switch.tsx](<https://github.com/randifajar/developer-portfolio/blob/38684d562e0ed9a07a52f82e9986023a0853dba0/src/components/layout/mode-switch.tsx>).

## Portfolio + blog Next.js/Sanity với hiện dần Slide và nền noise (7/10)

**Là khuôn chuẩn cho:** khuôn site portfolio kèm blog, dự án, ảnh (/photos) và trang heroes, nội dung đến từ Sanity

[liên kết](https://github.com/Evavic44/victoreke.com) · `Evavic44/victoreke.com` · license: MIT (LICENSE, bản quyền 2023 Victor Eke) · ★ 447 (2026-12-18) · đọc mã tại `9ec78cab`

**Vì sao hay:**

- app/ có route `about`, `blog/[post]`, `projects/[project]`, `photos`, `studio` (Sanity) và `blog/not-found.tsx`, `loading.tsx` riêng cho bài/dự án: đủ trạng thái tải và lỗi.
- app/components/pages/Heroes.tsx dựng danh sách `grid lg:grid-cols-4 md:grid-cols-2 grid-cols-1 gap-6` từ truy vấn `heroesQuery`; mỗi thẻ có viền `dark:border-zinc-800 border-zinc-200`.
- app/animation/Slide.tsx: hiện dần khi vào khung nhìn bằng `useInView(..., { once: true })`, từ `translateY: 10` về 0: độ dịch chỉ 10 px, kiềm chế.
- app/styles/globals.css phủ ảnh noise `background-size: 200px 200px` lên body, heading dùng biến font `--incognito`; layout.tsx đặt `metadataBase: new URL(options.url)` cho OG.

**Học được:**

- Mỗi route nội dung có loading + not-found riêng
- Một wrapper Slide dùng lại cho mọi khối thay vì animation rải rác
- Danh sách lưới 1/2/4 cột + dark: biến thể Tailwind trên từng thẻ
- Nền noise PNG nhỏ để tạo chất liệu cho trang tối giản

**Cách áp dụng:** Đọc app/page.tsx, app/components/pages/Heroes.tsx, app/animation/Slide.tsx. Dùng cho portfolio có blog và nội dung quản lý bằng CMS headless.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu (tên, bài viết, dự án của tác giả). Cần Sanity project, Buy-me-a-coffee, comments (Giscus): phụ thuộc dịch vụ. Ảnh, noise.png, font 'Incognito' và danh sách 'heroes' là của tác giả.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `app/page.tsx`, `app/components/pages/Heroes.tsx`, `app/animation/Slide.tsx`, `app/styles/globals.css`, `app/layout.tsx`.

Nguồn ghim: [app/page.tsx](<https://github.com/Evavic44/victoreke.com/blob/9ec78cabd00e36c758bb7f82e628d385b11dfa04/app/page.tsx>), [app/components/pages/Heroes.tsx](<https://github.com/Evavic44/victoreke.com/blob/9ec78cabd00e36c758bb7f82e628d385b11dfa04/app/components/pages/Heroes.tsx>), [app/animation/Slide.tsx](<https://github.com/Evavic44/victoreke.com/blob/9ec78cabd00e36c758bb7f82e628d385b11dfa04/app/animation/Slide.tsx>), [app/styles/globals.css](<https://github.com/Evavic44/victoreke.com/blob/9ec78cabd00e36c758bb7f82e628d385b11dfa04/app/styles/globals.css>), [app/layout.tsx](<https://github.com/Evavic44/victoreke.com/blob/9ec78cabd00e36c758bb7f82e628d385b11dfa04/app/layout.tsx>).

## Portfolio freelancer: atomic design, case study, trang recruiter (7/10)

**Là khuôn chuẩn cho:** khuôn site freelancer/tư vấn có trang case study xen kẽ trái-phải, trang dành cho nhà tuyển dụng, tổ chức component atomic

[liên kết](https://github.com/jakeherp/portfolio) · `jakeherp/portfolio` · license: MIT (LICENCE.md, bản quyền 2022 Jacob Herper) · ★ 447 (2026-12-18) · đọc mã tại `e358167f`

**Vì sao hay:**

- src/components chia `atoms/molecules/organisms/templates`, mỗi component một thư mục kèm `.stories.tsx`, `.test.tsx` và `__snapshots__` (vd Header): UI có test và Storybook.
- CaseStudy.tsx tính `isEven = index % 2 === 0` để đảo `md:flex-row` / `md:flex-row-reverse`: ảnh trái-phải xen kẽ, kèm logo khách (`alt={client.name}`).
- src/app/(user)/page.tsx: HeroSection rồi `<section id="tools" ...>` logo công cụ có `aria-label`; có thêm route `recruiters`, `uses`, `case-studies/[slug]`, `contact`; metadata có title, description, keywords.
- tailwind.config.js đặt `'off-black': '#14142B'` và thang grey 0-900 tông tím-xanh, `darkMode: 'class'`; SkipToContent.tsx dùng `sr-only ... focus:not-sr-only`.

**Học được:**

- Dựng phần lặp bằng atom/molecule có story + test
- Xen kẽ bố cục thẻ case study bằng chỉ số chẵn/lẻ
- Trang riêng 'recruiters' và 'uses' cho đối tượng cụ thể của freelancer
- Link bỏ qua nội dung (skip link) ngay đầu trang

**Cách áp dụng:** Đọc src/app/(user)/page.tsx, CaseStudy.tsx và tailwind.config.js. Áp dụng cho trang portfolio của agency nhỏ/freelancer cần case study và trang chuyển đổi.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu (tên, bài viết, dự án của tác giả). Dữ liệu lấy từ Sanity CMS (cần tài khoản), có Sentry; logo khách hàng và nội dung case study là của tác giả. Chưa chạy test.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/app/(user)/page.tsx`, `src/components/molecules/CaseStudy/CaseStudy.tsx`, `src/components/atoms/SkipToContent/SkipToContent.tsx`, `tailwind.config.js`.

Nguồn ghim: [src/app/(user)/page.tsx](<https://github.com/jakeherp/portfolio/blob/e358167f06a9fd24d1ab796e3a5bb249d472c927/src/app/(user)/page.tsx>), [src/components/molecules/CaseStudy/CaseStudy.tsx](<https://github.com/jakeherp/portfolio/blob/e358167f06a9fd24d1ab796e3a5bb249d472c927/src/components/molecules/CaseStudy/CaseStudy.tsx>), [src/components/atoms/SkipToContent/SkipToContent.tsx](<https://github.com/jakeherp/portfolio/blob/e358167f06a9fd24d1ab796e3a5bb249d472c927/src/components/atoms/SkipToContent/SkipToContent.tsx>), [tailwind.config.js](<https://github.com/jakeherp/portfolio/blob/e358167f06a9fd24d1ab796e3a5bb249d472c927/tailwind.config.js>).

## Trang cá nhân Next.js: tile cuộn, con trỏ splash có kiểm tra giảm chuyển động (7/10)

**Là khuôn chuẩn cho:** khuôn trang cá nhân một màn hình hero tương tác kèm trang projects/thoughts/uses/stats, token màu Tailwind v4

[liên kết](https://github.com/dlarroder/dalelarroder) · `dlarroder/dalelarroder` · license: MIT (LICENSE, bản quyền 2022 Dale Larroder) · ★ 444 (2026-12-18) · đọc mã tại `ab7ea07e`

**Vì sao hay:**

- app/tailwind.css dùng Tailwind v4: `@custom-variant dark (&:where(.dark, .dark *))`, token sáng `--accent: #8e2c3b` và tối `--accent: #e08592`, có `--surface-raised`, `--surface-sunk`, rồi ánh xạ qua `@theme inline`.
- app/components/splash-cursor.tsx bỏ mô phỏng khi `(prefers-reduced-motion: reduce)` hoặc thiết bị không có con trỏ tinh (`hover: hover) and (pointer: fine)`): hiệu ứng nặng có đường lùi.
- app/components/tiles/tile.tsx tính độ mờ theo tiến độ cuộn `Math.min(1, Math.max(0, progress * 4))`, và mờ dần khi `progress > 0.85`: chuyển cảnh theo cuộn, chạy trên Lenis (LenisProvider).
- hero.tsx giữ danh sách trang `['projects', 'thoughts', 'uses', 'stats']` và cột nội dung 672 px; có opengraph-image.tsx, sitemap.ts, robots.ts.

**Học được:**

- Hiệu ứng canvas nặng phải có điều kiện tắt cho reduced-motion và cảm ứng
- Dùng cặp token accent sáng/tối + surface-raised/sunk thay nhiều màu
- Chuyển cảnh theo cuộn bằng một hàm tiến độ thuần túy
- Giữ cột chữ hẹp (672 px) cho trang cá nhân

**Cách áp dụng:** Đọc app/tailwind.css, app/components/splash-cursor.tsx và tiles/tile.tsx. Dùng cho landing creative/studio muốn hero tương tác mà vẫn có đường lùi tiếp cận.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu (tên, bài viết, dự án của tác giả). Có tích hợp Spotify, WakaTime, GitHub contributions cần khóa API riêng. Chưa kiểm hiệu năng canvas. Tên, bio và các dự án là của tác giả.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `app/tailwind.css`, `app/components/splash-cursor.tsx`, `app/components/tiles/tile.tsx`, `app/components/hero/hero.tsx`, `app/page.tsx`.

Nguồn ghim: [app/tailwind.css](<https://github.com/dlarroder/dalelarroder/blob/ab7ea07e6b76c90278d92bfba625f0ef75af96ba/app/tailwind.css>), [app/components/splash-cursor.tsx](<https://github.com/dlarroder/dalelarroder/blob/ab7ea07e6b76c90278d92bfba625f0ef75af96ba/app/components/splash-cursor.tsx>), [app/components/tiles/tile.tsx](<https://github.com/dlarroder/dalelarroder/blob/ab7ea07e6b76c90278d92bfba625f0ef75af96ba/app/components/tiles/tile.tsx>), [app/components/hero/hero.tsx](<https://github.com/dlarroder/dalelarroder/blob/ab7ea07e6b76c90278d92bfba625f0ef75af96ba/app/components/hero/hero.tsx>), [app/page.tsx](<https://github.com/dlarroder/dalelarroder/blob/ab7ea07e6b76c90278d92bfba625f0ef75af96ba/app/page.tsx>).

## Portfolio kiểu bento bằng Astro (7/10)

**Là khuôn chuẩn cho:** khuôn trang chủ portfolio một trang dạng lưới bento các thẻ Card (works, blog, travel, guestbook)

[liên kết](https://github.com/Ladvace/astro-bento-portfolio) · `Ladvace/astro-bento-portfolio` · license: MIT (LICENSE, 'Gianmarco Cavallo and others'); font Departure Mono có LICENSE riêng · ★ 405 (2026-12-18) · đọc mã tại `e01ff42d`

**Vì sao hay:**

- src/pages/index.astro: lưới `grid gap-2 max-w-6xl ... md:grid-cols-2 ... lg:grid-rows-8 lg:grid-cols-4` cao `max(100dvh,750px)`; từng ô khai báo `colSpan`/`rowSpan` qua prop của Card.
- src/components/Card/index.astro có props `title, colSpan, rowSpan, href, height, padding, arrowCorner, prefetch` và chuỗi `chrome` gồm `rounded-lg border ... hover:border-primary-500`: một thẻ dùng lại cho mọi ô.
- Ba component (AvatarCompanion, ChristmasLights, GithubStarHint) đều có `@media (prefers-reduced-motion: reduce)`: hiệu ứng trang trí đều có khối giảm chuyển động.
- src/lib/card-grids.ts, card-morph.ts và layouts/BasicLayout, LayoutBlogPost, LayoutWork: tách bố cục theo kiểu trang; có thư mục guestbook gồm form, phân trang, trả lời.

**Học được:**

- Lưới bento: container lưới + Card nhận colSpan/rowSpan như prop
- Prefetch bằng prop (hover/viewport/load/tap) ngay trên thẻ liên kết
- Mọi hiệu ứng trang trí gói trong prefers-reduced-motion
- Tách layout theo loại trang (work, blog post, basic)

**Cách áp dụng:** Đọc src/pages/index.astro rồi src/components/Card/index.astro. Dùng cho trang chủ designer/dev cần tổng quan nhiều mục trong một màn hình.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu (tên, bài viết, dự án của tác giả). Nhiều trang trí (avatar dither blender, đèn Giáng sinh, sprite pixel) và font Departure Mono có license riêng ở src/assets/fonts: không sao chép. Guestbook cần backend. Chưa chạy build.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/pages/index.astro`, `src/components/Card/index.astro`, `src/components/AvatarCompanion.astro`.

Nguồn ghim: [src/pages/index.astro](<https://github.com/Ladvace/astro-bento-portfolio/blob/e01ff42dad0647f0e369422111232c571784b8ae/src/pages/index.astro>), [src/components/Card/index.astro](<https://github.com/Ladvace/astro-bento-portfolio/blob/e01ff42dad0647f0e369422111232c571784b8ae/src/components/Card/index.astro>), [src/components/AvatarCompanion.astro](<https://github.com/Ladvace/astro-bento-portfolio/blob/e01ff42dad0647f0e369422111232c571784b8ae/src/components/AvatarCompanion.astro>).

## Portfolio React điều khiển bằng JSON, theme sáng/tối (7/10)

**Là khuôn chuẩn cho:** khuôn portfolio React Vite có nội dung ở file JSON (profile/\*.json), route nạp lười, theme sáng/tối kiểu bento

[liên kết](https://github.com/mayankagarwal09/dev-portfolio) · `mayankagarwal09/dev-portfolio` · license: MIT (LICENSE.md) · ★ 401 (2026-12-18) · đọc mã tại `b079d4a5`

**Vì sao hay:**

- src/constants/endpoints.js ánh xạ 9 mục tới `profile/projects.json`, `profile/experiences.json`, ...: toàn bộ nội dung tải từ JSON, đổi nội dung không build lại.
- src/MainApp.jsx đọc `routes.json` rồi `React.lazy(() => import(`./components/${route.component}.jsx`))` để sinh Route: menu và trang do dữ liệu quyết định.
- src/theme/themes.js định nghĩa lightTheme/darkTheme với `accentColor: '#4f46e5'`, `accentColor2: '#7c3aed'`, `shadowSm`, `navbarBackground` trong suốt, cùng bộ khóa cho hai theme.
- ProjectCard.jsx là `<article className="tile ... span-4 project-card--featured">` với alt cho ảnh; useDarkMode.js lưu lựa chọn vào localStorage (`STORAGE_KEY = 'darkMode'`) và bọc try/catch.

**Học được:**

- Nội dung trong JSON + một bảng endpoints
- Sinh route từ dữ liệu bằng React.lazy
- Hai theme cùng bộ khóa, có accent thứ hai chỉ dùng cho gradient
- Thẻ ô lưới dùng lớp span-N để thẻ nổi bật chiếm 4 cột

**Cách áp dụng:** Đọc src/MainApp.jsx, src/theme/themes.js và public/profile/\*.json. Dùng cho portfolio cần người không biết code tự sửa nội dung qua JSON.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu (tên, bài viết, dự án của tác giả). React cũ kèm styled-components và nhiều CSS tay trong src/css; chưa kiểm bundle. Nội dung hồ sơ trong profile/\*.json là dữ liệu cá nhân của tác giả.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/MainApp.jsx`, `src/theme/themes.js`, `src/constants/endpoints.js`, `src/components/projects/ProjectCard.jsx`, `src/hooks/useDarkMode.js`.

Nguồn ghim: [src/MainApp.jsx](<https://github.com/mayankagarwal09/dev-portfolio/blob/b079d4a5b0a145623b6e4c87672788b56dde7fe6/src/MainApp.jsx>), [src/theme/themes.js](<https://github.com/mayankagarwal09/dev-portfolio/blob/b079d4a5b0a145623b6e4c87672788b56dde7fe6/src/theme/themes.js>), [src/constants/endpoints.js](<https://github.com/mayankagarwal09/dev-portfolio/blob/b079d4a5b0a145623b6e4c87672788b56dde7fe6/src/constants/endpoints.js>), [src/components/projects/ProjectCard.jsx](<https://github.com/mayankagarwal09/dev-portfolio/blob/b079d4a5b0a145623b6e4c87672788b56dde7fe6/src/components/projects/ProjectCard.jsx>), [src/hooks/useDarkMode.js](<https://github.com/mayankagarwal09/dev-portfolio/blob/b079d4a5b0a145623b6e4c87672788b56dde7fe6/src/hooks/useDarkMode.js>).

## Portfolio sáng tạo 3D với menu tròn (7/10)

**Là khuôn chuẩn cho:** khuôn trang chủ portfolio sáng tạo một màn hình: mô hình 3D nền, điều hướng tròn đặt theo góc, trang phụ về/dự án/liên hệ

[liên kết](https://github.com/codebucks27/Next.js-Creative-Portfolio-Website) · `codebucks27/Next.js-Creative-Portfolio-Website` · license: MIT (LICENSE.md, bản quyền 2024-present CODEBUCKS) · ★ 401 (2026-12-18) · đọc mã tại `1afc669b`

**Vì sao hay:**

- src/app/page.js chỉ gồm ảnh nền `fill` `opacity-50` + `<Navigation/>` + `<RenderModel><Wizard/></RenderModel>`: trang chủ là một cảnh, không cuộn.
- src/components/navigation/index.jsx tính `angleIncrement = 360 / BtnList.length`, đổi bố cục theo `useScreenSize` (480/768/1024) và dùng container framer-motion `staggerChildren: 0.3`.
- tailwind.config.js định nghĩa token qua biến `rgb(var(--background))`, `--accent: 254 254 91`, đổ bóng `glass-sm`, `animate spin-slow` 40 s và breakpoint `xs: '480px'`; data.js ghi lại bảng màu.
- Cấu trúc `(sub pages)` có layout riêng cho about/projects/contact; models 3D tách file `*Client.jsx` để chỉ chạy phía client.

**Học được:**

- Điều hướng tròn: chia góc đều theo số nút, rơi về danh sách ở màn nhỏ
- Token màu dạng `rgb(var(--x))` để đổi theme chỉ một chỗ
- Tách thành phần 3D thành file \*Client để SSR không lỗi
- Dữ liệu dự án/nút nằm trong src/app/data.js

**Cách áp dụng:** Đọc src/app/page.js, src/components/navigation/index.jsx và tailwind.config.js. Dùng khi khách muốn trang 'wow' tương tác 3D cho creative/game studio.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu (tên, bài viết, dự án của tác giả). Mô hình 3D (wizard, mũ, gậy), ảnh nền và âm thanh là tài sản riêng của tác giả/tutorial; LICENSE.md ghi 'CODEBUCKS' nên kiểm lại phạm vi trước khi dùng thương mại. Nặng, cần WebGL; chưa kiểm hiệu năng và a11y.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/app/page.js`, `src/app/data.js`, `tailwind.config.js`, `src/components/navigation/index.jsx`.

Nguồn ghim: [src/app/page.js](<https://github.com/codebucks27/Next.js-Creative-Portfolio-Website/blob/1afc669bc6018a0700a3a711f521f38771b8749f/src/app/page.js>), [src/app/data.js](<https://github.com/codebucks27/Next.js-Creative-Portfolio-Website/blob/1afc669bc6018a0700a3a711f521f38771b8749f/src/app/data.js>), [tailwind.config.js](<https://github.com/codebucks27/Next.js-Creative-Portfolio-Website/blob/1afc669bc6018a0700a3a711f521f38771b8749f/tailwind.config.js>), [src/components/navigation/index.jsx](<https://github.com/codebucks27/Next.js-Creative-Portfolio-Website/blob/1afc669bc6018a0700a3a711f521f38771b8749f/src/components/navigation/index.jsx>).

## Trang bio-link (thay Linktree) Next.js (7/10)

**Là khuôn chuẩn cho:** khuôn trang liên kết cá nhân một cột cho creator: avatar, mô tả, danh sách link bật/tắt bằng dữ liệu

[liên kết](https://github.com/realvjy/nxt-lnk) · `realvjy/nxt-lnk` · license: MIT (LICENSE.md) · ★ 382 (2026-12-18) · đọc mã tại `660fc4b4`

**Vì sao hay:**

- data/BioData.js gom hồ sơ (name, avatar, description, `nftAvatar: true`, footerText) và data/LinksData.js liệt kê link với `type`, `icon`, `on: true/false`: bật tắt link bằng cờ, không sửa JSX.
- public/noflash.js chọn theme trước khi vẽ: ưu tiên localStorage rồi `prefers-color-scheme: dark`, thêm lớp lên body: tránh nháy sáng/tối.
- styles/theme.config.js định nghĩa cặp light/dark với `bg.tertiary: 'rgba(0,0,0,0.03)'` và `text.secondary`, dùng với styled-components ThemeProvider.
- components/Seo.js dùng NextSeo với ảnh OG `width: 1200, height: 630` và twitter `summary_large_image`.

**Học được:**

- Tách hồ sơ và danh sách link thành file dữ liệu
- Script chống nháy theme chạy trước khi vẽ
- Cặp token bg/text cho sáng/tối trong một file
- SEO/OG ảnh 1200x630 tạo từ cấu hình

**Cách áp dụng:** Đọc data/LinksData.js, components/WebLinks.js và public/noflash.js. Dùng cho trang link-in-bio của nghệ sĩ/creator hoặc trang 'link' cho sự kiện.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu (tên, bài viết, dự án của tác giả). WebLinks.js dài 523 dòng, styled-components trộn nhiều logic; avatar, tiêu đề SVG (title.svg) và icon NFT là tài sản của tác giả. Link và tên mytiny.page/vjy.me là của tác giả.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `data/BioData.js`, `data/LinksData.js`, `components/Seo.js`, `styles/theme.config.js`, `public/noflash.js`, `components/WebLinks.js`.

Nguồn ghim: [data/BioData.js](<https://github.com/realvjy/nxt-lnk/blob/660fc4b468f9c9443bad54cef5d34676d6474336/data/BioData.js>), [data/LinksData.js](<https://github.com/realvjy/nxt-lnk/blob/660fc4b468f9c9443bad54cef5d34676d6474336/data/LinksData.js>), [components/Seo.js](<https://github.com/realvjy/nxt-lnk/blob/660fc4b468f9c9443bad54cef5d34676d6474336/components/Seo.js>), [styles/theme.config.js](<https://github.com/realvjy/nxt-lnk/blob/660fc4b468f9c9443bad54cef5d34676d6474336/styles/theme.config.js>), [public/noflash.js](<https://github.com/realvjy/nxt-lnk/blob/660fc4b468f9c9443bad54cef5d34676d6474336/public/noflash.js>), [components/WebLinks.js](<https://github.com/realvjy/nxt-lnk/blob/660fc4b468f9c9443bad54cef5d34676d6474336/components/WebLinks.js>).

## Website nhiếp ảnh: nửa trái cố định, nửa phải cuộn, thẻ thành phố (7/10)

**Là khuôn chuẩn cho:** khuôn trang chủ nhiếp ảnh chia đôi (slider ảnh cố định + cột thẻ cuộn) kèm bản đồ khám phá, ảnh theo thành phố, dashboard

[liên kết](https://github.com/ECarry/photography-website) · `ECarry/photography-website` · license: MIT (LICENSE, bản quyền Sera) · ★ 380 (2026-12-18) · đọc mã tại `1808bad0`

**Vì sao hay:**

- src/app/(home)/page.tsx: cột trái `lg:fixed lg:top-0 lg:left-0 lg:h-screen` chứa SliderView, cột phải cuộn gồm ProfileCard, LatestTravelCard, CitiesView; có `export const revalidate = 3600` (ISR 1 giờ) và prefetch tRPC.
- src/modules/home/ui/components/city-card.tsx: `AspectRatio ratio={0.75 / 1}` bọc BlurImage có `blurhash`, `sizes="(max-width: 767px) 100vw, ..."`, `quality={65}` và làm mờ khi hover chỉ trên lg.
- src/components/photo-carousel.tsx dùng Embla với Autoplay `autoplayDelay = 6000`, `stopOnInteraction: false`, chấm điều hướng theo scrollSnaps.
- Route group `(home)`, `(photograph)/p/[id]`, `(dashboard)`, `(auth)`: tách khu công khai, trang ảnh, quản trị; có `sitemap.ts`, `robots.ts` và `discover/` có bản đồ Mapbox.

**Học được:**

- Chia đôi màn hình: nửa fixed + nửa cuộn, về dọc khi dưới lg
- Ảnh dùng blurhash + sizes + quality thay vì ảnh lớn thô
- Carousel tự chạy 6 s nhưng không dừng khi người dùng tương tác
- Nhóm route theo vai trò (home/photograph/dashboard)

**Cách áp dụng:** Đọc src/app/(home)/page.tsx và city-card.tsx. Dùng cho site nhiếp ảnh có nhiều bộ ảnh theo địa điểm.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu (tên, bài viết, dự án của tác giả). DESIGN.md trong repo là tài liệu mô tả ngôn ngữ thiết kế của một hãng khác: không sao chép nội dung hay nhận diện đó. Cần S3, Mapbox, CMS tự dựng. Chưa kiểm dashboard.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/app/(home)/page.tsx`, `src/modules/home/ui/components/city-card.tsx`, `src/components/photo-carousel.tsx`, `src/app/globals.css`.

Nguồn ghim: [src/app/(home)/page.tsx](<https://github.com/ECarry/photography-website/blob/1808bad0bb2ae083a2eab0d72df76e1565448d70/src/app/(home)/page.tsx>), [src/modules/home/ui/components/city-card.tsx](<https://github.com/ECarry/photography-website/blob/1808bad0bb2ae083a2eab0d72df76e1565448d70/src/modules/home/ui/components/city-card.tsx>), [src/components/photo-carousel.tsx](<https://github.com/ECarry/photography-website/blob/1808bad0bb2ae083a2eab0d72df76e1565448d70/src/components/photo-carousel.tsx>), [src/app/globals.css](<https://github.com/ECarry/photography-website/blob/1808bad0bb2ae083a2eab0d72df76e1565448d70/src/app/globals.css>).

## Starter portfolio tối giản với hiện dần stagger và mục lục bài (7/10)

**Là khuôn chuẩn cho:** khuôn trang cá nhân một cột cực tối giản có bài viết MDX (guides/examples) và mục lục 'on this page'

[liên kết](https://github.com/raphaelsalaja/sylph) · `raphaelsalaja/sylph` · license: MIT (LICENSE.md) · ★ 344 (2026-12-18) · đọc mã tại `f6da0a73`

**Vì sao hay:**

- components/screens/home/index.tsx chỉ gồm tiêu đề, một đoạn, hai `<Posts category=...>` và Footer, bọc bằng `FadeIn.Container/Item`: một cột, ít phần tử.
- components/motion/staggers/fade/index.tsx: `staggerChildren: 0.05`, `delayChildren: 0.2`, item `opacity 0, y 16, blur(4px)` về rõ bằng spring `stiffness: 150, damping: 19`.
- components/on-this-page/index.tsx gom h1-h3 có id và theo dõi bằng IntersectionObserver `threshold: 0`: mục lục bài viết bám theo cuộn.
- Nội dung nằm trong app/(posts)/guides/posts/\*.mdx và examples/posts; app/api/og/route.tsx sinh ảnh OG; styles/main.css và module CSS riêng cho footnote, preview.

**Học được:**

- Một bộ Container/Item stagger dùng lại cho mọi trang
- Chuyển cảnh có blur 4 px + spring thay vì easing dài
- Mục lục bài viết từ heading có id và IntersectionObserver
- Bài viết là MDX theo thư mục category

**Cách áp dụng:** Đọc components/screens/home/index.tsx, motion/staggers/fade/index.tsx và on-this-page/index.tsx. Dùng cho trang cá nhân/ghi chú của nhà thiết kế cần giữ rất tối giản.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu (tên, bài viết, dự án của tác giả). Chỉ có một cột chữ, không có bố cục gallery/dự án: không hợp trang cần trưng bày ảnh. Nút Deploy (components/deploy) trỏ dịch vụ Vercel, nên bỏ. Chưa kiểm a11y.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `components/screens/home/index.tsx`, `components/motion/staggers/fade/index.tsx`, `components/on-this-page/index.tsx`, `app/page.tsx`.

Nguồn ghim: [components/screens/home/index.tsx](<https://github.com/raphaelsalaja/sylph/blob/f6da0a7389dc447ce95dd003836d6b54e69520bd/components/screens/home/index.tsx>), [components/motion/staggers/fade/index.tsx](<https://github.com/raphaelsalaja/sylph/blob/f6da0a7389dc447ce95dd003836d6b54e69520bd/components/motion/staggers/fade/index.tsx>), [components/on-this-page/index.tsx](<https://github.com/raphaelsalaja/sylph/blob/f6da0a7389dc447ce95dd003836d6b54e69520bd/components/on-this-page/index.tsx>), [app/page.tsx](<https://github.com/raphaelsalaja/sylph/blob/f6da0a7389dc447ce95dd003836d6b54e69520bd/app/page.tsx>).

## Trang cá nhân/notebook với DESIGN.md và token oklch (7/10)

**Là khuôn chuẩn cho:** khuôn site cá nhân dạng sổ ghi chú: một cột, token oklch sáng/tối, ghi lại luật thiết kế trong DESIGN.md, JSON-LD và llms.txt

[liên kết](https://github.com/BartoszJarocki/jarocki.me) · `BartoszJarocki/jarocki.me` · license: MIT (LICENSE, bản quyền 2022 Bartosz Jarocki) · ★ 329 (2026-12-18) · đọc mã tại `1e911592`

**Vì sao hay:**

- DESIGN.md (501 dòng) có mục Overview, Colors, Typography, Page layout, The index row, Note pages, Share image, Text mode: luật thiết kế viết thành văn bản kèm giá trị cụ thể (YAML đầu file liệt kê `bg-light: oklch(98.4% 0.0025 95)`).
- src/styles/index.css khai `--bg`, `--ink`, `--body`, `--faint`, `--rule`, `--wash`, `--value` bằng oklch và đảo sang bộ khác khi tối (`--bg: oklch(15.5% 0.004 70)`): một nhấn màu ấm duy nhất cho giá trị trong code.
- src/components/PageShell.tsx đặt `sections = ['notes', 'work', 'about']`, nhận `seoTitle`, `article`, `noindex` và gắn JsonLd; src/pages/index.tsx dựng `'@type': 'ProfilePage'` (schema.org).
- Có `src/pages/api/llms.txt.ts`, `rss.xml.ts`, `markdown/[[...path]].ts`: cùng nội dung xuất ra RSS, markdown và văn bản cho máy.

**Học được:**

- Ghi luật thiết kế vào DESIGN.md để agent bám theo
- Dùng oklch cho bộ xám ấm sáng/tối, một nhấn màu
- Một PageShell cho SEO, JSON-LD, điều hướng
- Xuất nội dung ở nhiều định dạng (RSS, markdown, llms.txt)

**Cách áp dụng:** Đọc DESIGN.md rồi src/styles/index.css và PageShell.tsx. Dùng cho site cá nhân hoặc studio nhỏ nơi chữ là trọng tâm.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu (tên, bài viết, dự án của tác giả). Font Geist Pixel/Mono là của Vercel (kiểm giấy phép riêng). Nền backdrop từ dữ liệu GitHub và Clock không phù hợp mọi ngành. Chưa kiểm phần demo trong docs/ai-series.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `DESIGN.md`, `src/styles/index.css`, `src/components/PageShell.tsx`, `src/pages/index.tsx`.

Nguồn ghim: [DESIGN.md](<https://github.com/BartoszJarocki/jarocki.me/blob/1e9115924cde0849e051116021a0e688c8282eb5/DESIGN.md>), [src/styles/index.css](<https://github.com/BartoszJarocki/jarocki.me/blob/1e9115924cde0849e051116021a0e688c8282eb5/src/styles/index.css>), [src/components/PageShell.tsx](<https://github.com/BartoszJarocki/jarocki.me/blob/1e9115924cde0849e051116021a0e688c8282eb5/src/components/PageShell.tsx>), [src/pages/index.tsx](<https://github.com/BartoszJarocki/jarocki.me/blob/1e9115924cde0849e051116021a0e688c8282eb5/src/pages/index.tsx>).

## Portfolio nhiếp ảnh Tailwind tĩnh (lưới ảnh + lightbox) (6/10)

**Là khuôn chuẩn cho:** khuôn trang portfolio nhiếp ảnh tĩnh một lưới ảnh có lightbox, chế độ tối và menu hamburger thuần HTML/Tailwind

[liên kết](https://github.com/JoaoFranco03/photography-portfolio) · `JoaoFranco03/photography-portfolio` · license: MIT (đọc LICENSE: giữ dòng bản quyền và thông báo MIT khi dùng lại mã) · ★ 478 (2026-12-18) · đọc mã tại `9de2a663`

**Vì sao hay:**

- index.html (349 dòng) dựng lưới ảnh bằng flex-wrap, mỗi ô `w-full md:w-1/2 p-1` lồng nhau; có 17 thẻ `data-fancybox="gallery"` nên mọi ảnh mở lightbox Fancybox cùng một nhóm.
- Mỗi ảnh có alt mô tả thật (vd 'a snow covered mountain...'), `object-cover` trong khung `overflow-hidden` và `hover:scale-110` với transition 500 ms: hiệu ứng zoom nằm trong khung nên không làm vỡ lưới.
- dist/fade\_in.js hiện body rồi từng ảnh cách nhau `delay += 100` ms (ảnh khởi đầu `opacity-0`): chuyển động nhẹ, không cần thư viện.
- Menu mobile: nút có `sr-only` 'Open main menu', ba thanh `aria-hidden` biến thành dấu X bằng Alpine `:class`; dist/menu.js gỡ lớp mở khi cửa sổ rộng hơn 640 px.
- Chế độ tối dùng biến thể `dark:bg-black dark:text-white` ngay trên body và `src/input.css` chỉ thêm tiện ích `animate-wave` (2.5 s).

**Học được:**

- Lưới ảnh khung cố định + ảnh object-cover + zoom trong overflow-hidden thay cho masonry JS
- Gắn data-fancybox cùng nhóm để có lightbox chuyển ảnh mà không viết JS
- Ảnh hiện lần lượt bằng delay tăng dần 100 ms, body bắt đầu opacity-0
- Nút menu mobile có sr-only và thanh aria-hidden; reset trạng thái khi vượt breakpoint 640 px

**Cách áp dụng:** Đọc index.html phần `<section>` gallery và dist/fade\_in.js trước. Dùng cho portfolio ảnh/studio/nghệ sĩ cần một trang gallery gọn; nhớ tự build Tailwind thay vì CDN.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu (tên, bài viết, dự án của tác giả). Trang chạy Tailwind CDN `cdn.tailwindcss.com` kèm jQuery chỉ để Fancybox: không dùng cho sản xuất. Ảnh là Unsplash (bản quyền riêng); kích thước lưới viết tay lặp từng ô, không tách dữ liệu.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `index.html`, `src/input.css`, `dist/fade_in.js`, `dist/menu.js`, `dist/contact.html`.

Nguồn ghim: [index.html](<https://github.com/JoaoFranco03/photography-portfolio/blob/9de2a6633f4bca2c2166ff788c132fc2cf2564d9/index.html>), [src/input.css](<https://github.com/JoaoFranco03/photography-portfolio/blob/9de2a6633f4bca2c2166ff788c132fc2cf2564d9/src/input.css>), [dist/fade\_in.js](<https://github.com/JoaoFranco03/photography-portfolio/blob/9de2a6633f4bca2c2166ff788c132fc2cf2564d9/dist/fade_in.js>), [dist/menu.js](<https://github.com/JoaoFranco03/photography-portfolio/blob/9de2a6633f4bca2c2166ff788c132fc2cf2564d9/dist/menu.js>), [dist/contact.html](<https://github.com/JoaoFranco03/photography-portfolio/blob/9de2a6633f4bca2c2166ff788c132fc2cf2564d9/dist/contact.html>).
