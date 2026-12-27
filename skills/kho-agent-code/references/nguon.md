# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Các bước chưa được chạy lại trên dự án thật.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [obra/superpowers](https://github.com/obra/superpowers) `522986d` | `systematic-debugging`, `writing-plans`, `receiving-code-review`, `requesting-code-review`, `verification-before-completion`, `writing-skills` | MIT | Đo ở mọi ranh giới, 3 lần hỏng thì dừng, kế hoạch là quyết định, chọn câu chữ theo kiểu sai |
| [mattpocock/skills](https://github.com/mattpocock/skills) `688f28b` | `diagnosing-bugs`, `tdd`, `to-spec`, `to-tickets`, `grilling`, `code-review`, `pr`, `writing-for-agents` | MIT | Một lệnh đỏ, lát dọc, mở rộng rồi thu lại, hỏi theo lượt, tách hai trục review |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) `702dac3` | `doubt-driven-development`, `code-review-and-quality`, `constraint-driven-development` | MIT | Năm đường tắt tới màu xanh, mã thoát 2 khác 0, cỡ diff, review hình thức |
| [getsentry/skills](https://github.com/getsentry/skills) `6bc9c0e` | `agents-md`, `skill-writer`, `iterate-pr`, `pr-writer`, `review-loop`, `find-bugs` | Apache-2.0 | Tệp luật ngắn, phân loại CI, mức bằng chứng, review mới mỗi vòng |
| [cursor/plugins](https://github.com/cursor/plugins) `3f7f415` | `pstack` (interrogate, blast-radius, tdd, arena), `cursor-team-kit` | MIT, theo `LICENSE` từng plugin | Một sự thật giữ an toàn, bỏ test khi chỉ có bộ dựng giòn |
| [garrytan/gstack](https://github.com/garrytan/gstack) `e5d29cc` | `write-skill`, `test-audit`, `complexity-killer` | MIT | Sửa chỗ gây lỗi trước khi thêm luật, giá trị của một test |
| [anthropics/skills](https://github.com/anthropics/skills) `719bc4d` | `skill-creator` | Apache-2.0, `LICENSE.txt` riêng của skill | So có và không có skill, bỏ điều kiện không phân biệt được |
| [trailofbits/skills](https://github.com/trailofbits/skills) `c8b8821` | `patching-bugs`, `prove-patch`, `variant-analysis`, `differential-review`, `fp-check` | CC-BY-SA-4.0, chỉ lấy ý | Chứng minh ba nhánh, tìm lỗi anh em, đọc dòng bị xóa |

Chỗ các nguồn trái nhau và cách chọn:

- Đường dẫn tệp trong tài liệu: superpowers bắt buộc, mattpocock cấm. Chọn theo tuổi thọ: spec và phiếu không ghi, kế hoạch thi công ghi.
- Test: superpowers bắt buộc viết trước, pstack cho bỏ khi chỉ có bộ dựng giòn. Chọn: luôn phải có phép kiểm từng đỏ, nhưng có thể là script.
- Hỏi người: từng câu một (addyosmani) hay cả lượt (mattpocock). Chọn cả lượt gồm các câu không phụ thuộc nhau.
- Vòng review: mỗi vòng một người mới (getsentry) hay chỉ soi lại phần sửa (superpowers). Chọn: từng góp ý soi phần sửa, cuối cùng một lượt mới toàn bộ.

`scripts/soi_diff.py` do kho tự viết. Phần còn lại từ trang [Viết phần mềm cùng agent](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/04-agent-code-chi-tiet.md).
