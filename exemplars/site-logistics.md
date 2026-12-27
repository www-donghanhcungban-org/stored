<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Vận tải, logistics, ô tô (2 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## carhive: web thuê xe Next.js App Router với bảng tìm kiếm, băng chuyền logo hãng, bộ lọc trên URL, bản đồ Leaflet và thanh toán Stripe (8/10)

**Là khuôn chuẩn cho:** khuôn trang thuê xe: trang chủ có thanh tìm kiếm + logo hãng, danh mục theo loại xe và điểm đến, trang danh sách có bộ lọc đồng bộ URL cùng bản đồ, trang đặt xe có Stripe

[liên kết](https://github.com/eduamdev/carhive) · `eduamdev/carhive` · license: MIT (LICENSE.md, Copyright 2023 eduamdev) · ★ 198 (2026-12-18) · đọc mã tại `3864e53e`

**Vì sao hay:**

- app/(app)/(home)/page.tsx ghép Hero, BrowseCarTypes, PopularDestinations, Features, Testimonials, CallToAction; thanh header dính dùng bg trắng 80% với backdrop-blur-[5px] và backdrop-saturate-[1.8], viền dưới bằng inset shadow.
- hero.tsx bọc SearchPanel trong Suspense có skeleton riêng; logo-slider.tsx là băng chuyền logo vô tận nhân bản theo hằng số CLONE\_SETS\_COUNT, hai đầu mờ dần bằng pseudo-element gradient.
- app/(app)/cars/page.tsx nạp bản đồ bằng dynamic(..., { ssr: false }) kèm MapSkeleton; filters/lib/filters.ts đọc và ghi bộ lọc (giá, số chỗ, kiểu xe, nhiên liệu, hộp số) lên URLSearchParams để lọc chia sẻ được bằng liên kết.
- car-card.tsx là thẻ article gọn (ảnh aspect-video, tên, điểm đánh giá, biểu tượng động cơ/hộp số, giá); dữ liệu xe, điểm đến, lời chứng thực nằm riêng ở thư mục data/ và truy vấn ở db/queries, tách khỏi giao diện.

**Học được:**

- Lưu trạng thái bộ lọc trên URL để kết quả tìm xe chia sẻ và quay lại được.
- Mỗi vùng chậm (bảng tìm kiếm, bản đồ, danh sách) có skeleton riêng thay vì một spinner chung.
- Băng chuyền logo hãng làm sự tin cậy cho trang thuê xe mà không cần ảnh lớn.

**Cách áp dụng:** Đọc app/(app)/(home)/page.tsx, hero.tsx, app/(app)/cars/page.tsx và filters/lib/filters.ts. Dùng cho thuê xe, đặt xe, đại lý ô tô hay dịch vụ đặt chỗ có bản đồ.

**Tránh/giới hạn:** Logo hãng xe trong components car-logos là nhãn hiệu của các hãng, không sao chép logo hay ảnh xe/điểm đến trong public/assets. README ghi dự án đang dở dang, dùng làm demo học; cần tài khoản Vercel Postgres, Clerk, Cloudinary, Stripe nên chưa đọc phần thanh toán.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `README.md`, `LICENSE.md`, `app/(app)/(home)/page.tsx`, `app/(app)/(home)/components/hero.tsx`, `app/(app)/(home)/components/logo-slider.tsx`, `app/(app)/cars/page.tsx`, `app/(app)/cars/components/car-card.tsx`, `app/(app)/cars/components/filters/lib/filters.ts`.

Nguồn ghim: [README.md](<https://github.com/eduamdev/carhive/blob/3864e53ef1ab9068fd0230e54ccedccbeff1a6e4/README.md>), [app/(app)/(home)/page.tsx](<https://github.com/eduamdev/carhive/blob/3864e53ef1ab9068fd0230e54ccedccbeff1a6e4/app/(app)/(home)/page.tsx>), [app/(app)/(home)/components/hero.tsx](<https://github.com/eduamdev/carhive/blob/3864e53ef1ab9068fd0230e54ccedccbeff1a6e4/app/(app)/(home)/components/hero.tsx>), [app/(app)/(home)/components/logo-slider.tsx](<https://github.com/eduamdev/carhive/blob/3864e53ef1ab9068fd0230e54ccedccbeff1a6e4/app/(app)/(home)/components/logo-slider.tsx>), [app/(app)/cars/page.tsx](<https://github.com/eduamdev/carhive/blob/3864e53ef1ab9068fd0230e54ccedccbeff1a6e4/app/(app)/cars/page.tsx>), [app/(app)/cars/components/car-card.tsx](<https://github.com/eduamdev/carhive/blob/3864e53ef1ab9068fd0230e54ccedccbeff1a6e4/app/(app)/cars/components/car-card.tsx>), [app/(app)/cars/components/filters/lib/filters.ts](<https://github.com/eduamdev/carhive/blob/3864e53ef1ab9068fd0230e54ccedccbeff1a6e4/app/(app)/cars/components/filters/lib/filters.ts>).

## ridex: landing thuê/nhượng hợp đồng xe thuần HTML/CSS với token màu HSL, form tìm xe ở hero và thẻ xe nổi bật (6/10)

**Là khuôn chuẩn cho:** khuôn landing xe hơi: header dính đổi nền khi cuộn, hero có form tìm xe ba trường, danh sách xe nổi bật dạng thẻ, khối ba bước, blog; có style-guide ghi token

[liên kết](https://github.com/codewithsadee/ridex) · `codewithsadee/ridex` · license: Không có LICENSE (mọi quyền được giữ) · ★ 202 (2026-12-18) · đọc mã tại `473d9444`

**Vì sao hay:**

- assets/css/style.css mở đầu bằng khối CUSTOM PROPERTY: hơn 20 màu đặt tên theo màu thật bằng hsl(), thang cỡ chữ --fs-1..--fs-7 từ 2.125rem đến 0.625rem, hai họ phông Nunito/Open Sans và --transition: 0.5s ease.
- style-guide.md ghi lại đúng bộ màu, phông, thang chữ và link import, nên người khác có thể dựng tiếp mà không đọc CSS.
- index.html có các section hero, featured-car, get-start, blog và footer; hero.hero-form gồm ba ô (xe/hãng, trả hàng tháng tối đa, năm sản xuất) và nút Search; thẻ .featured-car-card có ảnh, năm, danh sách 4 thông số bằng ion-icon và giá.
- assets/js/script.js chỉ 35 dòng: bật/tắt navbar kèm overlay và thêm lớp active cho header khi scrollY >= 10.

**Học được:**

- Đặt token màu, thang cỡ chữ và tốc độ chuyển động thành biến :root và ghi thêm vào một style-guide.
- Form tìm xe ngay trong hero là hành động chính của trang.
- Thẻ xe với bốn thông số có icon (số người, loại nhiên liệu, mức tiêu hao, hộp số) và giá nổi bật.

**Cách áp dụng:** Đọc assets/css/style.css, style-guide.md và index.html. Dùng bố cục hero + form + thẻ xe cho đại lý ô tô, cho thuê xe hoặc vận tải; đổi màu, phông và dữ liệu.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách tổ chức token, không sao chép mã, nội dung hay asset. Ảnh xe/logo/hình trong assets và readme-images thuộc tác giả; mẫu là bản dựng theo thiết kế sẵn, form chưa gắn xử lý.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `style-guide.md`, `index.html`, `assets/css/style.css`, `assets/js/script.js`.

Nguồn ghim: [README.md](<https://github.com/codewithsadee/ridex/blob/473d9444c36dd45066d737a2eb14252713f6a38b/README.md>), [style-guide.md](<https://github.com/codewithsadee/ridex/blob/473d9444c36dd45066d737a2eb14252713f6a38b/style-guide.md>), [index.html](<https://github.com/codewithsadee/ridex/blob/473d9444c36dd45066d737a2eb14252713f6a38b/index.html>), [assets/css/style.css](<https://github.com/codewithsadee/ridex/blob/473d9444c36dd45066d737a2eb14252713f6a38b/assets/css/style.css>), [assets/js/script.js](<https://github.com/codewithsadee/ridex/blob/473d9444c36dd45066d737a2eb14252713f6a38b/assets/js/script.js>).
