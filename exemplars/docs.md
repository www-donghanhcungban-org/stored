<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Tài liệu và quy ước viết (9 mẫu)

Mẫu tài liệu, README, changelog, quy ước commit và khung viết để agent viết tài liệu tốt. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Prometheus: AGENTS.md rút từ review của maintainer + docs/stability.md (10/10)

**Là khuôn chuẩn cho:** Khuôn hướng dẫn đóng góp cho agent gồm tiền tố tiêu đề PR, khối release-notes, luật benchmark, kèm tài liệu cam kết ổn định API.

[liên kết](https://github.com/prometheus/prometheus/blob/main/AGENTS.md) · `prometheus/prometheus` · license: Apache-2.0 (LICENSE đã đọc) · ★ 68.427 (2026-12-18) · đọc mã tại `153df768`

Hồ sơ đầy đủ trong kho: [prometheus](../33-reliability-observability-operations/README.md#n2-prometheus).

**Vì sao hay:**

- AGENTS.md (176 dòng) tự nêu nguồn: các mẫu rút từ review PR đã merge; tiêu đề PR theo `area: short description` kèm danh sách tiền tố vùng (tsdb, promql, discovery/<name>...).
- Mỗi PR phải có khối `release-notes` (NONE hoặc [FEATURE]/[ENHANCEMENT]/[PERF]/[BUGFIX]/[SECURITY]/[CHANGE]) khớp phong cách CHANGELOG.
- Mục Performance: yêu cầu benchmark trước/sau bằng `go test -count=6 -benchmem`, kết quả dạng benchstat thô, kèm link commit before/after.
- Mục Library Use phân biệt lỗi của Prometheus với lỗi chỉ lộ khi dùng như thư viện Go: không gắn [BUGFIX], không backport; dẫn docs/stability.md.
- docs/stability.md liệt kê tường minh thứ ổn định cho 3.x (ngôn ngữ truy vấn, định dạng rule/config, v1 HTTP API...) và thứ không ổn định (Go API, giao diện web, metric của chính server). CLAUDE.md chỉ 1 dòng `@AGENTS.md`.

**Học được:**

- Rút luật agent từ review thật của maintainer, không từ lý thuyết.
- Mỗi PR có khối ghi chú phát hành bắt buộc, `NONE` khi không đổi hành vi người dùng.
- Yêu cầu bằng chứng đo cho tuyên bố hiệu năng.
- Viết rõ danh sách ổn định/không ổn định để agent biết đâu là hợp đồng công khai.

**Cách áp dụng:** Đọc AGENTS.md rồi docs/stability.md. Bắt chước mục release-notes, mục Performance và mục Scope Discipline cho dự án có vòng review dày; dùng stability.md làm khuôn khi cần chính sách tương thích.

**Tránh/giới hạn:** Luật là của Prometheus (Go, DCO sign-off, golangci-lint): không áp nguyên. Chỉ đọc tiêu đề của documentation/internal\_architecture.md. Không sao chép logo/thương hiệu.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `CLAUDE.md`, `docs/stability.md`, `documentation/internal_architecture.md`.

## Material for MkDocs: bộ tài liệu có ký hiệu chuẩn cho từng thuộc tính (10/10)

**Là khuôn chuẩn cho:** Khuôn viết tài liệu cấu hình/tính năng: mỗi mục gắn nhãn phiên bản, giá trị mặc định, cờ, tách trang theo việc cần làm.

[liên kết](https://github.com/squidfunk/mkdocs-material/blob/0bc75cdecc0dc64f10283c97cfbc438e484cefed/docs/conventions.md) · `squidfunk/mkdocs-material` · license: MIT (LICENSE, Copyright 2016-2025 Martin Donath) · ★ 27.685 (2026-12-18) · đọc mã tại `0bc75cde`

Hồ sơ đầy đủ trong kho: [material-for-mkdocs](../16-docs-tools/README.md#ch-material-for-mkdocs).

**Vì sao hay:**

- docs/conventions.md định nghĩa một bộ ký hiệu cố định (md:version, md:default, md:flag, md:feature, md:plugin...) nên người đọc nhìn là biết tính năng thêm từ bản nào, mặc định ra sao.
- docs/setup/changing-the-fonts.md dùng đúng khuôn mỗi mục: tiêu đề, dòng md:version, dòng md:default, mô tả ngắn, khối yaml, ghi rõ typeface nào được tải (300/400/700).
- mkdocs.yml phần nav đặt tên trang theo hành động ('Changing the fonts', 'Setting up navigation') và gom nhóm Setup/Plugins/Reference.
- docs/contributing/reporting-a-docs-issue.md hướng dẫn viết issue bằng bảng so sánh Clear/Unclear/Useless kèm ví dụ tiêu đề.

**Học được:**

- Đặt trước một danh sách ký hiệu/nhãn siêu dữ liệu (version, default, required, experimental) rồi dùng đồng nhất ở mọi trang tham chiếu.
- Mỗi trang cấu hình: một đoạn mở nói trang làm được gì, rồi các mục con theo cùng thứ tự nhãn, mã mẫu ngay dưới.
- Tên trang hướng dẫn bằng cụm động từ theo việc người dùng muốn làm.
- Mẫu issue tài liệu: tiêu đề, mô tả, liên kết liên quan, đề xuất sửa, checklist; minh hoạ tốt/xấu bằng ví dụ.

**Cách áp dụng:** Đọc docs/conventions.md rồi một trang trong docs/setup/ (ví dụ changing-the-fonts.md) để thấy khuôn một mục. Bắt chước bộ nhãn phiên bản/mặc định và cây nav trong mkdocs.yml khi dựng site tài liệu cho thư viện hoặc công cụ có nhiều tùy chọn cấu hình.

**Tránh/giới hạn:** Không sao chép logo, font, ảnh, tên thương hiệu Material for MkDocs; các ký hiệu md:\* phụ thuộc plugin/hook riêng của theme nên không dùng nguyên sang công cụ khác. Chưa chạy build site.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `docs/conventions.md`, `docs/setup/changing-the-fonts.md`, `docs/contributing/reporting-a-docs-issue.md`, `mkdocs.yml`, `LICENSE`.

## tldr-pages: khuôn trang cheat-sheet và style guide có linter (9/10)

**Là khuôn chuẩn cho:** Khuôn trang tham khảo ngắn: tiêu đề, mô tả một dòng, tối đa 8 ví dụ lệnh với chỗ giữ chỗ chuẩn hoá, có linter cưỡng chế.

[liên kết](https://github.com/tldr-pages/tldr/blob/05bc9770b4da88407ddec298cd313fc71c10d3c6/contributing-guides/style-guide.md) · `tldr-pages/tldr` · license: CC-BY-4.0 cho nội dung; MIT riêng cho scripts/ (LICENSE.md) · ★ 64.442 (2026-12-18) · đọc mã tại `05bc9770`

Hồ sơ đầy đủ trong kho: [tldr-pages-tldr](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-tldr-pages-tldr).

**Vì sao hay:**

- style-guide.md (755 dòng) cho mẫu trang cố định: '# lệnh', khối '>' mô tả/See also/More information, rồi cặp mô tả + lệnh; tối đa 8 ví dụ (CONTRIBUTING.md nhắc lại: khoảng 5, không quá 8).
- Quy tắc kiểm được: mọi mô tả dùng thể mệnh lệnh ('List all files', không 'Listing all files'), dấu phẩy Oxford, cấm in nghiêng/đậm, link bọc <>.
- pages/common/tar.md minh hoạ chỗ giữ chỗ {{path/to/file}}, ký hiệu tùy chọn {{[-C|--directory]}} và nhãn ngắn [c]reate/[x]tract để gợi nhớ.
- Có linter tldr-lint chạy trên mỗi PR; AI-policy.md cấm tác tử mở PR và bắt người nộp chịu trách nhiệm đã tự xem lại nội dung do AI sinh.

**Học được:**

- Cố định khuôn trang và giới hạn số ví dụ, rồi viết linter kiểm khuôn đó.
- Chuẩn hoá chỗ giữ chỗ bằng cú pháp riêng để client tô màu/thay thế.
- Quy định thứ tự dòng trong phần đầu trang (mô tả, ghi chú, See also, More information).
- Chính sách AI rõ: cho phép dùng, bắt xem lại, người chịu trách nhiệm, tác tử không tự mở PR.

**Cách áp dụng:** Đọc contributing-guides/style-guide.md, pages/common/tar.md và CONTRIBUTING.md. Bắt chước khuôn trang + giới hạn ví dụ + linter khi làm kho cheat-sheet, runbook ngắn hay mẫu tra cứu dùng chung cho nhiều người đóng góp.

**Tránh/giới hạn:** Nội dung trang là CC-BY 4.0: phải ghi công, không chép hàng loạt trang; thư mục scripts/ theo MIT riêng. Chưa chạy tldr-lint. Không sao chép logo/tên tldr-pages. Chỉ đọc style-guide tiếng Anh, bản dịch không kiểm.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `contributing-guides/style-guide.md`, `CONTRIBUTING.md`, `pages/common/tar.md`, `contributing-guides/AI-policy.md`, `LICENSE.md`.

## The Rust Book: ví dụ mã tách file, CI chạy test và kiểm link (9/10)

**Là khuôn chuẩn cho:** Khuôn sách kỹ thuật dài mà mọi đoạn mã trong văn bản là crate thật được CI biên dịch và kiểm.

[liên kết](https://github.com/rust-lang/book/blob/c976903459e37407cfa6964530ea3469957b3549/style-guide.md) · `rust-lang/book` · license: MIT OR Apache-2.0 (COPYRIGHT, LICENSE-MIT, LICENSE-APACHE) · ★ 18.766 (2026-12-18) · đọc mã tại `c9769034`

**Vì sao hay:**

- src/ch04-01-what-is-ownership.md không dán mã trực tiếp mà nhúng bằng {{#rustdoc\_include ../listings/.../listing-04-01/src/main.rs:here}}; file nguồn đánh dấu ANCHOR: here để cắt đúng đoạn.
- listings/ có 562 file Cargo.toml (đếm bằng find): mỗi listing là một crate riêng, kèm output.txt cho kết quả compile mong đợi (no-listing-04).
- main.yml có 3 job (test, package\_tests, lint); job test chạy 'mdbook test --library-path packages/trpl/target/debug/deps' nên mã trong sách hỏng thì CI đỏ.
- ci/validate.sh chạy link2print trên mọi src/\*.md để kiểm tham chiếu cho bản in; style-guide.md quy định hard wrap 80 ký tự, title case, không viết () sau tên phương thức.

**Học được:**

- Tách mã ví dụ thành dự án chạy được, nhúng vào văn bản bằng neo đánh dấu, đừng dán tay.
- Lưu cả output thật của trình biên dịch làm file riêng để văn bản trích đúng.
- Chạy công cụ test tài liệu trong CI, cố định phiên bản công cụ (MDBOOK\_VERSION).
- Có style-guide ngắn, mỗi quy tắc kèm ví dụ đúng/sai.

**Cách áp dụng:** Đọc style-guide.md, rồi một chương trong src/ cùng thư mục listings tương ứng và .github/workflows/main.yml. Bắt chước cấu trúc listings + neo + job test tài liệu khi viết hướng dẫn có nhiều mã ví dụ (SDK, ngôn ngữ, framework).

**Tránh/giới hạn:** Không sao chép tên/logo Rust, Ferris, thư mục nostarch (bản in của nhà xuất bản, PR sửa vào đó bị đóng theo CONTRIBUTING.md). Nội dung sách giữ nguyên điều kiện giấy phép kép; tải lại trước khi trích đoạn dài. Chưa chạy mdbook.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `style-guide.md`, `book.toml`, `src/ch04-01-what-is-ownership.md`, `listings/ch04-understanding-ownership/listing-04-01/src/main.rs`, `ci/validate.sh`, `.github/workflows/main.yml`, `CONTRIBUTING.md`, `COPYRIGHT`, `LICENSE-MIT`.

## Keep a Changelog 2.0.0: hướng dẫn changelog cho người đọc và giọng văn dễ dịch (9/10)

**Là khuôn chuẩn cho:** Khuôn changelog dành cho người: sáu loại thay đổi theo thứ tự khẩn cấp, ngày ISO, đánh dấu thay đổi phá vỡ.

[liên kết](https://github.com/olivierlacan/keep-a-changelog/blob/08d0df5a7e93b71d902def8be0f0d40025b56289/source/en/2.0.0/index.html.md) · `olivierlacan/keep-a-changelog` · license: MIT (LICENSE, Copyright 2014 Olivier Lacan) · ★ 6.773 (2026-12-18) · đọc mã tại `08d0df5a`

**Vì sao hay:**

- source/en/2.0.0/index.html.md liệt kê đúng 6 loại (Security, Removed, Changed, Deprecated, Fixed, Added) theo thứ tự khẩn cấp và giải thích 'chỉ sáu loại có chủ đích'.
- Cho quy tắc phân biệt Fixed/Changed/Security bằng một câu hỏi (hành vi cũ có phải lỗi không) và mẫu dòng '\*\*Breaking:\*\*' kèm ghi chú nâng cấp.
- docs/tone-and-voice.md đặt nguyên tắc viết: nêu ý chính trước, không dùng 'obvious/simply/just', bỏ thành ngữ vì khó dịch.
- AGENTS.md ghi rõ LLM được và không được dùng làm gì, và dặn không lặp hướng dẫn đã có ở CONTRIBUTING.md; CHANGELOG.md của repo tự dùng mục [Unreleased].

**Học được:**

- Giữ danh sách loại thay đổi nhỏ và cố định; sắp theo mức cần hành động của người đọc.
- Dùng ngày YYYY-MM-DD, mục [Unreleased], đánh dấu \*\*Breaking:\*\* kèm cách nâng cấp hoặc link.
- Viết hướng dẫn bằng giọng đơn giản, câu ngắn để người không bản ngữ và người dịch dùng được.
- Trong AGENTS.md, ghi nguyên tắc và giới hạn dùng LLM, trỏ sang CONTRIBUTING cho quy trình.

**Cách áp dụng:** Đọc source/en/2.0.0/index.html.md, docs/tone-and-voice.md và CHANGELOG.md. Áp dụng khuôn loại thay đổi và giọng văn khi dựng CHANGELOG hoặc release notes cho dự án; dùng tone-and-voice làm mẫu style guide tài liệu.

**Tránh/giới hạn:** Dự án chủ trương không ủng hộ công cụ cụ thể nên không có validator để chạy. Chưa đọc các bản dịch và file 2.0.0-\*.md ngoài tone-and-voice. Không sao chép logo/tên thương hiệu của site.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `source/en/2.0.0/index.html.md`, `docs/tone-and-voice.md`, `AGENTS.md`, `CHANGELOG.md`, `LICENSE`.

## Conventional Commits 1.0.0: đặc tả quy ước commit theo RFC 2119 (8/10)

**Là khuôn chuẩn cho:** Cách viết một quy ước ngắn thành đặc tả: tóm tắt, ví dụ, điều khoản đánh số MUST/MAY, lý do dùng, FAQ.

[liên kết](https://github.com/conventional-commits/conventionalcommits.org/blob/7d293dc59e88abc8ce6c6698344d4da518ff3f27/content/v1.0.0/index.md) · `conventional-commits/conventionalcommits.org` · license: MIT (LICENSE, Copyright 2018 Conventional Changelog); config.yaml ghi nhãn CC BY 3.0 · ★ 9.429 (2026-12-18) · đọc mã tại `7d293dc5`

**Vì sao hay:**

- content/v1.0.0/index.md (196 dòng) có thứ tự Summary, Examples (7 ví dụ), Specification (điều khoản đánh số, dùng 15 lần 'MUST'), Why Use, FAQ.
- Khuôn commit cố định '<type>[optional scope]: <description>' và ánh xạ rõ sang SemVer: fix là PATCH, feat là MINOR, BREAKING CHANGE hoặc '!' là MAJOR.
- FAQ thừa nhận chỗ chưa quy định (revert) và giao cho công cụ quyết, thay vì quy định nửa vời.
- CONTRIBUTING.md yêu cầu PR của chính repo cũng theo đặc tả (dogfooding).

**Học được:**

- Viết đặc tả theo thứ tự: tóm tắt, ví dụ đúng, điều khoản đánh số, lý do, FAQ.
- Dùng từ khoá RFC 2119 và nêu ngay ở đầu phần Specification.
- Gắn quy ước với hệ thống có sẵn (SemVer) bằng bảng ánh xạ rõ.
- Nói rõ cái gì không quy định để công cụ tự mở rộng.

**Cách áp dụng:** Đọc content/v1.0.0/index.md toàn bộ và CONTRIBUTING.md. Bắt chước cấu trúc khi viết quy ước nội bộ (commit, đặt tên nhánh, mẫu PR) hoặc đặc tả ngắn có điều khoản đánh số.

**Tránh/giới hạn:** LICENSE là MIT nhưng config.yaml của site ghi nhãn 'Creative Commons - CC BY 3.0' cho nội dung; chưa xác định điều kiện áp lên văn bản đặc tả, nên diễn đạt lại và ghi công. Không sao chép theme hay logo. Chưa kiểm các bản dịch.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `content/v1.0.0/index.md`, `CONTRIBUTING.md`, `config.yaml`, `LICENSE`.

## Excalibur: STYLEGUIDE + CHANGELOG Unreleased + test visual (8/10)

**Là khuôn chuẩn cho:** Khuôn quy ước API/tên gọi cho thư viện TypeScript game và CHANGELOG có mục Unreleased phân nhóm, kèm cấu hình test có so sánh ảnh.

[liên kết](https://github.com/excaliburjs/Excalibur/blob/24ecb2fd840a8d0fb388b674ca4ee2f63c9083b9/STYLEGUIDE.md) · `excaliburjs/Excalibur` · license: BSD-2-Clause (LICENSE.md: Copyright 2013 Erik Onarheim) · ★ 2.396 (2026-12-18) · đọc mã tại `24ecb2fd`

**Vì sao hay:**

- STYLEGUIDE.md chia DO/CONSIDER/AVOID/DON'T theo mục (Classes, Methods, Interfaces, Enums); ví dụ cấm tiền tố 'I' cho interface, tham số quá 3 thì dùng option bag.
- Quy tắc đặt tên trạng thái boolean: đồng bộ là getter isX/hasX, có tác dụng phụ là động từ, trạng thái bất đồng bộ là Promise không có 'is'; trỏ tới trang conventions trong site/docs.
- CHANGELOG.md theo nhóm Breaking Changes / Deprecated / Added / Fixed / Updates / Changed, dưới dấu 'DO NOT EDIT BELOW THIS LINE' lặp 3 lần là lịch sử; mục Fixed ghi số issue (vd #3966).
- Mục v1.0.0 liệt kê từng đổi tên phá vỡ (đơn vị mili giây không hậu tố Ms, isX thành getter).
- vitest.config.ts nối hai project (unit và visual) cùng reporter ImageDiffReporter, MemoryReporter, EngineInstanceReporter.

**Học được:**

- Viết quy ước API thành DO/CONSIDER/AVOID/DON'T có ví dụ mã.
- Giữ phần Unreleased ở đầu CHANGELOG với các nhóm cố định và vạch chặn không sửa lịch sử.
- Ghi mọi đổi phá vỡ kèm tên cũ -> tên mới.
- Tách test đơn vị và test hình ảnh thành hai project của bộ chạy test.

**Cách áp dụng:** Đọc STYLEGUIDE.md rồi 70 dòng đầu CHANGELOG.md và vitest.config.ts. Dùng khi đặt quy ước đặt tên API và cách ghi changelog cho thư viện TypeScript.

**Tránh/giới hạn:** Chỉ đọc, chưa chạy test. Chưa đọc thư mục src/spec nên chưa kiểm cách test ảnh hoạt động. Nội dung CHANGELOG có thể đã đổi; số issue tham chiếu theo SHA này. Logo, tài sản trong assets/ và site/ là nhãn hiệu/tài sản riêng, không sao chép.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE.md`, `STYLEGUIDE.md`, `CHANGELOG.md`, `vitest.config.ts`.

## Diátaxis: bốn loại tài liệu và la bàn phân loại (7/10)

**Là khuôn chuẩn cho:** Khung phân loại tài liệu thành tutorial, how-to, reference, explanation bằng hai câu hỏi quyết định.

[liên kết](https://github.com/evildmp/diataxis-documentation-framework/blob/957c09ca40b4a1edc23874f713e01937d50d54d5/source/compass.rst) · `evildmp/diataxis-documentation-framework` · license: CC-BY-SA-4.0 (LICENSE.rst) · ★ 1.302 (2026-12-18) · đọc mã tại `957c09ca`

Hồ sơ đầy đủ trong kho: [diataxis](../16-docs-tools/README.md#ch-diataxis).

**Vì sao hay:**

- source/compass.rst là bảng 4 hàng: nội dung 'informs action' hoặc 'informs cognition' kết hợp với 'acquisition' hoặc 'application of skill' cho ra đúng một loại, nên phân loại kiểm được.
- source/how-to-guides.rst: how-to phải viết từ góc nhìn mục tiêu của người dùng, không theo thao tác của máy; có ví dụ đối chiếu (vặn vòi nước vs cấu hình triển khai).
- source/reference.rst: tham chiếu phải 'austere', mô tả máy móc theo thứ tự, không dạy cách làm; cho phép sinh tự động từ mã.
- source/quality.rst tách chất lượng chức năng (chính xác, đầy đủ, nhất quán) khỏi chất lượng sâu.

**Học được:**

- Trước khi viết một trang, trả lời hai câu hỏi la bàn để biết nó thuộc loại nào, rồi không trộn loại.
- How-to đặt tên theo vấn đề người dùng; tutorial dẫn dắt học; reference khô, đúng; explanation giải thích bối cảnh.
- Dùng la bàn để kiểm tài liệu cũ: trang nào lẫn hai loại thì tách.
- Mỗi loại có giọng và độ dài riêng, ghi trong trang mô tả loại đó.

**Cách áp dụng:** Đọc source/compass.rst, rồi how-to-guides.rst và reference.rst. Dùng bốn loại làm cấu trúc thư mục docs/ của dự án mới hoặc làm checklist khi rà soát tài liệu hiện có.

**Tránh/giới hạn:** Giấy phép CC-BY-SA 4.0 có ShareAlike: văn bản và hình trích lại phải giữ cùng giấy phép; chỉ nên học khuôn và diễn đạt lại. Không sao chép hình diataxis.png. Chưa đọc tutorials.rst và explanation.rst kỹ.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `source/compass.rst`, `source/how-to-guides.rst`, `source/reference.rst`, `source/quality.rst`, `LICENSE.rst`.

## Awesome README: các yếu tố của README tốt, rút từ danh sách tuyển chọn (6/10)

**Là khuôn chuẩn cho:** Danh mục ví dụ README kèm lý do chọn, dùng để học các yếu tố bố cục README.

[liên kết](https://github.com/matiassingers/awesome-readme/blob/49fcdc2e30d9224fca37a03dc30f00c2fa1c3a0c/readme.md) · `matiassingers/awesome-readme` · license: Không có file LICENSE trong clone (API: null) · ★ 21.862 (2026-12-18) · đọc tài liệu tại `49fcdc2e`

Hồ sơ đầy đủ trong kho: [matiassingers-awesome-readme](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-matiassingers-awesome-readme).

**Vì sao hay:**

- readme.md liệt kê 143 mục dạng '- [repo](link#readme) - lý do', mỗi lý do nêu yếu tố cụ thể: logo, mô tả rõ, ảnh/GIF, TOC, huy hiệu, hướng dẫn cài đặt.
- Có mục riêng 'Architecture Examples' (README có sơ đồ kiến trúc) và 'Creating GIFs' (công cụ làm GIF demo).
- contributing.md đặt quy tắc: mô tả tập trung vào README chứ không phải dự án, do người viết, link dùng neo #readme, xếp thứ tự chữ cái.

**Học được:**

- README tốt thường có: mô tả một câu, hình/GIF demo, mục lục, cài đặt ngắn, ví dụ dùng, link đọc thêm.
- Khi cần mẫu, duyệt danh sách để chọn README cùng loại dự án rồi đọc nguyên bản ở repo gốc.
- Với kho gom tài nguyên, đặt quy tắc đóng góp ngắn và kiểm được (xếp A-Z, một PR một đề xuất).

**Cách áp dụng:** Đọc readme.md (các mục Examples, Architecture Examples, Tools) và contributing.md. Dùng làm danh sách yếu tố kiểm khi viết README cho thư viện hoặc CLI, rồi mở README gốc của repo hợp loại.

**Tránh/giới hạn:** Repo không có giấy phép (API trả null, không thấy file LICENSE): quyền = 0, chỉ học khuôn, không chép văn bản mô tả. Chỉ đọc 2 file nên mức đọc là docs-read; không kiểm chất lượng từng README được dẫn. Huy hiệu ở đầu là hình ngoài; không sao chép logo/icon.png.

Điểm: nổi tiếng 3/3 · chất lượng 1/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `readme.md`, `contributing.md`.
