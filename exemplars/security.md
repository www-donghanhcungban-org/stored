<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Bảo mật và chuỗi cung ứng (16 mẫu)

Mẫu hướng dẫn, tiêu chuẩn và công cụ bảo mật để agent viết và rà mã an toàn. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Trivy secret scanner: quét luồng có chồng lấn, lọc từ khoá Aho-Corasick và allow-rule (10/10)

**Là khuôn chuẩn cho:** Khuôn bộ quét bí mật hiệu năng cao trong công cụ lớn: quét theo khối có chồng lấn, lọc quy tắc bằng từ khoá trước regex, bỏ qua đường dẫn nhiễu và che bí mật khi in.

[liên kết](https://github.com/aquasecurity/trivy/tree/d44b6ba48c7fcb34d97fb7e79295697a1aab8678/pkg/fanal/secret) · `aquasecurity/trivy` · license: Apache-2.0 (LICENSE) · ★ 41.012 (2026-12-18) · đọc mã tại `d44b6ba4`

Hồ sơ đầy đủ trong kho: [trivy](../12-ai-security-guardrails/README.md#ch-trivy).

**Vì sao hay:**

- scanner.go đặt hằng có lý do ngay trên đầu: DefaultBufferSize = 64 \* 1024 và DefaultOverlap = 4096, chú thích rằng chồng lấn 4 KB đủ cho khoá RSA 4096-bit nên bí mật nằm ngang ranh giới khối không bị bỏ sót.
- keyword.go dựng chỉ mục Aho-Corasick trên từ khoá của mọi rule (bảng chuyển 256 mục mỗi trạng thái, không dùng failure link), rule có từ khoá không phải ASCII bị loại khỏi chỉ mục và chạy trên mọi khối; builtin-rules.go có hơn 100 rule với Keywords như "ghp\_" hoặc "AKIA".
- builtin-allow-rules.go liệt kê allow-rule theo ID và mô tả (dist-info, tests, examples, vendor, markdown...), mỗi cái có chú thích lý do hoặc issue; defaultSkipPatterns bỏ .git, node\_modules và các file lock/nhị phân.
- censorLocation thay vùng khớp bằng '\*' trước khi sinh finding nên đoạn mã trong báo cáo không lộ bí mật; scanner\_test.go (hơn 2800 dòng) có cả TestSecretScanner và TestSecretScannerWithStreaming cùng thư mục testdata các mẫu theo nhà cung cấp.

**Học được:**

- Quét luồng theo khối cố định có chồng lấn lớn hơn bí mật dài nhất, ghi lý do con số ngay chỗ khai báo.
- Dùng từ khoá rẻ để loại rule trước khi chạy regex đắt.
- Allow-rule có ID, mô tả và nguồn gốc lý do; ngoại lệ không im lặng.
- Che giá trị bí mật trong mọi đầu ra, test cả đường quét luồng lẫn quét nguyên khối.

**Cách áp dụng:** Đọc pkg/fanal/secret/scanner.go (hằng, Rule, censorLocation), keyword.go, builtin-allow-rules.go rồi một cặp testdata trong thư mục testdata. Áp khuôn khi viết bộ quét bí mật/PII hoặc linter văn bản lớn cần hiệu năng.

**Tránh/giới hạn:** Đã có mẫu khác của Trivy (nguyên tắc và golden file); mẫu này chỉ về bộ quét bí mật. Trivy có thương hiệu Aqua và thư mục brand/ — không sao chép logo. Danh sách rule/regex nên kiểm lại với định dạng token hiện hành (chưa xác minh). Chưa đọc phần gộp findings giữa các khối.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `pkg/fanal/secret/scanner.go`, `pkg/fanal/secret/keyword.go`, `pkg/fanal/secret/builtin-allow-rules.go`, `pkg/fanal/secret/builtin-rules.go`, `pkg/fanal/secret/scanner_test.go`.

Nguồn ghim: [pkg/fanal/secret/scanner.go](<https://github.com/aquasecurity/trivy/blob/d44b6ba48c7fcb34d97fb7e79295697a1aab8678/pkg/fanal/secret/scanner.go>), [pkg/fanal/secret/keyword.go](<https://github.com/aquasecurity/trivy/blob/d44b6ba48c7fcb34d97fb7e79295697a1aab8678/pkg/fanal/secret/keyword.go>), [pkg/fanal/secret/builtin-allow-rules.go](<https://github.com/aquasecurity/trivy/blob/d44b6ba48c7fcb34d97fb7e79295697a1aab8678/pkg/fanal/secret/builtin-allow-rules.go>).

## Trivy: nguyên tắc dự án + kiểm thử tích hợp bằng golden file (10/10)

**Là khuôn chuẩn cho:** Khuôn quản trị công cụ bảo mật: nguyên tắc từ chối tính năng, quy tắc review PR, và chiến lược golden file một-nguồn-chính.

[liên kết](https://github.com/aquasecurity/trivy/blob/d44b6ba48c7fcb34d97fb7e79295697a1aab8678/integration/README.md) · `aquasecurity/trivy` · license: Apache-2.0 (LICENSE đã đọc) · ★ 41.012 (2026-12-18) · đọc mã tại `d44b6ba4`

Hồ sơ đầy đủ trong kho: [trivy](../12-ai-security-guardrails/README.md#ch-trivy).

**Vì sao hay:**

- docs/community/principles.md nêu 5 nguyên tắc cốt lõi (phân tích tĩnh, một binary không phụ thuộc, không cần cài đặt, tập trung bảo mật, phát hiện trạng thái không chủ ý) và mục 'Out of Scope Features' để từ chối đề xuất.
- integration/README.md: golden file ở integration/testdata/\*.golden (104 tệp thấy trong clone); mỗi golden chỉ một test chính cập nhật (nhận biết bằng chú thích `override: nil`), test dùng lại thì `t.Skipf` khi có cờ -update.
- Giải thích vì sao: nếu nhiều test cùng ghi một golden, đầu ra đổi theo test chạy cuối và golden mất ổn định.
- docs/community/maintainer/pr-review.md: mọi thay đổi qua PR, cần CODEOWNER của từng miền bị ảnh hưởng, tác giả bấm merge sau khi đủ duyệt, ngoại lệ hotfix.
- .github/workflows/semantic-pr.yaml kiểm tiêu đề PR bằng danh sách VALID\_TYPES và VALID\_SCOPES chia theo nhóm (scanner, target...).

**Học được:**

- Viết nguyên tắc và danh sách ngoài phạm vi để agent/người đóng góp tự lọc đề xuất.
- Mỗi golden file có đúng một test nguồn; test khác chỉ đọc.
- Quy tắc duyệt theo miền sở hữu.
- Cổng tiêu đề PR bằng workflow, danh sách scope là dữ liệu.

**Cách áp dụng:** Đọc docs/community/principles.md, integration/README.md (phần Golden File Management), rồi pr-review.md. Bắt chước cho công cụ CLI có đầu ra ổn định cần test golden.

**Tránh/giới hạn:** Thư mục brand/ và logo Aqua/Trivy là nhãn hiệu, không sao chép. Chưa chạy mage/go test. Chỉ đọc 50 dòng đầu semantic-pr.yaml.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `docs/community/principles.md`, `integration/README.md`, `docs/community/maintainer/pr-review.md`, `.github/workflows/semantic-pr.yaml`.

Nguồn ghim: [docs/community/principles.md](<https://github.com/aquasecurity/trivy/blob/d44b6ba48c7fcb34d97fb7e79295697a1aab8678/docs/community/principles.md>), [integration/README.md](<https://github.com/aquasecurity/trivy/blob/d44b6ba48c7fcb34d97fb7e79295697a1aab8678/integration/README.md>), [docs/community/maintainer/pr-review.md](<https://github.com/aquasecurity/trivy/blob/d44b6ba48c7fcb34d97fb7e79295697a1aab8678/docs/community/maintainer/pr-review.md>), [.github/workflows/semantic-pr.yaml](<https://github.com/aquasecurity/trivy/blob/d44b6ba48c7fcb34d97fb7e79295697a1aab8678/.github/workflows/semantic-pr.yaml>).

## Gitleaks: luật phát hiện bí mật sinh từ Go, bắt buộc có ca đúng/sai (10/10)

**Là khuôn chuẩn cho:** Khuôn định nghĩa luật quét bí mật bằng mã: mỗi luật tự kiểm true/false positive khi sinh cấu hình TOML.

[liên kết](https://github.com/gitleaks/gitleaks/blob/5f6ec56cfa6f8c67648d863582c7ae2f206d5c1c/CONTRIBUTING.md) · `gitleaks/gitleaks` · license: MIT (LICENSE đã đọc: Copyright 2019 Zachary Rice) · ★ 31.931 (2026-12-18) · đọc mã tại `5f6ec56c`

Hồ sơ đầy đủ trong kho: [gitleaks](../12-ai-security-guardrails/README.md#ch-gitleaks).

**Vì sao hay:**

- cmd/generate/config/rules/ có 132 tệp mỗi nhà cung cấp; mỗi hàm luật gồm RuleID, Description, Regex, Keywords rồi `utils.Validate(r, tps, fps)`.
- cmd/generate/config/utils/validate.go: Validate dừng chương trình (logging.Fatal) nếu một true positive không bị regex bắt hoặc một false positive bị bắt, nên sinh cấu hình thất bại khi luật sai.
- rules/anthropic.go có ca false positive có chủ đích: khoá quá ngắn, sai hậu tố, sai tiền tố (admin key so với API key).
- utils/generate.go gom hằng số ranh giới (secretPrefixUnique, secretSuffix, identifierPrefix) dùng lại giữa luật: GenerateUniqueTokenRegex cho token tiền tố đủ riêng, GenerateSemiGenericRegex cần định danh.
- config/gitleaks.toml có đầu tệp 'auto-generated. Do not edit manually'; CONTRIBUTING.md quy trình thêm luật: tạo file rule, thêm vào main.go (xếp theo thứ tự chữ cái), chạy `make config/gitleaks.toml` (222 khối [[rules]]).

**Học được:**

- Luật bí mật là mã sinh ra cấu hình, không viết TOML tay.
- Bắt buộc ca true positive và false positive, thất bại khi lệch.
- Quy tắc chọn hàm sinh regex theo độ riêng của tiền tố.
- Từ khoá tiền lọc song song với định danh trong regex.

**Cách áp dụng:** Đọc CONTRIBUTING.md (Adding new Gitleaks rules), utils/validate.go, rules/anthropic.go, rồi utils/generate.go. Bắt chước cho bộ luật lint/quét bất kỳ cần sinh cấu hình + kiểm tự động.

**Tránh/giới hạn:** Chuỗi 'khoá' trong tps/fps là mẫu giả, không dùng làm dữ liệu thật. Regex theo dịch vụ có thể lỗi thời, tự kiểm. Tệp utils ghi 'không đảm bảo ổn định API'. Chưa chạy `make` hay go test; số 222 và 132 do đếm bằng đọc.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `CONTRIBUTING.md`, `cmd/generate/config/utils/validate.go`, `cmd/generate/config/rules/anthropic.go`, `cmd/generate/config/utils/generate.go`, `config/gitleaks.toml`.

Nguồn ghim: [CONTRIBUTING.md](<https://github.com/gitleaks/gitleaks/blob/5f6ec56cfa6f8c67648d863582c7ae2f206d5c1c/CONTRIBUTING.md>), [cmd/generate/config/utils/validate.go](<https://github.com/gitleaks/gitleaks/blob/5f6ec56cfa6f8c67648d863582c7ae2f206d5c1c/cmd/generate/config/utils/validate.go>), [cmd/generate/config/rules/anthropic.go](<https://github.com/gitleaks/gitleaks/blob/5f6ec56cfa6f8c67648d863582c7ae2f206d5c1c/cmd/generate/config/rules/anthropic.go>), [cmd/generate/config/utils/generate.go](<https://github.com/gitleaks/gitleaks/blob/5f6ec56cfa6f8c67648d863582c7ae2f206d5c1c/cmd/generate/config/utils/generate.go>), [config/gitleaks.toml](<https://github.com/gitleaks/gitleaks/blob/5f6ec56cfa6f8c67648d863582c7ae2f206d5c1c/config/gitleaks.toml>).

## OWASP Cheat Sheet Series: luật viết và luật cho agent AI (9/10)

**Là khuôn chuẩn cho:** Khuôn viết tài liệu bảo mật ngắn, có chính kiến, có trích dẫn kiểm được, kèm bộ luật cho agent AI đóng góp.

[liên kết](https://github.com/OWASP/CheatSheetSeries/blob/ad0e0e691f66a6cfb85f6146ce51174e770ceefc/AGENTS.md) · `OWASP/CheatSheetSeries` · license: CC-BY-SA-4.0 (LICENSE.md trong repo; ShareAlike) · ★ 34.531 (2026-12-18) · đọc mã tại `ad0e0e69`

Hồ sơ đầy đủ trong kho: [owasp-cheatsheetseries](../09-engineering-checklists/README.md#ch-owasp-cheatsheetseries).

**Vì sao hay:**

- AGENTS.md ghi cổng bằng số: giới hạn cứng 3 cheat sheet và 1500 dòng thêm ròng mỗi PR, và mỗi mục H2 mới phải có ít nhất một trích dẫn inline (CI citation-check).
- AGENTS.md cấm bịa URL và buộc phải đã đọc nguồn trước khi trích, kèm hậu quả (PR bị revert), vừa là luật cho agent vừa kiểm được.
- GUIDELINE.md định cấu trúc cố định Introduction, các mục chính (3-6), '## References' đứng cuối, và ưu tiên kiến trúc hơn code theo ví dụ trước/sau.
- cheatsheets/Password\_Storage\_Cheat\_Sheet.md mở bằng danh sách khuyến nghị có tham số cụ thể (Argon2id tối thiểu 19 MiB bộ nhớ, 2 vòng lặp) rồi mới giải thích, nên đọc xong phần đầu là làm được.

**Học được:**

- Đặt luật nội dung thành ngưỡng đếm được và cổng CI (số dòng, số trích dẫn mỗi mục), không chỉ lời dặn.
- Mở bài bằng tóm tắt hành động có tham số cụ thể; phần nền và giải thích đặt sau.
- Mỗi mối đe dọa đi kèm biện pháp, nói rõ biện pháp bảo vệ và không bảo vệ khỏi gì.
- Viết AGENTS.md theo kiểu 'luật bị đóng PR nếu vi phạm', nêu lỗi hay gặp nhất của AI (nguồn bịa, nội dung dài dòng).

**Cách áp dụng:** Đọc AGENTS.md trước, rồi GUIDELINE.md và một cheat sheet mẫu như Password\_Storage\_Cheat\_Sheet.md. Dùng khuôn này cho tài liệu hướng dẫn bảo mật nội bộ hoặc file AGENTS.md của kho có nhiều người đóng góp.

**Tránh/giới hạn:** CC-BY-SA-4.0 (ShareAlike): không chép nội dung cheat sheet, chỉ học khuôn và cách đặt luật. Không dùng logo/nhãn hiệu OWASP. Các tham số cụ thể (19 MiB...) có thể đã đổi, phải xác minh lại với nguồn gốc trước khi dùng. Chưa kiểm các workflow CI thực thi luật.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `AGENTS.md`, `GUIDELINE.md`, `cheatsheets/Password_Storage_Cheat_Sheet.md`.

Nguồn ghim: [AGENTS.md](<https://github.com/OWASP/CheatSheetSeries/blob/ad0e0e691f66a6cfb85f6146ce51174e770ceefc/AGENTS.md>), [GUIDELINE.md](<https://github.com/OWASP/CheatSheetSeries/blob/ad0e0e691f66a6cfb85f6146ce51174e770ceefc/GUIDELINE.md>), [cheatsheets/Password\_Storage\_Cheat\_Sheet.md](<https://github.com/OWASP/CheatSheetSeries/blob/ad0e0e691f66a6cfb85f6146ce51174e770ceefc/cheatsheets/Password_Storage_Cheat_Sheet.md>).

## TruffleHog: hợp đồng detector bí mật (chỉ để học cách viết) (9/10)

**Là khuôn chuẩn cho:** Khuôn viết bộ phát hiện bí mật: giao diện tối thiểu, tiền lọc từ khoá, xác minh không phá huỷ, phân biệt lỗi xác định và bất định.

[liên kết](https://github.com/trufflesecurity/trufflehog/blob/1b6c76a75e7c73c7b84fab503cc15fe4d3b1a821/hack/docs/Adding_Detectors_external.md) · `trufflesecurity/trufflehog` · license: AGPL-3.0 (LICENSE đã đọc: GNU Affero General Public License v3). Copyleft mạnh, không thuộc nhóm dễ dãi · ★ 30.180 (2026-12-18) · đọc mã tại `1b6c76a7`

Hồ sơ đầy đủ trong kho: [trufflehog](../12-ai-security-guardrails/README.md#ch-trufflehog).

**Vì sao hay:**

- pkg/detectors/detectors.go định nghĩa giao diện Detector gồm FromData, Keywords, Type, Description; ghi rõ FromData có thể gọi đồng thời nên không sửa trạng thái chung.
- pkg/detectors/stripe/stripe.go (84 dòng): regex bám tiền tố `[rs]k_live_`, Keywords() chỉ `k_live` để tiền lọc, xác minh qua GET /v1/charges bằng common.SaneHttpClient, có `var _ detectors.Detector = (*Scanner)(nil)` kiểm giao diện lúc biên dịch.
- stripe\_test.go có ca hợp lệ và không hợp lệ (invalidPattern đổi ký tự đầu thành ?) và kiểm cả bước tiền lọc Aho-Corasick.
- Tài liệu Adding\_Detectors\_external.md: 'High rates of false positives are not accepted'; xác minh phải trả lỗi chỉ cho lỗi bất định (mạng, phản hồi lạ), không trả cho khoá sai.
- hack/semgrep-rules/detectors.yaml cấm in/log trong detector; phần SecretParts quy ước khoá 'key' hoặc khoá snake\_case mô tả từng phần.

**Học được:**

- Detector = regex chặt + từ khoá tiền lọc + xác minh chỉ-đọc.
- Phân biệt lỗi xác định/bất định khi xác minh.
- Mỗi detector có test ca hợp lệ/không hợp lệ đi qua cả tiền lọc.
- Cấm in/log trong detector bằng luật semgrep.

**Cách áp dụng:** Đọc Adding\_Detectors\_external.md, detectors.go (giao diện), rồi stripe.go cùng stripe\_test.go. Chỉ học ý tưởng và tự viết lại từ đầu cho công cụ quét bí mật của mình.

**Tránh/giới hạn:** AGPL-3.0: copyleft mạnh (kể cả dùng qua mạng). Không chép mã, regex hay test của repo vào dự án khác; chỉ học khuôn. Không chạy xác minh với khoá thật. Chưa chạy mã/test. Ví dụ khoá trong test là chuỗi giả.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `hack/docs/Adding_Detectors_external.md`, `pkg/detectors/detectors.go`, `pkg/detectors/stripe/stripe.go`, `pkg/detectors/stripe/stripe_test.go`, `hack/semgrep-rules/detectors.yaml`, `LICENSE`.

Nguồn ghim: [hack/docs/Adding\_Detectors\_external.md](<https://github.com/trufflesecurity/trufflehog/blob/1b6c76a75e7c73c7b84fab503cc15fe4d3b1a821/hack/docs/Adding_Detectors_external.md>), [pkg/detectors/detectors.go](<https://github.com/trufflesecurity/trufflehog/blob/1b6c76a75e7c73c7b84fab503cc15fe4d3b1a821/pkg/detectors/detectors.go>), [pkg/detectors/stripe/stripe.go](<https://github.com/trufflesecurity/trufflehog/blob/1b6c76a75e7c73c7b84fab503cc15fe4d3b1a821/pkg/detectors/stripe/stripe.go>), [pkg/detectors/stripe/stripe\_test.go](<https://github.com/trufflesecurity/trufflehog/blob/1b6c76a75e7c73c7b84fab503cc15fe4d3b1a821/pkg/detectors/stripe/stripe_test.go>), [hack/semgrep-rules/detectors.yaml](<https://github.com/trufflesecurity/trufflehog/blob/1b6c76a75e7c73c7b84fab503cc15fe4d3b1a821/hack/semgrep-rules/detectors.yaml>).

## Nuclei templates: hướng dẫn matcher mạnh/yếu và CI bắt matcher yếu bằng honeypot (9/10)

**Là khuôn chuẩn cho:** Khuôn viết và duyệt template dò lỗ hổng sao cho ít dương tính giả: hướng dẫn matcher nhiều lớp cộng cổng CI tự chạy template mới lên một mục tiêu honeypot.

[liên kết](https://github.com/projectdiscovery/nuclei-templates) · `projectdiscovery/nuclei-templates` · license: MIT (LICENSE.md, Copyright 2025 ProjectDiscovery, Inc.) · ★ 13.579 (2026-12-18) · đọc mã tại `e971897c`

**Vì sao hay:**

- TEMPLATE-REVIEW-GUIDE.md (440 dòng) có hẳn mục 'Weak Matchers' với ví dụ xấu (từ khoá 'admin', 'login') và mục 'Multi-Layer Verification Strategy' gồm 3 lớp: nhận diện ứng dụng, xác nhận dải phiên bản, bằng chứng khai thác.
- Danh mục kiểm thử bắt buộc ghi rõ 'Test against 3+ non-vulnerable similar applications', nghĩa là ca âm tính nằm trong tiêu chí duyệt chứ không chỉ ca dương tính.
- tests.yml có job weak-matcher-checks với HONEYPOT\_URL 'http://honey.scanme.sh'; weak-matcher-checks.sh chạy các template thay đổi lên honeypot và nếu có bất kỳ kết quả nào thì bình luận cảnh báo 'Weak matcher detected' kèm ID template.
- Template thật (http/cves/2024/CVE-2024-4577.yaml) có khối classification (cvss-score, cwe-id CWE-78, epss), metadata truy vấn tìm tài sản, remediation, và matcher dựa trên md5 của chuỗi riêng thay vì dấu hiệu chung chung.

**Học được:**

- Chứng minh khai thác bằng giá trị tính toán duy nhất (md5 của chuỗi gắn CVE) thay vì khớp từ khoá phổ biến.
- Thêm cổng tự động chạy công cụ lên một đích cố ý 'trả lời mọi thứ' để phát hiện quy tắc quá lỏng trước khi gộp.
- Chuẩn hoá khối metadata/classification cho từng phát hiện (mức độ, CWE, tham chiếu) để tra cứu và xếp hạng.
- Quy trình duyệt có checklist bắt buộc và hướng dẫn tạo template riêng, tách vai tác giả và người duyệt.

**Cách áp dụng:** Đọc TEMPLATE-REVIEW-GUIDE.md phần Matcher Quality Framework, rồi .github/scripts/weak-matcher-checks.sh và job tương ứng trong tests.yml. Bắt chước ý tưởng honeypot khi dự án có bộ luật phát hiện (WAF rule, SAST rule, scanner nội bộ) cần cổng chống dương tính giả.

**Tránh/giới hạn:** Đây là kho template tấn công/dò quét: chỉ dùng cho hệ thống mình được phép kiểm thử. Không chạy payload lên đích không được uỷ quyền. Template ký số (dòng '# digest:') gắn với khoá của ProjectDiscovery, không tự chép. Script weak-matcher-checks.sh dùng eval với biến môi trường, đừng bắt chước cách nối chuỗi đó.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `TEMPLATE-REVIEW-GUIDE.md`, `TEMPLATE-CREATION-GUIDE.md`, `.github/scripts/weak-matcher-checks.sh`, `.github/workflows/tests.yml`, `http/cves/2024/CVE-2024-4577.yaml`, `LICENSE.md`.

Nguồn ghim: [TEMPLATE-REVIEW-GUIDE.md](<https://github.com/projectdiscovery/nuclei-templates/blob/e971897cb180df8a5f26147f1ff3b52d9091c0e0/TEMPLATE-REVIEW-GUIDE.md>), [.github/scripts/weak-matcher-checks.sh](<https://github.com/projectdiscovery/nuclei-templates/blob/e971897cb180df8a5f26147f1ff3b52d9091c0e0/.github/scripts/weak-matcher-checks.sh>), [.github/workflows/tests.yml](<https://github.com/projectdiscovery/nuclei-templates/blob/e971897cb180df8a5f26147f1ff3b52d9091c0e0/.github/workflows/tests.yml>), [http/cves/2024/CVE-2024-4577.yaml](<https://github.com/projectdiscovery/nuclei-templates/blob/e971897cb180df8a5f26147f1ff3b52d9091c0e0/http/cves/2024/CVE-2024-4577.yaml>).

## osv-scanner: workflow CI quyền tối thiểu, ghim SHA, zizmor và cassette cập nhật tự động (9/10)

**Là khuôn chuẩn cho:** Khuôn cấu hình GitHub Actions an toàn cho một công cụ bảo mật: quyền rỗng mặc định, mọi action ghim SHA, quét workflow bằng zizmor, test ghi lại phản hồi mạng (cassette) cập nhật có người duyệt.

[liên kết](https://github.com/google/osv-scanner/tree/b5292fe571d91ff2d0d048dc1650b14c48f3e32f/.github/workflows) · `google/osv-scanner` · license: Apache-2.0 (LICENSE) · ★ 11.822 (2026-12-18) · đọc mã tại `b5292fe5`

Hồ sơ đầy đủ trong kho: [osv-scanner](../12-ai-security-guardrails/README.md#ch-osv-scanner).

**Vì sao hay:**

- Các workflow đặt 'permissions: {}' ở cấp file (zizmor.yml, cassettes.yml, tests.yml) kèm chú thích rằng quyền cấp riêng từng job, rồi mỗi job khai đúng quyền cần (ví dụ cassettes.yml chỉ job update có contents/actions/pull-requests write).
- Đếm trong .github/workflows có 79 dòng 'uses: ...@<40 ký tự hex>' (ghim SHA, kèm chú thích phiên bản như '# v7.0.1') và chỉ 1 chỗ dùng tag; checkout luôn có 'persist-credentials: false' (có 8 lần chỉ trong prerelease-check.yml).
- zizmor.yml chạy trên mọi PR sửa .github/workflows/\*\* và đẩy kết quả lên security-events; .github/zizmor.yml chỉ ngoại lệ đúng một quy tắc cache-poisoning cho đúng một file (checks.yml) nên ngoại lệ có thể kiểm.
- cassettes.yml chạy hằng đêm với TEST\_VCR\_MODE: recordonly và UPDATE\_SNAPS: always, rồi mở PR 'test: update cassettes' có thông điệp yêu cầu người xem khác biệt; test thường chạy phát lại nên không phụ thuộc mạng.
- AGENTS.md (98 dòng) quy định agent đóng góp theo luồng 'Issue Assignment -> Pull Request' và không có quyền merge hoặc vượt cổng kiểm.

**Học được:**

- Mặc định 'permissions: {}' rồi cấp theo job; ghim action theo SHA đầy đủ và ghi phiên bản trong chú thích để Renovate/Dependabot cập nhật.
- Chạy công cụ phân tích workflow (zizmor) như một bước CI có đường ngoại lệ hẹp, ghi trong file cấu hình.
- Test phụ thuộc dịch vụ ngoài dùng cassette ghi/phát lại; việc ghi lại chạy theo lịch và đi qua PR để người duyệt thay đổi dữ liệu ngoài.
- Workflow cũ đã bỏ vẫn giữ lại dưới dạng stub báo ngừng hỗ trợ (osv-scanner-reusable-pr.yml) để người dùng cũ nhận thông báo rõ.

**Cách áp dụng:** Đọc zizmor.yml, cassettes.yml, tests.yml và .github/zizmor.yml. Áp khung quyền rỗng + ghim SHA + persist-credentials false cho mọi repo mới; thêm job zizmor khi dự án có workflow.

**Tránh/giới hạn:** Các phiên bản action và SHA ghim đã cũ theo thời điểm clone: phải tra lại phiên bản mới (chưa xác minh). Cassette chứa dữ liệu thật từ dịch vụ công khai; đừng ghi cassette có token. Tên bot và token PR\_TOKEN\_BOT là của dự án Google, không sao chép. Chưa đọc hết các workflow phát hành (goreleaser).

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `.github/workflows/zizmor.yml`, `.github/zizmor.yml`, `.github/workflows/cassettes.yml`, `.github/workflows/tests.yml`, `.github/workflows/osv-scanner-reusable-pr.yml`, `AGENTS.md`.

Nguồn ghim: [.github/workflows/zizmor.yml](<https://github.com/google/osv-scanner/blob/b5292fe571d91ff2d0d048dc1650b14c48f3e32f/.github/workflows/zizmor.yml>), [.github/zizmor.yml](<https://github.com/google/osv-scanner/blob/b5292fe571d91ff2d0d048dc1650b14c48f3e32f/.github/zizmor.yml>), [.github/workflows/cassettes.yml](<https://github.com/google/osv-scanner/blob/b5292fe571d91ff2d0d048dc1650b14c48f3e32f/.github/workflows/cassettes.yml>), [.github/workflows/tests.yml](<https://github.com/google/osv-scanner/blob/b5292fe571d91ff2d0d048dc1650b14c48f3e32f/.github/workflows/tests.yml>), [AGENTS.md](<https://github.com/google/osv-scanner/blob/b5292fe571d91ff2d0d048dc1650b14c48f3e32f/AGENTS.md>).

## Syft: cataloger SBOM theo glob, metadata năng lực sinh tự động và fuzz mọi parser (9/10)

**Là khuôn chuẩn cho:** Khuôn thêm một bộ nhận diện gói (cataloger) cho công cụ SBOM: khai parser theo glob, bảng năng lực tách phần tự sinh/phần tay, và bài fuzz giới hạn tài nguyên cho mọi parser.

[liên kết](https://github.com/anchore/syft/tree/6b7b3655fb71da19e737c16a159809062c90ad65/syft/pkg/cataloger) · `anchore/syft` · license: Apache-2.0 (LICENSE) · ★ 10.091 (2026-12-18) · đọc mã tại `6b7b3655`

Hồ sơ đầy đủ trong kho: [syft](../12-ai-security-guardrails/README.md#ch-syft).

**Vì sao hay:**

- githubactions/cataloger.go khai cataloger trong vài dòng: generic.NewCataloger(...).WithParserByGlobs(parseWorkflowForActionUsage, "\*\*/.github/workflows/\*.yaml", ...), nên thêm hệ sinh thái mới là thêm tên, hàm parser và glob.
- githubactions/capabilities.yaml phân biệt rõ trường '# AUTO-GENERATED' (nguồn, selectors, glob phát hiện, kiểu metadata, purl) với '# MANUAL - preserved across regeneration' (license, dependency.depth, package\_manager.\*), nên sinh lại không xoá phần người điền.
- parsers\_fuzz\_test.go (401 dòng) fuzz mọi parser với giới hạn đặt tên rõ: fuzzTimeout = 10 giây, fuzzHangSlack 5 giây, fuzzAllocBase 256 MiB, tối đa 8 seed mỗi hàm và 256 KiB mỗi seed; mục tiêu là bắt đầu vào làm chạy hàng giây hoặc hàng trăm MB.
- Các cataloger mỗi cái có test riêng, thư mục testdata và dùng helper chung internal/pkgtest (test\_generic\_parser.go, observing\_resolver.go).

**Học được:**

- Đăng ký bộ phân tích theo cặp (parser, glob) trong một chuỗi gọi ngắn, khai báo thay vì viết vòng lặp quét.
- Tách metadata tự sinh khỏi metadata viết tay bằng chú thích cố định trong cùng file để công cụ sinh lại an toàn.
- Parser xử lý đầu vào không tin cậy phải được fuzz với trần thời gian/bộ nhớ có tên và lý do.
- Dùng helper test chung để mọi parser được kiểm theo cùng một cách.

**Cách áp dụng:** Đọc githubactions/cataloger.go, capabilities.yaml, rồi syft/pkg/cataloger/parsers\_fuzz\_test.go. Áp cho công cụ nào đọc file định dạng từ ngoài (SBOM, lockfile, cấu hình): khai parser theo glob, sinh bảng năng lực, fuzz có trần tài nguyên.

**Tránh/giới hạn:** Syft có DCO/CLA và mã lớn; chưa đọc phần sinh capabilities (internal/capabilities) và định dạng đầu ra SPDX/CycloneDX. Fuzz test này phụ thuộc cấu trúc nội bộ của Syft, chỉ học nguyên tắc giới hạn tài nguyên. Không sao chép logo/tên Anchore.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `syft/pkg/cataloger/githubactions/cataloger.go`, `syft/pkg/cataloger/githubactions/capabilities.yaml`, `syft/pkg/cataloger/parsers_fuzz_test.go`, `syft/pkg/cataloger/generic/cataloger.go`.

Nguồn ghim: [syft/pkg/cataloger/githubactions/cataloger.go](<https://github.com/anchore/syft/blob/6b7b3655fb71da19e737c16a159809062c90ad65/syft/pkg/cataloger/githubactions/cataloger.go>), [syft/pkg/cataloger/githubactions/capabilities.yaml](<https://github.com/anchore/syft/blob/6b7b3655fb71da19e737c16a159809062c90ad65/syft/pkg/cataloger/githubactions/capabilities.yaml>), [syft/pkg/cataloger/parsers\_fuzz\_test.go](<https://github.com/anchore/syft/blob/6b7b3655fb71da19e737c16a159809062c90ad65/syft/pkg/cataloger/parsers_fuzz_test.go>).

## Checkov: chính sách IaC viết bằng Python và YAML đồ thị, test theo ví dụ pass/fail (9/10)

**Là khuôn chuẩn cho:** Khuôn viết một kiểm tra bảo mật cho hạ tầng như mã: lớp nhỏ khai ID/nguồn lực, hoặc YAML khai điều kiện trên đồ thị tài nguyên, đi kèm thư mục ví dụ và expected.

[liên kết](https://github.com/bridgecrewio/checkov) · `bridgecrewio/checkov` · license: Apache-2.0 (LICENSE) · ★ 9.233 (2026-12-18) · đọc mã tại `cff67cf3`

Hồ sơ đầy đủ trong kho: [checkov](../31-software-supply-chain-security/README.md#n2-checkov).

**Vì sao hay:**

- checkov/terraform/checks/resource/aws/RDSEncryption.py chỉ 17 dòng: khai id CKV\_AWS\_16, supported\_resources aws\_db\_instance, categories ENCRYPTION và get\_inspected\_key trả 'storage\_encrypted'; logic so sánh nằm ở lớp nền BaseResourceValueCheck.
- Thư mục aws chứa 366 file check Python cùng một khuôn; mỗi check có test\_<Tên>.py và thư mục example\_<Tên>/main.tf; test\_RDSEncryption.py khẳng định cả tập tài nguyên đạt và trượt (1 passed, 2 failed, 0 parsing\_errors).
- Với điều kiện liên quan nhiều tài nguyên, graph\_checks/aws có 80 file YAML (ALBRedirectsHTTPToHTTPS.yaml dùng cond\_type connection/attribute và and/or); kết quả kỳ vọng nằm ở tests/terraform/graph/checks/resources/ALBRedirectsHTTPToHTTPS/expected.yaml với danh sách pass và fail.
- docs/6.Contribution/Contribute Python-Based Policies.md nêu vị trí đặt file, mẫu code và yêu cầu test phải có cả ca PASSED lẫn FAILED.

**Học được:**

- Mỗi kiểm tra có ID ổn định (CKV\_\*) và tên mô tả trạng thái mong muốn ('Ensure ...').
- Một check = một file nhỏ + thư mục ví dụ Terraform + test khẳng định tập tài nguyên pass/fail chính xác.
- Tách kiểm tra theo thuộc tính (lớp nền) và kiểm tra theo quan hệ giữa tài nguyên (YAML đồ thị).
- Tài liệu đóng góp chỉ đường dẫn đặt file và mẫu test để agent thêm check mới nhất quán.

**Cách áp dụng:** Đọc RDSEncryption.py, tests/terraform/checks/resource/aws/test\_RDSEncryption.py cùng example\_RDSEncryption/main.tf, sau đó ALBRedirectsHTTPToHTTPS.yaml và expected.yaml. Dùng khuôn này cho bộ policy-as-code nội bộ (OPA/Rego, tflint tuỳ biến).

**Tránh/giới hạn:** Checkov có chức năng thương mại gắn với nền tảng Prisma Cloud; chỉ học phần mã nguồn mở. Số lượng check và ID có thể đổi theo thời gian. Chưa đọc phần runner/parser. Một số phần mã/chính sách có thể gắn nhãn hiệu Bridgecrew/Prisma, không sao chép.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `checkov/terraform/checks/resource/aws/RDSEncryption.py`, `tests/terraform/checks/resource/aws/test_RDSEncryption.py`, `tests/terraform/checks/resource/aws/example_RDSEncryption/main.tf`, `checkov/terraform/checks/graph_checks/aws/ALBRedirectsHTTPToHTTPS.yaml`, `tests/terraform/graph/checks/resources/ALBRedirectsHTTPToHTTPS/expected.yaml`, `docs/6.Contribution/Contribute Python-Based Policies.md`.

Nguồn ghim: [checkov/terraform/checks/resource/aws/RDSEncryption.py](<https://github.com/bridgecrewio/checkov/blob/cff67cf32c09a4d481a096b2b8e0d3ac8ef04f50/checkov/terraform/checks/resource/aws/RDSEncryption.py>), [tests/terraform/checks/resource/aws/test\_RDSEncryption.py](<https://github.com/bridgecrewio/checkov/blob/cff67cf32c09a4d481a096b2b8e0d3ac8ef04f50/tests/terraform/checks/resource/aws/test_RDSEncryption.py>), [checkov/terraform/checks/graph\_checks/aws/ALBRedirectsHTTPToHTTPS.yaml](<https://github.com/bridgecrewio/checkov/blob/cff67cf32c09a4d481a096b2b8e0d3ac8ef04f50/checkov/terraform/checks/graph_checks/aws/ALBRedirectsHTTPToHTTPS.yaml>), [tests/terraform/graph/checks/resources/ALBRedirectsHTTPToHTTPS/expected.yaml](<https://github.com/bridgecrewio/checkov/blob/cff67cf32c09a4d481a096b2b8e0d3ac8ef04f50/tests/terraform/graph/checks/resources/ALBRedirectsHTTPToHTTPS/expected.yaml>).

## detect-secrets: engine plugin quét bí mật, baseline không phụ thuộc số dòng (9/10)

**Là khuôn chuẩn cho:** Khuôn công cụ quét bí mật theo kiến trúc plugin với baseline để chấp nhận dần di sản, có thiết kế được ghi tài liệu và test phản chiếu cấu trúc mã.

[liên kết](https://github.com/Yelp/detect-secrets) · `Yelp/detect-secrets` · license: Apache-2.0 (LICENSE) · ★ 4.695 (2026-12-18) · đọc mã tại `5e141933`

**Vì sao hay:**

- docs/design.md (272 dòng) có sơ đồ thư mục và giải thích PotentialSecret: danh tính một phát hiện là băm của ba yếu tố (giá trị bí mật, đường dẫn file, plugin phát hiện), không gồm số dòng vì mã hay bị dịch chuyển.
- Baseline lưu hashed\_secret chứ không lưu bí mật, kèm is\_secret/is\_verified để người kiểm duyệt đánh dấu thật/giả; nhờ đó file baseline commit được an toàn.
- plugins/base.py định nghĩa BasePlugin (analyze\_string, verify) và RegexBasedDetector chỉ cần khai denylist; github\_token.py chỉ 16 dòng: secret\_type 'GitHub Token' và một regex theo tiền tố ghp/gho/ghu/ghs/ghr kèm tham chiếu bài đặc tả định dạng token của GitHub.
- tests/ phản chiếu bố cục mã (tests/plugins/\*\_test.py) và docs/plugins.md hướng dẫn tự viết plugin cục bộ qua trường path trong baseline.

**Học được:**

- Phân biệt danh tính phát hiện ổn định (không dùng số dòng) để baseline không vỡ khi mã dịch chuyển.
- Không bao giờ lưu giá trị bí mật vào artefact commit: chỉ lưu băm, loại, vị trí.
- Plugin mới = một lớp con nhỏ với regex + tài liệu nguồn của định dạng; lõi engine không đổi.
- Cho phép người dùng thêm plugin cục bộ để mở rộng mà không fork.

**Cách áp dụng:** Đọc docs/design.md và docs/plugins.md, rồi detect\_secrets/plugins/base.py và github\_token.py. Bắt chước mô hình baseline + plugin khi dự án cần cổng chặn bí mật nhưng phải chấp nhận hiện trạng cũ.

**Tránh/giới hạn:** Plugin dựa trên regex và entropy là heuristic, vẫn cần người audit; danh sách định dạng token có thể lỗi thời (chưa kiểm với định dạng token mới của nhà cung cấp). Công cụ có đối thủ mạnh hơn về xác minh bí mật (trufflehog) nên chỉ học kiến trúc.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `docs/design.md`, `docs/plugins.md`, `detect_secrets/plugins/base.py`, `detect_secrets/plugins/github_token.py`.

Nguồn ghim: [docs/design.md](<https://github.com/Yelp/detect-secrets/blob/5e141933554a0b74e7341841f318be21e895339c/docs/design.md>), [docs/plugins.md](<https://github.com/Yelp/detect-secrets/blob/5e141933554a0b74e7341841f318be21e895339c/docs/plugins.md>), [detect\_secrets/plugins/base.py](<https://github.com/Yelp/detect-secrets/blob/5e141933554a0b74e7341841f318be21e895339c/detect_secrets/plugins/base.py>), [detect\_secrets/plugins/github\_token.py](<https://github.com/Yelp/detect-secrets/blob/5e141933554a0b74e7341841f318be21e895339c/detect_secrets/plugins/github_token.py>).

## OWASP WSTG: khuôn bài kiểm thử bảo mật (ID, mục tiêu, cách test, khắc phục) (8/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn để viết một bài hướng dẫn kiểm thử bảo mật: mỗi bài có mã ID, mục tiêu đo được, bước test có lệnh chạy lại, và khắc phục.

[liên kết](https://github.com/OWASP/wstg/tree/c39716a00de34d8a2a5ee3e3aeab3898b359e403/template) · `OWASP/wstg` · license: CC-BY-SA-4.0 (LICENSE trong repo; ShareAlike, không phải license cho code) · ★ 10.707 (2026-12-18) · đọc mã tại `c39716a0`

Hồ sơ đầy đủ trong kho: [owasp-web-security-testing-guide](../09-engineering-checklists/README.md#ch-owasp-web-security-testing-guide).

**Vì sao hay:**

- template/999-Foo\_Testing/1-Testing\_for\_a\_Cat\_in\_a\_Box.md dùng thứ tự mục cố định (Summary, Test Objectives, How to Test, Related Test Cases, Remediation, Tools, References) và bảng ID mẫu WSTG-FOO-001, nên bài nào cũng tra được bằng mã.
- Bài thật 06-HTTP\_Strict\_Transport\_Security.md (ID WSTG-CONF-06) đặt ngưỡng cụ thể (max-age tối thiểu 31536000, khuyến nghị 63072000 khi preload) kèm lệnh curl chạy lại được, nên kết quả kiểm là pass hoặc fail.
- Cùng bài đó có mục Preload List Submission nêu rõ việc này khó đảo ngược và dặn không nộp domain của mục tiêu trong lúc đánh giá: ghi giới hạn đạo đức vào chính quy trình.
- style\_guide.md quy định đặt tên ảnh theo tiền tố chương, chú thích hình theo mẫu 'Figure <section>.<sub-section>-<position>: Caption Title' và thư mục chương đánh số hai chữ số, nên cấu trúc kiểm tra được bằng máy.

**Học được:**

- Mỗi phép kiểm có ID ổn định và cùng một bộ tiêu đề mục; mục tiêu viết thành câu kiểm chứng được.
- Mỗi bước test kèm lệnh hoặc dấu hiệu quan sát cụ thể (curl, giá trị header, ngưỡng), không chỉ mô tả chung.
- Luôn có mục khắc phục và mục tham chiếu chuẩn (RFC, MDN), tách phát hiện khỏi cách sửa.
- Ghi rõ hành động không đảo ngược hoặc ngoài phạm vi được phép ngay trong bài.

**Cách áp dụng:** Đọc template/999-Foo\_Testing/1-Testing\_for\_a\_Cat\_in\_a\_Box.md rồi một bài thật như 06-HTTP\_Strict\_Transport\_Security.md. Dùng khuôn mục, mã ID và cách nêu ngưỡng cho checklist kiểm thử bảo mật, runbook rà soát hoặc skill audit của dự án khác. Chỉ học khuôn, viết nội dung bằng lời của mình.

**Tránh/giới hạn:** Nội dung là CC-BY-SA-4.0 (ShareAlike): không chép đoạn văn hay ảnh, nếu dẫn lại phải ghi nguồn và giữ cùng giấy phép. Không sao chép logo OWASP, ảnh trong images/ hay font (nhãn hiệu/asset). Chưa kiểm số bài hay độ cập nhật từng bài. Chưa chạy các lệnh curl.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `template/999-Foo_Testing/1-Testing_for_a_Cat_in_a_Box.md`, `style_guide.md`, `document/06-Configuration_and_Deployment_Management/06-HTTP_Strict_Transport_Security.md`.

Nguồn ghim: [template/999-Foo\_Testing/1-Testing\_for\_a\_Cat\_in\_a\_Box.md](<https://github.com/OWASP/wstg/blob/c39716a00de34d8a2a5ee3e3aeab3898b359e403/template/999-Foo_Testing/1-Testing_for_a_Cat_in_a_Box.md>), [style\_guide.md](<https://github.com/OWASP/wstg/blob/c39716a00de34d8a2a5ee3e3aeab3898b359e403/style_guide.md>), [document/06-Configuration\_and\_Deployment\_Management/06-HTTP\_Strict\_Transport\_Security.md](<https://github.com/OWASP/wstg/blob/c39716a00de34d8a2a5ee3e3aeab3898b359e403/document/06-Configuration_and_Deployment_Management/06-HTTP_Strict_Transport_Security.md>).

## OWASP Top 10 (2025): khuôn một trang rủi ro và quy trình thu dữ liệu (8/10)

**Là khuôn chuẩn cho:** Khuôn viết tài liệu xếp hạng rủi ro bảo mật dựa trên dữ liệu: mỗi hạng mục cùng một bố cục cố định, số đo thật và kế hoạch thu thập dữ liệu công khai.

[liên kết](https://github.com/OWASP/Top10/tree/3a31f35346c3f4e90f350395124382fa53af2afe/2025) · `OWASP/Top10` · license: CC-BY-SA-4.0 (LICENSE, Creative Commons Attribution-ShareAlike 4.0 International Public License) · ★ 6.756 (2026-12-18) · đọc mã tại `3a31f353`

**Vì sao hay:**

- Mỗi trang rủi ro (2025/docs/en/A01\_2025-Broken\_Access\_Control.md, 224 dòng) có cùng bộ mục: Background, Score table, Description, How to prevent, Example attack scenarios, References, List of Mapped CWEs, nên người đọc và agent biết chỗ tìm từng thông tin.
- Score table nêu số đo cụ thể cho A01: 40 CWE được ánh xạ, Max Incidence Rate 20.15%, Avg Coverage 42.93%, Total Occurrences 1,839,701, Total CVEs 32,654, nghĩa là xếp hạng gắn với dữ liệu chứ không phải ý kiến.
- Phần How to prevent mở bằng nguyên tắc 'deny by default' và 'implement access control mechanisms once and reuse', kết bằng yêu cầu đưa kiểm soát truy cập vào unit/integration test.
- 2025/Data/README.md công bố kế hoạch phân tích: kịch bản người đóng góp (ẩn danh hay không), hạn nộp 31/7/2025 cho dữ liệu 2021-2024, kèm sample-data-submission.json/csv để mô tả đúng lược đồ dữ liệu nộp.
- REORGANIZATION-2025.md ghi lại lý do tách tài liệu 2021 và 2025 thành hai site mkdocs độc lập và giữ redirect HTML cho URL cũ.

**Học được:**

- Chuẩn hoá một bố cục cố định cho mọi mục rủi ro/kiểm soát: bối cảnh, số đo, mô tả, cách phòng, kịch bản tấn công, tham chiếu, ánh xạ CWE.
- Công bố phương pháp và lược đồ dữ liệu đầu vào cùng với kết quả, kể cả phân loại độ tin cậy của nguồn dữ liệu (đã xác minh/ẩn danh).
- Ghi nhật ký tái cấu trúc tài liệu khi đổi cấu trúc thư mục lớn, kèm lý do và cách giữ liên kết cũ.

**Cách áp dụng:** Đọc một trang A0x tiếng Anh trong 2025/docs/en rồi Data/README.md. Dùng bố cục các mục và cách ánh xạ CWE khi viết checklist bảo mật nội bộ, tài liệu threat model hoặc mô tả rủi ro cho agent rà soát mã.

**Tránh/giới hạn:** LICENSE là CC BY-SA 4.0: nếu chép nội dung phải ghi công và giữ cùng giấy phép (copyleft); chỉ học khuôn, diễn đạt lại bằng lời mình. Icon, logo OWASP và nhãn hiệu không được sao chép. Số liệu 2025 là của kỳ thu dữ liệu đó, không dùng như số hiện hành. Chưa kiểm các bản dịch (cs, de, ja...).

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `2025/docs/en/A01_2025-Broken_Access_Control.md`, `2025/Data/README.md`, `2025/Data/sample-data-submission.json`, `REORGANIZATION-2025.md`, `LICENSE`.

Nguồn ghim: [2025/docs/en/A01\_2025-Broken\_Access\_Control.md](<https://github.com/OWASP/Top10/blob/3a31f35346c3f4e90f350395124382fa53af2afe/2025/docs/en/A01_2025-Broken_Access_Control.md>), [2025/Data/README.md](<https://github.com/OWASP/Top10/blob/3a31f35346c3f4e90f350395124382fa53af2afe/2025/Data/README.md>), [REORGANIZATION-2025.md](<https://github.com/OWASP/Top10/blob/3a31f35346c3f4e90f350395124382fa53af2afe/REORGANIZATION-2025.md>).

## OWASP ASVS 5.0: yêu cầu bảo mật có mã, mức và kiểm được pass/fail (8/10)

**Là khuôn chuẩn cho:** Khuôn viết bộ yêu cầu bảo mật: mỗi yêu cầu một mã, một mức, một câu kiểm được, gom theo chương và mục.

[liên kết](https://github.com/OWASP/ASVS/tree/55c2dab2cbfc9b80c8e838c114febf3b9dea733d/5.0/en) · `OWASP/ASVS` · license: CC-BY-SA-4.0 (LICENSE.md trong repo; ShareAlike) · ★ 3.910 (2026-12-18) · đọc mã tại `55c2dab2`

Hồ sơ đầy đủ trong kho: [owasp-asvs](../09-engineering-checklists/README.md#ch-owasp-asvs).

**Vì sao hay:**

- 5.0/en/0x16-V7-Session-Management.md chia chương thành Control Objective rồi các mục V7.x với bảng ba cột (mã, mô tả, mức), ví dụ 7.2.3 đòi token tham chiếu dùng CSPRNG và ít nhất 128 bit entropy.
- 0x03-What-is-the-ASVS.md định nghĩa chỉ nhận 'requirement' (must), không nhận 'recommendation' (should), và mỗi yêu cầu phải cho kết quả pass hoặc fail.
- Cùng file đó giải thích yêu cầu 'documented security decisions': yêu cầu tài liệu luôn nằm ở mục đầu chương và có yêu cầu triển khai đi kèm, tách kiểm tài liệu khỏi kiểm cài đặt.
- CONTRIBUTING.md định nghĩa thẻ thay đổi gắn đầu mô tả (ví dụ [P:WEAKENED], [P:GRAMMAR], [I:ADDED]) gắn với quy tắc semver Major.Minor.Patch cho từng loại thay đổi.

**Học được:**

- Viết yêu cầu dạng 'Verify that...' một ý, kiểm được pass/fail, kèm mức (1-3) để ưu tiên.
- Tách yêu cầu về tài liệu quyết định với yêu cầu triển khai để cho phép linh hoạt mà vẫn kiểm được.
- Gắn thẻ thay đổi vào từng yêu cầu và ánh xạ vào luật semver để biết khi nào phải đánh giá lại.
- Không lặp nội dung dự án khác: ASVS trỏ sang Cheat Sheet (cách làm) và WSTG (cách kiểm).

**Cách áp dụng:** Đọc 0x03-What-is-the-ASVS.md, rồi một chương như 0x16-V7-Session-Management.md và CONTRIBUTING.md. Dùng khuôn bảng yêu cầu mã-mô tả-mức và thẻ thay đổi cho checklist bảo mật, tiêu chí chấp nhận hoặc chuẩn nội bộ của dự án khác.

**Tránh/giới hạn:** CC-BY-SA-4.0 (ShareAlike): không chép bảng yêu cầu, chỉ học khuôn; nếu dùng lại phải giữ giấy phép và ghi nguồn. Không sao chép ảnh banner/logo OWASP. Chưa đối chiếu các bản dựng PDF/CSV/JSON trong 5.0/docs\_en. Nhánh master là bản đang phát triển, có thể khác bản 5.0.0 đã phát hành.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `5.0/en/0x16-V7-Session-Management.md`, `5.0/en/0x03-What-is-the-ASVS.md`, `CONTRIBUTING.md`.

Nguồn ghim: [5.0/en/0x16-V7-Session-Management.md](<https://github.com/OWASP/ASVS/blob/55c2dab2cbfc9b80c8e838c114febf3b9dea733d/5.0/en/0x16-V7-Session-Management.md>), [5.0/en/0x03-What-is-the-ASVS.md](<https://github.com/OWASP/ASVS/blob/55c2dab2cbfc9b80c8e838c114febf3b9dea733d/5.0/en/0x03-What-is-the-ASVS.md>), [CONTRIBUTING.md](<https://github.com/OWASP/ASVS/blob/55c2dab2cbfc9b80c8e838c114febf3b9dea733d/CONTRIBUTING.md>).

## SLSA: ma trận yêu cầu theo cấp + danh mục mối đe doạ đánh mã (8/10)

**Là khuôn chuẩn cho:** Khuôn đặc tả bảo mật có cấp độ: bảng yêu cầu theo level, danh mục threat đánh chữ-số kèm giảm thiểu, schema chứng thực.

[liên kết](https://github.com/slsa-framework/slsa/tree/e5abc362ba194c88ce50c7953d73773c41609d7d/spec) · `slsa-framework/slsa` · license: Community Specification License 1.0 (LICENSE.md đã đọc; probe ghi NOASSERTION). Không-OSI; có điều kiện ghi công và cấp quyền sáng chế · ★ 1.982 (2026-12-18) · đọc mã tại `e5abc362`

Hồ sơ đầy đủ trong kho: [slsa](../13-dev-stack-devops/README.md#ch-slsa).

**Vì sao hay:**

- spec/build-requirements.md (406 dòng) mở đầu bằng khai báo RFC 2119 (MUST/SHOULD...) và bảng HTML người thực hiện x yêu cầu x cấp L1-L4 bằng dấu ✓, nên 'cấp nào cần gì' kiểm được ở một nhìn.
- spec/threats.md (1281 dòng) đánh mã mối đe doạ theo nhóm (A-I) và mục con như (B1) Submit change without review, dùng làm tham chiếu chéo từ yêu cầu.
- spec/build-track-basics.md tóm tắt từng cấp: L1 provenance tồn tại, L2 provenance ký bởi nền tảng host, L3 nền tảng được cứng hoá, L4 phụ thuộc đầy đủ.
- spec/schema/provenance.cue (và .proto) định nghĩa predicate gồm buildDefinition/runDetails với predicateType https://slsa.dev/provenance/v1.
- spec/index.md ghi rõ tài liệu là Working Draft của phiên bản 1.2 với hai track Build và Source.

**Học được:**

- Chuẩn hoá thuật ngữ bắt buộc bằng RFC 2119 ở đầu trang.
- Ma trận yêu cầu x cấp độ, mỗi yêu cầu có anchor.
- Danh mục threat có mã ổn định để liên kết yêu cầu với lý do.
- Đi kèm schema máy đọc cho tài liệu chứng thực.

**Cách áp dụng:** Đọc build-track-basics.md rồi bảng ở build-requirements.md và mục (B1) trong threats.md. Bắt chước khi viết tiêu chuẩn nội bộ có cấp độ (an toàn, chất lượng, tuân thủ).

**Tránh/giới hạn:** Giấy phép là Community Specification License 1.0 (LICENSE.md đã đọc; không phải SPDX/OSI): bản dẫn xuất bắt buộc ghi công Working Group (tên tài liệu, phiên bản, nguồn) theo mục 1.2, kèm điều khoản bằng sáng chế; phiên bản này nói cho đặc tả, không dành cho mã nguồn. Không sao chép nguyên văn dài. Bản đọc là Working Draft, có thể đổi. Chỉ đọc tiêu đề và đầu của threats.md.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `spec/build-requirements.md`, `spec/threats.md`, `spec/build-track-basics.md`, `spec/schema/provenance.cue`, `spec/index.md`, `LICENSE.md`.

Nguồn ghim: [spec/build-requirements.md](<https://github.com/slsa-framework/slsa/blob/e5abc362ba194c88ce50c7953d73773c41609d7d/spec/build-requirements.md>), [spec/threats.md](<https://github.com/slsa-framework/slsa/blob/e5abc362ba194c88ce50c7953d73773c41609d7d/spec/threats.md>), [spec/build-track-basics.md](<https://github.com/slsa-framework/slsa/blob/e5abc362ba194c88ce50c7953d73773c41609d7d/spec/build-track-basics.md>), [spec/schema/provenance.cue](<https://github.com/slsa-framework/slsa/blob/e5abc362ba194c88ce50c7953d73773c41609d7d/spec/schema/provenance.cue>), [LICENSE.md](<https://github.com/slsa-framework/slsa/blob/e5abc362ba194c88ce50c7953d73773c41609d7d/LICENSE.md>).

## CycloneDX specification: lược đồ JSON/XML/Protobuf kèm bộ fixture valid/invalid theo phiên bản (8/10)

**Là khuôn chuẩn cho:** Khuôn phát hành một đặc tả dữ liệu (SBOM/VEX) nhiều định dạng: lược đồ chặt, fixture hợp lệ/không hợp lệ cho từng phiên bản, kiểm tương thích ngược bằng công cụ.

[liên kết](https://github.com/CycloneDX/specification) · `CycloneDX/specification` · license: Apache-2.0 (LICENSE; README ghi Copyright OWASP Foundation, cho phép sửa và phân phối theo Apache License 2.0) · ★ 596 (2026-12-18) · đọc mã tại `52dc6af1`

**Vì sao hay:**

- schema/ chứa bom-1.0 đến bom-1.7 ở nhiều dạng (.schema.json, .xsd, .proto); bom-1.7.schema.json dài 6700 dòng, có $id cố định 'http://cyclonedx.org/schema/bom-1.7.schema.json' và 132 lần 'additionalProperties: false' nên trường lạ bị từ chối.
- tools/src/test/resources/1.7 có 249 file fixture: 187 tên 'valid-\*', 60 tên 'invalid-\*' và 2 'informal-\*'; json-schema-functional-tests.js quét theo glob valid-\*.json và invalid-\*.json, mong đợi hợp lệ/không hợp lệ tương ứng, tắt tải schema từ xa.
- Có kiểm riêng cho từng định dạng: test\_js, test\_php, test\_java, test\_proto và buf\_breaking-version.yaml dùng quy tắc WIRE cho Protobuf, với ghi chú 'DO NOT ADD NEW VERSIONS HERE WITHOUT CONSULTING THE CDX CORE-WORKING-GROUP' cho các ngoại lệ phá vỡ đã được chấp thuận.
- README nêu rõ media type đã đăng ký IANA, tên file quy ước (bom.json, \*.cdx.json) và bảng lịch sử phát hành, nên người dùng công cụ biết cách nhận diện và phiên bản hóa.

**Học được:**

- Mỗi phiên bản đặc tả có bộ fixture cùng cặp tên valid-/invalid- và một bộ chạy tự động qua tất cả; thêm ràng buộc mới đi kèm ít nhất một ca invalid.
- Đóng lược đồ (additionalProperties false) cho định dạng trao đổi để lỗi chính tả không lọt.
- Kiểm tương thích ngược Protobuf bằng công cụ có cấu hình và danh sách ngoại lệ cần phê duyệt.
- Ghi media type, đuôi file chuẩn và lịch sử phiên bản vào README của đặc tả.

**Cách áp dụng:** Đọc README.md, tools/src/test/js/json-schema-functional-tests.js và vài file trong tools/src/test/resources/1.7. Dùng khi thiết kế lược đồ trao đổi dữ liệu (SBOM, báo cáo bảo mật, API payload) cần kiểm hợp lệ tự động.

**Tránh/giới hạn:** Bản đặc tả là chuẩn ECMA-424; chỉ trích dẫn ngắn. Chưa đọc docgen/ và workflow phát hành. Tên 'CycloneDX' và logo thuộc OWASP/tổ chức liên quan, không dùng như nhãn của sản phẩm khác. Fixture dùng dữ liệu mẫu, không phải SBOM thực tế.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `README.md`, `schema/bom-1.7.schema.json`, `tools/src/test/js/json-schema-functional-tests.js`, `tools/src/test/proto/buf_breaking-version.yaml`.

Nguồn ghim: [README.md](<https://github.com/CycloneDX/specification/blob/52dc6af1178c975df9b4e880ed34fee682daa7de/README.md>), [schema/bom-1.7.schema.json](<https://github.com/CycloneDX/specification/blob/52dc6af1178c975df9b4e880ed34fee682daa7de/schema/bom-1.7.schema.json>), [tools/src/test/js/json-schema-functional-tests.js](<https://github.com/CycloneDX/specification/blob/52dc6af1178c975df9b4e880ed34fee682daa7de/tools/src/test/js/json-schema-functional-tests.js>), [tools/src/test/proto/buf\_breaking-version.yaml](<https://github.com/CycloneDX/specification/blob/52dc6af1178c975df9b4e880ed34fee682daa7de/tools/src/test/proto/buf_breaking-version.yaml>).

## Semgrep rules: lược đồ metadata bắt buộc và test chú thích ngay trong file mẫu (7/10)

**Là khuôn chuẩn cho:** Khuôn viết bộ luật phân tích tĩnh có kiểm chứng: mỗi luật đi kèm file mã mẫu có chú thích ruleid/ok và metadata bảo mật được kiểm bằng JSON Schema trong CI.

[liên kết](https://github.com/semgrep/semgrep-rules) · `semgrep/semgrep-rules` · license: Semgrep Rules License v1.0 (LICENSE chỉ nêu tên và liên kết semgrep.dev/legal/rules-license; API ghi NOASSERTION; điều kiện chi tiết chưa đọc được trong clone) · ★ 1.336 (2026-12-18) · đọc mã tại `bcee624f`

**Vì sao hay:**

- metadata-schema.yaml.schm dùng nhánh if/then: khi category là security thì bắt buộc thêm cwe, likelihood, impact, subcategory, references; luật không bảo mật thì không bị ép, nên chuẩn chặt đúng chỗ.
- Mỗi luật là cặp file cạnh nhau: open-redirect.yaml và open-redirect.py; file .py chứa các hàm gắn chú thích '# ruleid: open-redirect' (phải khớp) và '# ok: open-redirect' (không được khớp), nên bắt cả dương tính giả lẫn bỏ sót.
- open-redirect.yaml khai metadata đầy đủ (cwe CWE-601, owasp A01:2021 và A01:2025, likelihood/impact/confidence) và loại trừ các trường hợp đã kiểm tra an toàn bằng pattern-not-inside (is\_safe\_url, url\_has\_allowed\_host\_and\_scheme).
- Makefile tách validate (kiểm cú pháp/lược đồ luật) và test-only (semgrep test --pro) rồi nối thành target test; workflow semgrep-rules-test.yml chạy đúng hai bước đó (semgrep validate rồi semgrep test) trước khi phát hành.

**Học được:**

- Mỗi luật quét kèm một file mẫu cùng tên với chú thích kỳ vọng ngay dòng trước đoạn mã, để công cụ tự đối chiếu kết quả.
- Chuẩn metadata theo điều kiện: trường bắt buộc phụ thuộc loại luật, kèm thông báo lỗi chỉ cách sửa (validate-metadata.py có thông điệp riêng cho từng trường thiếu).
- Luật phát hiện nên ghi rõ cách loại bỏ trường hợp đã an toàn (sanitizer hợp lệ) thay vì chỉ liệt kê dạng nguy hiểm.
- Tách bước validate khỏi bước test để lỗi cấu trúc và lỗi hành vi báo riêng.

**Cách áp dụng:** Đọc metadata-schema.yaml.schm, Makefile, rồi một cặp python/django/security/injection/open-redirect.yaml và .py. Bắt chước cách ghép luật + file mẫu có chú thích + lược đồ metadata khi dự án tự viết luật lint/bảo mật (semgrep, ESLint tuỳ biến, CodeQL query).

**Tránh/giới hạn:** LICENSE chỉ ghi 'Semgrep Rules License v1.0' và trỏ tới semgrep.dev/legal/rules-license; điều khoản chi tiết không đọc được trong clone (chưa xác minh), nên chỉ học cấu trúc và quy trình, KHÔNG sao chép nội dung luật hoặc dùng lại để cung cấp dịch vụ cạnh tranh. Luật open-redirect dài hàng trăm pattern liệt kê tổ hợp thủ công, đó không phải khuôn nên bắt chước (dùng taint mode thay thế). Không chép logo/nhãn hiệu Semgrep.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `metadata-schema.yaml.schm`, `Makefile`, `template.yaml`, `python/django/security/injection/open-redirect.yaml`, `python/django/security/injection/open-redirect.py`, `.github/workflows/semgrep-rules-test.yml`, `.github/scripts/validate-metadata.py`.

Nguồn ghim: [metadata-schema.yaml.schm](<https://github.com/semgrep/semgrep-rules/blob/bcee624f7732fd29d7fea9a3256a4aa9d3a9bbe3/metadata-schema.yaml.schm>), [Makefile](<https://github.com/semgrep/semgrep-rules/blob/bcee624f7732fd29d7fea9a3256a4aa9d3a9bbe3/Makefile>), [python/django/security/injection/open-redirect.yaml](<https://github.com/semgrep/semgrep-rules/blob/bcee624f7732fd29d7fea9a3256a4aa9d3a9bbe3/python/django/security/injection/open-redirect.yaml>), [python/django/security/injection/open-redirect.py](<https://github.com/semgrep/semgrep-rules/blob/bcee624f7732fd29d7fea9a3256a4aa9d3a9bbe3/python/django/security/injection/open-redirect.py>), [.github/workflows/semgrep-rules-test.yml](<https://github.com/semgrep/semgrep-rules/blob/bcee624f7732fd29d7fea9a3256a4aa9d3a9bbe3/.github/workflows/semgrep-rules-test.yml>).
