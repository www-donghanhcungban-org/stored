# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Các bước chưa được chạy lại trên dự án thật.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) `719bc4d` | `mcp-builder` (SKILL, `mcp_best_practices`, `node_mcp_server_v2`, `python_mcp_server`, `evaluation`) | Apache-2.0, `LICENSE.txt` riêng của skill | SDK bản 2, máy chủ mới cho mỗi yêu cầu, hai loại lỗi, token, bộ 10 câu |
| [muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) `0129d83` | `tool-design`, `memory-systems`, `context-optimization`, `hosted-agents`, `instruction-surface-security` | MIT | Sửa công cụ theo vết, lỗi nói rõ tác động, hai mốc giờ của bộ nhớ, môi trường ấm |
| [langchain-ai/langchain-skills](https://github.com/langchain-ai/langchain-skills) `87f84f4` | `langchain-build-agent`, `langchain-managed-agents` | MIT | Quyền ở mã công cụ, tác động chạy lại khi tiếp tục, trạng thái khác bộ nhớ |
| [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli) `e21cc1f` | `playwright-cli` (SKILL, `session-management`, `storage-state`) | Apache-2.0 | Lệnh, phiên riêng, WebMCP là dữ liệu lạ |
| [cloudflare/skills](https://github.com/cloudflare/skills) `632f781` | `sandbox-next`, `agents-sdk` (codemode, human-in-the-loop) | Apache-2.0 | Hạn chờ không giết tiến trình, duyệt trong Code Mode; phần Sandbox 1.0 và Code Mode hiện hành lấy từ tài liệu Cloudflare |
| [huggingface/skills](https://github.com/huggingface/skills) `a369959` | `mcp-skills/review/ptc/hf-sandbox` | Apache-2.0 | Đĩa mất khi hủy, tính tiền theo phút, mỗi lệnh một shell |
| [browser-act/skills](https://github.com/browser-act/skills) `593316a` | `browser-act-skill-forge`, `browser-act` (chỉ phần giới thiệu) | MIT | Dò một lần rồi viết thành script |

Phần hướng dẫn chính của `browser-act` chỉ tải được khi chạy công cụ của họ, nên chưa đọc.

Đính chính so với bản clone, theo tài liệu chính thức đọc 27/12/2026:

- `agents-sdk` ghi Code Mode chạy luôn công cụ có `needsApproval`; [tài liệu hiện hành](https://developers.cloudflare.com/agents/api-reference/codemode/) ghi công cụ đó bị loại khỏi bộ.
- `sandbox-next` mô tả dòng `@next`; nay [Sandbox 1.0](https://developers.cloudflare.com/sandbox/sdk/migrate/) là bản ổn định, thẻ npm `next` trỏ về 0.13.
- `mcp-builder` ghim `@modelcontextprotocol/express` từ 2.0.2; lý do ở [trang xác thực của SDK](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization.md).
- Tên công cụ dài tới 128 ký tự, có dấu chấm: [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

Chỗ các nguồn trái nhau và cách chọn:

- Số công cụ: mcp-builder nghiêng về phủ rộng API, trang nền và `tool-design` nghiêng về ít công cụ theo việc. Chọn ít cho agent của sản phẩm; phủ rộng chỉ khi làm máy chủ chung cho người khác.
- Khung: langchain-skills khuyên bắt đầu bằng Deep Agents cho mọi agent mới. Đó là sản phẩm của họ; ở đây khung là tùy chọn, chọn sau khi biết nấc tự chủ.
- Trang có CAPTCHA: browser-act có công cụ hỗ trợ vượt, skill này chọn dừng và báo người.

`scripts/kiem_cong_cu.py` do kho tự viết. Phần còn lại từ trang [Xây agent theo từng loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/05-agent-chi-tiet.md).
