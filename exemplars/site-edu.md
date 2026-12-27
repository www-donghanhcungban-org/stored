<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Giáo dục, trường học, khoá học (4 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Educenter: theme Hugo cho trường học và khoá học, mỗi loại nội dung một layout riêng (8/10)

**Là khuôn chuẩn cho:** khuôn website trường/trung tâm đào tạo dựng bằng Hugo: slider đầu trang, khối tính năng, khoá học, giáo viên, sự kiện, thông báo, học bổng, nghiên cứu

[liên kết](https://github.com/themefisher/educenter-hugo) · `themefisher/educenter-hugo` · license: MIT · ★ 235 (2026-12-18) · đọc mã tại `c88000a0`

**Vì sao hay:**

- layouts/ có cặp list/single riêng cho course, event, notice, research, scholarship, teacher; partials/ có course-card, event-card, notice-card, teacher-card, scholarship-card, research-card dùng lại ở trang chủ và trang danh sách.
- layouts/index.html dựng trang chủ từ site.Data (hero slider, banner\_feature, about...), mỗi khối có cờ enable nên bật tắt section không cần sửa template.
- assets/scss/\_variables.scss chốt token màu và font (primary #ffbc3b, secondary #1a1a37, Poppins/Montserrat) tách khỏi các file templates/ theo trang.
- .sitepins/schema/\*.json mô tả trường front matter của course, teacher, event, notice, scholarship: có sẵn lược đồ nội dung cho CMS; theme.toml ghi license MIT và demo.

**Học được:**

- Mỗi loại nội dung của trường (khoá học, giáo viên, thông báo, học bổng) có layout và card riêng, cùng một khung trang.
- Cho khối trang chủ bật tắt bằng cờ enable trong dữ liệu để nhà trường tự cấu hình.
- Tách token màu/font vào một file biến SCSS.
- Mô tả lược đồ front matter theo loại nội dung để biên tập viên không sửa sai.

**Cách áp dụng:** Đọc layouts/index.html, layouts/partials/course-card.html, assets/scss/\_variables.scss và .sitepins/schema/course.json. Dùng bộ loại nội dung (course/teacher/event/notice/scholarship) cho website trường, trung tâm đào tạo hoặc đại học nhỏ.

**Tránh/giới hạn:** Theo LICENSE MIT được dùng lại mã; không sao chép tên thương hiệu Educenter/Themefisher, ảnh demo, nội dung mẫu và dòng bản quyền của tác giả. Giao diện dùng lưới kiểu Bootstrap và font icon themify (assets/scss/\_variables.scss) nên cần đối chiếu độ mới trước khi dùng.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `theme.toml`, `layouts/index.html`, `layouts/partials/course-card.html`, `assets/scss/_variables.scss`, `.sitepins/schema/course.json`.

Nguồn ghim: [LICENSE](<https://github.com/themefisher/educenter-hugo/blob/c88000a032f5acce45ddb8c57042a97d283263aa/LICENSE>), [theme.toml](<https://github.com/themefisher/educenter-hugo/blob/c88000a032f5acce45ddb8c57042a97d283263aa/theme.toml>), [layouts/index.html](<https://github.com/themefisher/educenter-hugo/blob/c88000a032f5acce45ddb8c57042a97d283263aa/layouts/index.html>), [layouts/partials/course-card.html](<https://github.com/themefisher/educenter-hugo/blob/c88000a032f5acce45ddb8c57042a97d283263aa/layouts/partials/course-card.html>), [assets/scss/\_variables.scss](<https://github.com/themefisher/educenter-hugo/blob/c88000a032f5acce45ddb8c57042a97d283263aa/assets/scss/_variables.scss>), [.sitepins/schema/course.json](<https://github.com/themefisher/educenter-hugo/blob/c88000a032f5acce45ddb8c57042a97d283263aa/.sitepins/schema/course.json>).

## Jekyll course website template: trang môn học với lịch học tự sinh từ bài giảng và bài tập (8/10)

**Là khuôn chuẩn cho:** khuôn trang môn học/lớp học trên GitHub Pages: thông báo, bài giảng, bài tập, lịch học tự ghép, danh sách giảng viên và trợ giảng

[liên kết](https://github.com/kazemnejad/jekyll-course-website-template) · `kazemnejad/jekyll-course-website-template` · license: MIT · ★ 164 (2026-12-18) · đọc mã tại `7a8d270c`

**Vì sao hay:**

- \_layouts/schedule.html gộp site.events, site.lectures, site.assignments và hạn nộp bài rồi sort theo date để sinh bảng lịch học tự động.
- \_includes/schedule\_row\_lecture.html (cùng schedule\_row\_assignment/due/exam/raw\_event) render mỗi loại sự kiện một hàng, cột có data-label cho màn hình nhỏ.
- \_data/people.yml khai báo instructors và teaching\_assistants (tên, ảnh, trang web); \_config.yml chỉ có tên môn, học kỳ, trường, địa chỉ nên đổi sang môn khác rất nhanh.
- README liệt kê tính năng: trang riêng cho bài tập/bài giảng/lịch, cập nhật tự sinh khi thêm bài, nhẹ, chạy trên GitHub Pages.

**Học được:**

- Mỗi loại nội dung môn học là một collection, trang tổng hợp (lịch) ghép chúng bằng Liquid thay vì viết tay.
- Dữ liệu người (giảng viên, trợ giảng) tách khỏi layout.
- Bảng responsive: mỗi ô có nhãn riêng cho mobile.

**Cách áp dụng:** Đọc \_layouts/schedule.html, \_includes/schedule\_row\_lecture.html, \_data/people.yml và \_config.yml. Dùng ý tưởng collection + lịch tự sinh cho trang môn học, lớp đào tạo hoặc khoá workshop.

**Tránh/giới hạn:** Theo LICENSE MIT được dùng lại mã; không sao chép nội dung mẫu (chủ đề Hogwarts), ảnh nhân vật và tên tác giả. Giao diện đơn giản, đã cũ so với chuẩn hiện nay, nên chỉ học cấu trúc dữ liệu.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `README.md`, `_layouts/schedule.html`, `_includes/schedule_row_lecture.html`, `_data/people.yml`, `_config.yml`.

Nguồn ghim: [README.md](<https://github.com/kazemnejad/jekyll-course-website-template/blob/7a8d270c4eb46503a0246509e3d1b0ba31f84352/README.md>), [\_layouts/schedule.html](<https://github.com/kazemnejad/jekyll-course-website-template/blob/7a8d270c4eb46503a0246509e3d1b0ba31f84352/_layouts/schedule.html>), [\_includes/schedule\_row\_lecture.html](<https://github.com/kazemnejad/jekyll-course-website-template/blob/7a8d270c4eb46503a0246509e3d1b0ba31f84352/_includes/schedule_row_lecture.html>), [\_data/people.yml](<https://github.com/kazemnejad/jekyll-course-website-template/blob/7a8d270c4eb46503a0246509e3d1b0ba31f84352/_data/people.yml>), [\_config.yml](<https://github.com/kazemnejad/jekyll-course-website-template/blob/7a8d270c4eb46503a0246509e3d1b0ba31f84352/_config.yml>).

## Coursespace: landing page khoá học online bằng Next.js và Material UI (6/10)

**Là khuôn chuẩn cho:** khuôn landing khoá học trực tuyến: hero có số liệu (học viên, khoá học, mentor), danh sách khoá phổ biến, mentor, đánh giá, đăng ký nhận tin

[liên kết](https://github.com/hiriski/coursespace-landing-page) · `hiriski/coursespace-landing-page` · license: Không có LICENSE (README ghi là free template nhưng không có file điều khoản) · ★ 240 (2026-12-18) · đọc mã tại `a80b98e4`

**Vì sao hay:**

- src/components/home/ tách mỗi section thành file riêng (hero, feature, popular-courses, mentors, testimonial, newsletter), dữ liệu để cạnh trong \*.data.ts.
- src/components/home/hero.tsx khai báo mảng số liệu (Students, Quality Course, Experience Mentors) và component ExpItem, hero thành khối số liệu gọn dùng sx prop.
- course-card-item.tsx: thẻ khoá học bo góc, ảnh bo riêng, hover nâng bóng và đổi màu nút tròn qua iconButtonClasses; kiểu Course (cover, rating, ratingCount, price, category) ở src/interfaces/course.ts.
- src/config/theme/ có palette-light, palette-dark, typography, shadows riêng cho từng phần của theme MUI.

**Học được:**

- Tách section trang chủ + file dữ liệu cạnh component để thay nội dung không đụng JSX.
- Tách theme MUI thành palette, typography, shadows riêng.
- Thẻ khoá học: ảnh, tiêu đề cắt chiều cao cố định, xếp hạng, giá, nút hành động đổi trạng thái khi hover.
- Khai kiểu dữ liệu (interfaces/) cho khoá học, mentor, testimonial.

**Cách áp dụng:** Đọc src/components/home/hero.tsx, src/components/course/course-card-item.tsx, src/config/theme/palette-light.ts và src/interfaces/course.ts. Dùng cấu trúc section + dữ liệu mẫu cho landing khoá học, trung tâm đào tạo online.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách tổ chức, không sao chép mã, nội dung hay asset. Ảnh minh hoạ, tên mentor/khoá học và screenshot trong repo là của tác giả.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `src/components/home/hero.tsx`, `src/components/course/course-card-item.tsx`, `src/config/theme/palette-light.ts`, `src/interfaces/course.ts`.

Nguồn ghim: [README.md](<https://github.com/hiriski/coursespace-landing-page/blob/a80b98e4aa3150b1f8970597abb767654f36a686/README.md>), [src/components/home/hero.tsx](<https://github.com/hiriski/coursespace-landing-page/blob/a80b98e4aa3150b1f8970597abb767654f36a686/src/components/home/hero.tsx>), [src/components/course/course-card-item.tsx](<https://github.com/hiriski/coursespace-landing-page/blob/a80b98e4aa3150b1f8970597abb767654f36a686/src/components/course/course-card-item.tsx>), [src/config/theme/palette-light.ts](<https://github.com/hiriski/coursespace-landing-page/blob/a80b98e4aa3150b1f8970597abb767654f36a686/src/config/theme/palette-light.ts>), [src/interfaces/course.ts](<https://github.com/hiriski/coursespace-landing-page/blob/a80b98e4aa3150b1f8970597abb767654f36a686/src/interfaces/course.ts>).

## StudentiUniMi: cổng sinh viên đa ngôn ngữ (IT/EN) dựng bằng Next.js và Chakra UI (5/10)

**Là khuôn chuẩn cho:** khuôn cổng thông tin sinh viên: tìm kiếm ngành học và nhóm, thẻ ngành/nhóm, danh mục dịch vụ, quy định, trang giới thiệu, hai ngôn ngữ

[liên kết](https://github.com/StudentiUniMi/website) · `StudentiUniMi/website` · license: Không có LICENSE (README có badge MIT nhưng không có file điều khoản) · ★ 61 (2026-12-18) · đọc mã tại `adc125fe`

**Vì sao hay:**

- components/ chia theo thẻ nghiệp vụ: degree-card, degree-group-card, group-card, course-card, member-card, service/card, search-bar, search-hint, empty-state, language-switcher.
- components/degree-card/index.tsx: thẻ ngành dùng Chakra useColorModeValue cho sáng/tối, motion whileHover nâng thẻ 4px, liên kết tới /degrees/[slug].
- lib/seo.config.ts đặt titleTemplate, openGraph (ảnh 1200x630), twitter card; messages/en và messages/it tách chuỗi theo trang (about, degrees, search, rules, services).
- data/services.ts mô tả dịch vụ có tên và mô tả hai ngôn ngữ, phân loại guide/redirect; lib/api/ có module riêng cho courses, degrees, groups, search.

**Học được:**

- Chuỗi giao diện tách file JSON theo trang và ngôn ngữ thay vì nhét trong component.
- Danh mục dịch vụ là dữ liệu có kiểu (category, name/description theo locale), thêm dịch vụ không sửa JSX.
- Một lớp lib/api theo tài nguyên để trang chỉ lo hiển thị.
- Cấu hình SEO tập trung một file.

**Cách áp dụng:** Đọc components/degree-card/index.tsx, lib/seo.config.ts, data/services.ts và README.md. Dùng cho cổng sinh viên, trang tra cứu ngành học hoặc hội sinh viên cần song ngữ.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách tổ chức, không sao chép mã, nội dung hay asset. README có badge nhắc MIT nhưng repo không có file LICENSE nên không coi là cấp phép. Trang cần backend API riêng, tên và logo Network Studenti UniMi thuộc tổ chức.

Điểm: nổi tiếng 1/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `components/degree-card/index.tsx`, `lib/seo.config.ts`, `data/services.ts`.

Nguồn ghim: [README.md](<https://github.com/StudentiUniMi/website/blob/adc125fe77b1f081302f975ccef4742853291abb/README.md>), [components/degree-card/index.tsx](<https://github.com/StudentiUniMi/website/blob/adc125fe77b1f081302f975ccef4742853291abb/components/degree-card/index.tsx>), [lib/seo.config.ts](<https://github.com/StudentiUniMi/website/blob/adc125fe77b1f081302f975ccef4742853291abb/lib/seo.config.ts>), [data/services.ts](<https://github.com/StudentiUniMi/website/blob/adc125fe77b1f081302f975ccef4742853291abb/data/services.ts>).
