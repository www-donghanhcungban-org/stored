<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Portfolio, agency, nhiếp ảnh, thiết kế (7 mẫu)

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
