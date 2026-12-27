<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Giới thiệu công ty, doanh nghiệp (6 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## React-Landing-Page-Template: landing một trang cho công ty/startup, toàn bộ nội dung nằm trong một data.json (8/10)

**Là khuôn chuẩn cho:** khuôn trang giới thiệu công ty một trang: header hero, features, about, services, gallery, testimonials, team, contact, nội dung tách khỏi giao diện

[liên kết](https://github.com/issaafalkattan/React-Landing-Page-Template) · `issaafalkattan/React-Landing-Page-Template` · license: MIT · ★ 1.647 (2026-12-18) · đọc mã tại `25b0a543`

**Vì sao hay:**

- src/App.jsx nạp data/data.json một lần rồi truyền từng khóa (Header, Features, About, Services, Gallery, Testimonials, Team, Contact) xuống component cùng tên; thứ tự section là danh sách đọc thẳng.
- components/header.jsx là hero có lớp overlay trên ảnh nền, tiêu đề, đoạn mô tả và nút 'Learn More' cuộn tới #features; điều hướng cuộn mượt bằng smooth-scroll (speed 1000).
- data/data.json chứa chữ cho từng khối (About có hai danh sách Why/Why2, Gallery theo mục), người dùng đổi nội dung mà không đụng component.
- public/css/style.css và bootstrap tĩnh; cấu trúc đơn giản, không router, phù hợp đưa lên GitHub Pages (\_config.yml, gh-pages).

**Học được:**

- Tách nội dung ra JSON giúp công ty tự sửa chữ/ảnh.
- Thứ tự section chuẩn của trang giới thiệu: hero, điểm mạnh, giới thiệu, dịch vụ, thư viện, cảm nhận khách, đội ngũ, liên hệ.
- Một trang, neo nội dung, cuộn mượt là đủ cho công ty nhỏ.

**Cách áp dụng:** Đọc src/App.jsx, src/components/header.jsx, src/data/data.json. Dùng cho trang giới thiệu công ty nhỏ cần nhanh; nên thay jQuery/Bootstrap 3 cũ.

**Tránh/giới hạn:** Giao diện dựa Bootstrap 3 và jQuery 1.11 cũ, nội dung mẫu là Lorem ipsum; thay toàn bộ ảnh và logo, không sao chép asset gốc.

Điểm: nổi tiếng 2/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `src/App.jsx`, `src/components/header.jsx`, `src/data/data.json`, `public/css/style.css`.

Nguồn ghim: [src/App.jsx](<https://github.com/issaafalkattan/React-Landing-Page-Template/blob/25b0a543b9d676d85218eb8decf7b20d51008dfb/src/App.jsx>), [src/components/header.jsx](<https://github.com/issaafalkattan/React-Landing-Page-Template/blob/25b0a543b9d676d85218eb8decf7b20d51008dfb/src/components/header.jsx>), [src/data/data.json](<https://github.com/issaafalkattan/React-Landing-Page-Template/blob/25b0a543b9d676d85218eb8decf7b20d51008dfb/src/data/data.json>), [public/css/style.css](<https://github.com/issaafalkattan/React-Landing-Page-Template/blob/25b0a543b9d676d85218eb8decf7b20d51008dfb/public/css/style.css>).

## odyssey-theme: theme Astro cho website doanh nghiệp, token giao diện bằng biến CSS và bộ chuyển theme có sẵn (8/10)

**Là khuôn chuẩn cho:** khuôn website marketing của công ty: hero văn bản + ảnh, section thẻ, trang landing, blog có tag, trang About/Contact/Legal, cấu hình nav/footer tách file

[liên kết](https://github.com/treefarmstudio/odyssey-theme) · `treefarmstudio/odyssey-theme` · license: MIT · ★ 792 (2026-12-18) · đọc mã tại `d191e571`

**Vì sao hay:**

- README nêu theme cho website marketing doanh nghiệp/startup: điểm Lighthouse tuyệt đối, blog đầy đủ có tag, nút/hình/nền/bề mặt đều theme được, có component đổi theme.
- src/config/settings.js, nav.js, footer.js gom tên thương hiệu, URL, danh sách menu; pages/company có about, contact, legal; pages/landing-pages có landing-1 và landing-2.
- src/styles/theme.css khai báo token --theme-primary, --theme-bg, --theme-surface-1/2, --theme-shape-radius, --theme-button-border-radius, --section-margin, --container-max-width cùng cặp phông serif/sans; mỗi [data-theme] ghi đè bộ token.
- components/sections (HomeHeroSection, CtaCardSection, CustomerQuoteSection, StickyTextImageSection, ThreeColumnTextSection...) và components/core (Header, Nav, Footer, SkipLink) tách lớp nên ghép trang bằng section.

**Học được:**

- Dùng token bề mặt (surface-1/2) và bán kính chung để đổi cả phong cách chỉ bằng vài dòng CSS.
- Có SkipLink, blog tag, form liên hệ đi kèm.
- Tách cấu hình thương hiệu/menu khỏi component.

**Cách áp dụng:** Đọc src/config/settings.js, src/config/nav.js, src/styles/theme.css, src/components/sections/heros/HomeHeroSection.astro. Dùng làm khung website marketing công ty; thay tên, ảnh, nội dung.

**Tránh/giới hạn:** Hero đang quảng cáo theme và có Plug (showPlug) cần tắt; ảnh trong public/assets/images là tài sản tác giả, thay mới, không sao chép; chưa đọc phần blog/MDX chi tiết.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `README.md`, `src/config/settings.js`, `src/config/nav.js`, `src/styles/theme.css`, `src/components/sections/heros/HomeHeroSection.astro`.

Nguồn ghim: [README.md](<https://github.com/treefarmstudio/odyssey-theme/blob/d191e5715a2519e25be4629b933189c421b30a1a/README.md>), [src/config/settings.js](<https://github.com/treefarmstudio/odyssey-theme/blob/d191e5715a2519e25be4629b933189c421b30a1a/src/config/settings.js>), [src/config/nav.js](<https://github.com/treefarmstudio/odyssey-theme/blob/d191e5715a2519e25be4629b933189c421b30a1a/src/config/nav.js>), [src/styles/theme.css](<https://github.com/treefarmstudio/odyssey-theme/blob/d191e5715a2519e25be4629b933189c421b30a1a/src/styles/theme.css>), [src/components/sections/heros/HomeHeroSection.astro](<https://github.com/treefarmstudio/odyssey-theme/blob/d191e5715a2519e25be4629b933189c421b30a1a/src/components/sections/heros/HomeHeroSection.astro>).

## astro-theme-stone: theme Astro + Tailwind cho doanh nghiệp, một tông màu stone, sáng/tối, năm trang chuẩn (7/10)

**Là khuôn chuẩn cho:** khuôn website doanh nghiệp tối giản: trang chủ (Hero, Services, Expertise, About, Testimonials, Cta), About (Mission, Values, Team), Pricing (Faq), Contact

[liên kết](https://github.com/m6v3l9/astro-theme-stone) · `m6v3l9/astro-theme-stone` · license: MIT · ★ 267 (2026-12-18) · đọc mã tại `0fafbf27`

**Vì sao hay:**

- pages/index.astro chỉ ghép sáu component trong components/home; các trang about, pricing, contact có thư mục component riêng, thêm trang styleguide.astro và privacy.astro.
- components/home/Services.astro giữ mảng services ở frontmatter rồi map ra thẻ bo góc bg-primary-500/10, có biến thể dark:.
- tailwind.config.cjs đặt màu chính là dải colors.stone (primary-50..950), phông Inter và thang cỡ chữ có line-height đi kèm; darkMode 'class' bật bằng Alpine store theme.
- layouts/Layout.astro nạp @fontsource/inter, ViewTransitions, đặt bg-primary-50 / dark:bg-primary-950 trên body và chống nhấp nháy bằng x-cloak.

**Học được:**

- Một dải màu trung tính duy nhất, đổi sáng/tối bằng cặp primary-50/950.
- Dữ liệu mảng ở frontmatter từng component là cách đơn giản để đổi nội dung.
- Có sẵn bộ trang công ty chuẩn: giới thiệu, dịch vụ, giá, liên hệ, quyền riêng tư.

**Cách áp dụng:** Đọc src/pages/index.astro, src/components/home/Services.astro, tailwind.config.cjs và src/layouts/Layout.astro. Dùng làm khung website công ty nhỏ tĩnh, nhanh.

**Tránh/giới hạn:** Nội dung Lorem ipsum, hình ảnh ít, thay mới và không sao chép asset gốc; Tailwind v3 và ViewTransitions thử nghiệm bản cũ; chưa có tìm kiếm/blog; kiểm tra tương phản chữ primary-950/70 trên nền sáng trước khi dùng.

Điểm: nổi tiếng 1/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `README.md`, `src/pages/index.astro`, `src/components/home/Services.astro`, `tailwind.config.cjs`, `src/layouts/Layout.astro`.

Nguồn ghim: [README.md](<https://github.com/m6v3l9/astro-theme-stone/blob/0fafbf273e2e021f9227c6ba86c1b68d5b1c3935/README.md>), [src/pages/index.astro](<https://github.com/m6v3l9/astro-theme-stone/blob/0fafbf273e2e021f9227c6ba86c1b68d5b1c3935/src/pages/index.astro>), [src/components/home/Services.astro](<https://github.com/m6v3l9/astro-theme-stone/blob/0fafbf273e2e021f9227c6ba86c1b68d5b1c3935/src/components/home/Services.astro>), [tailwind.config.cjs](<https://github.com/m6v3l9/astro-theme-stone/blob/0fafbf273e2e021f9227c6ba86c1b68d5b1c3935/tailwind.config.cjs>), [src/layouts/Layout.astro](<https://github.com/m6v3l9/astro-theme-stone/blob/0fafbf273e2e021f9227c6ba86c1b68d5b1c3935/src/layouts/Layout.astro>).

## navigator-hugo: theme Hugo cho công ty/doanh nghiệp, mỗi khối trang chủ là partial dữ liệu theo YAML, hai ngôn ngữ en/fr (7/10)

**Là khuôn chuẩn cho:** khuôn trang công ty nhiều khối trên Hugo: hero, về chúng tôi, tính năng, quy trình làm việc, portfolio, đội ngũ, bảng giá, cảm nhận, blog, liên hệ

[liên kết](https://github.com/themefisher/navigator-hugo) · `themefisher/navigator-hugo` · license: MIT · ★ 164 (2026-12-18) · đọc mã tại `d32ca1ea`

**Vì sao hay:**

- layouts/index.html chỉ gọi lần lượt các partial hero, about-sm, feature, about, workingprocess, portfolio, team, pricing, testimonial, blog, contact; thêm trang list riêng cho about, contact, portfolio, service.
- exampleSite/data/en/\*.yml (about, clients, feature, philosophy, portfolio, pricing, service, team, testimonial, workingprocess) chứa chữ từng khối với cờ enable; có thư mục fr song song.
- exampleSite/config/\_default/params.toml gom logo, menufixed, nội dung chân trang, form liên hệ (sendmail.php/Formspree) và mailchimp; i18n/en.toml, fr.toml cho chuỗi giao diện.
- assets/css/style.css và assets/js/script.js xử lý giao diện; theme.toml khai báo siêu dữ liệu để dùng làm theme Hugo.

**Học được:**

- Mỗi khối có cờ enable trong dữ liệu để bật/tắt mà không sửa layout.
- Tách dữ liệu theo ngôn ngữ giúp nhân bản site đa ngữ.
- Một trang chủ gồm mười một khối là mẫu bố cục site công ty dịch vụ.

**Cách áp dụng:** Đọc layouts/index.html, exampleSite/data/en/service.yml, exampleSite/config/\_default/params.toml và assets/css/style.css. Dùng cho site công ty tĩnh bằng Hugo.

**Tránh/giới hạn:** Thư mục exampleSite/public chứa bản dựng sẵn làm repo nặng (hơn 400 tệp); nội dung mẫu Lorem ipsum, ảnh trong static/images thay mới, không sao chép asset gốc; form liên hệ cần PHP/dịch vụ ngoài; chưa kiểm tra a11y.

Điểm: nổi tiếng 1/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `layouts/index.html`, `exampleSite/data/en/service.yml`, `exampleSite/config/_default/params.toml`, `assets/css/style.css`.

Nguồn ghim: [layouts/index.html](<https://github.com/themefisher/navigator-hugo/blob/d32ca1ea2339c02432d5f4d37995174a26d0b70d/layouts/index.html>), [exampleSite/data/en/service.yml](<https://github.com/themefisher/navigator-hugo/blob/d32ca1ea2339c02432d5f4d37995174a26d0b70d/exampleSite/data/en/service.yml>), [exampleSite/config/\_default/params.toml](<https://github.com/themefisher/navigator-hugo/blob/d32ca1ea2339c02432d5f4d37995174a26d0b70d/exampleSite/config/_default/params.toml>), [assets/css/style.css](<https://github.com/themefisher/navigator-hugo/blob/d32ca1ea2339c02432d5f4d37995174a26d0b70d/assets/css/style.css>).

## vue-quasar-company-profile-website (Kudos): hồ sơ công ty một trang Vue + Quasar với carousel hero và đổi màu chủ đạo (6/10)

**Là khuôn chuẩn cho:** khuôn hồ sơ công ty một trang: thanh tab neo (Portfolio, About Us, Services, Testimonial, Team, Pricing, News), hero carousel tự chạy, chọn màu chủ đạo

[liên kết](https://github.com/mayank091193/vue-quasar-company-profile-website) · `mayank091193/vue-quasar-company-profile-website` · license: MIT · ★ 223 (2026-12-18) · đọc mã tại `2cf4fa2b`

**Vì sao hay:**

- pages/Index.vue (967 dòng) gom toàn bộ khối trang; q-header có tab neo gọi scrollToElement tới id từng mục và q-tab nhận màu từ biến theme\_color.
- Hero dùng q-carousel autoplay, swipeable, infinite với lớp phủ rgba(0,0,0,0.68) và hai hiệu ứng animation\_1/animation\_2 cho tiêu đề và nút.
- Nút color\_lens mở q-color để đổi theme\_color trực tiếp, mọi nút/viền dùng :style theo màu đó.
- Có i18n (boot/i18n.js, src/i18n/en-us), quasar.variables.sass khai báo $primary, $dark, $positive...; README ghi bản demo Netlify.

**Học được:**

- Chọn một màu thương hiệu và nối nó vào mọi điểm nhấn là cách nhanh để trang công ty đồng bộ.
- Tab neo cố định đầu trang cho một trang dài.
- Hero overlay tối để chữ trắng đọc được trên mọi ảnh.

**Cách áp dụng:** Đọc src/pages/Index.vue, src/layouts/MainLayout.vue, src/css/quasar.variables.sass. Dùng làm tham chiếu bố cục hồ sơ công ty một trang trên Quasar.

**Tránh/giới hạn:** Một file Index.vue quá dài, nhiều style nội tuyến và !important nên khó bảo trì, nên tách component trước khi dùng; nội dung mẫu và ảnh trong statics/images thay mới, không sao chép asset gốc.

Điểm: nổi tiếng 1/3 · chất lượng 2/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `README.md`, `src/pages/Index.vue`, `src/layouts/MainLayout.vue`, `src/css/quasar.variables.sass`, `src/i18n/en-us/index.js`.

Nguồn ghim: [README.md](<https://github.com/mayank091193/vue-quasar-company-profile-website/blob/2cf4fa2b4712a40102326ae82bf0425d18e304b0/README.md>), [src/pages/Index.vue](<https://github.com/mayank091193/vue-quasar-company-profile-website/blob/2cf4fa2b4712a40102326ae82bf0425d18e304b0/src/pages/Index.vue>), [src/layouts/MainLayout.vue](<https://github.com/mayank091193/vue-quasar-company-profile-website/blob/2cf4fa2b4712a40102326ae82bf0425d18e304b0/src/layouts/MainLayout.vue>), [src/css/quasar.variables.sass](<https://github.com/mayank091193/vue-quasar-company-profile-website/blob/2cf4fa2b4712a40102326ae82bf0425d18e304b0/src/css/quasar.variables.sass>), [src/i18n/en-us/index.js](<https://github.com/mayank091193/vue-quasar-company-profile-website/blob/2cf4fa2b4712a40102326ae82bf0425d18e304b0/src/i18n/en-us/index.js>).

## Collosal: hồ sơ công ty phần mềm Next.js + Tailwind nền tối, thiết kế atomic với 15 trang (6/10)

**Là khuôn chuẩn cho:** khuôn website công ty dịch vụ phần mềm nhiều trang: hero có huy hiệu, ba bước Design/Develop/Ship, bảng giá, dự án, blog, FAQ, báo giá, điều khoản

[liên kết](https://github.com/rei1406/collosal) · `rei1406/collosal` · license: Không có LICENSE · ★ 128 (2026-12-18) · đọc mã tại `798e7a05`

**Vì sao hay:**

- README nêu đây là website công ty giả định (phát triển, thiết kế, bảo trì ứng dụng), 15 trang theo thiết kế Figma của người khác, nội dung tĩnh; pages/ có about, blog, contact, faq, how-we-work, pricing, project, quote, service, term-of-service.
- components/ chia atoms (Button, Text, Tag, NavLink...), molecules (FeatureCard, PricingCard, ProjectCard, TeamCard, TestimonialCard, FaqListItem...), organisms (NavBar, Footer, CallOut, FaqList, LogoList, StatisticList...), templates (PageTemplate, Container).
- components/templates/PageTemplate gói NavBar, nền mờ, CallOut và Footer cho mọi trang và đặt title; NavBar đổi absolute sang fixed khi cuộn quá 150px, khóa cuộn body khi mở menu mobile.
- tailwind.config.js khai báo màu thương hiệu (primary #6016FC, dark #0B0B22, cardDark, badge #16FCD2, error), breakpoint đến 4xl và darkMode 'media'; trang chủ dùng data-aos fade-up cho từng khối.

**Học được:**

- Atomic design cho website công ty giúp 15 trang dùng chung khối.
- Trang giới thiệu quy trình làm việc, bảng giá, FAQ, form báo giá là bộ trang nên có.
- Template trang bọc một lần cho điều hướng, kêu gọi hành động cuối trang và chân trang.

**Cách áp dụng:** Đọc pages/index.tsx, components/templates/PageTemplate/index.tsx, components/organisms/NavBar/index.tsx, components/molecules/Card/FeatureCard/index.tsx và tailwind.config.js. Dùng làm tham chiếu cấu trúc site công ty nhiều trang.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách tổ chức, không sao chép mã, nội dung hay asset. Thiết kế UI gốc là của Muhamad Nauval Azhar (Figma Community), mã của Eko Susilo: cả hai bên đều không cấp quyền; Next.js/Tailwind bản cũ; nội dung giả định.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `pages/index.tsx`, `components/templates/PageTemplate/index.tsx`, `components/organisms/NavBar/index.tsx`, `components/molecules/Card/FeatureCard/index.tsx`, `tailwind.config.js`.

Nguồn ghim: [README.md](<https://github.com/rei1406/collosal/blob/798e7a0568089b491c9045f2d999f6de6b16778c/README.md>), [pages/index.tsx](<https://github.com/rei1406/collosal/blob/798e7a0568089b491c9045f2d999f6de6b16778c/pages/index.tsx>), [components/templates/PageTemplate/index.tsx](<https://github.com/rei1406/collosal/blob/798e7a0568089b491c9045f2d999f6de6b16778c/components/templates/PageTemplate/index.tsx>), [components/organisms/NavBar/index.tsx](<https://github.com/rei1406/collosal/blob/798e7a0568089b491c9045f2d999f6de6b16778c/components/organisms/NavBar/index.tsx>), [components/molecules/Card/FeatureCard/index.tsx](<https://github.com/rei1406/collosal/blob/798e7a0568089b491c9045f2d999f6de6b16778c/components/molecules/Card/FeatureCard/index.tsx>), [tailwind.config.js](<https://github.com/rei1406/collosal/blob/798e7a0568089b491c9045f2d999f6de6b16778c/tailwind.config.js>).
