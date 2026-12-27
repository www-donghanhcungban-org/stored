# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Mẫu Rego, Cedar và các lệnh conftest, Gatekeeper, Terraform Policy, Semgrep **chưa được chạy lại**; hai script trong `scripts/` có tự kiểm.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [hashicorp/agent-skills](https://github.com/hashicorp/agent-skills) `5e30fa5` | `terraform-policy`: `SKILL`, `references/tfpolicy-author`, `references/tfpolicy-test` (phần đầu) | MPL-2.0 | Vắng khác `null`, đặt luật ở cha hay con, bốn loại tài nguyên IAM, kiểm cả tài nguyên không đổi, giới hạn của lệnh test |
| [mhfed/vn-law-check](https://github.com/mhfed/vn-law-check) `5f5f74e` | `SKILL`, `references/00-triage`, `01`, `02`, `07`, `08` (phần đầu), `sources/legal-references` | MIT | Phân loại trước khi rà, trạng thái văn bản Việt Nam, tránh báo nhầm, không tự điền số điều |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) `e4e38c1` | `iso-standards-readiness`: `SKILL`, `evidence-architecture`, `gap-analysis-checklist`, `assurance-lanes` | MIT | Không tính phần trăm, quy trình khác hồ sơ, chứng nhận khác công nhận, tên báo cáo |
| [trailofbits/skills](https://github.com/trailofbits/skills) `c8b8821` | `spec-to-code-compliance` (và `DOMAIN_NOTES`), `semgrep-rule-creator` (và `workflow`), `semgrep-rule-variant-creator`, `yara-rule-authoring` (phần đầu) | CC BY-SA 4.0 | Chỉ lấy ý: sáu kết luận khi so với tài liệu, "không có" phải kèm chỗ đã tìm, test trước luật, thứ tự byte trong YARA |
| [wshobson/agents](https://github.com/wshobson/agents) `6bd8827` | `protect-mcp-setup`, `review-agent-setup`, `k8s-security-policies`, `pci-compliance`, `gdpr-data-handling` | MIT | Luật Cedar cho agent và chỗ hở của so chuỗi, mức Pod Security, mở DNS khi chặn chiều ra |
| [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) `87435c9` | OPA, Gatekeeper, PCI DSS, GDPR, SBOM, PE Studio, jadx (phần quy trình) | Apache-2.0 | Bật cảnh báo trước khi chặn, quét lại bản kê đã lưu, thứ tự xem tệp PE |
| [zhaoxuya520/reverse-skill](https://github.com/zhaoxuya520/reverse-skill) `b972ad0` | `RULES`, `skills/malware-analysis/SKILL` (phần đầu), `reverse-skill-router` | MIT; thư mục CTF-Sandbox-Orchestrator là GPL-3.0, không đọc | Phép phải viết ra trước, không hành vi khác vô hại, chuỗi UTF-16, mốc đổi hướng. Không lấy phần tấn công, vượt bảo vệ |

## Chỗ các nguồn khác nhau hoặc sai

| Chuyện | Chọn |
|---|---|
| Mẫu Gatekeeper của mukul975 áp cho Deployment nhưng đọc `spec.containers`; mẫu conftest đặt `package kubernetes` mà lệnh không có `--namespace` | Cả hai luôn xanh theo cách công cụ hoạt động. Đưa thành bẫy, viết lại mẫu |
| Mẫu Rego của mukul975, wshobson dùng cú pháp trước OPA 1.0 | Dùng cú pháp mới, nhắc kiểm phiên bản |
| trailofbits đòi mọi lỗi luật đi qua test tự động; K-Dense để người xem hết | Máy kiểm hình thức, người kiểm nội dung; script không kết luận "đạt chuẩn" |
| Mẫu nhãn của wshobson đặt `enforce` ngay | Tài liệu Kubernetes khuyên thử `--dry-run=server` trước. Chỉ cảnh báo, sửa, xin phép, rồi mới chặn |
| Skill GDPR ghi "30 ngày" và "một tháng" lẫn lộn | Dùng "một tháng" theo điều khoản được dẫn |

Đối chiếu tài liệu chính thức ngày 27/12/2026: mục 8.2.1, 8.2.2, 8.3.1, 8.4.1 của ASVS v5.0.0; Pod Security Admission; FAQ 1588 của PCI SSC về SAQ A. Hạn 72 giờ, 60 ngày, 5 năm và hạn trả lời yêu cầu lấy từ mhfed/vn-law-check; các hạn trả lời và mốc báo người bị ảnh hưởng (Điều 5, 8, 29 NĐ 356/2025) đã so với bản đăng lại toàn văn ở ketoananpha.vn. Chưa mở Công báo.

Hiểu biết chung, chưa mở lại tài liệu gốc: conftest mặc định `package main`, OPA 1.x đòi `if` và `contains`, `failurePolicy` của webhook, cách ghi số mục ASVS kèm phiên bản. Cách Cedar bỏ qua luật bị lỗi, chế độ của Gatekeeper: từ trang [bảng kiểm, luật thành mã, dịch ngược](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/09-kiem-soat-chi-tiet.md) của kho, đọc tài liệu gốc ngày 27/12/2026.
