<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Du lịch, khách sạn, lưu trú (4 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## airbnb-clone: lưới tin lưu trú Next.js với tải thêm vô hạn, skeleton và bản đồ Leaflet (7/10)

**Là khuôn chuẩn cho:** marketplace lưu trú dạng Airbnb: lưới thẻ tin, lọc danh mục, tải thêm bằng IntersectionObserver, trang chi tiết, đặt chỗ, yêu thích, bản đồ

[liên kết](https://github.com/sudeepmahato16/airbnb-clone) · `sudeepmahato16/airbnb-clone` · license: MIT (LICENSE: Copyright 2024 Sudeep Mahato) · ★ 116 (2026-12-18) · đọc mã tại `fe8a793e`

**Vì sao hay:**

- app/page.tsx là server component: gọi getListings(searchParams) và getFavorites(), có EmptyState khi rỗng, lưới grid-cols-2 sm:3 lg:4 và component LoadMore nhận nextCursor, queryFn, queryKey.
- hooks/useLoadMore.ts dùng IntersectionObserver với rootMargin 240px, threshold 0.1, chỉ gọi tải thêm khi chưa loading, còn dữ liệu và không lỗi; disconnect khi cleanup.
- app/listings/[listingId]/loading.tsx dùng react-loading-skeleton với chiều cao theo breakpoint và cuộn lên đầu khi vào trang; cây app có trips, reservations, favorites, properties và webhook Stripe.
- README liệt kê Next.js, TypeScript, Tailwind, MongoDB, Prisma, NextAuth, Leaflet; components/navbar có Categories, Search, UserMenu; components/modals có SearchModal, RentModal.

**Học được:**

- Phân trang theo cursor + tải thêm bằng IntersectionObserver thay vì nút Next.
- Dùng modal cho tìm kiếm, đăng nhập và đăng tin để giữ ngữ cảnh người xem.
- Skeleton riêng cho trang chi tiết theo breakpoint.

**Cách áp dụng:** Đọc app/page.tsx, hooks/useLoadMore.ts và app/listings/[listingId]/loading.tsx. Dùng cho cổng homestay/lưu trú nhiều tin; thay thương hiệu và bố cục riêng.

**Tránh/giới hạn:** Là bản nhái giao diện Airbnb: tên, logo và bố cục thương hiệu Airbnb không sao chép; Tailwind chỉ cấu hình mặc định nên ít token thiết kế; cần MongoDB, Prisma, Stripe, EdgeStore để chạy đủ.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `README.md`, `app/page.tsx`, `hooks/useLoadMore.ts`, `app/listings/[listingId]/loading.tsx`, `tailwind.config.ts`.

Nguồn ghim: [app/page.tsx](<https://github.com/sudeepmahato16/airbnb-clone/blob/fe8a793e7f7e296e8f52a050b1536fb756323f5d/app/page.tsx>), [hooks/useLoadMore.ts](<https://github.com/sudeepmahato16/airbnb-clone/blob/fe8a793e7f7e296e8f52a050b1536fb756323f5d/hooks/useLoadMore.ts>), [app/listings/\\[listingId\\]/loading.tsx](<https://github.com/sudeepmahato16/airbnb-clone/blob/fe8a793e7f7e296e8f52a050b1536fb756323f5d/app/listings/[listingId]/loading.tsx>), [tailwind.config.ts](<https://github.com/sudeepmahato16/airbnb-clone/blob/fe8a793e7f7e296e8f52a050b1536fb756323f5d/tailwind.config.ts>).

## Golobe: web du lịch Next.js đặt vé và khách sạn với parallel routes cho bộ lọc và kết quả (7/10)

**Là khuôn chuẩn cho:** ứng dụng đặt chuyến bay và lưu trú: trang chủ hero + form tìm nhanh, trang tìm kiếm tách bộ lọc/kết quả, chi tiết, đặt chỗ, thanh toán, vé/hóa đơn

[liên kết](https://github.com/mojahidhasan/fullstack-nextjs-golobe-travel-agency) · `mojahidhasan/fullstack-nextjs-golobe-travel-agency` · license: MIT (LICENSE: Copyright 2024 Mojahid Hasan) · ★ 96 (2026-12-18) · đọc mã tại `560c93c5`

**Vì sao hay:**

- app/(pages)/hotels/search/[hotelSearchParams]/layout.js nhận hai slot hotelFilter và hotelResult (parallel routes @hotelFilter, @hotelResult) và xếp ngang ở lg; @hotelResult có loading.js riêng hiển thị skeleton trong khi bộ lọc vẫn tương tác.
- app/page.js dựng hero 600px ảnh phủ kín với tiêu đề lớn, form tìm nhanh đè lên mép hero bằng -translate-y, rồi các khối FlightDestinations, PopularHotelDestinations, Reviews; Next/Image dùng sizes và loading eager cho ảnh hero.
- tailwind.config.js ánh xạ màu ngữ nghĩa qua biến CSS hsl (primary, secondary, tertiary, disabled, destructive, muted, accent...), thêm font tradeGothic/monserrat và breakpoint xsm/2xsm.
- README liệt kê Next 14, MongoDB, NextAuth v5, Stripe, Mailjet, Redux; thư mục app có route my\_bookings song song @flights/@stays, route api cron (cleanup\_db, revalidate), webhook Stripe và test Vitest.

**Học được:**

- Dùng parallel routes để bộ lọc không bị dựng lại khi kết quả đang tải.
- Form tìm kiếm nổi đè mép hero làm điểm nhấn chuyển đổi.
- Biến CSS hsl + ánh xạ màu ngữ nghĩa trong Tailwind để đổi giao diện sáng/tối.
- Tách luồng đặt chỗ thành các bước route: book, payment, ticket/invoice.

**Cách áp dụng:** Đọc app/(pages)/hotels/search/[hotelSearchParams]/layout.js, app/page.js và tailwind.config.js rồi theo vào components/pages. Dùng cho site lưu trú có tìm kiếm và đặt phòng; thay dữ liệu mẫu bằng nguồn thật.

**Tránh/giới hạn:** README ghi giao diện lấy từ một thiết kế Figma community (Golobe Travel Agency) nên không sao chép thiết kế, tên Golobe hay logo; ảnh hero lấy từ Unsplash qua URL ngoài. Cần MongoDB, Stripe, Mailjet nên chạy cục bộ nặng; dữ liệu chuyến bay/khách sạn do script sinh ra, không phải dữ liệu thật.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `README.md`, `tailwind.config.js`, `app/page.js`, `app/(pages)/hotels/search/[hotelSearchParams]/layout.js`, `app/(pages)/hotels/search/[hotelSearchParams]/@hotelResult/loading.js`.

Nguồn ghim: [README.md](<https://github.com/mojahidhasan/fullstack-nextjs-golobe-travel-agency/blob/560c93c525dc049247a0fe50fdbd058d9b8a61bb/README.md>), [tailwind.config.js](<https://github.com/mojahidhasan/fullstack-nextjs-golobe-travel-agency/blob/560c93c525dc049247a0fe50fdbd058d9b8a61bb/tailwind.config.js>), [app/page.js](<https://github.com/mojahidhasan/fullstack-nextjs-golobe-travel-agency/blob/560c93c525dc049247a0fe50fdbd058d9b8a61bb/app/page.js>), [app/(pages)/hotels/search/\\[hotelSearchParams\\]/layout.js](<https://github.com/mojahidhasan/fullstack-nextjs-golobe-travel-agency/blob/560c93c525dc049247a0fe50fdbd058d9b8a61bb/app/(pages)/hotels/search/[hotelSearchParams]/layout.js>), [app/(pages)/hotels/search/\\[hotelSearchParams\\]/@hotelResult/loading.js](<https://github.com/mojahidhasan/fullstack-nextjs-golobe-travel-agency/blob/560c93c525dc049247a0fe50fdbd058d9b8a61bb/app/(pages)/hotels/search/[hotelSearchParams]/@hotelResult/loading.js>).

## Stay Booker Pro: web đặt khách sạn React + Tailwind với skeleton và kiểm thử Cypress (6/10)

**Là khuôn chuẩn cho:** frontend đặt khách sạn: trang chủ hero + địa điểm phổ biến, danh sách có bộ lọc dọc, chi tiết khách sạn kèm đánh giá, thanh toán, hồ sơ người dùng

[liên kết](https://github.com/lakshman-chaudhary/stay-booker-hotel-booking-react-frontend) · `lakshman-chaudhary/stay-booker-hotel-booking-react-frontend` · license: MIT (LICENSE: Copyright 2024 Lakshman Chaudhary) · ★ 78 (2026-12-18) · đọc mã tại `a6c0f97b`

**Vì sao hay:**

- README nêu rõ: Tailwind thuần cho responsive, MirageJS giả lập API, skeleton loading và Cypress cho end-to-end; thư mục cypress/e2e có HomepageTest và HotelDetailsTest, workflow GitHub chạy tests.
- components/hotel-view-card/HotelViewCard.jsx có JSDoc mô tả props (id, image, title, subtitle, benefits, price, ratings), thẻ flex-col md:flex-row, ảnh có accessibleText làm alt, data-testid cho test, nút đặt dẫn tới /hotel/:code.
- Mỗi thành phần có biến thể skeleton riêng (hotel-view-card-skeleton, vertical-filters-skeleton, hotel-details-view-card-skeleton, image-card-skeleton).
- src/index.scss nhập Tailwind rồi gộp SCSS của date-range-picker, input, navbar; cây routes tổ chức theo trang (home, listings, hotel-details, checkout, user-profile) với components con đặt cạnh trang.

**Học được:**

- Làm skeleton cho từng thẻ và bộ lọc để trang không giật khi tải.
- Gắn data-testid và viết test Cypress cho luồng chính (trang chủ, chi tiết).
- Đặt component con cạnh route dùng chúng, giữ components chung riêng.

**Cách áp dụng:** Đọc README.md, src/components/hotel-view-card/HotelViewCard.jsx và src/index.scss, rồi mở cypress/e2e. Dùng làm khung frontend đặt phòng của khách sạn hoặc homestay.

**Tránh/giới hạn:** Giao diện khá cơ bản, dữ liệu giả từ MirageJS (src/mirage/data) chưa phải backend thật; tên Stay Booker Pro và ảnh khách sạn mẫu không sao chép. Create React App cũ, nên chuyển sang Vite hoặc Next khi dùng mới.

Điểm: nổi tiếng 0/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `README.md`, `src/components/hotel-view-card/HotelViewCard.jsx`, `src/index.scss`.

Nguồn ghim: [README.md](<https://github.com/lakshman-chaudhary/stay-booker-hotel-booking-react-frontend/blob/a6c0f97b2dbd46a1ef1ef9100b4347203227e851/README.md>), [src/components/hotel-view-card/HotelViewCard.jsx](<https://github.com/lakshman-chaudhary/stay-booker-hotel-booking-react-frontend/blob/a6c0f97b2dbd46a1ef1ef9100b4347203227e851/src/components/hotel-view-card/HotelViewCard.jsx>), [src/index.scss](<https://github.com/lakshman-chaudhary/stay-booker-hotel-booking-react-frontend/blob/a6c0f97b2dbd46a1ef1ef9100b4347203227e851/src/index.scss>).

## Tourly: landing công ty du lịch tĩnh với form tìm tour, thẻ điểm đến và gói tour (5/10)

**Là khuôn chuẩn cho:** landing đại lý du lịch một trang: hero, thanh tìm tour (điểm đến, số người, ngày đến/đi), điểm đến nổi bật, gói tour, thư viện ảnh, CTA liên hệ

[liên kết](https://github.com/codewithsadee/tourly) · `codewithsadee/tourly` · license: Không có LICENSE (mọi quyền được giữ) · ★ 294 (2026-12-18) · đọc mã tại `8b86a373`

**Vì sao hay:**

- index.html có các section hero, tour-search, popular, package, gallery, cta; form .tour-search-form có label, input điểm đến, số người, hai input type=date, nút "Inquire now"; nút dùng aria-label.
- style-guide.md và style.css định nghĩa cỡ chữ lưu động bằng calc (--fs-1: calc(20px + 3.5vw), --fs-2: calc(18px + 1.6vw)), bảng màu xanh navy, hai font Poppins và Montserrat.
- Thẻ điểm đến .popular-card cao 430px, bo --radius-25, ảnh object-fit: cover phủ kín và nội dung đè bằng position absolute; thẻ gói tour .package-card có banner 250px, giá, đánh giá sao.
- Ô nhập form bo tròn 50px nền trắng trên băng xanh đậm; script.js xử lý mở/đóng menu và trạng thái header khi cuộn.

**Học được:**

- Đặt thanh tìm kiếm ngay dưới hero để chuyển đổi nhanh, dùng input date gốc của trình duyệt.
- Cỡ chữ lưu động bằng calc() với vw cho tiêu đề, bớt media query.
- Thẻ điểm đến ảnh phủ kín + nội dung đè là mẫu hiển thị điểm đến gọn.

**Cách áp dụng:** Đọc style-guide.md, index.html (khối tour-search, popular) và style.css (.tour-search-form, .popular-card, .package-card). Dùng cho landing đại lý tour nhỏ; thêm xử lý form thật.

**Tránh/giới hạn:** Repo không có LICENSE nên chỉ tham khảo bố cục, không sao chép mã, nội dung hay ảnh. Form chỉ là HTML (action rỗng), chưa có xác thực hay gửi dữ liệu; đường dẫn ảnh gắn cứng; chưa có trạng thái lỗi hay đa ngôn ngữ.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `index.html`, `style-guide.md`, `assets/css/style.css`, `assets/js/script.js`.

Nguồn ghim: [index.html](<https://github.com/codewithsadee/tourly/blob/8b86a3737ef1a6bade31c395695721363a03c99b/index.html>), [style-guide.md](<https://github.com/codewithsadee/tourly/blob/8b86a3737ef1a6bade31c395695721363a03c99b/style-guide.md>), [assets/css/style.css](<https://github.com/codewithsadee/tourly/blob/8b86a3737ef1a6bade31c395695721363a03c99b/assets/css/style.css>), [assets/js/script.js](<https://github.com/codewithsadee/tourly/blob/8b86a3737ef1a6bade31c395695721363a03c99b/assets/js/script.js>).
