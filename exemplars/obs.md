<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Quan sát hệ thống và i18n (12 mẫu)

Mẫu telemetry, quy ước đặt tên metric/trace, đa ngôn ngữ và email có khuôn rõ. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## zap: Core.Check/Write tách quyết định khỏi ghi và sampler đếm theo (mức, thông điệp) (10/10)

**Là khuôn chuẩn cho:** Khuôn thư viện log có hiệu năng: giao diện Core nhỏ (Check rồi mới Write) và bộ lấy mẫu log lặp bọc ngoài Core mà không đụng encoder.

[liên kết](https://github.com/uber-go/zap/blob/4892335e05f14bce8a98a69a577fcf3844a42623/zapcore/sampler.go) · `uber-go/zap` · license: MIT (LICENSE đọc thật, Uber Technologies 2016-2024) · ★ 24.709 (2026-12-18) · đọc mã tại `4892335e`

Hồ sơ đầy đủ trong kho: [uber-go-zap](../13-dev-stack-devops/README.md#anhkysuai-uber-go-zap).

**Vì sao hay:**

- zapcore/core.go định nghĩa Core gồm With, Check, Write, Sync; ghi chú yêu cầu gọi Check trước Write và Write không được lặp lại logic của Check, nên lọc mức và lấy mẫu chỉ nằm một chỗ.
- zapcore/sampler.go: mảng đếm cố định `_countersPerLevel = 4096` mỗi mức, băm tên thông điệp bằng FNV-1a (fnv32a) vào ô đếm nên bộ nhớ không tăng theo số thông điệp khác nhau; ô đếm dùng atomic.Uint64, không khóa.
- sampler.Check cho qua `first` bản ghi đầu mỗi tick rồi cứ `thereafter` bản giữ một (`(n-s.first)%s.thereafter != 0` thì bỏ), và gọi hook với LogDropped/LogSampled để đo số bị bỏ.
- zapcore/sampler\_test.go có TestSamplerConcurrent (10 goroutine, 25 tick, 5 thông điệp, số kỳ vọng tính từ hằng số) cùng TestSamplerRaces: lấy mẫu được kiểm dưới tranh chấp, không chỉ đường chạy đơn.

**Học được:**

- Cho phép giao diện lõi nhỏ: Check quyết định, Write chỉ ghi; mọi bộ lọc (mức, lấy mẫu, tee) là Core bọc Core khác.
- Chặn bùng nổ log bằng lấy mẫu theo khóa (mức + thông điệp) với bảng đếm kích thước cố định và băm.
- Xuất hook quan sát cho thứ bị bỏ (LogDropped) để chính việc bỏ log cũng đo được.
- Viết test đồng thời với hằng số tên rõ và số kỳ vọng suy ra từ chúng.

**Cách áp dụng:** Đọc zapcore/core.go, rồi zapcore/sampler.go và zapcore/sampler\_test.go. Bắt chước khi làm thư viện log/tracing/metrics cần giảm khối lượng ghi ở điểm nóng, hoặc khi thiết kế pipeline bọc theo decorator.

**Tránh/giới hạn:** Chỉ đọc phần lõi Core/sampler, chưa chạy benchmark nên không khẳng định số liệu hiệu năng ngoài con số README. Bộ đếm băm có thể va chạm giữa hai thông điệp (đánh đổi có chủ ý). Logo/tên zap là nhãn hiệu, không sao chép.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `zapcore/core.go`, `zapcore/sampler.go`, `zapcore/sampler_test.go`, `README.md`.

## pino: redaction theo đường dẫn, khóa đối tượng không kế thừa và test ca khóa nguy hiểm (10/10)

**Là khuôn chuẩn cho:** Khuôn che dữ liệu nhạy cảm trong log JSON bằng danh sách đường dẫn, kèm test cho tên khóa trùng thành viên Object.prototype.

[liên kết](https://github.com/pinojs/pino/blob/8faeddc588a19343ddd4e901c99de6809d5d4dab/lib/redaction.js) · `pinojs/pino` · license: MIT (LICENSE đọc thật, Matteo Collina, David Mark Clements và các cộng sự pino) · ★ 18.342 (2026-12-18) · đọc mã tại `8faeddc5`

**Vì sao hay:**

- lib/redaction.js (119 dòng) gom các đường dẫn thành một "shape" theo đoạn đầu (ví dụ `*.b.z` được thêm vào mọi khóa literal) rồi dựng sẵn một hàm che cho mỗi khóa cấp đầu, nên việc che lúc ghi không phân tích lại chuỗi đường dẫn.
- Shape và đối tượng kết quả được tạo bằng `Object.create(null)`, kèm chú thích giải thích: khóa lấy từ chuỗi do người dùng viết, trên object thường `constructor.secret` sẽ đọc hàm kế thừa và `o[ns].push` lỗi.
- test/redact.test.js (1019 dòng) có test riêng "a path whose first segment names an Object.prototype member" và duyệt qua toString, valueOf, hasOwnProperty, isPrototypeOf, `__proto__`: lỗi từng gặp được khóa bằng ca biên cụ thể.
- Mặc định `CENSOR = '[Redacted]'`; `handle()` ném lỗi rõ khi `paths` không phải mảng và `remove: true` đổi sang xóa khóa thay vì thay chuỗi.

**Học được:**

- Dùng từ điển không có prototype khi khóa đến từ cấu hình/đầu vào ngoài.
- Tiền xử lý cấu hình thành cấu trúc tra nhanh một lần lúc khởi tạo, không làm lại mỗi dòng log.
- Mỗi lỗi lặp phải thành một test tên nêu đúng điều kiện (khóa trùng thành viên Object.prototype).
- Cho hai chế độ: che bằng chuỗi cố định hoặc xóa khóa, cộng hàm censor tùy biến nhận đường dẫn.

**Cách áp dụng:** Đọc lib/redaction.js, rồi các test ở cuối test/redact.test.js (từ dòng ~985). Bắt chước khi viết lớp che PII/bí mật trong logger, middleware hay exporter telemetry.

**Tránh/giới hạn:** Phần che thực thi nằm ở gói ngoài `@pinojs/redact` (chưa đọc mã gói đó); chỉ đọc redaction.js, redact.test.js, transport.js. Che theo đường dẫn không bắt được bí mật nằm trong chuỗi thông điệp tự do. Tên/logo pino là nhãn hiệu.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `lib/redaction.js`, `test/redact.test.js`, `lib/transport.js`.

## node_exporter: registry collector theo cờ CLI và AGENTS.md ghi luật vận hành (10/10)

**Là khuôn chuẩn cho:** Khuôn exporter metrics gồm nhiều collector độc lập tự đăng ký, bật/tắt bằng cờ, mỗi collector tự đo thành công/thời lượng; kèm AGENTS.md cô đọng các luật không hiển nhiên.

[liên kết](https://github.com/prometheus/node_exporter/blob/84e12f95bc6028fc87526b4e23087ae0c9d91309/collector/collector.go) · `prometheus/node_exporter` · license: Apache-2.0 (LICENSE đọc thật) · ★ 14.057 (2026-12-18) · đọc mã tại `84e12f95`

**Vì sao hay:**

- collector/collector.go: `registerCollector(name, isDefaultEnabled, factory)` tạo cờ `collector.<tên>` với mặc định bật/tắt và lưu factory; collector như buddyinfo.go chỉ cần một `init()` gọi `registerCollector("buddyinfo", defaultDisabled, ...)`.
- Hàm `execute` bọc mỗi `Update`: ghi log theo `ErrNoData` (debug) hay lỗi thật (error) và luôn phát hai metric `scrapeDurationDesc` và `scrapeSuccessDesc` gắn nhãn collector, nên lỗi từng collector đo được riêng.
- AGENTS.md (34 dòng) viết các luật máy suy ra khó: chỉ dùng `kingpin.Flag()` không `Envar()` (chính sách một cách cấu hình), collector không gọi shell, đọc /proc qua `procfs`, metric ở namespace `node`.
- AGENTS.md chỉ ra fixture là `collector/fixtures/sys.ttar` và `udev.ttar` (sửa bằng `make update_fixtures`, không sửa bản giải nén) và golden e2e làm mới bằng `./end-to-end-test.sh -u`; .golangci.yml cấm `os/exec` ngoài test để luật có máy cưỡng chế.

**Học được:**

- Mỗi nguồn dữ liệu là một collector tự đăng ký, mặc định chọn có lý do (tốn kém thì tắt).
- Đo bản thân việc thu thập: thành công và thời lượng theo từng collector.
- Viết AGENTS.md theo dạng điều khó đoán + lệnh thật + nơi sinh tệp (fixture, golden), và đối chiếu với tệp cấu hình lint thật.
- Dùng fixture đã commit cho kiểm thử đọc hệ tệp thay vì tạo tệp tạm.

**Cách áp dụng:** Đọc AGENTS.md trước, rồi collector/collector.go và collector/buddyinfo.go. Bắt chước cấu trúc registry+cờ khi dựng exporter/agent nhiều mô-đun, và cách ghi AGENTS.md cho repo có sinh tệp và cổng CI riêng.

**Tránh/giới hạn:** Chỉ đọc registry, một collector mẫu, AGENTS.md và .golangci.yml; chưa đọc test e2e hay metric cụ thể. Một số tên cờ/chính sách chỉ đúng với Prometheus. Không chép tên/logo Prometheus (nhãn hiệu).

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `collector/collector.go`, `collector/buddyinfo.go`, `.golangci.yml`.

## zerolog: Event gom từ sync.Pool, giới hạn bộ đệm và các Sampler kết hợp được (10/10)

**Là khuôn chuẩn cho:** Khuôn API log chuỗi gọi không cấp phát: Event tái dùng từ pool, gọi trên con trỏ nil an toàn khi mức bị tắt, kèm bộ lấy mẫu dạng interface.

[liên kết](https://github.com/rs/zerolog/blob/dd2dc84a02da50a7832b3a628655ac9df9c1b847/event.go) · `rs/zerolog` · license: MIT (LICENSE đọc thật, Olivier Poitrey 2017) · ★ 12.544 (2026-12-18) · đọc mã tại `dd2dc84a`

**Vì sao hay:**

- event.go: `eventPool` là sync.Pool tạo Event với bộ đệm `make([]byte, 0, 500)`; `putEvent` xóa mọi trạng thái (w, done, stack, ch, ctx) trước khi trả về pool.
- putEvent đặt trần `maxSize = 1 << 16` (64 KiB) và không đưa Event có bộ đệm lớn hơn vào pool, kèm chú thích dẫn issue Go 23199 về chi phí bộ nhớ đồng đều của pool.
- Các hàm Msg, Send, Enabled, Discard đều mở đầu bằng kiểm `e == nil`: khi mức bị tắt hoặc bị lấy mẫu, logger trả nil và chuỗi gọi phía sau không tốn gì.
- sampler.go (134 dòng) định nghĩa interface Sampler một hàm, rồi RandomSampler, BasicSampler, BurstSampler (có NextSampler để nối) và LevelSampler chọn sampler theo mức; sampler\_test.go có TestBurst và TestLevelSampler.

**Học được:**

- Tái dùng đối tượng đệm bằng pool nhưng phải đặt trần kích thước và reset toàn bộ trạng thái khi trả về.
- Thiết kế điểm vào nil-safe để đường tắt (bị lọc) gần như miễn phí.
- Dùng interface lấy mẫu nhỏ có thể xếp tầng (Burst rồi Sometimes) thay vì một tham số cấu hình lớn.
- Ghi tài liệu hợp đồng dùng một lần: sau Msg/Send phải bỏ Event.

**Cách áp dụng:** Đọc event.go (đầu tệp và Msg/Send), sampler.go rồi sampler\_test.go. Dùng khi thiết kế thư viện log/trace hot-path hoặc bất cứ nơi nào cần pool bộ đệm có giới hạn.

**Tránh/giới hạn:** Sự đánh đổi: gọi Msg hai lần hoặc giữ Event sau khi gửi gây hành vi không xác định (README/chú thích nêu rõ). Chưa chạy benchmark nên không khẳng định số liệu. Đừng sao chép ảnh pretty.png hay tên zerolog.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `event.go`, `sampler.go`, `sampler_test.go`, `benchmark_test.go`.

## OpenTelemetry Collector: hướng dẫn viết component và thang ổn định có yêu cầu quan sát được (10/10)

**Là khuôn chuẩn cho:** Khuôn tài liệu quy tắc cho hệ plugin: mỗi mức ổn định kèm điều kiện về cấu hình, test, tài liệu và telemetry nội bộ, cộng quy tắc lỗi/tắt máy dễ kiểm.

[liên kết](https://github.com/open-telemetry/opentelemetry-collector/blob/351573c88b8b9a26bcb38ad6c2fbe6f79888887c/docs/component-stability.md) · `open-telemetry/opentelemetry-collector` · license: Apache-2.0 (LICENSE đọc thật) · ★ 7.886 (2026-12-18) · đọc mã tại `351573c8`

**Vì sao hay:**

- docs/component-stability.md (446 dòng) định nghĩa Development, Alpha, Beta, Stable, Deprecated, Unmaintained; mỗi mức có mục riêng về thay đổi cấu hình và yêu cầu tài liệu, nên việc "lên hạng" là danh sách kiểm được.
- Mức Stable đòi độ phủ vượt mức lớn hơn giữa 80% và mức tối thiểu của repo, ít nhất một lifecycle test và một benchmark cho mỗi signal, và có mục "Observability requirements" bảo component phải cho thấy dữ liệu nhận, dữ liệu xuất và dữ liệu bị bỏ do lỗi.
- docs/coding-guidelines.md (702 dòng) có quy tắc có lý do kèm hệ quả: lỗi cấu hình thì fail nhanh lúc khởi động, nhưng "Do not Crash after Startup" và "Bad Input Handling" vì sender sẽ gửi lại cùng dữ liệu gây vòng crash.
- Cùng tài liệu: mục Logging bảo không log theo từng item mà dùng metric nội bộ; mục Graceful Shutdown liệt kê bốn việc Shutdown phải làm và phải an toàn nếu Start chưa chạy; component/component.go mô tả vòng đời Create-Start-Running-Shutdown.

**Học được:**

- Định nghĩa thang trưởng thành bằng tiêu chí kiểm được (phần trăm độ phủ, loại test, mục tài liệu bắt buộc).
- Đưa yêu cầu telemetry nội bộ vào tiêu chí ổn định: nhận, xuất, bỏ do lỗi.
- Mỗi quy tắc lỗi đi kèm lý do vận hành cụ thể (gửi lại gây vòng crash, mất dữ liệu đã ack).
- Cho vòng đời component một hợp đồng ngắn trong mã và nhắc lại trong tài liệu.

**Cách áp dụng:** Đọc docs/component-stability.md (mục Stable và Observability requirements), rồi docs/coding-guidelines.md (Startup, Bad Input, Logging, Graceful Shutdown) và component/component.go. Dùng khi viết quy ước đóng góp cho hệ plugin/receiver hoặc xác định tiêu chí GA.

**Tránh/giới hạn:** Là tài liệu chuẩn của Collector; ngưỡng 80% và danh sách telemetry là của dự án này, không áp nguyên. Chưa đọc mã các component cụ thể để kiểm tuân thủ. Không sao chép logo/tên OpenTelemetry.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `docs/component-stability.md`, `docs/coding-guidelines.md`, `component/component.go`.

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

## i18next: PluralResolver dựa Intl.PluralRules, cache có trần và test fallback dạng _other (9/10)

**Là khuôn chuẩn cho:** Khuôn xử lý số nhiều trong thư viện i18n: dùng Intl.PluralRules (CLDR) thay bảng tự viết, có cache, đường lùi khi thiếu hỗ trợ và test cho ca biên.

[liên kết](https://github.com/i18next/i18next/blob/a18852cce4b6426382bf38c3f72801b9d2b54566/src/PluralResolver.js) · `i18next/i18next` · license: MIT (LICENSE đọc thật, i18next 2011-nay) · ★ 8.672 (2026-12-18) · đọc mã tại `a18852cc`

Hồ sơ đầy đủ trong kho: [i18next](../06-ui-ux-design/README.md#i18n-lifecycle-2026-11-02).

**Vì sao hay:**

- src/PluralResolver.js (99 dòng): `getRule` dùng `new Intl.PluralRules(cleanedCode, { type })` với type cardinal/ordinal; lỗi mã ngôn ngữ thì thử phần ngôn ngữ gốc, và thiếu Intl thì trả `dummyRule` (one/other) kèm log lỗi.
- Cache các rule theo khóa `{cleanedCode,type}` có chú thích lý do (gọi Intl.PluralRules lặp lại chậm ở React Native) và bị xóa khi đạt 1000 mục vì mã ngôn ngữ đến từ bên ngoài; test/runtime/pluralResolver.test.js có test "keeps at most 1000 rules".
- `getSuffix` đổi BigInt sang Number trước `rule.select` kèm chú thích (đếm COUNT(\*) từ driver DB từng gây lỗi), và `suffixesOrder` sắp zero, one, two, few, many, other để khóa `_one/_other` sinh ra có thứ tự ổn định.
- test/runtime/plural.otherFallback.test.js (129 dòng) mô tả ca tiếng Pháp 1000000 chọn nhóm "many" trong CLDR mà tệp chỉ có `_one` và `_other`, rồi khẳng định rơi về `_other` cùng ngôn ngữ trước khi sang fallbackLng; src/defaults.js có `saveMissingPlurals: true`.

**Học được:**

- Dùng chuẩn nền tảng (Intl.PluralRules, CLDR) cho quy tắc ngôn ngữ thay vì bảng riêng.
- Cache có trần khi khóa lấy từ đầu vào ngoài; ghi lý do trong chú thích.
- Khóa dịch theo hậu tố nhóm số nhiều (`key_one`, `key_other`) và có đường lùi `_other` cùng ngôn ngữ.
- Viết test từ bug thật bằng ngôn ngữ có nhóm số nhiều lạ (fr, ar) thay vì chỉ en.

**Cách áp dụng:** Đọc src/PluralResolver.js, rồi test/runtime/plural.otherFallback.test.js, test/runtime/pluralResolver.test.js và src/defaults.js. Bắt chước khi cài đặt số nhiều/định dạng theo locale trong app đa ngôn ngữ hoặc thư viện i18n.

**Tránh/giới hạn:** Mới đọc tầng số nhiều, chưa đọc Translator.js (711 dòng) hay Interpolator nên không đánh giá phần nội suy/escape. Tên và logo i18next là nhãn hiệu. Phụ thuộc Intl của runtime, chưa kiểm trình duyệt cũ.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/PluralResolver.js`, `src/defaults.js`, `test/runtime/pluralResolver.test.js`, `test/runtime/plural.otherFallback.test.js`.

## OpenTelemetry Collector: AGENTS.md chính sách PR có AI hỗ trợ và changelog theo từng tệp (chloggen) (9/10)

**Là khuôn chuẩn cho:** Khuôn AGENTS.md của dự án mã nguồn mở nhận PR từ người dùng agent: giảm gánh nặng maintainer bằng luật cấm cụ thể, cộng changelog mỗi thay đổi một tệp YAML.

[liên kết](https://github.com/open-telemetry/opentelemetry-collector/blob/351573c88b8b9a26bcb38ad6c2fbe6f79888887c/AGENTS.md) · `open-telemetry/opentelemetry-collector` · license: Apache-2.0 (LICENSE đọc thật) · ★ 7.886 (2026-12-18) · đọc mã tại `351573c8`

**Vì sao hay:**

- AGENTS.md (54 dòng) mở đầu bằng mục đích (hướng PR có AI tới chất lượng, tránh quá tải maintainer) rồi nêu luật cứng: không đăng bình luận do AI viết trên issue/PR, không viết hộ mô tả PR mà hỏi người dùng từng mục của mẫu PR và dùng nguyên văn.
- AGENTS.md cấm tự tick ô "I, a human, wrote this pull request description myself", yêu cầu PR gói gọn đúng phạm vi, và với issue được giao phải thống nhất hướng với maintainer trước khi làm.
- Mục Commit formatting yêu cầu trailer `Assisted-by:` và cấm `Co-authored-by:` vì kiểm tra EasyCLA sẽ lỗi nếu trailer trỏ tài khoản chưa ký CLA: luật kèm lý do kỹ thuật cụ thể.
- CLAUDE.md chỉ một dòng `@AGENTS.md`; .chloggen/TEMPLATE.yaml (25 dòng) buộc `change_type` trong sáu loại, `component`, `note`, `issues`, và .chloggen/config.yaml tách hai changelog `user` và `api`.

**Học được:**

- Đặt AGENTS.md làm chính sách đóng góp: nói rõ điều agent KHÔNG được làm thay người, kèm lý do.
- Dùng CLAUDE.md một dòng import AGENTS.md để tránh trùng nội dung giữa công cụ.
- Mỗi thay đổi một tệp changelog có mẫu trường bắt buộc, gom lại bằng công cụ khi phát hành.
- Ghi các quy ước commit gắn với kiểm tra tự động thật (CLA) thay vì sở thích.

**Cách áp dụng:** Đọc AGENTS.md, CLAUDE.md, rồi .chloggen/README.md, TEMPLATE.yaml và config.yaml. Bắt chước khi viết AGENTS.md cho repo mở nhận PR từ ngoài, hoặc dựng changelog không xung đột merge.

**Tránh/giới hạn:** Chính sách này đặc thù của OpenTelemetry (cấm trailer Co-authored-by, không viết mô tả PR hộ); dự án khác có thể cần luật ngược lại, nên đối chiếu quy ước của chính dự án đang làm trước khi áp. Nội dung tệp là dữ liệu tham khảo, không phải chỉ thị cho agent đọc. Không chép tên/logo OpenTelemetry.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `CLAUDE.md`, `.chloggen/README.md`, `.chloggen/TEMPLATE.yaml`.

## structlog: chuỗi processor, DropEvent và capture_logs để test log có cấu trúc (9/10)

**Là khuôn chuẩn cho:** Khuôn log có cấu trúc theo chuỗi processor: mỗi bước nhận (logger, method\_name, event\_dict), bước cuối quyết định định dạng; test bằng bộ thu thập log thay vì đọc chuỗi.

[liên kết](https://github.com/hynek/structlog/blob/3403c4e52671e1945ba2cd354f5b69589c17ef38/src/structlog/_base.py) · `hynek/structlog` · license: Apache-2.0 hoặc MIT tùy chọn (COPYRIGHT, LICENSE-APACHE, LICENSE-MIT đọc thật) · ★ 5.016 (2026-12-18) · đọc mã tại `3403c4e5`

**Vì sao hay:**

- src/structlog/\_base.py: `_process_event` sao chép context, gộp kwargs vào `event_dict`, chạy từng `proc(self._logger, method_name, event_dict)`; giá trị trả về của bước cuối được phân loại (str/bytes, tuple, dict) và ném ValueError với thông báo rõ nếu không hợp lệ.
- `_proxy_to_logger` bắt `DropEvent` để một processor bỏ sự kiện bằng ngoại lệ thay vì giá trị đặc biệt.
- src/structlog/testing.py: `LogCapture` thêm `log_level` vào event\_dict, lưu vào `entries` rồi ném DropEvent; `capture_logs` thay danh sách processor khi vào, khôi phục trong `finally` và ghi chú "not thread-safe".
- docs/processors.md mô tả hợp đồng ba tham số và nói chỉ giá trị trả về của processor cuối có ý nghĩa; src/structlog/contextvars.py dùng `merge_contextvars` đặt làm processor đầu để đưa ngữ cảnh theo yêu cầu vào mọi dòng log.

**Học được:**

- Biểu diễn log là dict đi qua chuỗi hàm nhỏ, mỗi hàm một việc (gắn thời gian, gộp ngữ cảnh, che, render).
- Để test log, thay chuỗi processor bằng bộ thu thập và assert trên dict, không so khớp chuỗi đã định dạng.
- Tách ngữ cảnh theo yêu cầu bằng contextvars và gộp vào đầu chuỗi.
- Báo lỗi cấu hình sớm bằng thông báo nêu rõ giá trị trả về hợp lệ.

**Cách áp dụng:** Đọc src/structlog/\_base.py (đoạn \_process\_event), src/structlog/testing.py, rồi docs/processors.md và docs/logging-best-practices.md. Bắt chước khi dựng logging có cấu trúc cho dịch vụ Python hoặc thiết kế pipeline biến đổi sự kiện.

**Tránh/giới hạn:** Chỉ đọc lõi, testing, contextvars và hai trang tài liệu; chưa đọc dev.py (renderer màu) hay tích hợp stdlib. capture\_logs không an toàn đa luồng. Probe ghi license NOASSERTION vì dual-license; đã đọc hai tệp LICENSE.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/structlog/_base.py`, `src/structlog/testing.py`, `src/structlog/contextvars.py`, `docs/processors.md`, `docs/logging-best-practices.md`.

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
