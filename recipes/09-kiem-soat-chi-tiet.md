# 09 · Bảng kiểm, luật thành mã và dịch ngược theo từng loại việc

Ba hạng mục `checklist`, `policy-as-code`, `reverse-engineering` tách thành 16 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung: [trang nhóm 09](09-bao-mat.md); việc bảo mật thường ngày: [bảo mật theo 17 loại việc](09-bao-mat-chi-tiet.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Bảng kiểm giúp khỏi quên, không chứng minh an toàn. Dịch ngược chỉ làm trên thứ của bạn hoặc được phép bằng văn bản.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Bảng kiểm | [1 Chọn bảng kiểm](#1-chọn-và-dùng-bảng-kiểm) · [2 ASVS](#2-yêu-cầu-bảo-mật-ứng-dụng-asvs) · [3 Repo mở, OSPS](#3-repo-mã-mở-và-chuỗi-phát-hành) · [4 Trước phát hành](#4-trước-khi-phát-hành-web-hoặc-app) · [5 Trợ năng](#5-giao-diện-và-trợ-năng) · [6 Luật Việt Nam](#6-website-và-app-theo-luật-việt-nam) · [7 Duyệt skill](#7-skill-và-công-cụ-cho-agent) |
| Luật thành mã | [8 Phân quyền](#8-phân-quyền-trong-ứng-dụng) · [9 Chặn trong CI](#9-chặn-sai-cấu-hình-trong-ci) · [10 Kubernetes](#10-chính-sách-cho-kubernetes) · [11 Cài đặt GitHub](#11-cài-đặt-chung-cho-mọi-repo-github) · [12 Chặn agent](#12-chặn-hành-động-của-agent) · [13 SBOM](#13-kê-khai-thành-phần-phần-mềm) |
| Dịch ngược | [14 Tệp chạy lạ](#14-phân-tích-tệp-chạy-lạ) · [15 App Android](#15-rà-ứng-dụng-android) · [16 Agent dịch ngược](#16-để-agent-hỗ-trợ-dịch-ngược) |

**Thứ tự:** chọn đúng một bảng kiểm ([mục 1](#1-chọn-và-dùng-bảng-kiểm)) → làm và ghi bằng chứng → mục nào lặp lại thì biến thành luật máy (phần "Luật thành mã").

## Bảng kiểm

### 1. Chọn và dùng bảng kiểm

1. **Chuẩn bị:** sắp ra quyết định gì; ai đòi hỏi: khách, luật, hay chính mình.
2. **Bắt đầu từ:** một chuẩn hợp việc, ghim phiên bản. Bảo mật app: ASVS. Repo mở: OSPS. Trợ năng: WCAG. Trước phát hành: danh sách ngắn tự viết.
3. **Làm:** bỏ mục không áp dụng **kèm lý do** → mỗi mục ba trạng thái: đạt, trượt, chưa kiểm → bằng chứng là lệnh, ảnh, liên kết → mục trượt có người nhận và hạn → mục kiểm được bằng máy thì đưa vào CI.
4. **Đạt khi:** không ô trống; chọn 5 mục "đạt" bất kỳ, người khác kiểm lại ra cùng kết quả.
5. **Bàn giao:** bảng có ngày, phiên bản chuẩn, người kiểm.
6. **Theo dõi:** chuẩn ra bản mới; mục đạt cũ quá hạn.

**Hay hỏng:** AI tick hết; bảng 10.000 mục như [MarinJursic/production-readiness-checklist](../09-engineering-checklists/README.md#ch-production-readiness-checklist) dùng nguyên không lọc; điểm 100% tự chấm được đem khoe như chứng nhận.

### 2. Yêu cầu bảo mật ứng dụng (ASVS)

1. **Chuẩn bị:** loại dữ liệu, mức rủi ro, cấp chọn và lý do.
2. **Bắt đầu từ:** [OWASP/ASVS](../09-engineering-checklists/README.md#ch-owasp-asvs) [bản ổn định 5.0.0, tháng 5/2025](https://github.com/OWASP/ASVS); bảng tính sẵn: [shenril/owasp-asvs-checklist](../09-engineering-checklists/README.md#ch-owasp-asvs-checklist); cách thử: [OWASP/wstg](../09-engineering-checklists/README.md#ch-owasp-web-security-testing-guide).
3. **Làm:** lọc theo cấp → gán mục cho thành phần → viết test cho mục tự động được → rà tay phần còn lại → mục trượt thành việc có hạn; cách sửa: [OWASP/CheatSheetSeries](../09-engineering-checklists/README.md#ch-owasp-cheatsheetseries).
4. **Đạt khi:** mỗi mục đạt trỏ tới test hoặc tệp:dòng; mục phân quyền có ca **từ chối**.
5. **Bàn giao:** bảng kết quả, ngoại lệ có người ký và ngày hết hạn.
6. **Theo dõi:** chạy lại phần tự động mỗi bản phát hành.

**Hay hỏng:** dùng bảng ánh xạ cũ theo ASVS 4; coi [shieldfy/API-Security-Checklist](../09-engineering-checklists/README.md#ch-api-security-checklist) là đủ dù thiếu phần phân quyền theo đối tượng; khai "tuân thủ ASVS" khi mới làm một phần ba.

**Cần người quyết:** chấp nhận mục trượt.

### 3. Repo mã mở và chuỗi phát hành

1. **Chuẩn bị:** ai có quyền ghi, phát hành thế nào, gói đẩy đi đâu.
2. **Bắt đầu từ:** [ossf/security-baseline](../09-engineering-checklists/README.md#ch-openssf-osps-baseline), bộ yêu cầu [tối thiểu theo mức trưởng thành của dự án](https://baseline.openssf.org/).
3. **Làm:** bật xác thực nhiều lớp, bảo vệ nhánh → tệp báo lỗ hổng → phát hành từ CI → nguồn gốc bản dựng theo [slsa-framework/slsa](../13-dev-stack-devops/README.md#ch-slsa): [mức 1 có ghi nguồn gốc, mức 2 ký bởi nền tảng dựng, mức 3 nền tảng được gia cố](https://slsa.dev/spec/v1.2/build-track-basics).
4. **Đạt khi:** người ngoài tải gói về kiểm được nó dựng từ commit nào.
5. **Bàn giao:** bảng tự đánh giá, tệp SECURITY.
6. **Theo dõi:** phiên bản chuẩn đổi vài lần mỗi năm.

**Hay hỏng:** gắn huy hiệu mà không ai kiểm nguồn gốc lúc cài; một người giữ mọi khóa; làm mức 3 khi mức 1 chưa xong.

### 4. Trước khi phát hành web hoặc app

1. **Chuẩn bị:** hôm nay phát hành gì, lùi thế nào.
2. **Bắt đầu từ:** tự viết 20–30 mục từ sự cố của mình; tham khảo [thedaviddias/Front-End-Checklist](../09-engineering-checklists/README.md#ch-front-end-checklist), [goldbergyoni/nodebestpractices](../09-engineering-checklists/README.md#ch-node-js-best-practices), [twelve-factor/twelve-factor](../09-engineering-checklists/README.md#ch-the-twelve-factor-app).
3. **Làm:** mục chặn phát hành để riêng, dưới 10 mục → máy kiểm trước → người kiểm phần còn lại trên bản **sẽ phát hành** → kết luận đi hoặc không, một người ký.
4. **Đạt khi:** mọi mục chặn đạt kèm bằng chứng trong ngày; đã thử lùi.
5. **Bàn giao:** biên bản đi hoặc không, tồn đọng có hạn.
6. **Theo dõi:** sự cố nào lọt thì thêm một mục, mục nào một năm không bắt được gì thì bỏ.

**Hay hỏng:** danh sách chép của người khác; kiểm trên máy mình; dùng nội dung [PinoyFreeCoder/deployment-checklist](../09-engineering-checklists/README.md#ch-deployment-checklist) trong sản phẩm khi repo đó không có giấy phép.

**Cần người quyết:** quyết định phát hành.

### 5. Giao diện và trợ năng

1. **Chuẩn bị:** luồng chính, trình đọc màn hình sẽ thử.
2. **Bắt đầu từ:** WCAG 2.2 mức AA ([mục 06](../06-ui-ux-design/README.md)); luật ngắn cho agent: [vercel-labs/web-interface-guidelines](../06-ui-ux-design/README.md#ch-web-interface-guidelines-vercel).
3. **Làm:** máy quét → bàn phím đi hết luồng → phóng 200% → trình đọc màn hình → giảm chuyển động → sửa ở component dùng chung.
4. **Đạt khi:** luồng chính làm xong chỉ bằng bàn phím và trình đọc màn hình; 0 lỗi nặng từ máy quét.
5. **Bàn giao:** bảng lỗi theo component, cách kiểm lại.
6. **Theo dõi:** máy quét trong CI chống lỗi quay lại.

**Hay hỏng:** máy quét xanh rồi tuyên bố đạt chuẩn; thêm nhãn ARIA sai còn tệ hơn không có; chép luật có mâu thuẫn mà không đối chiếu WCAG.

### 6. Website và app theo luật Việt Nam

1. **Chuẩn bị:** thu dữ liệu gì, có bán hàng không, có cho người dùng đăng bài không, có dùng AI không.
2. **Bắt đầu từ:** [mhfed/vn-law-check](../18-vietnam-community/README.md#4e-hồ-sơ-mhfedvn-law-check-skill-audit-pháp-lý-website-và-mobile-app-theo-luật-việt-nam-20252026-link-người-dùng-gửi-đọc-mã-3112026) để dò dấu hiệu trong mã; [trạng thái văn bản ở STANDARDS](../STANDARDS.md#dữ-liệu-và-quyền-riêng-tư).
3. **Làm:** dò → với mỗi điểm mở **văn bản gốc**, ghi số hiệu, điều, ngày hiệu lực, còn hiệu lực không → câu hỏi còn lại gửi luật sư kèm mô tả thật của sản phẩm.
4. **Đạt khi:** mỗi kết luận có trích nguồn chính thức hoặc ghi rõ "chưa xác minh".
5. **Bàn giao:** bảng nghĩa vụ, người chịu trách nhiệm, hạn.
6. **Theo dõi:** văn bản sửa đổi, thêm tính năng mới.

**Hay hỏng:** tin điều khoản do AI trích; dùng nghị định đã bị thay; chính sách riêng tư chép của công ty khác. Tác giả công cụ trên nói rõ họ không phải luật sư.

**Cần người quyết:** mọi kết luận tuân thủ.

### 7. Skill và công cụ cho agent

1. **Chuẩn bị:** skill từ đâu, chạy lệnh gì, đọc được gì.
2. **Bắt đầu từ:** 10 rủi ro của [OWASP/www-project-agentic-skills-top-10](../12-ai-security-guardrails/README.md#n2-owasp-agentic-skills-top-10) làm khung hỏi.
3. **Làm:** đọc hết tệp, kể cả script → tìm lệnh tải về rồi chạy, chỉ dẫn lấy từ mạng, quyền rộng → ghim commit → chạy thử trong môi trường cách ly không có khóa thật → ghi vào danh sách được phép.
4. **Đạt khi:** biết chính xác nó đọc, ghi, gọi mạng đi đâu.
5. **Bàn giao:** phiếu duyệt có commit và ngày.
6. **Theo dõi:** khác biệt khi cập nhật.

**Hay hỏng:** cài theo số sao; bộ cấu hình mẫu cho phép mọi lệnh và bỏ trống phần cấm; duyệt một lần rồi để tự cập nhật.

## Luật thành mã

### 8. Phân quyền trong ứng dụng

1. **Chuẩn bị:** bảng ai làm gì với đối tượng nào; ca phải từ chối.
2. **Bắt đầu từ:** ít vai trò: viết trong mã, gom một chỗ. Nhiều luật: [cerbos/cerbos](../12-ai-security-guardrails/README.md#nt-cerbos) (YAML, dịch vụ riêng), [cedar-policy/cedar](../12-ai-security-guardrails/README.md#cedar) (nhúng, có kiểu), [open-policy-agent/opa](../09-engineering-checklists/README.md#nt-open-policy-agent-opa) (rộng nhất, Rego khó học hơn).
3. **Làm:** mặc định từ chối → luật cấm thắng luật cho: với Cedar, [không có luật cho thì từ chối, luật cấm luôn thắng, và luật bị lỗi khi tính sẽ bị **bỏ qua**](https://docs.cedarpolicy.com/auth/authorization.html), nên phải báo động khi có lỗi → test từng ô của bảng → chạy bóng cạnh luật cũ → đổi sang. Đẩy luật mới tới nhiều máy: [permitio/opal](../34-backend-data-identity-integration/README.md#n2-opal).
4. **Đạt khi:** đủ ca cho phép và ca từ chối; máy chủ luật chết thì từ chối, không mở toang.
5. **Bàn giao:** luật trong git, bộ test, nhật ký quyết định.
6. **Theo dõi:** yêu cầu bị từ chối nhiều, luật bị lỗi.

**Hay hỏng:** luật cấm bị lỗi nên im lặng mất tác dụng; thiếu dữ liệu ngữ cảnh mà vẫn cho qua; kiểm ở giao diện thay vì ở máy chủ.

**Cần người quyết:** ai được cấp quyền quản trị.

### 9. Chặn sai cấu hình trong CI

1. **Chuẩn bị:** 5 lỗi cấu hình từng gây sự cố.
2. **Bắt đầu từ:** [open-policy-agent/conftest](../12-ai-security-guardrails/README.md#ch-opa-conftest) cho YAML, JSON, Terraform, Dockerfile; hệ AWS: [aws-cloudformation/cloudformation-guard](../13-dev-stack-devops/README.md#n2-cloudformation-guard).
3. **Làm:** một luật cho một lỗi thật → tệp mẫu đạt và tệp mẫu trượt → thông báo nói cách sửa → chạy ở chế độ cảnh báo 1–2 tuần → chặn → đo [độ phủ luật bằng `opa test --coverage`](https://www.openpolicyagent.org/docs/policy-testing).
4. **Đạt khi:** tệp mẫu trượt làm CI đỏ; PR hợp lệ không bị chặn nhầm trong tuần đầu.
5. **Bàn giao:** luật, lý do, cách xin ngoại lệ có hạn.
6. **Theo dõi:** ngoại lệ quá hạn, luật bị lách.

**Hay hỏng:** 200 luật tải về bật cùng lúc; tên trường gõ sai nên luật luôn đạt; người ta nới luật để PR xanh.

### 10. Chính sách cho Kubernetes

1. **Chuẩn bị:** có Kubernetes thật và có người trực.
2. **Bắt đầu từ:** [kyverno/kyverno](../31-software-supply-chain-security/README.md#n2-kyverno) (viết kiểu Kubernetes) hoặc [open-policy-agent/gatekeeper](../32-platform-delivery-engineering/README.md#n2-gatekeeper) (Rego). Chọn một.
3. **Làm:** thử ngoài cụm bằng dòng lệnh → bật ở chế độ quan sát: Gatekeeper có [`dryrun`, `warn`, và mặc định là `deny`](https://open-policy-agent.github.io/gatekeeper/website/docs/violations/) → sửa vi phạm cũ → chặn theo từng không gian tên → chừa đường cho thành phần hệ thống.
4. **Đạt khi:** tạo pod chạy quyền root bị chặn; tắt bộ chính sách thì biết rõ cụm mở hay khóa.
5. **Bàn giao:** luật, ngoại lệ, cách tắt khẩn.
6. **Theo dõi:** độ trễ khi tạo tài nguyên, vi phạm mới.

**Hay hỏng:** chặn luôn chính hệ thống cứu hộ; chép ví dụ theo giao diện cũ; quên xem `failurePolicy`: Gatekeeper [mặc định `Ignore`](https://open-policy-agent.github.io/gatekeeper/website/docs/failing-closed/), bộ chính sách chết thì cho qua; Kyverno [mặc định `Fail`](https://kyverno.io/docs/policy-types/cluster-policy/policy-settings/), chết thì chặn và cụm có thể không tạo được pod.

**Cần người quyết:** bật chế độ chặn trên cụm thật.

### 11. Cài đặt chung cho mọi repo GitHub

1. **Chuẩn bị:** danh sách repo và chủ; cài đặt bắt buộc.
2. **Bắt đầu từ:** ruleset cấp tổ chức của GitHub trước. Cần theo dõi và tự sửa: [ossf/allstar](../31-software-supply-chain-security/README.md#n2-allstar) (phải tự vận hành, bản dịch vụ đã ngừng).
3. **Làm:** chạy chế độ chỉ báo → gom vi phạm → sửa hàng loạt có thông báo trước → mới tự sửa.
4. **Đạt khi:** repo mới tạo tự có đủ bảo vệ trong một ngày.
5. **Bàn giao:** danh sách luật, ngoại lệ.
6. **Theo dõi:** repo không chủ, quyền quản trị thừa.

**Hay hỏng:** tự sửa làm hỏng quy trình phát hành của nhóm khác; 60 issue tự động không ai đọc.

### 12. Chặn hành động của agent

1. **Chuẩn bị:** hành động không lùi được: xóa, gửi, chi tiền, đẩy production.
2. **Bắt đầu từ:** quyền và hook có sẵn của công cụ agent. Nhiều agent: đọc [microsoft/agent-governance-toolkit](../12-ai-security-guardrails/README.md#ch-agent-governance-toolkit) (bản xem trước).
3. **Làm:** luật tất định đứng **ngoài** model → mặc định chặn khi luật lỗi → phân loại theo hậu quả, không theo tên lệnh → ghi mọi quyết định → thử lách: lệnh ghép, đổi tên, qua script.
4. **Đạt khi:** bộ ca lách đều bị chặn; việc thường ngày không bị hỏi quá mức.
5. **Bàn giao:** luật, bộ ca, nhật ký.
6. **Theo dõi:** lệnh bị chặn lặp lại, luật bị xin nới.

**Hay hỏng:** dặn trong prompt thay cho chặn; danh sách cấm mà quên lệnh tương đương; hook lỗi thì cho qua.

### 13. Kê khai thành phần phần mềm

1. **Chuẩn bị:** sản phẩm nào, khách hoặc luật đòi định dạng gì.
2. **Bắt đầu từ:** [anchore/syft](../12-ai-security-guardrails/README.md#ch-syft) xuất CycloneDX hoặc SPDX.
3. **Làm:** sinh từ **gói đã dựng**, không chỉ từ tệp khai báo → gắn vào bản phát hành → quét lỗ hổng từ bản kê → lưu theo phiên bản.
4. **Đạt khi:** có lỗ hổng mới, trả lời "bản nào dính" trong 10 phút.
5. **Bàn giao:** tệp kê cạnh bản phát hành, có chữ ký.
6. **Theo dõi:** quét lại bản đang chạy hằng ngày.

**Hay hỏng:** sinh một lần rồi quên; bỏ sót thư viện hệ thống và mã chép tay; coi có bản kê là đã an toàn.

## Dịch ngược

### 14. Phân tích tệp chạy lạ

1. **Chuẩn bị:** quyền được phép, máy ảo cách ly không mạng, bản chụp để khôi phục, câu hỏi cần trả lời.
2. **Bắt đầu từ:** [NationalSecurityAgency/ghidra](../08-awesome-lists-learning/README.md#6c53-bảo-mật--hack) có giao diện; dòng lệnh, script: [radareorg/radare2](../11-browser-computer-use-sandbox/README.md#3f-hồ-sơ-radareorgradare2-r2-bộ-công-cụ-dịch-ngược-dòng-lệnh-nay-có-agentsmd-mcp-server-và-r2ai-cho-agent-ảnh-readme-người-dùng-gửi-đọc-mã-3112026).
3. **Làm:** mã băm, loại tệp, chuỗi chữ, thư viện dùng → tìm hàm từ chuỗi hoặc lời gọi hệ thống → đổi tên hàm khi đã hiểu → kiểm giả thuyết bằng chạy thử trong máy ảo → ghi địa chỉ của từng kết luận.
4. **Đạt khi:** kết luận nào cũng có địa chỉ hàm hoặc bằng chứng lúc chạy; người khác lần lại được.
5. **Bàn giao:** báo cáo: làm được gì, không chắc gì, dấu hiệu nhận biết.
6. **Theo dõi:** bản mới của cùng tệp.

**Hay hỏng:** mở tệp trên máy chính; tin tên hàm do AI đặt; kết luận "sạch" vì không thấy gì.

**Cần người quyết:** xử lý khi nghi mã độc trong công ty, theo [ứng phó khi bị lộ](09-bao-mat-chi-tiet.md#17-ứng-phó-khi-bị-lộ).

### 15. Rà ứng dụng Android

1. **Chuẩn bị:** app của bạn hoặc có phép; đúng bản người dùng đang cài.
2. **Bắt đầu từ:** [skylot/jadx](../31-software-supply-chain-security/README.md#n2-jadx) đọc mã, tệp khai báo và tài nguyên.
3. **Làm:** quyền xin → thành phần mở ra ngoài → khóa, địa chỉ nằm trong mã → cách lưu dữ liệu → bộ thư viện quảng cáo gửi gì → đối chiếu bằng cách xem lưu lượng trên máy thử.
4. **Đạt khi:** mỗi phát hiện có tệp:dòng và cách tái hiện.
5. **Bàn giao:** danh sách xếp theo mức nặng, cách sửa.
6. **Theo dõi:** kiểm lại trước mỗi lần lên kho.

**Hay hỏng:** tưởng làm rối mã là giấu được khóa; mã dịch ra sai logic mà tin như mã gốc; phân tích bản cũ.

### 16. Để agent hỗ trợ dịch ngược

1. **Chuẩn bị:** phạm vi được phép viết ra; tệp mẫu đã biết đáp án.
2. **Bắt đầu từ:** [morluto/rea](../11-browser-computer-use-sandbox/README.md#ch-rea-reverse-engineer-anything) nối agent với Ghidra và các công cụ khác, trả kết quả kèm bằng chứng; định tuyến cách làm: [zhaoxuya520/reverse-skill](../08-awesome-lists-learning/README.md#6c53-bảo-mật--hack).
3. **Làm:** thử trên tệp đã biết đáp án → để agent đề giả thuyết, công cụ xác nhận → bắt nêu địa chỉ → người kiểm phần quyết định.
4. **Đạt khi:** trên tệp mẫu tỷ lệ đúng đủ dùng; không kết luận nào thiếu địa chỉ.
5. **Bàn giao:** nhật ký lệnh, phiên bản công cụ.
6. **Theo dõi:** loại câu agent hay đoán.

**Hay hỏng:** lệnh giấu trong chuỗi chữ của tệp độc hại được agent làm theo; gửi tệp mật lên dịch vụ ngoài; dùng để dựng lại sản phẩm người khác, như khả năng mà [storytold/craft-anything](../01-ai-coding-agents/README.md#3m-hồ-sơ-storytoldcraft-anything-craft-anything-engine-dịch-ngược-bằng-rust--coding-agent-dựng-lại-website-app-game-ảnh-readme-người-dùng-gửi-đọc-mã-3112026) quảng bá, khi chưa hỏi luật sư.

**Cần người quyết:** phạm vi pháp lý trước khi bắt đầu.

## Nguồn và giới hạn

OPA, Cedar, Gatekeeper, Kyverno, OSPS Baseline, SLSA 1.2 và README của ASVS đọc ngày 27/12/2026. README của ASVS không định nghĩa ba cấp nên trang này không tóm tắt chúng. Các mốc 20–30 mục, 1–2 tuần là đề xuất.

Vài mục trong `checklist` thuộc việc khác: loudness và motion ở [motion, video](02-motion-video-chi-tiet.md), SLO ở [devops mục 13](11-devops-chi-tiet.md#13-cảnh-báo-và-slo), ADR ở [tài liệu mục 5](16-docs-chi-tiet.md#5-giải-thích-và-ghi-quyết-định). Chi tiết: [mục 09](../09-engineering-checklists/README.md), [mục 12](../12-ai-security-guardrails/README.md).
