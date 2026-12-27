<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Thương mại điện tử, bán lẻ (18 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## dotnet/eShop WebApp (cửa hàng AdventureWorks) (9/10)

**Là khuôn chuẩn cho:** khuôn trang cửa hàng thể thao ngoài trời kết xuất phía máy chủ: header + hero theo trang, danh mục có lọc/sắp xếp/phân trang, trạng thái rỗng và skeleton

[liên kết](https://github.com/dotnet/eShop/tree/f75cb1d7f56b6a65dbe0eb578a3e8317a542d6bd/src/WebApp) · `dotnet/eShop` · license: MIT (LICENSE, .NET Foundation and Contributors) · ★ 11.078 (2026-12-18) · đọc mã tại `f75cb1d7`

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

Nguồn ghim: [src/WebApp/wwwroot/css/app.css](<https://github.com/dotnet/eShop/blob/f75cb1d7f56b6a65dbe0eb578a3e8317a542d6bd/src/WebApp/wwwroot/css/app.css>), [src/WebApp/Components/Pages/Catalog/Catalog.razor](<https://github.com/dotnet/eShop/blob/f75cb1d7f56b6a65dbe0eb578a3e8317a542d6bd/src/WebApp/Components/Pages/Catalog/Catalog.razor>), [src/WebApp/Components/Pages/Catalog/Catalog.razor.css](<https://github.com/dotnet/eShop/blob/f75cb1d7f56b6a65dbe0eb578a3e8317a542d6bd/src/WebApp/Components/Pages/Catalog/Catalog.razor.css>), [src/WebApp/Components/Layout/HeaderBar.razor](<https://github.com/dotnet/eShop/blob/f75cb1d7f56b6a65dbe0eb578a3e8317a542d6bd/src/WebApp/Components/Layout/HeaderBar.razor>), [src/WebApp/wwwroot/js/card-tilt.js](<https://github.com/dotnet/eShop/blob/f75cb1d7f56b6a65dbe0eb578a3e8317a542d6bd/src/WebApp/wwwroot/js/card-tilt.js>), [src/WebApp/Components/Pages/Item/ItemPage.razor](<https://github.com/dotnet/eShop/blob/f75cb1d7f56b6a65dbe0eb578a3e8317a542d6bd/src/WebApp/Components/Pages/Item/ItemPage.razor>).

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

Nguồn ghim: [src/app/globals.css](<https://github.com/bagisto/nextjs-commerce/blob/6cd5acdf7ae15a160f7b32bdb12e1d9044cf160c/src/app/globals.css>), [src/app/layout.tsx](<https://github.com/bagisto/nextjs-commerce/blob/6cd5acdf7ae15a160f7b32bdb12e1d9044cf160c/src/app/layout.tsx>), [src/app/(public)/page.tsx](<https://github.com/bagisto/nextjs-commerce/blob/6cd5acdf7ae15a160f7b32bdb12e1d9044cf160c/src/app/(public)/page.tsx>), [src/components/home/RenderThemeCustomization.tsx](<https://github.com/bagisto/nextjs-commerce/blob/6cd5acdf7ae15a160f7b32bdb12e1d9044cf160c/src/components/home/RenderThemeCustomization.tsx>), [src/components/catalog/product/ProductCard.tsx](<https://github.com/bagisto/nextjs-commerce/blob/6cd5acdf7ae15a160f7b32bdb12e1d9044cf160c/src/components/catalog/product/ProductCard.tsx>), [src/components/checkout/stepper/index.tsx](<https://github.com/bagisto/nextjs-commerce/blob/6cd5acdf7ae15a160f7b32bdb12e1d9044cf160c/src/components/checkout/stepper/index.tsx>).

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

Nguồn ghim: [client/app/styles/core/\_variables.scss](<https://github.com/mohamedsamara/mern-ecommerce/blob/7f73dfbd68a27b6945fe7fbf654067004816d09e/client/app/styles/core/_variables.scss>), [client/app/styles/core/core.scss](<https://github.com/mohamedsamara/mern-ecommerce/blob/7f73dfbd68a27b6945fe7fbf654067004816d09e/client/app/styles/core/core.scss>), [client/app/styles/core/\_product.scss](<https://github.com/mohamedsamara/mern-ecommerce/blob/7f73dfbd68a27b6945fe7fbf654067004816d09e/client/app/styles/core/_product.scss>), [client/app/styles/core/\_cart.scss](<https://github.com/mohamedsamara/mern-ecommerce/blob/7f73dfbd68a27b6945fe7fbf654067004816d09e/client/app/styles/core/_cart.scss>), [client/app/containers/Homepage/index.js](<https://github.com/mohamedsamara/mern-ecommerce/blob/7f73dfbd68a27b6945fe7fbf654067004816d09e/client/app/containers/Homepage/index.js>).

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

Nguồn ghim: [src/app.css](<https://github.com/itswadesh/svelte-commerce/blob/b7cce7ab7cb1537839745a9290ecd55b9767f7ca/src/app.css>), [UX\_SYSTEM.md](<https://github.com/itswadesh/svelte-commerce/blob/b7cce7ab7cb1537839745a9290ecd55b9767f7ca/UX_SYSTEM.md>), [src/lib/theme/sections/index.ts](<https://github.com/itswadesh/svelte-commerce/blob/b7cce7ab7cb1537839745a9290ecd55b9767f7ca/src/lib/theme/sections/index.ts>), [src/lib/theme/default/DefaultProductCard.svelte](<https://github.com/itswadesh/svelte-commerce/blob/b7cce7ab7cb1537839745a9290ecd55b9767f7ca/src/lib/theme/default/DefaultProductCard.svelte>), [tailwind.config.ts](<https://github.com/itswadesh/svelte-commerce/blob/b7cce7ab7cb1537839745a9290ecd55b9767f7ca/tailwind.config.ts>).

## Relivator: trang chủ cửa hàng Next.js với Tailwind v4 và oklch (8/10)

**Là khuôn chuẩn cho:** khuôn trang chủ và trang chi tiết sản phẩm cửa hàng Next.js App Router: hero, lưới danh mục, sản phẩm nổi bật, khối thân thiện a11y

[liên kết](https://github.com/reliverse/relivator/blob/a1871b006ab09df647b99fc71d3c080acd797e24/src/app/page.tsx) · `reliverse/relivator` · license: MIT (Copyright 2025 Nazar Kornienko, Reliverse) · ★ 1.564 (2026-12-18) · đọc mã tại `a1871b00`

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

Nguồn ghim: [src/app/page.tsx](<https://github.com/reliverse/relivator/blob/a1871b006ab09df647b99fc71d3c080acd797e24/src/app/page.tsx>), [src/css/globals.css](<https://github.com/reliverse/relivator/blob/a1871b006ab09df647b99fc71d3c080acd797e24/src/css/globals.css>), [src/ui/components/header/header.tsx](<https://github.com/reliverse/relivator/blob/a1871b006ab09df647b99fc71d3c080acd797e24/src/ui/components/header/header.tsx>), [src/app/products/\\[id\\]/page.tsx](<https://github.com/reliverse/relivator/blob/a1871b006ab09df647b99fc71d3c080acd797e24/src/app/products/[id]/page.tsx>).

## GoCart - cửa hàng đa nhà bán (Next.js + Tailwind) (8/10)

**Là khuôn chuẩn cho:** khuôn trang chủ cửa hàng thương mại điện tử đa nhà bán: hero ba ô màu, băng chuyền danh mục, lưới sản phẩm mới, khối cam kết dịch vụ, đăng ký nhận tin

[liên kết](https://github.com/GreatStackDev/gocart) · `GreatStackDev/gocart` · license: MIT · ★ 1.027 (2026-12-18) · đọc mã tại `8366667a`

**Vì sao hay:**

- app/(public)/page.jsx chỉ ghép năm khối theo thứ tự Hero, LatestProducts, BestSelling, OurSpecs, Newsletter; mỗi khối là một component riêng nên đổi thứ tự hay bỏ khối chỉ sửa một dòng.
- components/Hero.jsx dựng hero bằng ô lớn xanh lá cộng hai ô phụ cam và xanh dương, khung max-w-7xl, đổi từ cột dọc sang hàng ở breakpoint xl (max-xl:flex-col), tiêu đề chữ gradient bằng bg-clip-text.
- components/CategoriesMarquee.jsx lặp danh mục 4 lần để chạy băng chuyền vô tận bằng keyframes marqueeScroll (10s trên mobile, 40s từ sm), tạm dừng khi rê chuột nhờ group-hover:[animation-play-state:paused], hai đầu mờ dần bằng gradient trắng.
- components/ProductCard.jsx là thẻ sản phẩm gọn: nền ô ảnh #F5F5F5, ảnh phóng nhẹ khi hover, năm sao tô theo điểm trung bình tính từ mảng rating, giá lấy ký hiệu tiền từ biến môi trường NEXT\_PUBLIC\_CURRENCY\_SYMBOL.
- components/OurSpec.jsx dựng thẻ cam kết (giao hàng, hoàn tiền...) từ mảng dữ liệu với màu nhấn theo từng mục, lưới 1/2/3 cột (grid-cols-1 md:grid-cols-2 lg:grid-cols-3).

**Học được:**

- Trang chủ cửa hàng = dải component độc lập, mỗi component tự lấy dữ liệu từ store hoặc file dữ liệu; trang chỉ liệt kê thứ tự.
- Hero ba ô bất đối xứng (một ô lớn, hai ô nhỏ) dùng màu nền pastel khác nhau và chữ gradient cùng tông, thu về cột dọc trên màn nhỏ.
- Danh mục dạng viên thuốc chạy ngang vô tận bằng keyframes tự viết và dừng khi hover; số giây khác nhau theo cỡ màn hình.
- Tiền tệ lấy từ biến môi trường để đổi ký hiệu mà không sửa mã thẻ.
- Cấu trúc thư mục: app/(public) cho khách, app/store cho người bán, app/admin cho quản trị; ba vùng có layout riêng.

**Cách áp dụng:** Đọc components/Hero.jsx, CategoriesMarquee.jsx, ProductCard.jsx và app/(public)/page.jsx trước. Bắt chước thứ tự khối trang chủ và cách thẻ sản phẩm/băng chuyền danh mục khi dựng cửa hàng nhỏ bằng Next.js và Tailwind.

**Tránh/giới hạn:** Không sao chép ảnh trong assets, logo chữ 'gocart', câu chữ quảng cáo trong hero. Mã chỉ dùng ảnh alt rỗng (alt="") và nút bấm dạng button cho danh mục, nên khi dùng lại phải bổ sung alt, thẻ điều hướng ngữ nghĩa và focus; không có metadata SEO riêng cho trang. LICENSE MIT (Copyright 2025 GreatStackDev) cho phép dùng lại kèm giữ thông báo bản quyền.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `app/(public)/page.jsx`, `components/Hero.jsx`, `components/CategoriesMarquee.jsx`, `components/ProductCard.jsx`, `components/OurSpec.jsx`, `components/LatestProducts.jsx`, `components/Navbar.jsx`, `app/globals.css`, `LICENSE.md`.

Nguồn ghim: [app/(public)/page.jsx](<https://github.com/GreatStackDev/gocart/blob/8366667a730c700a63b020f3e8c493cac449bbe1/app/(public)/page.jsx>), [components/Hero.jsx](<https://github.com/GreatStackDev/gocart/blob/8366667a730c700a63b020f3e8c493cac449bbe1/components/Hero.jsx>), [components/CategoriesMarquee.jsx](<https://github.com/GreatStackDev/gocart/blob/8366667a730c700a63b020f3e8c493cac449bbe1/components/CategoriesMarquee.jsx>), [components/ProductCard.jsx](<https://github.com/GreatStackDev/gocart/blob/8366667a730c700a63b020f3e8c493cac449bbe1/components/ProductCard.jsx>), [components/OurSpec.jsx](<https://github.com/GreatStackDev/gocart/blob/8366667a730c700a63b020f3e8c493cac449bbe1/components/OurSpec.jsx>).

## Astro Storefront - cửa hàng Astro với ngăn kéo giỏ Solid (8/10)

**Là khuôn chuẩn cho:** khuôn trang cửa hàng tĩnh-nhanh bằng Astro: trang chủ băng sản phẩm, thẻ sản phẩm truy cập tốt, ngăn kéo giỏ hàng là đảo tương tác duy nhất

[liên kết](https://github.com/withastro/storefront) · `withastro/storefront` · license: MIT · ★ 834 (2026-12-18) · đọc mã tại `ae5d3c38`

**Vì sao hay:**

- src/pages/index.astro chỉ gồm LandingHero, ProductCarouselSection ('Popular right now') và CollectionSection; chỉ giỏ hàng (CartDrawer.tsx, client:idle) là mã phía client, còn lại là HTML tĩnh.
- src/features/product/ProductCard.astro đặt aria-label gồm tên và giá, bao thẻ bằng article, ảnh khung aspect-[5/6], srcset densities [1, 1.5, 2], loading mặc định lazy, và vòng focus tự vẽ bằng ring khi group-focus-visible.
- tailwind.config.ts chỉ mở rộng hai thứ: font 'Inter Variable' và bảng màu 'theme.base' trỏ vào colors.slate, tắt plugin container; mọi component dùng text-theme-base-600/900 nên đổi bảng xám một nơi.
- src/components/layout/SEO.astro định nghĩa kiểu SEOMetadata (title, description, image, canonicalURL, locale) cộng Open Graph và Twitter, canonical mặc định từ Astro.url + Astro.site.
- SiteHeader.astro dùng nav có aria-label="Site navigation" và chữ sr-only 'Home' cho logo; CartDrawer.tsx ghi chú 'Discount and shipping will be calculated on the checkout page' ngay dưới nút thanh toán.

**Học được:**

- Trang cửa hàng tĩnh, chỉ hydrate phần cần (giỏ hàng) bằng client:idle.
- Thẻ sản phẩm là một liên kết bao article với aria-label đầy đủ; focus dùng ring tự vẽ thay vì outline mặc định.
- Cấu trúc theo tính năng: src/features/cart, product, collection; src/components/ui chứa Button, Card, Drawer, NumberInput dùng chung.
- Một thành phần SEO có kiểu cho canonical/OG/Twitter, dùng ở mọi layout.

**Cách áp dụng:** Đọc index.astro, ProductCard.astro, SiteHeader.astro, SEO.astro, tailwind.config.ts và CartDrawer.tsx trước. Bắt chước tách tĩnh/đảo tương tác và thẻ sản phẩm truy cập tốt khi dựng cửa hàng Astro.

**Tránh/giới hạn:** Không sao chép logo Astro (AstroLogo.astro), ảnh sản phẩm và tên thương hiệu Astro Shop. Dữ liệu đến từ 'storefront:client' của dự án gốc (Astro DB/API riêng), không có sẵn khi dùng lại. LICENSE MIT (Fred K. Schott). Chưa kiểm luồng thanh toán Stripe.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/pages/index.astro`, `src/features/product/ProductCard.astro`, `src/components/layout/SiteHeader.astro`, `src/components/layout/SEO.astro`, `tailwind.config.ts`, `src/features/cart/CartDrawer.tsx`, `src/components/ui/Card.tsx`, `LICENSE`.

Nguồn ghim: [src/pages/index.astro](<https://github.com/withastro/storefront/blob/ae5d3c383ef79c0e134b88a3d928746a29889045/src/pages/index.astro>), [src/features/product/ProductCard.astro](<https://github.com/withastro/storefront/blob/ae5d3c383ef79c0e134b88a3d928746a29889045/src/features/product/ProductCard.astro>), [src/components/layout/SiteHeader.astro](<https://github.com/withastro/storefront/blob/ae5d3c383ef79c0e134b88a3d928746a29889045/src/components/layout/SiteHeader.astro>), [src/components/layout/SEO.astro](<https://github.com/withastro/storefront/blob/ae5d3c383ef79c0e134b88a3d928746a29889045/src/components/layout/SEO.astro>), [tailwind.config.ts](<https://github.com/withastro/storefront/blob/ae5d3c383ef79c0e134b88a3d928746a29889045/tailwind.config.ts>), [src/features/cart/CartDrawer.tsx](<https://github.com/withastro/storefront/blob/ae5d3c383ef79c0e134b88a3d928746a29889045/src/features/cart/CartDrawer.tsx>).

## Enterprise Commerce - storefront Next.js + Shopify + Algolia (8/10)

**Là khuôn chuẩn cho:** khuôn trang cửa hàng quy mô lớn có tìm kiếm facet: trang chủ tĩnh, danh mục CLP/PLP, bộ lọc facet lưu trên URL, thẻ sản phẩm truy cập tốt

[liên kết](https://github.com/Blazity/enterprise-commerce) · `Blazity/enterprise-commerce` · license: MIT · ★ 709 (2026-12-18) · đọc mã tại `fda12d68`

**Vì sao hay:**

- starters/shopify-algolia/app/(browse)/home/[bucket]/page.tsx đặt force-static, revalidate = 86400 và generateStaticParams theo BUCKETS (thử nghiệm A/B theo bucket), chỉ ghép AnnouncementBar, HeroSection, ModernNewArrivalsSection, EnterpriseCategoriesSection.
- hero-section.tsx cấu hình hero bằng mảng heroConfig (id, imageUrl, imageAlt, title, subtitle, ctaText, ctaHref, productHandle, variantOptions), tách dữ liệu khỏi giao diện.
- components/filters/ có 15 file (facets-content, price-facet, rating-facet, vendors-facet, category-facet, active-filters, sorter, pagination-section, facets-mobile/desktop); facets-content.tsx lưu lựa chọn bằng nuqs (parseAsArrayOf) trên query string.
- components/product-card.tsx đặt linkAria = `Visit product: ${title}`, nhận variant 'default' hoặc 'hero', số biến thể và giá thấp nhất; globals.css dùng token HSL kiểu shadcn (--radius: 0.5rem) cộng token sidebar.
- tailwind.config.ts định nghĩa containers 'container-sm/md/lg' (1024/1280/1440px) và dùng container-queries cho thành phần co giãn theo khung.

**Học được:**

- Trang chủ tĩnh có revalidate dài, dữ liệu nổi bật lấy từ chỉ mục tìm kiếm thay vì gọi API cửa hàng mỗi lần.
- Bộ lọc facet tách mỗi loại một file và đồng bộ với URL để chia sẻ/quay lại được.
- Hero cấu hình bằng mảng, mỗi mục gắn liền sản phẩm và biến thể.
- Chiều rộng container đặt tên theo cấp (container-sm/md/lg) trong cấu hình thay cho số rải rác.

**Cách áp dụng:** Đọc home/[bucket]/page.tsx, hero-section.tsx, filters/facets-content.tsx, product-card.tsx và tailwind.config.ts trước (đều trong starters/shopify-algolia). Bắt chước tách bộ lọc facet theo file và đồng bộ URL khi dựng danh mục sản phẩm lớn.

**Tránh/giới hạn:** Chỉ đọc starter shopify-algolia; các starter khác trong repo chưa đọc. Phụ thuộc Shopify + Algolia + Redis nên phần lấy dữ liệu không áp dụng ngay. Không sao chép ảnh hero-images, tên sản phẩm và nội dung thương hiệu Blazity. LICENSE MIT (Copyright 2023 Blazity).

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `starters/shopify-algolia/app/(browse)/home/[bucket]/page.tsx`, `starters/shopify-algolia/app/(browse)/home/_components/hero-section.tsx`, `starters/shopify-algolia/components/filters/facets-content.tsx`, `starters/shopify-algolia/components/product-card.tsx`, `starters/shopify-algolia/app/globals.css`, `starters/shopify-algolia/tailwind.config.ts`, `LICENSE`.

Nguồn ghim: [starters/shopify-algolia/app/(browse)/home/\\[bucket\\]/page.tsx](<https://github.com/Blazity/enterprise-commerce/blob/fda12d6858764d28fd9618b3ec71659d03da3427/starters/shopify-algolia/app/(browse)/home/[bucket]/page.tsx>), [starters/shopify-algolia/app/(browse)/home/\_components/hero-section.tsx](<https://github.com/Blazity/enterprise-commerce/blob/fda12d6858764d28fd9618b3ec71659d03da3427/starters/shopify-algolia/app/(browse)/home/_components/hero-section.tsx>), [starters/shopify-algolia/components/filters/facets-content.tsx](<https://github.com/Blazity/enterprise-commerce/blob/fda12d6858764d28fd9618b3ec71659d03da3427/starters/shopify-algolia/components/filters/facets-content.tsx>), [starters/shopify-algolia/components/product-card.tsx](<https://github.com/Blazity/enterprise-commerce/blob/fda12d6858764d28fd9618b3ec71659d03da3427/starters/shopify-algolia/components/product-card.tsx>), [starters/shopify-algolia/tailwind.config.ts](<https://github.com/Blazity/enterprise-commerce/blob/fda12d6858764d28fd9618b3ec71659d03da3427/starters/shopify-algolia/tailwind.config.ts>).

## Astro Shopify - theme tối giản Astro + Svelte + Tailwind (8/10)

**Là khuôn chuẩn cho:** khuôn trang chi tiết sản phẩm cửa hàng Shopify headless: lưới 12 cột 7/5, thư viện ảnh, mục thu gọn Shipping/Care, thanh thông báo trên cùng, ngăn kéo giỏ

[liên kết](https://github.com/thomasKn/astro-shopify) · `thomasKn/astro-shopify` · license: MIT · ★ 511 (2026-12-18) · đọc mã tại `cf8abda8`

**Vì sao hay:**

- src/pages/products/[...handle].astro dựng trang sản phẩm bằng lưới lg:grid lg:grid-cols-12 lg:gap-20: ảnh chiếm lg:col-span-7, thông tin lg:col-span-5; dưới có Breadcrumb, Recommendations, Reviews, Accordions; trả mã 404 và NotFoundLayout khi không có sản phẩm.
- src/layouts/BaseLayout.astro xếp AnnouncementBar, CartDrawer (client:idle), Header, main slot, Footer; chỉ ngăn kéo giỏ và form thêm giỏ là đảo Svelte.
- src/components/ProductCard.astro khai báo sizes chi tiết theo breakpoint ('(min-width: 1540px) 348px' ... 'calc(100vw - 48px)') và nút 'Shop now' chỉ hiện khi hover bằng lớp phủ group-hover.
- src/components/ProductAccordions.astro dùng thẻ <details>/<summary> thuần HTML cho mục Shipping và Care instructions, không cần JavaScript.
- src/styles/global.css (Tailwind 4) đặt @utility container với padding-inline 1.5rem và animation --animate-shake khai báo trong @theme.

**Học được:**

- Trang sản phẩm: lưới 12 cột chia 7/5, ảnh bên trái, thông tin và form thêm giỏ bên phải, gợi ý và đánh giá bên dưới.
- Mục thông tin thu gọn dùng <details> thay cho thư viện accordion.
- Khai báo thuộc tính sizes cho ảnh theo từng ngưỡng màn hình để trình duyệt chọn ảnh phù hợp.
- Thanh thông báo (AnnouncementBar) nằm ngoài header trong layout gốc, dễ tắt/bật.

**Cách áp dụng:** Đọc [...handle].astro, BaseLayout.astro, ProductCard.astro, ProductAccordions.astro và global.css trước. Bắt chước bố cục trang sản phẩm 7/5 và accordion <details> khi dựng cửa hàng headless bằng Astro.

**Tránh/giới hạn:** Không sao chép logo, ảnh, nội dung chữ giả (lorem ipsum trong accordions). Dữ liệu gọi Shopify Storefront API qua utils/shopify nên không dùng được nếu nền tảng khác. Thẻ <html lang="en"> và mô tả mặc định cố định trong BaseLayout; chưa có Open Graph. LICENSE MIT (Thomas Cristina de Carvalho).

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/pages/products/[...handle].astro`, `src/layouts/BaseLayout.astro`, `src/components/ProductCard.astro`, `src/components/ProductAccordions.astro`, `src/styles/global.css`, `LICENSE`.

Nguồn ghim: [src/pages/products/\\[...handle\\].astro](<https://github.com/thomasKn/astro-shopify/blob/cf8abda8643682289b9cfd8bf06d11c3cbfc3d54/src/pages/products/[...handle].astro>), [src/layouts/BaseLayout.astro](<https://github.com/thomasKn/astro-shopify/blob/cf8abda8643682289b9cfd8bf06d11c3cbfc3d54/src/layouts/BaseLayout.astro>), [src/components/ProductCard.astro](<https://github.com/thomasKn/astro-shopify/blob/cf8abda8643682289b9cfd8bf06d11c3cbfc3d54/src/components/ProductCard.astro>), [src/components/ProductAccordions.astro](<https://github.com/thomasKn/astro-shopify/blob/cf8abda8643682289b9cfd8bf06d11c3cbfc3d54/src/components/ProductAccordions.astro>), [src/styles/global.css](<https://github.com/thomasKn/astro-shopify/blob/cf8abda8643682289b9cfd8bf06d11c3cbfc3d54/src/styles/global.css>).

## Creative Tim Astro Ecommerce - bộ khối giao diện cửa hàng (8/10)

**Là khuôn chuẩn cho:** khuôn thư viện khối cửa hàng dạng trang trưng bày: thẻ sản phẩm, bộ lọc, quick-view, giỏ hàng, thanh toán nhiều bước, lịch sử đơn, đánh giá

[liên kết](https://github.com/creativetimofficial/astro-ecommerce) · `creativetimofficial/astro-ecommerce` · license: MIT · ★ 502 (2026-12-18) · đọc mã tại `42cfca7c`

**Vì sao hay:**

- src/components/ có nhóm cart, checkout, incentives, order, products, promo, reviews, store; trong products có cardProduct, categoryFilters, productQuickview, productGallery, productSizes, productRating - mỗi khối là một file nhận props rõ ràng.
- src/components/products/cardProduct.tsx nhận thumb\_src, thumb\_alt, title, description, price, color, colors, position; chỉ vẽ phần tử nào có dữ liệu, ảnh cao cố định height-350, giá định dạng toLocaleString.
- src/pages/index.astro nhập 26 khối và ghép thành trang trưng bày, dữ liệu mẫu đọc từ public/data.json (products, shoppingCart...) rồi lọc id giỏ ra thành danh sách.
- assets/scss/astro-ecommerce/\_variables.scss đặt $primary #3066ff, $primary-gradient #774dd3, $border-radius-default .375rem, nền $body-bg trắng, chữ $slate-500; có 179 file scss gồm bản \_dark-version và \_rtl.
- src/components/products/categoryFilters.tsx (181 dòng) dùng accordion Bootstrap với aria-expanded, aria-controls và aria-hidden cho icon, kèm menu sắp xếp có aria-labelledby.

**Học được:**

- Tổ chức khối theo chức năng cửa hàng (cart/checkout/order/products/reviews) để ghép trang theo nhu cầu.
- Khối nhận props tối giản và tự ẩn phần thiếu dữ liệu.
- Biến SCSS gốc (màu, bo góc, nền) tách khỏi từng thành phần; có sẵn bản tối và RTL.
- Dữ liệu mẫu tập trung một file JSON để thay bằng API thật.

**Cách áp dụng:** Đọc cardProduct.tsx, categoryFilters.tsx, checkoutMultiStep.tsx, index.astro và \_variables.scss trước. Bắt chước cách chia khối theo chức năng và biến gốc khi dựng cửa hàng Astro/React hoặc kho khối riêng.

**Tránh/giới hạn:** Layout.astro gắn Google Tag Manager, canonical trỏ về creative-tim.com và font/icon từ CDN: phải gỡ khi dùng lại. Mã dựa trên Bootstrap 5 và SCSS của Creative Tim; không sao chép ảnh Unsplash, nhãn hiệu Creative Tim và nội dung quảng bá. Checkout multi-step chủ yếu là form tĩnh. LICENSE MIT (Copyright 2025 Creative Tim).

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/components/products/cardProduct.tsx`, `src/components/products/categoryFilters.tsx`, `src/components/checkout/checkoutMultiStep.tsx`, `src/pages/index.astro`, `src/layouts/Layout.astro`, `assets/scss/astro-ecommerce/_variables.scss`, `public/data.json`, `LICENSE.MD`.

Nguồn ghim: [src/components/products/cardProduct.tsx](<https://github.com/creativetimofficial/astro-ecommerce/blob/42cfca7c13ba5328d82ae35e27d6f5362ed43e5f/src/components/products/cardProduct.tsx>), [src/components/products/categoryFilters.tsx](<https://github.com/creativetimofficial/astro-ecommerce/blob/42cfca7c13ba5328d82ae35e27d6f5362ed43e5f/src/components/products/categoryFilters.tsx>), [src/components/checkout/checkoutMultiStep.tsx](<https://github.com/creativetimofficial/astro-ecommerce/blob/42cfca7c13ba5328d82ae35e27d6f5362ed43e5f/src/components/checkout/checkoutMultiStep.tsx>), [src/pages/index.astro](<https://github.com/creativetimofficial/astro-ecommerce/blob/42cfca7c13ba5328d82ae35e27d6f5362ed43e5f/src/pages/index.astro>), [assets/scss/astro-ecommerce/\_variables.scss](<https://github.com/creativetimofficial/astro-ecommerce/blob/42cfca7c13ba5328d82ae35e27d6f5362ed43e5f/assets/scss/astro-ecommerce/_variables.scss>).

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

Nguồn ghim: [app/(main)/(client-layout)/page.js](<https://github.com/huanghanzhilian/c-shopping/blob/e649ac49b82b9f1b46e17129d465d1390b3d7554/app/(main)/(client-layout)/page.js>), [tailwind.config.js](<https://github.com/huanghanzhilian/c-shopping/blob/e649ac49b82b9f1b46e17129d465d1390b3d7554/tailwind.config.js>), [styles/abstracts/base.css](<https://github.com/huanghanzhilian/c-shopping/blob/e649ac49b82b9f1b46e17129d465d1390b3d7554/styles/abstracts/base.css>), [styles/abstracts/components.css](<https://github.com/huanghanzhilian/c-shopping/blob/e649ac49b82b9f1b46e17129d465d1390b3d7554/styles/abstracts/components.css>), [components/Services.jsx](<https://github.com/huanghanzhilian/c-shopping/blob/e649ac49b82b9f1b46e17129d465d1390b3d7554/components/Services.jsx>), [components/product/ProductCard.jsx](<https://github.com/huanghanzhilian/c-shopping/blob/e649ac49b82b9f1b46e17129d465d1390b3d7554/components/product/ProductCard.jsx>), [components/sliders/DiscountSlider.jsx](<https://github.com/huanghanzhilian/c-shopping/blob/e649ac49b82b9f1b46e17129d465d1390b3d7554/components/sliders/DiscountSlider.jsx>), [components/filter/Filter.jsx](<https://github.com/huanghanzhilian/c-shopping/blob/e649ac49b82b9f1b46e17129d465d1390b3d7554/components/filter/Filter.jsx>).

## Ecommerce CodeIgniter Bootstrap: cửa hàng PHP nhiều template (7/10)

**Là khuôn chuẩn cho:** khuôn trang cửa hàng PHP truyền thống nhiều template thay được, trang chủ có carousel, lọc danh mục/thương hiệu, lưới sản phẩm và phân trang

[liên kết](https://github.com/kirilkirkov/Ecommerce-CodeIgniter-Bootstrap/tree/ab4665a254206b2d625999786822be54da888e04/application/views/templates/clothesshop) · `kirilkirkov/Ecommerce-CodeIgniter-Bootstrap` · license: MIT (Copyright 2017 Kiril Kirkov) · ★ 1.439 (2026-12-18) · đọc mã tại `ab4665a2`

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

Nguồn ghim: [application/views/templates/clothesshop/home.php](<https://github.com/kirilkirkov/Ecommerce-CodeIgniter-Bootstrap/blob/ab4665a254206b2d625999786822be54da888e04/application/views/templates/clothesshop/home.php>), [application/views/templates/clothesshop/\_parts/header.php](<https://github.com/kirilkirkov/Ecommerce-CodeIgniter-Bootstrap/blob/ab4665a254206b2d625999786822be54da888e04/application/views/templates/clothesshop/_parts/header.php>), [application/views/templates/clothesshop/assets/css/custom.css](<https://github.com/kirilkirkov/Ecommerce-CodeIgniter-Bootstrap/blob/ab4665a254206b2d625999786822be54da888e04/application/views/templates/clothesshop/assets/css/custom.css>).

## WooNuxt - gian hàng Nuxt trên WooCommerce (7/10)

**Là khuôn chuẩn cho:** khuôn trang cửa hàng có bộ lọc (giá, danh mục, màu, giảm giá, sao), thẻ sản phẩm nhiều ảnh theo màu, hệ màu chủ đạo đổi được bằng một biến

[liên kết](https://github.com/scottyzen/woonuxt) · `scottyzen/woonuxt` · license: GPL-3.0 · ★ 974 (2026-12-18) · đọc mã tại `ddfa9872`

**Vì sao hay:**

- woonuxt\_base/app/assets/css/main.css khai báo màu chủ đạo --color-primary (#7f54b2) rồi suy ra bản sáng/tối bằng color-mix(in oklab, ... 85%, white/black), nên đổi thương hiệu chỉ sửa một biến; container dùng max-w-360 và px-4 md:px-12.
- components/filtering/Filters.vue là khung bộ lọc 280px ghép các mảnh nhỏ: PriceFilter, CategoryFilter, ColorFilter, GlobalFilter theo thuộc tính, OnSaleFilter, StarRatingFilter, nút đặt lại; mỗi mảnh nằm một file Vue riêng.
- PriceFilter.vue dùng SliderRoot của reka-ui với giá tối đa lấy từ runtimeConfig (mặc định 1000) và ký hiệu tiền từ cấu hình, thu gọn/mở bằng chevron xoay.
- components/productElements/ProductCard.vue ghép ảnh chính, ảnh thư viện và ảnh biến thể vào slider, tự chọn ảnh khớp màu khi URL có ?filter=pa\_color[...]; kích thước ảnh cố định imgWidth = 280, tỉ lệ 1.125.
- pages/index.vue gọi useSeoMeta (title, og, twitterCard summary\_large\_image), lấy 6 danh mục và 5 sản phẩm phổ biến song song bằng Promise.all, lưới danh mục grid-cols-2 md:grid-cols-3 lg:grid-cols-6 và dải 4 thẻ cam kết lg:grid-cols-4.

**Học được:**

- Một biến màu chủ đạo + color-mix sinh các sắc độ, không cần liệt kê từng mã hex.
- Bộ lọc cửa hàng tách theo từng loại (giá, danh mục, thuộc tính, giảm giá, sao), trạng thái lưu trên query string nên chia sẻ được liên kết.
- Thẻ sản phẩm đổi ảnh theo màu đang lọc; phần dữ liệu biến thể được chuẩn hóa trước khi vẽ.
- Trang chủ lấy dữ liệu song song và đặt metadata SEO bằng một lời gọi useSeoMeta; chuỗi giao diện đi qua $t (i18n).

**Cách áp dụng:** Đọc main.css, Filters.vue, PriceFilter.vue, ProductCard.vue, index.vue trước. Bắt chước cách tách bộ lọc theo từng file và cách sinh sắc độ từ một biến khi dựng cửa hàng Nuxt/Vue.

**Tránh/giới hạn:** LICENSE là GPL-3.0 (copyleft): chỉ học khuôn cấu trúc, không chép mã vào dự án đóng nguồn. Không sao chép logo mẫu logoipsum, icon trong public/icons, ảnh và câu chữ cam kết. Phụ thuộc WordPress/WooCommerce GraphQL nên phần lấy dữ liệu không dùng được cho backend khác; chưa kiểm hành vi chạy thật.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `woonuxt_base/app/assets/css/main.css`, `woonuxt_base/app/pages/index.vue`, `woonuxt_base/app/components/productElements/ProductCard.vue`, `woonuxt_base/app/components/filtering/Filters.vue`, `woonuxt_base/app/components/filtering/PriceFilter.vue`, `LICENSE`.

Nguồn ghim: [woonuxt\_base/app/assets/css/main.css](<https://github.com/scottyzen/woonuxt/blob/ddfa987222ab8ceb5284e594a22df3430cebd0ad/woonuxt_base/app/assets/css/main.css>), [woonuxt\_base/app/pages/index.vue](<https://github.com/scottyzen/woonuxt/blob/ddfa987222ab8ceb5284e594a22df3430cebd0ad/woonuxt_base/app/pages/index.vue>), [woonuxt\_base/app/components/productElements/ProductCard.vue](<https://github.com/scottyzen/woonuxt/blob/ddfa987222ab8ceb5284e594a22df3430cebd0ad/woonuxt_base/app/components/productElements/ProductCard.vue>), [woonuxt\_base/app/components/filtering/Filters.vue](<https://github.com/scottyzen/woonuxt/blob/ddfa987222ab8ceb5284e594a22df3430cebd0ad/woonuxt_base/app/components/filtering/Filters.vue>), [woonuxt\_base/app/components/filtering/PriceFilter.vue](<https://github.com/scottyzen/woonuxt/blob/ddfa987222ab8ceb5284e594a22df3430cebd0ad/woonuxt_base/app/components/filtering/PriceFilter.vue>).

## UIkit Ecommerce Template - cửa hàng điện tử bằng Pug + UIkit (7/10)

**Là khuôn chuẩn cho:** khuôn bộ trang cửa hàng điện tử nhiều trang tĩnh: trang chủ slideshow + lưới danh mục, danh mục có menu dính, thẻ sản phẩm, so sánh, yêu thích, thanh toán

[liên kết](https://github.com/chekromul/uikit-ecommerce-template) · `chekromul/uikit-ecommerce-template` · license: MIT · ★ 828 (2026-12-18) · đọc mã tại `ad48c946`

**Vì sao hay:**

- src/templates/ tách layouts (\_default, \_index, \_pages, \_checkout...), partials (\_head, \_header, \_footer, \_cart-offcanvas), mixins (\_product, \_quantity, \_icon) và pages; có 21 trang gồm catalog, category, subcategory, product, compare, favorites, cart, checkout, faq, delivery, 404.
- mixins/\_product.pug định nghĩa thẻ article.tm-product-card: khung ảnh tỉ lệ 4:3 (tm-ratio-4-3), nhãn trạng thái (new, top selling, trade-in) đổi màu theo case, giá cũ gạch ngang, nút yêu thích/so sánh/thêm giỏ, trạng thái 'Product not available'.
- pages/index.pug: slideshow uk-slideshow cao 300-600, lưới danh mục uk-child-width-1-2, 1-3@s, 1-6@m; pages/catalog.pug có cột menu uk-sticky với uk-scrollspy-nav bám theo từng danh mục.
- src/styles/style.less đặt token UIkit: @breakpoint-tablet 768px, @global-font-family Roboto, @global-border-radius 4px; style.less dài 1568 dòng ghi đè theo từng khối tm-\*.
- pages/checkout.pug (321 dòng) dùng uk-form-stacked, nhãn bắt buộc uk-form-label-required và type phù hợp (tel, email); dữ liệu mẫu tập trung ở data/\_data.pug (1163 dòng) để mixin chỉ nhận đối tượng.

**Học được:**

- Tách mixin thẻ sản phẩm nhận một đối tượng dữ liệu, mọi trang dùng chung một định nghĩa.
- Trang danh mục: menu dính bên trái + scrollspy, nội dung chia thẻ theo danh mục.
- Một lớp tiền tố riêng (tm-) cho phần tùy biến trên khung UIkit thay vì sửa lõi.
- Biểu mẫu thanh toán dùng nhãn bắt buộc và kiểu input đúng.

**Cách áp dụng:** Đọc mixins/\_product.pug, pages/index.pug, pages/catalog.pug, style.less và pages/checkout.pug trước. Bắt chước cách tách mixin/partial/data khi dựng nhiều trang cửa hàng tĩnh bằng Pug hoặc template khác.

**Tránh/giới hạn:** Công nghệ Pug + Less + gulp (2018) cũ; UIkit là khung riêng cần dùng đúng giấy phép của nó. Không sao chép ảnh, tên hãng và dữ liệu sản phẩm trong \_data.pug. Phần lớn input checkout chưa có thuộc tính autocomplete hay aria. LICENSE MIT (Roman Chekurov).

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `src/templates/mixins/_product.pug`, `src/templates/pages/index.pug`, `src/templates/pages/catalog.pug`, `src/templates/pages/checkout.pug`, `src/styles/style.less`, `src/templates/partials/_head.pug`, `LICENSE`.

Nguồn ghim: [src/templates/mixins/\_product.pug](<https://github.com/chekromul/uikit-ecommerce-template/blob/ad48c946bdd35adce924d4556c4ecf132626df3a/src/templates/mixins/_product.pug>), [src/templates/pages/index.pug](<https://github.com/chekromul/uikit-ecommerce-template/blob/ad48c946bdd35adce924d4556c4ecf132626df3a/src/templates/pages/index.pug>), [src/templates/pages/catalog.pug](<https://github.com/chekromul/uikit-ecommerce-template/blob/ad48c946bdd35adce924d4556c4ecf132626df3a/src/templates/pages/catalog.pug>), [src/templates/pages/checkout.pug](<https://github.com/chekromul/uikit-ecommerce-template/blob/ad48c946bdd35adce924d4556c4ecf132626df3a/src/templates/pages/checkout.pug>), [src/styles/style.less](<https://github.com/chekromul/uikit-ecommerce-template/blob/ad48c946bdd35adce924d4556c4ecf132626df3a/src/styles/style.less>).

## Electronics Shop - cửa hàng đồ điện tử Next.js + DaisyUI (7/10)

**Là khuôn chuẩn cho:** khuôn cửa hàng đồ điện tử cơ bản: hero hai cột, danh mục, lưới sản phẩm, bộ lọc kho/giá/sao đồng bộ URL, khối lợi ích khách hàng

[liên kết](https://github.com/Kuzma02/Electronics-eCommerce-Shop-With-Admin-Dashboard-NextJS-NodeJS) · `Kuzma02/Electronics-eCommerce-Shop-With-Admin-Dashboard-NextJS-NodeJS` · license: MIT · ★ 724 (2026-12-18) · đọc mã tại `bcdd8709`

**Vì sao hay:**

- app/page.tsx chỉ ghép Hero, IntroducingSection, CategoryMenu, ProductsSection; mỗi component có đầu file ghi vai trò, tên, cách gọi và tham số (Role of the component, Component call, Input parameters).
- components/Filters.tsx lưu bộ lọc (còn hàng, hết hàng, giá tối đa 3000, sao tối thiểu) vào URLSearchParams cùng sort và page rồi replace URL, nên liên kết lọc chia sẻ được.
- components/Hero.tsx: hero cao h-[700px] (max-lg 900, max-md 750), lưới 3 cột đổi thành 1 cột ở max-lg, đảo thứ tự ảnh/chữ bằng max-lg:order-last.
- components/ProductItem.tsx bọc tiêu đề bằng hàm sanitize() trước khi vẽ, ảnh có ảnh dự phòng product\_placeholder.jpg và alt lấy từ tiêu đề; tailwind.config.ts thêm một màu custom-yellow #FED700 và plugin forms, typography, daisyui.
- components/Incentives.tsx dựng khối 'Best Customer Benefits' từ mảng incentives thành lưới 3 cột lg:grid-cols-3, ảnh icon 48x48 có alt.

**Học được:**

- Bộ lọc kiểu 'URL là trạng thái': mọi lựa chọn lọc/sắp xếp/trang nằm trên query string.
- Hero hai cột tự thu về một cột kèm đảo thứ tự ở màn hình nhỏ bằng biến thể max-\*.
- Làm sạch chuỗi tiêu đề sản phẩm trước khi hiển thị; có ảnh dự phòng khi thiếu ảnh.
- Ghi chú đầu file cho mỗi component giúp người mới lần ra vai trò.

**Cách áp dụng:** Đọc page.tsx, Hero.tsx, Filters.tsx, ProductItem.tsx và Incentives.tsx trước. Bắt chước bộ lọc đồng bộ URL và hero co về một cột khi dựng cửa hàng nhỏ.

**Tránh/giới hạn:** Giao diện khá chung (nền xanh dương, chữ lorem ipsum trong Hero); chỉ dùng như khuôn cấu trúc, không có hệ token riêng ngoài một màu. Phần admin dashboard và backend Node không thuộc phạm vi học. Không sao chép ảnh và nội dung sản phẩm. LICENSE MIT (Aleksandar Kuzmanović). Chưa kiểm luồng đặt hàng.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `app/page.tsx`, `components/Hero.tsx`, `components/Filters.tsx`, `components/ProductItem.tsx`, `components/Incentives.tsx`, `tailwind.config.ts`, `LICENSE`.

Nguồn ghim: [app/page.tsx](<https://github.com/Kuzma02/Electronics-eCommerce-Shop-With-Admin-Dashboard-NextJS-NodeJS/blob/bcdd8709e45dd4fae9ae5a558eff945b138a08fe/app/page.tsx>), [components/Hero.tsx](<https://github.com/Kuzma02/Electronics-eCommerce-Shop-With-Admin-Dashboard-NextJS-NodeJS/blob/bcdd8709e45dd4fae9ae5a558eff945b138a08fe/components/Hero.tsx>), [components/Filters.tsx](<https://github.com/Kuzma02/Electronics-eCommerce-Shop-With-Admin-Dashboard-NextJS-NodeJS/blob/bcdd8709e45dd4fae9ae5a558eff945b138a08fe/components/Filters.tsx>), [components/ProductItem.tsx](<https://github.com/Kuzma02/Electronics-eCommerce-Shop-With-Admin-Dashboard-NextJS-NodeJS/blob/bcdd8709e45dd4fae9ae5a558eff945b138a08fe/components/ProductItem.tsx>), [components/Incentives.tsx](<https://github.com/Kuzma02/Electronics-eCommerce-Shop-With-Admin-Dashboard-NextJS-NodeJS/blob/bcdd8709e45dd4fae9ae5a558eff945b138a08fe/components/Incentives.tsx>).

## Next.js WooCommerce - cửa hàng chăn gối tông ấm, đường dẫn tiếng Na Uy (7/10)

**Là khuôn chuẩn cho:** khuôn cửa hàng nhỏ tông đất ấm trên WooCommerce: hero ảnh phủ mờ, thẻ sản phẩm 3:4, bộ lọc size/màu/giá, token màu có kiểm tương phản, đường dẫn bản địa hóa

[liên kết](https://github.com/w3bdesign/nextjs-woocommerce) · `w3bdesign/nextjs-woocommerce` · license: AGPL-3.0 · ★ 613 (2026-12-18) · đọc mã tại `2f637dae`

**Vì sao hay:**

- tailwind.config.ts đặt bảng màu bằng tên ngữ nghĩa: primary #3B6B8A (light/dark), accent, surface #FAF9F7 và surface-alt, border, text/muted/light, overlay, success/warning/error; chú thích ghi màu trạng thái đủ tối để đạt tỉ lệ 4.5:1 trên nền surface.
- tailwind.config.ts cũng cố định thang chữ xs đến 5xl kèm line-height, bo góc sm/md/lg (0.25/0.5/0.75rem) và bóng đổ tông màu text thay vì đen thuần.
- src/components/Index/Hero.component.tsx: hero cao 60vh, ảnh nền fill priority sizes=100vw kèm lớp phủ bg-overlay, khối chữ trong hộp bg-overlay/50; alt mô tả bằng tiếng Na Uy.
- src/components/Product/ProductCard.component.tsx dùng khung ảnh aspect-3/4, sizes theo ba mốc (100vw / 50vw / 25vw), ảnh phóng nhẹ khi hover và nhãn tồn kho StockLabel; giá định dạng bằng formatPrice.
- Trang dùng đường dẫn bản địa (/produkter, /produkt/[slug], /handlekurv, /kasse, /min-konto, /logg-inn); src/app/page.tsx đặt revalidate = 600 và metadata title absolute; có bài test Jest cho Cart, AddToCart, ProductList.

**Học được:**

- Đặt tên token màu theo vai trò (surface, surface-alt, text-muted, overlay) và ghi chú tương phản ngay cạnh giá trị.
- Hero ảnh có lớp phủ mờ và hộp chữ riêng để chữ trắng đủ đọc trên mọi ảnh.
- Tỉ lệ ảnh sản phẩm cố định 3:4 cùng sizes theo mốc để tránh nhảy bố cục.
- Đường dẫn bản địa hóa ở cấp thư mục app, không chỉ dịch chữ.

**Cách áp dụng:** Đọc tailwind.config.ts, Hero.component.tsx, ProductCard.component.tsx, ProductFilters.component.tsx và app/page.tsx trước. Bắt chước cách đặt token màu ngữ nghĩa và thẻ 3:4 khi dựng cửa hàng đồ gia dụng/thời trang nhẹ.

**Tránh/giới hạn:** LICENSE là AGPL-3.0 (copyleft mạnh, áp cả khi chạy dịch vụ mạng): chỉ học khuôn, không chép mã vào dự án đóng nguồn. Không sao chép ảnh hero, tên cửa hàng và chữ Na Uy. Phụ thuộc WooCommerce GraphQL/Apollo; chưa kiểm luồng thanh toán.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `tailwind.config.ts`, `src/components/Index/Hero.component.tsx`, `src/components/Product/ProductCard.component.tsx`, `src/components/Product/ProductFilters.component.tsx`, `src/app/page.tsx`, `LICENSE`.

Nguồn ghim: [tailwind.config.ts](<https://github.com/w3bdesign/nextjs-woocommerce/blob/2f637dae2c742ca4b5045a63676b02b6007cfd84/tailwind.config.ts>), [src/components/Index/Hero.component.tsx](<https://github.com/w3bdesign/nextjs-woocommerce/blob/2f637dae2c742ca4b5045a63676b02b6007cfd84/src/components/Index/Hero.component.tsx>), [src/components/Product/ProductCard.component.tsx](<https://github.com/w3bdesign/nextjs-woocommerce/blob/2f637dae2c742ca4b5045a63676b02b6007cfd84/src/components/Product/ProductCard.component.tsx>), [src/components/Product/ProductFilters.component.tsx](<https://github.com/w3bdesign/nextjs-woocommerce/blob/2f637dae2c742ca4b5045a63676b02b6007cfd84/src/components/Product/ProductFilters.component.tsx>), [src/app/page.tsx](<https://github.com/w3bdesign/nextjs-woocommerce/blob/2f637dae2c742ca4b5045a63676b02b6007cfd84/src/app/page.tsx>).

## Weaverse Pilot - theme Shopify Hydrogen có hệ section tùy biến (7/10)

**Là khuôn chuẩn cho:** khuôn theme cửa hàng Hydrogen: kho section trang chủ (hero video, lookbook, hotspot, countdown...), token chữ/bo góc/chuyển động trong CSS, thẻ sản phẩm có quick-shop

[liên kết](https://github.com/Weaverse/pilot) · `Weaverse/pilot` · license: MIT · ★ 394 (2026-12-18) · đọc mã tại `779269b2`

**Vì sao hay:**

- app/sections/ có 115 file: hero-image, hero-video, featured-products, featured-collections, horizontal-lookbook, hotspots, countdown, image-gallery, judgeme-reviews...; mỗi section xuất component, loader và schema (createSchema) để người dùng sắp xếp trong trình chỉnh sửa.
- app/styles/theme.css khai báo breakpoint theo em (--breakpoint-sm: 32em ... --breakpoint-2xl: 96em), thang bo góc suy từ một --radius (--radius-lg = calc(var(--radius) \* 1.5)), thang cỡ chữ suy từ --body-base-size và tỉ lệ heading --heading-scale-ratio: 1.2 (mobile 1.1).
- theme.css cũng có bộ chuyển động ngắn: --animate-fade-in 100ms, --animate-scale-in 200ms, --animate-slide-up 300ms với cubic-bezier(0.165, 0.84, 0.44, 1); font đôi sans Cabin / serif Newsreader, heading dùng serif ở app.css.
- app/components/product-card/index.tsx (316 dòng) đặt alt ảnh dự phòng 'Picture of <tên>' cho cả ảnh chính và ảnh thứ hai khi hover, kèm quick-shop và tùy chọn biến thể tách file.
- app/sections/hero-video/index.tsx (248 dòng) tách schema.ts, styles.ts, types.ts, lazy-load react-player chỉ khi vào khung nhìn và ẩn nội dung sau 1,5 giây hover khi video đang phát.

**Học được:**

- Theme cửa hàng = kho section có schema; trang chủ chỉ là danh sách section do người bán sắp xếp.
- Token thiết kế suy từ vài biến gốc (--radius, --body-base-size, tỉ lệ heading) thay vì mã cố định.
- Thẻ sản phẩm có ảnh thứ hai khi hover, quick-shop, chọn biến thể; alt có giá trị dự phòng.
- Section phức tạp tách thành thư mục index/schema/styles/types.

**Cách áp dụng:** Đọc theme.css, app.css, sections/featured-products/index.tsx, components/product-card/index.tsx và sections/hero-video/index.tsx trước. Bắt chước cách chia section có schema và token suy từ biến gốc khi dựng theme cửa hàng headless.

**Tránh/giới hạn:** Gắn chặt với Shopify Hydrogen và Weaverse (trình chỉnh sửa, createSchema) nên chỉ học khuôn, không chạy độc lập. Không sao chép logo, ảnh, chữ mẫu, nhãn hiệu Weaverse/Shopify/Judge.me. LICENSE là văn bản MIT chuẩn (Copyright 2024-present Weaverse JSC); chưa kiểm hành vi chạy thật.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `app/styles/theme.css`, `app/styles/app.css`, `app/sections/featured-products/index.tsx`, `app/components/product-card/index.tsx`, `app/sections/hero-video/index.tsx`, `LICENSE.md`.

Nguồn ghim: [app/styles/theme.css](<https://github.com/Weaverse/pilot/blob/779269b272a881460269e13fcfa87ee86fb098b3/app/styles/theme.css>), [app/styles/app.css](<https://github.com/Weaverse/pilot/blob/779269b272a881460269e13fcfa87ee86fb098b3/app/styles/app.css>), [app/sections/featured-products/index.tsx](<https://github.com/Weaverse/pilot/blob/779269b272a881460269e13fcfa87ee86fb098b3/app/sections/featured-products/index.tsx>), [app/components/product-card/index.tsx](<https://github.com/Weaverse/pilot/blob/779269b272a881460269e13fcfa87ee86fb098b3/app/components/product-card/index.tsx>), [app/sections/hero-video/index.tsx](<https://github.com/Weaverse/pilot/blob/779269b272a881460269e13fcfa87ee86fb098b3/app/sections/hero-video/index.tsx>).

## Shopco - cửa hàng thời trang Next.js dựng từ Figma (6/10)

**Là khuôn chuẩn cho:** khuôn trang chủ cửa hàng thời trang: hero, dải thương hiệu, hàng mới/bán chạy, khối 'duyệt theo phong cách', đánh giá khách, trang sản phẩm có chọn màu/size và tab

[liên kết](https://github.com/mohammadoftadeh/next-ecommerce-shopco) · `mohammadoftadeh/next-ecommerce-shopco` · license: MIT · ★ 323 (2026-12-18) · đọc mã tại `f360acb6`

**Vì sao hay:**

- src/app/page.tsx ghép Header, Brands, hai ProductListSec (hàng mới, bán chạy), DressStyle, Reviews; dữ liệu mẫu newArrivalsData/topSellingData định kiểu Product (id, title, srcUrl, gallery, price, discount {amount, percentage}, rating).
- src/components/common/ProductCard.tsx tính giá sau giảm theo phần trăm hoặc số tiền cố định, gạch giá gốc khi có giảm, hiển thị sao bằng thành phần Rating chỉ đọc (điểm /5), ảnh có alt = tiêu đề.
- tailwind.config.ts thêm breakpoint xs 375px và độ rộng khung frame 77.5rem (max-w-frame dùng khắp trang) cùng token HSL kiểu shadcn.
- components/homepage/DressStyle/index.tsx dùng framer-motion whileInView với viewport once: true và trễ chồng (0,6s, 1s) để hiện dần từng hàng, nền khối bo góc 40px.
- Có sẵn cấu trúc trang sản phẩm tách theo khối: product-page/Header (PhotoSection, ColorSelection, SizeSelection, AddToCartBtn) và Tabs (ProductDetails, ReviewsContent, FaqContent), giỏ hàng trong cartsSlice (Redux).

**Học được:**

- Giá giảm tính từ hai dạng (phần trăm hoặc số tiền) trong một nơi duy nhất ở thẻ sản phẩm.
- Một độ rộng khung đặt tên (max-w-frame) dùng chung cho mọi section.
- Hiệu ứng vào khung nhìn chạy một lần với độ trễ cấp bậc, không lặp lại khi cuộn ngược.
- Trang sản phẩm chia Header (ảnh, màu, size, thêm giỏ) và Tabs (chi tiết, đánh giá, FAQ).

**Cách áp dụng:** Đọc page.tsx, ProductCard.tsx, tailwind.config.ts và DressStyle/index.tsx trước. Bắt chước cấu trúc trang chủ thời trang, cách tính giá giảm và hiệu ứng whileInView khi dựng cửa hàng quần áo bằng Next.js.

**Tránh/giới hạn:** README nói rõ giao diện chuyển từ file Figma cộng đồng của tác giả khác (Hamza Naeem) và repo kèm font Satoshi, IntegralCF: không sao chép font, ảnh, thiết kế, tên thương hiệu 'Shopco'. Hiệu ứng chỉ dùng framer-motion không có tùy chọn giảm chuyển động. Mã MIT (Copyright 2020 Mohammad Oftadeh) nhưng quyền với thiết kế Figma gốc chưa kiểm, nên rights chỉ 1. Chưa kiểm trang giỏ và logic Redux.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `src/app/page.tsx`, `src/components/common/ProductCard.tsx`, `tailwind.config.ts`, `src/components/homepage/DressStyle/index.tsx`, `src/components/layout/Navbar/TopNavbar/index.tsx`, `README.md`, `LICENSE`.

Nguồn ghim: [src/app/page.tsx](<https://github.com/mohammadoftadeh/next-ecommerce-shopco/blob/f360acb62dbccdeb421d0c261652deedc74829fd/src/app/page.tsx>), [src/components/common/ProductCard.tsx](<https://github.com/mohammadoftadeh/next-ecommerce-shopco/blob/f360acb62dbccdeb421d0c261652deedc74829fd/src/components/common/ProductCard.tsx>), [tailwind.config.ts](<https://github.com/mohammadoftadeh/next-ecommerce-shopco/blob/f360acb62dbccdeb421d0c261652deedc74829fd/tailwind.config.ts>), [src/components/homepage/DressStyle/index.tsx](<https://github.com/mohammadoftadeh/next-ecommerce-shopco/blob/f360acb62dbccdeb421d0c261652deedc74829fd/src/components/homepage/DressStyle/index.tsx>), [README.md](<https://github.com/mohammadoftadeh/next-ecommerce-shopco/blob/f360acb62dbccdeb421d0c261652deedc74829fd/README.md>).
