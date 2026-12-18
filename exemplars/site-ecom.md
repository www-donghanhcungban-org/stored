<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Thương mại điện tử, bán lẻ (7 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## dotnet/eShop WebApp (cửa hàng AdventureWorks) (9/10)

**Là khuôn chuẩn cho:** khuôn trang cửa hàng thể thao ngoài trời kết xuất phía máy chủ: header + hero theo trang, danh mục có lọc/sắp xếp/phân trang, trạng thái rỗng và skeleton

[liên kết](https://github.com/dotnet/eShop/tree/main/src/WebApp) · `dotnet/eShop` · license: MIT (LICENSE, .NET Foundation and Contributors) · ★ 11.078 (2026-12-18) · đọc mã tại `f75cb1d7`

**Vì sao hay:**

- app.css khai báo hệ token trong :root: thang trung tính --neutral-0...900, màu thương hiệu --brand-green, lớp ngữ nghĩa --color-surface/ink/muted/line, --radius-sm 8px/--radius-md 12px, thang khoảng cách --space-1..9, --content-max: 120rem và --page-pad: clamp(1rem, 5vw, 10rem).
- Catalog.razor xử lý đủ ba trạng thái: skeleton (role="status", PageSize = 9 thẻ khung), kết quả rỗng (tiêu đề + nút xoá lọc) và danh sách; phân trang là nav aria-label, rel prev/next, aria-current="page", rút gọn số trang bằng dấu ba chấm qua GetPageTokens.
- Ô sắp xếp tự dựng bằng role="combobox"/listbox kèm aria-expanded, aria-controls, aria-selected; lọc và trang lưu trên query string (brand, type, page) nên liên kết chia sẻ được.
- HeaderBar.razor chỉ có một thanh topbar và hero thay tiêu đề/ảnh theo trang qua SectionOutlet; trang giỏ, đơn, thanh toán, chi tiết dùng hero thu gọn (is-compact).
- Chuyển động có kiềm chế: card-tilt.js nghiêng thẻ tối đa MAX = 4 độ chỉ với con trỏ chuẩn (hover: hover) và tắt khi prefers-reduced-motion; app.css bật @view-transition navigation: auto và có khối reduced-motion rút mọi animation về 0.001ms.

**Học được:**

- Mọi trang danh sách cần ba trạng thái (đang tải, rỗng có hành động, có dữ liệu) và phân trang truy cập được với aria-current.
- Đặt token theo ba tầng: thang trung tính -> vai trò (surface/ink/line) -> thành phần (accent, ring); đổi giao diện chỉ sửa tầng giữa.
- Một hero dùng chung, đổi nội dung theo trang bằng slot (SectionOutlet) thay vì mỗi trang tự dựng.
- Hiệu ứng nghiêng/đổi trang là tăng cường, luôn có nhánh prefers-reduced-motion và kiểm @supports.

**Cách áp dụng:** Đọc src/WebApp/wwwroot/css/app.css (token), rồi Catalog.razor và Catalog.razor.css. Dùng cho cửa hàng kết xuất máy chủ (Blazor, Razor, hoặc chuyển ý tưởng sang framework khác) cần danh mục có lọc và phân trang.

**Tránh/giới hạn:** Không sao chép ảnh, logo AdventureWorks, font Plus Jakarta Sans đóng gói sẵn hay văn bản thương hiệu. License MIT (.NET Foundation and Contributors): giữ thông báo bản quyền. Mã gắn với Blazor và microservice phía sau; chatbot và phần backend không thuộc phạm vi học ở đây. Chưa chạy.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/WebApp/wwwroot/css/app.css`, `src/WebApp/Components/Pages/Catalog/Catalog.razor`, `src/WebApp/Components/Pages/Catalog/Catalog.razor.css`, `src/WebApp/Components/Layout/HeaderBar.razor`, `src/WebApp/wwwroot/js/card-tilt.js`, `src/WebApp/Components/Pages/Item/ItemPage.razor`.

## Bagisto Next.js Commerce (storefront headless) (9/10)

**Là khuôn chuẩn cho:** khuôn trang thương mại điện tử headless: trang chủ ghép từ các khối do CMS khai báo, thẻ sản phẩm có giá khuyến mãi, thanh toán chia bước

[liên kết](https://github.com/bagisto/nextjs-commerce) · `bagisto/nextjs-commerce` · license: MIT (license.md, Copyright 2023 Vercel, Inc.) · ★ 6.556 (2026-12-18) · đọc mã tại `6cd5acdf`

**Vì sao hay:**

- Trang chủ (src/app/(public)/page.tsx) chỉ lấy GET\_THEME\_CUSTOMIZATION với revalidate = 3600 rồi bọc Suspense có ThemeSkeleton; RenderThemeCustomization sắp các khối theo sortOrder và switch theo node.type (image\_carousel, product\_carousel...), nên người quản trị đổi thứ tự section không cần sửa mã.
- globals.css khai báo token bằng @theme của Tailwind 4: màu ngữ nghĩa (--color-primary: #2563eb, --color-danger, --color-success, --color-border), mốc responsive riêng (--breakpoint-xxs 375px ... --breakpoint-xxl: 1470px) và chế độ tối qua .dark đổi --background/--foreground.
- ProductCard.tsx dựng thẻ lặp lại: ảnh tỉ lệ aspect-[353/283] kèm thuộc tính sizes theo viewport, nút yêu thích/so sánh chỉ hiện khi group-hover, nhãn 'As low as'/'Starting at' cho sản phẩm configurable/grouped, giá gốc gạch ngang khi có specialPrice.
- Checkout stepper (components/checkout/stepper/index.tsx) tạo danh sách bước bằng useMemo, tự bỏ bước giao hàng khi isShippingRequired(cart) sai (hàng tải về); bước hoàn tất mới mở nội dung.
- layout.tsx nạp font Outfit qua next/font với display: "optional" và biến --font-outfit, thêm SpeculationRules để tải trước trang.

**Học được:**

- Dựng trang chủ cửa hàng như danh sách khối dữ liệu (type + options + sortOrder) rồi ánh xạ sang component, kèm skeleton riêng cho từng khối.
- Đặt token màu theo vai trò (primary, danger, success, muted, border, surface-\*) ngay trong @theme thay vì mã hex rải rác; thêm mốc breakpoint theo thiết bị thật của cửa hàng.
- Thẻ sản phẩm: ảnh tỉ lệ cố định để tránh nhảy bố cục, hành động phụ ẩn đến khi hover, giá khuyến mãi hiển thị cạnh giá gạch.
- Checkout chia bước là mảng cấu hình, bước nào không áp dụng thì loại khỏi mảng thay vì rẽ nhánh trong JSX.

**Cách áp dụng:** Đọc src/app/globals.css rồi RenderThemeCustomization.tsx và ProductCard.tsx trước. Dùng khuôn khối-theo-dữ-liệu và token @theme cho cửa hàng headless dùng bất kỳ backend GraphQL nào (Next.js 15+ và Tailwind 4).

**Tránh/giới hạn:** Không sao chép logo, ảnh, văn bản thương hiệu Bagisto/Vercel. License MIT (Copyright Vercel, Inc., đọc ở license.md): giữ thông báo bản quyền khi lấy mã. Mã phụ thuộc backend Bagisto GraphQL và HeroUI; layout.tsx có một thẻ span ẩn chứa chuỗi mã hoá (watermark) không rõ mục đích, không nên chép. Chưa chạy, chưa kiểm hiển thị thật.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/app/globals.css`, `src/app/layout.tsx`, `src/app/(public)/page.tsx`, `src/components/home/RenderThemeCustomization.tsx`, `src/components/catalog/product/ProductCard.tsx`, `src/components/checkout/stepper/index.tsx`.

## MERN Ecommerce: bộ SCSS cửa hàng theo từng khối (8/10)

**Là khuôn chuẩn cho:** khuôn trang cửa hàng online nhiều khối (lưới sản phẩm, giỏ hàng trượt, wishlist, thanh toán) với SCSS tách một file mỗi khối giao diện

[liên kết](https://github.com/mohamedsamara/mern-ecommerce/tree/7f73dfbd68a27b6945fe7fbf654067004816d09e/client/app/styles/core) · `mohamedsamara/mern-ecommerce` · license: MIT (Copyright 2019 Mohamed Samara) · ★ 1.970 (2026-12-18) · đọc mã tại `7f73dfbd`

**Vì sao hay:**

- client/app/styles/core/core.scss nạp theo thứ tự variables, mixins, layout, utils rồi tới từng khối (header, footer, cart, product, wishlist, order...): mỗi khối thương mại điện tử có đúng một file \_\*.scss, dễ tìm và dễ gỡ.
- \_variables.scss gom token một chỗ: $primary-color #2962ff, $font-family Poppins, thang chữ $font-size-x-small 12px tới $font-size-x-huge 24px, $layout-max-width 1200px, $layout-transition-speed 0.3s, độ bo $border-radius-default 3px.
- \_product.scss dựng lưới thẻ sản phẩm bằng media-breakpoint-up: 2 cột từ md, 3 cột từ lg, 4 cột từ xl với grid-gap 12px; mô tả cắt dòng bằng mixin text-ellipsis(2) định nghĩa ở \_mixins.scss.
- \_cart.scss làm giỏ hàng mini dạng ngăn kéo: position fixed, right -100% khi đóng, 470px bề rộng và 88% trên màn hình xs; containers/Navigation/index.js đổi class mini-cart-open cùng lớp phủ dark-overflow.
- containers/Homepage/index.js bố cục trang chủ chỉ là hàng carousel banner (banners.json) kẹp hai cột banner, dùng order-lg-1/2/3 để đổi thứ tự cột theo màn hình.

**Học được:**

- Tách SCSS theo khối nghiệp vụ (cart, order, wishlist, review...) cùng một file tổng core.scss để thêm tính năng không đụng khối khác.
- Giữ toàn bộ màu, cỡ chữ, bo góc, tốc độ chuyển trong một file biến rồi chỉ tham chiếu biến trong khối.
- Giỏ hàng dạng ngăn kéo cố định bên phải kèm lớp phủ, thu về 88% bề rộng trên mobile.
- Lưới sản phẩm tăng cột theo breakpoint (2/3/4) với gap cố định, thẻ cao bằng nhau bằng height 100% và flex dọc.

**Cách áp dụng:** Đọc client/app/styles/core/\_variables.scss, core.scss rồi \_product.scss và \_cart.scss. Bắt chước cấu trúc file theo khối và lưới 2/3/4 cột cho cửa hàng nhỏ dùng Bootstrap/reactstrap; thay token bằng bảng màu của thương hiệu mình.

**Tránh/giới hạn:** Không sao chép ảnh banner (client/public/images), logo, nội dung mẫu, font Poppins theo license riêng của nó. LICENSE là MIT (Copyright 2019 Mohamed Samara), giữ thông báo bản quyền nếu chép mã. Các thẻ img trong Homepage và nhiều chỗ thiếu thuộc tính alt, đừng bắt chước điểm này. Dùng class component cũ của React và Bootstrap 4 qua reactstrap; chưa kiểm hiển thị thực tế.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `client/app/styles/core/_variables.scss`, `client/app/styles/core/core.scss`, `client/app/styles/core/_product.scss`, `client/app/styles/core/_cart.scss`, `client/app/styles/core/_mixins.scss`, `client/app/containers/Homepage/index.js`, `client/app/containers/Navigation/index.js`.

## Svelte Commerce: storefront theo theme và hợp đồng UX (8/10)

**Là khuôn chuẩn cho:** khuôn trang cửa hàng online nhiều theme: token màu bằng biến CSS theo data-theme, thư viện section trang chủ, thẻ sản phẩm có giá theo biến thể, SEO JSON-LD

[liên kết](https://github.com/itswadesh/svelte-commerce/tree/b7cce7ab7cb1537839745a9290ecd55b9767f7ca/src/lib/theme) · `itswadesh/svelte-commerce` · license: MIT (Copyright 2025 Svelte Commerce contributors) · ★ 1.837 (2026-12-18) · đọc mã tại `b7cce7ab`

**Vì sao hay:**

- src/app.css định nghĩa token HSL ở :root rồi ghi đè theo [data-theme='default'|'wine'|'organic'|'lime'|'noor'] gồm --radius (default 8px, wine 0px) và cặp --font-heading/--font-body: đổi giao diện cả cửa hàng bằng một thuộc tính ở nút gốc.
- src/lib/theme/sections/index.ts là thư viện section (banner, tile-grid, product-grid, newsletter): trang chủ là danh sách loại section kèm tùy chọn, thêm theme không cần thêm component mới.
- DefaultProductCard.svelte tính khoảng giá từ min/max giá các biến thể, lấy một tên hiển thị dùng chung cho chữ, tooltip, alt và nhãn liên kết, tỉ lệ ảnh lấy từ productImageAspectRatio của cửa hàng; comment trong file nêu lỗi đã gặp.
- Phông Inter tự lưu trong app.css với font-display swap, unicode-range tách latin / latin-ext và một file riêng 1KB cho ký hiệu rupee, kèm giải thích đo thời gian ở comment; +layout.svelte preload phông.
- UX\_SYSTEM.md (10 mục: bối cảnh, bản đồ mã, hướng sản phẩm, kiến trúc, luật UX, trạng thái, a11y, prompt chủ, mẫu tác vụ trang, định nghĩa xong) là hợp đồng UX cho agent, đặt mục tiêu WCAG 2.2 AA; seo/structured-data.svelte phát JSON-LD.

**Học được:**

- Tách token (màu, radius, font) khỏi component bằng biến CSS dưới data-theme để chuyển theme không đụng markup.
- Dựng trang chủ từ danh sách section có kiểu thay vì cố định layout; nội dung theme mặc định nằm trong homepage-content.ts và được dữ liệu cửa hàng ghi đè từng phần.
- Thẻ sản phẩm phải xử lý giá theo biến thể, ảnh thiếu, nhãn và tỉ lệ khung ảnh từ cấu hình, không cứng hóa.
- Viết một file hợp đồng UX cố định cho agent (phạm vi, luật, định nghĩa xong) rồi mỗi tác vụ trang chỉ ghi một hai dòng.

**Cách áp dụng:** Đọc UX\_SYSTEM.md, src/app.css (khối :root và [data-theme]), src/lib/theme/sections/index.ts rồi DefaultProductCard.svelte. Bắt chước cơ chế theme bằng data-theme và thư viện section cho storefront SvelteKit/Tailwind; dùng thẻ sản phẩm làm đối chiếu ca biên giá.

**Tránh/giới hạn:** Không sao chép ảnh, logo, nội dung mẫu (jewellery demo arialshop.com/Litekart), tên 'Queens' và 'YsabeauInfant' (comment nói file font bản quyền không có trong repo). Phông Inter theo SIL OFL riêng. Mã phụ thuộc @misiki/kitcommerce-core và backend nên không chạy độc lập; mã dùng Svelte 5 runes và Tailwind 3.4. LICENSE MIT (Svelte Commerce contributors); chưa chạy thử.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/app.css`, `UX_SYSTEM.md`, `tailwind.config.ts`, `src/lib/theme/sections/index.ts`, `src/lib/theme/default/DefaultProductCard.svelte`, `src/lib/theme/default/homepage-content.ts`, `src/lib/theme/homepages.ts`, `src/routes/(www)/+page.svelte`.

## Relivator: trang chủ cửa hàng Next.js với Tailwind v4 và oklch (8/10)

**Là khuôn chuẩn cho:** khuôn trang chủ và trang chi tiết sản phẩm cửa hàng Next.js App Router: hero, lưới danh mục, sản phẩm nổi bật, khối thân thiện a11y

[liên kết](https://github.com/reliverse/relivator/blob/cec98a9cab382d28dfe5b4ed0de444f33c455cb5/src/app/page.tsx) · `reliverse/relivator` · license: MIT (Copyright 2025 Nazar Kornienko, Reliverse) · ★ 1.564 (2026-12-18) · đọc mã tại `a1871b00`

**Vì sao hay:**

- src/app/page.tsx chia trang thành các <section> theo thứ tự: banner, hero (py-24 md:py-32 với lớp lưới nền), Shop by Category, Featured Products (bg-muted/50), rồi các khối còn lại; nhịp đệm đọc từ py-12 md:py-16 lặp lại.
- Lưới danh mục dùng grid-cols-2 md:grid-cols-4 gap-4 md:gap-6; mỗi thẻ là Link với aria-label theo tên danh mục, rounded-2xl, hover:shadow-lg, ảnh có alt theo tên danh mục.
- src/css/globals.css dùng Tailwind v4 (@import "tailwindcss", @theme) và toàn bộ token ở dạng oklch (--background, --primary, --muted-foreground, --radius: 0.625rem) cho :root và .dark.
- header/header.tsx sticky top-0 z-40 với bg-background/95 và backdrop-blur, chuyển md:flex / md:hidden giữa menu desktop và mobile.
- products/[id]/page.tsx chia hai cột md:grid-cols-2, nút số lượng có aria-label Decrease/Increase quantity, vùng tồn kho aria-live polite, điểm sao có aria-label Rating x out of 5.

**Học được:**

- Trang chủ cửa hàng nên là chuỗi section có tiêu đề h2 + gạch nhấn + đoạn mô tả, xen kẽ nền trắng và bg-muted/50.
- Token oklch theo bộ tên shadcn (background, card, primary, muted, accent, destructive, ring, sidebar) giúp đổi tối/sáng bằng class .dark.
- Điều khiển chỉ có biểu tượng phải có aria-label; thông báo trạng thái đặt trong vùng aria-live.
- Header dính trên cùng mờ nền để giữ ngữ cảnh khi cuộn.

**Cách áp dụng:** Đọc src/app/page.tsx, src/css/globals.css, src/ui/components/header/header.tsx rồi products/[id]/page.tsx. Bắt chước nhịp section và chi tiết a11y cho trang chủ cửa hàng Tailwind; chuyển token sang bảng màu của dự án.

**Tránh/giới hạn:** Không sao chép ảnh, nội dung và nhãn hiệu (banner Ukraine, tên thiết bị, 'Relivator'/'Reliverse'). Trang dựa nhiều vào dữ liệu mẫu cứng trong mã; một số khối là sample. LICENSE MIT (Nazar Kornienko, Reliverse), giữ thông báo bản quyền. Chưa chạy thử, chưa đo hiệu năng.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/app/page.tsx`, `src/css/globals.css`, `src/ui/components/header/header.tsx`, `src/app/products/[id]/page.tsx`, `src/app/layout.tsx`.

## c-shopping (cửa hàng Next.js kiểu marketplace) (7/10)

**Là khuôn chuẩn cho:** khuôn trang chủ cửa hàng tổng hợp: slider, danh mục, banner xen kẽ, dải cam kết dịch vụ, bộ lọc dạng modal trên di động

[liên kết](https://github.com/huanghanzhilian/c-shopping) · `huanghanzhilian/c-shopping` · license: MIT (LICENSE, Copyright 2024 Jipeng Huang) · ★ 2.412 (2026-12-18) · đọc mã tại `e649ac49`

**Vì sao hay:**

- Trang chủ (app/(main)/(client-layout)/page.js, 67 dòng) xếp section theo thứ tự rõ: MainSlider, DiscountSlider, Categories, BannerOne, BestSellsSlider, BannerTwo, MostFavouraiteProducts, trong container space-y-24; dữ liệu slider/banner lấy theo loại 'one'/'two' của danh mục gốc.
- Lớp CSS dùng lại gọn: styles/abstracts/components.css định nghĩa .icon, .flex-center, .text-field\_\_input, .button, .dropdown bằng @apply; tailwind.config.js chỉ thêm một bóng đổ shadow-3xl nên hệ trực quan ít token, dễ đọc.
- ProductCard.jsx đổi bố cục theo màn hình: hàng ngang ở mobile (ảnh 26vw), cột ở sm trở lên, chiều cao thẻ cố định sm:h-[540px] xl:h-[470px], chấm màu tối đa 3 rồi dấu cộng, tiêu đề cắt bằng truncate(…, 70/90).
- Services.jsx là dải 5 cam kết (giao nhanh, hỗ trợ 24/7, trả tiền khi nhận, đổi trả 7 ngày, hàng chính hãng) chỉ hiện từ lg (hidden ... lg:flex); Filter.jsx mở bộ lọc trong Modal effect="bottom-to-top" trên di động.
- DiscountSlider.jsx dùng Swiper với slidesPerView={2} và breakpoint 490 chuyển 3 thẻ.

**Học được:**

- Sắp trang chủ cửa hàng: slider chính, ưu đãi, danh mục, banner, bán chạy, được yêu thích; banner có hai kiểu để xen kẽ nhịp.
- Dải cam kết dịch vụ dưới header là mảng {name, icon} đơn giản, ẩn ở mobile để đỡ chật.
- Bộ lọc chuyển thành modal trượt từ dưới lên ở màn nhỏ, còn sidebar ở màn lớn.
- Gom lớp tiện ích dùng nhiều lần vào @layer components thay vì lặp chuỗi class.

**Cách áp dụng:** Đọc page.js, rồi components/product/ProductCard.jsx và styles/abstracts/components.css. Dùng thứ tự section và thẻ sản phẩm đáp ứng cho cửa hàng nhỏ-vừa dùng Next.js + Tailwind 3.

**Tránh/giới hạn:** Không sao chép nội dung tiếng Trung, biểu tượng, ảnh, font Vazir (styles/fonts/vazir.css) hoặc tên thương hiệu. layout.js đặt lang="en" trong khi chữ là tiếng Trung, và nhiều chuỗi/hard-code, ít aria: không bắt chước phần a11y. License MIT (LICENSE đọc được). Chưa chạy hay kiểm hiển thị.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `app/(main)/(client-layout)/page.js`, `tailwind.config.js`, `styles/abstracts/base.css`, `styles/abstracts/components.css`, `components/Services.jsx`, `components/product/ProductCard.jsx`, `components/sliders/DiscountSlider.jsx`, `components/filter/Filter.jsx`.

## Ecommerce CodeIgniter Bootstrap: cửa hàng PHP nhiều template (7/10)

**Là khuôn chuẩn cho:** khuôn trang cửa hàng PHP truyền thống nhiều template thay được, trang chủ có carousel, lọc danh mục/thương hiệu, lưới sản phẩm và phân trang

[liên kết](https://github.com/kirilkirkov/Ecommerce-CodeIgniter-Bootstrap/tree/a15c61f7c150f70805514667e2d293d1beaabb7b/application/views/templates/clothesshop) · `kirilkirkov/Ecommerce-CodeIgniter-Bootstrap` · license: MIT (Copyright 2017 Kiril Kirkov) · ★ 1.439 (2026-12-18) · đọc mã tại `ab4665a2`

**Vì sao hay:**

- application/views/templates có 5 template (clothesshop, greenlabel, onepage, redlabel, wind2026), mỗi template cùng bộ trang: home, view\_product, shopping\_cart, checkout, blog, contacts, vendor; thư mục \_parts giữ header/footer.
- clothesshop/home.php xếp trang: carousel sản phẩm nổi bật (col-sm-8) + cột bán chạy (col-sm-4), đường kẻ h-line, nhãn Categories, Brands, rồi lưới 'col-sm-4 col-md-3' và phân trang; bộ lọc có nút xóa và nút thu gọn riêng cho màn hình xs.
- \_parts/header.php đặt meta description, keywords và bộ og:title/og:description/og:url/og:type/og:image; dữ liệu đưa qua htmlspecialchars; ảnh carousel có alt lấy từ tên sản phẩm kèm ảnh dự phòng no-image.
- Chữ giao diện đi qua lang('...') (categories, brands, no\_products...) nên đa ngôn ngữ chuyển được; trạng thái rỗng dùng khối alert thay vì để trống.
- assets/css/custom.css chỉ 200 dòng, hai điểm gãy max-width 767px và 480px, phần còn lại dựa vào Bootstrap 3.

**Học được:**

- Tách template thành thư mục có cùng danh sách file trang để đổi giao diện cửa hàng mà không đổi controller.
- Trang chủ cửa hàng: slider nổi bật + cột bán chạy, sau đó bộ lọc danh mục/thương hiệu, lưới sản phẩm, phân trang.
- Luôn có trạng thái rỗng (không có sản phẩm / không có danh mục con) và ảnh dự phòng.
- Đặt thẻ og: và description ở header dùng chung, escape bằng htmlspecialchars.

**Cách áp dụng:** Đọc application/views/templates/clothesshop/home.php, \_parts/header.php và assets/css/custom.css, so với greenlabel hoặc onepage để thấy cách một bộ trang đổi diện mạo. Bắt chước cấu trúc trang chủ và bộ lọc cho cửa hàng PHP/Bootstrap nhỏ.

**Tránh/giới hạn:** Giao diện Bootstrap 3 và jQuery khá cũ, màu hard-code trong CSS, không có token; không bắt chước phần liên kết giới thiệu ẩn của tác giả trong header (id kk-refer-gh). Không sao chép ảnh, logo, chuỗi ngôn ngữ, nội dung mẫu. Không phải toàn bộ template được đọc (chỉ clothesshop). LICENSE MIT (Kiril Kirkov); chưa chạy thử.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `application/views/templates/clothesshop/home.php`, `application/views/templates/clothesshop/_parts/header.php`, `application/views/templates/clothesshop/assets/css/custom.css`, `application/config/constants.php`.
