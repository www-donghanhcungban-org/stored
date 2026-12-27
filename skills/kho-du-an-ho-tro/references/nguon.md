# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Hai script là của kho, có tự kiểm; các mẫu thư và quy trình **chưa được dùng thử** với đội thật.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [phuryn/pm-skills](https://github.com/phuryn/pm-skills) `9af7bfd` | `pm-execution/skills`: `sprint-plan`, `pre-mortem`, `retro`, `summarize-meeting`, `outcome-roadmap`, `user-stories`, `stakeholder-map`, `prioritization-frameworks`; phần đầu `wwas`, `job-stories`, `release-notes` | MIT | Ba loại rủi ro, thu ý ẩn danh trước khi bàn, tối đa 2–3 việc sau họp nhìn lại, chừa 15–20% |
| [mattpocock/skills](https://github.com/mattpocock/skills) `688f28b` | `triage` (và `AGENT-BRIEF`, `OUT-OF-SCOPE`), `to-tickets`, `to-spec`, `wayfinder` (phần đầu) | MIT | Lát dọc và ngoại lệ thay đổi rộng, thẻ bền không ghi đường dẫn, sổ từ chối, phần chưa rõ để riêng |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) `702dac3` | `planning-and-task-breakdown` (phần lớn) | MIT | Dấu hiệu phải cắt tiếp, việc rủi ro làm sớm, không ghi đè kế hoạch dở |
| [culiops/culiops-skills](https://github.com/culiops/culiops-skills) `4a9dc6d` | `change-comms`: `SKILL` (phần đầu), `examples/messages`, `examples/redaction` | MIT | Dữ kiện phải có nguồn, ảnh hưởng do người nói, trạng thái đúng mức, che khóa |
| [trailofbits/skills](https://github.com/trailofbits/skills) `c8b8821` | `github-triage` | CC BY-SA 4.0 | Chỉ lấy ý: bằng chứng trước khi đóng, trình cả lô rồi mới ghi, lấy đủ danh sách |
| [getsentry/skills](https://github.com/getsentry/skills) `6bc9c0e` | `triage-frontend-issues` | Apache-2.0 | Không chắc thì bỏ qua, một lần duyệt chỉ cho danh sách đã hiện |
| [cursor/plugins](https://github.com/cursor/plugins) `3f7f415` | `pstack/automations/benny/skills/triage-issue-reports` | MIT (`pstack/LICENSE`) | Lần theo nguyên nhân trước khi giao đội, mức chắc của trùng lặp, phiếu tự đủ |
| [wshobson/agents](https://github.com/wshobson/agents) `6bd8827` | `team-collaboration/standup-notes`, `customer-support` (phần đầu), `track-management` | MIT | Bốn phần của việc bị chặn; phần còn lại dùng làm ca phản ví dụ |

[OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) `ac841bc` (MIT) đọc phần đầu, thuộc việc của agent chạy dài nên không đưa vào đây.

## Chỗ các nguồn khác nhau

| Chuyện | Chọn |
|---|---|
| addyosmani ghi tệp dự kiến chạm; mattpocock cấm ghi đường dẫn | Theo thời gian chờ: làm ngay thì ghi, nằm chờ thì không |
| pm-skills lập sprint bằng điểm và nhịp trung bình; Kanban Guide đo số việc và thời gian | Đếm số việc, dự báo theo phân vị; đội có điểm ổn định thì giữ |
| wshobson lấy commit 24 giờ qua, suy ra "bị chặn", ghi phần trăm xong | Lấy từ lần báo trước, hỏi người làm, ghi theo tiêu chí |
| pm-skills không chắc thì coi là rủi ro thật; getsentry, trailofbits không chắc thì để yên | Cả hai: nghi rủi ro thì nêu ra, nghi đã xong thì không đóng |
| pm-skills viết biên bản bằng "chúng ta", tìm web để bù ngữ cảnh | Ghi tên người; chỗ thiếu là câu hỏi mở |
| pm-skills đổi "thêm cache" thành "nhanh gấp 3" trong ví dụ | Chỉ viết số khi có phép đo |
| culiops không hứa tin tiếp; sự cố khách cần mốc tin tiếp | Có mốc, nhưng do người phụ trách đồng ý |

Hiểu biết chung, chưa mở lại tài liệu gốc: `gh` mặc định 30 dòng, cách từ khóa `Closes` hoạt động, `git log --since` theo ngày commit, đệm ở cuối chuỗi, phần lớn mục hỗ trợ khách (các nguồn đọc được viết về mảng này rất chung). Kanban Guide lấy qua trang [dự án và hỗ trợ theo loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/12-du-an-ho-tro-chi-tiet.md) của kho.
