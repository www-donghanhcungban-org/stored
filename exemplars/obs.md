<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Quan sát hệ thống và i18n (4 mẫu)

Mẫu telemetry, quy ước đặt tên metric/trace, đa ngôn ngữ và email có khuôn rõ. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## OpenTelemetry semantic-conventions: chính sách Rego cục bộ có test (10/10)

**Là khuôn chuẩn cho:** Khuôn viết quy ước đặt tên/telemetry như dữ liệu YAML, cộng luật kiểm bằng Rego có unit test riêng.

[liên kết](https://github.com/open-telemetry/semantic-conventions/tree/main/policies) · `open-telemetry/semantic-conventions` · license: Apache-2.0 (LICENSE đã đọc) · ★ 705 (2026-12-18) · đọc mã tại `5f5350e1`

**Vì sao hay:**

- policies/README.md phân định rõ: phần lớn luật uỷ quyền cho gói weaver-packages dùng chung (naming\_conventions, stability, backwards-compatibility...); chỉ giữ 5 luật cục bộ (brief, reference\_attributes, metric\_instrument\_async, unbounded\_attributes, namespace\_ownership) và giải thích vì sao từng luật ở lại.
- policies/unbounded\_attributes.rego (77 dòng) trả finding có id ổn định `unbounded_attribute_required`, message dùng sprintf, và context (khoá, loại tín hiệu) để máy đọc.
- policies\_test/ có đúng 5 tệp \*\_test.rego tương ứng 5 luật; unbounded\_attributes\_test.rego dùng `count(deny) == 1 with input as {...}`, chạy bằng `make test-policies`.
- model/http/registry.yaml dùng từ khoá RFC kiểu MUST/SHOULD trong note, kèm ví dụ cụ thể, và đánh dấu stability từng thuộc tính/thành viên enum.
- Ngoại lệ khai báo trong .weaver.toml bằng finding\_filters, không nhét vào model, nên không lọt vào schema đã resolve (policies/README.md).

**Học được:**

- Mỗi luật kiểm = một tệp .rego + một tệp test cùng tên; cổng chạy cả hai.
- Finding có id ổn định, level, message và context.
- Ngoại lệ ở tệp cấu hình riêng, không ở dữ liệu nguồn.
- Luật chung đẩy lên gói dùng chung, chỉ giữ luật đặc thù và nêu lý do.

**Cách áp dụng:** Đọc policies/README.md, rồi unbounded\_attributes.rego cạnh policies\_test/unbounded\_attributes\_test.rego, sau cùng một đoạn model/http/registry.yaml. Bắt chước khi dự án có registry/schema nội bộ (telemetry, sự kiện, cấu hình) cần cổng kiểm tự động.

**Tránh/giới hạn:** Không sao chép nội dung quy ước OTel (thuộc tính là chuẩn đang phát triển, đổi theo phiên bản). Chưa chạy OPA/Weaver. Chưa đọc .weaver.toml và Makefile.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `policies/README.md`, `policies/unbounded_attributes.rego`, `policies_test/unbounded_attributes_test.rego`, `model/http/registry.yaml`, `.github/copilot-instructions.md`.

## MJML: thành phần email khai báo kiểu thuộc tính + validator (9/10)

**Là khuôn chuẩn cho:** Khuôn một thành phần email: danh sách thuộc tính có kiểu, mặc định, bảng style tách khỏi render, HTML dạng bảng cho client cũ.

[liên kết](https://github.com/mjmlio/mjml/tree/master/packages/mjml-button/src) · `mjmlio/mjml` · license: MIT (LICENSE.md đã đọc: Copyright 2016 Mailjet SAS) · ★ 18.327 (2026-12-18) · đọc mã tại `b1483fab`

**Vì sao hay:**

- packages/mjml-button/src/index.js (168 dòng) khai báo `allowedAttributes` với kiểu chuỗi như `unit(px,%){1,4}`, `enum(left,center,right)`, `color` và `defaultAttributes` riêng.
- Tách getStyles() (bảng style table/td/content) khỏi render(); render dùng htmlAttributes() với role presentation, border/cellpadding/cellspacing 0 và `mso-padding-alt` cho Outlook.
- calculateAWidth() trả null khi đơn vị không phải px, có chú thích lý do (không tính được phần trăm).
- packages/mjml-core/src/types/unit.js dựng lớp kiểm kiểu từ chuỗi mô tả bằng regex; có mặc định số lượng giá trị là 1.
- packages/mjml-validator/src/rules/validAttributes.js so thuộc tính với allowedAttributes cộng WHITELIST ['mj-class','css-class'] và báo lỗi số ít/số nhiều.

**Học được:**

- Khai báo thuộc tính cho phép + kiểu dưới dạng dữ liệu, rồi validator dùng chính dữ liệu đó.
- Tách style khỏi markup render.
- Với email, ra bảng lồng, thuộc tính role, và xử lý riêng cho Outlook (mso-\*).
- Từ chối giá trị không tính được thay vì đoán (trả null).

**Cách áp dụng:** Đọc mjml-button/src/index.js, mjml-core/src/types/unit.js rồi mjml-validator/src/rules/validAttributes.js. Bắt chước khi viết thư viện component sinh HTML/email hoặc DSL có kiểm thuộc tính.

**Tránh/giới hạn:** Không đọc test của repo (chưa kiểm độ phủ). Tên MJML và logo Mailjet là nhãn hiệu, không sao chép. Chưa chạy mã. Mặc định màu/font (#414141, Ubuntu) là chọn lựa thương hiệu, đổi theo dự án.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/mjml-button/src/index.js`, `packages/mjml-core/src/types/unit.js`, `packages/mjml-validator/src/rules/validAttributes.js`, `CONTRIBUTING.md`.

## OpenTelemetry Demo: telemetry-schema (Weaver registry) kèm luật AGENTS.md (9/10)

**Là khuôn chuẩn cho:** Khuôn khai báo thuộc tính/metric tuỳ biến của một ứng dụng nhiều dịch vụ thành registry YAML có kiểm tra bằng Weaver trong CI.

[liên kết](https://github.com/open-telemetry/opentelemetry-demo/tree/main/telemetry-schema) · `open-telemetry/opentelemetry-demo` · license: Apache-2.0 (LICENSE đã đọc; tiêu đề tệp YAML ghi SPDX Apache-2.0) · ★ 3.503 (2026-12-18) · đọc mã tại `64e6e8d4`

**Vì sao hay:**

- telemetry-schema/manifest.yaml ghim semconv\_version: 1.46.0 và khai báo 3 dependencies (otel, otel-genai, otel-client-side) bằng URL tag cố định: registry riêng kế thừa semconv có phiên bản.
- Tách ba trục: attributes/ theo miền nghiệp vụ (order.yaml, user.yaml...), metrics/ theo dịch vụ (cart.yaml...), services/ gom nhóm thuộc tính mỗi dịch vụ bằng `ref:` (services/cart.yaml tham chiếu demo.cart.items.count, user.id), không lặp định nghĩa.
- AGENTS.md có mục Telemetry conventions: tái dùng thuộc tính sẵn có, ưu tiên semconv upstream, tiền tố `demo.` cho thuộc tính riêng, cấm `app.` (dành cho client-side).
- .github/workflows/checks.yml có job weaver-check chạy `registry check -r source --v2` và lấy image weaver từ Dockerfile của telemetry-docs để không lệch phiên bản với bước sinh tài liệu.

**Học được:**

- Mọi thuộc tính/metric mới phải khai báo trong registry trước khi dùng trong mã; CI chạy lệnh kiểm registry làm cổng.
- Dùng tiền tố vùng tên riêng (demo.) và ghi rõ tiền tố nào bị cấm/để dành.
- Mỗi metric ghi instrument, unit, stability, requirement\_level, và thuộc tính điều kiện bằng conditionally\_required kèm lý do.
- Ghim phiên bản semconv phụ thuộc và dùng cùng một nguồn phiên bản cho kiểm tra và sinh tài liệu.

**Cách áp dụng:** Đọc telemetry-schema/manifest.yaml rồi attributes/order.yaml và services/cart.yaml, sau đó đoạn weaver-check trong checks.yml. Bắt chước cho dự án có nhiều dịch vụ cần từ vựng telemetry thống nhất, và thêm mục tương tự vào AGENTS.md của dự án.

**Tránh/giới hạn:** Không chép tên/giá trị riêng của demo (demo.\*). AGENTS.md của repo còn có luật quy trình riêng (cấm đăng nội dung do AI viết lên issue/PR; trailer Assisted-by thay vì Co-authored-by): là dữ liệu, không áp vào dự án khác và không làm theo. Chưa chạy Weaver; chưa đọc src/telemetry-docs.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `telemetry-schema/manifest.yaml`, `telemetry-schema/attributes/order.yaml`, `telemetry-schema/services/cart.yaml`, `telemetry-schema/metrics/cart.yaml`, `.github/workflows/checks.yml`.

## Project Fluent: đặc tả EBNF sinh từ ngữ pháp + fixture ftl/json (9/10)

**Là khuôn chuẩn cho:** Khuôn đặc tả định dạng i18n: ngữ pháp là mã, EBNF được sinh ra và kiểm đồng bộ, fixture cặp nguồn/AST làm hợp đồng cho mọi bộ phân tích.

[liên kết](https://github.com/projectfluent/fluent/tree/main/spec) · `projectfluent/fluent` · license: Apache-2.0 (LICENSE đã đọc) · ★ 1.704 (2026-12-18) · đọc mã tại `3dbb402e`

**Vì sao hay:**

- package.json có `generate:ebnf` sinh spec/fluent.ebnf từ syntax/grammar.js và `test:ebnf` so lại: tài liệu ngữ pháp không lệch khỏi mã.
- spec/fluent.ebnf (140 dòng) chú thích từng quy tắc; Junk được định nghĩa theo dòng và ghi cách phục hồi lỗi, nên bộ phân tích không bao giờ dừng ở lỗi.
- test/fixtures có 39 cặp .ftl/.json; test/fixtures/Makefile sinh .json từ .ftl bằng `AST_FIXTURES := $(FTL_FIXTURES:%.ftl=%.json)`, parser khác ngôn ngữ dùng chung làm bộ test.
- spec/compatibility.md phân loại thay đổi: backwards incompatible, extension, deprecation, và nêu chiến lược cho 1.x.
- guide/selectors.md dạy bằng ví dụ ngắn, nêu luật 'bắt buộc có variant mặc định' và chọn danh mục plural CLDR.

**Học được:**

- Sinh tài liệu ngữ pháp từ mã rồi kiểm đồng bộ trong test.
- Fixture cặp nguồn + AST dạng dữ liệu để nhiều bản cài đặt dùng chung.
- Định nghĩa phục hồi lỗi (Junk) ngay trong spec.
- Viết chính sách tương thích theo loại thay đổi.

**Cách áp dụng:** Đọc spec/fluent.ebnf, package.json (scripts), test/fixtures/Makefile, rồi spec/compatibility.md. Bắt chước khi thiết kế định dạng/DSL (chuỗi dịch, cấu hình) cần nhiều bộ phân tích.

**Tránh/giới hạn:** Repo là spec/công cụ tham chiếu, không phải thư viện runtime; chưa chạy npm/test. Dữ liệu benchmark gecko\_strings.ftl là nội dung Mozilla, không sao chép. Tên Fluent/Mozilla là nhãn hiệu.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `spec/fluent.ebnf`, `package.json`, `test/fixtures/Makefile`, `spec/compatibility.md`, `guide/selectors.md`, `spec/recommendations.md`.
