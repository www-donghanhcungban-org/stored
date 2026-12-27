<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Tài liệu lập trình, dev tools, AI (17 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Docsify core theme (tài liệu từ Markdown, không build) (10/10)

**Là khuôn chuẩn cho:** khuôn trang tài liệu một file HTML với sidebar, navbar, cover page, token màu sinh từ một màu thương hiệu bằng color-mix và dark mode theo prefers-color-scheme

[liên kết](https://github.com/docsifyjs/docsify/tree/c424cd544220fe0764e4be8016a011a19a1bef0c/src/themes) · `docsifyjs/docsify` · license: MIT (LICENSE: Docsify Contributors) · ★ 31.628 (2026-12-18) · đọc mã tại `c424cd54`

Hồ sơ đầy đủ trong kho: [docsify](../16-docs-tools/README.md#ch-docsify).

**Vì sao hay:**

- src/themes/shared/\_vars.css sinh thang màu từ hai đầu vào: --theme-color (#0b85d7) và --color-text; --color-mono-1…9 và --theme-color-1…8 đều là color-mix(in srgb, …) với tỉ lệ 5/10/20/32/50%, nên đổi một biến là cả bảng màu đổi.
- Chữ theo thang modular: --modular-scale: 1.250, mỗi cấp --font-size-l/xl/xxl/xxxl nhân từ cấp dưới bằng calc(), --font-size-s có sàn max(13px, …); font hệ thống system-ui (không tải font).
- \_mq.css đặt breakpoint mobile 640px (cũng ghi --\_mobile-breakpoint để JS đọc) và @media (prefers-reduced-motion) đưa cả ba biến thời lượng --duration-slow/medium/fast về 0s.
- Dark mode là add-on riêng (addons/core-dark.css); docs/index.html nạp nó hai lần: một lần media=(prefers-color-scheme: dark), một lần disabled để bật tay, mỗi link có data-sheet.
- Thành phần chia file theo vùng: \_sidebar.css 317 dòng, \_navbar.css 127, \_coverpage.css 74, \_markdown.css 449, \_syntax.css 84; layout đẩy nội dung khi mở sidebar bằng body:has(.sidebar.show) thay vì JS inline.

**Học được:**

- Chỉ khai báo vài biến gốc rồi suy ra cả thang sắc độ bằng color-mix để theme đổi nhanh mà vẫn nhất quán.
- Đưa thời lượng animation thành biến và đặt về 0 trong prefers-reduced-motion.
- Tách dark mode thành stylesheet bổ sung nạp theo media query, cho phép bật tay bằng sheet disabled.
- Tách CSS tài liệu theo vai trò: vars, base, app, sidebar, navbar, cover, markdown, syntax, mq.

**Cách áp dụng:** Đọc src/themes/shared/\_vars.css, \_mq.css, \_app.css rồi docs/index.html. Bắt chước cách sinh thang màu và khung sidebar/content cho trang docs nhỏ không cần bước build.

**Tránh/giới hạn:** Không sao chép ảnh/logo trong docs/\_media, nội dung tài liệu docsify, mã quảng cáo Carbon/giá trị google-site-verification trong docs/index.html. Dùng cú pháp CSS mới (color-mix, :has, nesting) nên cần trình duyệt hiện đại. Chưa chạy thử trên trình duyệt.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/themes/shared/_vars.css`, `src/themes/shared/_mq.css`, `src/themes/shared/_app.css`, `docs/index.html`, `LICENSE`.

Nguồn ghim: [src/themes/shared/\_vars.css](<https://github.com/docsifyjs/docsify/blob/c424cd544220fe0764e4be8016a011a19a1bef0c/src/themes/shared/_vars.css>), [src/themes/shared/\_mq.css](<https://github.com/docsifyjs/docsify/blob/c424cd544220fe0764e4be8016a011a19a1bef0c/src/themes/shared/_mq.css>), [src/themes/shared/\_app.css](<https://github.com/docsifyjs/docsify/blob/c424cd544220fe0764e4be8016a011a19a1bef0c/src/themes/shared/_app.css>), [docs/index.html](<https://github.com/docsifyjs/docsify/blob/c424cd544220fe0764e4be8016a011a19a1bef0c/docs/index.html>).

## DevDocs (trình duyệt tài liệu API) (9/10)

**Là khuôn chuẩn cho:** khuôn trang tài liệu lập trình kiểu ứng dụng một trang: header cố định có ô tìm kiếm, sidebar cây tài liệu, vùng nội dung, chủ đề sáng/tối bằng biến CSS

[liên kết](https://github.com/freeCodeCamp/devdocs) · `freeCodeCamp/devdocs` · license: MPL-2.0 (LICENSE ở gốc kho; kèm file COPYRIGHT) · ★ 39.732 (2026-12-18) · đọc mã tại `55e9fce9`

Hồ sơ đầy đủ trong kho: [freecodecamp-devdocs](../16-docs-tools/README.md#anhkysuai-freecodecamp-devdocs).

**Vì sao hay:**

- assets/stylesheets/global/\_variables.scss gom token layout vào :root: --headerHeight 3rem, --sidebarWidth 20rem, --sidebarMediumWidth 16rem, --maxWidth 80rem, và thang z-index đặt tên (--contentZ 1 … --hoverZ 5) nên chồng lớp không dùng số tùy tiện.
- Chủ đề tách file: global/\_variables-light.scss khai báo html.\_theme-default với --documentBackground #f3f3f3, --contentBackground #fff, --linkColor #3377c0; \_variables-dark.scss khai báo html.\_theme-dark cùng tên biến, component chỉ dùng var(--...) nên đổi theme không sửa component.
- views/app.erb dựng khung bằng thẻ ngữ nghĩa và ARIA: header role=banner, form role=search, input type=search có aria-label=Search, nút icon đều có aria-label, nav role=navigation, main role=main.
- Mỗi vùng giao diện một file components/\_header.scss, \_sidebar.scss, \_content.scss, \_mobile.scss…; trang riêng từng tài liệu nằm trong pages/ (mỗi file một bộ tài liệu), mixin mobile chỉ một mốc max-width: 800px (global/\_mixins.scss).

**Học được:**

- Đặt toàn bộ kích thước khung (chiều cao header, độ rộng sidebar, z-index) thành biến tên nghĩa trong một file, mọi component tham chiếu biến.
- Làm theme bằng class trên html + cùng bộ tên biến cho từng theme thay vì nhân đôi selector.
- Dùng sprite SVG <symbol> inline (icon-search, icon-close…) và <use> thay vì font icon để giảm request.
- Với trang tra cứu dày đặc, ưu tiên ô tìm kiếm trong header và danh sách có phím tắt hơn menu nhiều tầng.

**Cách áp dụng:** Đọc assets/stylesheets/global/\_variables\*.scss rồi views/app.erb và components/\_app.scss, \_sidebar.scss. Bắt chước cấu trúc token + khung header/sidebar/content cho kho tài liệu, tra cứu API hoặc wiki nội bộ.

**Tránh/giới hạn:** Giấy phép MPL-2.0 (copyleft theo từng file): không chép file nguyên văn vào dự án đóng mà không đọc điều kiện; có thêm file COPYRIGHT. Không sao chép logo, tên DevDocs, icon bộ tài liệu của bên thứ ba trong pages/ và public/. Chỉ đọc cấu trúc SCSS/ERB, chưa chạy ứng dụng nên chưa kiểm hiệu năng tìm kiếm.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `assets/stylesheets/global/_variables.scss`, `assets/stylesheets/global/_variables-light.scss`, `assets/stylesheets/global/_variables-dark.scss`, `assets/stylesheets/global/_mixins.scss`, `assets/stylesheets/components/_app.scss`, `assets/stylesheets/components/_sidebar.scss`, `views/app.erb`.

Nguồn ghim: [assets/stylesheets/global/\_variables.scss](<https://github.com/freeCodeCamp/devdocs/blob/55e9fce9002af50793b0134545e21e28c93c1c64/assets/stylesheets/global/_variables.scss>), [assets/stylesheets/global/\_variables-light.scss](<https://github.com/freeCodeCamp/devdocs/blob/55e9fce9002af50793b0134545e21e28c93c1c64/assets/stylesheets/global/_variables-light.scss>), [assets/stylesheets/global/\_variables-dark.scss](<https://github.com/freeCodeCamp/devdocs/blob/55e9fce9002af50793b0134545e21e28c93c1c64/assets/stylesheets/global/_variables-dark.scss>), [assets/stylesheets/global/\_mixins.scss](<https://github.com/freeCodeCamp/devdocs/blob/55e9fce9002af50793b0134545e21e28c93c1c64/assets/stylesheets/global/_mixins.scss>).

## MkDocs theme mặc định (template Jinja + Bootstrap) (9/10)

**Là khuôn chuẩn cho:** khuôn template trang tài liệu tĩnh theo khối Jinja (block) với navbar Bootstrap, trước/sau, nút sửa trên repo, chọn chế độ sáng/tối

[liên kết](https://github.com/mkdocs/mkdocs/tree/2862536793b3c67d9d83c33e0dd6d50a791928f8/mkdocs/themes/mkdocs) · `mkdocs/mkdocs` · license: BSD-2-Clause (LICENSE: Tom Christie) · ★ 22.612 (2026-12-18) · đọc mã tại `28625367`

**Vì sao hay:**

- base.html chia trang thành block có tên (site\_meta, htmltitle, styles, libs, analytics, extrahead, site\_nav, search\_button, next\_prev, repo) nên theme con ghi đè từng phần mà không chép cả file.
- Metadata SEO có điều kiện: meta description chỉ ở trang chủ, <link rel=canonical> khi có canonical\_url, <title> dạng 'Trang - Tên site' trừ trang chủ.
- Truy cập: nút toggler có aria-controls/aria-expanded/aria-label, mục đang mở có aria-current="page", liên kết trước/sau dùng rel="prev"/"next" và trạng thái disabled khi hết.
- Dark mode qua thuộc tính html data-bs-theme; mkdocs\_theme.yml khai báo color\_mode: light, user\_color\_mode\_toggle: false, navigation\_depth: 2, và js/darkmode.js đổi luôn stylesheet highlight.js sáng/tối (hljs-light/hljs-dark).
- Cấu hình theme nằm trong mkdocs\_theme.yml (nav\_style, hljs\_style, phím tắt shortcuts: search 83, next 78, previous 80), người dùng đổi qua mkdocs.yml không sửa template.

**Học được:**

- Dựng layout bằng block có tên và dữ liệu cấu hình tách ra YAML để theme tái dùng được.
- Luôn thêm rel=prev/next, aria-current và canonical trong template điều hướng tài liệu.
- Dark mode bằng một thuộc tính trên <html> và đồng bộ cả stylesheet tô màu cú pháp.
- Chỉ giữ CSS riêng ngắn (base.css 366 dòng) trên nền framework có sẵn.

**Cách áp dụng:** Đọc mkdocs/themes/mkdocs/base.html, mkdocs\_theme.yml, js/darkmode.js, css/base.css. Bắt chước cấu trúc block + cấu hình YAML khi viết theme cho trình sinh tài liệu Jinja/Hugo/Jekyll.

**Tránh/giới hạn:** Không chép Bootstrap/FontAwesome đóng gói sẵn (có license riêng) hay logo MkDocs. Mẫu dùng Bootstrap nên giao diện khá mặc định; điều hướng sâu chỉ kiểm bằng đọc mã, chưa chạy. License BSD-2-Clause: giữ thông báo bản quyền.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `mkdocs/themes/mkdocs/base.html`, `mkdocs/themes/mkdocs/mkdocs_theme.yml`, `mkdocs/themes/mkdocs/js/darkmode.js`, `mkdocs/themes/mkdocs/css/base.css`, `LICENSE`.

Nguồn ghim: [mkdocs/themes/mkdocs/base.html](<https://github.com/mkdocs/mkdocs/blob/2862536793b3c67d9d83c33e0dd6d50a791928f8/mkdocs/themes/mkdocs/base.html>), [mkdocs/themes/mkdocs/mkdocs\_theme.yml](<https://github.com/mkdocs/mkdocs/blob/2862536793b3c67d9d83c33e0dd6d50a791928f8/mkdocs/themes/mkdocs/mkdocs_theme.yml>), [mkdocs/themes/mkdocs/js/darkmode.js](<https://github.com/mkdocs/mkdocs/blob/2862536793b3c67d9d83c33e0dd6d50a791928f8/mkdocs/themes/mkdocs/js/darkmode.js>), [mkdocs/themes/mkdocs/css/base.css](<https://github.com/mkdocs/mkdocs/blob/2862536793b3c67d9d83c33e0dd6d50a791928f8/mkdocs/themes/mkdocs/css/base.css>).

## Nextra docs theme (Next.js + Tailwind) (9/10)

**Là khuôn chuẩn cho:** khuôn trang tài liệu Next.js với sidebar thu gọn, mục lục dính, skip-nav, Tailwind có tiền tố

[liên kết](https://github.com/shuding/nextra/tree/d6e80e1dd627b781429a6ee989b15ebba688c8ea/packages/nextra-theme-docs) · `shuding/nextra` · license: MIT (LICENSE: Shu Ding) · ★ 13.953 (2026-12-18) · đọc mã tại `d6e80e1d`

**Vì sao hay:**

- style.css (68 dòng) import Tailwind với prefix(x) nên class của theme không đụng class người dùng; một biến --nextra-navbar-height: 64px dùng cho scroll-pt và cho cả chiều cao/top của sidebar.
- components/sidebar.tsx (512 dòng): <aside> sticky với h-[calc(100dvh-var(--nextra-navbar-height))], rộng w-64 khi mở và w-20 khi thu, ẩn dưới md (max-md:hidden), nút thu gọn có aria-expanded/aria-controls.
- layout.tsx kiểm props bằng zod (LayoutPropsSchema.safeParse) rồi ném lỗi rõ, đặt <SkipNavLink /> trước banner và MobileNav ở layout để trang không phải MDX cũng có.
- toc.tsx dùng x:sticky x:top-(--nextra-navbar-height) cho mục lục; style.css có utility nextra-focus (ring-2 + ring-offset) làm trạng thái focus thống nhất và .nextra-border có biến thể contrast-more.

**Học được:**

- Tiền tố Tailwind cho thư viện theme để tránh xung đột class.
- Một biến chiều cao navbar dùng cho sticky, scroll padding và chiều cao sidebar.
- Gom focus ring thành một utility dùng chung và thêm biến thể contrast-more.
- Validate cấu hình theme bằng schema ngay khi render.

**Cách áp dụng:** Đọc packages/nextra-theme-docs/src/style.css, layout.tsx, components/sidebar.tsx, toc.tsx. Bắt chước khi dựng site docs Next.js/Tailwind có sidebar thu gọn.

**Tránh/giới hạn:** Không sao chép nội dung/logo trong docs/ và examples/; theme phụ thuộc Next.js và Tailwind v4. Chưa chạy dựng site. License MIT: giữ thông báo bản quyền.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/nextra-theme-docs/src/style.css`, `packages/nextra-theme-docs/src/layout.tsx`, `packages/nextra-theme-docs/src/components/sidebar.tsx`, `packages/nextra-theme-docs/src/components/toc.tsx`.

Nguồn ghim: [packages/nextra-theme-docs/src/style.css](<https://github.com/shuding/nextra/blob/d6e80e1dd627b781429a6ee989b15ebba688c8ea/packages/nextra-theme-docs/src/style.css>), [packages/nextra-theme-docs/src/layout.tsx](<https://github.com/shuding/nextra/blob/d6e80e1dd627b781429a6ee989b15ebba688c8ea/packages/nextra-theme-docs/src/layout.tsx>), [packages/nextra-theme-docs/src/components/sidebar.tsx](<https://github.com/shuding/nextra/blob/d6e80e1dd627b781429a6ee989b15ebba688c8ea/packages/nextra-theme-docs/src/components/sidebar.tsx>), [packages/nextra-theme-docs/src/components/toc.tsx](<https://github.com/shuding/nextra/blob/d6e80e1dd627b781429a6ee989b15ebba688c8ea/packages/nextra-theme-docs/src/components/toc.tsx>).

## Starlight (bố cục và token trang tài liệu Astro) (9/10)

**Là khuôn chuẩn cho:** khuôn trang tài liệu hai cột sidebar + mục lục, bộ token --sl-\* có sáng/tối, skip link, ghi đè từng thành phần

[liên kết](https://github.com/withastro/starlight/tree/38ba094af1d8ce0568a3c4ebe75d30bb953e251b/packages/starlight) · `withastro/starlight` · license: MIT (LICENSE: Astro contributors) · ★ 9.757 (2026-12-18) · đọc mã tại `38ba094a`

Hồ sơ đầy đủ trong kho: [starlight](../16-docs-tools/README.md#ch-starlight).

**Vì sao hay:**

- style/props.css (193 dòng) bọc trong @layer starlight.base: thang xám hsl(224, …) 7 bậc (--sl-color-gray-1…6) cùng màu nhấn từ --sl-hue-\*, và khối [data-theme='light'] đảo thang xám nên component chỉ dùng --sl-color-text/--sl-color-bg.
- Kích thước khung là biến: --sl-nav-height 3.5rem (4rem từ 50em), --sl-sidebar-width 18.75rem, --sl-content-width 45rem, và z-index đặt tên (--sl-z-index-navbar: 10, --sl-z-index-skiplink: 20).
- components/Page.astro ghép trang từ thành phần nhỏ (SkipLink, Header, Sidebar, PageSidebar, MarkdownContent, Footer…), có nhánh hero cho trang chủ và nhánh PageTitle cho trang thường; chỉ hai mốc 50em và 72em.
- Truy cập: SkipLink.astro là liên kết ẩn clip hiện khi :focus tới #PAGE\_TITLE\_ID; scroll-padding-top = 1.5rem + chiều cao nav (+ TOC mobile) để neo tiêu đề không bị che.
- Dùng CSS cascade layers (layers.css, @layer starlight.base/core) nên CSS người dùng thắng mà không cần !important.

**Học được:**

- Đặt tên token theo vai trò (text, bg-nav, bg-sidebar, hairline) lẫn thang sắc, đảo thang khi đổi theme.
- Chia trang tài liệu thành thành phần ghi đè được; chọn biến thể hero hay tiêu đề trang bằng điều kiện dữ liệu frontmatter.
- Luôn có skip link và scroll-padding-top tính cả thanh điều hướng cố định.
- Dùng @layer để thứ tự ưu tiên CSS của thư viện và người dùng rõ ràng.

**Cách áp dụng:** Đọc packages/starlight/src/style/props.css, components/Page.astro, SkipLink.astro, layers.css. Bắt chước bộ token và bố cục hai cột khi dựng site docs Astro hoặc framework khác.

**Tránh/giới hạn:** Không sao chép logo/biểu tượng Astro, bản dịch trong translations/ hoặc nội dung docs; chỉ đọc mã, chưa chạy dựng site. Starlight là framework nên đừng chép trọn kiến trúc plugin cho site nhỏ.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/starlight/src/style/props.css`, `packages/starlight/src/components/Page.astro`, `packages/starlight/src/components/SkipLink.astro`, `packages/starlight/src/style/layers.css`.

Nguồn ghim: [packages/starlight/src/style/props.css](<https://github.com/withastro/starlight/blob/38ba094af1d8ce0568a3c4ebe75d30bb953e251b/packages/starlight/src/style/props.css>), [packages/starlight/src/components/Page.astro](<https://github.com/withastro/starlight/blob/38ba094af1d8ce0568a3c4ebe75d30bb953e251b/packages/starlight/src/components/Page.astro>), [packages/starlight/src/components/SkipLink.astro](<https://github.com/withastro/starlight/blob/38ba094af1d8ce0568a3c4ebe75d30bb953e251b/packages/starlight/src/components/SkipLink.astro>), [packages/starlight/src/style/layers.css](<https://github.com/withastro/starlight/blob/38ba094af1d8ce0568a3c4ebe75d30bb953e251b/packages/starlight/src/style/layers.css>).

## Hugo Book (theme docs 3 cột, CSS thuần) (9/10)

**Là khuôn chuẩn cho:** khuôn trang devdocs sách kỹ thuật ba cột (menu cây trái, nội dung giữa, mục lục phải) chỉ dùng CSS biến, không framework

[liên kết](https://github.com/alex-shpak/hugo-book) · `alex-shpak/hugo-book` · license: MIT (LICENSE, Copyright 2018 Alex Shpak) · ★ 4.118 (2026-12-18) · đọc mã tại `fb4c9f48`

**Vì sao hay:**

- layouts/baseof.html (109 dòng) dựng khung bằng ba khối cố định: aside.book-menu, main.book-page, aside.book-toc, mỗi aside có aria-label lấy từ i18n; bọc chung trong div.book-container.flex.
- assets/styles/variables.css chỉ 22 dòng nhưng đủ thước đo bố cục: --menu-width và --toc-width 16rem, --content-max-width 50rem, --layout-max-width 90rem, thang --space-4/8/16.
- assets/styles/themes.css (273 dòng) tách ba chế độ light, dark, auto bằng thuộc tính data-theme trên html; màu cảnh báo là sáu token --color-accent-\* (note, tip, important, warning, caution) đổi giá trị theo chế độ.
- assets/styles/book.css (458 dòng) có một điểm gãy duy nhất @media screen and (max-width: 56rem), được chú thích bằng phép tính từ chiều rộng menu + toc + nội dung tối thiểu, dưới ngưỡng đó menu thành ngăn kéo.
- layouts/\_partials/docs/menu.html ghép menu từ các điểm chèn inject/menu-before và menu-after nên người dùng thêm nội dung mà không sửa theme.

**Học được:**

- Đặt mọi thước bố cục (độ rộng cột, max-width) thành biến :root rồi để điểm gãy responsive suy ra từ chính các biến đó.
- Dùng data-theme với ba giá trị light/dark/auto và định nghĩa mỗi token một lần cho mỗi chế độ, thay vì lặp lớp.
- Mở các partial rỗng inject/\* làm điểm mở rộng thay cho fork theme.
- Tách menu thành menu-before, cây tệp, menu-after để vừa tự sinh từ cây thư mục vừa chèn liên kết tay.

**Cách áp dụng:** Đọc layouts/baseof.html rồi assets/styles/variables.css và themes.css trước. Bắt chước khung ba aside và bộ biến khi dựng trang tài liệu nội bộ hoặc hướng dẫn sản phẩm không muốn kéo Bootstrap.

**Tránh/giới hạn:** Không sao chép icon SVG trong assets/icons hay nội dung exampleSite. Giấy phép MIT, giữ dòng bản quyền Alex Shpak nếu sao chép mã. Chưa kiểm hành vi thật trên trình duyệt, chỉ đọc mã.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `layouts/baseof.html`, `assets/styles/variables.css`, `assets/styles/themes.css`, `assets/styles/book.css`, `layouts/_partials/docs/menu.html`.

Nguồn ghim: [layouts/baseof.html](<https://github.com/alex-shpak/hugo-book/blob/fb4c9f48c5a3b37005b9cca573347ff8dcef95de/layouts/baseof.html>), [assets/styles/variables.css](<https://github.com/alex-shpak/hugo-book/blob/fb4c9f48c5a3b37005b9cca573347ff8dcef95de/assets/styles/variables.css>), [assets/styles/themes.css](<https://github.com/alex-shpak/hugo-book/blob/fb4c9f48c5a3b37005b9cca573347ff8dcef95de/assets/styles/themes.css>), [assets/styles/book.css](<https://github.com/alex-shpak/hugo-book/blob/fb4c9f48c5a3b37005b9cca573347ff8dcef95de/assets/styles/book.css>), [layouts/\_partials/docs/menu.html](<https://github.com/alex-shpak/hugo-book/blob/fb4c9f48c5a3b37005b9cca573347ff8dcef95de/layouts/_partials/docs/menu.html>).

## Docsy (theme tài liệu mã nguồn mở của Google) (8/10)

**Là khuôn chuẩn cho:** khuôn trang devdocs đầy đủ: navbar, sidebar cây, mục lục scrollspy, blog, cộng đồng, chế độ sáng tối, xuất llms.txt

[liên kết](https://github.com/docsy/docsy/tree/78088fb56c7198eb13a24bc525025c9ff1b6e4be/theme) · `docsy/docsy` · license: Apache-2.0 (LICENSE); tài liệu có LICENSE-DOCS riêng · ★ 2.975 (2026-12-18) · đọc mã tại `78088fb5`

**Vì sao hay:**

- theme/layouts/docs/baseof.html gắn lưới Bootstrap col-12 col-md-3 col-xl-2 cho sidebar và col-md-9 col-xl-8 cho main, với data-bs-spy="scroll" data-bs-target=".td-toc" để mục lục sáng theo vị trí cuộn.
- theme/layouts/baseof.html (23 dòng) đặt skeleton gọn: header navbar, main role="main" class="td-main", footer, scripts; mọi thứ còn lại là partial (head, navbar, sidebar, toc, breadcrumb, pager, version-banner).
- theme/assets/scss/td/ chia 44 tệp .scss theo thành phần (\_sidebar-tree, \_nav, \_breadcrumb, \_alerts, \_code-dark, shortcodes/tabbed-pane...), biến thiết kế ở \_variables.scss như $td-navbar-min-height: 4rem.
- theme/layouts/\_partials/dark-mode-config.html gom cấu hình sáng/tối cũ và mới về một dict {enable, showMenu} rồi cảnh báo bản deprecated: mẫu nâng cấp tương thích ngược.
- Có bộ kiểm thử golden cho HTML đầu ra (tests/fixture-site/\*.test.mjs, goldens/) và AGENTS.md ở gốc, nên đổi giao diện có đường kiểm.

**Học được:**

- Giữ baseof ngắn, chia trang thành partial tên rõ nghĩa (navbar, sidebar, toc, breadcrumb) để người dùng ghi đè từng cái.
- Mục lục dùng scrollspy gắn thẳng thuộc tính data-bs-\* trên vùng main.
- Một biến SCSS cho mỗi hằng số bố cục và cho phép !default để dự án con ghi đè trong \_variables\_project.scss.
- Đo giao diện sinh ra bằng golden file thay vì mắt.

**Cách áp dụng:** Đọc theme/layouts/docs/baseof.html, theme/layouts/baseof.html rồi theme/assets/scss/td/\_variables.scss. Dùng khi dựng cổng tài liệu cho thư viện hoặc dự án nguồn mở nhiều phiên bản, nhiều ngôn ngữ.

**Tránh/giới hạn:** Mã theo Apache-2.0 (giữ NOTICE/ghi công); tài liệu docsy.dev theo LICENSE-DOCS riêng, không chép nội dung. Không dùng logo, ảnh trong docsy.dev/static. Chưa chạy được site để xem thực tế.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `theme/layouts/baseof.html`, `theme/layouts/docs/baseof.html`, `theme/assets/scss/td/_variables.scss`, `theme/layouts/_partials/dark-mode-config.html`, `theme/assets/scss/td/_sidebar-tree.scss`.

Nguồn ghim: [theme/layouts/baseof.html](<https://github.com/docsy/docsy/blob/78088fb56c7198eb13a24bc525025c9ff1b6e4be/theme/layouts/baseof.html>), [theme/layouts/docs/baseof.html](<https://github.com/docsy/docsy/blob/78088fb56c7198eb13a24bc525025c9ff1b6e4be/theme/layouts/docs/baseof.html>), [theme/assets/scss/td/\_variables.scss](<https://github.com/docsy/docsy/blob/78088fb56c7198eb13a24bc525025c9ff1b6e4be/theme/assets/scss/td/_variables.scss>), [theme/layouts/\_partials/dark-mode-config.html](<https://github.com/docsy/docsy/blob/78088fb56c7198eb13a24bc525025c9ff1b6e4be/theme/layouts/_partials/dark-mode-config.html>), [theme/assets/scss/td/\_sidebar-tree.scss](<https://github.com/docsy/docsy/blob/78088fb56c7198eb13a24bc525025c9ff1b6e4be/theme/assets/scss/td/_sidebar-tree.scss>).

## docmd (bộ giao diện docs EJS với palette đổi được) (8/10)

**Là khuôn chuẩn cho:** khuôn trang devdocs tĩnh sinh từ Markdown với token màu phẳng, sáu palette nhấn và tải CSS theo nhu cầu

[liên kết](https://github.com/docmd-io/docmd/tree/1173d104b1bdc8cee43c4f905b868208dd9edd95/packages/ui) · `docmd-io/docmd` · license: MIT (LICENSE, Copyright 2025-present docmd.io) · ★ 2.593 (2026-12-18) · đọc mã tại `1173d104`

**Vì sao hay:**

- packages/ui/assets/css/docmd-main.css (7518 dòng) mở đầu bằng khối :root token phẳng: --bg-color, --surface-subtle, --text-muted, --accent-color/--accent-soft, bốn màu callout, cỡ chữ --font-size-base 0.96875rem và --line-height-relaxed 1.74.
- packages/ui/assets/css/docmd-palettes.css (165 dòng) đổi toàn bộ nhấn bằng :root[data-palette="indigo|emerald|amber|rose|violet|slate"] cộng biến thể [data-theme="dark"], mỗi cặp chỉ ghi đè 7 biến accent.
- packages/ui/templates/layout.ejs (965 dòng) khai báo <meta name="color-scheme" content="light dark"> và chỉ nạp docmd-containers.css, docmd-blog.css, docmd-extras.css khi HTML trang thật sự chứa các lớp đó (biến \_needsContainersCss, \_needsBlogCss).
- layout.ejs có liên kết skip-link tới nội dung chính và navigation.ejs đặt aria-label cho nav bên: truy cập được từ khung.

**Học được:**

- Tách token thành lớp nền, lớp bề mặt, lớp chữ, lớp nhấn; palette chỉ ghi đè lớp nhấn nên thêm màu mới rất rẻ.
- Nạp CSS tuỳ chọn theo nội dung trang bằng regex trên HTML đã dựng.
- Cho cả sáng và tối một biến thể palette tách rời, nhấn ở chế độ tối sáng hơn (ví dụ indigo #4f46e5 sang #818cf8).

**Cách áp dụng:** Đọc docmd-palettes.css trước rồi khối :root đầu docmd-main.css và layout.ejs. Bắt chước cơ chế palette khi cần tuỳ biến thương hiệu cho nhiều dự án tài liệu.

**Tránh/giới hạn:** Tệp CSS chính 7518 dòng, đừng chép nguyên; header yêu cầu giữ dòng [docmd-source]. Font IBM Plex tải từ Google Fonts, kiểm điều kiện riêng. Chưa chạy trình dựng nên chưa thấy hình thực.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/ui/assets/css/docmd-main.css`, `packages/ui/assets/css/docmd-palettes.css`, `packages/ui/templates/layout.ejs`, `packages/ui/templates/navigation.ejs`.

Nguồn ghim: [packages/ui/assets/css/docmd-main.css](<https://github.com/docmd-io/docmd/blob/1173d104b1bdc8cee43c4f905b868208dd9edd95/packages/ui/assets/css/docmd-main.css>), [packages/ui/assets/css/docmd-palettes.css](<https://github.com/docmd-io/docmd/blob/1173d104b1bdc8cee43c4f905b868208dd9edd95/packages/ui/assets/css/docmd-palettes.css>), [packages/ui/templates/layout.ejs](<https://github.com/docmd-io/docmd/blob/1173d104b1bdc8cee43c4f905b868208dd9edd95/packages/ui/templates/layout.ejs>), [packages/ui/templates/navigation.ejs](<https://github.com/docmd-io/docmd/blob/1173d104b1bdc8cee43c4f905b868208dd9edd95/packages/ui/templates/navigation.ejs>).

## RapiDoc Portal (cổng tài liệu API trên Astro Starlight) (8/10)

**Là khuôn chuẩn cho:** khuôn trang devdocs cho cổng tài liệu API: header dính, sidebar popover trên mobile, theme sáng tối do cấu hình, hero tách đôi hoặc xếp chồng

[liên kết](https://github.com/rapi-doc/RapiDoc/tree/7c4fedf627626fad6bf825f96b6d03918c6fade1/packages/rapidoc-portal) · `rapi-doc/RapiDoc` · license: MIT (LICENSE.txt, Copyright 2022 Mrinmoy Majumdar) · ★ 1.926 (2026-12-18) · đọc mã tại `7c4fedf6`

**Vì sao hay:**

- packages/rapidoc-portal/src/components/PortalLayout.astro mô tả khung bằng sơ đồ trong chú thích (header dính, [sidebar | content], footer) và dùng grid-template-columns: var(--portal-sidebar-width) minmax(0, 1fr) từ 50rem; dưới đó sidebar là popover mở bằng nút menu.
- src/components/theme-script.js sinh script chèn trước khi vẽ: đọc localStorage 'starlight-theme', nếu không có thì theo cấu hình theme.mode hoặc prefers-color-scheme, nên không nhấp nháy.
- src/styles/portal-theme.css (582 dòng) khai token --portal-bg/--portal-heading/--portal-muted bằng oklch (ví dụ oklch(0.97 0.005 272.84) cho tiêu đề tối) và để màu chủ đạo là chỗ giữ chỗ \_\_PORTAL\_PRIMARY\_COLOR\_\_ do build thay.
- src/components/PortalHero.astro (13 dòng) bọc Hero mặc định của Starlight và chỉ thêm data-layout={layout} (split hoặc stacked) lấy từ frontmatter.

**Học được:**

- Ghi đè Starlight bằng component bọc mỏng và thuộc tính data-\*, tránh fork theme.
- Màu thương hiệu là một placeholder thay lúc build, còn lại dùng color-mix và oklch cùng sắc độ.
- Sidebar mobile là phần tử popover native thay vì JS mở ngăn kéo.
- Chặn nhấp nháy theme bằng script nội tuyến sinh từ cấu hình.

**Cách áp dụng:** Đọc PortalLayout.astro, theme-script.js rồi portal-theme.css. Dùng khi dựng cổng tài liệu API hay site docs trên Astro Starlight cần theme tuỳ biến.

**Tránh/giới hạn:** Repo lớn gồm CLI, mock, PDF; chỉ học packages/rapidoc-portal. Không dùng logo.png, brand/, Trademark.astro hay ảnh trong sites/. Phụ thuộc kiểu ảo virtual:rapidoc-portal nên không chạy tách riêng.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/rapidoc-portal/src/components/PortalLayout.astro`, `packages/rapidoc-portal/src/components/theme-script.js`, `packages/rapidoc-portal/src/components/PortalHero.astro`, `packages/rapidoc-portal/src/styles/portal-theme.css`.

Nguồn ghim: [packages/rapidoc-portal/src/components/PortalLayout.astro](<https://github.com/rapi-doc/RapiDoc/blob/7c4fedf627626fad6bf825f96b6d03918c6fade1/packages/rapidoc-portal/src/components/PortalLayout.astro>), [packages/rapidoc-portal/src/components/theme-script.js](<https://github.com/rapi-doc/RapiDoc/blob/7c4fedf627626fad6bf825f96b6d03918c6fade1/packages/rapidoc-portal/src/components/theme-script.js>), [packages/rapidoc-portal/src/components/PortalHero.astro](<https://github.com/rapi-doc/RapiDoc/blob/7c4fedf627626fad6bf825f96b6d03918c6fade1/packages/rapidoc-portal/src/components/PortalHero.astro>), [packages/rapidoc-portal/src/styles/portal-theme.css](<https://github.com/rapi-doc/RapiDoc/blob/7c4fedf627626fad6bf825f96b6d03918c6fade1/packages/rapidoc-portal/src/styles/portal-theme.css>).

## Lotus Docs (docs Hugo kèm trang chủ điều khiển bằng dữ liệu) (8/10)

**Là khuôn chuẩn cho:** khuôn trang chủ và tài liệu cho sản phẩm dev: các khối landing bật tắt bằng data/landing.yaml, sidebar và mục lục cuộn, bảng màu HSL

[liên kết](https://github.com/colinwilson/lotusdocs) · `colinwilson/lotusdocs` · license: MIT (LICENSE, Copyright 2025 Colin Wilson) · ★ 700 (2026-12-18) · đọc mã tại `3d1639d1`

**Vì sao hay:**

- data/landing.yaml xếp các khối trang chủ theo weight (hero, feature grid, image text, image compare), mỗi khối có enable, template và tham số như badge, ctaButton, image.boxShadow; layouts/partials/landing/hero.html đọc dữ liệu này.
- layouts/partials/landing/hero.html chèn ảnh nền khác nhau cho desktop (@media (min-width: 768px)) và mobile qua resources.Get, nên không tải ảnh nặng trên điện thoại.
- assets/docs/scss/\_variables.scss khai thang màu HSL 50-900 cho blue, green, red, yellow, cyan, ví dụ --blue-500-hsl: 226, 66%, 51%; các tệp custom/colors/\_blue.scss... chọn màu chủ đạo.
- layouts/docs/baseof.html (104 dòng) dùng docs-toc col-xl-3 cho mục lục, một dropdown toc-mobile cho màn nhỏ và nút Back to top có aria-label.

**Học được:**

- Trang chủ là danh sách khối dữ liệu có weight, không phải HTML viết tay.
- Thang màu HSL theo bậc 50-900 cho từng gam, đổi chủ đạo bằng một tệp SCSS nhỏ.
- Mục lục có hai dạng: cột phải từ xl và dropdown trên mobile.
- Ảnh hero đổi theo breakpoint bằng style chèn từ template.

**Cách áp dụng:** Đọc data/landing.yaml, layouts/partials/landing/hero.html rồi layouts/docs/baseof.html. Dùng khi cần trang chủ tài liệu có hero, lưới tính năng, CTA mà do người không code chỉnh được.

**Tránh/giới hạn:** Không chép ảnh trong assets/images (logo, screenshot, gradient) hay chữ nội dung. Breakpoint theo Bootstrap 5; có nhiều lồng div sâu trong baseof. Chưa chạy site.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `data/landing.yaml`, `layouts/partials/landing/hero.html`, `assets/docs/scss/_variables.scss`, `layouts/docs/baseof.html`, `assets/docs/scss/custom/structure/_sidebar.scss`.

Nguồn ghim: [data/landing.yaml](<https://github.com/colinwilson/lotusdocs/blob/3d1639d13e4a4dd26e1311e9de90ad541b1048a4/data/landing.yaml>), [layouts/partials/landing/hero.html](<https://github.com/colinwilson/lotusdocs/blob/3d1639d13e4a4dd26e1311e9de90ad541b1048a4/layouts/partials/landing/hero.html>), [assets/docs/scss/\_variables.scss](<https://github.com/colinwilson/lotusdocs/blob/3d1639d13e4a4dd26e1311e9de90ad541b1048a4/assets/docs/scss/_variables.scss>), [layouts/docs/baseof.html](<https://github.com/colinwilson/lotusdocs/blob/3d1639d13e4a4dd26e1311e9de90ad541b1048a4/layouts/docs/baseof.html>), [assets/docs/scss/custom/structure/\_sidebar.scss](<https://github.com/colinwilson/lotusdocs/blob/3d1639d13e4a4dd26e1311e9de90ad541b1048a4/assets/docs/scss/custom/structure/_sidebar.scss>).

## styled-components website (Next.js, token oklch, không nháy theme) (8/10)

**Là khuôn chuẩn cho:** khuôn site tài liệu thư viện dev trên Next.js App Router: metadata/OG, theme sáng tối bằng oklch, kiềm chế chuyển động

[liên kết](https://github.com/styled-components/styled-components-website) · `styled-components/styled-components-website` · license: MIT (LICENSE, Copyright 2017-present Glen Maddern, Maximilian Stoiber) · ★ 618 (2026-12-18) · đọc mã tại `d388f14a`

**Vì sao hay:**

- app/layout.tsx đặt metadata đầy đủ: title.template '%s | styled-components', metadataBase, openGraph, twitter card, và viewport.themeColor '#654DB6' kèm chú thích vì sao màu thương hiệu phải là hex ở chỗ này.
- Chống nháy theme bằng hai lớp: script nội tuyến đọc localStorage rồi gắn class light/dark lên html, cộng app/theme-base.css (28 dòng) đặt nền oklch(0.99 0 0) / oklch(0.13 0.01 270) trước khi JS chạy.
- utils/theme.ts (273 dòng) định nghĩa lightTheme/darkTheme bằng createTheme: token color.bg/surface/text/accent theo oklch, bảng 20 màu cho tô mã được chọn tối ưu cho mù màu (chú thích ΔE).
- components/GlobalStyles.tsx (417 dòng) có @media (prefers-reduced-motion: reduce) tắt animation về 0.01ms và @media (prefers-contrast: more).
- app/sitemap.ts, app/robots.ts, opengraph-image.tsx từng trang blog và docs/compatibility: SEO làm bằng mã.

**Học được:**

- Đặt màu nền và chữ tĩnh trong CSS để trang đúng màu trước khi hydrate.
- Dùng oklch cho token và tạo biến alpha bằng hàm nhỏ (withAlpha), giữ cùng sắc độ cho sáng/tối.
- Tôn trọng prefers-reduced-motion và prefers-contrast ở mức toàn cục.
- Ảnh OG sinh bằng opengraph-image.tsx cho từng trang.

**Cách áp dụng:** Đọc app/layout.tsx, app/theme-base.css, utils/theme.ts rồi components/GlobalStyles.tsx. Dùng cho site tài liệu hoặc landing của thư viện dùng Next.js.

**Tránh/giới hạn:** Không chép logo atom, LogoConcepts, ảnh company logos hay nội dung blog (nhãn hiệu styled-components). Mã gắn chặt styled-components v7 và Google Analytics/verification id riêng của họ, đừng giữ lại.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `app/layout.tsx`, `app/theme-base.css`, `utils/theme.ts`, `components/GlobalStyles.tsx`, `components/DocsLayout.tsx`.

Nguồn ghim: [app/layout.tsx](<https://github.com/styled-components/styled-components-website/blob/d388f14aaf73389b1bb7fed0cdc671ad6bce1c76/app/layout.tsx>), [app/theme-base.css](<https://github.com/styled-components/styled-components-website/blob/d388f14aaf73389b1bb7fed0cdc671ad6bce1c76/app/theme-base.css>), [utils/theme.ts](<https://github.com/styled-components/styled-components-website/blob/d388f14aaf73389b1bb7fed0cdc671ad6bce1c76/utils/theme.ts>), [components/GlobalStyles.tsx](<https://github.com/styled-components/styled-components-website/blob/d388f14aaf73389b1bb7fed0cdc671ad6bce1c76/components/GlobalStyles.tsx>), [components/DocsLayout.tsx](<https://github.com/styled-components/styled-components-website/blob/d388f14aaf73389b1bb7fed0cdc671ad6bce1c76/components/DocsLayout.tsx>).

## Hugo Geekdoc (theme docs chú trọng truy cập, SCSS biến !default) (8/10)

**Là khuôn chuẩn cho:** khuôn trang devdocs có skip-link, menu mobile bằng checkbox kèm inert/aria, và thang khoảng cách/chữ đặt tên theo px

[liên kết](https://github.com/thegeeklab/hugo-geekdoc) · `thegeeklab/hugo-geekdoc` · license: MIT (LICENSE, Copyright 2022 Robert Kaussow) · ★ 546 (2026-12-18) · đọc mã tại `f3b3d2cf`

**Vì sao hay:**

- layouts/\_default/baseof.html có liên kết 'Skip to main content' (id gdoc-to-main) trước nội dung, itemtype schema.org/WebPage ở body, cột menu aside.gdoc-nav và vùng .gdoc-page.
- src/js/accessibility.js bật/tắt thuộc tính inert và aria-hidden cho menu và nội dung theo trạng thái checkbox #menu-control và matchMedia("(min-width: 41rem)"); nút role="button" cập nhật aria-pressed.
- src/sass/\_defaults.scss khai thang theo tên số: $padding-2…$padding-96, $font-size-12…$font-size-128, $container-max-width: 82rem, tất cả !default; $sm-breakpoint được tính từ menu-width + body-min-width + 3rem.
- Có tệp riêng cho dark (\_chroma\_dark.scss, \_color\_mode.scss), in (\_print.scss) và mobile (\_mobile.scss, 124 dòng).

**Học được:**

- Menu mobile không JS bằng checkbox nhưng bổ sung inert/aria-hidden bằng JS nhỏ để bàn phím và trình đọc màn hình không lạc.
- Tên token theo giá trị thật (padding-16, font-size-24) dễ đọc hơn tên ngữ nghĩa cho theme docs.
- Tính breakpoint từ các chiều rộng thành phần thay vì số tuỳ ý.
- Tách stylesheet in ấn và mobile.

**Cách áp dụng:** Đọc layouts/\_default/baseof.html, src/js/accessibility.js, src/sass/\_defaults.scss. Bắt chước phần truy cập menu khi tự dựng điều hướng ngăn kéo cho tài liệu.

**Tránh/giới hạn:** Font Liberation trong repo có giấy phép riêng, không bao gồm trong MIT của mã: không chép. Ảnh/brand trong static không dùng. Chưa chạy trên trình duyệt.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `layouts/_default/baseof.html`, `src/js/accessibility.js`, `src/sass/_defaults.scss`, `src/sass/_mobile.scss`.

Nguồn ghim: [layouts/\_default/baseof.html](<https://github.com/thegeeklab/hugo-geekdoc/blob/f3b3d2cfcb08d555e8210d15973d9c408717f4c5/layouts/_default/baseof.html>), [src/js/accessibility.js](<https://github.com/thegeeklab/hugo-geekdoc/blob/f3b3d2cfcb08d555e8210d15973d9c408717f4c5/src/js/accessibility.js>), [src/sass/\_defaults.scss](<https://github.com/thegeeklab/hugo-geekdoc/blob/f3b3d2cfcb08d555e8210d15973d9c408717f4c5/src/sass/_defaults.scss>), [src/sass/\_mobile.scss](<https://github.com/thegeeklab/hugo-geekdoc/blob/f3b3d2cfcb08d555e8210d15973d9c408717f4c5/src/sass/_mobile.scss>).

## Azure API Management developer portal (danh mục API, console thử gọi) (7/10)

**Là khuôn chuẩn cho:** khuôn trang cổng dev cho API: danh sách API dạng thẻ có tìm kiếm và nhóm theo tag, chi tiết thao tác, console thử gọi

[liên kết](https://github.com/Azure/api-management-developer-portal) · `Azure/api-management-developer-portal` · license: MIT (LICENSE, Copyright Microsoft Corporation) · ★ 546 (2026-12-18) · đọc mã tại `c2ef2bdf`

**Vì sao hay:**

- src/components/apis/list-of-apis/ko/runtime/api-list-tiles.html: ô tìm kiếm type="search" có aria-label="Search APIs", công tắc 'Group by tag', nhóm thu gọn được bằng button, mỗi API là a > div.card.item-tile gồm h3 tên + phiên bản và mô tả cắt ở 250 ký tự.
- Cả tải, rỗng và có dữ liệu đều có nhánh: spinner khi working, 'No APIs found' khi apiGroups rỗng.
- src/components/operations/operation-details/ko/runtime/operation-console.html (611 dòng): breadcrumb ol.breadcrumb tên API > phiên bản > thao tác, nút đóng aria-label="Close console", ô chọn host, form header/tham số/body.
- src/themes/website/styles/variables.scss khai sáu breakpoint ($breakpoint-sm 576px … $breakpoint-xl 1200px) và layouts.scss lặp max-width container 540/720/960px theo kiểu Bootstrap; styles.scss nhập khoảng 30 mô-đun theo thành phần.

**Học được:**

- Trang danh mục API: tìm kiếm + nhóm theo tag + thẻ có phiên bản, trạng thái tải/rỗng rõ ràng.
- Console thử gọi đặt trong panel tối riêng, có breadcrumb và nút đóng có nhãn.
- Chia SCSS theo thành phần (panels, pills, badges, operations, gql) rồi nhập qua một tệp.

**Cách áp dụng:** Đọc api-list-tiles.html, operation-console.html và themes/website/styles/styles.scss. Dùng khi thiết kế cổng tài liệu API có danh mục và chỗ thử gọi.

**Tránh/giới hạn:** Mã dùng Knockout và công cụ Paperbits, khó dùng lại nguyên khối; chỉ học bố cục và trạng thái. Không dùng tên/nhãn hiệu Microsoft hay Azure, font OpenSans và ảnh trong themes/designer. Phần React trong operation-console chưa đọc.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `src/components/apis/list-of-apis/ko/runtime/api-list-tiles.html`, `src/components/operations/operation-details/ko/runtime/operation-console.html`, `src/themes/website/styles/styles.scss`, `src/themes/website/styles/variables.scss`, `src/themes/website/styles/layouts.scss`.

Nguồn ghim: [src/components/apis/list-of-apis/ko/runtime/api-list-tiles.html](<https://github.com/Azure/api-management-developer-portal/blob/c2ef2bdf1c3a9c4a70735e82802e2b256f68fa6a/src/components/apis/list-of-apis/ko/runtime/api-list-tiles.html>), [src/components/operations/operation-details/ko/runtime/operation-console.html](<https://github.com/Azure/api-management-developer-portal/blob/c2ef2bdf1c3a9c4a70735e82802e2b256f68fa6a/src/components/operations/operation-details/ko/runtime/operation-console.html>), [src/themes/website/styles/styles.scss](<https://github.com/Azure/api-management-developer-portal/blob/c2ef2bdf1c3a9c4a70735e82802e2b256f68fa6a/src/themes/website/styles/styles.scss>), [src/themes/website/styles/variables.scss](<https://github.com/Azure/api-management-developer-portal/blob/c2ef2bdf1c3a9c4a70735e82802e2b256f68fa6a/src/themes/website/styles/variables.scss>), [src/themes/website/styles/layouts.scss](<https://github.com/Azure/api-management-developer-portal/blob/c2ef2bdf1c3a9c4a70735e82802e2b256f68fa6a/src/themes/website/styles/layouts.scss>).

## Aria Docs (site docs Next.js + MDX + OpenAPI, token zinc) (7/10)

**Là khuôn chuẩn cho:** khuôn site docs Next.js kiểu shadcn: sidebar 18rem, nội dung MDX theo \_meta.json, llms.txt, theme zinc sáng tối

[liên kết](https://github.com/nisabmohd/aria-docs/tree/1c42316346faf412329ddc3139e174ab4d543b61/apps/web) · `nisabmohd/aria-docs` · license: MIT (LICENSE.txt, Copyright 2025 Mohd. Nisab) · ★ 414 (2026-12-18) · đọc mã tại `1c423163`

**Vì sao hay:**

- apps/web/app/site.css (68 dòng) khai token kiểu shadcn --background, --foreground, --muted-foreground, --border, --radius: 0.625rem cho :root và .dark, thêm --aria-accent bằng oklch(0.55 0.16 258) và bản tối oklch(0.78 0.11 258).
- apps/web/app/(docs)/layout.tsx (13 dòng) chỉ có lưới lg:grid-cols-[18rem\_minmax(0,1fr)] với DocsSidebar và vùng nội dung min-w-0.
- apps/web/components/docs-sidebar.tsx: sidebar dính ở desktop, mobile là thanh trên có tìm kiếm và Sheet ngăn kéo; chân sidebar có liên kết GitHub có aria-label và nút đổi theme.
- Cấu trúc nội dung là cây contents/docs/\*.mdx với \_meta.json ({slug,title}) quyết định thứ tự; app/llms.txt/route.ts khai dynamic = 'force-static' xuất chỉ mục cho agent.

**Học được:**

- Thang token shadcn (background/card/muted/border/ring) làm nền, một biến nhấn riêng bằng oklch cho điểm nhấn.
- Khung docs = một dòng grid + sidebar component riêng; mobile dùng Sheet.
- Thứ tự menu đặt trong \_meta.json cạnh nội dung chứ không trong code.
- Xuất llms.txt tĩnh lúc build.

**Cách áp dụng:** Đọc app/site.css, app/(docs)/layout.tsx, components/docs-sidebar.tsx rồi contents/docs/\_meta.json. Dùng khi dựng site docs Next.js có MDX và muốn khung gọn.

**Tránh/giới hạn:** Logo, icon.svg và tên Aria Docs thuộc dự án, không chép. Phần lớn logic nằm ở gói @ariadocs/\* ngoài apps/web nên chỉ học lớp giao diện của app. Font Space Grotesk/IBM Plex Mono tải qua next/font, kiểm giấy phép font riêng.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `apps/web/app/site.css`, `apps/web/app/(docs)/layout.tsx`, `apps/web/components/docs-sidebar.tsx`, `apps/web/contents/docs/_meta.json`, `apps/web/app/llms.txt/route.ts`, `apps/web/app/layout.tsx`.

Nguồn ghim: [apps/web/app/site.css](<https://github.com/nisabmohd/aria-docs/blob/1c42316346faf412329ddc3139e174ab4d543b61/apps/web/app/site.css>), [apps/web/app/(docs)/layout.tsx](<https://github.com/nisabmohd/aria-docs/blob/1c42316346faf412329ddc3139e174ab4d543b61/apps/web/app/(docs)/layout.tsx>), [apps/web/components/docs-sidebar.tsx](<https://github.com/nisabmohd/aria-docs/blob/1c42316346faf412329ddc3139e174ab4d543b61/apps/web/components/docs-sidebar.tsx>), [apps/web/contents/docs/\_meta.json](<https://github.com/nisabmohd/aria-docs/blob/1c42316346faf412329ddc3139e174ab4d543b61/apps/web/contents/docs/_meta.json>), [apps/web/app/llms.txt/route.ts](<https://github.com/nisabmohd/aria-docs/blob/1c42316346faf412329ddc3139e174ab4d543b61/apps/web/app/llms.txt/route.ts>).

## Doks (khung site docs Hugo mỏng, cấu hình bằng cờ) (6/10)

**Là khuôn chuẩn cho:** khuôn starter devdocs: theme chính ở gói npm, dự án chỉ giữ trang chủ, cấu hình cờ và điểm ghi đè

[liên kết](https://github.com/thuliteio/doks) · `thuliteio/doks` · license: MIT (LICENSE, Copyright 2020-2026 Thulite) · ★ 2.364 (2026-12-18) · đọc mã tại `262fbe70`

**Vì sao hay:**

- layouts/home.html (59 dòng) chỉ định nghĩa ba khối main, sidebar-prefooter, sidebar-footer; hero là h1 + p.lead + nút btn btn-primary btn-cta rounded-pill btn-lg, lưới 4 ô 'features' bên dưới.
- config/\_default/params.toml (150 dòng) gom hành vi vào bảng [doks] với cờ kèm giá trị mặc định ghi chú ngay bên phải: colorMode = "auto", flexSearch = true, navbarSticky, breadcrumbTrail, scrollSpy, toTopButton.
- config/\_default/module.toml gắn dữ liệu và layout từ node\_modules/@thulite/doks-core bằng mounts nên nâng cấp theme là nâng gói npm.
- config/\_default/hugo.toml khai outputs page = ["html", "markdown"] và home có searchIndex và llms: mỗi trang xuất thêm bản Markdown cho agent.

**Học được:**

- Giữ theme ở gói tách riêng, dự án chỉ có tệp ghi đè nhỏ (home.html, \_custom.scss, \_variables-custom.scss).
- Mọi tính năng đều là cờ boolean có mặc định, ghi chú mặc định bên cạnh cờ.
- Xuất thêm định dạng Markdown/llms cho từng trang qua outputs của Hugo.

**Cách áp dụng:** Đọc config/\_default/params.toml rồi module.toml và layouts/home.html. Bắt chước mẫu 'bảng cờ có mặc định' khi thiết kế cấu hình cho một theme tài liệu của riêng mình.

**Tránh/giới hạn:** Phần layout/SCSS thật nằm ở @thulite/doks-core, không có trong repo này nên chưa đọc được; chỉ học cấu trúc cấu hình và trang chủ. Không chép ảnh trong images/ hay nội dung content/.

Điểm: nổi tiếng 1/3 · chất lượng 2/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `layouts/home.html`, `config/_default/params.toml`, `config/_default/module.toml`, `config/_default/hugo.toml`.

Nguồn ghim: [layouts/home.html](<https://github.com/thuliteio/doks/blob/262fbe7006114a78dfc3750d9d7ba7cfbb6c3ee4/layouts/home.html>), [config/\_default/params.toml](<https://github.com/thuliteio/doks/blob/262fbe7006114a78dfc3750d9d7ba7cfbb6c3ee4/config/_default/params.toml>), [config/\_default/module.toml](<https://github.com/thuliteio/doks/blob/262fbe7006114a78dfc3750d9d7ba7cfbb6c3ee4/config/_default/module.toml>), [config/\_default/hugo.toml](<https://github.com/thuliteio/doks/blob/262fbe7006114a78dfc3750d9d7ba7cfbb6c3ee4/config/_default/hugo.toml>).

## Compose (theme docs Hugo, chế độ sáng/tối/auto bằng biến) (6/10)

**Là khuôn chuẩn cho:** khuôn trang docs + blog nhỏ của Hugo: sidebar cây từ mục, shortcode lưới, ba chế độ màu bằng data-mode

[liên kết](https://github.com/onweru/compose) · `onweru/compose` · license: MIT (LICENSE, Copyright 2020 Weru) · ★ 339 (2026-12-18) · đọc mã tại `0425a8b9`

**Vì sao hay:**

- assets/sass/\_variables.sass (53 dòng) khai --theme: rgb(52,199,89), --bg, --text, --accent, --border-color; mixin darkmode đổi chúng, áp ở [data-mode="dark"] và trong @media (prefers-color-scheme: dark) cho [data-mode="auto"].
- layouts/baseof.html chọn bố cục theo mục: nếu .Section nằm trong docSections thì partial 'document' (có sidebar), ngược lại là div.content; blog và search bỏ khung cột.
- layouts/\_partials/sidebar.html dựng đệ quy template 'tree' từ .FirstSection, trang hiện tại được đánh active và chèn TableOfContents ngay dưới mục đang xem.
- layouts/\_shortcodes/grid.html chỉ 6 dòng (class grid-{{ $grids }}) và assets/js/mode.js đổi ảnh picture theo chế độ qua data-lit/data-dark.

**Học được:**

- Chọn bố cục trang theo section trong baseof thay vì nhân bản template.
- Chế độ màu: một mixin tối dùng lại cho cả nút chọn tay và theo hệ thống.
- Cây điều hướng đệ quy trong một partial, mục lục chỉ mở ở trang hiện tại.
- Shortcode lưới nhỏ cho bố cục nội dung.

**Cách áp dụng:** Đọc assets/sass/\_variables.sass, layouts/baseof.html rồi layouts/\_partials/sidebar.html. Dùng cho site docs Hugo nhỏ cần sáng/tối và sidebar tự sinh.

**Tránh/giới hạn:** Font Metropolis được tham chiếu trong \_fonts.sass, kiểm giấy phép riêng, không chép. Ảnh/ icon sprite không dùng. Sao thấp (339), chỉ lấy khuôn kỹ thuật; chưa chạy site.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `assets/sass/_variables.sass`, `layouts/baseof.html`, `layouts/_partials/sidebar.html`, `layouts/_shortcodes/grid.html`, `assets/js/mode.js`.

Nguồn ghim: [assets/sass/\_variables.sass](<https://github.com/onweru/compose/blob/0425a8b9c807a01dac7e4fe9b8475a55ecdbe8d5/assets/sass/_variables.sass>), [layouts/baseof.html](<https://github.com/onweru/compose/blob/0425a8b9c807a01dac7e4fe9b8475a55ecdbe8d5/layouts/baseof.html>), [layouts/\_partials/sidebar.html](<https://github.com/onweru/compose/blob/0425a8b9c807a01dac7e4fe9b8475a55ecdbe8d5/layouts/_partials/sidebar.html>), [layouts/\_shortcodes/grid.html](<https://github.com/onweru/compose/blob/0425a8b9c807a01dac7e4fe9b8475a55ecdbe8d5/layouts/_shortcodes/grid.html>), [assets/js/mode.js](<https://github.com/onweru/compose/blob/0425a8b9c807a01dac7e4fe9b8475a55ecdbe8d5/assets/js/mode.js>).

## Nextjs Nextra Starter (docs song ngữ Nextra 4, Tailwind 4) (6/10)

**Là khuôn chuẩn cho:** khuôn starter docs/landing trên Nextra: route [lang], từ điển i18n có kiểu, banner, navbar, footer, theme class

[liên kết](https://github.com/pdsuwwz/nextjs-nextra-starter) · `pdsuwwz/nextjs-nextra-starter` · license: MIT (LICENSE, Copyright 2020-PRESENT Wisdom) · ★ 320 (2026-12-18) · đọc mã tại `05b8bd44`

**Vì sao hay:**

- src/app/[lang]/layout.tsx (159 dòng) cắm Nextra Layout với banner, navbar, footer, search, mảng i18n gồm en và zh, và nextThemes (attribute: 'class', defaultTheme: 'system', storageKey: 'starter-theme-provider').
- src/app/\_dictionaries/get-dictionary.ts nạp từ điển bằng import động en/zh và ràng kiểu bằng `satisfies Record<string, () => Promise<{ default: typeof Zh }>>`, kèm getDirection cho RTL.
- src/components/MotionWrapper/FadeIn.tsx dùng framer-motion với variants mờ + dịch y: 24 (hoặc 0 nếu noVertical), useInView once: true: chuyển động chỉ chạy một lần khi vào khung nhìn.
- src/app/[lang]/styles/index.css nhập tailwindcss và nextra-theme-docs/style.css rồi ánh xạ token hsl(var(--background)) vào @theme của Tailwind 4 với @custom-variant dark.

**Học được:**

- Route [lang] + từ điển có kiểu giúp thiếu khoá là lỗi biên dịch.
- Bọc theme docs bằng component tuỳ biến (CustomNavbar, CustomBanner) thay vì sửa gói.
- Một wrapper chuyển động dùng lại, chạy một lần, tham số hoá độ trễ.
- Nối token biến CSS hsl vào Tailwind 4 qua @theme.

**Cách áp dụng:** Đọc src/app/[lang]/layout.tsx, src/app/\_dictionaries/get-dictionary.ts rồi styles/index.css. Dùng khi cần docs hoặc landing hai ngôn ngữ trên Nextra.

**Tránh/giới hạn:** Layout có canonical trỏ cứng về URL repo, có hàm BaiduTrack rỗng và ThirdPartyScripts: sửa trước khi dùng. Các thành phần Aceternity (flip-words, card-hover-effect, link-preview) có điều kiện riêng của nguồn gốc, kiểm trước. Không chép nội dung zh/en.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `src/app/[lang]/layout.tsx`, `src/app/_dictionaries/get-dictionary.ts`, `src/components/MotionWrapper/FadeIn.tsx`, `src/app/[lang]/styles/index.css`.

Nguồn ghim: [src/app/\\[lang\\]/layout.tsx](<https://github.com/pdsuwwz/nextjs-nextra-starter/blob/05b8bd442637ef59c888aa0283283af27d8b3b90/src/app/[lang]/layout.tsx>), [src/app/\_dictionaries/get-dictionary.ts](<https://github.com/pdsuwwz/nextjs-nextra-starter/blob/05b8bd442637ef59c888aa0283283af27d8b3b90/src/app/_dictionaries/get-dictionary.ts>), [src/components/MotionWrapper/FadeIn.tsx](<https://github.com/pdsuwwz/nextjs-nextra-starter/blob/05b8bd442637ef59c888aa0283283af27d8b3b90/src/components/MotionWrapper/FadeIn.tsx>), [src/app/\\[lang\\]/styles/index.css](<https://github.com/pdsuwwz/nextjs-nextra-starter/blob/05b8bd442637ef59c888aa0283283af27d8b3b90/src/app/[lang]/styles/index.css>).
