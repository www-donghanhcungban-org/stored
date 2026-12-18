<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Tin tức, blog, tạp chí, podcast (14 mẫu)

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
