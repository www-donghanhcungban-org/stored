# 09 · Bảo mật

**Đích:** biết mình đang bảo vệ gì, kẻ tấn công đi đường nào, và có bằng chứng từng đường đã bị chặn. Không có hệ thống "an toàn tuyệt đối".

Gồm các hạng mục: `security`, `policy-as-code`, `checklist`, `reverse-engineering`.

> Làm một việc cụ thể (vá thư viện, bí mật, tiêm lệnh, bị lộ…): xem [bảo mật theo 17 loại việc](09-bao-mat-chi-tiet.md); [bảng kiểm, luật thành mã, dịch ngược theo 16 loại việc](09-kiem-soat-chi-tiet.md) (ASVS, viết luật và ca từ chối, đọc mẫu lạ).

## Thế nào là đạt

| Kiểm | Ngưỡng | Cách đo | Căn cứ |
|---|---|---|---|
| Phân quyền | Mặc định từ chối, kiểm ở máy chủ, trên mọi yêu cầu | Ma trận vai trò × hành động × đối tượng, mỗi ô một test | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) |
| Yêu cầu ứng dụng | Chọn cấp ASVS theo rủi ro, từng mục có bằng chứng | Bảng đạt, trượt, chưa kiểm | [OWASP ASVS 5.0.0](https://owasp.org/www-project-application-security-verification-standard/) |
| Bí mật | 0 bí mật trong repo và lịch sử; đã lộ thì thu hồi | [gitleaks/gitleaks](../12-ai-security-guardrails/README.md#ch-gitleaks) ở máy và CI | Đề xuất |
| Thư viện | Lỗ hổng nghiêm trọng có thể bị khai thác được vá trong hạn đã đặt | [google/osv-scanner](../12-ai-security-guardrails/README.md#ch-osv-scanner) | Hạn tự đặt, ghi thành văn bản |
| CI | Action ghim SHA đầy đủ (hoặc dùng lockfile của workflow, GitHub coi là mạnh hơn), `GITHUB_TOKEN` quyền nhỏ nhất, không chèn dữ liệu ngoài vào lệnh | [zizmorcore/zizmor](../31-software-supply-chain-security/README.md#ch-zizmor), [rhysd/actionlint](../13-dev-stack-devops/README.md#ch-actionlint) | [GitHub](https://docs.github.com/en/actions/reference/security/secure-use) |
| Ứng dụng AI | Có ca tiêm lệnh trực tiếp và gián tiếp | [NVIDIA/garak](../12-ai-security-guardrails/README.md#factory-2026-11-04-garak) cùng ca riêng | [OWASP LLM Top 10](https://genai.owasp.org/llm-top-10/) |

## Làm theo thứ tự

1. **Vẽ một trang:** tài sản quý, ai chạm vào, dữ liệu đi qua ranh giới nào. Với mỗi ranh giới hỏi: giả danh, sửa đổi, chối bỏ, lộ, làm sập, leo quyền.
2. **Xếp 5 kịch bản xấu nhất** theo khả năng xảy ra và thiệt hại. Làm từ trên xuống.
3. **Dùng đồ có sẵn** cho đăng nhập, mã hóa, phiên. Bật xác thực nhiều lớp hoặc passkey cho tài khoản quản trị.
4. **Viết test tấn công** cho từng kịch bản, chạy trong CI.
5. **Quét tự động:** bí mật, thư viện, mã, hạ tầng. Máy quét không tải được dữ liệu thì tính là **chưa kiểm**, không phải đạt.
6. **Rà tay phần máy không thấy:** lỗi nghiệp vụ, ví dụ giảm giá âm, đổi mã đơn trên URL, dùng lại liên kết đặt lại mật khẩu.
7. **Chuẩn bị ngày xấu:** nhật ký đủ để điều tra và không chứa bí mật, danh sách khóa cần thu hồi, người được gọi, bản nháp thông báo.
8. **Lặp lại** khi thêm luồng mới, vai trò mới hoặc bên thứ ba mới.

### Dữ liệu cá nhân ở Việt Nam

Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 và Nghị định 356/2025 có hiệu lực từ 1/1/2026 theo nguồn thứ cấp trong [STANDARDS](../STANDARDS.md#dữ-liệu-và-quyền-riêng-tư). Tối thiểu: liệt kê dữ liệu thu, mục đích, nơi lưu, thời hạn, cách xóa. Hỏi luật sư trước khi kết luận tuân thủ.

### Dịch ngược và kiểm thử xâm nhập

Chỉ làm trên hệ thống của bạn hoặc có cho phép bằng văn bản nêu rõ phạm vi, thời gian và người liên hệ. Phân tích mã độc trong máy ảo cách mạng. Công cụ: [NationalSecurityAgency/ghidra](../08-awesome-lists-learning/README.md#6c53-bảo-mật--hack), [skylot/jadx](../31-software-supply-chain-security/README.md#n2-jadx).

## Công cụ tối thiểu

| Cần | Chọn | Ghi chú |
|---|---|---|
| Rà mã bằng agent | [cloudflare/security-audit-skill](../12-ai-security-guardrails/README.md#security-audit-skill-2026-12-20) | Có bước phản biện; vẫn phải tái hiện từng lỗi |
| Quét mã | [semgrep/semgrep](../12-ai-security-guardrails/README.md#ch-semgrep) hoặc [github/codeql](../12-ai-security-guardrails/README.md#nt-github-codeql) | Đọc điều kiện dùng CodeQL với mã riêng |
| Quét ứng dụng đang chạy | [zaproxy/zaproxy](../12-ai-security-guardrails/README.md#nt-zaproxy) | Chỉ quét môi trường của bạn |
| Luật thành mã | [cerbos/cerbos](../12-ai-security-guardrails/README.md#nt-cerbos), [openfga/openfga](../12-ai-security-guardrails/README.md#openfga) hoặc [cedar-policy/cedar](../12-ai-security-guardrails/README.md#cedar) | Mỗi luật có ca cho phép và ca từ chối |
| Kho bí mật | [getsops/sops](../31-software-supply-chain-security/README.md#anhkysuai-getsops-sops), [openbao/openbao](../34-backend-data-identity-integration/README.md#nt-openbao-openbao) | |
| Kê khai thành phần | [anchore/syft](../12-ai-security-guardrails/README.md#ch-syft) + [anchore/grype](../13-dev-stack-devops/README.md#ch-grype) | |

## Sai hay gặp

- Ẩn nút trên giao diện rồi coi là đã phân quyền.
- Xóa bí mật khỏi commit mới nhất mà không thu hồi khóa.
- Dán nguyên báo cáo quét 400 dòng, không ai xếp ưu tiên.
- Skill, hook hoặc máy chủ MCP lạ được cài với toàn quyền.
- Tin mức nghiêm trọng của công cụ mà không xét có khai thác được không.

## Câu giao việc

> Rà bảo mật [mô-đun] trong repo của tôi. Vẽ luồng dữ liệu và ranh giới tin cậy trước. Chỉ báo lỗi có đường khai thác cụ thể: đầu vào, tệp:dòng, hậu quả, cách tái hiện trên máy dev. Với mỗi lỗi viết test đỏ rồi mới sửa. Kết thúc bằng bảng: đã kiểm, chưa kiểm, giả định.

## Nguồn và giới hạn

OWASP Authorization và GitHub đọc ngày 27/12/2026; trạng thái ASVS và LLM Top 10 lấy từ [STANDARDS](../STANDARDS.md#an-toàn-đánh-giá-và-tuân-thủ). Tệp này không thay kiểm thử xâm nhập độc lập. Chi tiết: [mục 12](../12-ai-security-guardrails/README.md), [mục 31](../31-software-supply-chain-security/README.md).
