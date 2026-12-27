<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Luật, tài chính, ngân hàng, bảo hiểm (2 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Financial Starter: website đa ngôn ngữ cho đội tài chính, Astro + Storyblok headless (5/10)

**Là khuôn chuẩn cho:** khuôn website thương hiệu tài chính dựng từ khối nội dung CMS: hero, số liệu, báo cáo, đội ngũ, cố vấn, lời chứng thực, đối tác, chuyển ngôn ngữ

[liên kết](https://github.com/bejamas/astro-storyblok-finance-starter) · `bejamas/astro-storyblok-finance-starter` · license: Không có LICENSE · ★ 43 (2026-12-18) · đọc mã tại `c99b0859`

**Vì sao hay:**

- src/storyblok/ mỗi khối nội dung một component Astro (Hero, StatsSection, ReportsSection, TeamSection, AdvisersSection, TestimonialsSection, PartnersSection, BannerCta), biên tập viên ghép trang từ CMS.
- src/layouts/Layout.astro lấy màu chính từ datasource 'colors' của CMS gán vào biến CSS --primary, kèm đủ meta SEO (og, twitter) lấy từ blok.metatags.
- src/storyblok/StatsSection.astro: lưới 4 cột thẻ số liệu cỡ lớn, thẻ nhấn mạnh đổi sang bg-primary; ReportCard.astro dùng Image tối ưu, tiêu đề liên kết có hiệu ứng mũi tên.
- src/locales/ (en, es) + src/middleware.js (storyblokPreviewMiddleware); src/pages/llms.txt.js và llms-full.txt.js phát nội dung cho máy; README nêu A/B test PostHog và Netlify.

**Học được:**

- Trang là chuỗi khối nội dung có kiểu, quản lý bằng CMS thay vì sửa code.
- Màu thương hiệu đổi từ CMS qua biến CSS.
- Số liệu lớn trong thẻ là ngôn ngữ thị giác chính cho tài chính.
- Có llms.txt và i18n sẵn.

**Cách áp dụng:** Đọc src/layouts/Layout.astro, src/storyblok/StatsSection.astro, src/components/ReportCard.astro và README.md. Dùng cho site quỹ đầu tư, công ty tư vấn tài chính, fintech cần nhiều ngôn ngữ.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách tổ chức, không sao chép mã, nội dung hay asset. Cần tài khoản Storyblok và Netlify; ảnh, nội dung báo cáo, tên đội ngũ trong template là của tác giả. Ngành tài chính cần công bố rủi ro và tuân thủ pháp lý riêng, không có trong template.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `src/layouts/Layout.astro`, `src/storyblok/StatsSection.astro`, `src/components/ReportCard.astro`, `src/middleware.js`.

Nguồn ghim: [README.md](<https://github.com/bejamas/astro-storyblok-finance-starter/blob/c99b08596586ecdb7dc01f6ce6597d49ed2fe3e7/README.md>), [src/layouts/Layout.astro](<https://github.com/bejamas/astro-storyblok-finance-starter/blob/c99b08596586ecdb7dc01f6ce6597d49ed2fe3e7/src/layouts/Layout.astro>), [src/storyblok/StatsSection.astro](<https://github.com/bejamas/astro-storyblok-finance-starter/blob/c99b08596586ecdb7dc01f6ce6597d49ed2fe3e7/src/storyblok/StatsSection.astro>), [src/components/ReportCard.astro](<https://github.com/bejamas/astro-storyblok-finance-starter/blob/c99b08596586ecdb7dc01f6ce6597d49ed2fe3e7/src/components/ReportCard.astro>), [src/middleware.js](<https://github.com/bejamas/astro-storyblok-finance-starter/blob/c99b08596586ecdb7dc01f6ce6597d49ed2fe3e7/src/middleware.js>).

## HooBank: landing page ngân hàng/thanh toán tối màu với Next.js, Tailwind v4 và GSAP (5/10)

**Là khuôn chuẩn cho:** khuôn landing fintech: hero lớn với gradient chữ, thanh số liệu, khối lợi ích, thẻ thanh toán, đánh giá, logo đối tác, CTA và footer

[liên kết](https://github.com/omunite215/Project_Hoobank) · `omunite215/Project_Hoobank` · license: Không có LICENSE (README có badge MIT nhưng không có file điều khoản) · ★ 26 (2026-12-18) · đọc mã tại `842079ff`

**Vì sao hay:**

- app/page.tsx ghép thứ tự Navbar, Hero, Stats, Business, Billing, CardDeal, Testimonials, Clients, CTA, Footer; mỗi section một component.
- app/styles/globals.css khai báo @theme của Tailwind v4: màu primary #00040f, secondary #00f6ff, breakpoint tuỳ chỉnh (xs 480, ss 620...), font Poppins; thêm text-gradient và gradient nền.
- app/hooks/useReveal.ts dùng GSAP ScrollTrigger với các biến thể (nav, slide-left, slide-right, fade-left, zoom); CSS ẩn phần tử trước khi animate và có <noscript> dự phòng.
- app/components/Hero.tsx: huy hiệu khuyến mãi, tiêu đề 72px gradient 'Next Generation Payment Method', khối ảnh có gradient mờ; app/constants/index.ts giữ dữ liệu nav, thống kê, đánh giá.

**Học được:**

- Trang landing là danh sách section ngắn, dữ liệu tách vào constants.
- Khai token màu, breakpoint, font trong @theme của Tailwind v4.
- Hook reveal chung cho animation cuộn, có phương án khi tắt JS.
- Gradient chữ và gradient nền tạo nhận diện tối-neon cho fintech.

**Cách áp dụng:** Đọc app/page.tsx, app/components/Hero.tsx, app/hooks/useReveal.ts và app/styles/globals.css. Dùng cho landing ví điện tử, thẻ, ngân hàng số; cần bổ sung nội dung pháp lý, công bố phí/lãi suất.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách tổ chức, không sao chép mã, nội dung hay asset. README có badge MIT nhưng repo không có file LICENSE. Ảnh, logo đối tác (airbnb, binance, coinbase, dropbox trong constants) và thương hiệu HooBank là của tác giả hoặc bên thứ ba; nội dung mẫu không có công bố pháp lý, phí, lãi suất của ngành tài chính.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `app/page.tsx`, `app/components/Hero.tsx`, `app/styles/globals.css`, `app/hooks/useReveal.ts`, `app/constants/index.ts`.

Nguồn ghim: [README.md](<https://github.com/omunite215/Project_Hoobank/blob/842079ff9c0c13fc28973f3073602df421e2ca23/README.md>), [app/page.tsx](<https://github.com/omunite215/Project_Hoobank/blob/842079ff9c0c13fc28973f3073602df421e2ca23/app/page.tsx>), [app/components/Hero.tsx](<https://github.com/omunite215/Project_Hoobank/blob/842079ff9c0c13fc28973f3073602df421e2ca23/app/components/Hero.tsx>), [app/styles/globals.css](<https://github.com/omunite215/Project_Hoobank/blob/842079ff9c0c13fc28973f3073602df421e2ca23/app/styles/globals.css>), [app/hooks/useReveal.ts](<https://github.com/omunite215/Project_Hoobank/blob/842079ff9c0c13fc28973f3073602df421e2ca23/app/hooks/useReveal.ts>), [app/constants/index.ts](<https://github.com/omunite215/Project_Hoobank/blob/842079ff9c0c13fc28973f3073602df421e2ca23/app/constants/index.ts>).
