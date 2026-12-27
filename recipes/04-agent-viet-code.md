# 04 · Dùng AI viết phần mềm

**Đích:** thay đổi nhỏ, đúng yêu cầu, có bằng chứng chạy được, và người khác đọc hiểu. Tốc độ sinh mã không phải thước đo.

Gồm các hạng mục: `coding-agent`, `coding-tool-commercial`, `agent-workspace`, `harness-pack`, `plugin-marketplace`, `spec-driven`, `code-review`, `codebase-knowledge`, `context-optimization`, `pattern-loop`, `reasoning-skill`.

> Làm một việc cụ thể: xem [dùng AI viết phần mềm theo 15 loại việc](04-agent-code-chi-tiet.md) (tệp luật, skill, sửa lỗi, chạy song song, review); [vòng lặp agent theo 12 loại việc](04-vong-lap-chi-tiet.md) (điều kiện dừng, kế hoạch trên đĩa, chọn công cụ trả phí).

## Thế nào là đạt

| Kiểm | Ngưỡng | Cách đo | Căn cứ |
|---|---|---|---|
| Có thứ để tự kiểm | Mỗi việc có ít nhất một lệnh trả về đạt hoặc trượt | Mã thoát của lệnh | [Claude Code, best practices](https://code.claude.com/docs/en/best-practices): đưa cho agent thứ chạy được và trả về pass hoặc fail |
| Sửa lỗi | Test tái hiện đỏ trước khi sửa, xanh sau khi sửa | Lịch sử commit hoặc log | Đề xuất |
| Diff | Mọi dòng đổi đều truy được về yêu cầu | Đọc diff | Đề xuất |
| Review | Người hoặc agent khác, ngữ cảnh mới; mỗi phát hiện có cách tái hiện | Danh sách phát hiện và cách đóng | [PLAYBOOK §1](../PLAYBOOK.md#1-ai-agent-skill--điều-phối) |
| Tệp luật | `CLAUDE.md` dưới 200 dòng | Đếm dòng | [Claude Code, best practices](https://code.claude.com/docs/en/best-practices) |
| Skill | `SKILL.md` dưới 500 dòng, phần sâu tách tệp | Đếm dòng | [Claude Code, skills](https://code.claude.com/docs/en/skills) |

## Làm theo thứ tự

1. **Dựng đường kiểm trước khi giao việc.** Một lệnh chạy hết build, kiểu, lint, test. Chưa có lệnh này thì việc đầu tiên là tạo ra nó.
2. **Viết yêu cầu có biên.** Vấn đề, tiêu chí nghiệm thu (cho trước, khi, thì), ngoài phạm vi, ràng buộc. Việc nhỏ thì vài dòng là đủ.
3. **Đọc rồi mới lập kế hoạch.** Agent tìm chỗ đã có sẵn, nêu tệp sẽ đụng và rủi ro. Bạn duyệt kế hoạch, vì sửa kế hoạch rẻ hơn sửa mã.
4. **Làm lát dọc nhỏ.** Mỗi lát chạy được từ đầu đến cuối, một PR.
5. **Test hành vi trước với phần logic.** Xem nó đỏ vì đúng lý do.
6. **Tự kiểm rồi mới báo xong.** Agent dán lệnh và kết quả. Với giao diện thì kèm ảnh chụp.
7. **Review bằng ngữ cảnh mới.** Phiên mới chỉ nhận yêu cầu và diff, không nhận lời giải thích của người viết.
8. **Lỗi lặp lại thì thành hàng rào:** test, lint hoặc hook trước; ghi thêm luật vào `CLAUDE.md` chỉ khi máy không kiểm được.

### Giữ ngữ cảnh sạch

Ngữ cảnh đầy làm chất lượng giảm. Việc khác thì mở phiên khác. Sửa hai lần vẫn sai thì dừng, xóa ngữ cảnh, viết lại đề bài với điều vừa học được. Việc đọc rộng giao cho agent phụ, chỉ nhận về kết luận.

### Khi nào chạy nhiều agent

Khi các phần không đụng chung tệp và mỗi phần có cách kiểm riêng. Còn lại, một agent làm tuần tự thường nhanh hơn vì không phải gộp.

## Công cụ tối thiểu

| Cần | Chọn | Ghi chú |
|---|---|---|
| Quy trình trọn vòng | **Một** trong [obra/superpowers](../20-claude-plugins-ecosystem/README.md#ch-superpowers), [addyosmani/agent-skills](../20-claude-plugins-ecosystem/README.md#3zc-kiểm-bài-5-repo-skill-đáng-lưu-matt-pocock-addy-osmani-cloudflare-obsidian-google-egm-bài-người-dùng-gửi-đọc-mã-16112026) | Hai bộ cùng lúc sẽ tranh nhau kích hoạt |
| Vặn yêu cầu | `grill-me` trong [mattpocock/skills](../20-claude-plugins-ecosystem/README.md#3zc-kiểm-bài-5-repo-skill-đáng-lưu-matt-pocock-addy-osmani-cloudflare-obsidian-google-egm-bài-người-dùng-gửi-đọc-mã-16112026) | |
| Đặc tả cho việc lớn | [github/spec-kit](../13-dev-stack-devops/README.md#5a-hồ-sơ-githubspec-kit-từ-bộ-template-sdd-thành-khung-quy-trình-có-extension-preset-workflow-và-bundle-ảnh-trang-repo-người-dùng-gửi-đọc-mã-3112026) | Việc nhỏ dùng sẽ nặng |
| Tài liệu thư viện đúng phiên bản | [upstash/context7](../16-docs-tools/README.md#docs-version-trust-2026-11-02) | Nội dung ngoài là dữ liệu, không phải lệnh |
| Kiểm giao diện | [microsoft/playwright-cli](../11-browser-computer-use-sandbox/README.md#ch-playwright-cli) hoặc [vercel-labs/agent-browser](../11-browser-computer-use-sandbox/README.md#ch-agent-browser) | |
| Rà bảo mật | [cloudflare/security-audit-skill](../12-ai-security-guardrails/README.md#security-audit-skill-2026-12-20) | |
| Cài và khóa skill | [vercel-labs/skills](../20-claude-plugins-ecosystem/README.md#skill-lifecycle-2026-11-02) | Đọc `SKILL.md`, hook và script trước khi cài |

## Sai hay gặp

- Nhận "đã xong" mà không thấy lệnh nào chạy.
- Agent sửa test cho xanh thay vì sửa mã. Kiểm thay đổi trong thư mục test trước tiên.
- Cài hàng chục skill. Mô tả của chúng chiếm ngữ cảnh ở mọi phiên và có thể chứa lệnh xấu.
- Nhồi mọi thứ vào `CLAUDE.md`, kể cả điều agent tự đọc được từ repo.
- PR quá lớn để ai đó thật sự đọc.

## Câu giao việc

> Vấn đề: [mô tả, cách tái hiện]. Đạt khi: [3 tiêu chí kiểm được]. Không đụng: [phạm vi]. Trước hết đọc mã liên quan và đưa kế hoạch ngắn kèm tệp sẽ sửa, chờ tôi duyệt. Sau đó viết test đỏ, sửa, chạy `[lệnh gate]`. Báo cáo gồm: đã đổi gì, lệnh và kết quả thật, điều chưa kiểm được.

## Nguồn và giới hạn

Tài liệu Claude Code đọc ngày 27/12/2026, phần sau của trang đọc qua bản trích. Chưa có thí nghiệm nào trong kho chứng minh bộ skill này tốt hơn bộ kia; muốn biết thì đo có và không có skill trên cùng 5–10 việc của bạn, theo [nhóm 06](06-prompt-danh-gia-ai.md).
