<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Tài liệu lập trình, dev tools, AI (5 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Docsify core theme (tài liệu từ Markdown, không build) (10/10)

**Là khuôn chuẩn cho:** khuôn trang tài liệu một file HTML với sidebar, navbar, cover page, token màu sinh từ một màu thương hiệu bằng color-mix và dark mode theo prefers-color-scheme

[liên kết](https://github.com/docsifyjs/docsify/tree/c424cd544220fe0764e4be8016a011a19a1bef0c/src/themes) · `docsifyjs/docsify` · license: MIT (LICENSE: Docsify Contributors) · ★ 31.628 (2026-12-18) · đọc mã tại `c424cd54`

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

## DevDocs (trình duyệt tài liệu API) (9/10)

**Là khuôn chuẩn cho:** khuôn trang tài liệu lập trình kiểu ứng dụng một trang: header cố định có ô tìm kiếm, sidebar cây tài liệu, vùng nội dung, chủ đề sáng/tối bằng biến CSS

[liên kết](https://github.com/freeCodeCamp/devdocs) · `freeCodeCamp/devdocs` · license: MPL-2.0 (LICENSE ở gốc kho; kèm file COPYRIGHT) · ★ 39.732 (2026-12-18) · đọc mã tại `55e9fce9`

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

## Starlight (bố cục và token trang tài liệu Astro) (9/10)

**Là khuôn chuẩn cho:** khuôn trang tài liệu hai cột sidebar + mục lục, bộ token --sl-\* có sáng/tối, skip link, ghi đè từng thành phần

[liên kết](https://github.com/withastro/starlight/tree/38ba094af1d8ce0568a3c4ebe75d30bb953e251b/packages/starlight) · `withastro/starlight` · license: MIT (LICENSE: Astro contributors) · ★ 9.757 (2026-12-18) · đọc mã tại `38ba094a`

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
