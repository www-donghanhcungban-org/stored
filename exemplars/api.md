<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Thiết kế và đặc tả API (17 mẫu)

Mẫu hướng dẫn thiết kế API, đặc tả và bộ kiểm lint để agent thiết kế API nhất quán. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## tRPC: bảng mã lỗi một nguồn ánh xạ JSON-RPC, HTTP và retry (10/10)

**Là khuôn chuẩn cho:** Khuôn định nghĩa mã lỗi API: một bảng khóa, ánh xạ hai chiều sang mã dây và HTTP, quy tắc gộp batch và danh sách lỗi thử lại được.

[liên kết](https://github.com/trpc/trpc/blob/933338b6684c2ac1de55672384d5d0d507ee5089/packages/server/src/unstable-core-do-not-import/rpc/codes.ts) · `trpc/trpc` · license: MIT · ★ 40.983 (2026-12-18) · đọc mã tại `933338b6`

**Vì sao hay:**

- rpc/codes.ts (89 dòng) khai báo TRPC\_ERROR\_CODES\_BY\_KEY (PARSE\_ERROR -32700, UNPROCESSABLE\_CONTENT -32022 // 422...) và bảng đảo ngược TRPC\_ERROR\_CODES\_BY\_NUMBER có kiểu InvertKeyValue.
- http/getHTTPStatusCode.ts có JSONRPC2\_TO\_HTTP\_CODE ánh xạ 21 khóa sang HTTP; hàm getHTTPStatusCode trả 207 khi các phản hồi trong batch có trạng thái khác nhau.
- Ghi chú trong mã giải thích ca biên: nhiều mã dùng chung -32603 nên khi formatter bỏ data thì dùng lỗi gốc để khôi phục HTTP status.
- retryableRpcCodes liệt kê rõ bốn mã được thử lại (BAD\_GATEWAY, SERVICE\_UNAVAILABLE, GATEWAY\_TIMEOUT, INTERNAL\_SERVER\_ERROR).
- AGENTS.md của repo đòi mọi bản sửa lỗi có test hồi quy phải đỏ khi bỏ bản sửa.

**Học được:**

- Một bảng mã lỗi duy nhất, bảng ngược sinh có kiểu để không lệch.
- Quy tắc trạng thái HTTP cho batch (207 khi lẫn) nằm trong một hàm được test.
- Đánh dấu rõ mã nào thử lại được, thay vì để client đoán.
- Bọc lỗi trong envelope có code, message, data để formatter tùy biến.

**Cách áp dụng:** Đọc codes.ts, getHTTPStatusCode.ts, envelopes.ts và test errorFormatting.test.ts/getHTTPStatusCode.test.ts. Áp cho dịch vụ RPC hay HTTP JSON tự viết: một bảng mã lỗi, ánh xạ hai chiều và test bảng đó.

**Tránh/giới hạn:** Mã -32001... là quy ước riêng của tRPC chứ không phải chuẩn JSON-RPC; đừng coi là chuẩn chung. Gói nằm trong thư mục unstable-core-do-not-import nên có thể đổi. Chưa mở các file test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/server/src/unstable-core-do-not-import/rpc/codes.ts`, `packages/server/src/unstable-core-do-not-import/http/getHTTPStatusCode.ts`, `packages/server/src/unstable-core-do-not-import/rpc/envelopes.ts`, `AGENTS.md`, `LICENSE`.

Nguồn ghim: [packages/server/src/unstable-core-do-not-import/rpc/codes.ts](<https://github.com/trpc/trpc/blob/933338b6684c2ac1de55672384d5d0d507ee5089/packages/server/src/unstable-core-do-not-import/rpc/codes.ts>), [packages/server/src/unstable-core-do-not-import/http/getHTTPStatusCode.ts](<https://github.com/trpc/trpc/blob/933338b6684c2ac1de55672384d5d0d507ee5089/packages/server/src/unstable-core-do-not-import/http/getHTTPStatusCode.ts>), [packages/server/src/unstable-core-do-not-import/rpc/envelopes.ts](<https://github.com/trpc/trpc/blob/933338b6684c2ac1de55672384d5d0d507ee5089/packages/server/src/unstable-core-do-not-import/rpc/envelopes.ts>), [AGENTS.md](<https://github.com/trpc/trpc/blob/933338b6684c2ac1de55672384d5d0d507ee5089/AGENTS.md>), [LICENSE](<https://github.com/trpc/trpc/blob/933338b6684c2ac1de55672384d5d0d507ee5089/LICENSE>).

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

Nguồn ghim: [style-guide.md](<https://github.com/OAI/OpenAPI-Specification/blob/4f86429f134f7e48b6351563549b4502fc69de52/style-guide.md>), [versions/3.2.0.md](<https://github.com/OAI/OpenAPI-Specification/blob/4f86429f134f7e48b6351563549b4502fc69de52/versions/3.2.0.md>), [spec.markdownlint.yaml](<https://github.com/OAI/OpenAPI-Specification/blob/4f86429f134f7e48b6351563549b4502fc69de52/spec.markdownlint.yaml>), [AI.md](<https://github.com/OAI/OpenAPI-Specification/blob/4f86429f134f7e48b6351563549b4502fc69de52/AI.md>).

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

Nguồn ghim: [azure/Guidelines.md](<https://github.com/microsoft/api-guidelines/blob/1c58ca7f1eb51768cb4e21facd6ce0154ee4db64/azure/Guidelines.md>), [azure/VersioningGuidelines.md](<https://github.com/microsoft/api-guidelines/blob/1c58ca7f1eb51768cb4e21facd6ce0154ee4db64/azure/VersioningGuidelines.md>), [Guidelines.md](<https://github.com/microsoft/api-guidelines/blob/1c58ca7f1eb51768cb4e21facd6ce0154ee4db64/Guidelines.md>).

## GraphQL spec: STYLE_GUIDE và quy trình RFC theo giai đoạn (9/10)

**Là khuôn chuẩn cho:** Khuôn viết và vận hành một đặc tả API: văn phong quy phạm, định dạng thuật toán, kiểm tự động, RFC có giai đoạn.

[liên kết](https://github.com/graphql/graphql-spec/blob/bfcc722b32f4a03fc1f418b23df4408cee97922f/STYLE_GUIDE.md) · `graphql/graphql-spec` · license: OWFa-1.0 (Open Web Foundation Agreement) kèm Copyright Notice trong LICENSE.md; API ghi NOASSERTION · ★ 14.595 (2026-12-18) · đọc mã tại `bfcc722b`

**Vì sao hay:**

- STYLE\_GUIDE.md (138 dòng) quy định cụ thể: tiêu đề Title Case kèm ngoại lệ, thuật toán đặt tên PascalCase có bước kết thúc bằng dấu hai chấm hoặc dấu chấm, thì hiện tại, ngôi thứ ba.
- Từ khóa RFC 2119 viết thường trong câu (must, should, may) để giữ nghĩa quy phạm mà không nhấn mạnh thị giác, kèm cặp ví dụ đúng/sai.
- package.json gắn kiểm vào quy trình: test chạy test:spelling (cspell), test:format (prettier), test:build (wgutils spec build), và có test:algorithm-format riêng.
- CONTRIBUTING.md chia RFC thành giai đoạn 0 Strawman, 1 Proposal, 2 Draft... mỗi giai đoạn có tiêu chí vào và người đỡ đầu (champion).

**Học được:**

- Viết quy tắc quy phạm bằng thì hiện tại, ngôi thứ ba, từ khóa RFC 2119 thường.
- Định dạng thuật toán thành khuôn cố định để máy kiểm được (có script kiểm định dạng).
- Đổi lớn đi qua RFC có champion và tiêu chí từng giai đoạn, không nhận PR hiệu ứng lớn không có người đỡ.
- Chính tả, định dạng, dựng bản đều nằm trong lệnh test.

**Cách áp dụng:** Đọc STYLE\_GUIDE.md rồi phần Stages của CONTRIBUTING.md và scripts trong package.json. Dùng khi viết đặc tả hoặc hướng dẫn API nội bộ cần văn phong thống nhất và quy trình đề xuất thay đổi.

**Tránh/giới hạn:** License là OWFa-1.0 kèm tuyên bố bản quyền và miễn trừ; dùng ý tưởng quy trình, không sao chép văn bản đặc tả dài. Chưa chạy các script kiểm. Tên GraphQL là nhãn hiệu của bên khác.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `STYLE_GUIDE.md`, `CONTRIBUTING.md`, `package.json`, `LICENSE.md`, `spec/Section 7 -- Response.md`.

Nguồn ghim: [STYLE\_GUIDE.md](<https://github.com/graphql/graphql-spec/blob/bfcc722b32f4a03fc1f418b23df4408cee97922f/STYLE_GUIDE.md>), [CONTRIBUTING.md](<https://github.com/graphql/graphql-spec/blob/bfcc722b32f4a03fc1f418b23df4408cee97922f/CONTRIBUTING.md>), [package.json](<https://github.com/graphql/graphql-spec/blob/bfcc722b32f4a03fc1f418b23df4408cee97922f/package.json>), [LICENSE.md](<https://github.com/graphql/graphql-spec/blob/bfcc722b32f4a03fc1f418b23df4408cee97922f/LICENSE.md>), [spec/Section 7 -- Response.md](<https://github.com/graphql/graphql-spec/blob/bfcc722b32f4a03fc1f418b23df4408cee97922f/spec/Section 7 -- Response.md>).

## buf: kiểm thay đổi phá vỡ bằng cặp thư mục previous/current (9/10)

**Là khuôn chuẩn cho:** Khuôn kiểm thử luật phát hiện thay đổi phá vỡ API: mỗi luật một cặp fixture trước/sau và danh sách chú thích mong đợi.

[liên kết](https://github.com/bufbuild/buf/blob/410367b927b47f2ee1204b4118ba3a9db26708ed/private/bufpkg/bufcheck/breaking_test.go) · `bufbuild/buf` · license: Apache-2.0 · ★ 11.570 (2026-12-18) · đọc mã tại `410367b9`

**Vì sao hay:**

- testdata/breaking có hai nhánh current và previous, mỗi nhánh 60 thư mục cùng tên (ví dụ breaking\_enum\_no\_delete); breaking\_test.go có 59 hàm TestRunBreaking...
- Mỗi ca khai báo mong đợi bằng NewFileAnnotation(t, file, dòng, cột, ..., mã luật), tức vị trí chính xác của vi phạm, không chỉ số lượng.
- testBreaking(...) dựng hai bucket previous/current từ cùng tên thư mục và có timeout tăng cho runtime Wasm, ghi lý do ngay trong mã.
- buf.yaml của chính repo dùng lint STANDARD + UNARY\_RPC, breaking WIRE\_JSON, và disallow\_comment\_ignores: true nên không tắt luật bằng chú thích.

**Học được:**

- Mỗi luật breaking có cặp fixture trước/sau cùng tên và bài test riêng khai báo vị trí vi phạm.
- Biến thể của luật (NO\_DELETE, UNLESS\_NAME\_RESERVED, UNLESS\_NUMBER\_RESERVED) mỗi biến thể một fixture.
- Chọn mức kiểm theo mục tiêu tương thích: WIRE\_JSON cho dịch vụ chỉ cần tương thích dây và JSON.
- Cấm ignore bằng chú thích trong cấu hình để bắt buộc giải thích ở chỗ khác.

**Cách áp dụng:** Đọc buf.yaml, rồi breaking\_test.go phần testBreaking và vài ca đầu, rồi một cặp thư mục previous/current. Áp khuôn cho bộ kiểm hợp đồng API của dự án: giữ phiên bản cũ làm fixture và kiểm đúng vị trí báo lỗi.

**Tránh/giới hạn:** Gắn chặt với protobuf và hệ bufplugin; chỉ học khuôn kiểm thử, không sao chép mã Go. Tên buf và logo là nhãn hiệu của Buf Technologies, không dùng. Chưa chạy test.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `buf.yaml`, `private/bufpkg/bufcheck/breaking_test.go`, `private/bufpkg/bufcheck/category.go`, `private/bufpkg/bufcheck/testdata/breaking/current/breaking_enum_no_delete/buf.yaml`.

Nguồn ghim: [buf.yaml](<https://github.com/bufbuild/buf/blob/410367b927b47f2ee1204b4118ba3a9db26708ed/buf.yaml>), [private/bufpkg/bufcheck/breaking\_test.go](<https://github.com/bufbuild/buf/blob/410367b927b47f2ee1204b4118ba3a9db26708ed/private/bufpkg/bufcheck/breaking_test.go>), [private/bufpkg/bufcheck/category.go](<https://github.com/bufbuild/buf/blob/410367b927b47f2ee1204b4118ba3a9db26708ed/private/bufpkg/bufcheck/category.go>), [private/bufpkg/bufcheck/testdata/breaking/current/breaking\_enum\_no\_delete/buf.yaml](<https://github.com/bufbuild/buf/blob/410367b927b47f2ee1204b4118ba3a9db26708ed/private/bufpkg/bufcheck/testdata/breaking/current/breaking_enum_no_delete/buf.yaml>).

## JSON:API 1.1: đặc tả kèm danh sách phát biểu quy phạm (9/10)

**Là khuôn chuẩn cho:** Khuôn đặc tả API có cấu trúc: mỗi MUST/SHOULD là một mục tra cứu được, gắn với mục của đặc tả.

[liên kết](https://github.com/json-api/json-api/blob/bde79ceb9e27cce77a5b2b3716b851f623bb7b62/_format/1.1/normative-statements.json) · `json-api/json-api` · license: CC0-1.0 · ★ 7.718 (2026-12-18) · đọc mã tại `bde79ceb`

**Vì sao hay:**

- \_format/1.1/normative-statements.json chứa 188 phát biểu, mỗi cái có id, level (MUST...), description và quan hệ về section; có 194 mục section, nên kiểm độ phủ được.
- \_format/1.1/index.md (2258 dòng) dùng neo cố định cho từng tiêu đề, ví dụ #fetching-pagination, để dẫn chiếu ổn định.
- Mục Pagination ghi chặt: bốn khóa first/last/prev/next, bỏ qua hoặc null khi không có, họ tham số page dành riêng, và không ép chiến lược phân trang.
- Giữ song song các phiên bản \_format/1.0, 1.1 và \_schemas/1.0/schema.json để người dùng ghim phiên bản.

**Học được:**

- Tách mỗi câu quy phạm thành bản ghi có id ổn định để công cụ kiểm tuân thủ và đối chiếu bộ test.
- Chỉ định rõ không gian tên dành riêng (họ tham số page, ký tự @ trong tên member) để mở rộng không va chạm.
- Tài liệu ghi 'trung lập về chiến lược' ở chỗ nên linh hoạt, nhưng chặt ở tên khóa và null.
- Lưu nhiều phiên bản đặc tả cạnh nhau thay vì ghi đè.

**Cách áp dụng:** Đọc normative-statements.json một vài mục rồi đối chiếu mục tương ứng trong \_format/1.1/index.md. Dùng cho đặc tả API nội bộ: sinh danh sách phát biểu quy phạm để làm checklist và bộ test tuân thủ.

**Tránh/giới hạn:** Chỉ đọc một phần index.md, chưa đọc extensions/ và schema. Tên JSON:API và logo là nhãn hiệu của dự án; nội dung CC0 nên được dùng tự do nhưng không nên mạo danh. Một số tệp có front matter Jekyll, không phải JSON thuần.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `_format/1.1/normative-statements.json`, `_format/1.1/index.md`, `_schemas/1.0/schema.json`, `CONTRIBUTING.md`, `LICENSE`.

Nguồn ghim: [\_format/1.1/normative-statements.json](<https://github.com/json-api/json-api/blob/bde79ceb9e27cce77a5b2b3716b851f623bb7b62/_format/1.1/normative-statements.json>), [\_format/1.1/index.md](<https://github.com/json-api/json-api/blob/bde79ceb9e27cce77a5b2b3716b851f623bb7b62/_format/1.1/index.md>), [\_schemas/1.0/schema.json](<https://github.com/json-api/json-api/blob/bde79ceb9e27cce77a5b2b3716b851f623bb7b62/_schemas/1.0/schema.json>), [CONTRIBUTING.md](<https://github.com/json-api/json-api/blob/bde79ceb9e27cce77a5b2b3716b851f623bb7b62/CONTRIBUTING.md>), [LICENSE](<https://github.com/json-api/json-api/blob/bde79ceb9e27cce77a5b2b3716b851f623bb7b62/LICENSE>).

## TypeSpec http-specs: kịch bản API viết bằng TypeSpec kèm mock (9/10)

**Là khuôn chuẩn cho:** Khuôn bộ kịch bản hợp đồng HTTP: mỗi hành vi một @scenario có mô tả dự kiến request/response và một mock tương ứng.

[liên kết](https://github.com/microsoft/typespec/blob/0c32d530fe090044ad1361ab6bc032e042c2b27a/packages/http-specs/specs/payload/pageable/main.tsp) · `microsoft/typespec` · license: MIT · ★ 5.982 (2026-12-18) · đọc mã tại `0c32d530`

**Vì sao hay:**

- packages/http-specs/specs có 67 file main.tsp và 385 chỗ @scenario, chia thư mục theo chủ đề (payload, parameters, encode, streaming...).
- payload/pageable/main.tsp (14 @scenario) dùng @scenarioService, @scenarioDoc ghi từng bước request/response dự kiến (ví dụ link, token trong header hoặc body), các decorator @list, @pageItems, @nextLink.
- mockapi.ts cùng thư mục khai báo Scenarios và dữ liệu cụ thể (FirstPage, SecondPage) để chạy mock server đúng với kịch bản.
- README.md của gói chỉ dẫn hai lệnh kiểm tính hợp lệ: validate-scenarios và validate-mock-apis.

**Học được:**

- Mô tả hành vi chuẩn bằng ngôn ngữ đặc tả, mỗi kịch bản một tình huống riêng, có mô tả dạng văn bản.
- Cặp spec + mock để cả bên sinh client lẫn bên sinh server kiểm cùng một nguồn sự thật.
- Biến thể của cùng hành vi (token ở query/header, phản hồi ở body/header) được sinh bằng hàm createTests thay vì chép tay.
- Có lệnh kiểm riêng cho kịch bản và mock để không lệch nhau.

**Cách áp dụng:** Đọc README.md của gói, rồi main.tsp và mockapi.ts của payload/pageable. Dùng khi cần bộ ca chuẩn cho trình sinh client/SDK hoặc kiểm hợp đồng giữa các triển khai.

**Tránh/giới hạn:** Phụ thuộc hệ spector và các gói TypeSpec; không dùng riêng lẻ. Chỉ đọc một thư mục kịch bản; chưa kiểm các thư mục khác hay chạy lệnh validate. Tên TypeSpec và Microsoft là nhãn hiệu.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/http-specs/README.md`, `packages/http-specs/specs/payload/pageable/main.tsp`, `packages/http-specs/specs/payload/pageable/mockapi.ts`, `LICENSE`.

Nguồn ghim: [packages/http-specs/README.md](<https://github.com/microsoft/typespec/blob/0c32d530fe090044ad1361ab6bc032e042c2b27a/packages/http-specs/README.md>), [packages/http-specs/specs/payload/pageable/main.tsp](<https://github.com/microsoft/typespec/blob/0c32d530fe090044ad1361ab6bc032e042c2b27a/packages/http-specs/specs/payload/pageable/main.tsp>), [packages/http-specs/specs/payload/pageable/mockapi.ts](<https://github.com/microsoft/typespec/blob/0c32d530fe090044ad1361ab6bc032e042c2b27a/packages/http-specs/specs/payload/pageable/mockapi.ts>), [LICENSE](<https://github.com/microsoft/typespec/blob/0c32d530fe090044ad1361ab6bc032e042c2b27a/LICENSE>).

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

Nguồn ghim: [.github/workflows/validate-examples.yml](<https://github.com/asyncapi/spec/blob/f98baaf014502fbcb73e75a28800f01d145c5758/.github/workflows/validate-examples.yml>), [.github/workflows/validate-embedded-examples.yml](<https://github.com/asyncapi/spec/blob/f98baaf014502fbcb73e75a28800f01d145c5758/.github/workflows/validate-embedded-examples.yml>), [RELEASE\_PROCESS.md](<https://github.com/asyncapi/spec/blob/f98baaf014502fbcb73e75a28800f01d145c5758/RELEASE_PROCESS.md>), [examples/streetlights-kafka-asyncapi.yml](<https://github.com/asyncapi/spec/blob/f98baaf014502fbcb73e75a28800f01d145c5758/examples/streetlights-kafka-asyncapi.yml>).

## Spectral: bộ luật OAS dạng rule + function + test từng luật (9/10)

**Là khuôn chuẩn cho:** Khuôn bộ luật lint cho OpenAPI: khai báo luật bằng JSONPath, hàm kiểm tách riêng, mỗi luật một file test.

[liên kết](https://github.com/stoplightio/spectral/blob/4a86665bbe6d7d94feed06812de9c88565364368/packages/rulesets/src/oas/index.ts) · `stoplightio/spectral` · license: Apache-2.0 · ★ 3.273 (2026-12-18) · đọc mã tại `4a86665b`

Hồ sơ đầy đủ trong kho: [spectral](../29-software-architecture-api-contracts/README.md#ch-spectral).

**Vì sao hay:**

- packages/rulesets/src/oas/index.ts (787 dòng) khai báo luật dạng dữ liệu: description, recommended, severity, given (ví dụ '#OperationObject'), then.function.
- Luật phức tạp được tách thành hàm trong oas/functions (oasOpIdUnique.ts, oasPathParam.ts, oasOpParams.ts...) bọc bằng createRulesetFunction có khai báo input.
- oas/\_\_tests\_\_ có 57 file test, một luật một file; info-contact.test.ts dùng testRule với ca hợp lệ và ca lỗi kèm message, path, severity.
- docs/guides/4a-rules.md mô tả các thuộc tính Given, Then, Message, Severity, Resolved: tài liệu đi cùng mã.

**Học được:**

- Luật là dữ liệu khai báo; logic chỉ viết thành hàm khi JSONPath không đủ.
- Mỗi luật có description để người đọc hiểu, message có chỗ thế {{error}} để hàm trả lỗi cụ thể.
- Mỗi ca test nêu tên, document, errors mong đợi gồm message, path, severity (không chỉ đếm).
- Luật nguy hiểm đặt severity 0 (error), luật phong cách để warn.

**Cách áp dụng:** Đọc index.ts một đoạn đầu, oasOpIdUnique.ts và info-contact.test.ts để thấy vòng khai báo, hàm, test. Dùng khuôn này khi viết bộ luật lint API của tổ chức (OpenAPI, AsyncAPI hoặc JSON/YAML khác).

**Tránh/giới hạn:** Không chép bộ luật mặc định nguyên xi làm chuẩn tổ chức; chọn lọc. Chưa chạy bộ test. Một số hàm phụ thuộc các gói nội bộ của Stoplight.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/rulesets/src/oas/index.ts`, `packages/rulesets/src/oas/functions/oasOpIdUnique.ts`, `packages/rulesets/src/oas/__tests__/info-contact.test.ts`, `docs/guides/4a-rules.md`.

Nguồn ghim: [packages/rulesets/src/oas/index.ts](<https://github.com/stoplightio/spectral/blob/4a86665bbe6d7d94feed06812de9c88565364368/packages/rulesets/src/oas/index.ts>), [packages/rulesets/src/oas/functions/oasOpIdUnique.ts](<https://github.com/stoplightio/spectral/blob/4a86665bbe6d7d94feed06812de9c88565364368/packages/rulesets/src/oas/functions/oasOpIdUnique.ts>), [packages/rulesets/src/oas/\_\_tests\_\_/info-contact.test.ts](<https://github.com/stoplightio/spectral/blob/4a86665bbe6d7d94feed06812de9c88565364368/packages/rulesets/src/oas/__tests__/info-contact.test.ts>), [docs/guides/4a-rules.md](<https://github.com/stoplightio/spectral/blob/4a86665bbe6d7d94feed06812de9c88565364368/docs/guides/4a-rules.md>).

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

Nguồn ghim: [chapters/urls.adoc](<https://github.com/zalando/restful-api-guidelines/blob/53e2970008ca2a59321daa507030774cbcf37662/chapters/urls.adoc>), [chapters/compatibility.adoc](<https://github.com/zalando/restful-api-guidelines/blob/53e2970008ca2a59321daa507030774cbcf37662/chapters/compatibility.adoc>), [scripts/generate-rules-json.sh](<https://github.com/zalando/restful-api-guidelines/blob/53e2970008ca2a59321daa507030774cbcf37662/scripts/generate-rules-json.sh>), [.github/skills/api-review/SKILL.md](<https://github.com/zalando/restful-api-guidelines/blob/53e2970008ca2a59321daa507030774cbcf37662/.github/skills/api-review/SKILL.md>).

## Google AIP-158: quy tắc phân trang cho API (8/10)

**Là khuôn chuẩn cho:** Khuôn viết một quy tắc thiết kế API: trạng thái, lời khuyên có từ khóa chuẩn, ví dụ proto, ca biên của page\_size và token.

[liên kết](https://github.com/aip-dev/google.aip.dev/blob/b78e92a9bfdaa03013e32325ba84068ebc570cd8/aip/general/0158.md) · `aip-dev/google.aip.dev` · license: CC-BY-4.0 (văn bản), Apache-2.0 (mã mẫu); API ghi NOASSERTION · ★ 1.713 (2026-12-18) · đọc mã tại `b78e92a9`

**Vì sao hay:**

- 0158.md có front matter (id, state: approved, created, placement) nên mỗi AIP là một đơn vị có vòng đời, đánh số, tra cứu được.
- Quy tắc nêu rõ ca biên của page\_size: không bắt buộc, 0 hoặc bỏ trống thì dùng mặc định có tài liệu, vượt trần thì ép xuống, âm thì trả INVALID\_ARGUMENT.
- Ví dụ proto ListBooksRequest/ListBooksResponse ghi luôn giá trị cụ thể (mặc định 50, tối đa 1000), nên quy tắc kiểm được.
- Mục Opacity giải thích lý do bằng hậu quả: token đọc được thì cách phân trang trở thành một phần bề mặt API và không đổi được nữa; cảnh báo base64 không đủ che.

**Học được:**

- Mỗi quy tắc: bối cảnh ngắn, mục Guidance dùng must/should/may theo RFC 2119, ví dụ mã, mục Rationale.
- Chốt phân trang ngay từ đầu vì thêm sau là thay đổi không tương thích ngược.
- Dấu hiệu hết dữ liệu chỉ có một cách duy nhất: next\_page\_token rỗng; không thêm cờ phụ.
- Token trả về phải mờ đục, URL-safe; đổi tham số khác giữa các trang thì báo INVALID\_ARGUMENT.

**Cách áp dụng:** Đọc 0158.md rồi 0180.md để thấy một quy tắc liên kết sang quy tắc khác. Khi viết hướng dẫn API nội bộ, bắt chước khung đánh số, từ khóa chuẩn và ví dụ có số cụ thể, rồi thay phần proto bằng định dạng của mình.

**Tránh/giới hạn:** Văn bản theo CC-BY 4.0 (mã mẫu Apache-2.0): dùng ý tưởng và cấu trúc, nếu trích dài phải ghi nguồn. Nhiều quy tắc gắn với protobuf/gRPC và dịch vụ của Google; không áp nguyên cho REST thuần. Chưa kiểm bộ công cụ dựng trang.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `aip/general/0158.md`, `aip/general/0180.md`, `aip/general/0193.md`, `LICENSE.md`.

Nguồn ghim: [aip/general/0158.md](<https://github.com/aip-dev/google.aip.dev/blob/b78e92a9bfdaa03013e32325ba84068ebc570cd8/aip/general/0158.md>), [aip/general/0180.md](<https://github.com/aip-dev/google.aip.dev/blob/b78e92a9bfdaa03013e32325ba84068ebc570cd8/aip/general/0180.md>), [aip/general/0193.md](<https://github.com/aip-dev/google.aip.dev/blob/b78e92a9bfdaa03013e32325ba84068ebc570cd8/aip/general/0193.md>), [LICENSE.md](<https://github.com/aip-dev/google.aip.dev/blob/b78e92a9bfdaa03013e32325ba84068ebc570cd8/LICENSE.md>).

## Redocly CLI: luật lint OpenAPI dạng visitor và luật cấu hình bằng assertion (8/10)

**Là khuôn chuẩn cho:** Khuôn luật lint API hai tầng: luật dựng sẵn viết bằng visitor TypeScript, luật tự thêm bằng assertion trong YAML, mỗi luật có trang tài liệu.

[liên kết](https://github.com/Redocly/redocly-cli/blob/a749edc6b59c62362785a74ca43812524d4bbe36/packages/core/src/rules/common/operation-2xx-response.ts) · `Redocly/redocly-cli` · license: MIT · ★ 1.571 (2026-12-18) · đọc mã tại `a749edc6`

Hồ sơ đầy đủ trong kho: [redocly-cli](../29-software-architecture-api-contracts/README.md#n2-redocly-cli).

**Vì sao hay:**

- packages/core/src/rules/common có hơn 40 file luật (operation-2xx-response.ts, paths-kebab-case.ts, no-unresolved-refs.ts...), mỗi luật một file xuất ra rule dùng visitor (Paths, Responses, WebhooksMap).
- operation-2xx-response.ts dùng chung hàm validateResponseCodes với codeRange '2XX' và truyền tùy chọn validateWebhooks, disallowDefault.
- docs/@v2/rules/oas/operation-2xx-response.md có mục API design principles giải thích lý do, bảng tương thích OAS 2.0 đến 3.2, bảng tùy chọn, ví dụ cấu hình.
- docs/@v2/rules/configurable-rules.md (862 dòng) mô tả Subject, Where, Assertion và mẫu cho từng assertion (casing, mutuallyExclusive, pattern, requireAny...).

**Học được:**

- Mỗi luật: một file mã, một trang tài liệu (lý do thiết kế, cấu hình, ví dụ đúng/sai).
- Cho người dùng thêm luật bằng assertion khai báo trước, chỉ khi không đủ mới viết plugin.
- Dùng hàm tiện ích chung cho điều kiện lặp lại (mã phản hồi) thay vì chép logic.
- Ghi bảng tương thích phiên bản đặc tả cho mỗi luật.

**Cách áp dụng:** Đọc operation-2xx-response.ts và trang tài liệu cùng tên, rồi configurable-rules.md. Dùng khi thiết kế lint cho API của tổ chức cần cả luật dựng sẵn lẫn luật người dùng tự khai báo.

**Tránh/giới hạn:** Không so sánh hiệu năng; chưa chạy test (36 mục trong rules/common/\_\_tests\_\_ chưa mở). Tên và biểu trưng Redocly là nhãn hiệu, không dùng. Một số trang tài liệu trỏ sang dịch vụ trả phí của Redocly.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/core/src/rules/common/operation-2xx-response.ts`, `packages/core/src/rules/common/assertions/asserts.ts`, `docs/@v2/rules/oas/operation-2xx-response.md`, `docs/@v2/rules/configurable-rules.md`, `LICENSE.md`.

Nguồn ghim: [packages/core/src/rules/common/operation-2xx-response.ts](<https://github.com/Redocly/redocly-cli/blob/a749edc6b59c62362785a74ca43812524d4bbe36/packages/core/src/rules/common/operation-2xx-response.ts>), [packages/core/src/rules/common/assertions/asserts.ts](<https://github.com/Redocly/redocly-cli/blob/a749edc6b59c62362785a74ca43812524d4bbe36/packages/core/src/rules/common/assertions/asserts.ts>), [docs/@v2/rules/oas/operation-2xx-response.md](<https://github.com/Redocly/redocly-cli/blob/a749edc6b59c62362785a74ca43812524d4bbe36/docs/@v2/rules/oas/operation-2xx-response.md>), [docs/@v2/rules/configurable-rules.md](<https://github.com/Redocly/redocly-cli/blob/a749edc6b59c62362785a74ca43812524d4bbe36/docs/@v2/rules/configurable-rules.md>), [LICENSE.md](<https://github.com/Redocly/redocly-cli/blob/a749edc6b59c62362785a74ca43812524d4bbe36/LICENSE.md>).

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

Nguồn ghim: [docs/contributing.md](<https://github.com/googleapis/api-linter/blob/e535593df72c6cc1335b10fcd0d8270868ddc2e3/docs/contributing.md>), [rules/aip0131/http\_method.go](<https://github.com/googleapis/api-linter/blob/e535593df72c6cc1335b10fcd0d8270868ddc2e3/rules/aip0131/http_method.go>), [rules/aip0131/http\_method\_test.go](<https://github.com/googleapis/api-linter/blob/e535593df72c6cc1335b10fcd0d8270868ddc2e3/rules/aip0131/http_method_test.go>), [docs/rules/0131/http-method.md](<https://github.com/googleapis/api-linter/blob/e535593df72c6cc1335b10fcd0d8270868ddc2e3/docs/rules/0131/http-method.md>).

## Arazzo: đặc tả workflow gọi nhiều API kèm ví dụ và kiểm độ phủ schema (8/10)

**Là khuôn chuẩn cho:** Khuôn mô tả chuỗi gọi API (đăng nhập rồi lấy dữ liệu) bằng tài liệu khai báo: step, điều kiện thành công, đầu ra truyền giữa các bước.

[liên kết](https://github.com/OAI/Arazzo-Specification/blob/8913ee884fbdd965082f71ead39ffb624c00f4a0/examples/1.0.0/LoginAndRetrievePets.arazzo.yaml) · `OAI/Arazzo-Specification` · license: Apache-2.0 · ★ 500 (2026-12-18) · đọc mã tại `8913ee88`

Hồ sơ đầy đủ trong kho: [arazzo-specification](../05-low-code-llm-platforms/README.md#ch-arazzo-specification).

**Vì sao hay:**

- examples/1.0.0/LoginAndRetrievePets.arazzo.yaml (60 dòng) trỏ sourceDescriptions tới openapi.yaml của Petstore và gọi operationId $sourceDescriptions.petStoreDescription.loginUser.
- Mỗi step có successCriteria (condition: $statusCode == 200) và outputs; step sau dùng $steps.loginStep.outputs.sessionToken làm header Authorization.
- versions/ giữ 1.0.0.md, 1.0.1.md, 1.1.0.md (1727 dòng) với mục Step Object, Criterion Object, Runtime Expressions.
- package.json có test chạy c8 --100 vitest rồi scripts/schema-test-coverage.sh, và schema-test-coverage.mjs duyệt đệ quy file .yaml để chạy bộ ca kiểm schema.

**Học được:**

- Mô tả luồng nhiều bước bằng tài liệu khai báo, tham chiếu thao tác OpenAPI bằng operationId hoặc operationPath.
- Mỗi step có tiêu chí thành công và output tường minh, truyền sang step sau bằng biểu thức runtime.
- Có ví dụ đi kèm cho từng phiên bản và đặt cạnh đặc tả.
- Gắn kiểm độ phủ schema vào lệnh test của repo đặc tả.

**Cách áp dụng:** Đọc LoginAndRetrievePets.arazzo.yaml, sau đó mục Step Object và Criterion Object trong versions/1.0.1.md. Dùng khi cần mô tả kịch bản gọi nhiều API để test e2e hoặc tài liệu hướng dẫn tích hợp.

**Tránh/giới hạn:** Đặc tả còn mới, hệ công cụ chưa ổn định. Chỉ đọc một ví dụ và phần đầu script; chưa chạy bộ kiểm schema, chưa đọc 1.1.0 chi tiết. Repo ví dụ trỏ URL thô tới GitHub, nên ghim commit khi dùng.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `examples/1.0.0/LoginAndRetrievePets.arazzo.yaml`, `versions/1.0.1.md`, `scripts/schema-test-coverage.mjs`, `package.json`, `LICENSE`.

Nguồn ghim: [examples/1.0.0/LoginAndRetrievePets.arazzo.yaml](<https://github.com/OAI/Arazzo-Specification/blob/8913ee884fbdd965082f71ead39ffb624c00f4a0/examples/1.0.0/LoginAndRetrievePets.arazzo.yaml>), [versions/1.0.1.md](<https://github.com/OAI/Arazzo-Specification/blob/8913ee884fbdd965082f71ead39ffb624c00f4a0/versions/1.0.1.md>), [scripts/schema-test-coverage.mjs](<https://github.com/OAI/Arazzo-Specification/blob/8913ee884fbdd965082f71ead39ffb624c00f4a0/scripts/schema-test-coverage.mjs>), [package.json](<https://github.com/OAI/Arazzo-Specification/blob/8913ee884fbdd965082f71ead39ffb624c00f4a0/package.json>), [LICENSE](<https://github.com/OAI/Arazzo-Specification/blob/8913ee884fbdd965082f71ead39ffb624c00f4a0/LICENSE>).

## Google AIP-180: tương thích ngược theo từng loại thay đổi (7/10)

**Là khuôn chuẩn cho:** Khuôn liệt kê thay đổi nào phá vỡ client (thêm, xóa, đổi tên, đổi kiểu, đổi ngữ nghĩa) kèm lý do cho từng loại.

[liên kết](https://github.com/aip-dev/google.aip.dev/blob/b78e92a9bfdaa03013e32325ba84068ebc570cd8/aip/general/0180.md) · `aip-dev/google.aip.dev` · license: CC-BY-4.0 (văn bản), Apache-2.0 (mã mẫu); API ghi NOASSERTION · ★ 1.713 (2026-12-18) · đọc mã tại `b78e92a9`

**Vì sao hay:**

- 0180.md tách ba lớp tương thích: mã nguồn, dây (wire), ngữ nghĩa; mỗi quy tắc phía sau quy về lớp nào.
- Có các mục riêng cho Adding components, Removing or renaming, Moving components between files, Moving into oneofs, Changing the type of fields, Changing string length, Changing resource names, Semantic changes: tra theo loại thay đổi được.
- Nêu cả ca tinh vi: thêm phân trang về sau với page\_size mặc định nhỏ hơn số trước đây trả về sẽ khiến client cũ tưởng đã lấy hết.
- Ghi rõ phạm vi áp dụng: giả định nhiều consumer không kiểm soát được lịch cập nhật; API nội bộ có thể nới.

**Học được:**

- Đổi tên = xóa + thêm: thêm cái mới, giữ cái cũ, và quy định hành vi khi hai giá trị xung đột.
- Trường client điền phải có hành vi mặc định trùng hành vi trước khi trường tồn tại; không thêm trường bắt buộc vào request cũ.
- Tên tài nguyên không đổi, kể cả khi lên major version; tập tên hợp lệ cũng không nên đổi.
- Thay đổi ngữ nghĩa ngầm (kể cả hành vi chưa ghi tài liệu) vẫn bị coi là phá vỡ nếu client hợp lý dựa vào.

**Cách áp dụng:** Đọc 0180.md và dùng danh sách mục làm checklist review thay đổi API. Áp vào PR đổi hợp đồng API, kết hợp công cụ phát hiện thay đổi phá vỡ (ví dụ cấu hình breaking của buf).

**Tránh/giới hạn:** Phần cụ thể về proto, oneof, include C++ chỉ đúng với protobuf. Giấy phép CC-BY 4.0: ghi nguồn khi trích. Đây là chỉ dẫn, không phải bộ kiểm tự động.

Điểm: nổi tiếng 2/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `aip/general/0180.md`, `aip/general/0158.md`, `LICENSE.md`.

Nguồn ghim: [aip/general/0180.md](<https://github.com/aip-dev/google.aip.dev/blob/b78e92a9bfdaa03013e32325ba84068ebc570cd8/aip/general/0180.md>), [aip/general/0158.md](<https://github.com/aip-dev/google.aip.dev/blob/b78e92a9bfdaa03013e32325ba84068ebc570cd8/aip/general/0158.md>), [LICENSE.md](<https://github.com/aip-dev/google.aip.dev/blob/b78e92a9bfdaa03013e32325ba84068ebc570cd8/LICENSE.md>).

## adidas: hướng dẫn REST đi kèm bộ luật Spectral cưỡng chế (7/10)

**Là khuôn chuẩn cho:** Khuôn biến hướng dẫn API bằng văn xuôi thành bộ luật lint chạy được và tóm tắt dạng danh sách.

[liên kết](https://github.com/adidas/api-guidelines/blob/222b294d13872d55befbf61b3ee60998fcb9e57b/adidas-spectral.yaml) · `adidas/api-guidelines` · license: MIT · ★ 404 (2026-12-18) · đọc mã tại `222b294d`

**Vì sao hay:**

- adidas-spectral.yaml (275 dòng) mở rộng spectral:oas và spectral:asyncapi rồi thêm 17 luật tiền tố adidas- (adidas-paths-kebab-case, adidas-headers-no-x-headers...).
- ruleset.md (23 dòng) tóm tắt toàn bộ luật bằng câu MUST/SHOULD ngắn, ví dụ lỗi dùng application/problem+json phải có title và detail, khớp với luật trong file yaml.
- rest-api-guidelines/evolution/versioning.md đặt nguyên tắc không phá client, không đưa phiên bản vào URI, và đổi không tương thích thì tạo biến thể tài nguyên mới (ví dụ /named-greeting).
- Cấu trúc thư mục tách general-guidelines, rest-api-guidelines (core-principles, evolution, message...), asynchronous-api-guidelines.

**Học được:**

- Mỗi quy tắc quan trọng của hướng dẫn có một luật lint tương ứng cùng tên rõ nghĩa.
- Giữ một trang tóm tắt luật ngắn để người đọc nắm trong một phút, và trỏ documentationUrl về đó.
- Chuẩn hóa mã quốc tế (ISO 8601, 639, 3166, 4217) trong luật dữ liệu.
- Đổi không tương thích ngược thì thêm biến thể tài nguyên, giữ biến thể cũ.

**Cách áp dụng:** Đọc ruleset.md rồi adidas-spectral.yaml và versioning.md. Dùng làm mẫu khi biến hướng dẫn API của một tổ chức thành bộ luật Spectral.

**Tránh/giới hạn:** Repo ít sao, cập nhật gần nhất 2025-09; một số luật (đặc biệt phần oas2) dùng regex yếu hoặc lỗi thời, ví dụ mẫu match của adidas-definitions-camelCase chưa chắc đúng. Phần HAL bắt buộc là chọn của adidas, không phải chuẩn chung. Chưa chạy bộ luật.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `adidas-spectral.yaml`, `ruleset.md`, `rest-api-guidelines/evolution/versioning.md`, `LICENSE`.

Nguồn ghim: [adidas-spectral.yaml](<https://github.com/adidas/api-guidelines/blob/222b294d13872d55befbf61b3ee60998fcb9e57b/adidas-spectral.yaml>), [ruleset.md](<https://github.com/adidas/api-guidelines/blob/222b294d13872d55befbf61b3ee60998fcb9e57b/ruleset.md>), [rest-api-guidelines/evolution/versioning.md](<https://github.com/adidas/api-guidelines/blob/222b294d13872d55befbf61b3ee60998fcb9e57b/rest-api-guidelines/evolution/versioning.md>), [LICENSE](<https://github.com/adidas/api-guidelines/blob/222b294d13872d55befbf61b3ee60998fcb9e57b/LICENSE>).

## Swagger Petstore: định nghĩa OpenAPI 3.0 mẫu theo kiểu design-first (7/10)

**Là khuôn chuẩn cho:** Khuôn một file OpenAPI nhỏ nhưng đủ phần: info, tags, operationId, tham số, nhiều media type, phản hồi, bảo mật.

[liên kết](https://github.com/swagger-api/swagger-petstore/blob/5cb909fc7780bc708151bce0014939acba8b212a/src/main/resources/openapi.yaml) · `swagger-api/swagger-petstore` · license: Apache-2.0 · ★ 337 (2026-12-18) · đọc mã tại `5cb909fc`

**Vì sao hay:**

- src/main/resources/openapi.yaml (839 dòng) có 19 operationId đặt kiểu động từ-danh từ (updatePet, findPetsByStatus, getInventory...) và tag pet/store/user.
- findPetsByStatus khai báo tham số query có enum (available, pending, sold) và default, phản hồi 200 cả application/json lẫn application/xml, lỗi 400 và default 'Unexpected error'.
- Hai kiểu bảo mật: petstore\_auth (oauth2 implicit, scope write:pets/read:pets) và api\_key (header), gắn vào từng thao tác.
- info có contact, license, termsOfService, externalDocs và servers: phần siêu dữ liệu mà các luật lint thường đòi.

**Học được:**

- Đặt operationId duy nhất, ổn định, theo một cách đặt tên cho sinh SDK.
- Khai báo enum và default ngay trong schema tham số thay vì chỉ mô tả bằng chữ.
- Đưa $ref tới components để tái dùng schema; mô tả từng lỗi có thể xảy ra.
- Khai báo scope OAuth theo từng thao tác.

**Cách áp dụng:** Đọc phần info/tags, một vài thao tác pet và cuối file components/securitySchemes. Dùng làm bản mẫu nhỏ khi dạy OpenAPI hoặc làm fixture cho lint, nhưng sửa các điểm yếu bên dưới.

**Tránh/giới hạn:** Là mẫu minh họa, không phải mẫu thiết kế REST tốt nhất: lỗi default chỉ có mô tả chữ, không có schema lỗi; vài tên đường dẫn kiểu RPC (/pet/findByStatus); oauth2 implicit đã lỗi thời. Dùng khi biết rõ giới hạn.

Điểm: nổi tiếng 2/3 · chất lượng 2/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `src/main/resources/openapi.yaml`, `LICENSE`.

Nguồn ghim: [src/main/resources/openapi.yaml](<https://github.com/swagger-api/swagger-petstore/blob/5cb909fc7780bc708151bce0014939acba8b212a/src/main/resources/openapi.yaml>), [LICENSE](<https://github.com/swagger-api/swagger-petstore/blob/5cb909fc7780bc708151bce0014939acba8b212a/LICENSE>).
