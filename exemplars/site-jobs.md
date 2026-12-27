<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Tuyển dụng, việc làm, CV (4 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## sproogen/modern-resume-theme - CV cấu hình bằng danh sách section (9/10)

**Là khuôn chuẩn cho:** khuôn trang CV/hồ sơ nghề nghiệp theme Jekyll, trong đó toàn bộ section và bố cục từng dòng (trái/phải/trên) được khai báo bằng danh sách trong \_config.yml

[liên kết](https://github.com/sproogen/modern-resume-theme) · `sproogen/modern-resume-theme` · license: MIT · ★ 2.311 (2026-12-18) · đọc mã tại `8901c8bc`

**Vì sao hay:**

- \_layouts/default.html lặp qua site.content và chọn include theo tên layout (section-list.html hoặc section-text.html) - thêm kiểu section mới chỉ cần thêm một include.
- \_includes/section-list.html dựng mỗi mục thành hàng 2 cột Bootstrap: cột chi tiết col-sm-4 col-md-3 (tiêu đề, chức danh, ngày, link) và cột nội dung col-sm-8 col-md-9, có col-print-12 để in tràn khổ.
- Hướng mỗi hàng chọn bằng lớp layout-left, layout-right, layout-top-right... (modern-resume-theme.scss đảo flex-direction: row-reverse hoặc column) và viền border-weak (dashed 1px #CCCCCC) - một khóa YAML đổi cả bố cục.
- Hỗ trợ chế độ tối bằng lớp body.dark (\_sass/dark.scss: nền #222, chữ #e6e6e6, link #477dca) bật bằng khóa darkmode trong \_config.yml; mỗi tiêu đề có id slugify để làm neo.
- Có @media print và @media (max-width: 767px) trong modern-resume-theme.scss: căn giữa header trên di động, giảm margin khi in.

**Học được:**

- Mô hình section dữ liệu: danh sách {title, layout, content[]} + include theo tên layout, thay cho viết HTML từng mục.
- Điều khiển bố cục từng hàng bằng một từ khóa (left/right/top) ánh xạ sang lớp flex.
- Chế độ tối qua một lớp trên body, giá trị bật ở cấu hình; neo tiêu đề bằng slugify.
- Cột chi tiết hẹp + cột nội dung rộng (4/8, md 3/9) là khuôn đọc CV kiểu dòng thời gian.

**Cách áp dụng:** Đọc \_layouts/default.html, \_includes/section-list.html, rồi khối content: trong \_config.yml. Bắt chước mô hình section khai báo cho trang CV, hồ sơ năng lực, hoặc trang giới thiệu ứng viên trong dự án tĩnh.

**Tránh/giới hạn:** Phụ thuộc Bootstrap 3.3.5 và Font Awesome 5 tải từ CDN, font Roboto qua @import - không sao chép; không dùng lại ảnh, văn bản mẫu. Màu và cỡ chữ phần lớn hard-code (#477dca), chưa có token. License MIT (Copyright 2018 James Grant): giữ thông báo bản quyền.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `_layouts/default.html`, `_includes/section-list.html`, `_sass/modern-resume-theme.scss`, `_sass/dark.scss`, `_config.yml`.

Nguồn ghim: [\_layouts/default.html](<https://github.com/sproogen/modern-resume-theme/blob/8901c8bcd4713b5a1fafcf0cccb130b840a8519d/_layouts/default.html>), [\_includes/section-list.html](<https://github.com/sproogen/modern-resume-theme/blob/8901c8bcd4713b5a1fafcf0cccb130b840a8519d/_includes/section-list.html>), [\_sass/modern-resume-theme.scss](<https://github.com/sproogen/modern-resume-theme/blob/8901c8bcd4713b5a1fafcf0cccb130b840a8519d/_sass/modern-resume-theme.scss>), [\_sass/dark.scss](<https://github.com/sproogen/modern-resume-theme/blob/8901c8bcd4713b5a1fafcf0cccb130b840a8519d/_sass/dark.scss>).

## jglovier/resume-template - CV một trang, dữ liệu YAML, in được (8/10)

**Là khuôn chuẩn cho:** khuôn trang hồ sơ xin việc (CV) một trang dựng bằng Jekyll: mỗi mục kinh nghiệm/học vấn/dự án là một file dữ liệu YAML, bật tắt mục bằng cờ cấu hình, có bản in riêng

[liên kết](https://github.com/jglovier/resume-template) · `jglovier/resume-template` · license: MIT · ★ 1.981 (2026-12-18) · đọc mã tại `1884d91e`

**Vì sao hay:**

- \_layouts/resume.html dựng toàn trang từ một header rồi chuỗi <section class="content-section"> (kinh nghiệm, học vấn, dự án, kỹ năng...); mỗi mục được bọc bởi cờ resume\_section\_\* trong \_config.yml nên bật/tắt không sửa HTML.
- Nội dung tách khỏi giao diện: \_data/experience.yml, education.yml, skills.yml... lặp qua site.data.\* để sinh thẻ resume-item (tiêu đề công ty, dòng chức danh • thời gian, đoạn tóm tắt).
- Có microdata schema.org: thẻ gốc itemtype Person, itemprop name/jobTitle/image/email, mỗi việc làm là Organization, mỗi trường là CollegeOrUniversity - hữu ích cho SEO hồ sơ cá nhân.
- \_sass/\_resume.scss có khối @media print: lớp .no-print ẩn avatar/thanh icon, cỡ chữ về 12px, đường viền mục mỏng lại (section\_border\_thin) - CV in ra giấy gọn.
- \_sass/\_variables.scss chỉ 20 dòng: $container-width 980px, $body-font-size 13px; mixin section\_border (viền trên 4px dưới 2px màu #c7c7c7) tái dùng cho mọi tiêu đề mục.

**Học được:**

- CV web = header (tên, chức danh, tóm tắt, nút liên hệ) + các section lặp cùng một khuôn thẻ item; mọi nội dung nằm ở file dữ liệu.
- Dùng cờ cấu hình boolean để bật/tắt từng section thay vì xóa mã.
- Gắn schema.org Person/Organization bằng microdata ngay trong khuôn.
- Thiết kế bản in cùng lúc: lớp no-print/print-only và viền mỏng hơn khi in.
- Nút liên hệ có ba trạng thái (đang tìm việc, không tìm, ẩn) điều khiển từ một khóa cấu hình.

**Cách áp dụng:** Đọc \_layouts/resume.html và \_config.yml (khóa resume\_\*) trước, rồi \_sass/\_resume.scss phần @media print. Bắt chước cấu trúc section + dữ liệu YAML + cờ bật tắt cho trang hồ sơ cá nhân/ứng viên; có thể đổi sang Astro/Next vẫn giữ khuôn.

**Tránh/giới hạn:** Không sao chép ảnh avatar, nội dung nhân vật mẫu trong \_data, tên và văn bản mẫu. Thiết kế cũ (font 13px, lớp tuỳ biến theo mixin SCSS) và còn tiêu đề h3 lồng trong p/ul chưa chuẩn HTML; chưa kiểm contrast. License MIT (Copyright 2015 Joel Glovier): giữ thông báo bản quyền khi dùng lại mã.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `_layouts/resume.html`, `_sass/_resume.scss`, `_sass/_variables.scss`, `_sass/_mixins.scss`, `_data/experience.yml`, `_config.yml`.

Nguồn ghim: [\_layouts/resume.html](<https://github.com/jglovier/resume-template/blob/1884d91e36887002cca3d8287cdd634930a6f7be/_layouts/resume.html>), [\_sass/\_resume.scss](<https://github.com/jglovier/resume-template/blob/1884d91e36887002cca3d8287cdd634930a6f7be/_sass/_resume.scss>), [\_sass/\_variables.scss](<https://github.com/jglovier/resume-template/blob/1884d91e36887002cca3d8287cdd634930a6f7be/_sass/_variables.scss>), [\_config.yml](<https://github.com/jglovier/resume-template/blob/1884d91e36887002cca3d8287cdd634930a6f7be/_config.yml>).

## zero-to-mastery/ZtM-Job-Board - bảng lập trình viên sẵn sàng nhận việc (8/10)

**Là khuôn chuẩn cho:** khuôn trang cổng/bảng ứng viên cho nhà tuyển dụng: lưới thẻ hồ sơ, bộ lọc nhiều chiều lưu trên URL, command palette, so sánh hồ sơ, bản đồ, giao diện sáng/tối

[liên kết](https://github.com/zero-to-mastery/ZtM-Job-Board) · `zero-to-mastery/ZtM-Job-Board` · license: MIT · ★ 1.178 (2026-12-18) · đọc mã tại `f3052a19`

**Vì sao hay:**

- src/util/profileQueryState.ts khai báo trạng thái lọc bằng nuqs (search->q, countries->country, jobTitles->role, skills->skill, sort có enum default/name-asc/name-desc): kết quả lọc chia sẻ được qua URL.
- src/components/Card.tsx (227 dòng) xử lý thẻ hồ sơ: ảnh có alt, loading="lazy", fallback SVG aria-hidden khi ảnh lỗi, nút Compare với aria-pressed và aria-label theo tên người.
- src/components/CommandPalette.tsx dùng role=dialog + aria-modal, ô nhập role=combobox với aria-activedescendant, danh sách role=listbox/option; ProfileFilters gắn aria-keyshortcuts="Meta+K Control+K".
- src/index.scss định nghĩa biến CSS theo chủ đề (--color-page-bg #eeeeee, --color-surface, --color-text, --color-focus #1565c0...) kèm $color--primary #2196f3; src/util/theme.ts lưu lựa chọn ở localStorage rồi mới theo prefers-color-scheme.
- Có test cho gần như mọi util và component (Card.test.tsx, CommandPalette.test.tsx, filterProfiles.test.ts, theme.test.ts) và khối @media (prefers-reduced-motion: reduce) trong index.scss.

**Học được:**

- Bộ lọc của bảng ứng viên/việc làm nên đồng bộ vào query string với khóa ngắn và enum sắp xếp.
- Thẻ hồ sơ: ảnh lazy + fallback, mọi nút trạng thái dùng aria-pressed/aria-label có tên đối tượng.
- Command palette đúng mẫu ARIA combobox/listbox, có phím tắt khai báo bằng aria-keyshortcuts.
- Giao diện sáng/tối bằng biến CSS ngữ nghĩa, ưu tiên lựa chọn đã lưu hơn cài đặt hệ thống.

**Cách áp dụng:** Đọc src/util/profileQueryState.ts, src/components/Card.tsx, src/components/CommandPalette.tsx, rồi biến CSS đầu src/index.scss. Bắt chước cho cổng việc làm, danh bạ nhân sự, danh sách chuyên gia hoặc mọi trang thẻ + bộ lọc.

**Tránh/giới hạn:** Không sao chép ảnh/hồ sơ thành viên trong Submissions và public (dữ liệu cá nhân của người thật), logo và nhãn hiệu Zero To Mastery. Dùng tachyons cũ kèm SCSS biên dịch riêng. Chưa chạy được test để kiểm. License MIT (Copyright 2019 ZtM-Job-Board): giữ thông báo bản quyền.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/util/profileQueryState.ts`, `src/components/Card.tsx`, `src/components/CommandPalette.tsx`, `src/components/ProfileFilters.tsx`, `src/index.scss`, `src/util/theme.ts`, `package.json`.

Nguồn ghim: [src/util/profileQueryState.ts](<https://github.com/zero-to-mastery/ZtM-Job-Board/blob/f3052a19834ed99efef4aa8938b4d04a22d53e7c/src/util/profileQueryState.ts>), [src/components/Card.tsx](<https://github.com/zero-to-mastery/ZtM-Job-Board/blob/f3052a19834ed99efef4aa8938b4d04a22d53e7c/src/components/Card.tsx>), [src/components/CommandPalette.tsx](<https://github.com/zero-to-mastery/ZtM-Job-Board/blob/f3052a19834ed99efef4aa8938b4d04a22d53e7c/src/components/CommandPalette.tsx>), [src/index.scss](<https://github.com/zero-to-mastery/ZtM-Job-Board/blob/f3052a19834ed99efef4aa8938b4d04a22d53e7c/src/index.scss>), [src/util/theme.ts](<https://github.com/zero-to-mastery/ZtM-Job-Board/blob/f3052a19834ed99efef4aa8938b4d04a22d53e7c/src/util/theme.ts>).

## murraco/jekyll-theme-minimal-resume - hero + dải số liệu + SEO (8/10)

**Là khuôn chuẩn cho:** khuôn trang cá nhân/hồ sơ ứng viên một trang gồm hero có typewriter và huy hiệu 'open to work', dải số liệu, giới thiệu, kèm metadata SEO đầy đủ

[liên kết](https://github.com/murraco/jekyll-theme-minimal-resume) · `murraco/jekyll-theme-minimal-resume` · license: MIT · ★ 554 (2026-12-18) · đọc mã tại `21f924a4`

**Vì sao hay:**

- \_layouts/default.html xếp thứ tự rõ: header (hero) -> section#about -> {{ content }} -> footer, mỗi phần là một include nên thay đổi độc lập.
- \_includes/stats.html + \_data/stats.yml: dải số liệu lấy từ dữ liệu (value, count tùy chọn cho hiệu ứng đếm, label); \_stats.scss dùng grid repeat(auto-fit, minmax(140px, 1fr)) gap 2rem, số 2.5rem, nhãn 0.75rem uppercase - tự co về lưới 2x2 trên di động.
- Chuyển động có kiềm chế: src/js/app.js đọc matchMedia('(prefers-reduced-motion: reduce)') và chỉ khởi tạo SweetScroll/particles khi người dùng không tắt chuyển động; \_header.scss có thêm khối reduced-motion cho animation.
- Truy cập: huy hiệu có aria-label="Open to work", vòng nền hạt aria-hidden, tagline typewriter aria-live="polite", mọi link icon mạng xã hội có aria-label và rel="noopener noreferrer".
- \_includes/head.html có title, description cắt 160 ký tự, canonical, Open Graph, Twitter card, theme-color và JSON-LD @type Person; biến SCSS $cut: 768px là breakpoint duy nhất.

**Học được:**

- Hero cá nhân: tên + tagline gõ chữ + huy hiệu trạng thái + dải icon, rồi cuộn xuống phần giới thiệu.
- Dải số liệu bằng CSS grid auto-fit minmax thay vì media query cho từng cột.
- Mọi hoạt ảnh trang trí phải qua kiểm prefers-reduced-motion ở cả CSS lẫn JS.
- Một include head chuẩn: canonical + OG + Twitter + JSON-LD Person cho trang cá nhân.

**Cách áp dụng:** Đọc \_includes/head.html, \_includes/header.html, \_includes/stats.html và src/styles/\_stats.scss, src/js/app.js. Bắt chước cho trang portfolio/CV cá nhân và hero kèm số liệu của trang freelancer; thay particle bằng nền tĩnh nếu cần nhẹ.

**Tránh/giới hạn:** Không sao chép ảnh, tên, văn bản, số liệu mẫu trong \_data/stats.yml; font devicon/fontawesome trong src/fonts và các font Montserrat/Inter có giấy phép riêng - kiểm tra trước khi dùng. Khối stats trong default.html đang bị comment tắt (<!-- -->): cần tự bật. Phụ thuộc particles.js. License MIT (Copyright 2017 Mauricio Urraco): giữ thông báo bản quyền. Chưa kiểm contrast màu.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `_layouts/default.html`, `_includes/head.html`, `_includes/header.html`, `_includes/stats.html`, `_data/stats.yml`, `src/styles/_stats.scss`, `src/styles/_vars.scss`, `src/js/app.js`.

Nguồn ghim: [\_layouts/default.html](<https://github.com/murraco/jekyll-theme-minimal-resume/blob/21f924a4671a24c8ea03b34ae0bcc35066d96a86/_layouts/default.html>), [\_includes/head.html](<https://github.com/murraco/jekyll-theme-minimal-resume/blob/21f924a4671a24c8ea03b34ae0bcc35066d96a86/_includes/head.html>), [\_includes/header.html](<https://github.com/murraco/jekyll-theme-minimal-resume/blob/21f924a4671a24c8ea03b34ae0bcc35066d96a86/_includes/header.html>), [src/styles/\_stats.scss](<https://github.com/murraco/jekyll-theme-minimal-resume/blob/21f924a4671a24c8ea03b34ae0bcc35066d96a86/src/styles/_stats.scss>), [src/js/app.js](<https://github.com/murraco/jekyll-theme-minimal-resume/blob/21f924a4671a24c8ea03b34ae0bcc35066d96a86/src/js/app.js>).
