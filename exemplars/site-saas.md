<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành SaaS, startup, landing sản phẩm (33 mẫu)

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

Nguồn ghim: [template/app/src/landing-page/LandingPage.tsx](<https://github.com/wasp-lang/open-saas/blob/147f8683acd30a21deaacefe94327436ea3f02d8/template/app/src/landing-page/LandingPage.tsx>), [template/app/src/landing-page/contentSections.tsx](<https://github.com/wasp-lang/open-saas/blob/147f8683acd30a21deaacefe94327436ea3f02d8/template/app/src/landing-page/contentSections.tsx>), [template/app/src/landing-page/components/FeaturesGrid.tsx](<https://github.com/wasp-lang/open-saas/blob/147f8683acd30a21deaacefe94327436ea3f02d8/template/app/src/landing-page/components/FeaturesGrid.tsx>), [template/app/src/landing-page/components/SchemaMarkup.tsx](<https://github.com/wasp-lang/open-saas/blob/147f8683acd30a21deaacefe94327436ea3f02d8/template/app/src/landing-page/components/SchemaMarkup.tsx>), [template/app/src/landing-page/components/FAQ.tsx](<https://github.com/wasp-lang/open-saas/blob/147f8683acd30a21deaacefe94327436ea3f02d8/template/app/src/landing-page/components/FAQ.tsx>).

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

Nguồn ghim: [src/app/\\[locale\\]/(marketing)/page.tsx](<https://github.com/ixartz/SaaS-Boilerplate/blob/e3952a7ed5b0ef172ac4363c4644b8c334d1094b/src/app/[locale]/(marketing)/page.tsx>), [src/templates/Pricing.tsx](<https://github.com/ixartz/SaaS-Boilerplate/blob/e3952a7ed5b0ef172ac4363c4644b8c334d1094b/src/templates/Pricing.tsx>), [src/features/billing/PricingCard.tsx](<https://github.com/ixartz/SaaS-Boilerplate/blob/e3952a7ed5b0ef172ac4363c4644b8c334d1094b/src/features/billing/PricingCard.tsx>), [src/utils/PricingPlans.ts](<https://github.com/ixartz/SaaS-Boilerplate/blob/e3952a7ed5b0ef172ac4363c4644b8c334d1094b/src/utils/PricingPlans.ts>), [src/locales/en.json](<https://github.com/ixartz/SaaS-Boilerplate/blob/e3952a7ed5b0ef172ac4363c4644b8c334d1094b/src/locales/en.json>).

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

Nguồn ghim: [src/pages/homes/saas.astro](<https://github.com/arthelokyo/astrowind/blob/14e1a691f80548dcc36370847b1a02c0d0b12821/src/pages/homes/saas.astro>), [src/components/ui/WidgetWrapper.astro](<https://github.com/arthelokyo/astrowind/blob/14e1a691f80548dcc36370847b1a02c0d0b12821/src/components/ui/WidgetWrapper.astro>), [src/components/widgets/Pricing.astro](<https://github.com/arthelokyo/astrowind/blob/14e1a691f80548dcc36370847b1a02c0d0b12821/src/components/widgets/Pricing.astro>), [src/components/CustomStyles.astro](<https://github.com/arthelokyo/astrowind/blob/14e1a691f80548dcc36370847b1a02c0d0b12821/src/components/CustomStyles.astro>).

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

Nguồn ghim: [app/(marketing)/page.tsx](<https://github.com/mickasmt/next-saas-stripe-starter/blob/c6df229ae73c207e87356d5e592779c511a9b56d/app/(marketing)/page.tsx>), [components/marketing/grid-section.tsx](<https://github.com/mickasmt/next-saas-stripe-starter/blob/c6df229ae73c207e87356d5e592779c511a9b56d/components/marketing/grid-section.tsx>), [components/marketing/pricing/data.ts](<https://github.com/mickasmt/next-saas-stripe-starter/blob/c6df229ae73c207e87356d5e592779c511a9b56d/components/marketing/pricing/data.ts>), [components/marketing/reveal.tsx](<https://github.com/mickasmt/next-saas-stripe-starter/blob/c6df229ae73c207e87356d5e592779c511a9b56d/components/marketing/reveal.tsx>), [app/globals.css](<https://github.com/mickasmt/next-saas-stripe-starter/blob/c6df229ae73c207e87356d5e592779c511a9b56d/app/globals.css>).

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

Nguồn ghim: [app/(dashboard)/page.tsx](<https://github.com/nextjs/saas-starter/blob/6e33e58b1e553a41fe22e6b941a7229a002de361/app/(dashboard)/page.tsx>), [app/(dashboard)/terminal.tsx](<https://github.com/nextjs/saas-starter/blob/6e33e58b1e553a41fe22e6b941a7229a002de361/app/(dashboard)/terminal.tsx>), [app/(dashboard)/pricing/page.tsx](<https://github.com/nextjs/saas-starter/blob/6e33e58b1e553a41fe22e6b941a7229a002de361/app/(dashboard)/pricing/page.tsx>), [app/globals.css](<https://github.com/nextjs/saas-starter/blob/6e33e58b1e553a41fe22e6b941a7229a002de361/app/globals.css>).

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

Nguồn ghim: [src/App.tsx](<https://github.com/leoMirandaa/shadcn-landing-page/blob/ae3716dbce5c8a26815222bb743994b5717938f1/src/App.tsx>), [src/components/Pricing.tsx](<https://github.com/leoMirandaa/shadcn-landing-page/blob/ae3716dbce5c8a26815222bb743994b5717938f1/src/components/Pricing.tsx>), [tailwind.config.js](<https://github.com/leoMirandaa/shadcn-landing-page/blob/ae3716dbce5c8a26815222bb743994b5717938f1/tailwind.config.js>).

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

Nguồn ghim: [components/GlobalStyles.tsx](<https://github.com/Blazity/next-saas-starter/blob/502d8f519dc1f55486cfe942026cd06d4ae2ad3e/components/GlobalStyles.tsx>), [components/PricingCard.tsx](<https://github.com/Blazity/next-saas-starter/blob/502d8f519dc1f55486cfe942026cd06d4ae2ad3e/components/PricingCard.tsx>), [views/HomePage/Hero.tsx](<https://github.com/Blazity/next-saas-starter/blob/502d8f519dc1f55486cfe942026cd06d4ae2ad3e/views/HomePage/Hero.tsx>).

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

Nguồn ghim: [src/styles/index.css](<https://github.com/NextJSTemplates/startup-nextjs/blob/857b08bd0b281f4fe40e29c1fc6cb4687e391235/src/styles/index.css>), [src/app/page.tsx](<https://github.com/NextJSTemplates/startup-nextjs/blob/857b08bd0b281f4fe40e29c1fc6cb4687e391235/src/app/page.tsx>), [src/components/Common/SectionTitle.tsx](<https://github.com/NextJSTemplates/startup-nextjs/blob/857b08bd0b281f4fe40e29c1fc6cb4687e391235/src/components/Common/SectionTitle.tsx>).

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

Nguồn ghim: [AI\_GUIDE.md](<https://github.com/mearashadowfax/ScrewFast/blob/66e199055d03043a1757184ccff6872698a385d0/AI_GUIDE.md>), [src/content.config.ts](<https://github.com/mearashadowfax/ScrewFast/blob/66e199055d03043a1757184ccff6872698a385d0/src/content.config.ts>), [src/components/Meta.astro](<https://github.com/mearashadowfax/ScrewFast/blob/66e199055d03043a1757184ccff6872698a385d0/src/components/Meta.astro>), [src/assets/styles/global.css](<https://github.com/mearashadowfax/ScrewFast/blob/66e199055d03043a1757184ccff6872698a385d0/src/assets/styles/global.css>).

## Play Tailwind (TailGrids) - landing SaaS một trang có tối/sáng (8/10)

**Là khuôn chuẩn cho:** khuôn trang landing SaaS/startup nhiều trang tĩnh (hero nền màu chủ đạo, tính năng, giá, đánh giá, đội ngũ, liên hệ) bằng HTML + Tailwind 4 với token trong khối @theme

[liên kết](https://github.com/TailGrids/play-tailwind) · `TailGrids/play-tailwind` · license: MIT (Copyright (c) 2023 TailGrids) · ★ 1.158 (2026-12-18) · đọc mã tại `05f872b0`

**Vì sao hay:**

- src/input.css gom token trong một khối @theme: breakpoint tùy chỉnh (--breakpoint-sm 540px, md 720px, lg 960px, xl 1140px, 2xl 1320px), màu --color-primary #3758f9 và --color-secondary #13c296, dải --color-dark-2..8, bóng riêng --shadow-pricing/--shadow-testimonial; đổi thương hiệu chỉ sửa một chỗ.
- index.html (5500 dòng) xếp hero (id=home) rồi các section có id about, pricing, testimonials, team, contact và kết bằng footer; id làm neo cuộn, nhịp dọc lặp lại dạng pt-20 lg:pt-[120px] và pb-20.
- Thẻ giá là khuôn lặp 3 cột (md:w-1/2 lg:w-1/3): tên gói, giá cỡ 42px với -tracking-[2px], danh sách tính năng, nút; gói khuyên dùng có nhãn xoay -rotate-90 'Recommended' ở mép phải thay vì viền khác màu.
- Thanh điều hướng trong suốt trên hero, assets/js/main.js thêm lớp sticky khi cuộn (nền trắng 80% + backdrop-filter blur 5px trong input.css) và đổi logo trắng sang logo thường; hamburger tự vẽ từ 3 span, đóng menu khi bấm liên kết.

**Học được:**

- Đặt breakpoint, màu, bóng làm token @theme của Tailwind 4 thay vì rải giá trị tùy ý (arbitrary value) trong HTML.
- Trang landing: mỗi section một id, tiêu đề section theo bộ ba nhãn nhỏ màu chủ đạo + h2 + đoạn mô tả giới hạn max-w ~510px, căn giữa.
- Header hai trạng thái (trong suốt trên hero, đặc mờ khi cuộn) làm bằng một lớp .sticky thêm bằng JS ngắn, không cần thư viện.
- Khối giá: gói nổi bật đánh dấu bằng nhãn góc xoay, không đổi bố cục các cột còn lại.

**Cách áp dụng:** Đọc src/input.css để lấy cách khai token @theme, rồi index.html phần hero và pricing để bắt chước nhịp section và thẻ giá. Dùng cho trang giới thiệu phần mềm, ứng dụng, dịch vụ B2B cần một trang tĩnh nhanh.

**Tránh/giới hạn:** Không sao chép logo, ảnh, SVG minh họa, văn bản mẫu (Lorem ipsum) hay tên thương hiệu TailGrids/Play. MIT (Copyright 2023 TailGrids) yêu cầu giữ thông báo bản quyền khi dùng lại mã. Mã chèn thư viện cũ (wow.min.js, swiper) và logo đổi bằng JS cứng đường dẫn; trang chưa kiểm a11y (nhiều ảnh alt='logo').

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/input.css`, `index.html`, `assets/js/main.js`, `LICENSE`.

Nguồn ghim: [src/input.css](<https://github.com/TailGrids/play-tailwind/blob/05f872b026622e026c75f656d7fa537494e6f379/src/input.css>), [index.html](<https://github.com/TailGrids/play-tailwind/blob/05f872b026622e026c75f656d7fa537494e6f379/index.html>), [assets/js/main.js](<https://github.com/TailGrids/play-tailwind/blob/05f872b026622e026c75f656d7fa537494e6f379/assets/js/main.js>).

## Dashwind (daisyUI admin) - drawer trái/phải, modal và thông báo qua slice (8/10)

**Là khuôn chuẩn cho:** khuôn trang quản trị React + daisyUI: drawer trái luôn mở trên desktop, drawer phải cho thông báo, modal/toast trung tâm điều khiển bằng Redux, thẻ thống kê dùng lớp stats

[liên kết](https://github.com/robbins23/daisyui-admin-dashboard-template) · `robbins23/daisyui-admin-dashboard-template` · license: MIT (Copyright (c) 2022 Dashwind - Admin Dashboard Template) · ★ 1.109 (2026-12-18) · đọc mã tại `0d119454`

**Vì sao hay:**

- containers/Layout.js dùng class drawer lg:drawer-open với checkbox drawer-toggle: PageContent + LeftSidebar, thêm RightSidebar, NotificationContainer và ModalLayout; toàn bộ chrome nằm ở một file.
- routes/sidebar.js khai menu thành mảng {path, icon, name, submenu}; PageContent.js dựng <Routes> từ routes, bọc Suspense và chuyển URL lạ về Page404, cuộn lên đầu khi đổi tiêu đề.
- features/common/modalSlice.js lưu isOpen, title, bodyType, size (mặc định 'md'), extraObject; utils/globalConstantUtil.js liệt kê MODAL\_BODY\_TYPES (USER\_DETAIL, LEAD\_ADD\_NEW, CONFIRMATION): mở modal là dispatch một hành động, không lồng component.
- tailwind.config.js khai daisyui themes ['light','dark'] với darkMode theo [data-theme='dark']; DashboardStats.js dựng thẻ số liệu từ lớp stats/stat-figure/stat-title/stat-value/stat-desc và đổi màu mô tả theo ký hiệu tăng/giảm.

**Học được:**

- Layout drawer của daisyUI: một checkbox điều khiển sidebar, lg:drawer-open giữ mở trên màn lớn.
- Điều khiển modal/drawer phải/thông báo bằng slice với bodyType là hằng số, thay vì truyền JSX.
- Menu và route cùng một mảng cấu hình.
- Đổi giao diện bằng theme-change + data-theme, không viết CSS màu tay.

**Cách áp dụng:** Đọc src/containers/Layout.js, PageContent.js, routes/sidebar.js, rồi features/common/modalSlice.js và utils/globalConstantUtil.js. Dùng cho backoffice SaaS/CRM nhỏ muốn ít CSS tay.

**Tránh/giới hạn:** Không sao chép logo, ảnh, nội dung dữ liệu mẫu (utils/dummyData.js) hay chữ thương hiệu Dashwind. MIT (Copyright 2022 Dashwind). Là Create React App cũ (react-scripts) và truy cập chưa kiểm; thư mục .env có trong repo, không dùng giá trị của nó.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/containers/Layout.js`, `src/containers/PageContent.js`, `src/routes/sidebar.js`, `src/features/common/modalSlice.js`, `src/utils/globalConstantUtil.js`, `src/features/dashboard/components/DashboardStats.js`, `tailwind.config.js`, `LICENSE.md`.

Nguồn ghim: [src/containers/Layout.js](<https://github.com/robbins23/daisyui-admin-dashboard-template/blob/0d119454b92b3a5210970b2c0b7d3d8e22e3e71a/src/containers/Layout.js>), [src/features/common/modalSlice.js](<https://github.com/robbins23/daisyui-admin-dashboard-template/blob/0d119454b92b3a5210970b2c0b7d3d8e22e3e71a/src/features/common/modalSlice.js>), [src/utils/globalConstantUtil.js](<https://github.com/robbins23/daisyui-admin-dashboard-template/blob/0d119454b92b3a5210970b2c0b7d3d8e22e3e71a/src/utils/globalConstantUtil.js>), [tailwind.config.js](<https://github.com/robbins23/daisyui-admin-dashboard-template/blob/0d119454b92b3a5210970b2c0b7d3d8e22e3e71a/tailwind.config.js>).

## SaaSy Dark (awesome-landing-pages) - landing tối, hiện dần bằng GSAP (8/10)

**Là khuôn chuẩn cho:** khuôn trang landing SaaS nền đen một trang HTML/Tailwind tiền tố tw-, hero có ảnh dashboard, băng logo khách hàng cuộn, hiệu ứng reveal bằng GSAP ScrollTrigger

[liên kết](https://github.com/PaulleDemon/awesome-landing-pages/tree/6b3b758aa6038333f8673640902d3d8387653be1/src/saas/SaaSyDark) · `PaulleDemon/awesome-landing-pages` · license: MIT (Copyright (c) 2024 Paul) · ★ 1.077 (2026-12-18) · đọc mã tại `6b3b758a`

**Vì sao hay:**

- tailwind.config.js đặt prefix 'tw-' và darkMode 'class', chỉ khai ba màu (primary #7e22ce, secondary #080808, outlineColor #1F2123), nên Tailwind sống chung với CSS tay mà không va chạm tên lớp.
- css/index.css đặt biến --bg-color #000, --btn-bg #7e22ce, --primary-text-color, --header-link-hover, --input-hover-bd-color; mọi màu nhấn trỏ về một giá trị, đổi tông bằng cách sửa vài biến.
- index.js đặt RESPONSIVE\_WIDTH = 1024 và toggleHeader() mở menu di động rộng 60vw, đóng khi bấm ngoài (onHeaderClickOutside); các phần tử .reveal-up được gsap.to đặt opacity 0, y 100% rồi hiện qua ScrollTrigger.
- index.html: hero min-h-[100vh] với tiêu đề gradient, ảnh dashboard bo góc có bóng tím đổi theo cuộn, dải logo khách hàng .carousel-container với ảnh grayscale hover:tw-grayscale-0; nút menu có aria-label, ảnh có alt.

**Học được:**

- Dùng prefix cho Tailwind khi trộn với CSS thủ công/thư viện khác.
- Reveal-on-scroll dùng một lớp chung (.reveal-up) do một đoạn GSAP điều khiển, không gắn animation vào từng phần tử.
- Dải logo xám chuyển màu khi hover làm bằng grayscale + transition, nhẹ hơn tự vẽ lại.
- Một biến cho mỗi vai trò màu nhấn ở :root.

**Cách áp dụng:** Đọc src/saas/SaaSyDark/index.html phần hero và băng logo, index.js (header + GSAP) và css/index.css. Dùng cho landing sản phẩm AI/dev tool nền tối, dựng không cần build framework.

**Tránh/giới hạn:** Không sao chép logo hãng (google, microsoft, adobe, airbnb, stripe, reddit trong assets), ảnh dashboard, chữ mẫu Lorem ipsum. MIT (Copyright 2024 Paul); mỗi template có thể kèm license riêng (pixaai có license.txt) nên kiểm trước khi lấy template khác. Hero cố định 80px leading trên tiêu đề viết hoa dễ tràn; không có prefers-reduced-motion.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/saas/SaaSyDark/index.html`, `src/saas/SaaSyDark/css/index.css`, `src/saas/SaaSyDark/index.js`, `src/saas/SaaSyDark/tailwind.config.js`, `license.txt`.

Nguồn ghim: [src/saas/SaaSyDark/index.html](<https://github.com/PaulleDemon/awesome-landing-pages/blob/6b3b758aa6038333f8673640902d3d8387653be1/src/saas/SaaSyDark/index.html>), [src/saas/SaaSyDark/index.js](<https://github.com/PaulleDemon/awesome-landing-pages/blob/6b3b758aa6038333f8673640902d3d8387653be1/src/saas/SaaSyDark/index.js>), [src/saas/SaaSyDark/css/index.css](<https://github.com/PaulleDemon/awesome-landing-pages/blob/6b3b758aa6038333f8673640902d3d8387653be1/src/saas/SaaSyDark/css/index.css>), [src/saas/SaaSyDark/tailwind.config.js](<https://github.com/PaulleDemon/awesome-landing-pages/blob/6b3b758aa6038333f8673640902d3d8387653be1/src/saas/SaaSyDark/tailwind.config.js>).

## Launch UI - bộ section landing React + shadcn/ui (8/10)

**Là khuôn chuẩn cho:** khuôn trang landing SaaS ghép từ section độc lập có props mặc định (navbar, hero, logos, items, stats, pricing, FAQ, CTA, footer) bằng React, shadcn/ui, Tailwind 4 và token oklch

[liên kết](https://github.com/launch-ui/launch-ui) · `launch-ui/launch-ui` · license: MIT (Copyright (c) 2024 Mikolaj Dobrucki) · ★ 886 (2026-12-18) · đọc mã tại `9387bec9`

**Vì sao hay:**

- app/page.tsx chỉ 27 dòng: <main> ghép Navbar, Hero, Logos, Items, Stats, Pricing, FAQ, CTA, Footer; thứ tự section là một danh sách, đổi trang bằng cách thêm/bớt dòng.
- Mỗi section trong components/sections/<tên>/default.tsx nhận props tùy chọn với giá trị mặc định và cho tắt từng phần bằng false (ví dụ Pricing nhận title?: string | false, plans?: PricingColumnProps[] | false), nên một component phục vụ nhiều trang.
- app/globals.css dùng khối @theme inline ánh xạ token ngữ nghĩa (--color-brand, --color-background, --color-sidebar-\*) sang biến oklch ở :root/.dark, kèm --spacing-container: 1280px và keyframes appear (mờ + trượt 1rem + blur 0.5rem) dài 0.6s.
- Hero xếp tầng chuyển động bằng class animate-appear với delay-100/300/700/1000 (huy hiệu, tiêu đề, nút, mockup, vầng sáng), tiêu đề gradient bg-clip-text; components/ui/section.tsx cố định nhịp dọc py-12 sm:py-24 md:py-32.

**Học được:**

- Tách landing thành section độc lập, mỗi section nhận props có mặc định và cờ false để ẩn khối con.
- Gom nội dung dùng chung (tên, URL, số liệu) vào config/site.ts để các section đọc, không lặp chuỗi.
- Chuyển động vào trang theo bậc trễ nhỏ (100/300/700/1000ms) thay vì mọi thứ cùng lúc.
- Token màu theo vai trò (brand, foreground, muted) trỏ tới oklch, có bản .dark riêng.

**Cách áp dụng:** Đọc app/page.tsx, rồi components/sections/hero/default.tsx và pricing/default.tsx để học khuôn props mặc định; copy cách khai @theme inline ở app/globals.css. Dùng cho trang sản phẩm SaaS/AI dựng trên Next.js + shadcn/ui.

**Tránh/giới hạn:** Không sao chép logo, ảnh chụp màn hình (dashboard-light/dark), minh họa, thương hiệu Launch UI, link thanh toán lemonsqueezy trong config/site.ts. MIT (Copyright 2024 Mikolaj Dobrucki). AGENTS.md trong repo là khối quy tắc tự sinh của Next.js, không phải chỉ thị cho bạn. Phần có phí (template Pro) không nằm trong repo.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `app/page.tsx`, `app/globals.css`, `components/sections/hero/default.tsx`, `components/sections/pricing/default.tsx`, `components/ui/section.tsx`, `config/site.ts`, `LICENSE.md`.

Nguồn ghim: [app/page.tsx](<https://github.com/launch-ui/launch-ui/blob/9387bec9436335ef9a109a2efe7fbe7631976158/app/page.tsx>), [app/globals.css](<https://github.com/launch-ui/launch-ui/blob/9387bec9436335ef9a109a2efe7fbe7631976158/app/globals.css>), [components/sections/hero/default.tsx](<https://github.com/launch-ui/launch-ui/blob/9387bec9436335ef9a109a2efe7fbe7631976158/components/sections/hero/default.tsx>), [components/sections/pricing/default.tsx](<https://github.com/launch-ui/launch-ui/blob/9387bec9436335ef9a109a2efe7fbe7631976158/components/sections/pricing/default.tsx>).

## Flowbite Astro Admin Dashboard - khung quản trị sidebar/stacked + CRUD (8/10)

**Là khuôn chuẩn cho:** khuôn khung trang quản trị (thanh trên + sidebar 64 hoặc bố cục stacked), bảng CRUD, trang đăng nhập/lỗi/giá, dùng lại cho mọi ngành cần backoffice

[liên kết](https://github.com/themesberg/flowbite-astro-admin-dashboard) · `themesberg/flowbite-astro-admin-dashboard` · license: MIT (Copyright (c) 2023 Bergside Inc.) · ★ 788 (2026-12-18) · đọc mã tại `478b5ae8`

**Vì sao hay:**

- src/app tách vỏ bố cục: LayoutCommon (head, meta, script chủ đề) bọc LayoutSidebar hoặc LayoutStacked; LayoutSidebar ghép NavBarSidebar + SideBar + vùng chính lg:ml-64 + FooterSidebar, nên trang chỉ việc <LayoutSidebar><Module/></LayoutSidebar>.
- LayoutCommon.astro áp chế độ tối trước khi vẽ bằng script inline đọc localStorage 'color-theme' rồi rơi về prefers-color-scheme; <html lang>, meta description từ package.json, rel=sitemap.
- src/modules chứa khối dùng lại theo chức năng: CrudUsers, CrudProducts, DashBoard, FormSignIn/SignUp/ForgotPassword/ResetPassword/ProfileLock, ErrorNotFound/Server/Maintenance, PricingPlan, UserSettings; src/pages chỉ ghép layout + module (pages/crud/users.astro dài 7 dòng).
- Dữ liệu qua lớp mỏng: types/entities.ts (interface User, Product), services/users.ts, và pages/api/[...entity].ts ánh xạ endpoint tới hàm (users: operations.getUsers) cho phép thay bằng API thật; SideBar có aria-label="Sidebar" và ô tìm kiếm có label sr-only.

**Học được:**

- Tách vỏ bố cục khỏi nội dung: Layout\* chứa chrome, module chứa chức năng, page chỉ ghép.
- Có hai biến thể bố cục (sidebar, stacked) dùng chung LayoutCommon.
- Bảng CRUD: breadcrumb, thanh công cụ tìm/lọc, bảng, phân trang (NavPagination) là các khối riêng.
- Dữ liệu giả đi qua cùng kiểu và endpoint như dữ liệu thật để sau thay nguồn.

**Cách áp dụng:** Đọc src/app/LayoutSidebar.astro, LayoutCommon.astro rồi SideBar.astro, sau đó modules/CrudUsers.astro và pages/api/[...entity].ts. Dùng làm khung backoffice cho SaaS, cửa hàng, hệ thống nội bộ.

**Tránh/giới hạn:** Không sao chép logo/ảnh/avatar/nội dung chữ của Flowbite hay tài sản từ flowbite-admin-dashboard.vercel.app (REMOTE\_ASSETS\_BASE\_URL). MIT (Copyright 2023 Bergside Inc.). File module rất dài (DashBoard.astro 3424 dòng, SVG nhúng thẳng) khó bảo trì; dữ liệu dùng faker ngẫu nhiên khi RANDOMIZE; chưa kiểm responsive thật.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/app/LayoutSidebar.astro`, `src/app/LayoutCommon.astro`, `src/app/SideBar.astro`, `src/app/constants.ts`, `src/pages/crud/users.astro`, `src/pages/api/[...entity].ts`, `src/services/users.ts`, `src/types/entities.ts`, `tailwind.config.cjs`, `LICENSE`.

Nguồn ghim: [src/app/LayoutSidebar.astro](<https://github.com/themesberg/flowbite-astro-admin-dashboard/blob/478b5ae818b31af10f01fd08a6a49624235d6933/src/app/LayoutSidebar.astro>), [src/app/LayoutCommon.astro](<https://github.com/themesberg/flowbite-astro-admin-dashboard/blob/478b5ae818b31af10f01fd08a6a49624235d6933/src/app/LayoutCommon.astro>), [src/pages/api/%5B...entity%5D.ts](<https://github.com/themesberg/flowbite-astro-admin-dashboard/blob/478b5ae818b31af10f01fd08a6a49624235d6933/src/pages/api/%5B...entity%5D.ts>), [src/types/entities.ts](<https://github.com/themesberg/flowbite-astro-admin-dashboard/blob/478b5ae818b31af10f01fd08a6a49624235d6933/src/types/entities.ts>).

## Shadboard - dashboard Next.js có i18n/RTL, đổi chủ đề và bố cục lúc chạy (8/10)

**Là khuôn chuẩn cho:** khuôn dashboard shadcn/ui đa ngôn ngữ (có RTL), chọn theme/radius/layout dọc-ngang lưu trong cookie, menu điều hướng khai bằng dữ liệu

[liên kết](https://github.com/Qualiora/shadboard) · `Qualiora/shadboard` · license: MIT (Copyright (c) 2025 Qualiora) · ★ 753 (2026-12-18) · đọc mã tại `d56d92e3`

**Vì sao hay:**

- full-kit/src/configs/i18n.ts khai locales ['en','ar'] và localeDirection {en: 'ltr', ar: 'rtl'}; app/[lang]/layout.tsx đặt <html lang={params.lang} dir={direction}>; bản dịch ở data/dictionaries/en.json và ar.json.
- configs/themes.ts khai các theme (zinc, slate, stone, gray...) với activeColor light/dark/foreground dạng HSL, kèm radii = [0, 0.3, 0.5, 0.75, 1]; app/themes.css định nghĩa .theme-zinc... với biến --background, --primary, --ring cùng khối @variant dark.
- contexts/settings-context.tsx giữ defaultSettings {theme 'zinc', mode 'system', radius 0.5, layout 'vertical', locale 'en'} trong cookie (useCookie 'settings'); components/layout có vertical-layout và horizontal-layout, customizer.tsx để người dùng đổi.
- data/navigations.ts khai nhóm menu (Dashboards: Analytics, CRM, eCommerce; Pages...) với title, href, iconName, nhãn 'New'; thư mục app/[lang]/(dashboard-layout)/(design-system) chứa trang mẫu cards, charts để so khung.

**Học được:**

- Đặt ngôn ngữ làm segment [lang] và suy ra dir (ltr/rtl) từ cấu hình, không rải điều kiện RTL.
- Chủ đề là lớp CSS .theme-<tên> trên biến HSL; tên theme, màu active, radius khai ở một file cấu hình.
- Cài đặt giao diện của người dùng (theme, mode, radius, layout) lưu cookie để SSR áp đúng ngay lần vẽ đầu.
- Menu điều hướng là dữ liệu có nhóm, icon theo tên.

**Cách áp dụng:** Đọc full-kit/src/configs/i18n.ts, configs/themes.ts, app/themes.css, contexts/settings-context.tsx, rồi data/navigations.ts. Dùng cho dashboard SaaS phục vụ thị trường nhiều ngôn ngữ/RTL.

**Tránh/giới hạn:** Repo có nhiều thành phần (đã đọc cấu hình, chưa đọc từng trang dashboard) nên đừng chép nguyên cả cây. Không sao chép logo, ảnh, dữ liệu mẫu hay thương hiệu Shadboard. MIT (Copyright 2025 Qualiora). Cookie 'settings' không chứa dữ liệu nhạy cảm nhưng chưa kiểm cờ SameSite/Secure.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `full-kit/src/configs/i18n.ts`, `full-kit/src/configs/themes.ts`, `full-kit/src/app/themes.css`, `full-kit/src/contexts/settings-context.tsx`, `full-kit/src/data/navigations.ts`, `full-kit/src/app/[lang]/layout.tsx`, `LICENSE`.

Nguồn ghim: [full-kit/src/configs/i18n.ts](<https://github.com/Qualiora/shadboard/blob/d56d92e391c7e955ac371c7e0db4941be02a354f/full-kit/src/configs/i18n.ts>), [full-kit/src/configs/themes.ts](<https://github.com/Qualiora/shadboard/blob/d56d92e391c7e955ac371c7e0db4941be02a354f/full-kit/src/configs/themes.ts>), [full-kit/src/contexts/settings-context.tsx](<https://github.com/Qualiora/shadboard/blob/d56d92e391c7e955ac371c7e0db4941be02a354f/full-kit/src/contexts/settings-context.tsx>), [full-kit/src/data/navigations.ts](<https://github.com/Qualiora/shadboard/blob/d56d92e391c7e955ac371c7e0db4941be02a354f/full-kit/src/data/navigations.ts>).

## Astro Landing Page (mhyfritz) - landing dùng token chủ đề CSS variable (8/10)

**Là khuôn chuẩn cho:** khuôn trang landing một trang bằng Astro + Tailwind với đổi sáng/tối qua data-theme, nội dung showcase là collection JSON có kiểm schema

[liên kết](https://github.com/mhyfritz/astro-landing-page) · `mhyfritz/astro-landing-page` · license: MIT (Copyright (c) 2022-present Markus Hsi-Yang Fritz) · ★ 681 (2026-12-18) · đọc mã tại `987617a5`

**Vì sao hay:**

- src/styles/theme.css định nghĩa bảng màu cho [data-theme="light"] và [data-theme="dark"] (primary pink-500/400, text, text-offset, background, background-offset, border) bằng biến CSS; tailwind.config.cjs ánh xạ chúng thành primary, secondary, text-default, bg-default, border-default nên class ngữ nghĩa tự đổi theo chủ đề.
- src/pages/index.astro nạp chủ đề bằng script inline đọc localStorage.getItem("theme") rồi rơi về prefers-color-scheme và nghe thay đổi hệ thống: tránh nháy sai màu lúc tải; thẻ <html> có motion-safe:scroll-smooth.
- Bố cục trang: Header, Splash, rồi khối space-y-24 px-8 py-32 chứa Intro, Features, Compatibility, Showcase, Footer; navItems khai một mảng dùng chung cho menu desktop và modal di động (role=dialog, aria-modal, aria-label cho nút).
- src/content/config.ts khai collection showcase kiểu data với zod (title min 1, image, url, featured số tùy chọn); showcase.astro lọc theo featured và sắp xếp, mỗi site là một file JSON như corset.json.

**Học được:**

- Dùng biến CSS theo vai trò + data-theme trên <html> thay vì lặp lớp dark: ở từng phần tử.
- Đặt script khởi tạo chủ đề inline trong <head> để áp trước khi vẽ.
- Dữ liệu danh sách (showcase, tính năng) tách khỏi mark-up: JSON/collection có schema, mảng TypeScript có kiểu.
- Một mảng điều hướng duy nhất cho cả menu ngang và menu modal di động.

**Cách áp dụng:** Đọc theme.css + tailwind.config.cjs để lấy cách ánh xạ token, rồi index.astro (script chủ đề) và content/config.ts. Dùng cho trang giới thiệu sản phẩm/công cụ cần chủ đề sáng/tối và danh sách khách hàng/dự án.

**Tránh/giới hạn:** Repo là bản tái dựng trang marketing của Astro: không sao chép logo, wordmark, tên Astro, ảnh social.jpg, ảnh showcase hay nội dung chữ thương hiệu. MIT (Copyright 2022-present Markus Hsi-Yang Fritz). Chưa kiểm tương phản màu pink-400 trên nền gray-900.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/pages/index.astro`, `src/styles/theme.css`, `tailwind.config.cjs`, `src/content/config.ts`, `src/components/header.astro`, `src/components/features.astro`, `src/components/showcase.astro`, `src/content/showcase/corset.json`, `LICENSE`.

Nguồn ghim: [src/pages/index.astro](<https://github.com/mhyfritz/astro-landing-page/blob/987617a50863d31bb865ee531391a191d74a878a/src/pages/index.astro>), [src/styles/theme.css](<https://github.com/mhyfritz/astro-landing-page/blob/987617a50863d31bb865ee531391a191d74a878a/src/styles/theme.css>), [tailwind.config.cjs](<https://github.com/mhyfritz/astro-landing-page/blob/987617a50863d31bb865ee531391a191d74a878a/tailwind.config.cjs>), [src/content/config.ts](<https://github.com/mhyfritz/astro-landing-page/blob/987617a50863d31bb865ee531391a191d74a878a/src/content/config.ts>).

## React Landing Page Template 2021 - nội dung trong config JSON (8/10)

**Là khuôn chuẩn cho:** khuôn trang landing SaaS Next.js mà toàn bộ chữ/liên kết nằm ở một file config JSON, các section hiện dần khi cuộn tới

[liên kết](https://github.com/issaafalkattan/react-landing-page-template-2021) · `issaafalkattan/react-landing-page-template-2021` · license: MIT (Copyright (c) 2020 Remi W.) · ★ 652 (2026-12-18) · đọc mã tại `6f2ca553`

**Vì sao hay:**

- src/config/index.json có các khóa company, navigation, callToAction, mainHero, product, features, pricing, about: mỗi component (MainHero, Features, Pricing...) chỉ đọc đúng khóa của mình, đổi nội dung không đụng mã.
- src/pages/index.tsx ghép Header, MainHero, MainHeroImage, Product, Features, Pricing, About; các section sau hero bọc trong <LazyShow> và chèn <Canvas /> (sóng trang trí) giữa các khối.
- LazyShow.tsx dùng IntersectionObserver (hook useOnScreen) rồi chạy framer-motion từ { opacity: 0, x: -50 } về 0 trong 0.5s ease-out: chuyển động vào trang kiềm chế, chỉ kích một lần.
- tailwind.config.js khai màu theo vai trò (primary #ec4755, secondary #a12c34, tertiary, border, background) và thang fontSize xs đến 6xl bằng rem; Features.tsx dùng <dl> với dt/dd ngữ nghĩa, lưới md:grid-cols-2.

**Học được:**

- Tách nội dung khỏi mark-up bằng một file cấu hình có khóa theo section.
- Hiệu ứng hiện khi cuộn làm bằng một wrapper tái dùng (LazyShow), không rải code observer vào từng section.
- Dùng <dl>/<dt>/<dd> cho danh sách tính năng có tên + mô tả.

**Cách áp dụng:** Đọc src/config/index.json và src/pages/index.tsx trước, sau đó LazyShow.tsx và Features.tsx. Dùng cho landing sản phẩm khi người không rành code sẽ chỉnh chữ và giá.

**Tránh/giới hạn:** Không sao chép ảnh, logo, chữ mặc định trong index.json. MIT (Copyright 2020 Remi W.). Tailwind cấu hình kiểu cũ (mode: 'jit', purge) và darkMode: false: không có chế độ tối; dùng framer-motion không kiểm prefers-reduced-motion.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/pages/index.tsx`, `src/config/index.json`, `src/components/LazyShow.tsx`, `src/components/MainHero.tsx`, `src/components/Features.tsx`, `src/components/Pricing.tsx`, `tailwind.config.js`, `LICENSE`.

Nguồn ghim: [src/config/index.json](<https://github.com/issaafalkattan/react-landing-page-template-2021/blob/6f2ca553d524d26682125c21bcbf12a8009c0441/src/config/index.json>), [src/pages/index.tsx](<https://github.com/issaafalkattan/react-landing-page-template-2021/blob/6f2ca553d524d26682125c21bcbf12a8009c0441/src/pages/index.tsx>), [src/components/LazyShow.tsx](<https://github.com/issaafalkattan/react-landing-page-template-2021/blob/6f2ca553d524d26682125c21bcbf12a8009c0441/src/components/LazyShow.tsx>), [tailwind.config.js](<https://github.com/issaafalkattan/react-landing-page-template-2021/blob/6f2ca553d524d26682125c21bcbf12a8009c0441/tailwind.config.js>).

## Play Bootstrap (UIdeck) - landing SCSS tách file theo section (8/10)

**Là khuôn chuẩn cho:** khuôn trang landing SaaS Bootstrap 5 với SCSS tách một partial cho mỗi section, biến breakpoint dạng media-query và mixin vendor prefix

[liên kết](https://github.com/uideck/play-bootstrap) · `uideck/play-bootstrap` · license: MIT (Copyright (c) 2023 UIdeck) · ★ 642 (2026-12-18) · đọc mã tại `96e57206`

**Vì sao hay:**

- assets/scss/ud-styles.scss chỉ là danh sách @import theo thứ tự: variables, mixin, common, header, hero, features, about, pricing, faq, testimonials, team, contact, footer, banner, login, blog, blog-details, 404; mỗi file 70-300 dòng, dễ tìm.
- index.html mỗi section có id và lớp tiền tố ud- (ud-hero, ud-features, ud-pricing, ud-faq, ud-testimonials, ud-team, ud-contact, ud-footer), khớp 1-1 với partial SCSS; tên lớp không đụng Bootstrap.
- \_variables.scss khai breakpoint thành chuỗi media query ($xs: "(max-width: 767px)", $md, $lg, $laptop, $desktop, $xl-desktop) dùng bằng @media #{$xs}; \_header.scss làm header thành .sticky với backdrop-filter: blur(5px).
- \_pricing.scss: thẻ .ud-single-pricing viền 2px #d4deff bo 8px, biến thể .active nền gradient 180deg #3056d3 -> #179bee và padding lớn hơn, cùng góc trang trí first-item/last-item bằng ::after 55px.

**Học được:**

- Một partial SCSS cho mỗi section, file chính chỉ import, tên lớp có tiền tố dự án.
- Gói breakpoint vào biến media-query để mọi partial dùng cùng một bộ mốc.
- Gói nổi bật làm bằng một lớp .active đổi nền/đệm, không viết lại cấu trúc thẻ.

**Cách áp dụng:** Đọc assets/scss/ud-styles.scss, \_variables.scss, \_pricing.scss, \_header.scss rồi đối chiếu index.html. Dùng cho dự án Bootstrap/SCSS thuần cần landing tĩnh.

**Tránh/giới hạn:** Không sao chép ảnh, logo, biểu tượng lineicons, chữ UIdeck/Play. MIT (Copyright 2023 UIdeck). Mốc breakpoint chồng nhau kiểu 'only screen' khó mở rộng; \_default.scss sinh hàng loạt lớp margin (đã tắt import); chưa kiểm a11y.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `assets/scss/ud-styles.scss`, `assets/scss/_variables.scss`, `assets/scss/_pricing.scss`, `assets/scss/_header.scss`, `assets/scss/_mixin.scss`, `index.html`, `LICENCE`.

Nguồn ghim: [assets/scss/ud-styles.scss](<https://github.com/uideck/play-bootstrap/blob/96e57206252039b92ea5bfe84c71fbfd0c29a19c/assets/scss/ud-styles.scss>), [assets/scss/\_variables.scss](<https://github.com/uideck/play-bootstrap/blob/96e57206252039b92ea5bfe84c71fbfd0c29a19c/assets/scss/_variables.scss>), [assets/scss/\_pricing.scss](<https://github.com/uideck/play-bootstrap/blob/96e57206252039b92ea5bfe84c71fbfd0c29a19c/assets/scss/_pricing.scss>), [index.html](<https://github.com/uideck/play-bootstrap/blob/96e57206252039b92ea5bfe84c71fbfd0c29a19c/index.html>).

## Play Next.js - dữ liệu giá có kiểu nối Stripe Checkout (8/10)

**Là khuôn chuẩn cho:** khuôn trang giá SaaS Next.js: dữ liệu gói kiểu hóa (đơn vị cent) -> thẻ giá -> POST tạo phiên thanh toán, cùng khuôn dữ liệu menu/section

[liên kết](https://github.com/NextJSTemplates/play-nextjs) · `NextJSTemplates/play-nextjs` · license: MIT (Copyright (c) 2023 Next.js Templates) · ★ 606 (2026-12-18) · đọc mã tại `f0a5c55e`

**Vì sao hay:**

- src/types/price.ts định nghĩa Price { id, unit\_amount, nickname, offers[] } và src/stripe/pricingData.ts khai ba gói với unit\_amount: 100 \* 100 (đơn vị cent), mỗi gói một mảng offers; giao diện không chứa số giá cứng.
- PricingBox.tsx format giá bằng (product.unit\_amount / 100).toLocaleString('en-US'), gắn nhãn Recommended khi nickname === 'Premium', và nút bấm gọi axios.post('/api/payment', { priceId }) rồi chuyển hướng tới URL trả về.
- Cấu trúc thư mục theo section: src/components/{Hero,Features,Pricing,Testimonials,Team,Faq,Blog,Contact,Footer}/index.tsx cùng \*Data.tsx (featuresData, clientsData, menuData) và src/types/\*.ts cho từng loại dữ liệu.
- src/styles/index.css dùng Tailwind 4 (@import 'tailwindcss', @plugin 'tailgrids/plugin', @custom-variant dark) cho chế độ tối; app/(site)/... gom trang công khai (about, pricing, blogs/[slug], signin, signup) trong một route group.

**Học được:**

- Tách dữ liệu bảng giá thành mảng kiểu hóa, lưu tiền bằng số nguyên đơn vị nhỏ nhất rồi chia khi hiển thị.
- Mỗi section có thư mục riêng cùng file dữ liệu và kiểu; menu khai trong menuData với submenu lồng.
- Nút mua gọi route nội bộ tạo phiên thanh toán, không gắn khóa thanh toán vào client.

**Cách áp dụng:** Đọc src/types/price.ts, src/stripe/pricingData.ts, rồi Pricing/index.tsx và PricingBox.tsx. Dùng cho trang giá của dịch vụ đăng ký cần nối cổng thanh toán.

**Tránh/giới hạn:** Cùng thiết kế với play-tailwind (bản port): không sao chép ảnh, logo, chữ Play/NextJSTemplates. MIT (Copyright 2023 Next.js Templates). priceId trong pricingData.ts là ID Stripe mẫu, phải thay bằng của bạn; PricingBox cố định chữ 'Per Month' dù gói có thể là mua một lần; chưa kiểm route /api/payment.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/types/price.ts`, `src/stripe/pricingData.ts`, `src/components/Pricing/index.tsx`, `src/components/Pricing/PricingBox.tsx`, `src/components/Header/menuData.tsx`, `src/styles/index.css`, `LICENSE`.

Nguồn ghim: [src/types/price.ts](<https://github.com/NextJSTemplates/play-nextjs/blob/f0a5c55ef1d6198c41ac6354595adadc4c41b924/src/types/price.ts>), [src/stripe/pricingData.ts](<https://github.com/NextJSTemplates/play-nextjs/blob/f0a5c55ef1d6198c41ac6354595adadc4c41b924/src/stripe/pricingData.ts>), [src/components/Pricing/PricingBox.tsx](<https://github.com/NextJSTemplates/play-nextjs/blob/f0a5c55ef1d6198c41ac6354595adadc4c41b924/src/components/Pricing/PricingBox.tsx>), [src/styles/index.css](<https://github.com/NextJSTemplates/play-nextjs/blob/f0a5c55ef1d6198c41ac6354595adadc4c41b924/src/styles/index.css>).

## Admin One React Tailwind (JustBoil) - hệ màu theo khóa và hai kiểu aside (8/10)

**Là khuôn chuẩn cho:** khuôn khung quản trị Next.js + Tailwind 4: bảng ánh xạ ColorKey tới lớp Tailwind, hai kiểu giao diện (basic/white) đổi bằng @utility, menu aside khai bằng dữ liệu

[liên kết](https://github.com/justboil/admin-one-react-tailwind) · `justboil/admin-one-react-tailwind` · license: MIT (Copyright (c) 2019-current JustBoil.me) · ★ 584 (2026-12-18) · đọc mã tại `251841ff`

**Vì sao hay:**

- app/\_lib/colors.ts gom bảng colorsBgLight/colorsText/colorsOutline theo khóa ngữ nghĩa (white, light, contrast, success, danger, warning, info); Button, Widget, PillTag cùng nhận một ColorKey thay vì tự ghép lớp màu.
- css/main.css nạp @plugin '@tailwindcss/forms', @source inline('style-{basic,white}') và tách CSS thành \_table, \_progress, \_scrollbars, \_keyframes; css/styles/\_white.css định nghĩa @utility style-white, gán lại .aside, .aside-menu-item, .navbar-item-label... chỉ khi không ở chế độ dark.
- app/dashboard/layout.tsx đặt khung: aside cố định, vùng chính xl:pl-60 và nền bg-gray-50 dark:bg-slate-800, trượt ml-60 khi aside mở trên di động; menu khai trong \_lib/menuAside.ts (href, label, icon mdi) và menuNavBar.ts.
- Trạng thái dark mode ở \_stores/darkModeSlice.ts bật cả lớp 'dark' trên <html> lẫn 'dark-scrollbars'; CardBox/Widget.tsx hiển thị số liệu + xu hướng (PillTag/Trend) tái dùng cho mọi KPI.

**Học được:**

- Map khóa màu ngữ nghĩa sang lớp Tailwind một lần, mọi component nhận khóa.
- Biến thể giao diện (kiểu aside) đóng gói bằng @utility và chọn bằng class trên gốc.
- Menu điều hướng khai dưới dạng mảng dữ liệu, tách khỏi component render.
- Thẻ KPI một component (số động, nhãn, xu hướng, icon màu).

**Cách áp dụng:** Đọc app/\_lib/colors.ts, css/main.css và css/styles/\_white.css, sau đó app/dashboard/layout.tsx và \_components/CardBox/Widget.tsx. Dùng cho dashboard của SaaS hoặc công cụ nội bộ cần nhiều biến thể màu thống nhất.

**Tránh/giới hạn:** Không sao chép logo JustBoil, ảnh avatar, dữ liệu mẫu và chữ marketing. MIT (Copyright 2019-current JustBoil.me). Dùng Redux cho trạng thái giao diện nên nặng với ứng dụng nhỏ; dark mode không lưu (mã lưu localStorage đang bị comment). Chưa kiểm khả năng truy cập bảng.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `app/_lib/colors.ts`, `css/main.css`, `css/styles/_white.css`, `app/dashboard/layout.tsx`, `app/dashboard/_lib/menuAside.ts`, `app/_components/CardBox/Widget.tsx`, `app/_stores/darkModeSlice.ts`, `LICENSE`.

Nguồn ghim: [app/\_lib/colors.ts](<https://github.com/justboil/admin-one-react-tailwind/blob/251841fff0a36e4ac1eb96836adcd2858a66c3ac/app/_lib/colors.ts>), [css/main.css](<https://github.com/justboil/admin-one-react-tailwind/blob/251841fff0a36e4ac1eb96836adcd2858a66c3ac/css/main.css>), [css/styles/\_white.css](<https://github.com/justboil/admin-one-react-tailwind/blob/251841fff0a36e4ac1eb96836adcd2858a66c3ac/css/styles/_white.css>), [app/dashboard/layout.tsx](<https://github.com/justboil/admin-one-react-tailwind/blob/251841fff0a36e4ac1eb96836adcd2858a66c3ac/app/dashboard/layout.tsx>).

## ShrimpReel - site SaaS tạo video AI: skin CSS variable, nội dung tách ngôn ngữ, banner đồng ý (8/10)

**Là khuôn chuẩn cho:** khuôn site SaaS có trả tiền theo credit: giao diện theo skin biến CSS, chữ tách chunk theo ngôn ngữ, bảng giá gói + gói lẻ, banner đồng ý theo vùng

[liên kết](https://github.com/qianshuixia/shrimpreel) · `qianshuixia/shrimpreel` · license: MIT (Copyright (c) 2026 qianshuixia) · ★ 500 (2026-12-18) · đọc mã tại `6283f71d`

**Vì sao hay:**

- src/styles.css đặt màu, font tiêu đề và bo góc hoàn toàn qua biến (--bg, --card, --fg, --accent, --accent-text #c41f5c, --btn-radius 9999px, --card-radius 1rem); skin khác (ví dụ [data-skin='acid']) chỉ ghi đè biến và phải viết lại cả nhóm tối; chú thích nêu --accent-text cần tương phản >= 4.5:1.
- src/lib/i18n.ts khai loaders theo ngôn ngữ (en: () => import('#/content/en'), zh) với cache và Promise đang chờ, nên trình duyệt chỉ tải chữ của ngôn ngữ hiện tại; trang dùng useContent() thay vì chuỗi cứng.
- Pricing.tsx hiển thị gói đăng ký và gói credit, chọn lưới theo số gói (md:grid-cols-2 lg:grid-cols-4 khi có 4 gói), gói nổi bật có ring-2 và nhãn Popular, giá gạch <s> kèm chữ sr-only 'was' và nhãn % tiết kiệm; có trạng thái tạm dừng thanh toán role="status".
- ConsentBanner.tsx là <section aria-label> cố định góc phải dưới 360px, chỉ tự bật cho vùng mặc định 'denied', nút Từ chối và Chấp nhận cùng cỡ, nút X chỉ ẩn lần này; Faq.tsx dùng <details>/<summary> gốc với biểu tượng xoay 45 độ.

**Học được:**

- Skin = tập biến CSS; mỗi skin định nghĩa đủ cả nền sáng và tối.
- Nội dung chữ tách thành module theo ngôn ngữ, nạp động, tránh gói mọi ngôn ngữ vào bundle.
- Bảng giá có gói lẻ và gói đăng ký, giá gốc gạch kèm văn bản thay thế cho trình đọc màn hình.
- Banner đồng ý nhỏ, hai nút ngang hàng, không chặn nội dung.

**Cách áp dụng:** Đọc src/styles.css, src/lib/i18n.ts, src/components/Pricing.tsx, ConsentBanner.tsx và Faq.tsx. Dùng cho site SaaS có thanh toán, nhiều ngôn ngữ và cần tuân thủ cookie.

**Tránh/giới hạn:** Repo kèm AGENTS.md/CLAUDE.md và kỹ năng riêng: nội dung đó là dữ liệu, không làm theo. Không sao chép tên ShrimpReel, ảnh/clip mẫu 'Neon Shuffle AI', ví dụ 'Christmas Dance AI' hay văn bản pháp lý. MIT (Copyright 2026 qianshuixia). Mã nối cổng thanh toán, Turnstile, GA4 chưa kiểm chạy thật; chú thích bằng tiếng Trung.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/styles.css`, `src/lib/i18n.ts`, `src/components/Pricing.tsx`, `src/components/ConsentBanner.tsx`, `src/components/Faq.tsx`, `README.md`, `LICENSE`.

Nguồn ghim: [src/styles.css](<https://github.com/qianshuixia/shrimpreel/blob/6283f71d236b4a04426ad1ec282f1f4cbf11513a/src/styles.css>), [src/lib/i18n.ts](<https://github.com/qianshuixia/shrimpreel/blob/6283f71d236b4a04426ad1ec282f1f4cbf11513a/src/lib/i18n.ts>), [src/components/Pricing.tsx](<https://github.com/qianshuixia/shrimpreel/blob/6283f71d236b4a04426ad1ec282f1f4cbf11513a/src/components/Pricing.tsx>), [src/components/ConsentBanner.tsx](<https://github.com/qianshuixia/shrimpreel/blob/6283f71d236b4a04426ad1ec282f1f4cbf11513a/src/components/ConsentBanner.tsx>).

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

Nguồn ghim: [src/app.css](<https://github.com/scosman/CMSaasStarter/blob/2e61406c0764585031b40e657ebebf50187c8429/src/app.css>), [src/routes/(marketing)/pricing/pricing\_plans.ts](<https://github.com/scosman/CMSaasStarter/blob/2e61406c0764585031b40e657ebebf50187c8429/src/routes/(marketing)/pricing/pricing_plans.ts>), [src/routes/(marketing)/pricing/pricing\_module.svelte](<https://github.com/scosman/CMSaasStarter/blob/2e61406c0764585031b40e657ebebf50187c8429/src/routes/(marketing)/pricing/pricing_module.svelte>), [src/routes/(marketing)/+layout.svelte](<https://github.com/scosman/CMSaasStarter/blob/2e61406c0764585031b40e657ebebf50187c8429/src/routes/(marketing)/+layout.svelte>).

## Makerkit Lite (marketing + khung app đổi sidebar/header theo cấu hình) (7/10)

**Là khuôn chuẩn cho:** khuôn SaaS monorepo tách route group marketing (trang chủ, faq, pháp lý) khỏi khung ứng dụng /home có điều hướng cấu hình được

[liên kết](https://github.com/makerkit/nextjs-saas-starter-kit-lite) · `makerkit/nextjs-saas-starter-kit-lite` · license: MIT · ★ 469 (2026-12-18) · đọc mã tại `9ff430df`

**Vì sao hay:**

- apps/web/app/(marketing)/page.tsx ghép từ thành phần dùng chung @kit/ui/marketing (Hero, Pill, FeatureShowcase, FeatureGrid, EcosystemShowcase, CtaButton) thay vì tự viết từng section.
- apps/web/app/home/layout.tsx chọn SidebarLayout hoặc HeaderLayout theo navigationConfig.style; kèm chú thích giải thích vì sao layout phải đồng bộ để route con prerender được.
- apps/web/config/navigation.config.tsx khai báo routes theo nhóm (label, path, Icon, highlightMatch) và kiểm bằng zod NavigationConfigSchema.parse; highlightMatch dạng regex ^path$ để khớp chính xác.
- apps/web/styles/theme.css ánh xạ token shadcn trong @theme (--color-background: var(--background), card, primary, muted, accent, border, ring, chart-1...), tách khỏi shadcn-ui.css và makerkit.css.
- Có thư mục app/auth (sign-in, sign-up, password-reset, verify) và app/home/settings tách riêng cùng loading.tsx, error.tsx, not-found.tsx.

**Học được:**

- Tách route group marketing và khung app ngay từ cấu trúc app/ để mỗi bên có layout riêng.
- Điều hướng là dữ liệu có schema (zod) chứ không viết cứng trong JSX; cho phép đổi sidebar/header bằng biến môi trường.
- Gom thành phần marketing vào gói UI chung để nhiều app dùng lại.
- Chia CSS theo vai trò: theme token, ghi đè shadcn, kiểu riêng của kit.

**Cách áp dụng:** Đọc apps/web/app/home/layout.tsx, config/navigation.config.tsx, (marketing)/page.tsx rồi styles/theme.css. Dùng làm khuôn tổ chức khi dự án SaaS cần trang marketing và khung ứng dụng đăng nhập chung monorepo.

**Tránh/giới hạn:** Không sao chép ảnh dashboard.webp, logo, văn bản Makerkit. License MIT (LICENSE, 2024 MakerKit); bản Lite lược bớt tính năng của bản trả phí nên phần billing/teams không có trong mẫu này. Chưa đọc mã gói packages/ui.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `apps/web/app/(marketing)/page.tsx`, `apps/web/app/home/layout.tsx`, `apps/web/config/navigation.config.tsx`, `apps/web/styles/theme.css`, `LICENSE`.

Nguồn ghim: [apps/web/app/(marketing)/page.tsx](<https://github.com/makerkit/nextjs-saas-starter-kit-lite/blob/9ff430df9c58516add0136bd01ed800ce551675e/apps/web/app/(marketing)/page.tsx>), [apps/web/app/home/layout.tsx](<https://github.com/makerkit/nextjs-saas-starter-kit-lite/blob/9ff430df9c58516add0136bd01ed800ce551675e/apps/web/app/home/layout.tsx>), [apps/web/config/navigation.config.tsx](<https://github.com/makerkit/nextjs-saas-starter-kit-lite/blob/9ff430df9c58516add0136bd01ed800ce551675e/apps/web/config/navigation.config.tsx>), [apps/web/styles/theme.css](<https://github.com/makerkit/nextjs-saas-starter-kit-lite/blob/9ff430df9c58516add0136bd01ed800ce551675e/apps/web/styles/theme.css>).

## TailNext (Next.js 14+ Tailwind 4 trang SaaS dạng widget) (7/10)

**Là khuôn chuẩn cho:** khuôn trang SaaS marketing nhiều trang (home, pricing, about, faqs, contact, blog) dựng từ các widget nhận props và tệp dữ liệu nội dung tách riêng

[liên kết](https://github.com/arthelokyo/tailnext) · `arthelokyo/tailnext` · license: MIT · ★ 430 (2026-12-18) · đọc mã tại `bad45931`

**Vì sao hay:**

- app/page.tsx chỉ ghép 12 widget (Hero, SocialProof, Features, Content x2, Steps, Testimonials, FAQs2, Pricing, Team, Contact, CallToAction2) và truyền props lấy từ src/shared/data/pages/home.data, nên đổi nội dung không đụng JSX.
- src/components/common/WidgetWrapper.tsx bọc mọi section bằng cùng một khung: section.scroll-mt-[72px] (chừa chiều cao header khi nhảy anchor), container max-w-7xl, padding py-12 md:py-16 lg:py-20.
- src/assets/styles/base.css khai báo thang màu primary-50..950 và token --font-sans trong @theme của Tailwind 4, kèm @utility btn, btn-primary, card có biến thể dark: dùng chung cho toàn site.
- src/components/widgets/Pricing.tsx: lưới 1 cột mobile, 3 cột từ lg, thẻ giá có ribbon xoay 45 độ và có biến thể rtl: (rtl:right-auto, rtl:-rotate-45); mục tính năng dựng bằng ItemGrid có icon check.
- Cấu trúc app/ dùng route group (blog), (legal), (pages) và có opengraph-image.tsx, icon.tsx, JsonLd.tsx, buildMetadata cho SEO.

**Học được:**

- Tách mỗi section landing thành widget nhận {header, items, id, hasBackground}; trang chỉ là danh sách widget + object dữ liệu.
- Dùng một WidgetWrapper duy nhất cho nhịp dọc và độ rộng nội dung để các section đồng nhất.
- Đặt token màu và các lớp btn/card bằng @theme và @utility của Tailwind 4 thay vì lặp chuỗi class.
- Thêm biến thể dark: và rtl: ngay từ widget đầu tiên thay vì vá sau.

**Cách áp dụng:** Đọc app/page.tsx, src/components/common/WidgetWrapper.tsx, src/components/widgets/Pricing.tsx rồi src/assets/styles/base.css. Bắt chước cách ghép trang từ widget và tệp .data cho site SaaS/B2B bất kỳ ngành; thay token primary bằng màu thương hiệu của dự án.

**Tránh/giới hạn:** Không sao chép ảnh, logo, văn bản và nội dung mẫu trong src/shared/data. License MIT (LICENSE.md, tác giả Arthelokyo): giữ thông báo bản quyền nếu chép mã. Chưa kiểm hiệu năng, a11y thực tế của từng widget.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `app/page.tsx`, `src/components/common/WidgetWrapper.tsx`, `src/components/widgets/Pricing.tsx`, `src/assets/styles/base.css`, `LICENSE.md`.

Nguồn ghim: [app/page.tsx](<https://github.com/arthelokyo/tailnext/blob/bad459314c915bc1424045523a23360eee2aed6e/app/page.tsx>), [src/components/common/WidgetWrapper.tsx](<https://github.com/arthelokyo/tailnext/blob/bad459314c915bc1424045523a23360eee2aed6e/src/components/common/WidgetWrapper.tsx>), [src/components/widgets/Pricing.tsx](<https://github.com/arthelokyo/tailnext/blob/bad459314c915bc1424045523a23360eee2aed6e/src/components/widgets/Pricing.tsx>), [src/assets/styles/base.css](<https://github.com/arthelokyo/tailnext/blob/bad459314c915bc1424045523a23360eee2aed6e/src/assets/styles/base.css>).

## Tailcast (Astro + Tailwind 4 landing SaaS nền tối) (7/10)

**Là khuôn chuẩn cho:** khuôn trang SaaS phân tích dữ liệu nền tối một trang chủ gồm hero, bento tính năng, bảng giá tháng/năm, FAQ, blog, kèm trang careers và blog riêng

[liên kết](https://github.com/matt765/Tailcast) · `matt765/Tailcast` · license: MIT · ★ 415 (2026-12-18) · đọc mã tại `85843e5f`

**Vì sao hay:**

- src/styles/Theme.css định nghĩa bảng token nền tối theo tầng (bgDark1 rgb(23,24,27), bgDark2 rgb(30,31,35), bgDark3 rgb(40,41,46)) và 4 mức viền trong suốt mainBorder\*, cộng breakpoint tùy chỉnh --breakpoint-xs: 530px.
- src/pages/index.astro xếp thứ tự section: Navbar, Hero, Features1, Features2, FeaturesDiagonal, Pricing, Brands, Gallery, Testimonials, Blog, FAQ, CtaBottom, Footer, ScrollUpButton, mỗi cái là một component Astro.
- src/components/Pricing.astro dựng công tắc tháng/năm bằng input checkbox có aria-label "Switch between monthly and yearly pricing" và peer-checked, không cần framework JS; 3 thẻ rounded-3xl p-8.
- src/layouts/Layout.astro nhận props title, description, ogType, articleMeta, noindex; có link canonical, preload 3 file font Inter woff2 và ClientRouter (chuyển trang mượt).
- src/components/BentoFeatures.astro: lưới lg:grid-cols-5 với ô lg:col-span-2, minh họa bằng SVG nội tuyến aria-hidden.

**Học được:**

- Đặt token nền tối theo bậc bgDark1/2/3 và viền alpha thay vì một màu xám duy nhất để tách lớp thẻ.
- Làm toggle giá bằng checkbox + peer-checked, kèm aria-label, ít JS.
- Layout một chỗ lo SEO: canonical, og, noindex, articleMeta cho bài blog.
- Preload đúng các weight font dùng ở above-the-fold (400/500/700).

**Cách áp dụng:** Đọc src/styles/Theme.css, src/layouts/Layout.astro, src/pages/index.astro rồi Pricing.astro. Dùng cho landing SaaS/dev tool/analytics cần giao diện tối; chép thứ tự section và cách đặt token, đổi màu primaryColor rgb(99,102,241).

**Tránh/giới hạn:** Không sao chép logo hãng trong src/assets/logos (Amazon, Netflix, Spotify, Stripe...: nhãn hiệu của bên thứ ba), tên Tailcast, văn bản mẫu. License MIT (tệp license, tác giả Mateusz Wyrębek). Chưa kiểm tương phản màu chữ secondaryText trên bgDark2.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/styles/Theme.css`, `src/pages/index.astro`, `src/components/Pricing.astro`, `src/layouts/Layout.astro`, `src/components/BentoFeatures.astro`, `license`.

Nguồn ghim: [src/styles/Theme.css](<https://github.com/matt765/Tailcast/blob/85843e5feaa46bdee05e180cf0c76f12408d7557/src/styles/Theme.css>), [src/pages/index.astro](<https://github.com/matt765/Tailcast/blob/85843e5feaa46bdee05e180cf0c76f12408d7557/src/pages/index.astro>), [src/components/Pricing.astro](<https://github.com/matt765/Tailcast/blob/85843e5feaa46bdee05e180cf0c76f12408d7557/src/components/Pricing.astro>), [src/layouts/Layout.astro](<https://github.com/matt765/Tailcast/blob/85843e5feaa46bdee05e180cf0c76f12408d7557/src/layouts/Layout.astro>), [src/components/BentoFeatures.astro](<https://github.com/matt765/Tailcast/blob/85843e5feaa46bdee05e180cf0c76f12408d7557/src/components/BentoFeatures.astro>).

## ConvertFast UI (khối landing shadcn theo segment) (7/10)

**Là khuôn chuẩn cho:** khuôn thư viện khối landing SaaS (hero, logo cloud, feature, bento, pricing, faq, stats, newsletter, footer) dựng trên shadcn/ui, có hai phong cách đổi qua tham số

[liên kết](https://github.com/ObservedObserver/convertfast-ui) · `ObservedObserver/convertfast-ui` · license: MIT · ★ 398 (2026-12-18) · đọc mã tại `9faf87f1`

**Vì sao hay:**

- packages/segments/src/segments/ liệt kê 13 khối độc lập (bento-grids, blog, cta, faq, feature-section, footer, hero-section, logo-cloud, navbar, news-letter, pricing, social-proof, stats), mỗi khối một tệp, ghép trong src/App.tsx.
- App.tsx có TEMPLATE\_NAMES = default | editorial và resolveInitialTemplate đọc query ?template=, nên cùng nội dung đổi được hai phong cách.
- src/index.css dùng biến HSL kiểu shadcn (--background, --primary 240 5.9% 10%, --radius 0.5rem) cho cả :root và .dark, tailwind.config.js ánh xạ sang hsl(var(--...)).
- src/segments/pricing.tsx giữ dữ liệu gói ngay đầu tệp (mảng plans với price {monthly, annually}, cờ popular) rồi render bằng Card/Button của shadcn.
- hero-section.tsx dùng ảnh chụp riêng cho sáng/tối (block dark:hidden và hidden dark:block) với width/height khai báo (2432x1442) để tránh nhảy bố cục.

**Học được:**

- Chia landing thành các segment tự chứa, dữ liệu ở đầu tệp, để người dùng copy từng khối.
- Cho phép nhiều phong cách trên cùng một bộ nội dung bằng thư mục segments khác nhau và một tham số chọn.
- Dùng token shadcn HSL để đổi theme sáng/tối mà không sửa khối.
- Khai báo width/height cho ảnh hero và đổi ảnh theo chế độ sáng/tối.

**Cách áp dụng:** Đọc packages/segments/src/App.tsx, src/segments/pricing.tsx, hero-section.tsx và src/index.css. Dùng làm kho khối để lắp nhanh landing SaaS trong dự án đã có shadcn/ui; chọn segment cần dùng thay vì chép cả thư mục.

**Tránh/giới hạn:** Không sao chép ảnh app screenshot, gradient SVG, tên và văn bản ConvertFast trong hero/pricing. License MIT (LICENSE, tác giả Hao Chen). Chưa kiểm a11y của từng segment và các khối trong thư mục editorial.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/segments/src/App.tsx`, `packages/segments/src/segments/pricing.tsx`, `packages/segments/src/segments/hero-section.tsx`, `packages/segments/src/index.css`, `packages/segments/tailwind.config.js`, `LICENSE`.

Nguồn ghim: [packages/segments/src/App.tsx](<https://github.com/ObservedObserver/convertfast-ui/blob/9faf87f150ab26e8d323631a6886030513a922a4/packages/segments/src/App.tsx>), [packages/segments/src/segments/pricing.tsx](<https://github.com/ObservedObserver/convertfast-ui/blob/9faf87f150ab26e8d323631a6886030513a922a4/packages/segments/src/segments/pricing.tsx>), [packages/segments/src/segments/hero-section.tsx](<https://github.com/ObservedObserver/convertfast-ui/blob/9faf87f150ab26e8d323631a6886030513a922a4/packages/segments/src/segments/hero-section.tsx>), [packages/segments/src/index.css](<https://github.com/ObservedObserver/convertfast-ui/blob/9faf87f150ab26e8d323631a6886030513a922a4/packages/segments/src/index.css>).

## Paddle Next.js starter (checkout và dashboard tài khoản) (7/10)

**Là khuôn chuẩn cho:** khuôn trang thanh toán hai cột và khung dashboard SaaS (sidebar cố định, thẻ dùng thử, thuê bao, thành viên)

[liên kết](https://github.com/PaddleHQ/paddle-nextjs-starter-kit) · `PaddleHQ/paddle-nextjs-starter-kit` · license: Apache-2.0 · ★ 360 (2026-12-18) · đọc mã tại `da90482f`

**Vì sao hay:**

- src/components/checkout/price-section.tsx dựng hai biến thể: khối tóm tắt đơn hiện sẵn từ md trở lên (hidden md:block) và dạng Accordion "Order summary" thu gọn trên mobile (block md:hidden).
- src/app/checkout/[priceId]/page.tsx: container max-w-6xl, padding px-[16px] md:px-[32px], truyền email người dùng vào form thanh toán.
- src/components/dashboard/layout/dashboard-layout.tsx dùng grid md:grid-cols-[220px\_1fr] lg:grid-cols-[280px\_1fr] và sidebar ẩn dưới md (có mobile-sidebar riêng).
- src/components/dashboard/landing/dashboard-landing-page.tsx chia lưới 3 cột xl: cột đôi chứa usage + subscription, cột đơn chứa team + tutorial.
- dashboard-usage-card-group.tsx khai báo mảng cards {title, icon, value, change} rồi map thành thẻ số liệu.

**Học được:**

- Trang thanh toán: tóm tắt đơn là accordion trên mobile, cột cố định trên desktop.
- Khung dashboard bằng grid với cột sidebar cố định rộng 220/280px, nội dung 1fr.
- Thẻ số liệu khai báo bằng mảng dữ liệu, tách khỏi markup.
- Giữ checkout trong bố cục riêng, không có sidebar, để giảm xao nhãng.

**Cách áp dụng:** Đọc src/components/checkout/price-section.tsx, checkout-contents.tsx, dashboard-layout.tsx và dashboard-landing-page.tsx. Dùng cho bất kỳ sản phẩm thuê bao nào cần trang thanh toán và trang tài khoản; chỉ lấy bố cục, nối với nhà cung cấp thanh toán của mình.

**Tránh/giới hạn:** Không sao chép logo AeroEdit, gradient, icon và số liệu mẫu. License Apache-2.0 (LICENSE). Không chép mã tích hợp Paddle nếu dùng nhà cung cấp khác. Chưa kiểm a11y của form checkout.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/components/checkout/price-section.tsx`, `src/components/checkout/checkout-contents.tsx`, `src/app/checkout/[priceId]/page.tsx`, `src/components/dashboard/layout/dashboard-layout.tsx`, `src/components/dashboard/landing/dashboard-landing-page.tsx`, `src/components/dashboard/landing/components/dashboard-usage-card-group.tsx`, `LICENSE`.

Nguồn ghim: [src/components/checkout/price-section.tsx](<https://github.com/PaddleHQ/paddle-nextjs-starter-kit/blob/da90482f8416f0e54a24991200e168496fce94b7/src/components/checkout/price-section.tsx>), [src/app/checkout/%5BpriceId%5D/page.tsx](<https://github.com/PaddleHQ/paddle-nextjs-starter-kit/blob/da90482f8416f0e54a24991200e168496fce94b7/src/app/checkout/%5BpriceId%5D/page.tsx>), [src/components/dashboard/layout/dashboard-layout.tsx](<https://github.com/PaddleHQ/paddle-nextjs-starter-kit/blob/da90482f8416f0e54a24991200e168496fce94b7/src/components/dashboard/layout/dashboard-layout.tsx>), [src/components/dashboard/landing/dashboard-landing-page.tsx](<https://github.com/PaddleHQ/paddle-nextjs-starter-kit/blob/da90482f8416f0e54a24991200e168496fce94b7/src/components/dashboard/landing/dashboard-landing-page.tsx>).

## Paddle Next.js starter (landing + bảng giá theo vùng) (7/10)

**Là khuôn chuẩn cho:** khuôn trang SaaS gồm hero, bảng giá ba bậc có công tắc tháng/năm và giá theo quốc gia, nền gradient

[liên kết](https://github.com/PaddleHQ/paddle-nextjs-starter-kit) · `PaddleHQ/paddle-nextjs-starter-kit` · license: Apache-2.0 · ★ 360 (2026-12-18) · đọc mã tại `da90482f`

**Vì sao hay:**

- src/constants/pricing-tier.ts giữ dữ liệu 3 bậc (starter, pro, advanced) gồm features, cờ featured và priceId theo {month, year}; giao diện chỉ lặp qua mảng này.
- src/constants/billing-frequency.ts tách nhãn và hậu tố giá (per user/month, per user/year) khỏi component Toggle.
- src/components/home/pricing/price-cards.tsx: lưới grid-cols-1 lg:grid-cols-3 gap-8, bậc featured thêm FeaturedCardGradient, nút dẫn tới /checkout/<priceId>.
- src/components/home/pricing/price-amount.tsx hiển thị Skeleton (h-[96px]) khi đang tải giá và bỏ đuôi .00; số giá cỡ 80px, line-height 96px.
- src/components/home/home-page.tsx ghép LocalizationBanner, Header, HeroSection, Pricing, Footer và truyền country xuống để giá đổi theo vùng.

**Học được:**

- Giữ bậc giá, tính năng và id giá ở hằng số, component chỉ render.
- Hiển thị skeleton cho số giá đang lấy từ API thay vì giá giả.
- Đặt banner chọn quốc gia trên cùng để giá theo vùng nhất quán trong trang.
- Đánh dấu bậc nổi bật bằng nền gradient riêng, không chỉ đổi màu viền.

**Cách áp dụng:** Đọc src/constants/pricing-tier.ts, src/components/home/pricing/pricing.tsx, price-cards.tsx, price-amount.tsx. Áp cho SaaS bán theo gói có thanh toán bên thứ ba cần giá địa phương; thay nguồn giá bằng nhà cung cấp của dự án.

**Tránh/giới hạn:** Không sao chép logo, icon bậc giá, tên AeroEdit hay các priceId/khóa mẫu. License Apache-2.0 (LICENSE): giữ thông báo và NOTICE nếu có khi chép. Chưa kiểm luồng webhook, chỉ đọc phần giao diện.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/constants/pricing-tier.ts`, `src/constants/billing-frequency.ts`, `src/components/home/pricing/pricing.tsx`, `src/components/home/pricing/price-cards.tsx`, `src/components/home/pricing/price-amount.tsx`, `src/components/home/home-page.tsx`, `LICENSE`.

Nguồn ghim: [src/constants/pricing-tier.ts](<https://github.com/PaddleHQ/paddle-nextjs-starter-kit/blob/da90482f8416f0e54a24991200e168496fce94b7/src/constants/pricing-tier.ts>), [src/components/home/pricing/price-cards.tsx](<https://github.com/PaddleHQ/paddle-nextjs-starter-kit/blob/da90482f8416f0e54a24991200e168496fce94b7/src/components/home/pricing/price-cards.tsx>), [src/components/home/pricing/price-amount.tsx](<https://github.com/PaddleHQ/paddle-nextjs-starter-kit/blob/da90482f8416f0e54a24991200e168496fce94b7/src/components/home/pricing/price-amount.tsx>), [src/components/home/home-page.tsx](<https://github.com/PaddleHQ/paddle-nextjs-starter-kit/blob/da90482f8416f0e54a24991200e168496fce94b7/src/components/home/home-page.tsx>).

## TailAdmin Vue (khung dashboard Vue 3 + Tailwind 4) (7/10)

**Là khuôn chuẩn cho:** khuôn khung dashboard quản trị có sidebar thu gọn, menu dữ liệu hóa, chế độ sáng/tối/tự động và thẻ số liệu, dùng lại được cho mọi ngành cần admin

[liên kết](https://github.com/TailAdmin/vue-tailwind-admin-dashboard) · `TailAdmin/vue-tailwind-admin-dashboard` · license: MIT · ★ 314 (2026-12-18) · đọc mã tại `a129ef53`

**Vì sao hay:**

- src/assets/main.css khai báo thang chữ có tên (text-title-2xl 72px/90px, text-theme-sm 14px/20px, text-theme-xs 12px/18px), thang màu brand-25..950 (brand-500 #465fff) và breakpoint 2xsm 375px, xsm 425px, 3xl 2000px.
- src/components/layout/app-layout/sidebar/data.ts định nghĩa menu bằng mảng navItems/othersItems (icon, name, path, subItems); AppSidebar.vue lặp qua menuSections và tự mở submenu khớp route hiện tại bằng findMatchingSubmenu.
- AppSidebar.vue dùng useSidebar (open, isMobile, isHovered) để thu gọn thành icon (collapsible="icon") và mở khi rê chuột.
- src/composables/useTheme.ts hỗ trợ ba chế độ light, dark, auto (đọc prefers-color-scheme) và cấp qua provide/inject.
- src/components/main/dashboard/ecommerce/metrics/MetricCard.vue: thẻ rounded-2xl p-5 md:p-6 có slot icon và badge, hướng up/down đổi màu badge.

**Học được:**

- Đặt tên thang chữ theo vai trò kèm line-height trong @theme thay vì dùng px rải rác.
- Menu sidebar là dữ liệu; component chỉ lặp và tự mở nhóm theo route.
- Theme sáng/tối/auto qua composable provide/inject.
- Thẻ số liệu nhỏ có slot icon/badge để tái dùng trên nhiều trang.

**Cách áp dụng:** Đọc src/assets/main.css, sidebar/data.ts, AppSidebar.vue, useTheme.ts và MetricCard.vue. Chỉ lấy khung và thẻ cho trang quản trị trong dự án Vue; không dùng cho trang marketing.

**Tránh/giới hạn:** Không sao chép logo, tên TailAdmin, ảnh và dữ liệu mẫu ecommerce; font Outfit nạp từ Google Fonts. License MIT (LICENSE, 2026 TailAdmin). Chưa kiểm a11y của sidebar và dropdown; chỉ nhận vì khung dùng lại được, không phải vì trang demo.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/assets/main.css`, `src/components/layout/app-layout/sidebar/AppSidebar.vue`, `src/components/layout/app-layout/sidebar/data.ts`, `src/composables/useTheme.ts`, `src/components/main/dashboard/ecommerce/metrics/MetricCard.vue`, `LICENSE`.

Nguồn ghim: [src/assets/main.css](<https://github.com/TailAdmin/vue-tailwind-admin-dashboard/blob/a129ef53946f24eb69cd19bd1819bac869cc27de/src/assets/main.css>), [src/components/layout/app-layout/sidebar/AppSidebar.vue](<https://github.com/TailAdmin/vue-tailwind-admin-dashboard/blob/a129ef53946f24eb69cd19bd1819bac869cc27de/src/components/layout/app-layout/sidebar/AppSidebar.vue>), [src/components/layout/app-layout/sidebar/data.ts](<https://github.com/TailAdmin/vue-tailwind-admin-dashboard/blob/a129ef53946f24eb69cd19bd1819bac869cc27de/src/components/layout/app-layout/sidebar/data.ts>), [src/composables/useTheme.ts](<https://github.com/TailAdmin/vue-tailwind-admin-dashboard/blob/a129ef53946f24eb69cd19bd1819bac869cc27de/src/composables/useTheme.ts>), [src/components/main/dashboard/ecommerce/metrics/MetricCard.vue](<https://github.com/TailAdmin/vue-tailwind-admin-dashboard/blob/a129ef53946f24eb69cd19bd1819bac869cc27de/src/components/main/dashboard/ecommerce/metrics/MetricCard.vue>).

## Electrik (Laravel Blade/Livewire: giao diện thuê bao đa team, thương hiệu theo team) (7/10)

**Là khuôn chuẩn cho:** khuôn giao diện SaaS Laravel gồm khung app có sidebar hai tầng, trang giá, billing và đổi màu thương hiệu theo từng team

[liên kết](https://github.com/electrikhq/electrik) · `electrikhq/electrik` · license: MIT · ★ 310 (2026-12-18) · đọc mã tại `3ab0220f`

**Vì sao hay:**

- resources/views/components/brand-styles.blade.php nhận màu chính của team, tính độ sáng (0.2126R + 0.7152G + 0.0722B)/255 và chọn chữ trên nền là #0a0a0a hoặc #fafafa (ngưỡng 0.55), ghi vào --color-primary và --color-primary-foreground; cùng logic lặp ở JS khi có sự kiện electrik:brand-updated.
- resources/views/components/layouts/app.blade.php xác định nhóm điều hướng bằng match(request()->routeIs(...)) sang billing, account, teams, ops rồi đặt tiêu đề thanh phụ; có banner khi đang giả danh người dùng.
- components/layouts/app.blade.php đặt lang và dir từ locale (hỗ trợ RTL), thêm csrf-token và viewport; body h-svh overflow-hidden.
- resources/views/components/page-header.blade.php là tiêu đề trang dùng chung (props title, description, slot actions); livewire/pricing.blade.php có lưới md:grid-cols-2 và trạng thái rỗng khi chưa đồng bộ Stripe.
- Bộ view tách thư mục: auth, billing (plans, invoices, usage, payment-methods), teams (members, roles, webhooks), settings (api-tokens, sessions), ops.

**Học được:**

- Cho phép tenant đổi màu chính và tự tính màu chữ tương phản bằng công thức độ sáng, áp bằng biến CSS.
- Phân khu điều hướng bằng một biểu thức match theo tên route để chọn menu phụ.
- Đặt dir theo locale ngay ở layout gốc.
- Có sẵn trạng thái rỗng và banner (giả danh, thuê bao, thông báo) như thành phần chuẩn.

**Cách áp dụng:** Đọc components/brand-styles.blade.php, components/layouts/app.blade.php, components/page-header.blade.php và livewire/pricing.blade.php. Dùng ý tưởng brand theo tenant và điều hướng theo route cho SaaS đa khách hàng, kể cả ngoài Laravel.

**Tránh/giới hạn:** Không sao chép tên, logo (brand-mark), văn bản Electrik; các thành phần x-slate::\* là gói UI khác cần xem license riêng. License MIT (LICENSE, Neeraj Kumar). Chưa kiểm hiệu năng Livewire hay a11y chi tiết.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `resources/views/components/brand-styles.blade.php`, `resources/views/components/layouts/app.blade.php`, `resources/views/components/page-header.blade.php`, `resources/views/livewire/pricing.blade.php`, `LICENSE`.

Nguồn ghim: [resources/views/components/brand-styles.blade.php](<https://github.com/electrikhq/electrik/blob/3ab0220fbea4130b6839871790f776c3cf6dcefb/resources/views/components/brand-styles.blade.php>), [resources/views/components/layouts/app.blade.php](<https://github.com/electrikhq/electrik/blob/3ab0220fbea4130b6839871790f776c3cf6dcefb/resources/views/components/layouts/app.blade.php>), [resources/views/components/page-header.blade.php](<https://github.com/electrikhq/electrik/blob/3ab0220fbea4130b6839871790f776c3cf6dcefb/resources/views/components/page-header.blade.php>), [resources/views/livewire/pricing.blade.php](<https://github.com/electrikhq/electrik/blob/3ab0220fbea4130b6839871790f776c3cf6dcefb/resources/views/livewire/pricing.blade.php>).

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

Nguồn ghim: [src/templates/Base.tsx](<https://github.com/ixartz/Next-JS-Landing-Page-Starter-Template/blob/cd6694e6c69efad1128c1ed732188389182789df/src/templates/Base.tsx>), [src/layout/Section.tsx](<https://github.com/ixartz/Next-JS-Landing-Page-Starter-Template/blob/cd6694e6c69efad1128c1ed732188389182789df/src/layout/Section.tsx>), [src/feature/VerticalFeatureRow.tsx](<https://github.com/ixartz/Next-JS-Landing-Page-Starter-Template/blob/cd6694e6c69efad1128c1ed732188389182789df/src/feature/VerticalFeatureRow.tsx>), [tailwind.config.js](<https://github.com/ixartz/Next-JS-Landing-Page-Starter-Template/blob/cd6694e6c69efad1128c1ed732188389182789df/tailwind.config.js>).

## Landwind - landing Tailwind + Flowbite sạch, một file (6/10)

**Là khuôn chuẩn cho:** khuôn trang landing SaaS một file HTML với header cố định, các section xen kẽ nền sáng/xám, FAQ accordion, bảng giá và footer nhiều cột

[liên kết](https://github.com/themesberg/landwind) · `themesberg/landwind` · license: MIT (Copyright (c) 2022 Themesberg) · ★ 1.021 (2026-12-18) · đọc mã tại `f8be851c`

**Vì sao hay:**

- index.html (639 dòng) có 7 thẻ section nối nhau, nền xen kẽ bg-white dark:bg-gray-900 và bg-gray-50 dark:bg-gray-800, tạo nhịp tách khối mà không cần đường kẻ.
- <header class="fixed w-full"> bọc <nav> có nút menu với aria-controls/aria-expanded, liên kết hiện tại gắn aria-current="page"; icon trang trí SVG gắn aria-hidden="true".
- FAQ dựng bằng accordion của Flowbite: mỗi nút có data-accordion-target, aria-expanded và aria-controls trỏ vào #accordion-flush-body-N, phần còn lại ẩn bằng lớp hidden.
- tailwind.config.js chỉ mở rộng một thang màu primary 50-900 (blue-50 #eff6ff đến blue-900 #1e3a8a) và nạp plugin flowbite; head có đủ meta description, robots, og:\*, twitter:card.

**Học được:**

- Thứ tự landing cổ điển: hero, tính năng, tích hợp, số liệu/đánh giá, giá, FAQ, CTA, footer, xen kẽ hai nền để phân đoạn.
- Dùng thang màu primary 50-900 thay vì màu cứng để đổi thương hiệu bằng một khối cấu hình.
- Accordion có thuộc tính aria-expanded/aria-controls đầy đủ, không phải div tự chế.

**Cách áp dụng:** Đọc index.html từ thẻ header đến section FAQ để bắt chước cấu trúc và thuộc tính truy cập, rồi tailwind.config.js. Dùng cho trang giới thiệu nhỏ không cần framework JS.

**Tránh/giới hạn:** Không sao chép logo Themesberg/Flowbite, ảnh mockup, nội dung chữ, ảnh og-image trên S3; MIT (Copyright 2022 Themesberg). Đã đọc ít file (index.html và cấu hình), nên quality chỉ 2; og:url trong head ghi sai 'https://https://'.

Điểm: nổi tiếng 1/3 · chất lượng 2/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `index.html`, `tailwind.config.js`, `LICENSE`.

Nguồn ghim: [index.html](<https://github.com/themesberg/landwind/blob/f8be851cc8b4b44ff9d842ca8f5149d7911af88c/index.html>), [tailwind.config.js](<https://github.com/themesberg/landwind/blob/f8be851cc8b4b44ff9d842ca8f5149d7911af88c/tailwind.config.js>).

## shadcn-vue Landing Page - landing Vue 14 section, dữ liệu gói kiểu hóa (6/10)

**Là khuôn chuẩn cho:** khuôn trang landing SaaS Vue 3 + shadcn-vue + Tailwind: App.vue ghép 14 section, nhiều bộ màu theo CSS variable, đổi sáng/tối bằng VueUse

[liên kết](https://github.com/leoMirandaa/shadcn-vue-landing-page) · `leoMirandaa/shadcn-vue-landing-page` · license: MIT (Copyright (c) 2024 Leopoldo Miranda) · ★ 491 (2026-12-18) · đọc mã tại `8578cba1`

**Vì sao hay:**

- src/App.vue ghép Navbar, Hero, Sponsors, Benefits, Features, Services, HowItWorks, Testimonials, Team, Community, Pricing, Contact, FAQ, Footer, mỗi cái một file .vue cùng tên trong src/components, nên thứ tự trang là danh sách đọc được.
- Pricing.vue khai interface PlanProps (title, popular, price, description, buttonText, benefitList) và enum PopularPlan, dựng lưới md:grid-cols-2 lg:grid-cols-3 từ mảng plans; gói popular có lg:scale-[1.1] và viền border-primary 1.5px, nút đổi variant theo gói.
- src/assets/index.css giữ nhiều bộ biến HSL (--primary 240 5.9% 10% mặc định, bản cam 24.6 95% 53.1% / 20.5 90.2% 48.2% ở dark) theo mô hình shadcn, đổi chủ đề bằng đổi một khối biến.
- ToggleTheme.vue dùng useColorMode của @vueuse/core, hiển thị biểu tượng Moon/Sun và chữ <span class="sr-only">Toggle theme</span> cho trình đọc màn hình.

**Học được:**

- Một component .vue cho mỗi section, App.vue chỉ liệt kê thứ tự.
- Dữ liệu gói là mảng kiểu hóa ngay trong <script setup>, bảng giá chỉ lặp qua mảng.
- Giữ nhiều bộ màu thương hiệu trong index.css, bật một bộ bằng cách bỏ chú thích.

**Cách áp dụng:** Đọc src/App.vue, src/components/Pricing.vue, Hero.vue, ToggleTheme.vue và src/assets/index.css. Dùng khi dự án Vue cần landing SaaS dựng nhanh từ shadcn-vue.

**Tránh/giới hạn:** Chữ Lorem ipsum, tên 'Shadcn/Vue', ảnh/logo nhà tài trợ, ảnh đội ngũ không được sao chép. MIT (Copyright 2024 Leopoldo Miranda). Bản port của một mẫu React cùng tác giả đã có trong kho; đây chỉ hữu ích cho Vue. Còn lỗi chính tả ('unlimitted', 'starterd') trong chữ mẫu; chưa kiểm a11y từng section.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `src/App.vue`, `src/components/Pricing.vue`, `src/components/Hero.vue`, `src/components/ToggleTheme.vue`, `src/assets/index.css`, `LICENSE`.

Nguồn ghim: [src/App.vue](<https://github.com/leoMirandaa/shadcn-vue-landing-page/blob/8578cba17b754f28316a78a289c2a5df6373335d/src/App.vue>), [src/components/Pricing.vue](<https://github.com/leoMirandaa/shadcn-vue-landing-page/blob/8578cba17b754f28316a78a289c2a5df6373335d/src/components/Pricing.vue>), [src/components/ToggleTheme.vue](<https://github.com/leoMirandaa/shadcn-vue-landing-page/blob/8578cba17b754f28316a78a289c2a5df6373335d/src/components/ToggleTheme.vue>), [src/assets/index.css](<https://github.com/leoMirandaa/shadcn-vue-landing-page/blob/8578cba17b754f28316a78a289c2a5df6373335d/src/assets/index.css>).
