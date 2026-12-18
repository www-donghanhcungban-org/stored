<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành SaaS, startup, landing sản phẩm (11 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Open SaaS (landing tách nội dung, lưới tính năng bento, FAQ accordion, JSON-LD) (9/10)

**Là khuôn chuẩn cho:** khuôn landing SaaS nội dung điều khiển bằng một file dữ liệu, lưới tính năng kích cỡ nhỏ/vừa/lớn và dữ liệu có cấu trúc cho SEO.

[liên kết](https://github.com/wasp-lang/open-saas) · `wasp-lang/open-saas` · license: MIT (LICENSE, Copyright 2023 wasp-lang) · ★ 16.614 (2026-12-18) · đọc mã tại `147f8683`

Hồ sơ đầy đủ trong kho: [open-saas](../13-dev-stack-devops/README.md#chuyen-open-saas).

**Vì sao hay:**

- template/app/src/landing-page/LandingPage.tsx chỉ ghép SchemaMarkup, Hero, ExamplesCarousel, AIReady, FeaturesGrid, Testimonials, FAQ, Footer, mọi dữ liệu đến từ contentSections.tsx (features, faqs, testimonials, footerNavigation).
- components/FeaturesGrid.tsx dùng lưới grid-cols-2 md:grid-cols-4 lg:grid-cols-6 và bảng size small/medium/large ánh xạ col-span-1 / col-span-2 / col-span-2 row-span-2, mỗi tính năng khai báo size trong dữ liệu.
- components/SchemaMarkup.tsx nhúng JSON-LD (SoftwareApplication + WebSite với @graph) để hỗ trợ SEO.
- components/FAQ.tsx dùng Accordion type="single" collapsible với hover/transition, câu trả lời có thể kèm link href.
- client/Main.css khai báo token màu hsl(var(--...)) gồm cả success, warning, card-accent và breakpoint tùy chỉnh (--breakpoint-2xsm: 375px, 3xl: 2000px).

**Học được:**

- Tách nội dung landing ra một file dữ liệu có kiểu, trang chỉ truyền mảng cho thành phần.
- Bento: khai báo kích cỡ ô trong dữ liệu rồi ánh xạ sang class span.
- Thêm JSON-LD SoftwareApplication vào landing để công cụ tìm kiếm/AI hiểu sản phẩm.
- Mở rộng breakpoint theo nhu cầu (2xsm, 3xl) trong @theme.

**Cách áp dụng:** Đọc template/app/src/landing-page/LandingPage.tsx, contentSections.tsx, components/FeaturesGrid.tsx, SchemaMarkup.tsx, FAQ.tsx. Dùng khi cần landing mà người không code sửa nội dung bằng file dữ liệu.

**Tránh/giới hạn:** Không chép ảnh ví dụ khách hàng, avatar, logo (Prisma/React/Salesforce) hay chữ demo. License MIT (Copyright wasp-lang). Chưa đọc Hero/Orbit; framework Wasp là điều kiện riêng của repo; đã có hồ sơ open-saas trong catalog, mẫu này chỉ nói phần landing.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `template/app/src/landing-page/LandingPage.tsx`, `template/app/src/landing-page/contentSections.tsx`, `template/app/src/landing-page/components/FeaturesGrid.tsx`, `template/app/src/landing-page/components/SchemaMarkup.tsx`, `template/app/src/landing-page/components/FAQ.tsx`, `template/app/src/client/Main.css`.

## SaaS-Boilerplate (landing đa ngôn ngữ, giá lấy từ dữ liệu gói) (9/10)

**Là khuôn chuẩn cho:** khuôn trang SaaS đa ngôn ngữ: Navbar, Hero, Sponsors, Features, Pricing, FAQ, CTA, Footer với chữ nằm hết trong file locale.

[liên kết](https://github.com/ixartz/SaaS-Boilerplate) · `ixartz/SaaS-Boilerplate` · license: MIT (LICENSE, Copyright 2026 Remi W.) · ★ 7.505 (2026-12-18) · đọc mã tại `e3952a7e`

**Vì sao hay:**

- src/app/[locale]/(marketing)/page.tsx ghép 9 section theo thứ tự DemoBanner, Navbar, Hero, Sponsors, Features, Pricing, FAQ, CTA, Footer và sinh metadata từ namespace Index bằng getTranslations.
- src/locales/en.json chứa mọi chữ hiển thị theo namespace (Hero, Pricing, PricingCard, PricingFeatures); thành phần chỉ gọi useTranslations nên thêm ngôn ngữ là thêm file (có fr.json).
- src/utils/PricingPlans.ts định nghĩa gói bằng hằng PLAN\_NAME và limits (teamMember, website, storage, transfer); PricingCard.tsx dựng thẻ từ plan, Pricing.tsx lưới @xl:grid-cols-2 @4xl:grid-cols-3 dùng container query.
- src/styles/global.css dùng token shadcn oklch (--radius 0.625rem) và bản .dark, cùng custom-variant dark.

**Học được:**

- Tách hoàn toàn chữ khỏi thành phần bằng i18n theo namespace, mỗi section một namespace.
- Mô hình gói là dữ liệu có limits, thẻ giá suy ra danh sách tính năng từ limits.
- Dùng container query (@xl, @4xl) cho lưới giá để thích ứng theo khung chứa.

**Cách áp dụng:** Đọc src/app/[locale]/(marketing)/page.tsx, src/templates/Pricing.tsx, src/features/billing/PricingCard.tsx, src/utils/PricingPlans.ts và src/locales/en.json. Dùng khi dựng landing SaaS nhiều thị trường.

**Tránh/giới hạn:** Không chép tên, nội dung quảng bá, hình/logo nhà tài trợ. License MIT (Copyright Remi W.). Giao diện mặc định shadcn khá trung tính; chưa đọc Hero.tsx và FAQ.tsx chi tiết.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/app/[locale]/(marketing)/page.tsx`, `src/templates/Pricing.tsx`, `src/features/billing/PricingCard.tsx`, `src/utils/PricingPlans.ts`, `src/locales/en.json`, `src/templates/Features.tsx`, `src/styles/global.css`.

## AstroWind (landing SaaS dựng bằng widget Astro + Tailwind 4) (9/10)

**Là khuôn chuẩn cho:** khuôn trang SaaS/startup nhiều section ghép từ widget chỉ cần props (hero, bento, tích hợp, bước, giá, FAQ) có chế độ tối và SEO sẵn.

[liên kết](https://github.com/arthelokyo/astrowind) · `arthelokyo/astrowind` · license: MIT (LICENSE.md, Copyright 2023 onWidget) · ★ 6.204 (2026-12-18) · đọc mã tại `14e1a691`

**Vì sao hay:**

- src/pages/homes/saas.astro chỉ import widget (Hero2, Bento, Integrations, Steps2, Content, Pricing, FAQs) rồi truyền props: trang là danh sách section khai báo, đổi thứ tự không đụng mã thành phần.
- src/components/CustomStyles.astro gom màu/chữ vào biến --aw-color-primary, --aw-color-text-muted, --aw-color-bg-page (có bản .dark riêng); tailwind.css ánh xạ sang --color-primary... bằng @theme nên đổi thương hiệu chỉ sửa một file.
- WidgetWrapper.astro đặt khung chung cho mọi section: max-w-7xl, px-4 md:px-6, py-12 md:py-16 lg:py-20, scroll-mt-[72px] cho neo, hiệu ứng vào bằng motion-safe:md:intersect:animate-fade nên tôn trọng giảm chuyển động.
- Pricing.astro nhận giá dạng số hoặc {monthly, yearly}; chỉ khi có giá kép mới hiện nút chuyển tháng/năm (role=group, aria-pressed), cả hai giá đều render sẵn và CSS ẩn/hiện nên chạy được không JS.
- src/config.yaml tách metadata mặc định (title.template '%s — AstroWind', openGraph 1200x628, twitter summary\_large\_image) khỏi mã trang.

**Học được:**

- Dựng landing như mảng widget độc lập: mỗi section nhận title/subtitle/tagline/items qua props hoặc slot, bọc cùng một WidgetWrapper để nhịp dọc đồng đều.
- Chia token hai tầng: biến thương hiệu --aw-\* trong một component style, rồi map vào theme Tailwind; dark mode đổi giá trị biến chứ không viết lại lớp.
- Làm công tắc tháng/năm theo kiểu tăng cường dần: render cả hai giá, dùng data-active + CSS để hiện giá đang chọn.
- Đặt cấu hình site (tên, SEO, bật/tắt blog) vào một file YAML cho agent sửa thay vì rải trong trang.

**Cách áp dụng:** Đọc src/pages/homes/saas.astro, rồi WidgetWrapper.astro, Pricing.astro và CustomStyles.astro. Bắt chước thứ tự hero, bento tính năng, tích hợp, bước, giá, FAQ cho trang SaaS và khuôn widget-có-props cho mọi website marketing nhiều trang.

**Tránh/giới hạn:** Không chép ảnh Unsplash, logo/nhãn AstroWind hay chữ quảng cáo trong trang demo. License MIT (Copyright onWidget): giữ thông báo bản quyền nếu chép mã. Chưa chạy build; Astro v7 và Tailwind v4 theo README/package nên kiểm phiên bản khi áp dụng.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/pages/homes/saas.astro`, `src/components/ui/WidgetWrapper.astro`, `src/components/widgets/Pricing.astro`, `src/components/CustomStyles.astro`, `src/assets/styles/tailwind.css`, `src/config.yaml`, `LICENSE.md`.

## next-saas-stripe-starter (marketing lưới rail + trang giá có Stripe) (9/10)

**Là khuôn chuẩn cho:** khuôn trang marketing SaaS dạng giấy kẻ ô với thanh dọc (rail) và trang giá chuyển tháng/năm, giá lấy từ nhà thanh toán.

[liên kết](https://github.com/mickasmt/next-saas-stripe-starter) · `mickasmt/next-saas-stripe-starter` · license: MIT (LICENSE.md, Copyright 2023 mickasmt) · ★ 3.020 (2026-12-18) · đọc mã tại `c6df229a`

**Vì sao hay:**

- app/(marketing)/page.tsx chỉ ghép HeroStarter, StackMarquee, ModulesShowcase, WhyModular, ClosingCta; route group (marketing)/(app)/(auth)/(docs) tách bố cục từng vùng.
- components/marketing/grid-section.tsx là một băng toàn bề rộng giới hạn max-w-grid-width (--container-grid-width: 1080px trong app/globals.css) với hai rail border-x và lưới nền mờ dần bằng mask-[linear-gradient].
- components/marketing/pricing/data.ts chỉ chứa nội dung gói (key, features, highlighted); giá không đặt ở đây mà đọc từ Stripe, pricing-plans.tsx ẩn gói trả phí chưa có price.
- app/globals.css dùng token oklch (--background: oklch(1 0 0), --radius: 0.625rem) kèm bản .dark, và scale bán kính --radius-sm...--radius-4xl tính từ một --radius.
- components/marketing/reveal.tsx dùng IntersectionObserver (threshold 0.15) rồi chỉ gắn data-revealed một lần; nếu trình duyệt không hỗ trợ thì hiện thẳng.

**Học được:**

- Tách dữ liệu gói (đặc tính, nhãn nút) khỏi giá thật; giá lấy từ nguồn thanh toán để không lệch.
- Dựng nhịp trang bằng một thành phần băng/rail dùng lại, chỉ tham số lines/background thay đổi.
- Chia route group theo vùng: marketing, app, auth, docs, mỗi vùng một layout riêng.
- Chuyển động vào bằng một thành phần Reveal bọc ngoài, quan sát một lần, có lùi an toàn.

**Cách áp dụng:** Đọc app/(marketing)/page.tsx, grid-section.tsx, pricing/data.ts, pricing-plans.tsx, reveal.tsx và app/globals.css. Dùng khi dựng site SaaS cần trang giá thanh toán thật và giao diện kiểu lưới tối giản.

**Tránh/giới hạn:** Không chép logo, tên 'Satoshi' nếu không có giấy phép font, ảnh hay chữ quảng cáo; hơi nhiều nội dung Pro/placeholder TODO trong repo. License MIT, tên tác giả giữ trong LICENSE.md. Chưa kiểm hiển thị thực tế; chỉ đọc mã.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `app/(marketing)/page.tsx`, `components/marketing/grid-section.tsx`, `components/marketing/pricing/data.ts`, `components/marketing/pricing/pricing-plans.tsx`, `components/marketing/reveal.tsx`, `app/globals.css`, `config/nav.ts`.

## Next.js SaaS Starter (Vercel): landing kèm terminal động và trang giá Stripe (8/10)

**Là khuôn chuẩn cho:** khuôn trang chủ SaaS dev-tool: hero hai cột kèm khung terminal, ba cột tính năng, CTA và trang giá hai gói.

[liên kết](https://github.com/nextjs/saas-starter) · `nextjs/saas-starter` · license: MIT (LICENSE, Copyright 2025 Vercel) · ★ 16.299 (2026-12-18) · đọc mã tại `6e33e58b`

**Vì sao hay:**

- app/(dashboard)/page.tsx đi theo chuỗi hero (lưới lg:grid-cols-12, chữ col-span-6, terminal col-span-6), hàng tính năng lg:grid-cols-3, rồi khối CTA bg-gray-50.
- app/(dashboard)/terminal.tsx là thành phần client: 6 bước lệnh hiện lần lượt mỗi 500ms bằng setTimeout, nút copy có aria-label 'Copy to clipboard'.
- app/(dashboard)/pricing/page.tsx đặt revalidate = 3600 và đọc giá/sản phẩm từ Stripe qua Promise.all; thẻ giá chỉ có hai cột max-w-xl, mỗi gói có trialDays.
- app/globals.css đặt font Manrope và token shadcn dạng hsl(var(--...)) cộng --radius 0.5rem, có khối tương thích viền Tailwind v4.

**Học được:**

- Hero dev-tool: một bên lời hứa + một nút, bên kia là mô phỏng terminal (cài đặt) thay cho ảnh sản phẩm.
- Làm trang giá chỉ với hai gói, dữ liệu từ Stripe, cache theo giờ.
- Chỉ ba lợi ích dạng icon + tiêu đề + một câu mô tả, không quá tải.

**Cách áp dụng:** Đọc app/(dashboard)/page.tsx, terminal.tsx và pricing/page.tsx. Dùng cho landing công cụ lập trình/SaaS kỹ thuật cần trang chủ ngắn.

**Tránh/giới hạn:** Không chép logo Next.js/Vercel hay chữ demo. License MIT (Copyright 2025 Vercel). Chữ trên trang là demo; màu cam và bố cục khá mặc định. Chỉ đọc mã, chưa dựng.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `app/(dashboard)/page.tsx`, `app/(dashboard)/terminal.tsx`, `app/(dashboard)/pricing/page.tsx`, `app/(dashboard)/layout.tsx`, `app/globals.css`.

## shadcn-landing-page (leoMirandaa) - landing SaaS một trang (8/10)

**Là khuôn chuẩn cho:** khuôn trang chủ SaaS một trang dùng shadcn/ui: thanh điều hướng neo, hero hai cột, chuỗi section theo thứ tự cố định, bảng giá ba gói, FAQ

[liên kết](https://github.com/leoMirandaa/shadcn-landing-page) · `leoMirandaa/shadcn-landing-page` · license: MIT (LICENSE: Copyright (c) 2024 Leopoldo Miranda) · ★ 1.988 (2026-12-18) · đọc mã tại `ae3716db`

**Vì sao hay:**

- src/App.tsx ghép trang chỉ bằng danh sách section theo thứ tự: Navbar, Hero, Sponsors, About, HowItWorks, Features, Services, Cta, Testimonials, Team, Pricing, Newsletter, FAQ, Footer, ScrollToTop; mỗi section là một file riêng trong src/components nên thêm/bớt section rất rẻ.
- Token màu đi qua biến CSS HSL (tailwind.config.js ánh xạ primary, secondary, muted, accent, card... sang hsl(var(--...))) và bán kính qua --radius (lg = var(--radius), md = radius - 2px) nên đổi thương hiệu/dark mode chỉ cần sửa biến.
- Pricing.tsx tách dữ liệu (mảng pricingList 3 gói Free/Premium/Enterprise, cờ popular bằng enum PopularPlanType) khỏi bố cục lưới grid md:grid-cols-2 lg:grid-cols-3 gap-8; gói nổi bật chỉ khác bóng đổ và Badge 'Most popular'.
- Navbar.tsx dùng routeList các neo #features/#testimonials/#pricing/#faq, header sticky top-0 z-40 cao h-14, menu di động bằng Sheet; index.css đặt scroll-behavior smooth cho điều hướng neo.
- Hero.tsx: lưới lg:grid-cols-2, tiêu đề text-5xl md:text-6xl, chữ nhấn bằng bg-gradient-to-r + bg-clip-text, phụ đề text-muted-foreground; hiệu ứng nền .shadow trong index.css có biến thể theo breakpoint 1024px và 768px.

**Học được:**

- Dựng landing SaaS bằng một mảng section có thứ tự cố định (hero, logo đối tác, lợi ích, tính năng, quy trình, CTA, chứng thực, giá, bản tin, FAQ, footer), mỗi section một component.
- Giữ dữ liệu gói giá/tính năng thành mảng có kiểu ở đầu file component, UI chỉ map qua mảng.
- Đặt màu thương hiệu thành biến CSS HSL + ánh xạ vào Tailwind theme để hỗ trợ dark mode (darkMode: class) mà không đổi class từng nơi.
- Dùng neo #id + scroll-behavior smooth cho điều hướng một trang và container với padding 1.5rem, trần 1400px ở 2xl.

**Cách áp dụng:** Đọc src/App.tsx rồi src/components/Pricing.tsx và Hero.tsx; bắt chước thứ tự section, cách tách dữ liệu gói giá và ánh xạ token trong tailwind.config.js. Dùng cho trang giới thiệu SaaS/ứng dụng mới trên Vite hoặc Next.

**Tránh/giới hạn:** Không sao chép logo, icon (Icons.tsx), ảnh, văn bản Lorem ipsum hay tên thương hiệu trong demo. MIT (Copyright 2024 Leopoldo Miranda) yêu cầu giữ thông báo bản quyền khi dùng lại mã. Chưa kiểm khả năng truy cập chi tiết (aria/focus) ngoài các primitive shadcn; index.html chỉ có meta cơ bản và OG tĩnh, không có SEO theo trang.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/App.tsx`, `src/components/Pricing.tsx`, `src/components/Hero.tsx`, `src/components/Navbar.tsx`, `tailwind.config.js`, `src/index.css`, `index.html`, `LICENSE`.

## next-saas-starter (Blazity) - landing SaaS nhiều trang với styled-components (8/10)

**Là khuôn chuẩn cho:** khuôn trang SaaS nhiều trang (home, pricing, features, blog, contact) với theme sáng/tối bằng biến RGB và responsive bằng helper media()

[liên kết](https://github.com/Blazity/next-saas-starter) · `Blazity/next-saas-starter` · license: MIT (LICENSE: Copyright (c) 2021 Blazity) · ★ 1.706 (2026-12-18) · đọc mã tại `502d8f51`

**Vì sao hay:**

- components/GlobalStyles.tsx định nghĩa hai lớp theme .next-light-theme và .next-dark-theme bằng các biến dạng bộ ba RGB (--background, --primary: 22,115,255, --cardBackground, --navbarBackground, --errorColor...) để dùng rgb(var(--primary)) kèm độ trong suốt tuỳ ý.
- Cỡ chữ gốc dùng html { font-size: 62.5% } rồi giảm còn 60%, 55%, 50% theo màn hình nên toàn bộ kích thước viết theo rem dễ nhẩm (Hero.tsx: tiêu đề 7.2rem, còn 4.6rem ở <=tablet).
- Responsive qua helper media('<=desktop') / media('<=tablet') (utils/media.ts bọc css-in-js-media, ngưỡng mặc định tablet 768, desktop 1024) thay vì nhét media query rải rác.
- Thành phần lặp lại có API nhỏ: Button.tsx (prop transparent, hover scale 1.025), PricingCard.tsx (prop isOutlined làm thẻ nổi bật bằng scale 1.1 và var(--shadow-lg)), AutofitGrid, SectionTitle; views/PricingPage/PricingTablesSection.tsx ghép ba gói free/Starter/Premium từ chúng.
- Mỗi trang tách thư mục views/HomePage (Hero, Partners, Features, FeaturesGallery, Testimonials, ScrollableBlogPosts, Cta) và views/PricingPage (FaqSection, PricingTablesSection); pages/index.tsx đặt <title> từ EnvVars.SITE\_NAME + meta description; bài blog có StructuredDataHead và OpenGraphHead riêng.

**Học được:**

- Theme sáng/tối bằng biến RGB tách kênh để dùng rgb(var(--x) / alpha) và đổi toàn trang bằng một class gốc.
- Đặt html font-size 62.5% với bậc giảm theo breakpoint rồi viết mọi khoảng cách bằng rem.
- Gói giá là một thẻ có prop nổi bật (isOutlined) nhận giá làm children; trang giá chỉ là danh sách thẻ trong lưới tự co.
- Tách view theo trang (views/<Trang>/<Section>.tsx) và giữ pages/ mỏng chỉ lấy dữ liệu + ghép view, kèm head riêng cho SEO bài viết (OpenGraph + structured data).

**Cách áp dụng:** Đọc components/GlobalStyles.tsx, components/Button.tsx, components/PricingCard.tsx rồi views/HomePage/Hero.tsx. Bắt chước hệ biến theme, helper media và cấu trúc views/ khi dựng site SaaS bằng Next pages router + CSS-in-JS.

**Tránh/giới hạn:** Không sao chép các SVG minh hoạ lớn (HeroIllustation.tsx, NotFoundIllustration.tsx), logo, font Poppins theo điều khoản riêng, văn bản Lorem ipsum. MIT (Copyright 2021 Blazity) yêu cầu giữ thông báo bản quyền. styled-components và Pages Router là cách cũ; chưa kiểm khả năng chạy với Next/React phiên bản hiện tại và chưa kiểm a11y chi tiết.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `components/GlobalStyles.tsx`, `components/Button.tsx`, `components/PricingCard.tsx`, `views/HomePage/Hero.tsx`, `views/PricingPage/PricingTablesSection.tsx`, `pages/index.tsx`, `utils/media.ts`, `LICENSE`.

## startup-nextjs (NextJSTemplates) - template startup/SaaS Next.js App Router, Tailwind v4 (8/10)

**Là khuôn chuẩn cho:** khuôn trang chủ startup/SaaS nhiều trang (blog, đăng nhập, liên hệ) với token Tailwind v4 khai báo trong @theme và dữ liệu section tách sang file data

[liên kết](https://github.com/NextJSTemplates/startup-nextjs) · `NextJSTemplates/startup-nextjs` · license: MIT (LICENSE: Copyright (c) 2023 Next.js Templates) · ★ 1.690 (2026-12-18) · đọc mã tại `857b08bd`

**Vì sao hay:**

- src/styles/index.css dùng @theme của Tailwind v4: breakpoint tự đặt (xs 450, sm 575, md 768, lg 992, xl 1200, 2xl 1400) và bảng màu có tên theo vai trò (--color-primary: #4a6cf7, --color-dark, --color-body-color, --color-stroke-stroke) cùng bộ bóng (--shadow-one/two/three, --shadow-btn...).
- src/app/page.tsx ghép trang theo thứ tự ScrollUp, Hero, Features, Video, Brands, AboutSectionOne, AboutSectionTwo, Testimonials, Pricing, Blog, Contact và khai báo export const metadata (title, description) theo App Router.
- Nội dung lặp tách khỏi bố cục: Features/featuresData.tsx, Brands/brandsData.tsx, Blog/blogData.tsx, Header/menuData.tsx với kiểu ở src/types (feature.ts, brand.ts, blog.ts, menu.ts, testimonial.ts).
- Thành phần dùng lại: Common/SectionTitle.tsx (prop title, paragraph, width, center, mb) cho mọi section, Pricing/PricingBox.tsx nhận price, duration, packageName, subtitle và children là danh sách tính năng (OfferList).
- src/app/layout.tsx nạp font Inter qua next/font/google, bọc Providers (theme sáng/tối với class .dark), đặt Header/Footer/ScrollToTop một lần ở layout.

**Học được:**

- Khai báo breakpoint, màu theo vai trò và bóng trong @theme của Tailwind v4 thay vì tailwind.config.
- Mỗi section lấy dữ liệu từ file \*Data.tsx có kiểu; đổi nội dung không đụng bố cục.
- Một component SectionTitle dùng chung giữ nhịp tiêu đề (3xl/4xl/45px) cho cả trang.
- Bộ trang đi kèm kinh điển cho SaaS: about, blog, blog-details, blog-sidebar, contact, signin, signup, error.

**Cách áp dụng:** Đọc src/styles/index.css, src/app/page.tsx, rồi src/components/Pricing/PricingBox.tsx và Features/featuresData.tsx. Bắt chước cách khai báo token @theme và tách dữ liệu section cho site SaaS dùng Next App Router.

**Tránh/giới hạn:** Không sao chép các SVG lớn nhúng trong featuresData.tsx/PricingBox.tsx, logo, ảnh và văn bản Lorem ipsum; MIT (Copyright 2023 Next.js Templates) yêu cầu giữ thông báo bản quyền. Màu body-color #788293 trên nền sáng chưa kiểm tương phản; layout.tsx có 'use client' ở gốc nên mất lợi thế metadata/server component; không thấy alt/aria chi tiết ở các file đã đọc.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/styles/index.css`, `src/app/page.tsx`, `src/app/layout.tsx`, `src/components/Pricing/PricingBox.tsx`, `src/components/Features/featuresData.tsx`, `src/components/Common/SectionTitle.tsx`, `LICENSE`.

## ScrewFast - template Astro + Tailwind v4 (landing, blog, sản phẩm, docs, đa ngôn ngữ) (8/10)

**Là khuôn chuẩn cho:** khuôn website giới thiệu sản phẩm/dịch vụ dạng nhiều trang trên Astro: bộ section tách theo nhóm, nội dung ở content collection và bảng copy i18n en/fr, SEO đầy đủ

[liên kết](https://github.com/mearashadowfax/ScrewFast) · `mearashadowfax/ScrewFast` · license: MIT (LICENSE: Copyright (c) 2024 Emil Gulamov) · ★ 1.457 (2026-12-18) · đọc mã tại `66e19905`

**Vì sao hay:**

- src/components chia theo nhóm: sections/ (landing, features, pricing, testimonials, navbar&footer, misc) và ui/ (buttons, cards, blocks, forms, links, avatars); src/views có một HomeView/ProductView/BlogPostView... cho mỗi tuyến và pages/ chỉ là vỏ mỏng, theo AI\_GUIDE.md.
- src/content.config.ts định nghĩa collection products bằng zod (title, description, main.imgCard/imgMain với image(), tabs, descriptionList, specifications, tableData tuỳ chọn) nên frontmatter được kiểm kiểu lúc build.
- src/components/Meta.astro phát canonical, các thẻ alternate hreflang, og:locale/og:image 1200x600 và JSON-LD từ buildPageMetadata() trong src/utils/metadata.ts; src/middleware.ts gắn locale và bảng copy (en.ts định nghĩa kiểu, fr.ts phải khớp) vào Astro.locals.
- src/assets/styles/global.css khai báo @theme của Tailwind v4 với thang màu OKLCH (gray-50..950, indigo-50..) và nạp plugin forms/typography; dữ liệu giá nằm ở src/data\_files/pricing.json (starterKit, professionalToolbox: price, cents, billingFrequency, features) có bản fr/.
- AI\_GUIDE.md ghi bảng alias đường dẫn (@components, @data, @views, @utils...) và luật 'không parse /fr từ pathname' dành cho agent, một khuôn tài liệu hoá cấu trúc cho AI.

**Học được:**

- Tách sections/ (khối trang) và ui/ (nguyên tử) rồi dùng views/ theo tuyến để cùng một giao diện phục vụ nhiều locale.
- Gom mọi chuỗi giao diện vào bảng copy có kiểu (en.ts là nguồn kiểu, fr.ts phải khớp, astro check bắt thiếu).
- Dùng content collection có schema zod cho sản phẩm/blog/insight thay vì frontmatter tự do.
- Sinh toàn bộ <head> (canonical, hreflang, OG, JSON-LD) từ một hàm buildPageMetadata rồi một component Meta.

**Cách áp dụng:** Đọc AI\_GUIDE.md, src/content.config.ts, src/components/Meta.astro, src/utils/metadata.ts, src/assets/styles/global.css. Bắt chước tổ chức thư mục, schema collection và chuỗi SEO/i18n khi dựng site marketing nhiều trang bằng Astro.

**Tránh/giới hạn:** Không sao chép logo/BrandLogo.astro, ảnh Unsplash, tên thương hiệu ScrewFast và nội dung demo; MIT (Copyright 2024 Emil Gulamov) yêu cầu giữ thông báo bản quyền. Có dùng Preline UI, Starlight, Lenis, GSAP với license riêng, cần kiểm từng cái. Chưa kiểm chạy được/hiển thị thực tế và chưa kiểm a11y từng component.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AI_GUIDE.md`, `src/content.config.ts`, `src/components/Meta.astro`, `src/utils/metadata.ts`, `src/middleware.ts`, `src/assets/styles/global.css`, `src/data_files/pricing.json`, `astro.config.mjs`, `LICENSE`.

## CMSaasStarter (SvelteKit + DaisyUI: bảng giá và blog nhẹ) (7/10)

**Là khuôn chuẩn cho:** khuôn trang SaaS nhẹ bằng SvelteKit: navbar daisyUI, bảng giá điều khiển bằng dữ liệu, blog danh sách khai báo trong một file.

[liên kết](https://github.com/scosman/CMSaasStarter) · `scosman/CMSaasStarter` · license: MIT (LICENSE, Copyright 2023 Steve Cosman) · ★ 2.374 (2026-12-18) · đọc mã tại `2e61406c`

**Vì sao hay:**

- src/app.css khai báo theme daisyUI tùy biến 'saasstartertheme' (--color-primary #180042, --color-accent #db2777) và tắt toàn bộ theme khác bằng themes: false, nên toàn site đổi màu từ một chỗ.
- src/routes/(marketing)/pricing/pricing\_plans.ts là mảng dữ liệu (id, price, priceIntervalName, features, stripe\_price\_id); pricing\_module.svelte chỉ lặp qua mảng và nhận highlightedPlanId, currentPlanId, callToAction làm props.
- pricing\_module.svelte xử lý ba trạng thái nút: gói hiện tại (Current Plan, không bấm được), gói khác (link subscribe) và gói free, dùng chung một thẻ card min-w-[260px] max-w-[310px].
- src/routes/(marketing)/+layout.svelte: navbar có menu ngang từ sm và dropdown tay cầm cho di động, kèm aria-label cho nút tìm kiếm.
- blog/posts.ts là danh sách bài (title, description, link, date) có ngày YYYY-MM-DD và parsedDate, chỉ thêm một dòng cho mỗi trang.

**Học được:**

- Cho bảng giá điều khiển bằng mảng dữ liệu và một module hiển thị nhận trạng thái gói qua props.
- Đặt theme một nơi (app.css) thay vì rải màu trong từng trang.
- Với site nhỏ, danh sách blog có thể là một mảng cộng thêm route cho mỗi bài, kèm rss.xml.

**Cách áp dụng:** Đọc src/app.css, pricing/pricing\_plans.ts, pricing/pricing\_module.svelte và (marketing)/+layout.svelte. Dùng cho site SaaS nhỏ cần bảng giá có trạng thái gói hiện tại và theme daisyUI.

**Tránh/giới hạn:** Không chép logo, tên và nội dung demo. License MIT. Giao diện khá đơn giản; chưa đọc trang landing +page.svelte và phần account kỹ; ID giá Stripe trong repo là dữ liệu demo, không dùng.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/app.css`, `src/routes/(marketing)/pricing/pricing_plans.ts`, `src/routes/(marketing)/pricing/pricing_module.svelte`, `src/routes/(marketing)/+layout.svelte`, `src/routes/(marketing)/blog/posts.ts`, `src/config.ts`.

## Next.js Landing Page Starter (landing một trang tối giản) (6/10)

**Là khuôn chuẩn cho:** khuôn trang landing sản phẩm một trang tối giản: hero, logo đối tác, hàng tính năng ảnh trái/phải đan xen, banner CTA, footer.

[liên kết](https://github.com/ixartz/Next-JS-Landing-Page-Starter-Template) · `ixartz/Next-JS-Landing-Page-Starter-Template` · license: MIT (LICENSE, Copyright 2026 Rem W.) · ★ 2.140 (2026-12-18) · đọc mã tại `cd6694e6`

**Vì sao hay:**

- src/templates/Base.tsx là toàn bộ trang: Meta, Hero, Sponsors, VerticalFeatures, Banner, Footer; mỗi section một file trong src/templates nên dễ thêm/bớt.
- src/layout/Section.tsx đặt nhịp chung: mx-auto max-w-screen-lg px-3 py-16 và tiêu đề căn giữa (text-4xl font-bold) kèm mô tả text-xl.
- src/feature/VerticalFeatureRow.tsx đảo hàng ảnh/chữ bằng cờ reverse (flex-row-reverse), chia 50/50 từ breakpoint sm, ảnh luôn có prop imageAlt bắt buộc.
- tailwind.config.js định thang màu primary 100-900 (primary-500 #03A9F4) và cỡ chữ 6xl 4rem; Button.tsx chỉ có hai kích cỡ (btn-base/btn-xl) và một biến thể màu.
- src/layout/Meta.tsx gom charset, viewport, favicon 16/32, apple-touch-icon và next-seo (title, description, openGraph locale) từ AppConfig.

**Học được:**

- Giữ landing nhỏ: một file ghép section + mỗi section một thành phần thuần props, nội dung cấu hình ở AppConfig.
- Dùng một bọc Section (rộng tối đa, padding dọc, khối tiêu đề tùy chọn) cho mọi section để nhịp nhất quán.
- Hàng tính năng đan xen trái/phải bằng một cờ boolean thay vì hai thành phần.
- Màu thương hiệu là thang 9 bậc trong Tailwind config; nút dùng bậc 500 và hover 600.

**Cách áp dụng:** Đọc src/templates/Base.tsx, src/layout/Section.tsx, src/feature/VerticalFeatureRow.tsx, tailwind.config.js. Dùng làm khung nhanh cho landing sản phẩm/dịch vụ nhỏ; chỉ thêm section khi có nội dung thật.

**Tránh/giới hạn:** Không chép chữ lorem, logo, ảnh hay nội dung thương hiệu của tác giả. License MIT (Copyright Rem W.). Rất tối giản: không có bảng giá, FAQ, dark mode, i18n; Next.js pages router kiểu cũ và styled-jsx trong Button nên không bắt chước khi dùng App Router.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `src/templates/Base.tsx`, `src/layout/Section.tsx`, `src/feature/VerticalFeatureRow.tsx`, `src/button/Button.tsx`, `src/layout/Meta.tsx`, `src/hero/HeroOneButton.tsx`, `src/cta/CTABanner.tsx`, `tailwind.config.js`, `src/utils/AppConfig.ts`.
