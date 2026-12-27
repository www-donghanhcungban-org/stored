<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Chính phủ, dịch vụ công (2 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## GOV.UK Design System: website tài liệu thành phần dịch vụ công của Chính phủ Anh (7/10)

**Là khuôn chuẩn cho:** khuôn site hướng dẫn thiết kế dịch vụ công: mỗi component một trang gồm mô tả, ví dụ chạy được, mã Nunjucks, lịch sử thay đổi; kiểm thử trợ năng tự động

[liên kết](https://github.com/alphagov/govuk-design-system) · `alphagov/govuk-design-system` · license: MIT (mã); tài liệu theo Open Government Licence 3.0 (README) · ★ 700 (2026-12-18) · đọc mã tại `9fb22bb3`

**Vì sao hay:**

- src/components/button/ có index.md (khi nào dùng, cách viết nhãn nút), thư mục ví dụ default/secondary/warning/start/disabled, nunjucks.md, history.md và changelog.yml: mọi component cùng một cấu trúc.
- Ví dụ (button/default/index.njk) chỉ gọi macro govukButton, trang tài liệu nhúng ví dụ bằng macro example nên mã hiển thị và mã chạy là một.
- \_\_tests\_\_/accessibility-audit.test.js chạy axe-core trên trang với ngoại lệ ghi rõ lý do (skip link, phase banner, back-to-top) kèm đường dẫn PR.
- src/stylesheets/components/\_back-to-top.scss dùng govuk-spacing, govuk-media-query, govuk-visually-hidden-focusable: style ứng dụng dựa trên token của govuk-frontend; có .htmlvalidate.js và CI kiểm liên kết ngoài.

**Học được:**

- Cấu trúc tài liệu đồng nhất cho mỗi thành phần: dùng khi nào, cách hoạt động, ví dụ, lịch sử.
- Ví dụ sống nhúng thẳng vào tài liệu, không sao chép mã tay.
- Kiểm trợ năng bằng máy và ghi lý do cho từng ngoại lệ.
- Viết nhãn nút theo hành động bằng chữ thường câu, hướng dẫn nội dung kèm ví dụ cụ thể.

**Cách áp dụng:** Đọc src/components/button/index.md, src/components/button/default/index.njk, src/stylesheets/components/\_back-to-top.scss và \_\_tests\_\_/accessibility-audit.test.js. Dùng làm mẫu cho cổng dịch vụ công, trang hướng dẫn thủ tục và kho tài liệu thiết kế.

**Tránh/giới hạn:** Theo LICENSE MIT được dùng lại mã, nhưng README nói tài liệu là bản quyền Crown, dùng theo Open Government Licence 3.0; không sao chép logo, crown/biểu trưng GOV.UK và nội dung tài liệu. Dịch vụ thật không được giả làm GOV.UK; tái sử dụng thành phần nên lấy từ govuk-frontend.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `README.md`, `src/components/button/index.md`, `src/components/button/default/index.njk`, `src/components/button/changelog.yml`, `src/stylesheets/components/_back-to-top.scss`, `__tests__/accessibility-audit.test.js`.

Nguồn ghim: [README.md](<https://github.com/alphagov/govuk-design-system/blob/9fb22bb3fcad80ddd2f66b0554f633a5c1a91531/README.md>), [src/components/button/index.md](<https://github.com/alphagov/govuk-design-system/blob/9fb22bb3fcad80ddd2f66b0554f633a5c1a91531/src/components/button/index.md>), [src/components/button/default/index.njk](<https://github.com/alphagov/govuk-design-system/blob/9fb22bb3fcad80ddd2f66b0554f633a5c1a91531/src/components/button/default/index.njk>), [src/stylesheets/components/\_back-to-top.scss](<https://github.com/alphagov/govuk-design-system/blob/9fb22bb3fcad80ddd2f66b0554f633a5c1a91531/src/stylesheets/components/_back-to-top.scss>), [\_\_tests\_\_/accessibility-audit.test.js](<https://github.com/alphagov/govuk-design-system/blob/9fb22bb3fcad80ddd2f66b0554f633a5c1a91531/__tests__/accessibility-audit.test.js>).

## NHS digital service manual: website hướng dẫn xây dịch vụ số cho y tế công (7/10)

**Là khuôn chuẩn cho:** khuôn site hướng dẫn thiết kế và nội dung cho dịch vụ công: trang theo chủ đề (trợ năng, nội dung, thiết kế), banner beta, bảng liên hệ, tìm kiếm có autocomplete

[liên kết](https://github.com/nhsuk/nhsuk-service-manual) · `nhsuk/nhsuk-service-manual` · license: MIT · ★ 79 (2026-12-18) · đọc mã tại `7af567d3`

**Vì sao hay:**

- app/views/ chia theo chủ đề (accessibility, content, community-and-contribution...) mỗi chủ đề có index.njk và partials/ tách từng đoạn hướng dẫn.
- app/stylesheets/app/ mỗi thành phần riêng của site một file SCSS (\_homepage, \_contact-panel, \_beta-banner, \_search, \_related-nav, \_featured-list), đều @use nhsuk-frontend và dùng nhsuk-spacing, nhsuk-colour.
- app/javascripts/ có accessible-autocomplete.mjs, search.mjs, design-example.mjs và test jsdom; CI chạy pull-request.yml.
- README mô tả chạy local bằng npm run watch; có CHANGELOG và .devcontainer.

**Học được:**

- Tách partial nội dung từng ý để dùng lại giữa các trang hướng dẫn.
- SCSS của site dựa hàm token của hệ thiết kế nền thay vì hardcode màu/khoảng cách.
- Banner beta và khối liên hệ như thành phần có tên (app-beta, app-contact-panel).
- Tìm kiếm dùng accessible-autocomplete để đảm bảo trợ năng.

**Cách áp dụng:** Đọc app/stylesheets/app/\_homepage.scss, \_contact-panel.scss, \_beta-banner.scss và cấu trúc app/views/ (đọc qua danh sách cây, chưa mở từng view). Dùng cho cổng dịch vụ công hoặc trang hướng dẫn của cơ quan y tế/chính quyền.

**Tránh/giới hạn:** Theo LICENSE MIT được dùng lại mã; không sao chép logo NHS, thương hiệu NHS England, nội dung hướng dẫn (bản quyền Crown) và đừng làm trang giống NHS thật gây nhầm lẫn. Dựa vào gói nhsuk-frontend vendor hoá nên cần cài đúng phiên bản.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `README.md`, `app/stylesheets/app/_homepage.scss`, `app/stylesheets/app/_contact-panel.scss`, `app/stylesheets/app/_beta-banner.scss`.

Nguồn ghim: [README.md](<https://github.com/nhsuk/nhsuk-service-manual/blob/7af567d3a3533af285dce082a4ae38b1e6783eb4/README.md>), [app/stylesheets/app/\_homepage.scss](<https://github.com/nhsuk/nhsuk-service-manual/blob/7af567d3a3533af285dce082a4ae38b1e6783eb4/app/stylesheets/app/_homepage.scss>), [app/stylesheets/app/\_contact-panel.scss](<https://github.com/nhsuk/nhsuk-service-manual/blob/7af567d3a3533af285dce082a4ae38b1e6783eb4/app/stylesheets/app/_contact-panel.scss>), [app/stylesheets/app/\_beta-banner.scss](<https://github.com/nhsuk/nhsuk-service-manual/blob/7af567d3a3533af285dce082a4ae38b1e6783eb4/app/stylesheets/app/_beta-banner.scss>).
