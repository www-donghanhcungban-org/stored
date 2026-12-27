<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Thời trang (5 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## wibe-studio: landing studio thời trang cuộn mượt Locomotive Scroll + GSAP ScrollTrigger, cuộn ngang ghim cho mục Shop (6/10)

**Là khuôn chuẩn cho:** khuôn landing thương hiệu thời trang một trang tối: loader, video bìa, marquee chữ, ảnh New Arrival trong khung, mục shop cuộn ngang

[liên kết](https://github.com/codebucks27/wibe-studio) · `codebucks27/wibe-studio` · license: Không có LICENSE · ★ 248 (2026-12-18) · đọc mã tại `1d3c35fc`

**Vì sao hay:**

- App.jsx bọc toàn trang bằng LocomotiveScrollProvider (smooth bật cả tablet/smartphone), có Loader hiển thị 3 giây rồi mới hiện nội dung, ghép các section Home, About, Shop, NewArrival, Marquee, Footer.
- components/ScrollTriggerProxy.js và useLocoScroll.js đồng bộ Locomotive Scroll với GSAP ScrollTrigger qua scrollerProxy, tắt smooth trên mobile trong hook.
- sections/Shop.jsx tính pinWrapWidth rồi dùng ScrollTrigger với pin: true, scrub: 1 để cuộn dọc thành chạy ngang; NewArrival.jsx dùng lớp Overlay với box-shadow 0 0 0 5vw tạo khung cửa sổ trên ảnh.
- styles/Themes.js định nghĩa theme light/dark bằng styled-components (body, text, thang cỡ chữ fontxs..fontBig, navHeight 5rem), toàn bộ section dùng props.theme.

**Học được:**

- Dùng scroll mượt + ScrollTrigger cho landing thời trang kể chuyện bằng ảnh lớn.
- Một file theme chứa token cỡ chữ và màu cho cả light/dark.
- Cuộn ngang ghim giúp xem nhiều mẫu mà không cần carousel.

**Cách áp dụng:** Đọc App.jsx, components/useLocoScroll.js, sections/Shop.jsx và sections/NewArrival.jsx. Dùng ý tưởng cuộn ngang ghim và khung overlay cho lookbook/landing bộ sưu tập; cần kiểm tra hiệu năng và giảm chuyển động.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách tổ chức, không sao chép mã, nội dung hay asset. Là bản dựng theo video hướng dẫn; ảnh và video thuộc tác giả; Locomotive Scroll bản cũ (v4) ảnh hưởng truy cập bàn phím/tìm kiếm trong trang, chưa có tùy chọn prefers-reduced-motion.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `src/App.jsx`, `src/components/useLocoScroll.js`, `src/sections/Shop.jsx`, `src/sections/NewArrival.jsx`, `src/sections/Home.jsx`, `src/sections/Marquee.jsx`, `src/styles/Themes.js`.

Nguồn ghim: [src/App.jsx](<https://github.com/codebucks27/wibe-studio/blob/1d3c35fc515c60e761f6ec1125365062562f09fd/src/App.jsx>), [src/components/useLocoScroll.js](<https://github.com/codebucks27/wibe-studio/blob/1d3c35fc515c60e761f6ec1125365062562f09fd/src/components/useLocoScroll.js>), [src/sections/Shop.jsx](<https://github.com/codebucks27/wibe-studio/blob/1d3c35fc515c60e761f6ec1125365062562f09fd/src/sections/Shop.jsx>), [src/sections/NewArrival.jsx](<https://github.com/codebucks27/wibe-studio/blob/1d3c35fc515c60e761f6ec1125365062562f09fd/src/sections/NewArrival.jsx>), [src/sections/Home.jsx](<https://github.com/codebucks27/wibe-studio/blob/1d3c35fc515c60e761f6ec1125365062562f09fd/src/sections/Home.jsx>), [src/sections/Marquee.jsx](<https://github.com/codebucks27/wibe-studio/blob/1d3c35fc515c60e761f6ec1125365062562f09fd/src/sections/Marquee.jsx>), [src/styles/Themes.js](<https://github.com/codebucks27/wibe-studio/blob/1d3c35fc515c60e761f6ec1125365062562f09fd/src/styles/Themes.js>).

## haru-fashion: shop thời trang Next.js + Tailwind với slideshow ba kích cỡ ảnh, thẻ sản phẩm đổi ảnh khi rê chuột và đa ngôn ngữ (6/10)

**Là khuôn chuẩn cho:** khuôn trang chủ shop thời trang: slideshow hero, lưới banner danh mục, mục bán chạy, thẻ sản phẩm có yêu thích, giỏ hàng và wishlist bằng context

[liên kết](https://github.com/satnaing/haru-fashion) · `satnaing/haru-fashion` · license: Không có LICENSE · ★ 174 (2026-12-18) · đọc mã tại `672e10cc`

**Vì sao hay:**

- pages/index.tsx dựng trang chủ theo khối có chú thích: Header, Carousel, lưới 'New Arrivals / Women / Men' bằng OverlayContainer, 'Best Selling' lưới 2-4 cột, nút 'see more' tải thêm 10 sản phẩm qua API.
- components/HeroSection/Slideshow.tsx dùng Swiper (autoplay 5 giây, loop) với mỗi slide có ba ảnh image/imageTablet/imageMobile, tiêu đề chia hai dòng titleUp/titleDown và cờ rightText để đổi bên chữ.
- components/Card/Card.tsx giữ hai ảnh img1/img2 để đổi khi rê chuột và nút trái tim gắn WishlistProvider; giỏ hàng/wishlist tách context + reducer riêng (context/cart, context/wishlist).
- tailwind.config.js khai báo thang xám gray100..gray500, màu nhấn đỏ/vàng/xanh, breakpoint sm 576 đến xl 1280 và phông Jost; chữ giao diện qua next-intl (messages/common/en.json, my.json).

**Học được:**

- Chuẩn bị ảnh hero theo ba kích cỡ (desktop/tablet/mobile) thay vì co một ảnh.
- Thẻ sản phẩm đổi ảnh thứ hai khi rê chuột là chi tiết đặc trưng cửa hàng thời trang.
- Tách cart/wishlist thành context + reducer, chuỗi giao diện ra file messages để đa ngôn ngữ.

**Cách áp dụng:** Đọc pages/index.tsx, components/HeroSection/Slideshow.tsx, components/Card/Card.tsx và tailwind.config.js. Dùng cấu trúc trang chủ và slideshow cho shop quần áo; thay API, ảnh và chuỗi.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách tổ chức, không sao chép mã, nội dung hay asset. Repo gọi backend riêng (biến NEXT\_PUBLIC\_PROD\_BACKEND\_URL) nên cần tự dựng API; Next/Tailwind bản cũ (purge, swiper/core); ảnh trong public/bg-img là tài sản của tác giả.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `pages/index.tsx`, `components/HeroSection/Slideshow.tsx`, `components/Card/Card.tsx`, `tailwind.config.js`, `messages/common/en.json`.

Nguồn ghim: [pages/index.tsx](<https://github.com/satnaing/haru-fashion/blob/672e10cc499a938221716941de7460f2a7a4aef5/pages/index.tsx>), [components/HeroSection/Slideshow.tsx](<https://github.com/satnaing/haru-fashion/blob/672e10cc499a938221716941de7460f2a7a4aef5/components/HeroSection/Slideshow.tsx>), [components/Card/Card.tsx](<https://github.com/satnaing/haru-fashion/blob/672e10cc499a938221716941de7460f2a7a4aef5/components/Card/Card.tsx>), [tailwind.config.js](<https://github.com/satnaing/haru-fashion/blob/672e10cc499a938221716941de7460f2a7a4aef5/tailwind.config.js>), [messages/common/en.json](<https://github.com/satnaing/haru-fashion/blob/672e10cc499a938221716941de7460f2a7a4aef5/messages/common/en.json>).

## Fashion-eCommerce-Shop-in-React: cửa hàng thời trang React + Tailwind với banner ảnh lớn và lưới sản phẩm tối giản (6/10)

**Là khuôn chuẩn cho:** khuôn shop thời trang đơn giản: banner ảnh toàn khung có hai nút kêu gọi, lưới bộ sưu tập theo danh mục, thẻ sản phẩm một cột chữ căn giữa

[liên kết](https://github.com/Kuzma02/Fashion-eCommerce-Shop-in-React) · `Kuzma02/Fashion-eCommerce-Shop-in-React` · license: MIT · ★ 102 (2026-12-18) · đọc mã tại `b3e363da`

**Vì sao hay:**

- pages/Landing.tsx chỉ ghép ba khối Banner, HomeCollectionSection, CategoriesSection nên trang chủ đọc được trong một màn hình mã.
- components/Banner.tsx dùng ảnh nền cùng tiêu đề trắng 'Discover the Best Fashion Collection' và hai nút (Shop Now nền trắng, See Collection viền trắng), có biến thể cỡ chữ cho max-sm và dưới 400px.
- components/ProductItem.tsx: ảnh, tên, danh mục màu nâu secondaryBrown (#8A8475 khai báo trong tailwind.config.js), giá đậm, hai nút xếp dọc; mọi thẻ cùng một khung nên lưới đều.
- features/cart/cartSlice.tsx (Redux Toolkit) gộp dòng trùng id bằng cách cộng quantity rồi tính lại subtotal; ShopFilterAndSort.tsx có sắp theo popularity, giá tăng/giảm; dữ liệu mẫu ở src/data/db.json.

**Học được:**

- Một token màu trung tính ấm (nâu xám) cho phụ đề danh mục làm giao diện thời trang dịu, ít màu.
- Banner hai nút (chính/viền) là mẫu kêu gọi gọn cho trang bán quần áo.
- Tách trang (pages/), thành phần (components/), trạng thái (features/) theo cỡ nhỏ, dễ thay dữ liệu db.json bằng API.

**Cách áp dụng:** Đọc components/Banner.tsx, ProductItem.tsx và features/cart/cartSlice.tsx. Dùng làm điểm khởi đầu cho shop thời trang nhỏ cần giao diện sạch; thay ảnh, màu và chữ.

**Tránh/giới hạn:** Repo mang tính bài thực hành: nhiều class kích thước cố định theo px (w-[400px], leading-[72px]) nên co giãn thô; ảnh trong public/assets và tên thương hiệu mẫu cần thay, không sao chép asset gốc. Chưa đọc trang Checkout/Auth.

Điểm: nổi tiếng 1/3 · chất lượng 2/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `src/pages/Landing.tsx`, `src/components/Banner.tsx`, `src/components/ProductItem.tsx`, `src/components/CategoriesSection.tsx`, `src/features/cart/cartSlice.tsx`, `src/components/ShopFilterAndSort.tsx`, `tailwind.config.js`.

Nguồn ghim: [src/pages/Landing.tsx](<https://github.com/Kuzma02/Fashion-eCommerce-Shop-in-React/blob/b3e363dafda6864f4347ef57ab8b23133e5ac5fc/src/pages/Landing.tsx>), [src/components/Banner.tsx](<https://github.com/Kuzma02/Fashion-eCommerce-Shop-in-React/blob/b3e363dafda6864f4347ef57ab8b23133e5ac5fc/src/components/Banner.tsx>), [src/components/ProductItem.tsx](<https://github.com/Kuzma02/Fashion-eCommerce-Shop-in-React/blob/b3e363dafda6864f4347ef57ab8b23133e5ac5fc/src/components/ProductItem.tsx>), [src/components/CategoriesSection.tsx](<https://github.com/Kuzma02/Fashion-eCommerce-Shop-in-React/blob/b3e363dafda6864f4347ef57ab8b23133e5ac5fc/src/components/CategoriesSection.tsx>), [src/features/cart/cartSlice.tsx](<https://github.com/Kuzma02/Fashion-eCommerce-Shop-in-React/blob/b3e363dafda6864f4347ef57ab8b23133e5ac5fc/src/features/cart/cartSlice.tsx>), [src/components/ShopFilterAndSort.tsx](<https://github.com/Kuzma02/Fashion-eCommerce-Shop-in-React/blob/b3e363dafda6864f4347ef57ab8b23133e5ac5fc/src/components/ShopFilterAndSort.tsx>), [tailwind.config.js](<https://github.com/Kuzma02/Fashion-eCommerce-Shop-in-React/blob/b3e363dafda6864f4347ef57ab8b23133e5ac5fc/tailwind.config.js>).

## clothing-store (Rumusha): cửa hàng quần áo Next.js headless Shopify với video hero, slider tùy biến và hiệu ứng reveal (6/10)

**Là khuôn chuẩn cho:** khuôn shop thời trang headless: dữ liệu sản phẩm/menu/trang từ Shopify Storefront GraphQL, trang chủ ghép nhiều section tải động

[liên kết](https://github.com/rashidshamloo/clothing-store) · `rashidshamloo/clothing-store` · license: GPL-3.0 · ★ 65 (2026-12-18) · đọc mã tại `d6a56424`

**Vì sao hay:**

- README nêu thiết kế Figma/Behance rồi hiện thực, Shopify chạy headless, truy vấn GraphQL ở server component và server action có cache, thêm truy vấn riêng cho mục Best Seller.
- src/app/page.tsx ghép HomeVideo, Discounts, BestSellers, Promotions, NewArrivals, AboutUs; các section dưới hero nạp bằng next/dynamic kèm component Loading, kèm metadata OpenGraph; route có sitemap.ts, robots.ts, opengraph-image.tsx.
- components/sections/HomeVideo.tsx là video hero muted/loop/autoPlay (webm + mp4, preload) phủ toàn khung kèm logo góc dưới; components/product/ProductCard.tsx đổi ảnh theo biến thể màu bằng Framer Motion.
- src/settings/colors.ts ánh xạ tên màu biến thể Shopify (Off White, Moca, Dark Brown, Navy...) sang mã hex để hiện chấm màu; lib/shopify/queries và fragments tách riêng truy vấn, mutation giỏ hàng.

**Học được:**

- Video hero ngắn là cách mở đầu mạnh cho thương hiệu quần áo.
- Biến thể màu hiển thị bằng bảng ánh xạ tên màu sang hex, đổi ảnh theo biến thể.
- Tách lib/shopify (queries, fragments, mutations, types) khỏi giao diện.

**Cách áp dụng:** Đọc src/app/page.tsx, components/sections/HomeVideo.tsx, components/product/ProductCard.tsx, src/settings/colors.ts và lib/shopify/queries/product.ts. Dùng làm tham chiếu kiến trúc headless Shopify cho shop thời trang.

**Tránh/giới hạn:** GPL-3.0 (copyleft): dùng lại mã đòi phát hành mã dẫn xuất cùng giấy phép; không dùng cho dự án đóng. Thương hiệu Rumusha, logo, video clothing-shoot.webm và ảnh là sản phẩm của tác giả, không sao chép; cần tài khoản Shopify và biến môi trường riêng.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `LICENSE`, `README.md`, `src/app/page.tsx`, `src/components/sections/HomeVideo.tsx`, `src/components/product/ProductCard.tsx`, `src/settings/colors.ts`, `src/lib/shopify/queries/product.ts`.

Nguồn ghim: [README.md](<https://github.com/rashidshamloo/clothing-store/blob/d6a564245f51dc5aa981efab7a4b4070d3080823/README.md>), [src/app/page.tsx](<https://github.com/rashidshamloo/clothing-store/blob/d6a564245f51dc5aa981efab7a4b4070d3080823/src/app/page.tsx>), [src/components/sections/HomeVideo.tsx](<https://github.com/rashidshamloo/clothing-store/blob/d6a564245f51dc5aa981efab7a4b4070d3080823/src/components/sections/HomeVideo.tsx>), [src/components/product/ProductCard.tsx](<https://github.com/rashidshamloo/clothing-store/blob/d6a564245f51dc5aa981efab7a4b4070d3080823/src/components/product/ProductCard.tsx>), [src/settings/colors.ts](<https://github.com/rashidshamloo/clothing-store/blob/d6a564245f51dc5aa981efab7a4b4070d3080823/src/settings/colors.ts>), [src/lib/shopify/queries/product.ts](<https://github.com/rashidshamloo/clothing-store/blob/d6a564245f51dc5aa981efab7a4b4070d3080823/src/lib/shopify/queries/product.ts>).

## Fashe: theme Shopify Online Store 2.0 cho thời trang, một file CSS, không phụ thuộc, token thiết kế sinh từ cài đặt theme (5/10)

**Là khuôn chuẩn cho:** khuôn theme cửa hàng thời trang/phụ kiện: section hero ảnh hoặc video, bộ sưu tập nổi bật dạng lưới/carousel, thẻ sản phẩm tỉ lệ ảnh cấu hình được

[liên kết](https://github.com/ColorlibHQ/Fashe) · `ColorlibHQ/Fashe` · license: Không có LICENSE · ★ 50 (2026-12-18) · đọc mã tại `9306b1a2`

**Vì sao hay:**

- README mô tả theme dựng lại 2026 trên Online Store 2.0 theme blocks, không jQuery, không CSS framework, một stylesheet (assets/base.css) và một ES module (assets/theme.js); cây có sections/, blocks/, snippets/, templates/, locales/.
- snippets/theme-styles.liquid khai báo font heading/body (font\_face, font\_modify bold/italic) và màu theo color\_schemes từ cài đặt, còn assets/base.css chỉ dùng biến (font-size theo --text-h1.., text-wrap: balance, màu rgb(var(--color-text))).
- sections/hero.liquid nhận video hoặc ảnh (image\_tag với widths 750..3000, fetchpriority high), chiều cao --banner-height theo vh, độ mờ lớp phủ và vị trí nội dung left/center/right đều là setting.
- sections/featured-collection.liquid hỗ trợ layout lưới hoặc carousel, số cột desktop/mobile cấu hình, và vẫn dựng khung thẻ placeholder khi chưa có sản phẩm; snippets/product-card.liquid chọn tỉ lệ ảnh square/portrait/tall từ settings.card\_image\_ratio.

**Học được:**

- Mọi giá trị hình ảnh (tỉ lệ, chiều cao, lớp phủ, cột) là setting để thương gia đổi mà không sửa CSS.
- Thẻ trống (placeholder) giúp xem bố cục trong trình chỉnh theme khi chưa có dữ liệu.
- Ảnh responsive đủ srcset/sizes, ảnh hero ưu tiên tải.

**Cách áp dụng:** Đọc sections/hero.liquid, sections/featured-collection.liquid, snippets/product-card.liquid, snippets/theme-styles.liquid và assets/base.css. Dùng làm khung cho theme/trang shop thời trang cần cấu hình bằng setting.

**Tránh/giới hạn:** Repo KHÔNG có LICENSE (README tự ghi chưa nêu điều khoản và dặn không giả định MIT): chỉ tham khảo bố cục, không sao chép mã, nội dung hay asset; cần hỏi tác giả nếu muốn dùng lại.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `sections/hero.liquid`, `sections/featured-collection.liquid`, `snippets/product-card.liquid`, `snippets/theme-styles.liquid`, `assets/base.css`.

Nguồn ghim: [README.md](<https://github.com/ColorlibHQ/Fashe/blob/9306b1a21648abce218f74f75e95b93ee2bbf77a/README.md>), [sections/hero.liquid](<https://github.com/ColorlibHQ/Fashe/blob/9306b1a21648abce218f74f75e95b93ee2bbf77a/sections/hero.liquid>), [sections/featured-collection.liquid](<https://github.com/ColorlibHQ/Fashe/blob/9306b1a21648abce218f74f75e95b93ee2bbf77a/sections/featured-collection.liquid>), [snippets/product-card.liquid](<https://github.com/ColorlibHQ/Fashe/blob/9306b1a21648abce218f74f75e95b93ee2bbf77a/snippets/product-card.liquid>), [snippets/theme-styles.liquid](<https://github.com/ColorlibHQ/Fashe/blob/9306b1a21648abce218f74f75e95b93ee2bbf77a/snippets/theme-styles.liquid>), [assets/base.css](<https://github.com/ColorlibHQ/Fashe/blob/9306b1a21648abce218f74f75e95b93ee2bbf77a/assets/base.css>).
