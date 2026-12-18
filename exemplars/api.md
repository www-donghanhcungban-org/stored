<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Thiết kế và đặc tả API (5 mẫu)

Mẫu hướng dẫn thiết kế API, đặc tả và bộ kiểm lint để agent thiết kế API nhất quán. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## OpenAPI Specification: cấu trúc đặc tả theo Object và style guide cho văn bản chuẩn (10/10)

**Là khuôn chuẩn cho:** Cách viết đặc tả API: mỗi Object một mục, bảng Fixed Fields, quy tắc văn phong kiểm bằng markdownlint.

[liên kết](https://github.com/OAI/OpenAPI-Specification/blob/4f86429f134f7e48b6351563549b4502fc69de52/style-guide.md) · `OAI/OpenAPI-Specification` · license: Apache-2.0 (LICENSE) · ★ 31.360 (2026-12-18) · đọc mã tại `4f86429f`

**Vì sao hay:**

- versions/3.2.0.md (5604 dòng) mỗi Object có mục '### X Object', bảng 'Fixed Fields' ba cột (tên, kiểu, mô tả) và đánh dấu '\*\*REQUIRED\*\*'; từ khoá theo BCP 14.
- style-guide.md có 13 quy tắc đánh số: liên kết lần nhắc đầu, trường cố định in monospace, dùng 'example' thay 'sample', Oxford comma, không dùng MUST trong phần Examples.
- spec.markdownlint.yaml cấu hình markdownlint (line\_length 800, bỏ MD033), package.json có script validate-markdown và test, nên văn phong được cưỡng chế bằng công cụ.
- AI.md: cho phép dùng AI nhưng phải khai báo và người nộp giải thích được từng phần.

**Học được:**

- Đặc tả tham chiếu: mỗi đối tượng một mục + bảng trường, đánh dấu REQUIRED, ví dụ thực tế thay foo/bar.
- Có style-guide phân biệt thuật ngữ (keyword/field/property/attribute) và quy tắc nào đã có công cụ, quy tắc nào chưa.
- Gắn lint markdown vào script kiểm của kho spec.
- Ghi chính sách AI rõ: khai báo, chịu trách nhiệm.

**Cách áp dụng:** Đọc style-guide.md, spec.markdownlint.yaml, rồi mục Info Object và Operation Object trong versions/3.2.0.md. Bắt chước khi viết đặc tả định dạng cấu hình hoặc API nội bộ có nhiều đối tượng lồng nhau.

**Tránh/giới hạn:** Style-guide nói dùng <span id>, trong khi 3.2.0.md vẫn dùng <a name=...>: spec chưa tuân hết guide của chính nó. Chưa chạy yarn test/validate-markdown (phụ thuộc oai/build-infra tải lúc chạy, chưa xem giấy phép tầng đó). Không sao chép logo OpenAPI.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `style-guide.md`, `versions/3.2.0.md`, `spec.markdownlint.yaml`, `package.json`, `AI.md`, `LICENSE`.

## Microsoft/Azure REST API Guidelines: quy tắc có neo, nhãn DO/SHOULD/MAY và quy trình ngoại lệ (9/10)

**Là khuôn chuẩn cho:** Hướng dẫn API mà mỗi quy tắc có neo tham chiếu được, năm mức nhãn và đường xin ngoại lệ rõ ràng.

[liên kết](https://github.com/microsoft/api-guidelines/blob/1c58ca7f1eb51768cb4e21facd6ce0154ee4db64/azure/Guidelines.md) · `microsoft/api-guidelines` · license: CC-BY-4.0 (license.txt: Creative Commons Attribution 4.0) · ★ 23.366 (2026-12-18) · đọc mã tại `1c58ca7f`

Hồ sơ đầy đủ trong kho: [microsoft-api-guidelines](../29-software-architecture-api-contracts/README.md#anhkysuai-2026-11-23-microsoft-api-guidelines).

**Vì sao hay:**

- azure/Guidelines.md (1310 dòng) có 245 neo dạng <a href="#lro-no-patch-lro" name="lro-no-patch-lro"> để công cụ và review trỏ thẳng tới từng quy tắc.
- Mục Prescriptive Guidance định nghĩa năm nhãn DO, YOU SHOULD, YOU MAY, YOU SHOULD NOT, DO NOT kèm thủ tục: DO cần xin ngoại lệ trước, SHOULD phải nêu lý do khi review.
- Có bảng History ngày-tháng ở đầu file và tách tài liệu theo đối tượng: azure/Guidelines.md, VersioningGuidelines.md, graph/GuidelinesGraph.md.
- Guidelines.md gốc chỉ còn thông báo deprecated trỏ sang tài liệu mới, giữ link cũ không gãy.

**Học được:**

- Gán neo ổn định cho từng quy tắc và quy định quy ước đặt tên neo cho người đóng góp (ghi trong chú thích đầu file).
- Định nghĩa mức bắt buộc cùng thủ tục đi kèm, không chỉ nhãn.
- Tách guideline theo đối tượng thay vì một tài liệu cho mọi người.
- Khi thay tài liệu, để lại trang thông báo ở đường dẫn cũ.

**Cách áp dụng:** Đọc azure/Guidelines.md (mục Introduction, phần Long-Running Operations) và azure/VersioningGuidelines.md. Bắt chước hệ nhãn + neo + bảng history khi soạn guideline API cho nhiều nhóm.

**Tránh/giới hạn:** CC-BY 4.0 (license.txt): ghi công Microsoft; API trả NOASSERTION vì license.txt không phải LICENSE chuẩn. Tên Microsoft/Azure là nhãn hiệu; quy trình Stewardship Board và liên kết nội bộ không áp dụng nguyên cho dự án khác. Chưa đọc graph/ chi tiết.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `azure/Guidelines.md`, `azure/VersioningGuidelines.md`, `Guidelines.md`, `README.md`, `license.txt`.

## AsyncAPI spec: đặc tả sự kiện, ví dụ được CI kiểm và quy trình phát hành theo lịch (9/10)

**Là khuôn chuẩn cho:** Đặc tả API bất đồng bộ có ví dụ YAML đầy đủ và CI kiểm cả ví dụ trong thư mục lẫn ví dụ nhúng trong văn bản.

[liên kết](https://github.com/asyncapi/spec/blob/f98baaf014502fbcb73e75a28800f01d145c5758/RELEASE_PROCESS.md) · `asyncapi/spec` · license: Apache-2.0 (LICENSE; NOTICE: Copyright 2016-2025 AsyncAPI Initiative) · ★ 5.357 (2026-12-18) · đọc mã tại `f98baaf0`

Hồ sơ đầy đủ trong kho: [asyncapi-spec](../29-software-architecture-api-contracts/README.md#nt-asyncapi-spec).

**Vì sao hay:**

- Hai workflow riêng: validate-examples.yml chạy 'asyncapi validate' trên mọi file YAML trong examples/ (loại trừ social-media/common vì là tài liệu từng phần, ghi chú ngay trong file); validate-embedded-examples.yml chạy 'npm run validate:examples' cho ví dụ nhúng trong spec/asyncapi.md.
- examples/streetlights-kafka-asyncapi.yml là tài liệu đầy đủ: asyncapi 3.1.0, info, servers (protocol kafka-secure), security; spec/asyncapi.md (2766 dòng) mỗi đối tượng có neo <a name=...>.
- RELEASE\_PROCESS.md chia Who/When/What/How, nêu lịch phát hành các tháng January/April/June/September và nguyên tắc 'ngày phát hành là tháng, không phải ngày'.
- Danh sách repo phải cập nhật đồng bộ khi phát hành: spec, spec-json-schemas, parser-js, website.

**Học được:**

- Mọi ví dụ trong tài liệu phải chạy qua validator trong CI, kể cả ví dụ nhúng trong văn bản.
- Ghi rõ ngoại lệ của validator ngay cạnh lệnh.
- Mô tả quy trình phát hành theo Who/When/What/How với vai coordinator.
- Phát hành theo lịch tháng, tính năng chưa sẵn sàng thì để kỳ sau.

**Cách áp dụng:** Đọc .github/workflows/validate-examples.yml, validate-embedded-examples.yml, RELEASE\_PROCESS.md và một file trong examples/. Bắt chước khi viết đặc tả hoặc tài liệu API có ví dụ để chúng không bị lỗi thời.

**Tránh/giới hạn:** CI cài @asyncapi/cli từ npm tại thời điểm chạy (giấy phép và phiên bản tầng đó chưa kiểm). Workflow dùng pull\_request\_target: cẩn trọng khi sao chép vì chạy với quyền của repo đích. Chưa chạy validator. Không sao chép logo AsyncAPI.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `.github/workflows/validate-examples.yml`, `.github/workflows/validate-embedded-examples.yml`, `RELEASE_PROCESS.md`, `spec/asyncapi.md`, `examples/streetlights-kafka-asyncapi.yml`, `NOTICE`.

## Zalando RESTful API Guidelines: quy tắc đánh số, mức MUST/SHOULD/MAY (8/10)

**Là khuôn chuẩn cho:** Bộ hướng dẫn thiết kế REST API mà mỗi quy tắc có ID ổn định, mức bắt buộc ngay trong tiêu đề và sinh được JSON cho linter.

[liên kết](https://github.com/zalando/restful-api-guidelines/blob/53e2970008ca2a59321daa507030774cbcf37662/chapters/urls.adoc) · `zalando/restful-api-guidelines` · license: CC-BY-4.0 (LICENSE) · ★ 3.278 (2026-12-18) · đọc mã tại `53e29700`

**Vì sao hay:**

- chapters/\*.adoc có 23 file, 149 quy tắc dạng '[#135]' rồi '== {MUST} ...'; ID ổn định nên PR và công cụ có thể trích dẫn như <<135>>.
- chapters/urls.adoc, compatibility.adoc: mỗi quy tắc nói lý do, ngoại lệ và ghi chú; ví dụ '{MUST} pluralize resource names' kèm ngoại lệ 'self'.
- scripts/generate-rules-json.sh dùng awk quét [#ID] sinh JSON {id,title}, tức là quy tắc đọc được bằng máy (nối Zally).
- models/ có schema dùng lại (problem-1.0.1.yaml, money-1.0.0.yaml) và .github/skills/api-review/SKILL.md là skill agent chỉ review comment, cấm sửa/merge/chạy mã PR.

**Học được:**

- Gán ID số ổn định cho mỗi quy tắc, đặt mức MUST/SHOULD/MAY ngay trong tiêu đề.
- Mỗi quy tắc: lý do, ngoại lệ, tham chiếu chéo bằng ID.
- Xuất danh sách quy tắc ra JSON để công cụ lint và review tự động dùng chung.
- Kèm schema mẫu (problem JSON, money) để quy tắc có hiện thực tham chiếu.

**Cách áp dụng:** Đọc chapters/urls.adoc, chapters/compatibility.adoc, scripts/generate-rules-json.sh rồi .github/skills/api-review/SKILL.md. Bắt chước khuôn quy tắc có ID + mức bắt buộc khi viết guideline API nội bộ hoặc skill review hợp đồng API.

**Tránh/giới hạn:** CC-BY 4.0: phải ghi công Zalando khi dùng lại văn bản. Nội dung gắn với Zalando (API Guild, liên kết nội bộ); không sao chép nhãn hiệu. Chưa chạy build adoc hay script.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `chapters/urls.adoc`, `chapters/compatibility.adoc`, `chapters/pagination.adoc`, `chapters/http-status-codes-and-errors.adoc`, `scripts/generate-rules-json.sh`, `.github/skills/api-review/SKILL.md`, `LICENSE`.

## googleapis/api-linter: mỗi quy tắc lint gồm mã, test bảng và trang tài liệu (8/10)

**Là khuôn chuẩn cho:** Khuôn biến guideline API (AIP) thành linter: một file mã, một file test, một trang doc cho mỗi quy tắc.

[liên kết](https://github.com/googleapis/api-linter/blob/e535593df72c6cc1335b10fcd0d8270868ddc2e3/docs/contributing.md) · `googleapis/api-linter` · license: Apache-2.0 (LICENSE) · ★ 781 (2026-12-18) · đọc mã tại `e535593d`

**Vì sao hay:**

- docs/contributing.md quy định một quy tắc một file, tên file khớp đoạn cuối tên quy tắc, bắt buộc có test và có tài liệu trong docs/.
- rules/aip0131/http\_method.go là quy tắc 13 dòng mã: tên 'lint.NewRuleName(131, "http-method")', điều kiện OnlyIf, hàm lint; aip0131.go đăng ký toàn bộ quy tắc của AIP.
- rules/aip0131/http\_method\_test.go dùng test dạng bảng với ba ca Valid, Invalid, Irrelevant (tên phương thức không liên quan thì không báo lỗi).
- docs/rules/0131/http-method.md có khuôn cố định: Details, Examples (Incorrect/Correct), Disabling kèm comment aip.dev/not-precedent; đếm được 406 file \*\_test.go và 393 file .md trong docs/rules.

**Học được:**

- Mỗi quy tắc: tên ba phần (nhóm::AIP::tên), một file mã, một file test, một trang doc cùng khuôn.
- Test ca 'irrelevant' để chắc quy tắc không bắn nhầm.
- Trang doc luôn có ví dụ sai/đúng và cách tắt kèm lý do.
- Cho cấu hình tắt quy tắc ở nhiều mức: cờ CLI, file config, comment trong file.

**Cách áp dụng:** Đọc docs/contributing.md, rules/aip0131/http\_method.go + http\_method\_test.go và docs/rules/0131/http-method.md. Bắt chước bộ ba mã-test-doc khi biến guideline API/quy ước nội bộ thành linter.

**Tránh/giới hạn:** Linter chỉ dành cho protobuf/AIP, không áp thẳng cho OpenAPI; stars chỉ 781. Chưa chạy go test. Không sao chép nhãn hiệu Google. Chỉ đọc một gói quy tắc (aip0131).

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `docs/contributing.md`, `rules/aip0131/http_method.go`, `rules/aip0131/aip0131.go`, `rules/aip0131/http_method_test.go`, `docs/rules/0131/http-method.md`, `docs/configuration.md`, `LICENSE`.
