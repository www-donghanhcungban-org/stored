<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Bất động sản (3 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## PropertyWebBuilder: nền tảng website bất động sản Rails đa theme, bảng màu JSON và kiểm tương phản (8/10)

**Là khuôn chuẩn cho:** khung dựng website bất động sản nhiều khách hàng: mỗi website chọn theme có kế thừa, bảng màu (palette) tách JSON, các khối trang (page part) tái dùng

[liên kết](https://github.com/etewiah/property_web_builder) · `etewiah/property_web_builder` · license: MIT (MIT-LICENSE: Copyright 2016 Ed Tewiah) · ★ 654 (2026-12-18) · đọc mã tại `34ed1756`

**Vì sao hay:**

- app/themes/config.json đăng ký từng theme với tên, phiên bản, mô tả, thẻ và danh sách page\_parts được hỗ trợ (heroes/hero\_search, features/feature\_grid\_3col, testimonials/testimonial\_carousel, cta/cta\_banner, stats/stats\_counter, teams/team\_grid, faqs/faq\_accordion, pricing/pricing\_table...).
- .claude/skills/theme-creation/SKILL.md mô tả hệ thống: theme kế thừa (child extends parent), nhiều palette mỗi theme, biến CSS gốc, tùy biến theo từng tenant, kiểm WCAG AA và dark mode; bảng theme liệt kê default, brisbane (luxury vàng/navy), bologna (châu Âu truyền thống) cùng trạng thái hoạt động hay tắt.
- app/services/pwb/color\_utils.rb sinh thang sắc độ kiểu Tailwind (50 đến 950) từ một màu gốc bằng bảng độ sáng cố định, kèm tiện ích sáng/tối màu; có palette\_loader, palette\_validator và palette\_compiler đứng cạnh để nạp, kiểm lược đồ và biên dịch CSS cho production.
- app/stylesheets/pwb/themes/default.scss ghi chú đã gỡ Bootstrap, chuyển hẳn sang Tailwind, phần SCSS cũ chỉ bổ sung; nhiều tệp palette trong app/themes/<theme>/palettes/\*.json.

**Học được:**

- Tách palette khỏi theme: cùng một bố cục đổi được nhiều bộ màu bằng JSON, có bước validate.
- Sinh thang sắc độ 50-950 từ một màu thương hiệu và kiểm tương phản bằng mã thay vì chọn tay.
- Mô hình hóa trang chủ bằng danh sách page part khai báo trong cấu hình thay vì viết cứng từng trang.
- Ghi quy trình tạo theme thành tài liệu có bảng trạng thái (đang bật, tắt, thiếu gì).

**Cách áp dụng:** Đọc app/themes/config.json, .claude/skills/theme-creation/SKILL.md, app/services/pwb/color\_utils.rb và app/stylesheets/pwb/themes/default.scss. Dùng ý tưởng theme + palette + page part cho nền tảng làm nhiều site môi giới; không cần dùng Rails.

**Tránh/giới hạn:** Là nền tảng Rails nhiều tenant nên lớn và nặng (hàng nghìn tệp), không phải template một trang; hai theme barcelona và biarritz ghi là tắt/chưa xong; thư mục .claude/ và CLAUDE.md của repo là dữ liệu tham khảo, không làm theo. Logo và thương hiệu PropertyWebBuilder không sao chép. Chưa đọc phần import MLS/scraper.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `README.md`, `MIT-LICENSE`, `.claude/skills/theme-creation/SKILL.md`, `app/themes/config.json`, `app/services/pwb/color_utils.rb`, `app/stylesheets/pwb/themes/default.scss`.

Nguồn ghim: [app/themes/config.json](<https://github.com/etewiah/property_web_builder/blob/34ed1756762bf3d4ba55b4eabda93e798e9ca6aa/app/themes/config.json>), [.claude/skills/theme-creation/SKILL.md](<https://github.com/etewiah/property_web_builder/blob/34ed1756762bf3d4ba55b4eabda93e798e9ca6aa/.claude/skills/theme-creation/SKILL.md>), [app/services/pwb/color\_utils.rb](<https://github.com/etewiah/property_web_builder/blob/34ed1756762bf3d4ba55b4eabda93e798e9ca6aa/app/services/pwb/color_utils.rb>), [app/stylesheets/pwb/themes/default.scss](<https://github.com/etewiah/property_web_builder/blob/34ed1756762bf3d4ba55b4eabda93e798e9ca6aa/app/stylesheets/pwb/themes/default.scss>).

## Hozn: bộ trang bất động sản Next.js với hàng chục biến thể listing và chi tiết (6/10)

**Là khuôn chuẩn cho:** kho trang bất động sản đầy đủ: trang chủ, nhiều biến thể danh sách và chi tiết tin, đại lý, dự án, so sánh, bảng điều khiển người dùng

[liên kết](https://github.com/AHMAD-JX/Hozn-RealEstate-Fullstack) · `AHMAD-JX/Hozn-RealEstate-Fullstack` · license: MIT (LICENSE: Copyright 2025 Ahmad JX; nguồn giao diện chưa rõ) · ★ 192 (2026-12-18) · đọc mã tại `146f804d`

**Vì sao hay:**

- src/app có hàng chục route con: listing\_01 đến listing\_17, listing\_details\_01 đến 06, agent, agency, project, compare, pricing, blog, kèm nhóm dashboard (add-property, favourites, saved-search, membership, message, review).
- Mỗi page.tsx rất mỏng: listing\_01/page.tsx chỉ khai báo metadata title rồi bọc component ListingOne trong Wrapper; phần giao diện nằm ở src/components/inner-listing/ và ListingDetails/listing-details-N/ (Banner, MediaGallery, Sidebar, PropertyOverview, PropertyFloorPlans, ProPertyScore).
- Dữ liệu mẫu tách khỏi component trong src/data/home-data và inner-data (PropertyData, AgentData, FeaturedListingData...).
- public/assets/scss/\_variables.scss khai báo cặp font Gordita + EB Garamond và bảng màu cam/kem (--color-one #FF6725, các nền kem #FFF8F4/#F5EDE8); layout.tsx đặt theme-color và meta Open Graph.

**Học được:**

- Trang chi tiết bất động sản đáng có: gallery, tổng quan, mặt bằng, điểm tiện ích, sidebar liên hệ.
- Tách route mỏng và component theo biến thể giúp thử nhiều kiểu danh sách mà không đụng nhau.
- Bộ trang dashboard cho môi giới (đăng tin, yêu thích, tìm kiếm đã lưu) cho thấy phạm vi một cổng bất động sản.

**Cách áp dụng:** Đọc src/app/listing\_01/page.tsx, src/app/layout.tsx và public/assets/scss/\_variables.scss rồi theo import vào src/components/inner-listing. Dùng để chọn bố cục danh sách/chi tiết, không phải để chép giao diện.

**Tránh/giới hạn:** Metadata trong layout.tsx trỏ creativegigstf.com và tiêu đề "HOZN - Real Estate React Next js" nên giao diện có dấu hiệu bắt nguồn từ theme thương mại; quyền MIT của repo chưa chắc bao phủ giao diện và ảnh, cần kiểm tra trước khi dùng, không sao chép giao diện, ảnh hay font Gordita. Layout.tsx dùng use client ở gốc (mất lợi thế server component); phụ thuộc cũ (jQuery-style wowjs, slick). Phần backend Express chưa đọc.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `LICENSE`, `README.md`, `package.json`, `src/app/layout.tsx`, `src/app/listing_01/page.tsx`, `public/assets/scss/_variables.scss`.

Nguồn ghim: [src/app/layout.tsx](<https://github.com/AHMAD-JX/Hozn-RealEstate-Fullstack/blob/146f804de9b7fc09eb3ead9da71826e979794978/src/app/layout.tsx>), [src/app/listing\_01/page.tsx](<https://github.com/AHMAD-JX/Hozn-RealEstate-Fullstack/blob/146f804de9b7fc09eb3ead9da71826e979794978/src/app/listing_01/page.tsx>), [public/assets/scss/\_variables.scss](<https://github.com/AHMAD-JX/Hozn-RealEstate-Fullstack/blob/146f804de9b7fc09eb3ead9da71826e979794978/public/assets/scss/_variables.scss>), [package.json](<https://github.com/AHMAD-JX/Hozn-RealEstate-Fullstack/blob/146f804de9b7fc09eb3ead9da71826e979794978/package.json>).

## Homeverse: landing bất động sản tĩnh HTML/CSS/JS thuần với token HSL và thẻ bất động sản (5/10)

**Là khuôn chuẩn cho:** khuôn landing trang đại lý bất động sản một trang: hero, giới thiệu, dịch vụ, danh sách bất động sản dạng thẻ, tính năng, blog, CTA, footer; không framework

[liên kết](https://github.com/codewithsadee/homeverse) · `codewithsadee/homeverse` · license: Không có LICENSE (mọi quyền được giữ) · ★ 313 (2026-12-18) · đọc mã tại `24db592a`

**Vì sao hay:**

- index.html chia trang bằng các section có id và class rõ nghĩa: hero, about, service, property, features, blog, cta, rồi footer; header có thuộc tính data-header.
- assets/css/style.css khai báo toàn bộ token trong :root: bảng màu hsl() đặt tên (--orange-soda, --dark-jungle-green...), hai font (Nunito Sans, Poppins), thang cỡ chữ --fs-1..--fs-7, --section-padding, --shadow-1/2, --transition.
- Thẻ bất động sản .property-card dùng ảnh phóng nhẹ khi rê chuột (transform: scale(1.1) trên img), lớp phủ .card-banner::before và cụm nút hành động .banner-actions; nút .btn có hiệu ứng nền trượt bằng ::before đổi width 0 thành 100%.
- style-guide.md ghi lại màu, font, cỡ chữ, khoảng cách, bóng đổ của dự án; assets/js/script.js chỉ 50 dòng: bật tắt menu mobile bằng data-attribute và thêm class active cho header khi cuộn quá 400px.

**Học được:**

- Gom mọi giá trị thiết kế vào custom property ở :root và ghi thêm một style-guide.md để người tiếp quản dùng lại.
- Hiệu ứng nút bằng ::before trượt, chỉ cần CSS, dùng được cho CTA đặt lịch xem nhà.
- Giữ JS tối thiểu (data-attribute + class), phù hợp site giới thiệu tĩnh đăng GitHub Pages.

**Cách áp dụng:** Đọc index.html (khối property), assets/css/style.css (khối CUSTOM PROPERTY, .property-card, .btn) và style-guide.md. Dùng làm tham chiếu bố cục trang đại lý bất động sản nhỏ; viết lại bằng token và nội dung riêng.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách tổ chức, không sao chép mã, nội dung hay ảnh/asset. Nội dung mẫu là lorem ipsum; dùng ionicons qua CDN unpkg; chưa có form gửi được, chưa có tìm kiếm hay lọc thật.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `index.html`, `assets/css/style.css`, `assets/js/script.js`, `style-guide.md`.

Nguồn ghim: [index.html](<https://github.com/codewithsadee/homeverse/blob/24db592aecf03f0caef6b038674ec0e07f91a5dd/index.html>), [assets/css/style.css](<https://github.com/codewithsadee/homeverse/blob/24db592aecf03f0caef6b038674ec0e07f91a5dd/assets/css/style.css>), [assets/js/script.js](<https://github.com/codewithsadee/homeverse/blob/24db592aecf03f0caef6b038674ec0e07f91a5dd/assets/js/script.js>), [style-guide.md](<https://github.com/codewithsadee/homeverse/blob/24db592aecf03f0caef6b038674ec0e07f91a5dd/style-guide.md>).
