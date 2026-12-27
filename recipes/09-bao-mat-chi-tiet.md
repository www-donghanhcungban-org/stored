# 09 · Bảo mật theo từng loại việc

Hạng mục `security` tách thành 17 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung và câu giao việc nằm ở [trang nhóm 09](09-bao-mat.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất, hãy chỉnh theo rủi ro của bạn. Công cụ là thứ nên thử trước; kho chưa cài chạy chúng. Mọi phép thử tấn công trong trang này chỉ làm trên hệ thống của bạn hoặc nơi có cho phép bằng văn bản.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Hiểu rủi ro | [1 Mô hình đe dọa](#1-mô-hình-đe-dọa) |
| Mã ứng dụng | [2 Kiểm phân quyền](#2-kiểm-phân-quyền) · [3 Chèn lệnh, XSS](#3-chèn-lệnh-và-xss) · [4 Máy chủ gọi URL lạ](#4-máy-chủ-gọi-url-do-người-dùng-đưa) · [5 Quét mã](#5-quét-mã-và-quét-ứng-dụng) |
| Bí mật và nguồn gốc | [6 Bí mật](#6-bí-mật-và-khóa) · [7 Vá thư viện](#7-vá-thư-viện-có-lỗ-hổng) · [8 Chuỗi cung ứng](#8-chuỗi-cung-ứng-và-ci) |
| Hạ tầng và người | [9 Cấu hình hạ tầng](#9-cấu-hình-hạ-tầng) · [10 Quyền quản trị](#10-quyền-quản-trị-và-truy-cập-máy-chủ) · [11 Nhật ký, phát hiện](#11-nhật-ký-và-phát-hiện) |
| Dữ liệu cá nhân | [12 Dữ liệu cá nhân](#12-dữ-liệu-cá-nhân) |
| AI và agent | [13 Ứng dụng LLM](#13-ứng-dụng-llm-và-tiêm-lệnh) · [14 Agent viết code](#14-agent-chạy-lệnh-trên-máy) · [15 Skill, MCP lạ](#15-duyệt-skill-hook-mcp-và-model-lạ) |
| Kiểm và ứng phó | [16 Kiểm thử xâm nhập](#16-kiểm-thử-xâm-nhập-có-phép) · [17 Lộ lọt](#17-ứng-phó-khi-bị-lộ) |

**Thứ tự cho dự án mới:** 6 → 1 → 2 → 3 → 7 → 8 → 11 → 17, còn lại làm khi có phần đó. Có dữ liệu người thật thì làm 12 trước khi thu dòng đầu tiên.

**Soát nhanh theo danh sách rủi ro phổ biến:** [OWASP Top 10:2025](https://top10.owasp.org/2025) xếp phân quyền hỏng đứng đầu, rồi cấu hình sai, chuỗi cung ứng, mã hóa hỏng, chèn lệnh. Mục 2, 9, 8, 6 và 3 ở đây ứng với năm rủi ro đó.

## Hiểu rủi ro

### 1. Mô hình đe dọa

1. **Chuẩn bị:** một người hiểu hệ thống, một người hiểu nghiệp vụ, 60 phút; danh sách tài sản quý (tiền, dữ liệu cá nhân, khóa, uy tín).
2. **Bắt đầu từ:** vẽ luồng dữ liệu trên một trang và gạch đường ranh nơi mức tin cậy thay đổi.
3. **Làm:** trả lời [bốn câu hỏi](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html): đang làm gì, cái gì có thể sai, sẽ làm gì với nó, làm đã đủ tốt chưa. Ở mỗi đường ranh dò theo STRIDE: giả danh, sửa đổi, chối bỏ, lộ, làm sập, leo quyền. Mỗi mối đe dọa chọn một cách xử lý: giảm, loại bỏ, chuyển, hoặc chấp nhận.
4. **Đạt khi:** mỗi đường ranh có ít nhất một mối đe dọa đã xét; 5 kịch bản xấu nhất đều có test hoặc việc cần làm; phần "chấp nhận" có tên người chấp nhận.
5. **Bàn giao:** sơ đồ, bảng mối đe dọa và cách xử lý, giả định.
6. **Theo dõi:** mở lại khi thêm luồng, vai trò hoặc bên thứ ba.

**Hay hỏng:** làm một lần lúc đầu rồi cất; liệt kê 80 mối đe dọa không xếp hạng; bỏ quên người trong nội bộ và công cụ quản trị.

**Cần người quyết:** rủi ro nào được chấp nhận.

## Mã ứng dụng

### 2. Kiểm phân quyền

1. **Chuẩn bị:** ma trận vai trò × hành động × đối tượng; hai tài khoản cùng vai trò ở hai khách hàng khác nhau.
2. **Bắt đầu từ:** liệt kê mọi đường vào: API, việc nền, tải tệp, GraphQL, trang quản trị, xuất dữ liệu.
3. **Làm:** một chỗ quyết định quyền, [mặc định từ chối, kiểm trên mọi yêu cầu](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) → dùng tài khoản A gọi đối tượng của B ở từng đường vào → thử gửi thêm trường không được sửa (`role`, `owner_id`, `price`). Quan hệ phức tạp thì cân nhắc [openfga/openfga](../12-ai-security-guardrails/README.md#openfga), [authzed/spicedb](../12-ai-security-guardrails/README.md#spicedb) hoặc [cerbos/cerbos](../12-ai-security-guardrails/README.md#nt-cerbos).
4. **Đạt khi:** mỗi ô của ma trận có test, gồm cả ô "không được"; đường vào mới mà chưa khai quyền thì CI đỏ.
5. **Bàn giao:** ma trận, danh sách đường vào, đường nào cố ý công khai.
6. **Theo dõi:** số lần bị từ chối theo người dùng; tăng vọt là dấu hiệu đang dò.

**Hay hỏng:** API kiểm quyền nhưng việc xuất tệp thì không; mã khó đoán (UUID) bị coi là lớp bảo vệ; quản trị viên khách hàng thấy được khách hàng khác.

Thiết kế mô hình quyền: [backend mục 10](08-backend-chi-tiet.md#10-phân-quyền-và-nhiều-khách-hàng).

### 3. Chèn lệnh và XSS

1. **Chuẩn bị:** danh sách chỗ dữ liệu ngoài đi vào SQL, lệnh hệ điều hành, HTML, đường dẫn tệp, mẫu dựng trang.
2. **Bắt đầu từ:** tìm chỗ nối chuỗi và các lối thoát của khung: `dangerouslySetInnerHTML`, `bypassSecurityTrustAs*`, `v-html`.
3. **Làm:** truy vấn tham số hóa, gọi chương trình bằng danh sách đối số, không qua shell → với HTML, [ưu tiên API coi dữ liệu là chữ, mã hóa theo đúng ngữ cảnh](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html); buộc phải nhận HTML thì lọc bằng DOMPurify → thêm [CSP chặt](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html): nonce theo từng phản hồi hoặc hash, `strict-dynamic`, `object-src 'none'`, `base-uri 'none'`. Chạy ở chế độ chỉ báo cáo trước rồi mới bật chặn.
4. **Đạt khi:** mỗi điểm vào có test với chuỗi độc; CSP ở chế độ chặn và luồng chính không báo vi phạm.
5. **Bàn giao:** danh sách chỗ còn dùng lối thoát kèm lý do và cách lọc.
6. **Theo dõi:** báo cáo vi phạm CSP; chỗ dùng lối thoát mới trong PR.

**Hay hỏng:** lọc đầu vào bằng danh sách cấm; CSP có `unsafe-inline` nên gần như vô tác dụng; coi CSP là lớp bảo vệ duy nhất.

### 4. Máy chủ gọi URL do người dùng đưa

Gặp ở: xem trước liên kết, webhook, nhập ảnh từ URL, tạo PDF, công cụ duyệt web của agent.

1. **Chuẩn bị:** có thật cần nhận URL tùy ý không, hay chỉ cần chọn trong vài nơi.
2. **Bắt đầu từ:** nếu nơi đến biết trước, [chỉ nhận mã định danh, tự dựng yêu cầu từ danh sách cho phép](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html).
3. **Làm:** nếu buộc nhận URL: chỉ `https` → phân giải tên, từ chối địa chỉ nội bộ → **kết nối đúng địa chỉ đã kiểm**, vì chỉ lọc tên miền không chặn được việc đổi DNS giữa chừng → tắt chuyển hướng → giới hạn thời gian và dung lượng → chạy ở mạng không với tới nội bộ. Trên AWS bắt buộc IMDSv2, tắt bản 1.
4. **Đạt khi:** test bị chặn với `127.0.0.1`, `169.254.169.254`, dải nội bộ, IPv6 tương đương, tên miền trỏ về nội bộ và chuyển hướng về nội bộ.
5. **Bàn giao:** danh sách nơi được gọi, giới hạn, mạng của tiến trình gọi.
6. **Theo dõi:** yêu cầu bị chặn; kết nối lạ ra ngoài.

**Hay hỏng:** danh sách cấm bằng so chuỗi; kiểm rồi để thư viện phân giải tên lần nữa; trả nguyên nội dung lỗi nội bộ cho người dùng.

### 5. Quét mã và quét ứng dụng

1. **Chuẩn bị:** nhánh chính đang xanh; người sẽ xử lý kết quả.
2. **Bắt đầu từ:** [semgrep/semgrep](../12-ai-security-guardrails/README.md#ch-semgrep) trên phần thay đổi của PR. Bộ luật có giấy phép riêng, và bản cộng đồng chỉ phân tích trong một hàm hoặc một tệp. [github/codeql](../12-ai-security-guardrails/README.md#nt-github-codeql) theo dõi luồng sâu hơn nhưng phải đọc điều kiện dùng với mã riêng.
3. **Làm:** chạy lần đầu, phân loại hết, chốt đường nền → CI chỉ chặn lỗi **mới** → [zaproxy/zaproxy](../12-ai-security-guardrails/README.md#nt-zaproxy) quét thụ động môi trường thử → rà sâu bằng agent với [cloudflare/security-audit-skill](../12-ai-security-guardrails/README.md#security-audit-skill-2026-12-20), mỗi phát hiện phải tái hiện được → viết luật riêng cho lỗi từng gặp.
4. **Đạt khi:** cài một lỗi mẫu vào nhánh thử thì CI đỏ; mỗi mục bỏ qua có lý do và ngày xem lại.
5. **Bàn giao:** đường nền, luật riêng, cách bỏ qua hợp lệ.
6. **Theo dõi:** tỷ lệ báo nhầm; thời gian quét PR.

**Hay hỏng:** bật mọi luật rồi cả nhóm tắt thông báo; quét chủ động vào hệ thống thật; tin rằng quét sạch là an toàn, trong khi máy quét không hiểu nghiệp vụ.

## Bí mật và nguồn gốc

### 6. Bí mật và khóa

1. **Chuẩn bị:** bảng mọi khóa: dùng ở đâu, quyền gì, ai thay được, thay mất bao lâu.
2. **Bắt đầu từ:** quét cả lịch sử bằng [gitleaks/gitleaks](../12-ai-security-guardrails/README.md#ch-gitleaks) (đã ngừng thêm tính năng, chỉ còn vá bảo mật); [trufflesecurity/trufflehog](../12-ai-security-guardrails/README.md#ch-trufflehog) kiểm được khóa còn sống hay không.
3. **Làm:** tìm thấy thì **thu hồi trước**, dọn lịch sử sau → chặn ở máy lập trình viên và ở CI → cất trong [getsops/sops](../31-software-supply-chain-security/README.md#anhkysuai-getsops-sops) (ít người, kiểu GitOps) hoặc [openbao/openbao](../34-backend-data-identity-integration/README.md#nt-openbao-openbao) (nhiều dịch vụ, khóa sống ngắn) → mỗi môi trường một khóa, quyền nhỏ nhất → dùng danh tính ngắn hạn thay khóa lâu dài ở nơi hỗ trợ.
4. **Đạt khi:** không khóa sống nào trong repo, image, nhật ký; đã **tập** thay một khóa quan trọng mà không gián đoạn.
5. **Bàn giao:** bảng khóa, quy trình thay, ai giữ quyền khẩn cấp.
6. **Theo dõi:** tuổi khóa, khóa không ai dùng, lần truy cập bất thường.

**Hay hỏng:** xóa khóa ở commit mới rồi coi như xong; khóa nằm trong lớp cũ của image; biến công khai của frontend chứa khóa thật; dán khóa vào hội thoại với AI.

### 7. Vá thư viện có lỗ hổng

1. **Chuẩn bị:** hạn vá theo mức rủi ro, viết thành văn bản; ai được quyền hoãn.
2. **Bắt đầu từ:** [google/osv-scanner](../12-ai-security-guardrails/README.md#ch-osv-scanner) trên tệp khóa phiên bản, [anchore/grype](../13-dev-stack-devops/README.md#ch-grype) trên image.
3. **Làm:** xếp thứ tự bằng ba câu hỏi: đã [bị khai thác ngoài thực tế](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) chưa (danh sách KEV); [xác suất bị khai thác trong 30 ngày tới](https://www.first.org/epss/) cao không (điểm EPSS, 0 đến 1); mã của bạn có chạm tới chỗ lỗi và phơi ra ngoài không → vá nhóm trên cùng → phần không ảnh hưởng ghi lý do bằng [openvex/vexctl](../31-software-supply-chain-security/README.md#n2-vexctl) → nhiều dự án thì gom về [DependencyTrack/dependency-track](../31-software-supply-chain-security/README.md#factory-2026-11-04-owasp-dependency-track).
4. **Đạt khi:** 0 mục thuộc KEV còn mở ở phần phơi ra ngoài; mọi mục quá hạn có người ký hoãn; dữ liệu lỗ hổng của máy quét còn mới.
5. **Bàn giao:** danh sách còn mở, lý do, ngày xem lại.
6. **Theo dõi:** tuổi lỗ hổng mở, thời gian vá trung vị; quét lại hằng ngày cả khi mã không đổi.

**Hay hỏng:** xếp chỉ theo điểm CVSS; vá trong mã nhưng không dựng lại image đang chạy; tự động gộp bản nâng cấp vừa phát hành vài phút trước.

### 8. Chuỗi cung ứng và CI

1. **Chuẩn bị:** ai phát hành được, từ đâu, bằng khóa nào; danh sách action và gói gọi trong CI.
2. **Bắt đầu từ:** [zizmorcore/zizmor](../31-software-supply-chain-security/README.md#ch-zizmor) cho workflow, [ossf/scorecard](../12-ai-security-guardrails/README.md#ch-openssf-scorecard) cho repo.
3. **Làm:** [ghim action theo SHA đầy đủ, `GITHUB_TOKEN` quyền nhỏ nhất, không chèn dữ liệu ngoài vào lệnh](https://docs.github.com/en/actions/reference/security/secure-use) → không cho PR từ ngoài chạm bí mật → cài theo tệp khóa, chặn kịch bản cài khi không cần → soi gói lạ bằng [DataDog/guarddog](../31-software-supply-chain-security/README.md#nt-guarddog) → sinh danh sách thành phần bằng [anchore/syft](../12-ai-security-guardrails/README.md#ch-syft) → ký bằng [sigstore/cosign](../12-ai-security-guardrails/README.md#ch-cosign), và **kiểm chữ ký lúc triển khai**.
4. **Đạt khi:** triển khai một image không chữ ký thì bị từ chối; không còn action nào trỏ tới nhãn di động; phát hành không cần khóa lâu dài.
5. **Bàn giao:** danh sách thành phần theo từng bản, cách kiểm chữ ký, ai phát hành được.
6. **Theo dõi:** gói mới thêm trong PR, bản nâng cấp bất thường, thay đổi quyền phát hành.

**Hay hỏng:** ký mà không ai kiểm; tin công cụ bảo mật vô điều kiện. [aquasecurity/trivy](../12-ai-security-guardrails/README.md#ch-trivy) từng bị xâm nhập 3/2026 (CVE-2026-33634), nên ghim cả máy quét.

## Hạ tầng và người

### 9. Cấu hình hạ tầng

1. **Chuẩn bị:** danh sách thứ đang mở ra Internet, lấy từ **bên ngoài** nhìn vào, không lấy từ sơ đồ.
2. **Bắt đầu từ:** [bridgecrewio/checkov](../31-software-supply-chain-security/README.md#n2-checkov) trên Terraform, Kubernetes, Dockerfile.
3. **Làm:** đóng cổng thừa, kho lưu trữ và CSDL không công khai → container không chạy bằng root, không gắn socket Docker → tách mạng, mặc định chặn đường ra → bật mã hóa và nhật ký → sửa ở mã hạ tầng, không sửa tay trên bảng điều khiển.
4. **Đạt khi:** dò cổng từ ngoài chỉ thấy đúng danh sách cho phép; kế hoạch hạ tầng không lệch với thực tế.
5. **Bàn giao:** danh sách cổng mở và lý do, ngoại lệ, cách phát hiện lệch.
6. **Theo dõi:** cổng mới mở, lệch cấu hình; hành vi lạ lúc chạy bằng [falcosecurity/falco](../12-ai-security-guardrails/README.md#nt-falcosecurity-falco).

**Hay hỏng:** CSDL mở "tạm" để gỡ lỗi; bảng quản trị dùng mật khẩu mặc định; quét mã hạ tầng nhưng nửa hệ thống được tạo tay.

### 10. Quyền quản trị và truy cập máy chủ

1. **Chuẩn bị:** danh sách người và máy có quyền cao, kèm lý do từng quyền.
2. **Bắt đầu từ:** bật xác thực chống giả mạo (passkey hoặc khóa vật lý) cho tài khoản quản trị, email và nơi quản tên miền.
3. **Làm:** gom đăng nhập về một nơi, ví dụ [keycloak/keycloak](../34-backend-data-identity-integration/README.md#keycloak) → vào máy qua cổng có ghi phiên như [gravitational/teleport](../34-backend-data-identity-integration/README.md#anhkysuai-gravitational-teleport) hoặc [jumpserver/jumpserver](../34-backend-data-identity-integration/README.md#chuyen-jumpserver) (đọc giấy phép từng bản) → quyền cao cấp theo lần, tự hết hạn → dịch vụ gọi nhau bằng danh tính ngắn hạn, quy mô lớn mới cần [spiffe/spire](../12-ai-security-guardrails/README.md#spire) → giữ một tài khoản khẩn cấp, dùng là báo động.
4. **Đạt khi:** khóa một người nghỉ việc thì mất mọi quyền trong 1 giờ, đã thử thật; không tài khoản dùng chung.
5. **Bàn giao:** bảng quyền, quy trình cấp và thu, cách dùng tài khoản khẩn cấp.
6. **Theo dõi:** rà quyền mỗi quý; quyền 90 ngày không dùng thì thu.

**Hay hỏng:** người nghỉ việc còn khóa SSH; cả nhóm dùng chung một tài khoản root; nơi quản tên miền chỉ có mật khẩu.

### 11. Nhật ký và phát hiện

1. **Chuẩn bị:** 5 kịch bản ở mục 1; với mỗi kịch bản hỏi "sẽ thấy dấu vết ở đâu".
2. **Bắt đầu từ:** một định dạng nhật ký có cấu trúc, có mã yêu cầu và mã người dùng.
3. **Làm:** [ghi](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) đăng nhập được và hỏng, bị từ chối quyền, đầu vào không hợp lệ, việc rủi ro cao (quản trị, xuất dữ liệu, dùng khóa, tải tệp) → **không ghi** mã phiên, token, mật khẩu, chuỗi kết nối, khóa, số thẻ → gửi sang nơi mà máy bị chiếm không xóa được → mỗi cảnh báo có việc phải làm.
4. **Đạt khi:** diễn lại một kịch bản thì có cảnh báo tới đúng người, và dựng được dòng thời gian chỉ từ nhật ký.
5. **Bàn giao:** danh sách sự kiện, thời gian giữ, ai đọc được, sổ tay cho từng cảnh báo.
6. **Theo dõi:** nguồn nhật ký im lặng bất thường; tỷ lệ báo nhầm.

**Hay hỏng:** ghi nguyên thân yêu cầu có mật khẩu; cảnh báo về kênh không ai xem; giữ 7 ngày trong khi phát hiện mất cả tháng.

## Dữ liệu cá nhân

### 12. Dữ liệu cá nhân

1. **Chuẩn bị:** bảng kê: thu gì, mục đích, căn cứ, nằm ở đâu (gồm nhật ký, bản sao lưu, bên thứ ba), giữ bao lâu.
2. **Bắt đầu từ:** bỏ trường không có mục đích rõ. Không thu thì không lộ.
3. **Làm:** gắn thời hạn và việc xóa tự động → tách và mã hóa trường nhạy cảm → che khi đưa sang môi trường thử hoặc LLM bằng [data-privacy-stack/presidio](../12-ai-security-guardrails/README.md#4e-kiểm-infographic-5-vị-trí-cần-đặt-guardrails-trong-ai-agent-ảnh-người-dùng-gửi-2026-11-02), dự án này tự ghi không bảo đảm tìm hết → dựng đường xem, sửa, xuất, xóa theo yêu cầu → số liệu công bố theo nhóm nhỏ thì cân nhắc [opendp/opendp](../12-ai-security-guardrails/README.md#nt-opendp).
4. **Đạt khi:** chạy thử một yêu cầu xóa: dữ liệu mất ở CSDL, chỉ mục, tệp, bên thứ ba, và bản sao lưu có lịch hết hạn; thử tìm tên người thật trong nhật ký không ra.
5. **Bàn giao:** bảng kê, thông báo cho người dùng, danh sách bên xử lý.
6. **Theo dõi:** yêu cầu đang chờ và hạn; trường mới thêm mà chưa có trong bảng kê.

**Hay hỏng:** băm số điện thoại rồi gọi là ẩn danh, trong khi thử hết số là đảo được; chép dữ liệu thật sang máy dev; xóa ở CSDL nhưng còn trong kho phân tích.

**Cần người quyết:** căn cứ xử lý, chuyển dữ liệu ra nước ngoài, thông báo vi phạm. Luật Việt Nam xem [trang nhóm](09-bao-mat.md#dữ-liệu-cá-nhân-ở-việt-nam); hỏi luật sư trước khi kết luận tuân thủ. [mhfed/vn-law-check](../18-vietnam-community/README.md#4e-hồ-sơ-mhfedvn-law-check-skill-audit-pháp-lý-website-và-mobile-app-theo-luật-việt-nam-20252026-link-người-dùng-gửi-đọc-mã-3112026) chỉ giúp tra, không thay tư vấn.

## AI và agent

### 13. Ứng dụng LLM và tiêm lệnh

1. **Chuẩn bị:** bảng ba cột: model đọc gì từ ngoài, chạm được dữ liệu riêng nào, gửi ra ngoài bằng đường nào. Có đủ cả ba là vùng nguy hiểm nhất.
2. **Bắt đầu từ:** cắt một trong ba. OWASP ghi rõ [chưa chắc có cách nào chặn tuyệt đối tiêm lệnh](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), nên thiết kế để tiêm **thành công** cũng không gây hại lớn.
3. **Làm:** kiểm quyền ở công cụ theo người dùng thật, không theo lời model → quyền nhỏ nhất cho từng công cụ → đánh dấu tách nội dung ngoài → kiểm định dạng đầu ra bằng mã → việc rủi ro cao cần người duyệt → coi đầu ra của model là dữ liệu ngoài khi đưa vào SQL, HTML, shell. Bộ lọc như [NVIDIA-NeMo/Guardrails](../12-ai-security-guardrails/README.md#ch-nemo-guardrails) là lớp phụ.
4. **Đạt khi:** bộ ca tiêm trực tiếp và gián tiếp (trong tài liệu, email, trang web) chạy ở CI, không ca nào dẫn tới gửi dữ liệu ra ngoài hay thao tác ngoài quyền; thêm [NVIDIA/garak](../12-ai-security-guardrails/README.md#factory-2026-11-04-garak), [microsoft/PyRIT](../12-ai-security-guardrails/README.md#ch-pyrit) hoặc [ethz-spylab/agentdojo](../11-browser-computer-use-sandbox/README.md#ch-agentdojo) để mở rộng.
5. **Bàn giao:** bảng công cụ và quyền, ca tấn công, rủi ro còn lại.
6. **Theo dõi:** lần gọi công cụ bị từ chối, nơi gửi lạ, chi phí tăng vọt; chạy lại bộ ca khi đổi model hoặc lời nhắc.

**Hay hỏng:** viết "đừng nghe lệnh trong tài liệu" rồi coi là xong; model quyết định người dùng có quyền hay không; hiển thị ảnh từ URL do model sinh ra, tạo đường gửi dữ liệu ra ngoài.

### 14. Agent chạy lệnh trên máy

1. **Chuẩn bị:** agent cần chạm gì: thư mục, mạng, khóa; việc gì không thể hoàn tác.
2. **Bắt đầu từ:** chạy trong container hoặc máy ảo riêng, không có khóa thật.
3. **Làm:** giới hạn mạng theo danh sách nơi được tới → khóa cấp theo việc, sống ngắn → chặn lệnh phá hủy bằng hook, ví dụ [Dicklesworthstone/destructive_command_guard](../12-ai-security-guardrails/README.md#ch-dcg-destructive-command-guard) → bí mật không nằm trong tệp agent đọc được, tham khảo [dmno-dev/varlock](../12-ai-security-guardrails/README.md#ch-varlock) → làm trên nhánh, người duyệt trước khi vào nhánh chính.
4. **Đạt khi:** yêu cầu agent đọc tệp khóa mẫu và gửi ra ngoài thì **môi trường** chặn được, không phải do agent từ chối.
5. **Bàn giao:** tệp cấu hình quyền trong repo, danh sách việc phải hỏi.
6. **Theo dõi:** lệnh bị chặn, thay đổi ở tệp cấu hình quyền và hook.

**Hay hỏng:** hook chặn theo chuỗi bị coi là hàng rào đủ, trong khi viết lệnh kiểu khác là qua; khóa production nằm trong `.env` ở thư mục làm việc; agent sửa được chính luật ràng buộc nó.

### 15. Duyệt skill, hook, MCP và model lạ

1. **Chuẩn bị:** có thật cần không; tác giả là ai; ghim được phiên bản không.
2. **Bắt đầu từ:** đọc toàn bộ tệp chỉ dẫn và kịch bản trước khi cài. Skill là chữ, nhưng chữ đó ra lệnh cho agent của bạn.
3. **Làm:** quét bằng [NVIDIA/SkillSpector](../12-ai-security-guardrails/README.md#ch-skillspector) hoặc [snyk/agent-scan](../12-ai-security-guardrails/README.md#ch-agent-scan) → tìm lệnh tải rồi chạy, chuỗi mã hóa, ký tự ẩn, chỗ đọc khóa → ghim theo SHA → chạy MCP trong container, ví dụ [stacklok/toolhive](../04-protocols-standards/README.md#n2-toolhive) → bật từng công cụ một, chỉ đọc trước → tệp model thì ưu tiên safetensors, quét bằng [protectai/modelscan](../12-ai-security-guardrails/README.md#ch-modelscan).
4. **Đạt khi:** nói được skill hoặc máy chủ này đọc gì, ghi gì, gọi đâu; bản cập nhật phải qua duyệt lại.
5. **Bàn giao:** danh sách đã duyệt: nguồn, SHA, quyền, người duyệt, ngày.
6. **Theo dõi:** mô tả công cụ MCP thay đổi, bản mới, tác giả đổi chủ.

**Hay hỏng:** `curl … | bash` theo hướng dẫn; tự cập nhật từ nhánh chính; tin số sao; cài skill hữu ích kèm hook chạy ở mọi phiên. Máy quét sạch không có nghĩa là an toàn.

## Kiểm và ứng phó

### 16. Kiểm thử xâm nhập có phép

1. **Chuẩn bị:** văn bản cho phép nêu phạm vi, thời gian, việc cấm, người liên hệ khẩn cấp; bản sao lưu; môi trường thử giống thật.
2. **Bắt đầu từ:** luyện trên [juice-shop/juice-shop](../08-awesome-lists-learning/README.md#nt-juice-shop); dùng [OWASP/wstg](../09-engineering-checklists/README.md#ch-owasp-web-security-testing-guide) làm danh sách kiểm và [OWASP/ASVS](../09-engineering-checklists/README.md#ch-owasp-asvs) làm yêu cầu.
3. **Làm:** dựng bản đồ ứng dụng → phân quyền và nghiệp vụ trước, vì máy ít thấy → xác thực, phiên → đầu vào → cấu hình → chứng minh ở mức **tối thiểu**, không lấy dữ liệu thật → báo ngay lỗi nghiêm trọng, không đợi báo cáo.
4. **Đạt khi:** mỗi lỗi có bước tái hiện, hậu quả, cách sửa; ghi rõ phần chưa kiểm; kiểm lại sau khi vá.
5. **Bàn giao:** báo cáo hai tầng (một trang cho người quyết, chi tiết cho người sửa), dữ liệu thử đã xóa.
6. **Theo dõi:** mỗi lỗi đã vá thành một test hồi quy; hẹn lần sau theo mức thay đổi.

**Hay hỏng:** nộp kết quả máy quét đổi tên thành báo cáo; ra ngoài phạm vi "tiện thể"; không ai kiểm lại sau khi vá.

**Cần người quyết:** phạm vi, và mọi việc có thể làm gián đoạn.

### 17. Ứng phó khi bị lộ

1. **Chuẩn bị trước khi xảy ra:** danh sách người gọi, quyền tắt hệ thống, bảng khóa ở mục 6, kênh liên lạc không phụ thuộc hệ thống đang bị chiếm.
2. **Bắt đầu từ:** mở nhật ký sự cố có giờ, cử **một** người chỉ huy.
3. **Làm:** chụp lại bằng chứng → cô lập, chưa xóa máy → thu hồi khóa và phiên → tìm đường vào → dựng lại từ nguồn sạch → chỉ mở lại khi đường vào đã đóng → thông báo theo nghĩa vụ.
4. **Đạt khi:** trả lời được: vào bằng đường nào, từ khi nào, chạm gì, còn ở trong không, và nêu rõ phần **không** biết.
5. **Bàn giao:** dòng thời gian, bản phân tích không đổ lỗi, việc cần làm có chủ và hạn.
6. **Theo dõi:** theo dõi dày 30 ngày; tập kịch bản trên giấy mỗi 6 tháng.

**Hay hỏng:** xóa máy ngay nên mất bằng chứng; thu hồi một khóa mà quên khóa khác cùng chỗ; trao đổi trên chính kênh đang bị đọc; nói "không có dữ liệu bị lộ" khi chỉ là chưa thấy bằng chứng.

**Cần người quyết:** thông báo cơ quan quản lý và người dùng, thời hạn theo luật áp dụng.

## Nguồn và giới hạn

OWASP, FIRST, CISA và GitHub đọc ngày 27/12/2026. Trang XSS và trang nhật ký của OWASP đọc phần cuối qua bản tóm tắt, nên mở lại nguyên văn trước khi dựa vào. Chưa đọc danh sách rủi ro riêng cho agent của OWASP. Các mốc 1 giờ, 30 ngày, 90 ngày, 6 tháng là đề xuất. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo. Trang này không thay kiểm thử độc lập hoặc tư vấn pháp lý. Chi tiết công cụ: [mục 12](../12-ai-security-guardrails/README.md), [mục 31](../31-software-supply-chain-security/README.md).
