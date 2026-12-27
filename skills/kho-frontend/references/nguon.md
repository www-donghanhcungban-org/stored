# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Các bước chưa được chạy lại trên dự án thật; `scripts/so_lab.py` mới chạy với dữ liệu giả lập.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) `f86bda7` | `guides/`: forms, ime-safe-enter-submit, validate-input-after-interaction, accessible-error-announcement, sms-otp-form, dialog, prevent-page-scroll-under-modal-dialog, responsive-table, sortable-table, defer-rendering-heavy-content, performance, optimize-image-priority, optimize-preload-priority, identify-inp-causes, visually-stable-font-fallbacks | Mã Apache-2.0, bài hướng dẫn CC BY 4.0 (Google) | Thời điểm báo lỗi, bộ gõ, hộp thoại gốc, bảng, ưu tiên tải, tách INP |
| [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills) `afa8da9` | core-web-vitals và phần LCP, INP, CLS; performance/MEASUREMENT; seo; web-quality-audit | MIT | Cách đo, trung vị và khoảng, thiếu số không phải đạt, nạn nhân và thủ phạm |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) `18e8440` | react-best-practices (nhiều tệp `rules/`), vercel-optimize | MIT (khai ở README và frontmatter, không có tệp LICENSE) | Nối đuôi, ranh giới máy chủ, Server Action, vẽ lại, đổi `priority` |
| [Community-Access/accessibility-agents](https://github.com/Community-Access/accessibility-agents) `a538edc` | forms, modal, live-region, tables | MIT | Vùng live có sẵn, checkbox giữa, focus an toàn |
| [masup9/a11y-specialist-skills](https://github.com/masup9/a11y-specialist-skills) `54fda4a` | implementing-a11y | MIT | Liệt kê theo vai trò, ghi rõ phần cần người kiểm |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) `702dac3` | frontend-ui-engineering | MIT | Bốn bước cập nhật trước |
| [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) `63e1a59` | seo-technical | MIT | `noindex` với JavaScript, phân trang |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) `52e78c7` | seo-audit, international-seo | MIT | Phân trang tự canonical, dẫn tài liệu Google |

Chỗ nguồn nói khác nhau và cách chọn:

- Hộp thoại: agent-skills có ví dụ `<dialog open>`; theo modern-web-guidance vì thuộc tính đó không chặn phần nền.
- Danh sách trên 50 mục là ảo hóa (Vercel) hay `content-visibility` (Chrome): phân trang ở máy chủ trước, xem bảng trong tệp bảng và trợ năng.
- Phân trang: xem mục SEO kỹ thuật.
- Đính chính `next/image`: vercel-optimize nêu `preload` hoặc `fetchPriority` như hai lựa chọn thay `priority`. Tài liệu Next.js (đọc 27/12/2026) ghi riêng `fetchPriority` không tắt tải lười, nên phải kèm `loading="eager"`.

Đọc thêm, không lấy nội dung: `web-design-guidelines` trong repo của Vercel, vì nội dung nằm ở một repo khác chưa kiểm giấy phép. Phần `Intl.Collator`, 404, bộ lọc và khung loại việc: từ trang [frontend theo 18 loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/01-frontend-chi-tiet.md) và kiến thức chung của kho.
