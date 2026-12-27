<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Ăn uống, nhà hàng, quán cà phê (9 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Grilli: trang một trang cho nhà hàng, nền tối, vàng kim và chữ Forum (8/10)

**Là khuôn chuẩn cho:** khuôn landing nhà hàng cao cấp một trang: hero slider, dịch vụ, món đặc biệt, thực đơn, đánh giá, đặt bàn, sự kiện

[liên kết](https://github.com/codewithsadee/grilli) · `codewithsadee/grilli` · license: MIT · ★ 585 (2026-12-18) · đọc mã tại `87881dc5`

**Vì sao hay:**

- index.html chia thành các section có aria-label/aria-labelledby (hero, service, about, special-dish, menu, testi, reservation, features, event): thứ tự kể chuyện chuẩn của trang nhà hàng, kết bằng form Online Reservation (tên, điện thoại, số người, ngày giờ).
- assets/css/style.css (2142 dòng) mở bằng khối :root có tên token: màu (--gold-crayola, --smoky-black-1..3, --eerie-black-\*), gradient, cỡ chữ theo vai (--fontSize-display-1, headline, title, body, label) dùng calc(rem + vw) để chữ co giãn không cần nhiều media query.
- style-guide.md liệt kê riêng màu, gradient, kiểu chữ (Forum cho tiêu đề, DM Sans cho thân) làm tài liệu thiết kế đi kèm mã.
- assets/js/script.js 169 dòng vanilla JS: preloader gắn class khi load, header ẩn khi cuộn xuống và hiện khi cuộn lên, hero slider tự chạy 7 giây và dừng khi rê chuột vào nút, parallax theo chuột qua data-parallax-speed; hook DOM đều dùng thuộc tính data-\*.

**Học được:**

- Dùng thang token (màu, cỡ chữ theo vai, line-height) khai ở :root và một style-guide ngắn làm nguồn thiết kế.
- Header tự ẩn khi cuộn xuống, hiện khi cuộn lên; preloader gắn theo sự kiện load.
- Chọn phần tử bằng thuộc tính data-\* thay cho class kiểu dáng để tách JS khỏi CSS.
- Thứ tự section cho nhà hàng: hero, dịch vụ, giới thiệu, món nổi bật, thực đơn, đánh giá, đặt bàn.

**Cách áp dụng:** Đọc index.html, assets/css/style.css (khối :root), style-guide.md và assets/js/script.js. Dùng khuôn một trang tối kèm tông vàng cho nhà hàng, quán bar, quán cà phê cao cấp cần trang giới thiệu kèm biểu mẫu đặt bàn.

**Tránh/giới hạn:** Form đặt bàn chỉ là HTML (action rỗng), chưa có xử lý phía máy chủ nên phải tự nối API. Ảnh, tên Grilli, logo và nội dung mẫu là tài sản của tác giả, không sao chép chúng; chỉ học cấu trúc và token. Còn tệp Thumbs.db thừa trong repo; script.js không kiểm null nên bỏ phần tử HTML là lỗi.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `README.md`, `style-guide.md`, `index.html`, `assets/css/style.css`, `assets/js/script.js`.

Nguồn ghim: [index.html](<https://github.com/codewithsadee/grilli/blob/87881dc560cf50c908471b90db95adffe1c0a866/index.html>), [assets/css/style.css](<https://github.com/codewithsadee/grilli/blob/87881dc560cf50c908471b90db95adffe1c0a866/assets/css/style.css>), [style-guide.md](<https://github.com/codewithsadee/grilli/blob/87881dc560cf50c908471b90db95adffe1c0a866/style-guide.md>), [assets/js/script.js](<https://github.com/codewithsadee/grilli/blob/87881dc560cf50c908471b90db95adffe1c0a866/assets/js/script.js>).

## restaurant-hugo (Gethugothemes): theme Hugo cho nhà hàng, mỗi section bật tắt bằng dữ liệu YAML (7/10)

**Là khuôn chuẩn cho:** khuôn site nhà hàng tĩnh bằng Hugo: trang chủ ghép từ các partial hero, gallery, về chúng tôi, blog, thực đơn, đăng ký nhận tin, liên hệ

[liên kết](https://github.com/themefisher/restaurant-hugo) · `themefisher/restaurant-hugo` · license: MIT · ★ 99 (2026-12-18) · đọc mã tại `14c7742a`

**Vì sao hay:**

- layouts/index.html chỉ gọi lần lượt các partial (hero-area, header, gallery, about, blog, food-menu, subscription, contact): thứ tự trang nằm ở một tệp.
- Mỗi partial (vd food-menu.html) bọc trong điều kiện site.Data.homepage.<khối>.enable và đọc tiêu đề, mô tả, danh sách món từ exampleSite/data/homepage.yml: chủ quán sửa YAML để bật tắt hoặc đổi nội dung mà không đụng HTML.
- Thực đơn là mảng pricing\_item gồm title, price, description, render thành danh sách có đường kẻ chấm giữa tên và giá; hiệu ứng wow.js fadeInUp có độ trễ khai ngay trên thẻ.
- theme.toml khai tên, giấy phép MIT, phiên bản Hugo tối thiểu và có exampleSite kèm cấu hình đa ngôn ngữ, bài viết mẫu.

**Học được:**

- Dùng một tệp data làm nguồn nội dung trang chủ, mỗi khối có cờ enable.
- Đóng gói theme kèm exampleSite chạy được ngay để người dùng thấy cấu hình mẫu.
- Thực đơn dạng danh sách tên, giá, mô tả nhẹ, dễ thay bằng dữ liệu thật.

**Cách áp dụng:** Đọc layouts/index.html, layouts/partials/food-menu.html, exampleSite/data/homepage.yml và theme.toml. Dùng để dựng site giới thiệu quán cho chủ quán tự sửa nội dung bằng YAML hoặc Markdown.

**Tránh/giới hạn:** Giao diện dùng Bootstrap 3/4, jQuery, wow.js và slick cũ; nội dung mẫu là lorem ipsum. Thương hiệu Gethugothemes trong theme.toml và ảnh mẫu không phải của bạn, không sao chép.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `theme.toml`, `layouts/index.html`, `layouts/partials/food-menu.html`, `layouts/partials/hero-area.html`, `exampleSite/data/homepage.yml`.

Nguồn ghim: [layouts/index.html](<https://github.com/themefisher/restaurant-hugo/blob/14c7742ab5607804481f090905c9ddffd3977d74/layouts/index.html>), [layouts/partials/food-menu.html](<https://github.com/themefisher/restaurant-hugo/blob/14c7742ab5607804481f090905c9ddffd3977d74/layouts/partials/food-menu.html>), [layouts/partials/hero-area.html](<https://github.com/themefisher/restaurant-hugo/blob/14c7742ab5607804481f090905c9ddffd3977d74/layouts/partials/hero-area.html>), [exampleSite/data/homepage.yml](<https://github.com/themefisher/restaurant-hugo/blob/14c7742ab5607804481f090905c9ddffd3977d74/exampleSite/data/homepage.yml>), [theme.toml](<https://github.com/themefisher/restaurant-hugo/blob/14c7742ab5607804481f090905c9ddffd3977d74/theme.toml>).

## Grecko: mẫu nhà hàng Bootstrap nhiều trang, lazyload ảnh, service worker và quy trình build tối ưu (7/10)

**Là khuôn chuẩn cho:** khuôn website nhà hàng nhiều trang tĩnh: trang chủ, thực đơn món, tráng miệng, đồ uống, album, thư viện ảnh, đặt bàn, liên hệ

[liên kết](https://github.com/PictureElement/grecko) · `PictureElement/grecko` · license: MIT · ★ 96 (2026-12-18) · đọc mã tại `10aa0768`

**Vì sao hay:**

- src/ có sẵn bộ trang: index, about, album, contact, food, desserts, drinks, reservations và năm trang gallery-\*; menu điều hướng gom Food, Desserts, Drinks vào một dropdown.
- README liệt kê mục tiêu hiệu năng: lazysizes cho ảnh và iframe, srcset sinh theo breakpoint từ Cloudinary, điểm cao trên PageSpeed và Lighthouse, HTML ngữ nghĩa hợp lệ.
- script.sh chạy chuỗi grunt purifycss, cssmin, uglify, critical, htmlmin rồi dùng perl thay ba thẻ link CSS bằng một purestyles.css, xuất sang docs/ để phát hành trên GitHub Pages.
- src/service-worker.js cache toàn bộ trang, JS, CSS và logo (khai danh sách filesToCache); src/js/\*-animations.js dùng IntersectionObserver kèm Animate.css để hiện từng khối khi cuộn, mỗi trang một tệp.

**Học được:**

- Chia thực đơn thành nhiều trang theo nhóm (đồ ăn, tráng miệng, đồ uống) thay vì một trang dài.
- Quy trình build tĩnh: purge CSS, gộp, minify, inline CSS tới hạn, minify HTML.
- Service worker precache để trang mở được khi mạng yếu; ảnh responsive với srcset và lazyload.
- Hiệu ứng hiện khi cuộn bằng IntersectionObserver, ngừng quan sát sau lần đầu.

**Cách áp dụng:** Đọc README.md, script.sh, src/service-worker.js, src/pages/reservations.html và src/js/homepage-animations.js. Dùng cho quán ăn cần site tĩnh nhiều trang, nhanh, chạy được offline.

**Tránh/giới hạn:** Bootstrap 4 và jQuery đã cũ; homepage-animations.js lặp thủ công theo id nên khó mở rộng (nên viết lại thành một vòng lặp theo data-attribute). Đường dẫn trong service worker đang cố định /website-template-3/, phải đổi khi phát hành. Ảnh và thương hiệu Grecko không thuộc phần dùng lại, không sao chép.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `README.md`, `script.sh`, `src/index.html`, `src/css/main.css`, `src/js/site.js`, `src/js/homepage-animations.js`, `src/service-worker.js`, `src/pages/reservations.html`.

Nguồn ghim: [README.md](<https://github.com/PictureElement/grecko/blob/10aa07687ea501644e24ceab6d6b6ef501611886/README.md>), [script.sh](<https://github.com/PictureElement/grecko/blob/10aa07687ea501644e24ceab6d6b6ef501611886/script.sh>), [src/service-worker.js](<https://github.com/PictureElement/grecko/blob/10aa07687ea501644e24ceab6d6b6ef501611886/src/service-worker.js>), [src/pages/reservations.html](<https://github.com/PictureElement/grecko/blob/10aa07687ea501644e24ceab6d6b6ef501611886/src/pages/reservations.html>), [src/js/homepage-animations.js](<https://github.com/PictureElement/grecko/blob/10aa07687ea501644e24ceab6d6b6ef501611886/src/js/homepage-animations.js>), [src/index.html](<https://github.com/PictureElement/grecko/blob/10aa07687ea501644e24ceab6d6b6ef501611886/src/index.html>).

## nextorders/food: website đặt món giao hàng Nuxt, giao diện tách khỏi backend qua food-schema (7/10)

**Là khuôn chuẩn cho:** khuôn website tự bán đồ ăn cho nhà hàng nhỏ và chuỗi: danh mục, thẻ món, giỏ hàng cố định, giao hoặc tự đến lấy, đa ngôn ngữ, đa thành phố

[liên kết](https://github.com/nextorders/food) · `nextorders/food` · license: MIT · ★ 95 (2026-12-18) · đọc mã tại `ea6da5b1`

**Vì sao hay:**

- README.md nêu rõ kiến trúc: web-app (cửa hàng) tách khỏi backend của chủ quán, nối nhau bằng packages/food-schema (kiểu và schema dùng chung); apps/essence là backend ví dụ, apps/web-app-selector là màn chọn thành phố. Nêu mục tiêu PageSpeed 100, SSR đa trang, 11+ ngôn ngữ.
- apps/web-app/app/layouts/default.vue dựng bố cục ba cột cố định: thanh điều hướng bên trái (màn lớn), vùng nội dung cuộn ở giữa, giỏ hàng luôn hiện ở bên phải từ xl; màn nhỏ dùng USlideover cho menu.
- components/product/Card.vue và CategoryBlock.vue: thẻ món ảnh vuông có huy hiệu, giá 'từ' khi có nhiều biến thể, nút thêm hoặc bộ đếm khi đã trong giỏ, lưới 2 đến 4 cột, chỉ ảnh đầu trang tải ngay còn lại lazy.
- Cart/DeliveryMethodSwitch.vue (tab giao hàng hoặc tự lấy, tự vô hiệu khi kênh không khả dụng) và modal/DeliverySchedule.vue (lịch từng ngày, tô ngày hiện tại) lấy dữ liệu từ channel store.

**Học được:**

- Tách giao diện cửa hàng khỏi dữ liệu bằng schema kiểu chung để thay backend mà không sửa UI.
- Giỏ hàng cố định ở cột phải trên desktop để giảm bước chuyển trang khi đặt món.
- Trạng thái kênh (giao, lấy, bảo trì, giờ làm việc) lấy từ store và điều khiển UI, thay cho đoạn cứng trong component.
- Chỉ tải ngay ảnh của khối đầu, các khối sau lazy để giữ điểm tốc độ.

**Cách áp dụng:** Đọc README.md, apps/web-app/app/layouts/default.vue, components/product/Card.vue, CategoryBlock.vue và Cart/DeliveryMethodSwitch.vue. Dùng khuôn cửa hàng đặt món cho quán ăn, tiệm bánh, quán cà phê có giao hàng và nhận tại quán.

**Tránh/giới hạn:** Repo là monorepo pnpm (Nuxt, Nuxt UI, Pinia) nên nặng với quán nhỏ; web-app cần backend tuân food-schema, chưa đọc packages/food-schema hay apps/essence. app.config.ts còn tên dự án nextorders/food: đổi thương hiệu, không sao chép tên, logo hay ảnh của họ.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `README.md`, `apps/web-app/app/app.config.ts`, `apps/web-app/app/layouts/default.vue`, `apps/web-app/app/pages/index.vue`, `apps/web-app/app/components/product/Card.vue`, `apps/web-app/app/components/CategoryBlock.vue`, `apps/web-app/app/components/Cart/DeliveryMethodSwitch.vue`, `apps/web-app/app/components/modal/DeliverySchedule.vue`.

Nguồn ghim: [README.md](<https://github.com/nextorders/food/blob/ea6da5b17a07e5a43e1fd22972a37ab2fc3c016e/README.md>), [apps/web-app/app/layouts/default.vue](<https://github.com/nextorders/food/blob/ea6da5b17a07e5a43e1fd22972a37ab2fc3c016e/apps/web-app/app/layouts/default.vue>), [apps/web-app/app/components/product/Card.vue](<https://github.com/nextorders/food/blob/ea6da5b17a07e5a43e1fd22972a37ab2fc3c016e/apps/web-app/app/components/product/Card.vue>), [apps/web-app/app/components/CategoryBlock.vue](<https://github.com/nextorders/food/blob/ea6da5b17a07e5a43e1fd22972a37ab2fc3c016e/apps/web-app/app/components/CategoryBlock.vue>), [apps/web-app/app/components/Cart/DeliveryMethodSwitch.vue](<https://github.com/nextorders/food/blob/ea6da5b17a07e5a43e1fd22972a37ab2fc3c016e/apps/web-app/app/components/Cart/DeliveryMethodSwitch.vue>), [apps/web-app/app/components/modal/DeliverySchedule.vue](<https://github.com/nextorders/food/blob/ea6da5b17a07e5a43e1fd22972a37ab2fc3c016e/apps/web-app/app/components/modal/DeliverySchedule.vue>).

## Zinger: website nhà hàng Next.js kèm đặt món, thanh toán Stripe và trang quản trị (7/10)

**Là khuôn chuẩn cho:** khuôn website nhà hàng có đặt món trực tuyến: banner, giới thiệu, thư viện món, cách hoạt động, thực đơn lọc theo danh mục, đánh giá, giỏ hàng, đơn hàng, admin

[liên kết](https://github.com/Pinqua/Zinger) · `Pinqua/Zinger` · license: MIT · ★ 65 (2026-12-18) · đọc mã tại `5593b463`

**Vì sao hay:**

- src/pages/index.js ghép Banner, Info, About, FoodGallery, HowItWork, Menu, Testimonials; getStaticProps lấy dishes và categories từ MongoDB với revalidate: 1 để trang tĩnh vẫn cập nhật thực đơn.
- components/Menu/Menu.js có thanh lọc danh mục cuộn ngang (nhấn lại để bỏ lọc) và lưới món 1 đến 4 cột theo breakpoint tuỳ chỉnh xxs đến 2xl.
- src/slices/cartSlice.js (Redux Toolkit) cộng dồn qty cho cùng món, hydrate từ bộ nhớ, bật toast khi thêm; pages/api/create-checkout-session.js tạo phiên Stripe Checkout, lưu giỏ tạm vào collection temp có TTL.
- Có thêm vùng pages/admin (món, danh mục, đơn, người dùng), api/webhook.js nhận Stripe, next-auth và PWA (sw.js, site.webmanifest); tailwind.config.js khai màu primary light/dark.

**Học được:**

- Trang chủ tĩnh kèm ISR để thực đơn do chủ quán sửa hiện nhanh mà không build lại.
- Bộ lọc danh mục là một thanh cuộn ngang, hợp với màn hình điện thoại.
- Tách luồng khách (menu, giỏ, đơn) và luồng quản trị (món, danh mục, trạng thái đơn) trong cùng ứng dụng.

**Cách áp dụng:** Đọc src/pages/index.js, components/Menu/Menu.js, slices/cartSlice.js và api/create-checkout-session.js. Dùng làm khuôn cho quán ăn nhỏ muốn đặt món và thanh toán thẻ ngay trên website.

**Tránh/giới hạn:** create-checkout-session.js nhận giá (item.price) từ client rồi đưa thẳng vào Stripe: phải tra giá phía máy chủ theo id món trước khi dùng. Tiền tệ cố định INR, mã shipping\_rates và quốc gia giao hàng viết cứng. Pages Router, Tailwind 2 (purge/jit) và next-auth cũ cần nâng cấp. Logo và tên Zinger là của tác giả, không sao chép.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `README.md`, `src/pages/index.js`, `src/components/Menu/Menu.js`, `src/slices/cartSlice.js`, `src/pages/api/create-checkout-session.js`, `tailwind.config.js`.

Nguồn ghim: [src/pages/index.js](<https://github.com/Pinqua/Zinger/blob/5593b46371c5e41565a7351886cb0e280b891669/src/pages/index.js>), [src/components/Menu/Menu.js](<https://github.com/Pinqua/Zinger/blob/5593b46371c5e41565a7351886cb0e280b891669/src/components/Menu/Menu.js>), [src/slices/cartSlice.js](<https://github.com/Pinqua/Zinger/blob/5593b46371c5e41565a7351886cb0e280b891669/src/slices/cartSlice.js>), [src/pages/api/create-checkout-session.js](<https://github.com/Pinqua/Zinger/blob/5593b46371c5e41565a7351886cb0e280b891669/src/pages/api/create-checkout-session.js>), [tailwind.config.js](<https://github.com/Pinqua/Zinger/blob/5593b46371c5e41565a7351886cb0e280b891669/tailwind.config.js>).

## Gericht: landing nhà hàng React, ghép section từ thư mục container và dữ liệu menu tách riêng (6/10)

**Là khuôn chuẩn cho:** khuôn landing một trang cho nhà hàng/quán bar: header, giới thiệu, thực đơn rượu và cocktail, đầu bếp, câu chuyện, giải thưởng, thư viện ảnh, tìm chúng tôi, bản tin

[liên kết](https://github.com/adrianhajdin/project_modern_ui_ux_restaurant) · `adrianhajdin/project_modern_ui_ux_restaurant` · license: Không có LICENSE (mặc định bảo lưu mọi quyền) · ★ 1.464 (2026-12-18) · đọc mã tại `0110dcad`

**Vì sao hay:**

- src/App.js chỉ ghép 10 khối (Navbar, Header, AboutUs, SpecialMenu, Chef, Intro, Laurels, Gallery, FindUs, Footer): một trang đọc theo mạch kể chuyện thương hiệu.
- src/index.css khai token :root (Cormorant Upright cho tiêu đề, Open Sans cho thân, vàng #DCCA87, đen #0C0C0C) và thư mục tách container (khối lớn) với components (SubHeading, MenuItem, Navbar).
- container/Menu/SpecialMenu.jsx dựng hai cột (Wine & Beer, Cocktails) quanh ảnh giữa, dữ liệu từ constants/data.js (title, price, tags); Gallery.jsx có dải ảnh cuộn ngang với nút trái phải.
- Có thêm thư mục starter\_src để người học đối chiếu bản xuất phát với bản hoàn chỉnh.

**Học được:**

- Chia thư mục container (section) và components (mảnh dùng lại) để trang dài vẫn dễ đọc.
- Dữ liệu thực đơn đặt ở constants/data.js, component chỉ render.
- Cặp font serif cho tiêu đề và sans cho thân kèm một màu nhấn vàng tạo vẻ cao cấp.

**Cách áp dụng:** Đọc src/App.js, src/index.css, src/constants/data.js và src/container/Menu/SpecialMenu.jsx. Chỉ tham khảo bố cục, thứ tự section và palette cho nhà hàng, quán bar.

**Tránh/giới hạn:** Repo là mã đi kèm video hướng dẫn và không có LICENSE nên mặc định mọi quyền được giữ: không sao chép mã, ảnh hay văn bản mẫu, chỉ học bố cục. Nội dung lorem ipsum, form bản tin chưa nối backend, các nút View More chưa có hành động.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `src/App.js`, `src/index.css`, `src/constants/data.js`, `src/container/Menu/SpecialMenu.jsx`, `src/container/Gallery/Gallery.jsx`.

Nguồn ghim: [src/App.js](<https://github.com/adrianhajdin/project_modern_ui_ux_restaurant/blob/0110dcad34908d2139d1ab8f0a15573f1f3317ed/src/App.js>), [src/index.css](<https://github.com/adrianhajdin/project_modern_ui_ux_restaurant/blob/0110dcad34908d2139d1ab8f0a15573f1f3317ed/src/index.css>), [src/constants/data.js](<https://github.com/adrianhajdin/project_modern_ui_ux_restaurant/blob/0110dcad34908d2139d1ab8f0a15573f1f3317ed/src/constants/data.js>), [src/container/Menu/SpecialMenu.jsx](<https://github.com/adrianhajdin/project_modern_ui_ux_restaurant/blob/0110dcad34908d2139d1ab8f0a15573f1f3317ed/src/container/Menu/SpecialMenu.jsx>), [src/container/Gallery/Gallery.jsx](<https://github.com/adrianhajdin/project_modern_ui_ux_restaurant/blob/0110dcad34908d2139d1ab8f0a15573f1f3317ed/src/container/Gallery/Gallery.jsx>).

## Pizza Man: website đặt pizza React gồm menu, giỏ, thanh toán, đơn hàng, FAQ và trang pháp lý (6/10)

**Là khuôn chuẩn cho:** bộ trang đầy đủ của một tiệm đặt món trực tuyến: trang chủ, menu theo danh mục, giỏ, checkout, đơn, đăng nhập, FAQ, điều khoản, chính sách riêng tư

[liên kết](https://github.com/ruppysuppy/Pizza-Man) · `ruppysuppy/Pizza-Man` · license: MIT · ★ 159 (2026-12-18) · đọc mã tại `fbba9559`

**Vì sao hay:**

- src/App.js khai 14 route, mỗi trang nạp bằng React.lazy trong Suspense có Loader: tách bundle theo trang và có sẵn trang 404.
- Menu/Category/Item.js với item.module.css là thẻ món: ảnh nền cover phóng to 1.2 lần khi rê chuột, tên, mô tả, giá và bộ tăng giảm số lượng lấy từ Redux (cart, itemMap).
- Pages/FAQ dùng component Accordian và danh sách faqList.js tách riêng; có đủ trang Privacy, Terms, Disclaimer, thứ mà website bán đồ ăn thường thiếu.
- Pages/Home/Home.js: hero phủ lớp gradient đen 0.7 trên ảnh nền, logo, tiêu đề, nút Order Now trỏ thẳng /menu.

**Học được:**

- Một tiệm đặt món cần các trang phụ ngoài menu: đơn hàng, FAQ, điều khoản, quyền riêng tư.
- CSS Modules cho từng component, UI chung (Button, Input, Accordian, Loader) gom riêng.
- Chia route lazy để trang chủ nhẹ.

**Cách áp dụng:** Đọc src/App.js, src/components/Pages/Menu/Category/Item.js/Item.js, Pages/FAQ/FAQ.js và Pages/Home/Home.js. Dùng làm danh sách trang và luồng cho tiệm đồ ăn đặt trước.

**Tránh/giới hạn:** Mã cũ: React Router v5 (Switch), Redux connect, CRA, Bootstrap; đường dẫn thư mục Item.js/ đặt tên gây nhầm. Giá hiển thị đồng rupee cứng; luồng thanh toán và Firebase cần xem lại bảo mật trước khi dùng thật. Logo Pizza Man của tác giả, không sao chép.

Điểm: nổi tiếng 0/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `README.md`, `src/App.js`, `src/components/Pages/Menu/Category/Item.js/Item.js`, `src/components/Pages/Menu/Category/Item.js/item.module.css`, `src/components/Pages/FAQ/FAQ.js`, `src/components/Pages/Home/Home.js`.

Nguồn ghim: [src/App.js](<https://github.com/ruppysuppy/Pizza-Man/blob/fbba955958c5c3eaa144fee50266b3a8c0e0f913/src/App.js>), [src/components/Pages/Menu/Category/Item.js/Item.js](<https://github.com/ruppysuppy/Pizza-Man/blob/fbba955958c5c3eaa144fee50266b3a8c0e0f913/src/components/Pages/Menu/Category/Item.js/Item.js>), [src/components/Pages/Menu/Category/Item.js/item.module.css](<https://github.com/ruppysuppy/Pizza-Man/blob/fbba955958c5c3eaa144fee50266b3a8c0e0f913/src/components/Pages/Menu/Category/Item.js/item.module.css>), [src/components/Pages/FAQ/FAQ.js](<https://github.com/ruppysuppy/Pizza-Man/blob/fbba955958c5c3eaa144fee50266b3a8c0e0f913/src/components/Pages/FAQ/FAQ.js>), [src/components/Pages/Home/Home.js](<https://github.com/ruppysuppy/Pizza-Man/blob/fbba955958c5c3eaa144fee50266b3a8c0e0f913/src/components/Pages/Home/Home.js>).

## Astrorante: theme Astro cho nhà hàng, thực đơn có mục lục dính, giờ mở cửa và đa ngôn ngữ từ Storyblok (5/10)

**Là khuôn chuẩn cho:** khuôn site nhà hàng fine dining: các khối nội dung (hero, banner, thực đơn, tin tức) do CMS điều khiển, màu và font chỉnh từ CMS, 5 ngôn ngữ

[liên kết](https://github.com/unfolding-io/Astrorante) · `unfolding-io/Astrorante` · license: CC-BY-ND-4.0 · ★ 112 (2026-12-18) · đọc mã tại `ea73e355`

**Vì sao hay:**

- src/components/bloks/Menu.astro lấy menu theo danh mục từ Storyblok; nếu có hơn một danh mục thì hiện hàng nút neo dính đầu trang (sticky top-0) dẫn tới từng nhóm, mỗi nhóm có scroll-mt để không bị header che.
- src/layouts/Layout.astro đọc font, trọng số, cặp màu fg/bg (primary, secondary, accent, dark, light, info, warning, danger) từ cài đặt CMS, đổi hex sang rgb rồi tiêm vào CSS variable: chủ quán đổi màu thương hiệu không cần sửa mã.
- src/components/helpers/OpeningHours.astro gộp giờ mở cửa theo ngôn ngữ và hiển thị dạng danh sách ngày, giờ; src/i18n có en, de, es, fr, nl.
- src/styles/globals.css định nghĩa lưới .content-grid có vùng breakout, content và full-width bằng grid-template-columns, cho phép khối full-bleed mà vẫn giữ lề nội dung.

**Học được:**

- Thực đơn dài có mục lục dính và neo theo nhóm.
- Theme điều khiển bằng token do CMS cấp, đưa vào CSS variable ở layout.
- Lưới content/breakout/full-width bằng một lưới CSS thay vì lồng container.
- Khối giờ mở cửa tách thành component dùng lại ở header, footer, liên hệ.

**Cách áp dụng:** Đọc src/components/bloks/Menu.astro, src/layouts/Layout.astro, src/components/helpers/OpeningHours.astro và src/styles/globals.css. Chỉ tham khảo bố cục và cách thiết kế token cho nhà hàng.

**Tránh/giới hạn:** Giấy phép CC BY-ND 4.0 (LICENSE.md) cấm phân phối bản đã chỉnh sửa nên coi như không có quyền dùng lại: không sao chép mã, nội dung hay ảnh, chỉ học ý tưởng. Gắn chặt với Storyblok (Vue islands, SbBridge) và cần tài khoản.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `LICENSE.md`, `README.md`, `src/components/bloks/Menu.astro`, `src/components/helpers/OpeningHours.astro`, `src/layouts/Layout.astro`, `src/styles/globals.css`.

Nguồn ghim: [src/components/bloks/Menu.astro](<https://github.com/unfolding-io/Astrorante/blob/ea73e3552f1893d0c96c056b4a5e3986ae645d83/src/components/bloks/Menu.astro>), [src/layouts/Layout.astro](<https://github.com/unfolding-io/Astrorante/blob/ea73e3552f1893d0c96c056b4a5e3986ae645d83/src/layouts/Layout.astro>), [src/components/helpers/OpeningHours.astro](<https://github.com/unfolding-io/Astrorante/blob/ea73e3552f1893d0c96c056b4a5e3986ae645d83/src/components/helpers/OpeningHours.astro>), [src/styles/globals.css](<https://github.com/unfolding-io/Astrorante/blob/ea73e3552f1893d0c96c056b4a5e3986ae645d83/src/styles/globals.css>).

## nextjs-restaurant-website-cms: landing nhà hàng Next.js lấy nội dung từ headless CMS (5/10)

**Là khuôn chuẩn cho:** khuôn landing nhà hàng sang trọng (nền đen, vàng) có nội dung điều khiển bằng CMS: header, về chúng tôi, thực đơn đồ ăn và đồ uống, lịch sử, thư viện, video, liên hệ

[liên kết](https://github.com/cosmicjs/nextjs-restaurant-website-cms) · `cosmicjs/nextjs-restaurant-website-cms` · license: Không có LICENSE (mặc định bảo lưu mọi quyền) · ★ 100 (2026-12-18) · đọc mã tại `84d4e0d1`

**Vì sao hay:**

- src/pages/index.js ghép Layout, Home, AboutUs, Menu, Introduction, Gallery, VideoIntro, Contact; getStaticProps lấy dữ liệu từ Cosmic và chọn từng khối bằng chooseByType(data, 'header' | 'about' | 'food' ...).
- src/lib/api.js dùng COSMIC\_BUCKET\_SLUG và COSMIC\_READ\_KEY từ biến môi trường, có chế độ preview (status: 'all'), kèm api/revalidate.js để làm mới trang theo yêu cầu.
- components/Menu/index.jsx dựng hai cột Food và Drinks quanh một ảnh giữa, mỗi dòng gồm tên, giá, tag và liên kết sang trang chi tiết menu/[slug]; tất cả đọc bằng optional chaining nên thiếu dữ liệu vẫn không vỡ trang.
- src/styles/\_variables.scss gom token: font Cormorant Upright và Open Sans, màu vàng #dcca87, nền #0c0c0c, thời gian chuyển, bóng và độ rộng tối đa; mỗi component một styles.module.scss.

**Học được:**

- Tách nội dung (CMS) khỏi mã, chủ quán sửa thực đơn mà không cần lập trình viên.
- Chế độ preview và revalidate theo yêu cầu để xem trước và cập nhật nhanh.
- Biến SCSS dùng chung cho palette và font của một thương hiệu nhà hàng.

**Cách áp dụng:** Đọc src/pages/index.js, src/lib/api.js, src/components/Menu/index.jsx và src/styles/\_variables.scss. Chỉ tham khảo bố cục và cách nối CMS để dựng lại cho nhà hàng, quán bar, quán cà phê.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: không sao chép mã, nội dung hay ảnh, chỉ học bố cục và cách tổ chức. Next.js phiên bản cũ (pages/\_middleware.js, layout='fill'), phụ thuộc dịch vụ Cosmic.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `src/pages/index.js`, `src/lib/api.js`, `src/components/Menu/index.jsx`, `src/styles/_variables.scss`.

Nguồn ghim: [src/pages/index.js](<https://github.com/cosmicjs/nextjs-restaurant-website-cms/blob/84d4e0d197a48ee650cc03c5a3baea8360ed8e0b/src/pages/index.js>), [src/lib/api.js](<https://github.com/cosmicjs/nextjs-restaurant-website-cms/blob/84d4e0d197a48ee650cc03c5a3baea8360ed8e0b/src/lib/api.js>), [src/components/Menu/index.jsx](<https://github.com/cosmicjs/nextjs-restaurant-website-cms/blob/84d4e0d197a48ee650cc03c5a3baea8360ed8e0b/src/components/Menu/index.jsx>), [src/styles/\_variables.scss](<https://github.com/cosmicjs/nextjs-restaurant-website-cms/blob/84d4e0d197a48ee650cc03c5a3baea8360ed8e0b/src/styles/_variables.scss>).
