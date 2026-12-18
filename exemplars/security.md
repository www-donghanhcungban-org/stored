<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Bảo mật và chuỗi cung ứng (7 mẫu)

Mẫu hướng dẫn, tiêu chuẩn và công cụ bảo mật để agent viết và rà mã an toàn. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Trivy: nguyên tắc dự án + kiểm thử tích hợp bằng golden file (10/10)

**Là khuôn chuẩn cho:** Khuôn quản trị công cụ bảo mật: nguyên tắc từ chối tính năng, quy tắc review PR, và chiến lược golden file một-nguồn-chính.

[liên kết](https://github.com/aquasecurity/trivy/blob/main/integration/README.md) · `aquasecurity/trivy` · license: Apache-2.0 (LICENSE đã đọc) · ★ 41.012 (2026-12-18) · đọc mã tại `d44b6ba4`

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

## Gitleaks: luật phát hiện bí mật sinh từ Go, bắt buộc có ca đúng/sai (10/10)

**Là khuôn chuẩn cho:** Khuôn định nghĩa luật quét bí mật bằng mã: mỗi luật tự kiểm true/false positive khi sinh cấu hình TOML.

[liên kết](https://github.com/gitleaks/gitleaks/blob/master/CONTRIBUTING.md) · `gitleaks/gitleaks` · license: MIT (LICENSE đã đọc: Copyright 2019 Zachary Rice) · ★ 31.931 (2026-12-18) · đọc mã tại `5f6ec56c`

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

## TruffleHog: hợp đồng detector bí mật (chỉ để học cách viết) (9/10)

**Là khuôn chuẩn cho:** Khuôn viết bộ phát hiện bí mật: giao diện tối thiểu, tiền lọc từ khoá, xác minh không phá huỷ, phân biệt lỗi xác định và bất định.

[liên kết](https://github.com/trufflesecurity/trufflehog/blob/main/hack/docs/Adding_Detectors_external.md) · `trufflesecurity/trufflehog` · license: AGPL-3.0 (LICENSE đã đọc: GNU Affero General Public License v3). Copyleft mạnh, không thuộc nhóm dễ dãi · ★ 30.180 (2026-12-18) · đọc mã tại `1b6c76a7`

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

## SLSA: ma trận yêu cầu theo cấp + danh mục mối đe doạ đánh mã (8/10)

**Là khuôn chuẩn cho:** Khuôn đặc tả bảo mật có cấp độ: bảng yêu cầu theo level, danh mục threat đánh chữ-số kèm giảm thiểu, schema chứng thực.

[liên kết](https://github.com/slsa-framework/slsa/tree/main/spec) · `slsa-framework/slsa` · license: Community Specification License 1.0 (LICENSE.md đã đọc; probe ghi NOASSERTION). Không-OSI; có điều kiện ghi công và cấp quyền sáng chế · ★ 1.982 (2026-12-18) · đọc mã tại `e5abc362`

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
