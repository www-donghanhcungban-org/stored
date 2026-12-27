<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Tin tức, blog, tạp chí, podcast (40 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Minimal Mistakes (theme Jekyll: splash, feature row, skin) (10/10)

**Là khuôn chuẩn cho:** khuôn trang tạp chí/portfolio Jekyll nhiều layout (home, single, splash, archive) với skin, feature row và SEO

[liên kết](https://github.com/mmistakes/minimal-mistakes) · `mmistakes/minimal-mistakes` · license: MIT · ★ 13.617 (2026-12-18) · đọc mã tại `fc49a0a1`

**Vì sao hay:**

- \_sass/minimal-mistakes/\_variables.scss khai báo mốc responsive bằng biến SCSS ($small 600px, $medium 768px, $medium-wide 900px, $large 1024px, $x-large 1280px, $max-width = $x-large) kèm bộ font stack hệ thống.
- \_layouts/ có 13 layout (home, single, splash, archive, categories, tags, search...); splash.html bọc hero (page\_\_hero.html) và nội dung trong <article itemtype="https://schema.org/CreativeWork">.
- \_includes/seo.html sinh canonical, og:title, og:url và twitter:card (summary\_large\_image khi có ảnh); skip-links.html cho ba liên kết nhảy (điều hướng, nội dung, chân trang).
- \_sass/minimal-mistakes/skins/ chứa 12 skin (default, dark, air, mint, neon, catppuccin\_mocha...) nên đổi diện mạo bằng một dòng cấu hình.

**Học được:**

- Đổi diện mạo bằng skin SCSS thay vì sửa component.
- Trang chủ giới thiệu dựng từ frontmatter (feature\_row với type center/left/right) chứ không viết HTML tay.
- Đặt mốc breakpoint thành biến và dùng mixin, không số rời.
- Kèm skip link và microdata schema.org ngay ở layout.

**Cách áp dụng:** Đọc \_sass/minimal-mistakes/\_variables.scss, \_layouts/splash.html, \_includes/seo.html rồi docs/\_pages/splash-page.md. Dùng cho trang giới thiệu/blog/portfolio chạy GitHub Pages.

**Tránh/giới hạn:** Không chép ảnh, avatar, văn bản demo; font và icon Font Awesome có license riêng. MIT. Kiến trúc Jekyll/Sass cũ, chưa kiểm hiển thị.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `_sass/minimal-mistakes/_variables.scss`, `_layouts/splash.html`, `_includes/seo.html`, `_includes/skip-links.html`, `_includes/archive-single.html`, `docs/_pages/splash-page.md`.

Nguồn ghim: [\_sass/minimal-mistakes/\_variables.scss](<https://github.com/mmistakes/minimal-mistakes/blob/fc49a0a119f2d447665f4f2f5a6c3d0ca8e13b14/_sass/minimal-mistakes/_variables.scss>), [\_layouts/splash.html](<https://github.com/mmistakes/minimal-mistakes/blob/fc49a0a119f2d447665f4f2f5a6c3d0ca8e13b14/_layouts/splash.html>), [\_includes/seo.html](<https://github.com/mmistakes/minimal-mistakes/blob/fc49a0a119f2d447665f4f2f5a6c3d0ca8e13b14/_includes/seo.html>), [\_includes/skip-links.html](<https://github.com/mmistakes/minimal-mistakes/blob/fc49a0a119f2d447665f4f2f5a6c3d0ca8e13b14/_includes/skip-links.html>).

## Tailwind Next.js Starter Blog (10/10)

**Là khuôn chuẩn cho:** khuôn trang blog Next.js App Router: danh sách bài chia lưới ngày + nội dung, tag, dự án, dữ liệu cấu hình trong data/

[liên kết](https://github.com/timlrx/tailwind-nextjs-starter-blog) · `timlrx/tailwind-nextjs-starter-blog` · license: MIT · ★ 10.546 (2026-12-18) · đọc mã tại `b45bef66`

**Vì sao hay:**

- app/Main.tsx dựng danh sách bài (MAX\_DISPLAY = 5) bằng <ul divide-y>: mỗi <article> chia xl:grid-cols-4, cột ngày dùng <dl><dt class="sr-only">Published on</dt> và <time dateTime>, nút đọc tiếp có aria-label chứa tiêu đề.
- components/SectionContainer.tsx giới hạn bề rộng mx-auto max-w-3xl, lên xl:max-w-5xl: một lớp bọc duy nhất cho mọi trang.
- css/tailwind.css định nghĩa thang màu primary-50 đến 950 và gray bằng oklch trong @theme, kèm custom-variant dark theo class.
- contentlayer.config.ts định kiểu tài liệu (title bắt buộc, summary, draft, layout) và lọc bài draft khi production; data/headerNavLinks.ts và projectsData.ts giữ nội dung ngoài mã giao diện.

**Học được:**

- Tách nội dung/cấu hình (data/siteMetadata.js, headerNavLinks.ts, projectsData.ts) khỏi component.
- Dùng <dl>/<dt sr-only> cho siêu dữ liệu ngày để vừa gọn mắt vừa có ngữ nghĩa.
- Hai chiều rộng: max-w-3xl mặc định, xl:max-w-5xl; lưới 4 cột ngày/nội dung chỉ bật từ xl.
- Có sẵn trang projects, tags, about: bộ khung trang đủ cho blog cá nhân.

**Cách áp dụng:** Đọc app/Main.tsx, components/SectionContainer.tsx, css/tailwind.css và contentlayer.config.ts. Dùng làm khung blog hoặc trang tin gọn cho site nội dung.

**Tránh/giới hạn:** Không chép logo, ảnh, bài mẫu trong data/blog. Thư viện pliny và contentlayer là phụ thuộc phải tự đánh giá. MIT. Chưa chạy build.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `app/Main.tsx`, `components/SectionContainer.tsx`, `css/tailwind.css`, `contentlayer.config.ts`, `data/headerNavLinks.ts`, `layouts/PostLayout.tsx`.

Nguồn ghim: [app/Main.tsx](<https://github.com/timlrx/tailwind-nextjs-starter-blog/blob/b45bef66b40c63b6f57c15ee8cd090682238df4c/app/Main.tsx>), [components/SectionContainer.tsx](<https://github.com/timlrx/tailwind-nextjs-starter-blog/blob/b45bef66b40c63b6f57c15ee8cd090682238df4c/components/SectionContainer.tsx>), [css/tailwind.css](<https://github.com/timlrx/tailwind-nextjs-starter-blog/blob/b45bef66b40c63b6f57c15ee8cd090682238df4c/css/tailwind.css>), [contentlayer.config.ts](<https://github.com/timlrx/tailwind-nextjs-starter-blog/blob/b45bef66b40c63b6f57c15ee8cd090682238df4c/contentlayer.config.ts>).

## Hugo PaperMod (blog tối giản, nhanh) (9/10)

**Là khuôn chuẩn cho:** khuôn trang blog/tạp chí cá nhân một cột bằng Hugo: danh sách bài, trang chủ dạng hồ sơ, tối/sáng, SEO đầy đủ

[liên kết](https://github.com/adityatelange/hugo-PaperMod) · `adityatelange/hugo-PaperMod` · license: MIT · ★ 14.095 (2026-12-18) · đọc mã tại `e7295f36`

**Vì sao hay:**

- assets/css/core/theme-vars.css gom toàn bộ token vào :root (--gap 24px, --main-width 720px, --nav-width 1024px, --radius 8px, bảng --theme/--entry/--primary/--secondary/--tertiary/--border) và ghi đè đúng một khối :root[data-theme="dark"].
- assets/css/core/zmedia.css chỉ có một mốc 768px (đổi --gap thành 14px) cộng khối prefers-reduced-motion tắt transform: responsive gọn, chuyển động có kiềm chế.
- layouts/\_partials/header.html dùng nút đổi giao diện có aria-label, accesskey t và phím tắt Alt+H cho logo; head.html có noscript và đọc localStorage để đặt data-theme trước khi vẽ, tránh nháy.
- layouts/\_partials/templates/schema\_json.html sinh BreadcrumbList cùng opengraph.html và twitter\_cards.html: SEO tách thành partial riêng, dễ bật tắt.

**Học được:**

- Đặt mọi kích thước bố cục thành biến (chiều rộng nội dung 720px, thanh điều hướng 1024px) rồi chỉ ghi đè biến ở media query.
- Một danh sách bài = một thẻ .post-entry; bài đầu trang chủ có biến thể .first-entry, có thể thay bằng home\_info hoặc profile mode.
- Chia CSS theo thành phần (header, footer, archive, post-single, search...) rồi gộp bằng assets/css/extended để người dùng thêm riêng.
- Tách SEO/JSON-LD/OG thành partial nhỏ để dự án khác sao chép từng cái.

**Cách áp dụng:** Đọc assets/css/core/theme-vars.css rồi layouts/\_partials/header.html và head.html. Bắt chước bảng token sáng/tối và đoạn script đặt data-theme trước khi vẽ cho blog hoặc trang tin một cột.

**Tránh/giới hạn:** Không chép ảnh, logo, văn bản mẫu của demo. License MIT (giữ thông báo bản quyền). Chưa kiểm hiển thị thực trên trình duyệt, chỉ đọc mã.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `assets/css/core/theme-vars.css`, `assets/css/core/zmedia.css`, `layouts/_partials/header.html`, `layouts/_partials/head.html`, `layouts/_partials/templates/schema_json.html`, `layouts/list.html`.

Nguồn ghim: [assets/css/core/theme-vars.css](<https://github.com/adityatelange/hugo-PaperMod/blob/e7295f36c2a2746245332ee57c06ff99afb64e98/assets/css/core/theme-vars.css>), [assets/css/core/zmedia.css](<https://github.com/adityatelange/hugo-PaperMod/blob/e7295f36c2a2746245332ee57c06ff99afb64e98/assets/css/core/zmedia.css>), [layouts/\_partials/header.html](<https://github.com/adityatelange/hugo-PaperMod/blob/e7295f36c2a2746245332ee57c06ff99afb64e98/layouts/_partials/header.html>), [layouts/\_partials/head.html](<https://github.com/adityatelange/hugo-PaperMod/blob/e7295f36c2a2746245332ee57c06ff99afb64e98/layouts/_partials/head.html>).

## AstroPaper (blog Astro truy cập được, SEO) (9/10)

**Là khuôn chuẩn cho:** khuôn trang blog kỹ thuật Astro + Tailwind v4: content collection có schema, token màu sáng/tối, skip link, OG động

[liên kết](https://github.com/satnaing/astro-paper) · `satnaing/astro-paper` · license: MIT · ★ 5.259 (2026-12-18) · đọc mã tại `217c4e33`

**Vì sao hay:**

- src/styles/theme.css đăng ký token qua @theme inline (--color-background, --color-accent, --color-muted...) rồi gán giá trị riêng cho [data-theme="light"] (accent #006cac) và [data-theme="dark"] (accent #ff6b01): 7 biến cho mỗi giao diện.
- src/content.config.ts định nghĩa collection posts bằng zod (pubDatetime, modDatetime, featured, draft, tags mặc định ["others"], ogImage, canonicalURL): khung nội dung kiểm kiểu ngay lúc build.
- src/styles/global.css cho mọi a/button/#main-content outline dashed khi focus-visible; Header.astro có skip-to-content, aria-expanded và aria-controls cho menu di động.
- src/layouts/Layout.astro có rel=canonical, og:\*, twitter:\* và script nội tuyến đặt data-theme trước khi vẽ.

**Học được:**

- Dùng content collection + schema để ép frontmatter đúng (ngày, tag mặc định, cờ draft).
- Token ngữ nghĩa (background/foreground/accent/muted/border) đổi qua một thuộc tính data-theme, không viết lại class cho tối.
- Mỗi thành phần lặp (Card, Datetime, Tag, Pagination) một file .astro nhỏ; thẻ bài viết chỉ gồm tiêu đề dạng liên kết, ngày, mô tả.
- Gắn focus-visible rõ cho mọi phần tử tương tác ngay ở lớp base.

**Cách áp dụng:** Đọc src/styles/theme.css, src/content.config.ts rồi src/layouts/Layout.astro. Bắt chước schema nội dung và bộ token 7 biến cho blog, trang tài liệu hoặc trang tin nhỏ.

**Tránh/giới hạn:** Không chép logo, ảnh, văn bản demo; phông Google Sans Code phải tự kiểm license. MIT (giữ ghi bản quyền). Chưa chạy build để xem hiển thị.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/styles/theme.css`, `src/styles/global.css`, `src/content.config.ts`, `src/layouts/Layout.astro`, `src/components/Card.astro`, `src/components/Header.astro`.

Nguồn ghim: [src/styles/theme.css](<https://github.com/satnaing/astro-paper/blob/217c4e3362aa481951a6e1cc8ebde4a468f1074c/src/styles/theme.css>), [src/styles/global.css](<https://github.com/satnaing/astro-paper/blob/217c4e3362aa481951a6e1cc8ebde4a468f1074c/src/styles/global.css>), [src/content.config.ts](<https://github.com/satnaing/astro-paper/blob/217c4e3362aa481951a6e1cc8ebde4a468f1074c/src/content.config.ts>), [src/layouts/Layout.astro](<https://github.com/satnaing/astro-paper/blob/217c4e3362aa481951a6e1cc8ebde4a468f1074c/src/layouts/Layout.astro>), [src/components/Header.astro](<https://github.com/satnaing/astro-paper/blob/217c4e3362aa481951a6e1cc8ebde4a468f1074c/src/components/Header.astro>).

## Fuwari (blog Astro lưới sidebar, màu theo hue) (9/10)

**Là khuôn chuẩn cho:** khuôn trang blog có sidebar hồ sơ/danh mục/tag và bảng màu sinh từ một góc hue (oklch)

[liên kết](https://github.com/saicaca/fuwari) · `saicaca/fuwari` · license: MIT · ★ 5.222 (2026-12-18) · đọc mã tại `6d39b0de`

**Vì sao hay:**

- src/styles/variables.styl sinh cả bảng màu từ một biến --hue bằng oklch (vd --page-bg: oklch(0.95 0.01 var(--hue)) cho sáng và oklch(0.16 0.014 var(--hue)) cho tối): đổi một số là đổi cả theme.
- src/config.ts có themeColor.hue 250 (kèm chú thích red 0, teal 200, cyan 250, pink 345), banner, toc.depth 2, navBarConfig: cấu hình tập trung một file.
- src/layouts/MainGridLayout.astro dựng lưới grid-cols-[17.5rem\_auto]: sidebar rộng 17.5rem trên lg, xuống hàng và trải 2 cột ở màn hình nhỏ; mục lục bên phải chỉ hiện từ lg.
- Component tách theo vai: widget/ (Profile, Categories, Tags, TOC, SideBar), control/ (Pagination, ButtonTag, BackToTop), PostCard.astro.

**Học được:**

- Dùng một biến hue + oklch để người dùng tự chọn màu chủ đạo mà vẫn giữ tương phản.
- Đặt toàn bộ cấu hình trang (tiêu đề, banner, nav, profile) trong src/config.ts có kiểu.
- Dựng bố cục sidebar + nội dung bằng grid hai cột cố định, đổi thứ tự bằng row-start theo breakpoint.
- Widget sidebar bọc chung bằng WidgetLayout để đồng nhất thẻ.

**Cách áp dụng:** Đọc src/styles/variables.styl, src/config.ts rồi src/layouts/MainGridLayout.astro. Dùng cho blog/tạp chí cần sidebar và đổi màu thương hiệu nhanh.

**Tránh/giới hạn:** Không chép avatar, banner demo (demo-avatar.png, demo-banner.png), văn bản lorem. MIT. Chưa kiểm khả năng truy cập (chưa thấy skip link) và chưa chạy build.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/styles/variables.styl`, `src/config.ts`, `src/layouts/MainGridLayout.astro`, `src/components/PostCard.astro`, `src/components/widget/SideBar.astro`.

Nguồn ghim: [src/styles/variables.styl](<https://github.com/saicaca/fuwari/blob/6d39b0dec41282e7852e23e032998a5789abee28/src/styles/variables.styl>), [src/config.ts](<https://github.com/saicaca/fuwari/blob/6d39b0dec41282e7852e23e032998a5789abee28/src/config.ts>), [src/layouts/MainGridLayout.astro](<https://github.com/saicaca/fuwari/blob/6d39b0dec41282e7852e23e032998a5789abee28/src/layouts/MainGridLayout.astro>), [src/components/widget/SideBar.astro](<https://github.com/saicaca/fuwari/blob/6d39b0dec41282e7852e23e032998a5789abee28/src/components/widget/SideBar.astro>).

## Hugo Terminal (blog phong cách dòng lệnh) (8/10)

**Là khuôn chuẩn cho:** khuôn trang blog/portfolio kỹ thuật phong cách terminal: một họ chữ monospace, bảng màu 3 biến, bố cục cột đơn

[liên kết](https://github.com/panr/hugo-theme-terminal) · `panr/hugo-theme-terminal` · license: MIT · ★ 2.840 (2026-12-18) · đọc mã tại `8ef994c0`

**Vì sao hay:**

- assets/css/main.css mở đầu bằng 6 biến (--background #1a170f, --foreground #eceae5, --accent #eec35e, --font-size 1rem, --line-height 1.54em, --radius 0): cả giao diện đổi bằng vài biến.
- Toàn trang dùng một họ monospace (Fira Code, Monaco, Consolas) và tiêu đề tính theo calc(var(--font-size) \* 1.45/1.35/1.15): thang chữ suy từ một cỡ gốc.
- Chỉ một mốc responsive 684px lặp ở main.css, menu.css, post.css; CSS chia theo vai (header, menu, post, pagination, terms) và có khối @media print.
- layouts/\_default/baseof.html chỉ 27 dòng với block title/main/footer và class container tùy chọn full/center qua tham số.

**Học được:**

- Chọn một họ chữ duy nhất và một màu nhấn để tạo bản sắc, kiểm soát bằng biến.
- Dùng calc từ một --font-size gốc thay vì liệt kê cỡ chữ.
- Giữ baseof ngắn, đẩy phần còn lại sang partial đặt tên theo vai.
- Thêm @media print cho trang đọc.

**Cách áp dụng:** Đọc assets/css/main.css (50 dòng đầu), menu.css rồi layouts/\_default/baseof.html. Dùng cho blog kỹ thuật, trang CV/portfolio dev, tài liệu cá nhân.

**Tránh/giới hạn:** Phong cách terminal chỉ hợp độc giả kỹ thuật; không chép logo/chữ demo, phông Fira Code có license riêng (OFL). MIT. Chưa kiểm tương phản màu số đo.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `assets/css/main.css`, `assets/css/menu.css`, `layouts/_default/baseof.html`, `layouts/_default/index.html`, `layouts/partials/menu.html`.

Nguồn ghim: [assets/css/main.css](<https://github.com/panr/hugo-theme-terminal/blob/8ef994c0e0303861b1204d1248541af06c9bfea6/assets/css/main.css>), [assets/css/menu.css](<https://github.com/panr/hugo-theme-terminal/blob/8ef994c0e0303861b1204d1248541af06c9bfea6/assets/css/menu.css>), [layouts/\_default/baseof.html](<https://github.com/panr/hugo-theme-terminal/blob/8ef994c0e0303861b1204d1248541af06c9bfea6/layouts/_default/baseof.html>), [layouts/\_default/index.html](<https://github.com/panr/hugo-theme-terminal/blob/8ef994c0e0303861b1204d1248541af06c9bfea6/layouts/_default/index.html>).

## Casper (theme Ghost cho tờ báo/newsletter) (8/10)

**Là khuôn chuẩn cho:** khuôn trang tạp chí/newsletter: thẻ bài có ảnh responsive, ba kiểu feed, tùy chọn bố cục ngay trong theme

[liên kết](https://github.com/TryGhost/Casper) · `TryGhost/Casper` · license: MIT · ★ 2.582 (2026-12-18) · đọc mã tại `45e8582d`

**Vì sao hay:**

- partials/post-card.hbs là một thẻ duy nhất đổi hình dạng theo @custom.feed\_layout (Classic, Grid, List) bằng class post-card-large/dynamic/keep-ratio, không nhân bản template.
- Cùng file có ảnh srcset 4 cỡ (300w/600w/1000w/2000w), sizes="(max-width: 1000px) 400px, 800px", loading="lazy", alt lấy feature\_image\_alt hoặc tiêu đề; ngày dùng <time datetime>.
- package.json mục config.custom khai báo lựa chọn cho chủ site: navigation\_layout, title\_font (sans/serif), color\_scheme (Light/Dark/Auto), header\_style, post\_image\_style.
- assets/css/screen.css khai báo token trong :root (--color-darkgrey #15171A, --color-darkmode #151719, --font-sans, --font-serif Georgia) và các mốc 767/991px; default.hbs đặt nút tìm kiếm và menu có aria-label.

**Học được:**

- Cho phép đổi bố cục qua tùy chọn theme thay vì sửa mã: một thẻ, nhiều biến thể bằng class.
- Luôn cấp srcset nhiều cỡ và sizes cho ảnh bìa bài viết, lazy load.
- Gắn nhãn khóa bài (members/paid) ngay trên thẻ như dữ liệu của template.
- Phông chữ đóng gói thành hai lựa chọn (sans hiện đại, serif thanh lịch).

**Cách áp dụng:** Đọc partials/post-card.hbs, phần config.custom của package.json rồi assets/css/screen.css. Dùng khuôn thẻ + tùy chọn bố cục cho trang báo, newsletter hay blog doanh nghiệp.

**Tránh/giới hạn:** Gắn với nền tảng Ghost (cú pháp Handlebars và helper như {{img\_url}}). Không chép ảnh/ logo/ biểu tượng Ghost; MIT (giữ ghi bản quyền Ghost Foundation). Chưa chạy trong Ghost thật.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `partials/post-card.hbs`, `package.json`, `assets/css/screen.css`, `default.hbs`, `index.hbs`.

Nguồn ghim: [partials/post-card.hbs](<https://github.com/TryGhost/Casper/blob/45e8582db1e1e2ccf918de7418d38ba7871e99ba/partials/post-card.hbs>), [package.json](<https://github.com/TryGhost/Casper/blob/45e8582db1e1e2ccf918de7418d38ba7871e99ba/package.json>), [assets/css/screen.css](<https://github.com/TryGhost/Casper/blob/45e8582db1e1e2ccf918de7418d38ba7871e99ba/assets/css/screen.css>), [default.hbs](<https://github.com/TryGhost/Casper/blob/45e8582db1e1e2ccf918de7418d38ba7871e99ba/default.hbs>).

## Eleventy Base Blog (blog tối giản, CSS nội tuyến) (8/10)

**Là khuôn chuẩn cho:** khuôn trang tạp chí/blog cá nhân tối giản dựng bằng static site generator: layout nền, danh sách bài, phân trang thẻ, RSS, a11y cơ bản

[liên kết](https://github.com/11ty/eleventy-base-blog) · `11ty/eleventy-base-blog` · license: MIT · ★ 1.548 (2026-12-18) · đọc mã tại `8c6a4447`

**Vì sao hay:**

- \_includes/layouts/base.njk có skip link `#skip-link` ẩn bằng `.visually-hidden`, `<nav>` có h2 ẩn và `aria-current="page"` cho mục đang xem: a11y nằm ngay trong khung nền.
- css/index.css dùng biến `--background-color`, `--text-color`, `--text-color-link` và ghi đè trong `@media (prefers-color-scheme: dark)` (nền `#15202b`), không cần JS để đổi giao diện tối.
- \_includes/postslist.njk chỉ 8 dòng: một `<ol reversed>` dùng biến CSS `--postlist-index` để đánh số ngược, mỗi mục có `<time datetime>`; cấu trúc danh sách tái dùng ở trang chủ, tags và blog.
- \_data/metadata.js (11 dòng) gom title/url/language/description/author một chỗ; content/blog/blog.11tydata.js gán `tags: posts` và layout cho cả thư mục, nên bài mới chỉ cần frontmatter.
- base.njk nhúng CSS vào `<style>` qua bundle plugin để trang không chặn render bằng file CSS ngoài.

**Học được:**

- Bố cục trang nội dung: header (tên site + nav) / `<main id="main">` / footer; chỉ một cột `max-width: 40em`.
- Dữ liệu site ở `_data/`, mặc định thư mục bằng file `*.11tydata.js`, bài chỉ giữ frontmatter.
- Dark mode bằng biến CSS + `prefers-color-scheme`, nâng cấp được thành toggle sau.
- Danh sách bài = một partial nhỏ có `<time datetime>` và đánh số bằng biến CSS.

**Cách áp dụng:** Đọc \_includes/layouts/base.njk, rồi \_includes/postslist.njk và css/index.css. Bắt chước skip link, hệ biến màu hai chế độ và việc tách dữ liệu site vào \_data khi dựng blog/tin tức/trang tạp chí cá nhân.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu. License MIT (Zach Leatherman, 2017-2024). Giao diện cố ý rất trần (một cột, không lưới thẻ, không hero); không phải mẫu cho trang tin nhiều khối. Chưa chạy build.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `_includes/layouts/base.njk`, `_includes/postslist.njk`, `css/index.css`, `_data/metadata.js`, `content/blog/blog.11tydata.js`.

Nguồn ghim: [\_includes/layouts/base.njk](<https://github.com/11ty/eleventy-base-blog/blob/8c6a4447437df8690ba194341a4d8ce056b8656e/_includes/layouts/base.njk>), [\_includes/postslist.njk](<https://github.com/11ty/eleventy-base-blog/blob/8c6a4447437df8690ba194341a4d8ce056b8656e/_includes/postslist.njk>), [css/index.css](<https://github.com/11ty/eleventy-base-blog/blob/8c6a4447437df8690ba194341a4d8ce056b8656e/css/index.css>), [\_data/metadata.js](<https://github.com/11ty/eleventy-base-blog/blob/8c6a4447437df8690ba194341a4d8ce056b8656e/_data/metadata.js>), [content/blog/blog.11tydata.js](<https://github.com/11ty/eleventy-base-blog/blob/8c6a4447437df8690ba194341a4d8ce056b8656e/content/blog/blog.11tydata.js>).

## Liebling (theme Ghost: tạp chí/newsletter) (8/10)

**Là khuôn chuẩn cho:** khuôn trang tạp chí/newsletter: hero + slider bài nổi bật + lưới thẻ bài viết, dark mode, đăng ký email

[liên kết](https://github.com/eddiesigner/liebling) · `eddiesigner/liebling` · license: MIT · ★ 1.310 (2026-12-18) · đọc mã tại `5aaee331`

**Vì sao hay:**

- index.hbs dựng trang chủ theo thứ tự: header, hero (ảnh bìa + tiêu đề + nút Subscribe `m-button filled`), slider bài nổi bật (`filter="featured:true"`, `limit="5"`), rồi lưới bài; CSS riêng từng trang `home.css`, `listing.css` được preload.
- src/sass/components/articles/\_article-card.scss: thẻ bài cao 400px, hover `translateY(-5px)` + bóng, 1 cột mobile, 2 cột từ medium (`calc(100%/2 - 20px)`), 3 cột từ large; mixin breakpoint ở src/sass/common/\_mixins.scss (35.5rem/48rem/64rem/80rem/90rem).
- src/sass/common/\_themes.scss khai báo cặp `[data-theme="light"]`/`[data-theme="dark"]` với hơn 20 biến ngữ nghĩa (`--background-color`, `--titles-color`, `--article-shadow-hover`...): đổi theme không động vào SCSS thành phần.
- package.json `config.image_sizes` định nghĩa xxs 30 / xs 100 / s 300 / m 600 / l 1000 / xl 2000 px, và index.hbs đổi ảnh nền sang cỡ `m` dưới 768px: ảnh responsive theo dữ liệu.
- package.json `custom` (dark\_mode\_logo, use\_custom\_cta, disable\_fade\_animation...) để chủ site bật tắt tính năng mà không sửa mã.

**Học được:**

- Trang tạp chí = hero ngắn + slider nổi bật + lưới thẻ 1/2/3 cột; mỗi thẻ có ảnh, tác giả, tag.
- Đặt tên BEM-lite `m-article-card__picture`, `l-grid`, tách module `m-` và layout `l-`.
- Cung cấp thang cỡ ảnh cố định và chọn theo breakpoint thay vì một ảnh lớn.
- Cờ tính năng trong cấu hình theme (CTA tùy biến, tắt animation).

**Cách áp dụng:** Đọc index.hbs, partials/loop.hbs, src/sass/components/articles/\_article-card.scss và common/\_themes.scss. Bắt chước khung lưới thẻ + biến theme cho site tin tức, blog, newsletter.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu. License MIT (Eduardo Gómez, 2018-2019). Phụ thuộc cú pháp Handlebars/Ghost nên chỉ chuyển ý tưởng sang framework khác; slider dùng thư viện Swiper bên ngoài. Chưa chạy trên Ghost.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `index.hbs`, `partials/loop.hbs`, `src/sass/components/articles/_article-card.scss`, `src/sass/common/_themes.scss`, `src/sass/common/_mixins.scss`, `package.json`.

Nguồn ghim: [index.hbs](<https://github.com/eddiesigner/liebling/blob/5aaee33103878bd8480b658f26eee9a6ef950315/index.hbs>), [partials/loop.hbs](<https://github.com/eddiesigner/liebling/blob/5aaee33103878bd8480b658f26eee9a6ef950315/partials/loop.hbs>), [src/sass/components/articles/\_article-card.scss](<https://github.com/eddiesigner/liebling/blob/5aaee33103878bd8480b658f26eee9a6ef950315/src/sass/components/articles/_article-card.scss>), [src/sass/common/\_themes.scss](<https://github.com/eddiesigner/liebling/blob/5aaee33103878bd8480b658f26eee9a6ef950315/src/sass/common/_themes.scss>), [src/sass/common/\_mixins.scss](<https://github.com/eddiesigner/liebling/blob/5aaee33103878bd8480b658f26eee9a6ef950315/src/sass/common/_mixins.scss>), [package.json](<https://github.com/eddiesigner/liebling/blob/5aaee33103878bd8480b658f26eee9a6ef950315/package.json>).

## Accessible Astro Starter (khuôn site WCAG) (8/10)

**Là khuôn chuẩn cho:** khuôn trang tạp chí/portfolio nội dung đạt chuẩn truy cập: skip link, landmark, nav có aria, bảng màu oklch tạo từ màu thương hiệu, light-dark()

[liên kết](https://github.com/incluud/accessible-astro-starter) · `incluud/accessible-astro-starter` · license: MIT · ★ 1.201 (2026-12-18) · đọc mã tại `3d841cce`

**Vì sao hay:**

- src/assets/scss/base/\_root.scss sinh palette từ 4 màu gốc (`--brand-primary` ...) bằng `oklch(from var(--brand-primary) 90% c h)` các nấc 100-500, rồi gán `light-dark(...)` cho `--foreground-color`, `--background-color`, `--link-color`: đổi thương hiệu bằng 4 giá trị.
- src/layouts/DefaultLayout.astro nhận props title/description/image/type, xuất canonical + Open Graph + Twitter qua `astro-seo`, bọc `<main id="main-content">` và dùng `ClientRouter` cho chuyển trang.
- src/components/Header.astro nạp `SkipLink`, `HighContrast`, `ReducedMotion`; Navigation.astro (435 dòng) có hai `<nav aria-label>` desktop/mobile, `aria-current="page"` và `aria-expanded` cho dropdown, hoạt ảnh chỉ trong `@media (prefers-reduced-motion: no-preference)`.
- src/assets/scss/base/\_breakpoint.scss có map `xs 320, s 480, m 768, l 1024, xl 1280, 2xl 1536` và `nav: 1050px` riêng để chuyển menu.
- src/content.config.ts định nghĩa collection `projects` bằng glob + schema zod (title, author, description, tags), nội dung ở src/content/projects/\*.mdx.

**Học được:**

- Truy cập là mặc định: skip link, landmark, aria-current/expanded, tôn trọng reduced-motion.
- Một màu thương hiệu -> cả thang màu bằng oklch relative color; chế độ sáng/tối bằng `light-dark()`.
- Có breakpoint riêng cho điểm gập menu (1050px) tách khỏi lưới.
- Nội dung dựng bằng collection có schema để lỗi frontmatter bị bắt lúc build.

**Cách áp dụng:** Đọc src/assets/scss/base/\_root.scss, src/layouts/DefaultLayout.astro rồi src/components/Navigation.astro. Bắt chước khi dựng site tạp chí/portfolio cần WCAG.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu. License MIT (Incluud / Mark Teekman, 2021-2025). Một phần thành phần đến từ gói accessible-astro-components bên ngoài; kiểm theo phiên bản Astro trong repo. Font trong public/fonts có OFL riêng. Chưa chạy a11y-scan.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/assets/scss/base/_root.scss`, `src/assets/scss/base/_breakpoint.scss`, `src/layouts/DefaultLayout.astro`, `src/components/Header.astro`, `src/components/Navigation.astro`, `src/content.config.ts`.

Nguồn ghim: [src/assets/scss/base/\_root.scss](<https://github.com/incluud/accessible-astro-starter/blob/3d841cce6f725cb6367258cb1953b765f0e5050a/src/assets/scss/base/_root.scss>), [src/assets/scss/base/\_breakpoint.scss](<https://github.com/incluud/accessible-astro-starter/blob/3d841cce6f725cb6367258cb1953b765f0e5050a/src/assets/scss/base/_breakpoint.scss>), [src/layouts/DefaultLayout.astro](<https://github.com/incluud/accessible-astro-starter/blob/3d841cce6f725cb6367258cb1953b765f0e5050a/src/layouts/DefaultLayout.astro>), [src/components/Header.astro](<https://github.com/incluud/accessible-astro-starter/blob/3d841cce6f725cb6367258cb1953b765f0e5050a/src/components/Header.astro>), [src/components/Navigation.astro](<https://github.com/incluud/accessible-astro-starter/blob/3d841cce6f725cb6367258cb1953b765f0e5050a/src/components/Navigation.astro>), [src/content.config.ts](<https://github.com/incluud/accessible-astro-starter/blob/3d841cce6f725cb6367258cb1953b765f0e5050a/src/content.config.ts>).

## Hugo Universal Theme (trang chủ đa mục đích điều khiển bằng dữ liệu YAML) (8/10)

**Là khuôn chuẩn cho:** khuôn trang chủ công ty/toà soạn nhiều section (carousel, tính năng, đánh giá, bài mới, khách hàng) mà nội dung nằm ở thư mục data, không ở HTML

[liên kết](https://github.com/devcows/hugo-universal-theme) · `devcows/hugo-universal-theme` · license: MIT (LICENSE: The MIT License, Copyright 2016 DevCows) · ★ 927 (2026-12-18) · đọc mã tại `d3000904`

**Vì sao hay:**

- layouts/index.html chỉ là danh sách partial theo thứ tự cố định: top, nav, carousel, features, testimonials, see\_more, recent\_posts, clients, footer; bật/tắt từng khối bằng .Site.Params.<khối>.enable.
- layouts/partials/features.html đọc exampleSite/data/features/\*.yaml (trường weight, name, icon, url, description), sắp theo weight, chia lưới theo .Site.Params.features.cols mặc định 3 bằng class col-md-{{ div 12 $elements }}; thêm tính năng = thêm một file YAML.
- nav.html dùng navbar-affixed-top với data-spy="affix" data-offset-top="62", nút bật menu có nhãn sr-only qua i18n, logo hai kích thước ẩn/hiện bằng hidden-xs/visible-xs.
- static/css có 8 biến thể màu (style.default/blue/green/marsala/pink/red/turquoise/violet.css) và style.default.css đổi bố cục tại @media (max-width: 991px) và (max-width: 767px).

**Học được:**

- Trang chủ nhiều section = danh sách partial; mỗi partial tự kiểm cấu hình 'enable' và dữ liệu rỗng trước khi vẽ.
- Nội dung lặp (tính năng, lời chứng thực, khách hàng, carousel) để ở data/<tên>/<n>.yaml có trường weight.
- Đổi màu thương hiệu bằng hoán đổi một file CSS chủ đề thay vì sửa từng quy tắc.
- Số cột lưới là tham số cấu hình, không cứng trong HTML.

**Cách áp dụng:** Đọc layouts/index.html, layouts/partials/features.html rồi một file exampleSite/data/features/\*.yaml. Bắt chước cách ghép partial + dữ liệu YAML cho trang giới thiệu dịch vụ/nhà xuất bản.

**Tránh/giới hạn:** Bootstrap 3 và Font Awesome cũ: không nên lấy nguyên khung. Không sao chép ảnh carousel, logo, nội dung Lorem. License MIT (giữ thông báo bản quyền).

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `layouts/index.html`, `layouts/partials/features.html`, `layouts/partials/nav.html`, `exampleSite/data/features/seo.yaml`, `exampleSite/data/carousel/design.yaml`, `exampleSite/hugo.toml`.

Nguồn ghim: [layouts/index.html](<https://github.com/devcows/hugo-universal-theme/blob/d3000904ec2dfe7cae2a2d09320444cfccd3f5fc/layouts/index.html>), [layouts/partials/features.html](<https://github.com/devcows/hugo-universal-theme/blob/d3000904ec2dfe7cae2a2d09320444cfccd3f5fc/layouts/partials/features.html>), [layouts/partials/nav.html](<https://github.com/devcows/hugo-universal-theme/blob/d3000904ec2dfe7cae2a2d09320444cfccd3f5fc/layouts/partials/nav.html>), [exampleSite/data/features/seo.yaml](<https://github.com/devcows/hugo-universal-theme/blob/d3000904ec2dfe7cae2a2d09320444cfccd3f5fc/exampleSite/data/features/seo.yaml>).

## Reverie (Jekyll: pull quote, thanh tiến độ, tìm kiếm client-side) (8/10)

**Là khuôn chuẩn cho:** khuôn trang bài viết dài giàu biên tập: trích dẫn nổi, thanh tiến độ đọc, trang lưu trữ/chuyên mục/tìm kiếm tĩnh

[liên kết](https://github.com/amitmerchant1990/reverie) · `amitmerchant1990/reverie` · license: MIT (LICENSE: The MIT License, Copyright 2019 Amit Merchant) · ★ 856 (2026-12-18) · đọc mã tại `418c330c`

**Vì sao hay:**

- \_includes/pullquote.html chỉ một dòng: in câu trích vào dòng chảy và gắn data-pullquote; assets/style.scss hiện câu đó bằng content: attr(data-pullquote), float phải rộng 200px, chữ nghiêng 1.3em và ẩn trên mobile (mixin mobile).
- \_layouts/default.html có <div id="bar"> làm thanh cố định phía trên, dùng {% seo title=false %} cho SEO, canonical, theme-color #000000 và liên kết RSS; điều hướng gồm Home, Getting Started, Search, About, Archive.
- Tìm kiếm tĩnh: search.json + assets/simple-jekyll-search.min.js và các trang \_pages/search.md, archive.md, categories.md.
- \_sass/\_variables.scss rất gọn (xanh liên kết #4183C4, thang xám #000 đến #eee, mixin mobile cho max-width 640px); \_config.yml đặt permalink /:title/ và paginate: 6.

**Học được:**

- Biến yếu tố biên tập (pull quote) thành include một dòng + thuộc tính data- cho CSS.
- Thanh trên cùng là một phần tử cố định cao 7px (#bar, position: fixed, z-index 1000) để gắn tiến độ tải/đọc; chưa kiểm phần JS điều khiển.
- Tìm kiếm không backend bằng JSON được sinh lúc build.
- Mixin breakpoint đơn (mobile 640px) thay cho hệ lưới phức tạp.

**Cách áp dụng:** Đọc \_includes/pullquote.html, \_layouts/default.html, \_sass/\_variables.scss, \_config.yml. Bắt chước pull quote và thanh tiến độ cho tạp chí/bài longform.

**Tránh/giới hạn:** Nội dung bài mẫu giới thiệu theme và hình/biểu tượng không được sao chép; bản Jekyll cũ (jekyll-seo-tag). License MIT.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `_includes/pullquote.html`, `_layouts/default.html`, `_sass/_variables.scss`, `_config.yml`, `assets/style.scss`.

Nguồn ghim: [\_includes/pullquote.html](<https://github.com/amitmerchant1990/reverie/blob/418c330cfad5495a4208007c27f22f3be1ac9f82/_includes/pullquote.html>), [\_layouts/default.html](<https://github.com/amitmerchant1990/reverie/blob/418c330cfad5495a4208007c27f22f3be1ac9f82/_layouts/default.html>), [\_sass/\_variables.scss](<https://github.com/amitmerchant1990/reverie/blob/418c330cfad5495a4208007c27f22f3be1ac9f82/_sass/_variables.scss>), [\_config.yml](<https://github.com/amitmerchant1990/reverie/blob/418c330cfad5495a4208007c27f22f3be1ac9f82/_config.yml>).

## Hugo Theme CleanWhite (blog có ảnh bìa, thư viện ảnh, tìm kiếm) (8/10)

**Là khuôn chuẩn cho:** khuôn trang blog kỹ thuật có ảnh bìa đầu trang, danh sách bài có phụ đề, thư viện ảnh và tìm kiếm Pagefind/Algolia, dùng biến CSS cho chế độ sáng/tối

[liên kết](https://github.com/zhaohuabing/hugo-theme-cleanwhite) · `zhaohuabing/hugo-theme-cleanwhite` · license: Apache-2.0 (LICENSE: Apache License Version 2.0) · ★ 827 (2026-12-18) · đọc mã tại `f1266b57`

**Vì sao hay:**

- static/css/theme-variables.css (746 dòng) khai báo token trong :root (--color-bg #ffffff, --color-text-main #404040, --color-primary #0085a1) cùng bản tối, và lớp .theme-switching \* { transition: none !important } chống nháy khi đổi theme.
- layouts/baseof.html định nghĩa block 'header' là ảnh bìa intro-header lấy từ .Site.Params.header\_image và block 'main'; trang con ghi đè từng block; home.html chỉ gọi partial portfolio.
- layouts/\_partials/post\_list.html bọc danh sách trong data-pagefind-ignore="all", mỗi bài có post-title, post-subtitle, post-content-preview (Description rồi mới đến Summary) và dòng post-meta; phân trang qua $.Paginator.Pages.
- Có sẵn shortcode gallery, figure, notice, bilibili, mind và hai partial tìm kiếm (search-algolia, search-pagefind); CSS chính đổi bố cục ở 768px, 1200px, 1700px.

**Học được:**

- Tách 'ảnh bìa trang' thành block layout để mỗi loại trang đổi ảnh/tiêu đề riêng.
- Danh sách bài: tiêu đề, phụ đề, đoạn xem trước ưu tiên Description, dòng meta tùy biến bằng Params.metadata.
- Tìm kiếm tĩnh bằng Pagefind: đánh dấu vùng loại trừ bằng data-pagefind-ignore.
- Gói shortcode cho nội dung truyền thông (ảnh có chú thích, hộp lưu ý, nhúng video).

**Cách áp dụng:** Đọc static/css/theme-variables.css, layouts/baseof.html, layouts/\_partials/post\_list.html. Bắt chước khung header-block + token màu cho blog/tạp chí; thêm Pagefind khi site tĩnh cần tìm kiếm.

**Tránh/giới hạn:** Bố cục dựa Bootstrap 3, jQuery và nhiều CSS dựng sẵn (bootstrap.css, font-awesome); không sao chép ảnh, nội dung bài tiếng Trung, mã hiệu ứng thưởng 'zanshang'. License Apache-2.0: giữ thông báo và NOTICE nếu có.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `static/css/theme-variables.css`, `layouts/baseof.html`, `layouts/home.html`, `layouts/_partials/header.html`, `layouts/_partials/post_list.html`.

Nguồn ghim: [static/css/theme-variables.css](<https://github.com/zhaohuabing/hugo-theme-cleanwhite/blob/f1266b575eb8627c4dc310a672a06387484c1d2e/static/css/theme-variables.css>), [layouts/baseof.html](<https://github.com/zhaohuabing/hugo-theme-cleanwhite/blob/f1266b575eb8627c4dc310a672a06387484c1d2e/layouts/baseof.html>), [layouts/\_partials/post\_list.html](<https://github.com/zhaohuabing/hugo-theme-cleanwhite/blob/f1266b575eb8627c4dc310a672a06387484c1d2e/layouts/_partials/post_list.html>).

## Hugo Blog Awesome (blog tối giản, chế độ tối) (8/10)

**Là khuôn chuẩn cho:** khuôn trang blog cá nhân/tạp chí ngắn của ngành media: trang chủ gồm bio + 5 bài mới, danh sách bài dạng dòng, chế độ sáng/tối ghi nhớ trong localStorage

[liên kết](https://github.com/hugo-sid/hugo-blog-awesome) · `hugo-sid/hugo-blog-awesome` · license: MIT (LICENSE: The MIT License, Copyright 2023 Sidharth R.) · ★ 816 (2026-12-18) · đọc mã tại `099f089b`

**Vì sao hay:**

- assets/sass/main.scss gom toàn bộ token ở đầu file: bảng màu sáng ($text-base-color #434648, $text-link-blue #003fff) và bản tối song song ($dark-text-link-blue #77a8fd), cỡ chữ $base-font-size 16px, $base-line-height 1.85, bề rộng $wide-size 890px/$narrow-size 720px, điểm ngắt $on-mobile 768px.
- assets/js/theme.js chỉ ~76 dòng: đọc khóa localStorage 'theme', rơi về prefers-color-scheme khi cấu hình 'auto', gắn class light/dark lên <html> trước khi trang vẽ; baseof.html gắn class 'notransition' lên <body> rồi gỡ trong requestAnimationFrame nên không nháy màu khi nạp.
- layouts/home.html dựng trang chủ bằng bio + <main aria-label="Content"> + chỉ 5 bài mới nhất (range first 5), kèm liên kết 'xem tất cả' chỉ hiện khi có nhiều hơn 5 bài; postCard.html là một <article class="post-item"> với <time datetime> ISO 8601.
- Có 9 tệp i18n (de-de, en-gb, en-us, fr-fr, it, ja, pt-br, ru-ru, zh-cn) và SCSS tách theo vai trò (\_navbar, \_post, \_tableOfContent, \_dark, \_goToTop).

**Học được:**

- Đặt toàn bộ màu sáng/tối thành hai khối biến cạnh nhau rồi để một lớp .dark trên <html> quyết định; thêm tên biến mới ở cả hai khối.
- Chống nháy khi đổi theme: class chặn transition trên body, gỡ sau khung hình đầu.
- Trang chủ báo chí tối giản: bio, 5 bài, liên kết xem tất cả; mỗi dòng bài chỉ gồm tiêu đề + ngày.
- Thẻ ngữ nghĩa và nhãn aria trên vùng nội dung, <time datetime> cho ngày đăng.

**Cách áp dụng:** Đọc assets/sass/main.scss rồi assets/js/theme.js, sau đó layouts/home.html và \_partials/postCard.html. Bắt chước cặp biến sáng/tối và đoạn JS đổi theme cho blog tin tức hoặc trang tác giả; chỉ cần đổi font và màu liên kết.

**Tránh/giới hạn:** Không sao chép ảnh, logo, biểu tượng SVG, văn bản mẫu hay tên thương hiệu trong exampleSite. License MIT (giữ thông báo bản quyền). Chưa chạy Hugo để xem kết xuất thật; nhận định chỉ dựa trên mã đọc được.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `assets/sass/main.scss`, `assets/sass/_base.scss`, `assets/js/theme.js`, `layouts/baseof.html`, `layouts/home.html`, `layouts/_partials/postCard.html`.

Nguồn ghim: [assets/sass/main.scss](<https://github.com/hugo-sid/hugo-blog-awesome/blob/099f089b681c0a23d7ebdc9308154e1e674ff090/assets/sass/main.scss>), [assets/js/theme.js](<https://github.com/hugo-sid/hugo-blog-awesome/blob/099f089b681c0a23d7ebdc9308154e1e674ff090/assets/js/theme.js>), [layouts/home.html](<https://github.com/hugo-sid/hugo-blog-awesome/blob/099f089b681c0a23d7ebdc9308154e1e674ff090/layouts/home.html>), [layouts/baseof.html](<https://github.com/hugo-sid/hugo-blog-awesome/blob/099f089b681c0a23d7ebdc9308154e1e674ff090/layouts/baseof.html>).

## Next.js + Tailwind Blog Template (trang chủ tạp chí: bìa, nổi bật, mới nhất) (8/10)

**Là khuôn chuẩn cho:** khuôn trang chủ tạp chí/blog Next.js App Router: ba section (bìa, bài nổi bật dạng lưới, bài mới), ba biến thể thẻ bài, nội dung MDX có schema

[liên kết](https://github.com/codebucks27/Nextjs-tailwindcss-blog-template) · `codebucks27/Nextjs-tailwindcss-blog-template` · license: MIT (LICENSE: MIT License, Copyright 2023 CodeBucks) · ★ 758 (2026-12-18) · đọc mã tại `064fe3e8`

**Vì sao hay:**

- src/app/globals.css (Tailwind v4) khai báo token bằng @theme: --color-accent #7B00D3, --color-accentDark #ffdb4d, --breakpoint-xs 480px, --breakpoint-sxl 1180px và animation --animate-roll 24s; dark mode bằng @custom-variant dark.
- src/app/page.js chỉ ghép HomeCoverSection, FeaturedPosts, RecentPosts; FeaturedPosts dùng lưới grid-cols-2 grid-rows-2 gap-6 với một thẻ lớn (BlogLayoutOne) chiếm row-span-2 cạnh hai thẻ nhỏ (BlogLayoutTwo).
- BlogLayoutOne: ảnh next/image có placeholder="blur", lớp phủ gradient để chữ trắng đọc được, hover zoom scale-105 và gạch chân tiêu đề tăng từ bg-[length:0px\_6px] lên 100% trong 500ms.
- velite.config.js định nghĩa schema bài (title, publishedAt, updatedAt, description, image, isPublished, tags, toc) và tính readingTime; blogs/[slug]/page.js có generateMetadata + JSON-LD application/ld+json.

**Học được:**

- Trang chủ tạp chí = bìa + lưới nổi bật bất đối xứng (1 lớn, 2 nhỏ) + danh sách mới nhất.
- Một thẻ bài, nhiều biến thể bố cục (One/Two/Three) cùng nhận prop blog.
- Đặt token và breakpoint tùy chỉnh trong @theme thay vì tailwind.config.
- Ảnh bìa: blur placeholder, sizes theo breakpoint, gradient phủ cho chữ.

**Cách áp dụng:** Đọc src/app/globals.css, src/app/page.js, src/components/Home/FeaturedPosts.js, src/components/Blog/BlogLayoutOne.js. Bắt chước lưới nổi bật và schema nội dung cho trang tin/blog Next.js.

**Tránh/giới hạn:** Không sao chép ảnh, logo, nội dung mẫu, thông tin liên hệ và tên tác giả trong siteMetaData. License MIT. Mã dùng .js (không TypeScript); chưa chạy build để kiểm.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/app/globals.css`, `src/app/page.js`, `src/components/Home/FeaturedPosts.js`, `src/components/Blog/BlogLayoutOne.js`, `velite.config.js`, `src/utils/siteMetaData.js`, `src/app/blogs/[slug]/page.js`.

Nguồn ghim: [src/app/globals.css](<https://github.com/codebucks27/Nextjs-tailwindcss-blog-template/blob/064fe3e87b836f1da5024bfacc854a3efbc4c33b/src/app/globals.css>), [src/components/Home/FeaturedPosts.js](<https://github.com/codebucks27/Nextjs-tailwindcss-blog-template/blob/064fe3e87b836f1da5024bfacc854a3efbc4c33b/src/components/Home/FeaturedPosts.js>), [src/components/Blog/BlogLayoutOne.js](<https://github.com/codebucks27/Nextjs-tailwindcss-blog-template/blob/064fe3e87b836f1da5024bfacc854a3efbc4c33b/src/components/Blog/BlogLayoutOne.js>), [velite.config.js](<https://github.com/codebucks27/Nextjs-tailwindcss-blog-template/blob/064fe3e87b836f1da5024bfacc854a3efbc4c33b/velite.config.js>).

## Devlopr Jekyll (hero + blog + gallery + shop trên một theme Jekyll) (8/10)

**Là khuôn chuẩn cho:** khuôn site cá nhân/ấn phẩm trên Jekyll gồm hero gõ chữ, blog có sidebar, thư viện ảnh theo dữ liệu YAML và trang sản phẩm có giỏ hàng

[liên kết](https://github.com/sujaykundu777/devlopr-jekyll) · `sujaykundu777/devlopr-jekyll` · license: MIT (LICENSE: The MIT License, Copyright 2018 Sujay Kundu) · ★ 742 (2026-12-18) · đọc mã tại `8eb8cb7e`

**Vì sao hay:**

- \_layouts có đủ home, blog, post, author, gallery, product, contact, about-me, full-width; \_includes/hero.html dựng khối jumbotron nền cố định (background-attachment: fixed) với dòng typewriteText và hai nút CTA.
- \_data/galleries/overview.yml + thư mục từng bộ ảnh (mountains) cấp dữ liệu cho layout gallery: mỗi bộ có title, directory và bản preview/thumbnail.
- \_config.yml khai báo collections products và authors có output: true, permalink tác giả /blog/authors/:slug, paginate: 4 với paginate\_path /blog/page/:num/.
- \_sass/\_devlopr.scss (1287 dòng) có bản tối qua html[data-theme="dark"] với biến --box-background-color, --light-border-color; $text-width 650px; điểm ngắt 768px, 480px; layout product.html có giỏ hàng nổi snipcart-floating-cart với bộ đếm snipcart-items-count.

**Học được:**

- Gom nhiều loại trang (blog, ảnh, sản phẩm) vào cùng theme bằng collections + layout riêng.
- Thư viện ảnh điều khiển bằng \_data/galleries/\*.yml.
- Hero có nút CTA và hiệu ứng gõ chữ cho trang tác giả.
- Giỏ hàng nhúng bên thứ ba qua layout product (không cần backend).

**Cách áp dụng:** Đọc \_includes/hero.html, \_config.yml (collections, defaults), \_data/galleries/overview.yml, \_layouts/product.html. Bắt chước tổ chức collection + data cho site cá nhân có mục ảnh/cửa hàng nhỏ.

**Tránh/giới hạn:** \_layouts/default.html có sẵn khóa API Snipcart ghi cứng: không sao chép và không dùng lại khóa của người khác; dùng khóa của riêng bạn. Không sao chép ảnh, nội dung demo. License MIT (kho đã commit cả thư mục \_site build nên cây tệp rất lớn).

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `_includes/hero.html`, `_layouts/default.html`, `_layouts/product.html`, `_config.yml`, `_data/galleries/overview.yml`, `_sass/_devlopr.scss`.

Nguồn ghim: [\_includes/hero.html](<https://github.com/sujaykundu777/devlopr-jekyll/blob/8eb8cb7eb758f6515782631b5c2956cc0ad463a8/_includes/hero.html>), [\_config.yml](<https://github.com/sujaykundu777/devlopr-jekyll/blob/8eb8cb7eb758f6515782631b5c2956cc0ad463a8/_config.yml>), [\_data/galleries/overview.yml](<https://github.com/sujaykundu777/devlopr-jekyll/blob/8eb8cb7eb758f6515782631b5c2956cc0ad463a8/_data/galleries/overview.yml>), [\_layouts/product.html](<https://github.com/sujaykundu777/devlopr-jekyll/blob/8eb8cb7eb758f6515782631b5c2956cc0ad463a8/_layouts/product.html>).

## Retypeset (blog Astro đa ngôn ngữ, chữ làm trung tâm) (8/10)

**Là khuôn chuẩn cho:** khuôn trang blog/tạp chí chữ nghĩa: cấu hình giao diện một file, màu OKLCH sáng/tối, nhiều ngôn ngữ, ảnh OG sinh theo bài, chuyển trang có hiệu ứng

[liên kết](https://github.com/radishzzz/astro-theme-retypeset) · `radishzzz/astro-theme-retypeset` · license: MIT (LICENSE: MIT License, Copyright 2025 radishz) · ★ 717 (2026-12-18) · đọc mã tại `7dfbcc8a`

**Vì sao hay:**

- src/config.ts gom thương hiệu, màu, ngôn ngữ vào một object: màu OKLCH (light primary 'oklch(25% 0.005 298)', background 'oklch(96% 0.005 298)'; dark background 'oklch(22% 0.005 298)'), mode light|dark|auto, locale mặc định 'zh' với 11 mã ngôn ngữ.
- src/content.config.ts kiểm frontmatter bằng zod: title, published bắt buộc; pin số nguyên 0-99; abbrlink chỉ chữ thường/số/gạch ngang; lang enum theo danh sách locale.
- src/layouts/Head.astro lắp tiêu đề trang, mô tả, ảnh OG theo slug (/og/${postSlug}.png), mã xác minh công cụ tìm kiếm; src/pages/og/[...image].ts sinh ảnh OG, scripts/apply-lqip.ts tạo ảnh mờ placeholder.
- src/styles/transition.css dùng View Transition: hiệu ứng đổi theme 0.7s cubic-bezier(0.4, 0, 0.2, 1) và fadeInUp translateY(3rem); có tùy chọn reduceMotion trong config.

**Học được:**

- Một tệp cấu hình theme gom màu/ngôn ngữ/SEO; màu viết OKLCH để chỉnh độ sáng nhất quán.
- Schema nội dung chặt (zod) cho frontmatter, kể cả ràng buộc regex cho slug.
- Định tuyến i18n bằng src/pages/[...lang]/ cùng bản dịch bài ngay trong content.
- Chuyển động kiềm chế và có công tắc giảm chuyển động.

**Cách áp dụng:** Đọc src/config.ts, src/content.config.ts, src/layouts/Head.astro, src/styles/transition.css. Bắt chước mô hình config + schema + OG cho blog đa ngôn ngữ.

**Tránh/giới hạn:** Không sao chép nội dung bài (văn học Trung Quốc có bản quyền riêng), font, logo. License MIT. Nhiều plugin rehype/remark tùy biến: chưa đọc từng plugin.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/config.ts`, `src/content.config.ts`, `src/layouts/Head.astro`, `src/styles/transition.css`.

Nguồn ghim: [src/config.ts](<https://github.com/radishzzz/astro-theme-retypeset/blob/7dfbcc8adb17994ac7aa6b0a757311ddb82bf33f/src/config.ts>), [src/content.config.ts](<https://github.com/radishzzz/astro-theme-retypeset/blob/7dfbcc8adb17994ac7aa6b0a757311ddb82bf33f/src/content.config.ts>), [src/layouts/Head.astro](<https://github.com/radishzzz/astro-theme-retypeset/blob/7dfbcc8adb17994ac7aa6b0a757311ddb82bf33f/src/layouts/Head.astro>), [src/styles/transition.css](<https://github.com/radishzzz/astro-theme-retypeset/blob/7dfbcc8adb17994ac7aa6b0a757311ddb82bf33f/src/styles/transition.css>).

## Hugo Theme Console (blog kiểu terminal có mục ảnh) (8/10)

**Là khuôn chuẩn cho:** khuôn trang chủ gộp 3 bài mới + 3 ảnh mới (lưới ảnh có thumbnail tự cắt) cho blog kết hợp nhiếp ảnh

[liên kết](https://github.com/mrmierzejewski/hugo-theme-console) · `mrmierzejewski/hugo-theme-console` · license: MIT (LICENSE: MIT License, Copyright 2020 Marcin Mierzejewski) · ★ 678 (2026-12-18) · đọc mã tại `0418631e`

**Vì sao hay:**

- layouts/index.html lấy 3 bài mới nhất (sort .Pages 'Date' 'desc', bỏ bài .Params.private) và 3 ảnh mới nhất từ mục /photos, mỗi mục có ngày + tiêu đề + tóm tắt.
- layouts/gallery/list.html và single.html là mẫu riêng cho mục ảnh: .Resources.GetMatch lấy ảnh theo Params.image, .Resize "400x" tạo thumbnail, lưới class image-grid, alt lấy từ tiêu đề.
- static/hugo-theme-console/css/console.css đặt token trong :root (--global-font-size 16px, --global-line-height 1.6em, --page-width 70em) và đổi sang --background-color #222225, --page-width 60em trong @media (prefers-color-scheme: dark).
- partials/opengraph.html phát og:title/description/type (article hay website), published\_time ISO 8601 và og:see\_also cho bài cùng series.

**Học được:**

- Hai loại nội dung (bài, ảnh) trên cùng trang chủ, mỗi loại một mẫu danh sách riêng.
- Thumbnail sinh lúc build bằng Hugo image processing (Resize 400x).
- Dark mode chỉ bằng media query prefers-color-scheme, không cần JS.
- Một partial OpenGraph đầy đủ, hỗ trợ series và published\_time.

**Cách áp dụng:** Đọc layouts/index.html, layouts/gallery/list.html, static/hugo-theme-console/css/console.css, layouts/partials/opengraph.html. Bắt chước mục ảnh + OG cho blog nhiếp ảnh/tin.

**Tránh/giới hạn:** Dựa vào terminal.css 0.7.4 và animate.css đóng gói sẵn: kiểm license riêng của chúng trước khi dùng. Không sao chép ảnh, chữ 'Console'. License MIT.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `layouts/index.html`, `layouts/gallery/list.html`, `layouts/_default/baseof.html`, `layouts/partials/opengraph.html`, `static/hugo-theme-console/css/console.css`.

Nguồn ghim: [layouts/index.html](<https://github.com/mrmierzejewski/hugo-theme-console/blob/0418631e543a135bcb11a2203e67e8147bbc601e/layouts/index.html>), [layouts/gallery/list.html](<https://github.com/mrmierzejewski/hugo-theme-console/blob/0418631e543a135bcb11a2203e67e8147bbc601e/layouts/gallery/list.html>), [layouts/partials/opengraph.html](<https://github.com/mrmierzejewski/hugo-theme-console/blob/0418631e543a135bcb11a2203e67e8147bbc601e/layouts/partials/opengraph.html>), [static/hugo-theme-console/css/console.css](<https://github.com/mrmierzejewski/hugo-theme-console/blob/0418631e543a135bcb11a2203e67e8147bbc601e/static/hugo-theme-console/css/console.css>).

## Hashnode Starter Kit (blog Next.js lấy nội dung qua GraphQL) (8/10)

**Là khuôn chuẩn cho:** khuôn blog headless: Next.js Pages Router + Tailwind, dữ liệu qua truy vấn GraphQL, ISR, ba theme (enterprise, hashnode, personal)

[liên kết](https://github.com/Hashnode/starter-kit) · `Hashnode/starter-kit` · license: MIT (license.md; package.json ghi MIT) · ★ 651 (2026-12-18) · đọc mã tại `b9027521`

**Vì sao hay:**

- packages/blog-starter-kit/themes có 3 theme (enterprise, hashnode, personal) dùng chung truy vấn; lib/api/queries/\*.graphql (PostsByPublication, SinglePostByPublication, SearchPostsOfPublication, RSSFeed, Sitemap, SubscribeToNewsletter) và fragments Post/Publication/PageInfo tách riêng khỏi mã giao diện.
- pages/index.tsx và pages/[slug].tsx dùng getStaticProps với revalidate: 1 (tái tạo tĩnh gia tăng) cùng getStaticPaths; có thêm rss.xml.tsx, robots.txt.tsx và api/og/post.tsx.
- tailwind.config.js bật darkMode 'class', đặt primary: colors.blue và tùy biến typography cho khối callout (viền #E2E8F0, nền #F8FAFC, bo 0.5rem); hero-post.tsx dùng lưới grid-cols-1, ảnh bìa cắt w 1600 h 840, tiêu đề text-xl lên lg:text-3xl.
- components/meta.tsx đưa metaTags của publication vào <Head> kèm favicon dự phòng và link RSS.

**Học được:**

- Tách lớp truy vấn GraphQL (queries/fragments) khỏi component giao diện.
- Dùng ISR (revalidate) để blog headless vẫn nhanh và cập nhật.
- Style nội dung Markdown nhập từ CMS qua plugin typography, tùy biến các khối đặc thù (callout).
- Meta/OG lấy từ dữ liệu CMS, có phương án dự phòng.

**Cách áp dụng:** Đọc themes/enterprise/lib/api/queries/PostsByPublication.graphql, pages/index.tsx, tailwind.config.js, components/hero-post.tsx. Bắt chước tách data layer + ISR cho trang tin lấy nội dung từ CMS.

**Tránh/giới hạn:** Bị gắn với dịch vụ Hashnode (host, API riêng). Không sao chép logo/biểu tượng Hashnode (nhãn hiệu), ảnh mặc định. License MIT ghi ở license.md.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/blog-starter-kit/themes/enterprise/lib/api/queries/PostsByPublication.graphql`, `packages/blog-starter-kit/themes/enterprise/pages/index.tsx`, `packages/blog-starter-kit/themes/enterprise/tailwind.config.js`, `packages/blog-starter-kit/themes/enterprise/components/hero-post.tsx`, `packages/blog-starter-kit/themes/enterprise/components/meta.tsx`.

Nguồn ghim: [packages/blog-starter-kit/themes/enterprise/lib/api/queries/PostsByPublication.graphql](<https://github.com/Hashnode/starter-kit/blob/b90275211c2cf594391b14e17771abb4837c5e84/packages/blog-starter-kit/themes/enterprise/lib/api/queries/PostsByPublication.graphql>), [packages/blog-starter-kit/themes/enterprise/pages/index.tsx](<https://github.com/Hashnode/starter-kit/blob/b90275211c2cf594391b14e17771abb4837c5e84/packages/blog-starter-kit/themes/enterprise/pages/index.tsx>), [packages/blog-starter-kit/themes/enterprise/tailwind.config.js](<https://github.com/Hashnode/starter-kit/blob/b90275211c2cf594391b14e17771abb4837c5e84/packages/blog-starter-kit/themes/enterprise/tailwind.config.js>), [packages/blog-starter-kit/themes/enterprise/components/hero-post.tsx](<https://github.com/Hashnode/starter-kit/blob/b90275211c2cf594391b14e17771abb4837c5e84/packages/blog-starter-kit/themes/enterprise/components/hero-post.tsx>).

## Typo (Hugo: đổi bảng màu bằng một tham số, nối CSS có fingerprint) (8/10)

**Là khuôn chuẩn cho:** khuôn blog Hugo cực gọn: biến CSS cho khoảng cách/chữ, 9 bảng màu thay được bằng một tham số, danh sách bài dạng dòng

[liên kết](https://github.com/tomfran/typo) · `tomfran/typo` · license: MIT (LICENSE: MIT License, Copyright 2024 Francesco Tomaselli) · ★ 614 (2026-12-18) · đọc mã tại `1b3db752`

**Vì sao hay:**

- assets/css/vars.css đặt token khoảng cách và chữ: --main-width 780px, --main-padding 1.4em, font serif --font-body 'Literata', cỡ --h1-font-size 2em / --h2-font-size 1.8em, --p-line-height 1.5em.
- layouts/partials/head/css.html nối 7 tệp (reset, vars, utils, fonts, syntax-highlighting, main, custom), thêm css/colors/<colorPalette>.css theo tham số rồi minify + fingerprint thành một <link>.
- assets/css/colors/ có 9 bảng màu (default, catpuccin, gruvebox, eink, base16-\*) mỗi bảng chỉ khai báo vài biến sáng/tối, ví dụ catpuccin: --background-dark rgb(48, 52, 70).
- layouts/\_default/home.html hiển thị khối giới thiệu từ tham số homeIntroTitle/homeIntroContent rồi biểu tượng xã hội; post-entry.html là một dòng 'ngày + tiêu đề (+ tóm tắt nếu bật listSummaries)'.

**Học được:**

- Palette là tệp biến nhỏ (6-10 biến sáng/tối); đổi giao diện bằng một tham số cấu hình.
- Gộp CSS theo thứ tự cố định rồi minify/fingerprint để cache bền.
- Danh sách bài dạng dòng ngày + tiêu đề cho trang lưu trữ báo chí.
- Tách tệp custom.css để người dùng ghi đè mà không sửa theme.

**Cách áp dụng:** Đọc assets/css/vars.css, layouts/partials/head/css.html, assets/css/colors/catpuccin.css, layouts/partials/post-entry.html. Bắt chước cơ chế palette cho site tin/blog cần nhiều tông màu.

**Tránh/giới hạn:** Font Literata/Monaspace có điều khoản riêng: không đóng gói lại. Không sao chép bài trong content/, ảnh, logo. License MIT.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `assets/css/vars.css`, `layouts/partials/head/css.html`, `assets/css/colors/catpuccin.css`, `layouts/_default/home.html`, `layouts/partials/post-entry.html`.

Nguồn ghim: [assets/css/vars.css](<https://github.com/tomfran/typo/blob/1b3db752a3989a9f43a2da52db4f183110d30295/assets/css/vars.css>), [layouts/partials/head/css.html](<https://github.com/tomfran/typo/blob/1b3db752a3989a9f43a2da52db4f183110d30295/layouts/partials/head/css.html>), [assets/css/colors/catpuccin.css](<https://github.com/tomfran/typo/blob/1b3db752a3989a9f43a2da52db4f183110d30295/assets/css/colors/catpuccin.css>), [layouts/partials/post-entry.html](<https://github.com/tomfran/typo/blob/1b3db752a3989a9f43a2da52db4f183110d30295/layouts/partials/post-entry.html>).

## Astro Ink (blog cá nhân, nhiều bảng màu) (8/10)

**Là khuôn chuẩn cho:** khuôn trang blog cá nhân một cột: hero tác giả, ba bài gần nhất, thẻ bài kiểu ngày lớn, đổi bảng màu bằng một khóa cấu hình

[liên kết](https://github.com/one-aalam/astro-ink) · `one-aalam/astro-ink` · license: MIT · ★ 595 (2026-12-18) · đọc mã tại `5457fb87`

**Vì sao hay:**

- tailwind.theme.config.cjs định nghĩa 7 bảng màu (purpleheart, pinktown, orangecity, ambersky, limeroute, indigone, rosegarden) và mỗi bảng chỉ gồm primary/secondary/dark.primary/dark.secondary/accent, nên đổi nhận diện chỉ cần đổi một khóa.
- PostPreview.astro có hai biến thể bằng BEM (post-preview và post-preview--card); biến thể thẻ đổi hướng bằng 'flex flex-col-reverse gap-4 sm:w-72 md:w-60 lg:w-64', ngày hiển thị cỡ text-6xl làm điểm nhấn thay cho ảnh bìa.
- index.astro dựng trang chủ gồm hero (ảnh tròn trên mobile, bo góc từ md), đường kẻ, danh sách 'posts.slice(0, 3)' rồi nút 'All Posts'; thứ tự section ngắn và dễ lặp.
- content/config.ts ép schema Zod cho bài (title tối đa 100 ký tự, tags, category, date) và BaseHead.astro gắn og:/twitter:card, theme-color, script nội tuyến đọc localStorage/prefers-color-scheme trước khi vẽ để tránh nháy màu.

**Học được:**

- Tách bảng màu thành một file theme (primary, secondary, bản dark) rồi cho Tailwind đọc, thay vì rải màu trong component.
- Làm thẻ danh sách một component hai biến thể (hàng/thẻ) bằng modifier BEM + @apply.
- Đặt script chọn theme sáng/tối inline trong head để không bị flash.
- Khóa schema frontmatter bằng Zod, giới hạn độ dài tiêu đề để giữ giao diện không vỡ.

**Cách áp dụng:** Đọc tailwind.theme.config.cjs, PostPreview.astro và BaseHead.astro trước; áp cho blog/ghi chú cá nhân hoặc trang tác giả của tòa soạn nhỏ.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font, văn bản thương hiệu hay nội dung bài mẫu; chỉ học khuôn bố cục/cấu trúc. Dự án Tailwind v3 và Astro đời cũ (getEntryBySlug, ViewTransitions): kiểm tương thích trước khi nâng. Ảnh avatar trong hero là URL ngoài, không dùng.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `tailwind.theme.config.cjs`, `src/components/PostPreview.astro`, `src/components/BaseHead.astro`, `src/pages/index.astro`, `src/content/config.ts`.

Nguồn ghim: [tailwind.theme.config.cjs](<https://github.com/one-aalam/astro-ink/blob/5457fb871cdc01ff262b7e8b7af0d426b1afcec2/tailwind.theme.config.cjs>), [src/components/PostPreview.astro](<https://github.com/one-aalam/astro-ink/blob/5457fb871cdc01ff262b7e8b7af0d426b1afcec2/src/components/PostPreview.astro>), [src/components/BaseHead.astro](<https://github.com/one-aalam/astro-ink/blob/5457fb871cdc01ff262b7e8b7af0d426b1afcec2/src/components/BaseHead.astro>), [src/pages/index.astro](<https://github.com/one-aalam/astro-ink/blob/5457fb871cdc01ff262b7e8b7af0d426b1afcec2/src/pages/index.astro>), [src/content/config.ts](<https://github.com/one-aalam/astro-ink/blob/5457fb871cdc01ff262b7e8b7af0d426b1afcec2/src/content/config.ts>).

## Hugo Dream (lưới thẻ daisyUI, mặt sau lật) (8/10)

**Là khuôn chuẩn cho:** khuôn trang chủ blog dạng lưới thẻ có ảnh bìa, chế độ zen một cột và đa ngôn ngữ 18 locale

[liên kết](https://github.com/g1eny0ung/hugo-theme-dream) · `g1eny0ung/hugo-theme-dream` · license: MIT · ★ 591 (2026-12-18) · đọc mã tại `6f63d731`

**Vì sao hay:**

- layouts/index.html lát bài vào lưới 'w-full md:w-1/2 lg:w-1/3 xl:w-1/4' (1/2/3/4 cột theo màn hình) và có nhánh zenMode dùng cột 'max-w-[65ch]'.
- layouts/\_default/summary.html là thẻ bài: ảnh bìa xử lý ra webp qua .Process, có width/height, tiêu đề dùng 'after:absolute after:inset-0' để cả thẻ bấm được chỉ với một thẻ a, kèm thời gian đọc.
- baseof.html đọc khóa 'hugo-theme-dream-is-dark' trong localStorage hoặc prefers-color-scheme rồi đặt data-theme trước khi vẽ; hai theme sáng/tối cấu hình qua site.Params.lightTheme/darkTheme.
- Thư mục i18n có 18 file ngôn ngữ (có cả vi.toml) và baseof đặt dir theo site.Language.Direction cho ngôn ngữ phải-sang-trái.

**Học được:**

- Lưới thẻ 1/2/3/4 cột bằng bốn class breakpoint trên cùng một phần tử.
- Thẻ bấm được cả khối bằng liên kết kéo giãn (after:absolute after:inset-0), không bọc cả thẻ trong a.
- Cho phép chế độ đọc một cột (zen) như một cờ cấu hình, dùng chung dữ liệu bài.
- Tách chuỗi UI ra i18n/\*.toml và đặt dir theo ngôn ngữ.

**Cách áp dụng:** Đọc layouts/index.html, layouts/\_default/summary.html và baseof.html; dùng cho trang tin/blog cần lưới ảnh bìa và đa ngôn ngữ.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font, văn bản thương hiệu hay nội dung bài mẫu; chỉ học khuôn bố cục/cấu trúc. Tải Alpine, Mermaid, ionicons từ CDN (có SRI) nên cần chính sách CSP/tự host. Ảnh bìa mặc định default1-4.jpg là nội dung của theme.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `layouts/index.html`, `layouts/_default/baseof.html`, `layouts/_default/summary.html`, `i18n/en.toml`, `LICENSE`.

Nguồn ghim: [layouts/index.html](<https://github.com/g1eny0ung/hugo-theme-dream/blob/6f63d7314ff66a69180a4c2187a86758cae55b8c/layouts/index.html>), [layouts/\_default/baseof.html](<https://github.com/g1eny0ung/hugo-theme-dream/blob/6f63d7314ff66a69180a4c2187a86758cae55b8c/layouts/_default/baseof.html>), [layouts/\_default/summary.html](<https://github.com/g1eny0ung/hugo-theme-dream/blob/6f63d7314ff66a69180a4c2187a86758cae55b8c/layouts/_default/summary.html>), [i18n/en.toml](<https://github.com/g1eny0ung/hugo-theme-dream/blob/6f63d7314ff66a69180a4c2187a86758cae55b8c/i18n/en.toml>), [LICENSE](<https://github.com/g1eny0ung/hugo-theme-dream/blob/6f63d7314ff66a69180a4c2187a86758cae55b8c/LICENSE>).

## Astro Micro (blog + dự án, Tailwind 4, không framework) (8/10)

**Là khuôn chuẩn cho:** khuôn trang blog/portfolio một cột hẹp: giới thiệu, bài mới, dự án gần đây, liên hệ; header kính mờ cố định, animate khi cuộn

[liên kết](https://github.com/trevortylerlee/astro-micro) · `trevortylerlee/astro-micro` · license: MIT · ★ 542 (2026-12-18) · đọc mã tại `af69926c`

**Vì sao hay:**

- src/styles/global.css (150 dòng) gom nền tảng: header cố định 'saturate-200 backdrop-blur-xs' nền 75% trong suốt, main 'py-32', 'scroll-padding-top: 100px' để neo không bị header che.
- Dark mode dùng '@custom-variant dark (&:is(.dark \*))' của Tailwind 4 và hai bộ biến mã nguồn --astro-code-\* (sáng/tối) cho Shiki, kèm nút copy code có hiệu ứng active:scale-90.
- index.astro lặp ba khối cùng khuôn (tiêu đề + liên kết 'See all' + danh sách ArrowCard) với số bài lấy từ SITE.NUM\_POSTS\_ON\_HOMEPAGE và lớp .animate (translate-y-3, opacity-0) để hiện dần.
- content.config.ts định nghĩa hai collection blog và projects bằng glob loader, date 'z.coerce.date()', trường draft; các liên kết mạng xã hội có aria-label dạng 'Tên site on Dịch vụ'.

**Học được:**

- Một khối 'tiêu đề + See all + danh sách thẻ' dùng lại cho bài và dự án.
- Header cố định kính mờ cộng scroll-padding-top để neo heading.
- Chuyển động nhẹ: một class .animate dịch 12px + mờ, không thư viện.
- Hai collection độc lập với trường draft để lọc bản nháp ở mọi trang.

**Cách áp dụng:** Đọc global.css, index.astro rồi content.config.ts; dùng làm nền cho blog cá nhân, trang khoa học/ghi chú kỹ thuật.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font, văn bản thương hiệu hay nội dung bài mẫu; chỉ học khuôn bố cục/cấu trúc. Thư mục public/pagefind là chỉ mục sinh sẵn, không học. Bài giới thiệu trên trang chủ là nội dung riêng của tác giả.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/styles/global.css`, `src/pages/index.astro`, `src/content.config.ts`.

Nguồn ghim: [src/styles/global.css](<https://github.com/trevortylerlee/astro-micro/blob/af69926c87341719846fe0e7a415483deb4e05ee/src/styles/global.css>), [src/pages/index.astro](<https://github.com/trevortylerlee/astro-micro/blob/af69926c87341719846fe0e7a415483deb4e05ee/src/pages/index.astro>), [src/content.config.ts](<https://github.com/trevortylerlee/astro-micro/blob/af69926c87341719846fe0e7a415483deb4e05ee/src/content.config.ts>).

## Hugo m10c (cột bên cố định, SCSS) (8/10)

**Là khuôn chuẩn cho:** khuôn blog có thanh bên tác giả cố định bên trái từ 940px, màu chỉnh qua params, danh sách bài viền đứt

[liên kết](https://github.com/vaga/hugo-theme-m10c) · `vaga/hugo-theme-m10c` · license: MIT · ★ 526 (2026-12-18) · đọc mã tại `862c6e94`

**Vì sao hay:**

- main.scss mở đầu bằng 5 biến SCSS lấy từ params Hugo với mặc định (darkest #242930, dark #353b43, light #afbac4, lightest #ffffff, primary #57cc8a) nên người dùng đổi palette không cần sửa SCSS.
- components/\_app.scss: header là cột 20rem 'position: fixed; min-height: 100vh' chỉ khi '@media (min-width: 940px)', còn dưới đó là khối xếp dọc; nội dung nhận 'margin-left: 20rem' và 'max-width: 65rem'.
- baseof.html gọi template nội bộ opengraph, twitter\_cards, google\_analytics và biên dịch SCSS qua css.Sass | resources.Minify | resources.Fingerprint; avatar có alt lấy từ tên tác giả.
- \_posts\_list.scss chỉ 26 dòng: mục danh sách ngăn bằng 'border-bottom: 1px dashed rgba(255,255,255,0.3)', mô tả 0.8em căn cùng icon.

**Học được:**

- Truyền màu từ cấu hình Hugo vào biến SCSS bằng ExecuteAsTemplate.
- Một breakpoint duy nhất (940px) đổi từ xếp dọc sang sidebar cố định.
- Pipeline asset: Sass, Minify, Fingerprint.
- Dùng partial icon + data/icons.json thay cho thư viện icon font.

**Cách áp dụng:** Đọc assets/css/main.scss, components/\_app.scss và layouts/\_default/baseof.html; dùng cho blog/nhật ký có sidebar giới thiệu.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font, văn bản thương hiệu hay nội dung bài mẫu; chỉ học khuôn bố cục/cấu trúc. Chỉ 1 breakpoint và không có chế độ sáng; font hệ thống nên không nên coi là mẫu chữ. Chưa kiểm a11y của bảng màu (tương phản chưa đo).

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `assets/css/main.scss`, `assets/css/components/_app.scss`, `assets/css/components/_posts_list.scss`, `layouts/_default/baseof.html`.

Nguồn ghim: [assets/css/main.scss](<https://github.com/vaga/hugo-theme-m10c/blob/862c6e941be9bc46ce8adc6a2fa9e984ba647d6f/assets/css/main.scss>), [assets/css/components/\_app.scss](<https://github.com/vaga/hugo-theme-m10c/blob/862c6e941be9bc46ce8adc6a2fa9e984ba647d6f/assets/css/components/_app.scss>), [assets/css/components/\_posts\_list.scss](<https://github.com/vaga/hugo-theme-m10c/blob/862c6e941be9bc46ce8adc6a2fa9e984ba647d6f/assets/css/components/_posts_list.scss>), [layouts/\_default/baseof.html](<https://github.com/vaga/hugo-theme-m10c/blob/862c6e941be9bc46ce8adc6a2fa9e984ba647d6f/layouts/_default/baseof.html>).

## Shirone (blog Material 3 Expressive, DESIGN.md) (8/10)

**Là khuôn chuẩn cho:** khuôn blog theo hệ token Material 3: DESIGN.md máy đọc được, atoms/molecules/organisms, quy tắc cho agent

[liên kết](https://github.com/LyraVoid/Shirone) · `LyraVoid/Shirone` · license: MIT · ★ 525 (2026-12-18) · đọc mã tại `fd376dc6`

**Vì sao hay:**

- DESIGN.md (575 dòng) khai màu bằng oklch cho từng vai (primary 'oklch(42% 0.16 315)', surface-container-lowest...highest, outline, error) kèm typography display/headline với cỡ, line-height, letter-spacing cụ thể.
- Phần Layout của DESIGN.md định nghĩa lớp kích thước cửa sổ Compact (<600dp), Medium (600-839dp)... cùng mật độ comfortable/compact theo '(hover: hover) and (pointer: fine)'.
- src/components/atoms có 68 file chia theo nhóm action/blog/display/feedback/input/navigation/overlay; PostCard.astro (479 dòng) chú thích dùng token Card, bo 'corner-large', có sẵn srcset avif và 'imageSizes'.
- AGENTS.md (58 dòng) cấm màu cố định ngoài token, cấm chuỗi UI hard-code (dùng i18nKey cho 10 locale) và đặt quy tắc 'zero extra burden' cho tính năng tùy chọn.

**Học được:**

- Viết DESIGN.md làm nguồn sự thật token, rồi buộc mã dùng token (--shape-corner-\*, --m3e-type-\*).
- Phân lớp atoms/molecules/organisms và cấm lớp dưới import lớp trên.
- Tính năng tùy chọn tắt thì không gửi request ngoài, không để lại DOM.
- Khai mật độ giao diện theo kiểu con trỏ, không theo kích thước màn hình.

**Cách áp dụng:** Đọc DESIGN.md, AGENTS.md rồi PostCard.astro; dùng khi dựng blog/tạp chí cần hệ thiết kế đầy đủ và rõ luật cho agent.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font, văn bản thương hiệu hay nội dung bài mẫu; chỉ học khuôn bố cục/cấu trúc. Repo là bản fork phong cách từ Fuwari (LICENSE MIT ghi tên saicaca), giữ thông báo bản quyền gốc nếu lấy mã. Phong cách anime là bản sắc riêng, không phù hợp mọi ngành. Chưa chạy được build nên chưa kiểm hiển thị.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `DESIGN.md`, `AGENTS.md`, `src/components/atoms/blog/PostCard.astro`, `src/components/AGENTS.md`, `LICENSE`.

Nguồn ghim: [DESIGN.md](<https://github.com/LyraVoid/Shirone/blob/fd376dc634e273bdd52f5953f62a77c0cd1aa967/DESIGN.md>), [AGENTS.md](<https://github.com/LyraVoid/Shirone/blob/fd376dc634e273bdd52f5953f62a77c0cd1aa967/AGENTS.md>), [src/components/atoms/blog/PostCard.astro](<https://github.com/LyraVoid/Shirone/blob/fd376dc634e273bdd52f5953f62a77c0cd1aa967/src/components/atoms/blog/PostCard.astro>), [src/components/AGENTS.md](<https://github.com/LyraVoid/Shirone/blob/fd376dc634e273bdd52f5953f62a77c0cd1aa967/src/components/AGENTS.md>), [LICENSE](<https://github.com/LyraVoid/Shirone/blob/fd376dc634e273bdd52f5953f62a77c0cd1aa967/LICENSE>).

## Hugo Bear Blog (blog siêu nhẹ, SEO đầy đủ) (7/10)

**Là khuôn chuẩn cho:** khuôn trang blog văn bản thuần siêu nhẹ: baseof 1 trang CSS nội tuyến, partial SEO/OG/schema, dark mode theo hệ điều hành

[liên kết](https://github.com/janraasch/hugo-bearblog) · `janraasch/hugo-bearblog` · license: MIT · ★ 1.541 (2026-12-18) · đọc mã tại `9538d341`

**Vì sao hay:**

- layouts/\_default/baseof.html tách rõ head/header/main/footer và có hai điểm mở rộng `custom_head.html`, `custom_body.html` để người dùng ghi đè mà không sửa theme.
- layouts/partials/seo\_tags.html (12 dòng) gom meta title/description/keywords và gọi `_internal/opengraph.html`, `twitter_cards.html`, `schema.html` của Hugo: SEO đủ bộ chỉ bằng ba lời gọi.
- layouts/partials/style.html (159 dòng) đặt toàn bộ CSS nội tuyến với `--width: 720px`, `--font-main: Verdana, sans-serif`, bảng biến màu và bản tối `--background-color: #01242e` trong `prefers-color-scheme: dark`.

**Học được:**

- Một file style.html làm toàn bộ CSS: không build step, không request CSS ngoài.
- Chốt 6-7 biến màu (nền, heading, text, link, visited, blockquote) và đảo lại cho dark mode.
- Luôn chừa partial rỗng cho người dùng chèn head/body.
- SEO dùng template nội bộ của generator thay vì tự viết thẻ.

**Cách áp dụng:** Đọc layouts/\_default/baseof.html, partials/seo\_tags.html rồi partials/style.html. Dùng khi cần blog/trang ghi chú tải nhanh dưới 1 file CSS.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu. License MIT (Jan Raasch, 2020). Thiết kế cố ý không có ảnh bìa, lưới thẻ hay sidebar nên không hợp trang tin nhiều khối. Chưa chạy hugo build.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `layouts/_default/baseof.html`, `layouts/partials/seo_tags.html`, `layouts/partials/style.html`.

Nguồn ghim: [layouts/\_default/baseof.html](<https://github.com/janraasch/hugo-bearblog/blob/9538d3418914b2a834e0a93c588a26590d6b9ffa/layouts/_default/baseof.html>), [layouts/partials/seo\_tags.html](<https://github.com/janraasch/hugo-bearblog/blob/9538d3418914b2a834e0a93c588a26590d6b9ffa/layouts/partials/seo_tags.html>), [layouts/partials/style.html](<https://github.com/janraasch/hugo-bearblog/blob/9538d3418914b2a834e0a93c588a26590d6b9ffa/layouts/partials/style.html>).

## Chalk (Jekyll blog theme: danh sách bài + scroll-appear) (7/10)

**Là khuôn chuẩn cho:** khuôn trang blog biên tập một cột: danh sách bài kèm mô tả, đổi theme sáng/tối bằng hai stylesheet, hiệu ứng hiện dần khi cuộn

[liên kết](https://github.com/nielsenramon/chalk) · `nielsenramon/chalk` · license: MIT · ★ 1.282 (2026-12-18) · đọc mã tại `960d99fa`

**Vì sao hay:**

- index.html chỉ là một `<ul class="article-list">` lặp `paginator.posts`, mỗi mục có tiêu đề + icon mũi tên SVG, mô tả (ưu tiên `post.description`, rơi về `excerpt`) và `article/info-footer.html`.
- \_includes/head.html phát đủ `og:*` và `twitter:*`, ảnh social lấy từ `page.thumb_image` hoặc og-image mặc định: SEO nằm ở một partial duy nhất.
- \_assets/stylesheets/light.scss và dark.scss là hai bộ biến riêng (thang xám `$gray-darkest: #121111` rồi `lighten`), nạp cả hai ở head, bật tắt qua `dark.disabled` trong themetoggle.js và lưu `localStorage`.
- \_assets/stylesheets/\_variables.scss chốt `$max-width: 650px`, `$columns: 12`, `$gutter: 20px`, `$base-line-height: 1.8`, font Lato + Cormorant Garamond; \_scrollappear.scss dùng `.appear`/`.appeared` với `transition: opacity 0.5s`.
- \_config.yml có cờ `scrollappear_enabled`, `theme_toggle`, `local_fonts`, `paginate: 25` để bật tắt hiệu ứng mà không sửa layout.

**Học được:**

- Cột đọc 650px, line-height 1.8, hai font (sans + serif) tạo giọng biên tập.
- Theme sáng/tối = hai file SCSS biến, nạp stylesheet và tắt một cái.
- Hiện dần khi cuộn là hai lớp CSS + một plugin 30 dòng, chỉ bật bằng cờ cấu hình.
- Danh sách bài dùng mô tả viết tay trước, tự cắt trích đoạn sau.

**Cách áp dụng:** Đọc index.html, \_includes/head.html, \_assets/stylesheets/\_variables.scss và light.scss. Dùng cho blog/trang ghi chú cần giọng chữ biên tập, ít khối, có đổi theme.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu. License MIT (Nielsen Ramon, 2017). Dùng jQuery và bộ build gem jekyll-assets cũ; tránh sao chép các phụ thuộc cũ này. Chưa chạy Jekyll.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `index.html`, `_includes/head.html`, `_assets/stylesheets/_variables.scss`, `_assets/stylesheets/light.scss`, `_assets/stylesheets/modules/_scrollappear.scss`, `_assets/javascripts/themetoggle.js`, `_config.yml`.

Nguồn ghim: [index.html](<https://github.com/nielsenramon/chalk/blob/960d99faa3e9ce5bee7854623807408b04e6da79/index.html>), [\_includes/head.html](<https://github.com/nielsenramon/chalk/blob/960d99faa3e9ce5bee7854623807408b04e6da79/_includes/head.html>), [\_assets/stylesheets/\_variables.scss](<https://github.com/nielsenramon/chalk/blob/960d99faa3e9ce5bee7854623807408b04e6da79/_assets/stylesheets/_variables.scss>), [\_assets/stylesheets/light.scss](<https://github.com/nielsenramon/chalk/blob/960d99faa3e9ce5bee7854623807408b04e6da79/_assets/stylesheets/light.scss>), [\_assets/stylesheets/modules/\_scrollappear.scss](<https://github.com/nielsenramon/chalk/blob/960d99faa3e9ce5bee7854623807408b04e6da79/_assets/stylesheets/modules/_scrollappear.scss>), [\_assets/javascripts/themetoggle.js](<https://github.com/nielsenramon/chalk/blob/960d99faa3e9ce5bee7854623807408b04e6da79/_assets/javascripts/themetoggle.js>), [\_config.yml](<https://github.com/nielsenramon/chalk/blob/960d99faa3e9ce5bee7854623807408b04e6da79/_config.yml>).

## Klisé (Jekyll tối giản, dark mode, JSON-LD) (7/10)

**Là khuôn chuẩn cho:** khuôn trang blog cá nhân/biên tập tối giản: đổi theme không nháy, nav CSS-only, JSON-LD BlogPosting, lightbox ảnh

[liên kết](https://github.com/piharpi/jekyll-klise) · `piharpi/jekyll-klise` · license: MIT · ★ 1.062 (2026-12-18) · đọc mã tại `35f18a3b`

**Vì sao hay:**

- \_layouts/default.html chạy script nội tuyến đặt `data-theme` TRƯỚC khi vẽ (đọc localStorage hoặc `prefers-color-scheme`) và gắn class `notransition` rồi gỡ sau 75ms: không nháy sáng khi tải.
- assets/js/main.js ngắn: toggle theme lưu localStorage, lắng nghe thay đổi `prefers-color-scheme` cho tới khi người dùng chọn, làm mờ nội dung khi mở menu qua checkbox `#menu-trigger`.
- \_includes/schema.html phát JSON-LD `BlogPosting` cho bài (headline, datePublished, dateModified, image) và `WebSite` cho trang khác, mô tả cắt 200 ký tự.
- \_sass/klise/\_dark.scss gom toàn bộ ghi đè `body[data-theme="dark"]` ở một file, tách khỏi \_base/\_layout/\_post.
- \_layouts/default.html có `<main aria-label="Content">` và hỗ trợ `dir` từ `page.direction` (bài mẫu tiếng Ả Rập).

**Học được:**

- Đặt theme trước khi render để tránh flash, dùng class tắt transition tạm thời.
- Dark mode = một file SASS ghi đè theo `data-theme`, mặc định theo hệ điều hành.
- JSON-LD chọn kiểu theo loại trang trong một include.
- Hỗ trợ RTL qua biến `direction` ở layout.

**Cách áp dụng:** Đọc \_layouts/default.html, assets/js/main.js, \_includes/schema.html rồi \_sass/klise/\_dark.scss. Dùng cho blog cá nhân/ghi chú cần dark mode sạch và SEO có cấu trúc.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu. License MIT (Mahendrata Harpi, 2019). File \_fonts.scss nhúng dữ liệu font lớn (khoảng 22 KB): không sao chép font. Chưa chạy Jekyll.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `_layouts/default.html`, `assets/js/main.js`, `_includes/schema.html`, `_sass/klise/_dark.scss`, `_sass/klise/_base.scss`.

Nguồn ghim: [\_layouts/default.html](<https://github.com/piharpi/jekyll-klise/blob/35f18a3bdf1250273968c617cb01dae2ba3cff8c/_layouts/default.html>), [assets/js/main.js](<https://github.com/piharpi/jekyll-klise/blob/35f18a3bdf1250273968c617cb01dae2ba3cff8c/assets/js/main.js>), [\_includes/schema.html](<https://github.com/piharpi/jekyll-klise/blob/35f18a3bdf1250273968c617cb01dae2ba3cff8c/_includes/schema.html>), [\_sass/klise/\_dark.scss](<https://github.com/piharpi/jekyll-klise/blob/35f18a3bdf1250273968c617cb01dae2ba3cff8c/_sass/klise/_dark.scss>), [\_sass/klise/\_base.scss](<https://github.com/piharpi/jekyll-klise/blob/35f18a3bdf1250273968c617cb01dae2ba3cff8c/_sass/klise/_base.scss>).

## Mainroad (Hugo: tạp chí có sidebar widget) (7/10)

**Là khuôn chuẩn cho:** khuôn trang tạp chí/tin tức có hai cột: danh sách bài có ảnh thu nhỏ, sidebar gồm widget cấu hình được

[liên kết](https://github.com/Vimux/Mainroad) · `Vimux/Mainroad` · license: GPL-2.0 · ★ 1.047 (2026-12-18) · đọc mã tại `13e04b36`

**Vì sao hay:**

- layouts/\_default/baseof.html bọc `.container--outer` > `.wrapper.flex` > `.primary` + `sidebar.html`; assets/css/style.css đặt `.container` max-width 1080px, `.primary` flex-basis 65.83% và `.sidebar` 31.66%.
- layouts/partials/sidebar.html chọn vị trí sidebar (`left`) theo loại trang home/single/list rồi lặp danh sách widget từ cấu hình; mỗi widget là một file trong layouts/partials/widgets/ (recent, taglist, categories, search, social...).
- layouts/\_default/summary.html + partials/post\_thumbnail.html: thẻ bài `list__item` có thumbnail tùy chọn (chuỗi hoặc map `src`/`visibility`), `alt` lấy từ tiêu đề bài, đọc tiếp bằng nút `btn`.
- assets/css/style.css thu gọn theo ba mốc `max-width` 1475px, 900px, 767px (sidebar xuống dưới) và 620px.
- Thư mục i18n/ có hàng chục file ngôn ngữ (ru, zh-cn, fi, de, ja...) cho nhãn giao diện.

**Học được:**

- Tạp chí hai cột = flex 65.83% / 31.66%, sidebar có thể ở trái, ẩn theo loại trang.
- Widget là partial độc lập, danh sách bật tắt nằm trong cấu hình.
- Thẻ danh sách có ảnh thumbnail tùy chọn theo vị trí hiển thị.
- Nhãn UI nằm ở i18n, không hard-code trong layout.

**Cách áp dụng:** Đọc layouts/\_default/baseof.html, partials/sidebar.html, summary.html rồi assets/css/style.css. Dùng cho site tin tức/blog nhiều chuyên mục cần cột phụ.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font có bản quyền, văn bản thương hiệu hay nội dung mẫu. License GPL-2.0 (đã đọc LICENSE.md): mã dẫn xuất phải giữ GPL, chỉ học cấu trúc rồi viết lại; theme gốc cũng dựa trên theme WordPress MH Magazine lite. Thiết kế dùng font Google Open Sans theo mặc định. Chưa chạy hugo.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `layouts/_default/baseof.html`, `layouts/partials/sidebar.html`, `layouts/_default/summary.html`, `layouts/partials/post_thumbnail.html`, `layouts/partials/widgets/recent.html`, `assets/css/style.css`.

Nguồn ghim: [layouts/\_default/baseof.html](<https://github.com/Vimux/Mainroad/blob/13e04b3694ea2d20a68cfbfaea42a8c565079809/layouts/_default/baseof.html>), [layouts/partials/sidebar.html](<https://github.com/Vimux/Mainroad/blob/13e04b3694ea2d20a68cfbfaea42a8c565079809/layouts/partials/sidebar.html>), [layouts/\_default/summary.html](<https://github.com/Vimux/Mainroad/blob/13e04b3694ea2d20a68cfbfaea42a8c565079809/layouts/_default/summary.html>), [layouts/partials/post\_thumbnail.html](<https://github.com/Vimux/Mainroad/blob/13e04b3694ea2d20a68cfbfaea42a8c565079809/layouts/partials/post_thumbnail.html>), [layouts/partials/widgets/recent.html](<https://github.com/Vimux/Mainroad/blob/13e04b3694ea2d20a68cfbfaea42a8c565079809/layouts/partials/widgets/recent.html>), [assets/css/style.css](<https://github.com/Vimux/Mainroad/blob/13e04b3694ea2d20a68cfbfaea42a8c565079809/assets/css/style.css>).

## Simply (theme Ghost nhiều mẫu: lưới ảnh, podcast, portfolio) (7/10)

**Là khuôn chuẩn cho:** khuôn theme xuất bản Ghost/Handlebars có nhiều mẫu trang chủ (slider, lưới, nhiếp ảnh, podcast, portfolio) chọn theo cấu hình

[liên kết](https://github.com/godofredoninja/simply) · `godofredoninja/simply` · license: GPL-3.0-or-later (package.json) / LICENSE GNU GPL v3 · ★ 704 (2026-12-18) · đọc mã tại `fc639405`

**Vì sao hay:**

- Gốc theme có sẵn các mẫu godo-template-featured-slider, -featured, -grid, -medium, -medium-sidebar, -photographer, -portfolio, -sidebar, godo-podcast, godo-home-personal; mỗi mẫu dùng chung partial thẻ bài (components/media-cover, primary-tag, author-meta).
- godo-template-photographer.hbs: lưới grid md:grid-cols-2 lg:grid-cols-3, mỗi <article> có ảnh bìa phủ gradient, tiêu đề text-4xl ở đáy thẻ, nền bg-dark khi bài không có ảnh.
- package.json khai báo posts\_per\_page 18 và mục config.custom gồm các lựa chọn select/text/color (kiểu bố cục, kiểu phân trang như Infinite Scroll, màu), cho phép người biên tập chỉnh giao diện trong admin Ghost.
- locales/ có nhiều ngôn ngữ (es.json 88 khóa như 'Newer Posts', 'Older Posts') và có amp.hbs riêng cho AMP.

**Học được:**

- Một theme xuất bản, nhiều bố cục trang chủ: tách mẫu theo file và chọn bằng custom setting.
- Thẻ ảnh bìa với gradient phủ để chữ đọc được kể cả khi thiếu ảnh (fallback nền tối).
- Khóa dịch cho nhãn UI (Newer/Older Posts, By, Updated) ở locales/\*.json.
- Có bản AMP và cuộn vô hạn tùy chọn.

**Cách áp dụng:** Đọc package.json (config.custom), godo-template-photographer.hbs, default.hbs, locales/es.json. Bắt chước tách mẫu trang chủ theo loại nội dung cho trang tin, nhiếp ảnh, podcast.

**Tránh/giới hạn:** License GPL-3.0-or-later (copyleft): chỉ học khuôn, không chép mã vào dự án đóng. main.css đã build/minify nên không đọc để học. Không sao chép ảnh, logo, nội dung demo.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `godo-template-photographer.hbs`, `package.json`, `locales/es.json`, `custom-post-sidebar.hbs`, `assets/styles/main.css`.

Nguồn ghim: [godo-template-photographer.hbs](<https://github.com/godofredoninja/simply/blob/fc63940518333d073d8fe700f065ee24c0662d6a/godo-template-photographer.hbs>), [package.json](<https://github.com/godofredoninja/simply/blob/fc63940518333d073d8fe700f065ee24c0662d6a/package.json>), [locales/es.json](<https://github.com/godofredoninja/simply/blob/fc63940518333d073d8fe700f065ee24c0662d6a/locales/es.json>).

## Long Haul (Jekyll tập trung chữ: thang chữ và breakpoint tách tệp) (7/10)

**Là khuôn chuẩn cho:** khuôn trang bài dài/tiểu luận: thang chữ có ghi chú px, SCSS tách theo breakpoint, bố cục một cột 880px

[liên kết](https://github.com/brianmaierjr/long-haul) · `brianmaierjr/long-haul` · license: MIT (LICENSE: The MIT License, phần năm/tác giả để trống) · ★ 703 (2026-12-18) · đọc mã tại `0ac58f67`

**Vì sao hay:**

- \_sass/\_config.scss gom biến màu (bảng 'cool/warm/gray' kiểu Clrs, $primary-color: seagreen, $secondary-color: #233E5B) và màu ngữ nghĩa ($bad-color, $good-color, $info-color, $warning-color, $subtle-color).
- \_sass/partials/\_typography.scss ghi chú thang chữ bằng em kèm giá trị px: thân bài 1.25em line-height 1.7, h1 2em/1.25 (32px) rồi 2.5em/1.125 (40px) và 3em/1.05 (48px) ở màn lớn; tiêu đề lớn có line-height nhỏ hơn.
- Breakpoint tách thành ba tệp: \_sass/breakpoints/\_mobileup.scss, \_800up.scss, \_1200up.scss; \_800up.scss đặt body font-size 125% và .container max-width 880px, thêm nền nghiêng skewY(-2deg) sau .content.
- \_layouts/default.html chỉ 25 dòng: head, header, .content > .container, footer, scripts.

**Học được:**

- Thang chữ có chú thích 'x lần cỡ thân bài = n px' giúp giữ nhịp dọc.
- Chia SCSS theo breakpoint (mobile-up, 800up, 1200up) thay vì rải @media.
- Cột đọc hẹp 880px và cỡ chữ 125% từ 800px để bài dài dễ đọc.
- Màu ngữ nghĩa (bad/good/info/warning) đặt tên theo vai trò.

**Cách áp dụng:** Đọc \_sass/\_config.scss, \_sass/partials/\_typography.scss, \_sass/breakpoints/\_800up.scss, \_layouts/default.html. Bắt chước thang chữ và cấu trúc breakpoint cho blog tiểu luận.

**Tránh/giới hạn:** Phụ thuộc jQuery 1.11, Modernizr, responsive-nav cũ; LICENSE còn ghi '<year> <copyright holders>' chưa điền, nên xem như MIT chung và giữ nguyên thông báo. Không sao chép ảnh, nội dung mẫu.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `_sass/_config.scss`, `_sass/partials/_typography.scss`, `_sass/breakpoints/_800up.scss`, `_layouts/default.html`.

Nguồn ghim: [\_sass/\_config.scss](<https://github.com/brianmaierjr/long-haul/blob/0ac58f67d5942965bc2b27ee6d05ece9df2ce202/_sass/_config.scss>), [\_sass/partials/\_typography.scss](<https://github.com/brianmaierjr/long-haul/blob/0ac58f67d5942965bc2b27ee6d05ece9df2ce202/_sass/partials/_typography.scss>), [\_sass/breakpoints/\_800up.scss](<https://github.com/brianmaierjr/long-haul/blob/0ac58f67d5942965bc2b27ee6d05ece9df2ce202/_sass/breakpoints/_800up.scss>), [\_layouts/default.html](<https://github.com/brianmaierjr/long-haul/blob/0ac58f67d5942965bc2b27ee6d05ece9df2ce202/_layouts/default.html>).

## Astro Theme Typography (blog hai cột: nội dung cuộn, cột tiêu đề cố định) (7/10)

**Là khuôn chuẩn cho:** khuôn trang blog chữ hai cột trên desktop (3fr nội dung + 1fr tiêu đề/menu/chân trang) với cấu hình mặc định có thể ghi đè

[liên kết](https://github.com/moeyua/astro-theme-typography) · `moeyua/astro-theme-typography` · license: MIT (LICENSE: MIT License, Copyright 2023 Moeyua) · ★ 636 (2026-12-18) · đọc mã tại `162ca9ce`

**Vì sao hay:**

- src/layouts/LayoutDefault.astro: <body> giới hạn max-w-1200px min-w-390px, lg chuyển sang grid cols-[3fr\_1fr] rows-[1fr\_9rem]; header ở cột 2, main cuộn riêng (overflow-y-scroll scrollbar-hide) ở cột 1, footer cột 2.
- src/.config/default.ts là cấu hình mặc định (pageSize 5, socialLinks, navLinks Posts/Archive/Categories), người dùng chỉ ghi đè ở user.ts thay vì sửa file gốc.
- src/components/SiteSeo.astro dùng astro-seo, dựng link RSS/favicon và bộ meta twitter:card summary\_large\_image với ảnh đã tối ưu qua getImage.
- Thư mục src/pages có [...page].astro phân trang, archive, categories/[...category].astro và atom.xml.ts.

**Học được:**

- Bố cục sách: cột nội dung rộng cuộn độc lập, cột bên hẹp giữ tên site và menu.
- Tách default.ts (không sửa) khỏi user.ts (ghi đè) để nâng cấp theme dễ.
- Gói SEO vào một component dùng chung với giá trị mặc định lấy từ config.
- Lớp phủ chuyển trang bằng class transition-swup-\*.

**Cách áp dụng:** Đọc src/layouts/LayoutDefault.astro, src/.config/default.ts, src/components/SiteSeo.astro. Bắt chước lưới 3fr/1fr cho blog tập trung đọc.

**Tránh/giới hạn:** Dùng UnoCSS thuộc tính (attributify) nên cú pháp class khác Tailwind thường. Không sao chép bài mẫu, favicon, tên 'Typography'. License MIT.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `src/layouts/LayoutDefault.astro`, `src/.config/default.ts`, `src/components/SiteSeo.astro`.

Nguồn ghim: [src/layouts/LayoutDefault.astro](<https://github.com/moeyua/astro-theme-typography/blob/162ca9cee59f84cfba2a140c84f53364d14a1686/src/layouts/LayoutDefault.astro>), [src/.config/default.ts](<https://github.com/moeyua/astro-theme-typography/blob/162ca9cee59f84cfba2a140c84f53364d14a1686/src/.config/default.ts>), [src/components/SiteSeo.astro](<https://github.com/moeyua/astro-theme-typography/blob/162ca9cee59f84cfba2a140c84f53364d14a1686/src/components/SiteSeo.astro>).

## Gokarna (Hugo tối giản, CSS biến) (7/10)

**Là khuôn chuẩn cho:** khuôn trang cá nhân/blog tối giản: avatar, tiêu đề, biểu tượng mạng xã hội, danh sách bài gần đây, TOC cố định, sáng/tối bằng biến CSS

[liên kết](https://github.com/gokarna-theme/gokarna-hugo) · `gokarna-theme/gokarna-hugo` · license: GPL-3.0 · ★ 549 (2026-12-18) · đọc mã tại `582aa987`

**Vì sao hay:**

- assets/css/main.css khai báo hai biến độ rộng '--content-width: 1120px' và '--container-width: 810px', còn màu là biến RGB để pha alpha (rgba(var(--dark-primary-color), 0.95)).
- assets/css/dark.css chỉ ghi đè bộ biến '--dark-\*' (primary 34, 39, 46; secondary #2d333b) nên tổng 127 dòng so với 817 dòng main.css; màu nhấn lấy từ cấu hình qua --accent-color.
- layouts/index.html dựng home theo đúng thứ tự: avatar, h1, mô tả, 'gk-social-icons' (aria-label + rel noopener), nội dung giới thiệu, rồi danh sách bài theo tham số ShowPostsOnHomePage (popular/recent) và NumberPostsOnHomePage.
- Thư mục i18n có 8 ngôn ngữ; baseof.html chỉ 21 dòng, gọi head/header/footer partial và đặt theme trước khi vẽ bằng setThemeByUserPref().

**Học được:**

- Dùng biến màu dạng 'r, g, b' để dùng cả rgb() và rgba() từ một token.
- Chia CSS: main.css cho bố cục và dark.css chỉ đổi biến.
- Cho trang chủ chọn kiểu danh sách bài bằng tham số cấu hình, không hard-code.
- Mục mạng xã hội là danh sách ảnh svg kèm aria-label nêu tên dịch vụ.

**Cách áp dụng:** Đọc assets/css/main.css, dark.css và layouts/index.html; dùng cho trang giới thiệu cá nhân/ghi chú nhẹ không framework CSS.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font, văn bản thương hiệu hay nội dung bài mẫu; chỉ học khuôn bố cục/cấu trúc. License GPL-3.0 (copyleft): chỉ học cấu trúc, không chép mã vào dự án có license khác. Font Lato đi kèm là tài sản riêng.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `assets/css/main.css`, `assets/css/dark.css`, `layouts/index.html`, `layouts/_default/baseof.html`, `i18n/en.toml`.

Nguồn ghim: [assets/css/main.css](<https://github.com/gokarna-theme/gokarna-hugo/blob/582aa9873ecccf21648d8eec87e14bed000589ac/assets/css/main.css>), [assets/css/dark.css](<https://github.com/gokarna-theme/gokarna-hugo/blob/582aa9873ecccf21648d8eec87e14bed000589ac/assets/css/dark.css>), [layouts/index.html](<https://github.com/gokarna-theme/gokarna-hugo/blob/582aa9873ecccf21648d8eec87e14bed000589ac/layouts/index.html>), [layouts/\_default/baseof.html](<https://github.com/gokarna-theme/gokarna-hugo/blob/582aa9873ecccf21648d8eec87e14bed000589ac/layouts/_default/baseof.html>), [i18n/en.toml](<https://github.com/gokarna-theme/gokarna-hugo/blob/582aa9873ecccf21648d8eec87e14bed000589ac/i18n/en.toml>).

## Dante (blog + portfolio, serif và viền đứt) (7/10)

**Là khuôn chuẩn cho:** khuôn trang tác giả đơn: hero, dự án nổi bật, bài nổi bật, cặp chữ Newsreader + Inter, palette 4 token đổi được

[liên kết](https://github.com/JustGoodUI/dante-astro-theme) · `JustGoodUI/dante-astro-theme` · license: GPL-3.0 · ★ 526 (2026-12-18) · đọc mã tại `bb2e72b9`

**Vì sao hay:**

- global.css khai 4 token duy nhất (--text-main #171717, --bg-main #f2f1ec, --bg-muted #eae9e1, --border-main) và bản html.dark đảo màu; kèm hai palette Cyan/Green để bật bằng cách bỏ chú thích.
- Tiêu đề dùng font-serif (Newsreader) nghiêng, thân dùng Inter; liên kết trong .prose dùng 'decoration-dashed decoration-1 underline-offset-2' và đổi nét liền khi hover thay vì đổi màu.
- index.astro lọc 'isFeatured' cho dự án và bài, chỉ hiện section khi có phần tử, mỗi section kết bằng Button 'View All'; khoảng cách 'mb-16 sm:mb-24'.
- PostPreview.astro là một thẻ a toàn khối, nhãn 'Read Post' mờ dần hiện khi hover (group-hover:opacity-100), tiêu đề h2/h3 chọn bằng prop headingLevel; content.config.ts ràng seo.description 15-160 ký tự.

**Học được:**

- Chỉ 4 biến màu là đủ một hệ sáng/tối biên tập, màu nhấn nhờ độ tương phản và kiểu chữ.
- Cặp serif cho tiêu đề + sans cho thân tạo cảm giác tòa soạn.
- Prop headingLevel để giữ cấu trúc heading đúng ở từng trang.
- Ràng độ dài SEO title/description ngay trong schema nội dung.

**Cách áp dụng:** Đọc global.css, index.astro, PostPreview.astro; dùng cho tạp chí cá nhân, blog nhà văn/nhà báo.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font, văn bản thương hiệu hay nội dung bài mẫu; chỉ học khuôn bố cục/cấu trúc. GPL-3.0 (copyleft). Font @fontsource là bản của bên thứ ba, đọc license riêng. Ảnh hero/post-\*.jpg là nội dung mẫu.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `src/styles/global.css`, `src/pages/index.astro`, `src/components/PostPreview.astro`, `src/content.config.ts`.

Nguồn ghim: [src/styles/global.css](<https://github.com/JustGoodUI/dante-astro-theme/blob/bb2e72b9a256fc10b004ffb7b0bcd39be016ca95/src/styles/global.css>), [src/pages/index.astro](<https://github.com/JustGoodUI/dante-astro-theme/blob/bb2e72b9a256fc10b004ffb7b0bcd39be016ca95/src/pages/index.astro>), [src/components/PostPreview.astro](<https://github.com/JustGoodUI/dante-astro-theme/blob/bb2e72b9a256fc10b004ffb7b0bcd39be016ca95/src/components/PostPreview.astro>), [src/content.config.ts](<https://github.com/JustGoodUI/dante-astro-theme/blob/bb2e72b9a256fc10b004ffb7b0bcd39be016ca95/src/content.config.ts>).

## Frosti (blog Astro + daisyUI, cấu hình YAML) (7/10)

**Là khuôn chuẩn cho:** khuôn blog thẻ ngang ảnh bìa, chọn theme sáng/tối daisyUI và menu từ một file YAML

[liên kết](https://github.com/EveSunMaple/Frosti) · `EveSunMaple/Frosti` · license: MIT · ★ 493 (2026-12-18) · đọc mã tại `e8ebaa9a`

**Vì sao hay:**

- frosti.config.yaml gom site (light: winter, dark: dracula, code: github-dark, pageSize: 8) và menu có id/text/href/svg/subItems, nên đổi theme và điều hướng không đụng mã.
- PostCard.astro đảo thứ tự bằng flex: thân bài 'lg:order-1 order-2', ảnh 'lg:w-2/5 aspect-video lg:aspect-auto' (ảnh lên trên ở mobile, sang phải ở lg), lớp phủ hiện icon khi hover.
- BaseLayout.astro đặt data-theme='winter' và data-theme-type='light', rồi script kiểm tra theme lưu trong localStorage còn hợp lệ, nếu không thì xóa để tránh biến daisyUI mất.
- Cấu trúc trang: archives, categories, tags, search, friend, project, og/[...slug].png.ts, rss, robots; có ảnh OG sinh động theo bài.

**Học được:**

- Đưa theme/menu/phân trang vào một file cấu hình dễ đọc.
- Thẻ bài ngang đổi thứ tự ảnh/chữ bằng order theo breakpoint.
- Kiểm tra giá trị theme đã lưu trước khi áp dụng.
- Sinh ảnh OG bằng route .png.ts cho từng bài.

**Cách áp dụng:** Đọc frosti.config.yaml, PostCard.astro và BaseLayout.astro; dùng cho blog/tin tức cần chọn theme nhanh qua daisyUI.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font, văn bản thương hiệu hay nội dung bài mẫu; chỉ học khuôn bố cục/cấu trúc. Chuỗi trong cấu hình, mô tả viết tiếng Trung/Anh và email trong menu là nội dung cá nhân. Hiệu ứng 'btn-shine-effect' và gradient chữ nên dùng tiết chế.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `frosti.config.yaml`, `src/components/PostCard.astro`, `src/layouts/BaseLayout.astro`, `src/pages/index.astro`, `src/styles/tailwind.css`.

Nguồn ghim: [frosti.config.yaml](<https://github.com/EveSunMaple/Frosti/blob/e8ebaa9a1a04784686ca403e882a95e04f9b8bf6/frosti.config.yaml>), [src/components/PostCard.astro](<https://github.com/EveSunMaple/Frosti/blob/e8ebaa9a1a04784686ca403e882a95e04f9b8bf6/src/components/PostCard.astro>), [src/layouts/BaseLayout.astro](<https://github.com/EveSunMaple/Frosti/blob/e8ebaa9a1a04784686ca403e882a95e04f9b8bf6/src/layouts/BaseLayout.astro>), [src/pages/index.astro](<https://github.com/EveSunMaple/Frosti/blob/e8ebaa9a1a04784686ca403e882a95e04f9b8bf6/src/pages/index.astro>), [src/styles/tailwind.css](<https://github.com/EveSunMaple/Frosti/blob/e8ebaa9a1a04784686ca403e882a95e04f9b8bf6/src/styles/tailwind.css>).

## Bookworm Light (tạp chí Astro, theme.json) (7/10)

**Là khuôn chuẩn cho:** khuôn tạp chí/blog nhiều tác giả: ảnh lớn bài đầu + lưới 2 cột, tác giả, danh mục, thẻ, bài liên quan, tìm kiếm

[liên kết](https://github.com/themefisher/bookworm-light-astro) · `themefisher/bookworm-light-astro` · license: MIT · ★ 394 (2026-12-18) · đọc mã tại `b94f01ef`

**Vì sao hay:**

- theme.json gom màu (primary #01AD9F, body #fff, dark #152035, text #747577) và chữ (Mulish, base 16, scale 1.2); tw-theme.mjs đọc file này để sinh token Tailwind, kể cả nhánh darkmode.
- components/Posts.astro: bài đầu chiếm 'col-12' với ảnh 925x475, các bài sau 'col-12 sm:col-6' ảnh 445x230; ảnh dùng astro:assets Image, hover 'scale-[1.03] transition duration-300'.
- Cấu trúc trang: index, blog/[single], authors, categories, tags, search, contact, about, [regular]; lib/utils có readingTime, similarItems, taxonomyFilter, sortFunctions.
- Base.astro nhận title/meta\_title/description/image/noindex/canonical, thêm theme-color theo prefers-color-scheme và dùng ClientRouter; content.config.ts khai about với khối what\_i\_do.

**Học được:**

- Một file theme.json làm nguồn token cho cả Tailwind và font.
- Bài đầu lớn, bài sau nhỏ: đổi col-12 thành sm:col-6 theo chỉ số.
- Tách taxonomy (tác giả, danh mục, thẻ) thành trang và tiện ích lọc riêng.
- Props SEO đầy đủ gồm noindex và canonical ở layout gốc.

**Cách áp dụng:** Đọc theme.json, tw-theme.mjs, Posts.astro và Base.astro; dùng cho tạp chí điện tử nhiều tác giả.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font, văn bản thương hiệu hay nội dung bài mẫu; chỉ học khuôn bố cục/cấu trúc. Dùng cột kiểu Bootstrap (tw-bs-grid). Theme của Themefisher có điều khoản riêng trên trang bán, chỉ dựa vào LICENSE MIT trong repo. Chưa chạy được build.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/config/theme.json`, `src/tailwind-plugin/tw-theme.mjs`, `src/layouts/components/Posts.astro`, `src/layouts/Base.astro`, `src/content.config.ts`.

Nguồn ghim: [src/config/theme.json](<https://github.com/themefisher/bookworm-light-astro/blob/b94f01efcf2296568902975118305cd0da9cd80e/src/config/theme.json>), [src/tailwind-plugin/tw-theme.mjs](<https://github.com/themefisher/bookworm-light-astro/blob/b94f01efcf2296568902975118305cd0da9cd80e/src/tailwind-plugin/tw-theme.mjs>), [src/layouts/components/Posts.astro](<https://github.com/themefisher/bookworm-light-astro/blob/b94f01efcf2296568902975118305cd0da9cd80e/src/layouts/components/Posts.astro>), [src/layouts/Base.astro](<https://github.com/themefisher/bookworm-light-astro/blob/b94f01efcf2296568902975118305cd0da9cd80e/src/layouts/Base.astro>), [src/content.config.ts](<https://github.com/themefisher/bookworm-light-astro/blob/b94f01efcf2296568902975118305cd0da9cd80e/src/content.config.ts>).

## Ghost Dawn (chủ đề tạp chí Ghost, sáng/tối) (7/10)

**Là khuôn chuẩn cho:** khuôn chủ đề Ghost cho tạp chí: băng nổi bật dạng carousel, bìa giới thiệu, cấu hình tùy chỉnh trong package.json, dark mode

[liên kết](https://github.com/TryGhost/Dawn) · `TryGhost/Dawn` · license: MIT · ★ 303 (2026-12-18) · đọc mã tại `d5510dcb`

**Vì sao hay:**

- partials/featured-posts.hbs lấy 'featured:true' tối đa 15 bài, dựng carousel owl với ảnh srcset, 'sizes' theo breakpoint và liên kết phủ có aria-label bằng tiêu đề.
- assets/css/general/basics.css khai --navbar-height: 80px, --content-font-size: 1.7rem, --brand-color lấy từ --ghost-accent-color và hạ --header-spacing còn 30px dưới 767px.
- assets/css/misc/dark.css trong '@media (prefers-color-scheme: dark)' đảo bộ biến (--white-color #282c35, --primary-text-color #e2e2e2) với chọn lọc 'html:not(.theme-light):root' cho phép người dùng ép sáng.
- Có ba template bài tùy biến (custom-full-feature-image.hbs, custom-narrow-feature-image.hbs, custom-no-feature-image.hbs) và locales/ nhiều ngôn ngữ; AGENTS.md nêu pnpm, zip, giữ assets/built đồng bộ.

**Học được:**

- Dark mode bằng cách đảo biến CSS và tôn trọng class theme-light.
- Nhiều template bài (ảnh rộng/hẹp/không ảnh) chọn trong biên tập.
- Khối nổi bật dùng ảnh responsive đầy đủ và liên kết phủ có aria-label.
- Đồng bộ file build trong assets/built khi sửa nguồn.

**Cách áp dụng:** Đọc partials/featured-posts.hbs, assets/css/general/basics.css và assets/css/misc/dark.css; dùng cho chủ đề tạp chí chạy trên Ghost.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font, văn bản thương hiệu hay nội dung bài mẫu; chỉ học khuôn bố cục/cấu trúc. Chỉ hợp khi triển khai trên Ghost (Handlebars). Thư viện Owl Carousel và ảnh/ font đi kèm có license riêng. Tên thương hiệu Ghost/Dawn không dùng lại.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `partials/featured-posts.hbs`, `assets/css/general/basics.css`, `assets/css/misc/dark.css`, `AGENTS.md`, `assets/css/site/cover.css`.

Nguồn ghim: [partials/featured-posts.hbs](<https://github.com/TryGhost/Dawn/blob/d5510dcb44ee6cf83dd9b27af731c20063592eb8/partials/featured-posts.hbs>), [assets/css/general/basics.css](<https://github.com/TryGhost/Dawn/blob/d5510dcb44ee6cf83dd9b27af731c20063592eb8/assets/css/general/basics.css>), [assets/css/misc/dark.css](<https://github.com/TryGhost/Dawn/blob/d5510dcb44ee6cf83dd9b27af731c20063592eb8/assets/css/misc/dark.css>), [AGENTS.md](<https://github.com/TryGhost/Dawn/blob/d5510dcb44ee6cf83dd9b27af731c20063592eb8/AGENTS.md>), [assets/css/site/cover.css](<https://github.com/TryGhost/Dawn/blob/d5510dcb44ee6cf83dd9b27af731c20063592eb8/assets/css/site/cover.css>).

## Ghost Starter (CSS biến + thẻ bài srcset) (6/10)

**Là khuôn chuẩn cho:** khuôn chủ đề Ghost tối thiểu để dựng blog: biến CSS, thẻ bài dùng lại, ảnh avif/webp, infinite scroll

[liên kết](https://github.com/TryGhost/Starter) · `TryGhost/Starter` · license: MIT · ★ 495 (2026-12-18) · đọc mã tại `ed850c69`

**Vì sao hay:**

- assets/css/vars.css chỉ khai 6 màu, 3 họ chữ, 5 breakpoint (xsmall 480, small 740, medium 980, large 1280, xlarge 1680) và 3 kích thước (--height 4rem, --margin 2rem, --radius 0.5rem).
- partials/card.hbs là thẻ bài 'gh-card' dùng lại ở mọi danh sách: picture với nguồn avif, webp, rồi img; ảnh đầu danh sách không lazy ('^if @first'), alt rơi về tiêu đề, ngày bằng thẻ time datetime.
- assets/css được tách theo vùng (components/buttons, forms; ghost/: header, footer, members, pagination...), cùng js/infiniteScroll.js và menuOpen.js; có thư mục members/ (signin, signup, account).
- AGENTS.md liệt kê lệnh pnpm và ranh giới: không commit node\_modules, đồng bộ assets/built.

**Học được:**

- Khai breakpoint, kích thước ở :root và dùng lại, không rải số.
- Thẻ bài tách partial, ảnh đầu danh sách không lazy.
- Tách CSS theo vùng chức năng thay vì một file lớn.
- Dùng ảnh avif/webp với srcset 30-2000w.

**Cách áp dụng:** Đọc vars.css, partials/card.hbs và AGENTS.md; dùng làm khung khởi đầu khi cần chủ đề Ghost riêng thay vì Casper.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font, văn bản thương hiệu hay nội dung bài mẫu; chỉ học khuôn bố cục/cấu trúc. Chỉ là khung tối giản, không có bố cục độc đáo (xem Casper trong catalog cho bản đầy đủ). Chạy được cần Ghost, chưa kiểm.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `assets/css/vars.css`, `partials/card.hbs`, `AGENTS.md`, `assets/css/ghost/members.css`.

Nguồn ghim: [assets/css/vars.css](<https://github.com/TryGhost/Starter/blob/ed850c6910d4cfa59ce3d53b96a3cb885eab0769/assets/css/vars.css>), [partials/card.hbs](<https://github.com/TryGhost/Starter/blob/ed850c6910d4cfa59ce3d53b96a3cb885eab0769/partials/card.hbs>), [AGENTS.md](<https://github.com/TryGhost/Starter/blob/ed850c6910d4cfa59ce3d53b96a3cb885eab0769/AGENTS.md>), [assets/css/ghost/members.css](<https://github.com/TryGhost/Starter/blob/ed850c6910d4cfa59ce3d53b96a3cb885eab0769/assets/css/ghost/members.css>).

## Millennial (Jekyll, ô bài phủ ảnh 400px) (6/10)

**Là khuôn chuẩn cho:** khuôn trang chủ tạp chí/ấn phẩm Jekyll: mỗi bài là một ô ảnh lớn có tiêu đề phủ, menu và mạng xã hội cấu hình trong \_data

[liên kết](https://github.com/LeNPaul/Millennial) · `LeNPaul/Millennial` · license: MIT · ★ 483 (2026-12-18) · đọc mã tại `38541ba6`

**Vì sao hay:**

- \_layouts/home.html lặp include featured-post.html cho từng bài trong paginator và dựng nút phân trang từ chuỗi trong \_data/settings.yml (pagination.previous\_page: 'Older').
- \_includes/featured-post.html bọc cả ô trong một thẻ a, ảnh nền nhúng qua background-image từ post.image; \_sass/\_home.scss đặt '.featured-post' cao 400px, nền nhãn rgba(0, 0, 0, 0.7).
- \_data/settings.yml chứa menu 6 mục, social (icon + link) và cờ disqus nên đổi nội dung điều hướng không sửa layout.
- \_sass/\_default.scss thu hẹp container ở '@media (max-width: $container-width)' thành 95vw; SCSS chia theo vùng (\_header, \_footer, \_home, \_post).

**Học được:**

- Ô bài phủ ảnh toàn chiều rộng với nhãn tiêu đề mờ nền đen.
- Đưa menu/social/chuỗi giao diện vào \_data/settings.yml.
- Chia SCSS theo vùng trang.
- Dùng một biến $container-width cho cả bố cục và media query.

**Cách áp dụng:** Đọc \_layouts/home.html, \_includes/featured-post.html, \_sass/\_home.scss và \_data/settings.yml; dùng cho blog ảnh/ấn phẩm trên GitHub Pages.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font, văn bản thương hiệu hay nội dung bài mẫu; chỉ học khuôn bố cục/cấu trúc. Mã cũ (Jekyll 3, Google Analytics UA, Font Awesome cũ) cần cập nhật; ảnh nền chọn qua front matter nên cần quy ước kích thước. Chưa kiểm hiển thị.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `_layouts/home.html`, `_includes/featured-post.html`, `_sass/_home.scss`, `_data/settings.yml`, `_sass/_default.scss`.

Nguồn ghim: [\_layouts/home.html](<https://github.com/LeNPaul/Millennial/blob/38541ba61fedaf07ef1e43d08f7ac6b893077017/_layouts/home.html>), [\_includes/featured-post.html](<https://github.com/LeNPaul/Millennial/blob/38541ba61fedaf07ef1e43d08f7ac6b893077017/_includes/featured-post.html>), [\_sass/\_home.scss](<https://github.com/LeNPaul/Millennial/blob/38541ba61fedaf07ef1e43d08f7ac6b893077017/_sass/_home.scss>), [\_data/settings.yml](<https://github.com/LeNPaul/Millennial/blob/38541ba61fedaf07ef1e43d08f7ac6b893077017/_data/settings.yml>), [\_sass/\_default.scss](<https://github.com/LeNPaul/Millennial/blob/38541ba61fedaf07ef1e43d08f7ac6b893077017/_sass/_default.scss>).

## Hugo Ezhil (blog chữ, danh sách bài một dòng) (6/10)

**Là khuôn chuẩn cho:** khuôn blog chữ tối giản: giới thiệu, 'Recent posts' mỗi bài một dòng (ngày, tiêu đề, mô tả), phân trang

[liên kết](https://github.com/vividvilla/ezhil) · `vividvilla/ezhil` · license: MIT · ★ 446 (2026-12-18) · đọc mã tại `13e8e0d3`

**Vì sao hay:**

- layouts/home.html (khoảng 25 dòng) dựng trang chủ chỉ gồm nội dung giới thiệu và section 'recent-posts'; mỗi bài một dòng gồm ngày 'Jan 2, 2006', liên kết tiêu đề và mô tả hoặc phần tóm tắt cắt bằng plainify.
- Danh sách chỉ lấy loại trang trong site.Params.mainSections và bỏ bài có Params.hidden; post-list.html loại 'excludedTypes' mặc định slice 'page'.
- static/css có main.css, dark.css và normalize.css; main.css chỉ có một '@media (max-width: 767px)' nên bố cục đơn giản và dễ đọc.
- exampleSite/config.toml đặt pagerSize = 5, summaryLength = 20, highlight solarized-dark.

**Học được:**

- Danh sách bài một dòng (ngày, tiêu đề, mô tả) cho blog đọc nhanh.
- Lọc bài theo mainSections và cờ hidden, không hard-code.
- Tách dark.css riêng.
- Giữ một breakpoint duy nhất khi giao diện chỉ là chữ.

**Cách áp dụng:** Đọc layouts/home.html, post-list.html và static/css/main.css; dùng cho blog kỹ thuật, nhật ký.

**Tránh/giới hạn:** Không sao chép ảnh, logo, font, văn bản thương hiệu hay nội dung bài mẫu; chỉ học khuôn bố cục/cấu trúc. Giao diện rất mỏng: không có ảnh bìa, không thẻ bài; không dùng cho trang tin có hình. Feather icon là file riêng (feather.min.js).

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `layouts/home.html`, `layouts/_partials/post-list.html`, `static/css/main.css`, `exampleSite/config.toml`.

Nguồn ghim: [layouts/home.html](<https://github.com/vividvilla/ezhil/blob/13e8e0d3cffc8e12482c56db25b91e82e4925027/layouts/home.html>), [layouts/\_partials/post-list.html](<https://github.com/vividvilla/ezhil/blob/13e8e0d3cffc8e12482c56db25b91e82e4925027/layouts/_partials/post-list.html>), [static/css/main.css](<https://github.com/vividvilla/ezhil/blob/13e8e0d3cffc8e12482c56db25b91e82e4925027/static/css/main.css>), [exampleSite/config.toml](<https://github.com/vividvilla/ezhil/blob/13e8e0d3cffc8e12482c56db25b91e82e4925027/exampleSite/config.toml>).
