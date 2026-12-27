# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Các bước chưa được chạy lại trên dự án thật; `scripts/kiem_ban_dich.py` mới chạy với tệp tự tạo. Bảng số nhiều, định dạng và sắp xếp đã chạy trên Node 22.23, ICU 78.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [JCodesMore/ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template) `d0aa509` | clone-website: SKILL, inspection-guide, framer-and-motion | MIT | Tìm thứ làm khu đổi, đọc luật co giãn, thứ tự sửa lệch, bẫy Framer |
| [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) `bf84720` | antislop-pixel | MIT | Chỉ dựng phần thấy, không dùng để thay trang đang chạy |
| [plugin87/ux-ui-agent-skills](https://github.com/plugin87/ux-ui-agent-skills) `615d319` | image-to-code, accessibility/i18n-rtl | MIT | Rút hệ thay vì chép, thuộc tính logic |
| [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) `5f0a59a` | generate-design, extract-design-md, manage-design-system, react-components | Apache-2.0 | Prompt tạo và prompt sửa, không gọi lại khi quá giờ |
| [heydamir/unslop](https://github.com/heydamir/unslop) `86c7e48` | rtl.md | CC BY 4.0 (heydamir) | Thứ lật và không lật, chữ trộn chiều, chữ Ả Rập |
| [Community-Access/accessibility-agents](https://github.com/Community-Access/accessibility-agents) `a538edc` | skills/i18n-accessibility | MIT | `lang`, `dir`, tiếng Ba Tư |
| [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) `63e1a59` | seo-hreflang | MIT | Luật hreflang, mã sai hay gặp |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) `52e78c7` | seo-audit, international-seo | MIT | Canonical theo ngôn ngữ và vùng |
| [currents-dev/playwright-best-practices-skill](https://github.com/currents-dev/playwright-best-practices-skill) `0b75b58` | testing-patterns/i18n | MIT | `locale`, `timezoneId` theo project |
| [tangency-labs/solidcraft](https://github.com/tangency-labs/solidcraft) `24fb621` | docs/localization | MIT hoặc Apache-2.0 | Tách khóa theo nghĩa, phân mức ngôn ngữ phải đủ |
| [luongnv89/claude-howto](https://github.com/luongnv89/claude-howto) `85fcfc6` | vi/TRANSLATION_NOTES | MIT | Bảng thuật ngữ, giữ nguyên lệnh và tên hàm |
| [twostraws/SwiftUI-Agent-Skill](https://github.com/twostraws/SwiftUI-Agent-Skill) `f2920b6` | localization | MIT (Paul Hudson) | Chuỗi được trích và không được trích |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) `6232af2` | google-fonts.csv | MIT | Phông khai có `vietnamese` |

Chỗ nguồn nói khác nhau và cách chọn:

- **Chừa chỗ cho bản dịch:** plugin87 và impeccable ghi 30–40%; W3C ghi 2–3 lần với chuỗi dưới 10 ký tự. Theo W3C, vì chỗ vỡ là nút và tab chứ không phải đoạn văn.
- **Thiếu `x-default`:** claude-seo xếp là lỗi trung bình khi cần trang dự phòng; marketingskills nói nên có, thiếu vẫn hợp lệ. Chọn: khai khi có trang chọn ngôn ngữ hoặc bản dự phòng.
- **Canonical giữa các bản:** một số hướng dẫn nói mọi bản đều tự canonical; marketingskills dẫn Google cho phép gộp khi cùng ngôn ngữ và gần trùng. Trang này: bản dịch luôn tự canonical, chỉ vùng cùng tiếng mới xét gộp.
- **Dựng giống từng điểm ảnh hay rút hệ:** clone-website nhắm giống; plugin87 nhắm rút hệ. Chọn theo quyền dùng: trang của mình thì giống, trang người khác thì rút hệ.

Đọc thêm, **không lấy nội dung**: [jangtrinh/design-os-vietnamese](https://github.com/jangtrinh/design-os-vietnamese) `95b04f7`, chuyên về giao diện tiếng Việt, giấy phép PolyForm Shield 1.0.0 cấm dùng để làm sản phẩm cạnh tranh; đọc giấy phép trước khi cài.

Chưa xác minh: bảng điều khoản mẫu lấy từ trang nền, không mở lại LICENSE từng mẫu hôm nay; `_zero` theo tài liệu i18next mà kho biết, chưa dẫn trang.

Đã đối chiếu nguồn chính thức ngày 27/12/2026: luật dấu nháy theo [tài liệu ICU](https://unicode-org.github.io/icu/userguide/format_parse/messages/); lỗi thẻ thiếu cặp, nháy trước `<` và dấu `#` theo mã bộ phân tích của [FormatJS](https://github.com/formatjs/formatjs); bảng dạng số trong script khớp `Intl.PluralRules` ở 76 mã ngôn ngữ, cả số đếm và số thứ tự.

`start-*`, `end-*` của Tailwind bị đánh dấu bỏ từ [Tailwind 4.2.0](https://github.com/tailwindlabs/tailwindcss/blob/main/CHANGELOG.md).

Trang nền: [mẫu và đa ngôn ngữ theo 13 loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/01-mau-ngon-ngu-chi-tiet.md), có tên công cụ dịch và quản lý bản dịch.
