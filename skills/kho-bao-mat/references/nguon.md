# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Lệnh trong skill chưa được chạy lại trên hệ thống thật; riêng `scripts/kiem_dia_chi.py` có tự kiểm.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) `ff8913c` | `skills/security-audit/`: `SKILL`, `HUNTING`, `ATTACK-CLASSES`, `AI-AND-LLM`, `SUPPLY-CHAIN-AND-RELEASE`, `DATA-ISOLATION-AND-LIFECYCLE`, `FRAMEWORK-DEFAULTS`, `THREAT-MODEL`, `diff-review/instructions`, `unit-review/candidate-rules` | MIT | Tìm lớp kiểm thiếu, so các hàm anh em, năm ý của một phát hiện, tách mức nặng khỏi độ chắc, mặc định của khung, xác nhận gắn nội dung |
| [getsentry/skills](https://github.com/getsentry/skills) `6bc9c0e` | `security-review` (và `references/ssrf`), `gha-security-review` (và bảy tệp `references`), `django-access-review`, `secret-serialization`, `skill-scanner` | Apache-2.0; phần `references` của `security-review` dựa trên OWASP Cheat Sheet, CC BY-SA 4.0 | Bảng đầu vào của kẻ gây hại, mẫu không nên báo, hở trong GitHub Actions, khóa rò qua đối tượng, soi skill lạ |
| [trailofbits/skills](https://github.com/trailofbits/skills) `c8b8821` | `agentic-actions-auditor`, `fp-check`, `vulnerability-triage-brocards`, `supply-chain-risk-auditor`, `open-sourcing`, `insecure-defaults/references/fail-open-security` | CC BY-SA 4.0 | Chỉ lấy ý: ba đường nội dung lạ vào prompt trong CI, tự bác bỏ, không đo được khác với sạch, mở repo từng chứa khóa |
| [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) `87435c9` | Các skill EPSS, KEV, SSVC, gitleaks, xoay khóa tài khoản dịch vụ, cô lập sự cố đám mây, tiêm lệnh gián tiếp, gọi công cụ của agent, soi MCP | Apache-2.0 | Điểm lấy dữ liệu KEV và EPSS, tắt khóa và phiên tạm, ghim mô tả công cụ |
| [culiops/culiops-skills](https://github.com/culiops/culiops-skills) `4a9dc6d` | `security-investigate` và `method/evidence` | MIT | Nhãn cho từng câu, giả thuyết kèm phép bác bỏ, chặn ở lớp nghiệp vụ trước, xếp ô từng lớp |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) `702dac3` | `security-and-hardening` | MIT | Phân giải mọi bản ghi DNS, chặn kịch bản cài, thu hồi trước khi dọn |
| [wshobson/agents](https://github.com/wshobson/agents) `6bd8827` | `stride-analysis-patterns`, `secrets-management` | MIT | Đọc đối chiếu, ít dùng vì phần lớn là kiến thức chung |

## Chỗ các nguồn khác nhau

| Chuyện | Chọn |
|---|---|
| getsentry chỉ báo mục độ chắc cao; cloudflare giữ cả mục thiếu một dữ kiện | Giữ, nhưng để ở nhóm "cần xác minh", nêu tên dữ kiện, chưa gán mức |
| getsentry coi biến `env:` là an toàn; trailofbits coi là đường tiêm hay bị sót | Cả hai đúng: an toàn với shell, không an toàn với prompt |
| Hai skill của mukul975 cho hạn vá khác nhau trên cùng một CVE; mẫu mã gán EPSS thiếu bằng 0 | Xếp theo KEV rồi khả năng chạm tới; thiếu EPSS ghi là chưa biết |
| addyosmani: thu hồi rồi dọn lịch sử; trailofbits: đừng dọn, tạo repo mới | Thu hồi luôn đi trước; repo mới khi chuẩn bị công khai |

## Đính chính so với nguồn

Đối chiếu tài liệu chính thức ngày 27/12/2026.

| Nguồn nói | Đúng là |
|---|---|
| mukul975: skill cô lập đám mây chỉ thu hồi phiên ở vai trò, skill khóa lộ chỉ ở user | Cần cả hai: token của `GetSessionToken` mang quyền của user, phiên `AssumeRole` mang quyền của vai trò (AWS IAM User Guide) |
| mukul975: `trufflehog --only-verified` | Cờ này đã ẩn; dùng `--results`, thêm `--fail-on-scan-errors` (README và `main.go` của trufflehog) |
| getsentry: mẫu `author_association` là MEMBER, OWNER, COLLABORATOR ghi là an toàn | Chỉ lọc người ngoài; hỏi quyền qua API collaborators (GitHub REST) |
| cloudflare, getsentry: phơi actuator là lộ `env`, `heapdump` | `env` che giá trị theo mặc định, `heapdump` khóa từ Spring Boot 3.5 (tài liệu actuator) |
| getsentry: `sub` dạng `repo:org/repo:environment:production`; chưa nói mặc định mới của `actions/checkout`, `pull_request_target` | Thêm dạng có mã số và hai mốc 20/07, 02/12 (tài liệu OIDC, changelog GitHub ngày 18/06 và 02/11/2026) |

Phạm vi nhóm, ứng phó sự cố, công cụ: từ trang [bảo mật theo 17 loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/09-bao-mat-chi-tiet.md) của kho và nguồn ghi ở đó. Hạn 48 giờ, 7 ngày, 30 ngày là đề xuất.
