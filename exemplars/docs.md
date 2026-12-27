<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Tài liệu và quy ước viết (18 mẫu)

Mẫu tài liệu, README, changelog, quy ước commit và khung viết để agent viết tài liệu tốt. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Prometheus: AGENTS.md rút từ review của maintainer + docs/stability.md (10/10)

**Là khuôn chuẩn cho:** Khuôn hướng dẫn đóng góp cho agent gồm tiền tố tiêu đề PR, khối release-notes, luật benchmark, kèm tài liệu cam kết ổn định API.

[liên kết](https://github.com/prometheus/prometheus/blob/153df76876f37533bff564c74e361a04578ae3dd/AGENTS.md) · `prometheus/prometheus` · license: Apache-2.0 (LICENSE đã đọc) · ★ 68.427 (2026-12-18) · đọc mã tại `153df768`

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

Nguồn ghim: [AGENTS.md](<https://github.com/prometheus/prometheus/blob/153df76876f37533bff564c74e361a04578ae3dd/AGENTS.md>), [CLAUDE.md](<https://github.com/prometheus/prometheus/blob/153df76876f37533bff564c74e361a04578ae3dd/CLAUDE.md>), [docs/stability.md](<https://github.com/prometheus/prometheus/blob/153df76876f37533bff564c74e361a04578ae3dd/docs/stability.md>), [documentation/internal\_architecture.md](<https://github.com/prometheus/prometheus/blob/153df76876f37533bff564c74e361a04578ae3dd/documentation/internal_architecture.md>).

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

Nguồn ghim: [docs/conventions.md](<https://github.com/squidfunk/mkdocs-material/blob/0bc75cdecc0dc64f10283c97cfbc438e484cefed/docs/conventions.md>), [docs/setup/changing-the-fonts.md](<https://github.com/squidfunk/mkdocs-material/blob/0bc75cdecc0dc64f10283c97cfbc438e484cefed/docs/setup/changing-the-fonts.md>), [docs/contributing/reporting-a-docs-issue.md](<https://github.com/squidfunk/mkdocs-material/blob/0bc75cdecc0dc64f10283c97cfbc438e484cefed/docs/contributing/reporting-a-docs-issue.md>), [mkdocs.yml](<https://github.com/squidfunk/mkdocs-material/blob/0bc75cdecc0dc64f10283c97cfbc438e484cefed/mkdocs.yml>).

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

Nguồn ghim: [contributing-guides/style-guide.md](<https://github.com/tldr-pages/tldr/blob/05bc9770b4da88407ddec298cd313fc71c10d3c6/contributing-guides/style-guide.md>), [CONTRIBUTING.md](<https://github.com/tldr-pages/tldr/blob/05bc9770b4da88407ddec298cd313fc71c10d3c6/CONTRIBUTING.md>), [pages/common/tar.md](<https://github.com/tldr-pages/tldr/blob/05bc9770b4da88407ddec298cd313fc71c10d3c6/pages/common/tar.md>), [contributing-guides/AI-policy.md](<https://github.com/tldr-pages/tldr/blob/05bc9770b4da88407ddec298cd313fc71c10d3c6/contributing-guides/AI-policy.md>).

## Google docguide: hướng dẫn viết Markdown, README và tài liệu sống (9/10)

**Là khuôn chuẩn cho:** Bộ quy tắc viết tài liệu Markdown trong repo mã: tài liệu tối thiểu, cập nhật cùng thay đổi mã, quy ước README, tiêu đề, danh sách, liên kết.

[liên kết](https://github.com/google/styleguide/tree/c0dac57f2c52b7ddd228d5ffdf4040436f4d8880/docguide) · `google/styleguide` · license: Creative Commons Attribution 3.0 Unported (LICENSE); API báo NOASSERTION · ★ 39.952 (2026-12-18) · đọc mã tại `c0dac57f`

**Vì sao hay:**

- docguide/best\_practices.md (136 dòng) đưa quy tắc kiểm được trong review: sửa tài liệu trong cùng CL với mã, xóa tài liệu chết, ưu tiên tài liệu ít mà đúng.
- docguide/style.md (1042 dòng) mỗi quy tắc đi kèm lý do và ví dụ tốt/xấu, ví dụ giới hạn 80 ký tự có phần Exceptions riêng, tiêu đề ATX, đúng một H1, khai báo ngôn ngữ cho code block.
- docguide/READMEs.md (55 dòng) nêu README.md phải đúng tên, đặt ở thư mục gốc của gói mã (không trong thư mục docs) và liệt kê 5 nội dung tối thiểu: nội dung gói, đầu mối, trạng thái, cách dùng, liên kết tài liệu.
- Quy tắc 'Better is better than best' trong style.md đặt luật cho người review tài liệu (LGTM sớm, gợi ý thay vì bình luận mơ hồ), tách tiêu chuẩn review tài liệu khỏi review mã.

**Học được:**

- Đưa quy tắc tài liệu vào quy trình review: tài liệu đổi cùng commit với mã, review viên được phép đòi cập nhật.
- Mỗi quy tắc style viết kèm lý do ngắn và cặp ví dụ đúng/sai.
- README đặt ở thư mục gói mã, bắt buộc có mục đích, đầu mối, trạng thái, cách dùng, liên kết.
- Chấp nhận tiêu chuẩn thấp hơn cho mỗi lần sửa tài liệu để sửa được thường xuyên.

**Cách áp dụng:** Đọc docguide/best\_practices.md rồi docguide/READMEs.md, sau đó tra docguide/style.md khi viết quy ước Markdown cho dự án. Chép tinh thần vào mục 'Tài liệu' của AGENTS.md/CONTRIBUTING.md của dự án mình bằng lời của mình.

**Tránh/giới hạn:** Nội dung theo CC BY 3.0 (LICENSE trong repo), mã mẫu có thể theo license khác: phải ghi công khi dùng lại văn bản. Nhiều quy tắc gắn với công cụ nội bộ Google (CL, Gitiles, TOC directive): đừng áp nguyên. Chưa đọc các style guide ngôn ngữ lập trình khác trong repo.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `docguide/best_practices.md`, `docguide/style.md`, `docguide/READMEs.md`, `LICENSE`.

Nguồn ghim: [docguide/best\_practices.md](<https://github.com/google/styleguide/blob/c0dac57f2c52b7ddd228d5ffdf4040436f4d8880/docguide/best_practices.md>), [docguide/style.md](<https://github.com/google/styleguide/blob/c0dac57f2c52b7ddd228d5ffdf4040436f4d8880/docguide/style.md>), [docguide/READMEs.md](<https://github.com/google/styleguide/blob/c0dac57f2c52b7ddd228d5ffdf4040436f4d8880/docguide/READMEs.md>).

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

Nguồn ghim: [style-guide.md](<https://github.com/rust-lang/book/blob/c976903459e37407cfa6964530ea3469957b3549/style-guide.md>), [book.toml](<https://github.com/rust-lang/book/blob/c976903459e37407cfa6964530ea3469957b3549/book.toml>), [src/ch04-01-what-is-ownership.md](<https://github.com/rust-lang/book/blob/c976903459e37407cfa6964530ea3469957b3549/src/ch04-01-what-is-ownership.md>), [.github/workflows/main.yml](<https://github.com/rust-lang/book/blob/c976903459e37407cfa6964530ea3469957b3549/.github/workflows/main.yml>), [ci/validate.sh](<https://github.com/rust-lang/book/blob/c976903459e37407cfa6964530ea3469957b3549/ci/validate.sh>).

## Best-README-Template: README rỗng có mốc tiêu đề, placeholder và nút về đầu trang (9/10)

**Là khuôn chuẩn cho:** Khuôn README dự án mã nguồn mở: thứ tự mục cố định, placeholder viết thường dễ tìm-thay, chú thích HTML đánh dấu từng khối.

[liên kết](https://github.com/othneildrew/Best-README-Template/blob/fc444eb7b04b2e4863f6080b1507a219e95103fa/BLANK_README.md) · `othneildrew/Best-README-Template` · license: Unlicense (public domain, LICENSE.txt) · ★ 16.527 (2026-12-18) · đọc mã tại `fc444eb7`

**Vì sao hay:**

- BLANK\_README.md (259 dòng) có chuỗi mục cố định: About, Built With, Getting Started (Prerequisites, Installation), Usage, Roadmap, Contributing, License, Contact, Acknowledgments, kèm mục lục trong thẻ details.
- Mọi chỗ cần thay đều là token dạng github\_username, repo\_name, project\_title, project\_license; file hướng dẫn tìm-thay đúng danh sách token này ở mục About, nên điền xong có thể grep để kiểm còn sót.
- Mỗi khối có chú thích HTML dạng <!-- ROADMAP -->, <!-- LICENSE --> và thẻ neo readme-top cùng 10 liên kết 'back to top', giúp README dài vẫn điều hướng được.
- Liên kết kiểu tham chiếu (reference links) gom ở cuối file cho huy hiệu, và CHANGELOG.md ghi từng thay đổi mẫu (ví dụ v1.1.2 chuyển license sang Unlicense).

**Học được:**

- Chốt thứ tự mục README: giới thiệu, bắt đầu, dùng, lộ trình, đóng góp, license, liên hệ.
- Dùng token placeholder duy nhất và liệt kê chúng ở đầu để thay bằng tìm-thay một lượt.
- Đánh dấu từng khối bằng chú thích comment để người sau biết ranh giới mà không phá hiển thị.
- Dùng reference-style link cho huy hiệu để thân văn bản đọc được ở dạng thô.

**Cách áp dụng:** Đọc BLANK\_README.md, bắt chước khung mục và cơ chế token cho README của repo mới. Rút gọn: bỏ Built With, ảnh chụp và liên hệ mạng xã hội nếu dự án không cần.

**Tránh/giới hạn:** Mẫu dày huy hiệu, logo và biểu tượng công nghệ bên thứ ba (Next, React, Vue, ...): không sao chép logo/nhãn hiệu. Mục 'Top contributors' gọi dịch vụ ngoài contrib.rocks. README nhiều trang trí có thể quá nặng với thư viện nhỏ. Chưa đọc README.md của chính repo.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `BLANK_README.md`, `CHANGELOG.md`, `LICENSE.txt`.

Nguồn ghim: [BLANK\_README.md](<https://github.com/othneildrew/Best-README-Template/blob/fc444eb7b04b2e4863f6080b1507a219e95103fa/BLANK_README.md>), [CHANGELOG.md](<https://github.com/othneildrew/Best-README-Template/blob/fc444eb7b04b2e4863f6080b1507a219e95103fa/CHANGELOG.md>), [LICENSE.txt](<https://github.com/othneildrew/Best-README-Template/blob/fc444eb7b04b2e4863f6080b1507a219e95103fa/LICENSE.txt>).

## Read the Docs: style guide áp Diátaxis kèm bảng từ vựng và docs nhiều dự án (9/10)

**Là khuôn chuẩn cho:** Style guide tài liệu của một sản phẩm thật: quy ước tiêu đề, bảng từ vựng thống nhất, và checklist cho từng loại bài theo Diátaxis.

[liên kết](https://github.com/readthedocs/readthedocs.org/blob/6bf287910ec97e59e3afed4451555150bd8c28c1/docs/dev/style-guide.rst) · `readthedocs/readthedocs.org` · license: MIT (LICENSE: Copyright 2010-2021 Read the Docs, Inc. & contributors) · ★ 8.416 (2026-12-18) · đọc mã tại `6bf28791`

Hồ sơ đầy đủ trong kho: [readthedocs-platform](../16-docs-tools/README.md#n2-readthedocs-platform).

**Vì sao hay:**

- docs/dev/style-guide.rst (276 dòng) có các mục cụ thể: tên thương hiệu, sentence case cho tiêu đề kèm ví dụ Good/Bad, vai trò Sphinx cho nút/menu, mỗi mục bullet đều kết thúc bằng dấu chấm, xuống dòng theo ngữ nghĩa thay vì 80 ký tự.
- Mục Word list và Substitutions định nghĩa từ vựng chuẩn (build command, build job, Git repository) và thay thế dùng chung, để đổi tên sản phẩm chỉ sửa một chỗ.
- Phần Diátaxis đòi mỗi bài thuộc đúng một loại trong Tutorial, Explanation, How-to, Reference và cho checklist riêng: tiêu đề bắt đầu 'How to ...', câu mở đầu nêu phạm vi, seealso chéo giữa explanation và how-to.
- docs/conf.py dùng tiện ích multiproject để tách tài liệu người dùng và tài liệu dev trong cùng thư mục docs, và docs/dev/docs.rst nêu cách dựng cục bộ bằng make livehtml.

**Học được:**

- Viết style guide dưới dạng quy tắc kiểm được: sentence case, dấu chấm cuối bullet, vai trò đánh dấu cho UI.
- Duy trì bảng từ vựng chuẩn và dùng substitution cho tên sản phẩm.
- Gắn mỗi bài vào một loại Diátaxis và có checklist theo loại (tiêu đề, câu mở đầu, liên kết chéo).
- Chạy tài liệu người dùng và tài liệu dev như hai dự án Sphinx từ một cấu hình.

**Cách áp dụng:** Đọc docs/dev/style-guide.rst, sau đó docs/conf.py để xem cấu hình tiện ích. Dùng phần Word list/Substitutions và checklist Diátaxis khi lập CONTRIBUTING cho tài liệu của dự án Sphinx hoặc MkDocs.

**Tránh/giới hạn:** Giấy phép MIT cho phép dùng, nhưng tên, logo Read the Docs và hình ảnh trong docs/img là nhãn hiệu: không sao chép. Mục Reference ghi 'guidelines pending' tức chưa hoàn chỉnh. Cấu hình lint (.vale.ini, pre-commit) không có trong bản clone nên chưa kiểm.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `docs/dev/style-guide.rst`, `docs/dev/docs.rst`, `docs/conf.py`, `LICENSE`.

Nguồn ghim: [docs/dev/style-guide.rst](<https://github.com/readthedocs/readthedocs.org/blob/6bf287910ec97e59e3afed4451555150bd8c28c1/docs/dev/style-guide.rst>), [docs/dev/docs.rst](<https://github.com/readthedocs/readthedocs.org/blob/6bf287910ec97e59e3afed4451555150bd8c28c1/docs/dev/docs.rst>), [docs/conf.py](<https://github.com/readthedocs/readthedocs.org/blob/6bf287910ec97e59e3afed4451555150bd8c28c1/docs/conf.py>).

## Semantic Versioning 2.0.0: đặc tả đánh số MUST/MAY, FAQ và quy trình RFC (9/10)

**Là khuôn chuẩn cho:** Cách viết một đặc tả ngắn có thể thực thi: mục tiêu trước, điều khoản đánh số dùng từ khóa RFC 2119, văn phạm hình thức, FAQ cho ca biên, quy trình thay đổi riêng.

[liên kết](https://github.com/semver/semver/blob/f99d5485190a47c0863949e7da810a5553e0ed4d/semver.md) · `semver/semver` · license: Creative Commons CC BY 3.0 (ghi ở mục License của semver.md; repo không có file LICENSE, API báo null) · ★ 7.897 (2026-12-18) · đọc mã tại `f99d5485`

**Vì sao hay:**

- semver.md (373 dòng) đi theo thứ tự Summary, Introduction, Specification (điều khoản đánh số, mỗi điều khoản một quy tắc dùng MUST/MUST NOT/MAY), Backus-Naur grammar, FAQ, About, License.
- Điều khoản 0.y.z được tách riêng thành quy tắc về giai đoạn phát triển đầu ("Anything MAY change at any time"), nên ca biên không bị chôn trong văn xuôi.
- Phần FAQ có 12 câu hỏi dạng tình huống thật (lỡ phát hành thay đổi phá vỡ ở bản minor, cách deprecate, v1.2.3 có hợp lệ không) và kết thúc bằng regex kiểm chuỗi phiên bản có nhóm đặt tên, cho phép kiểm máy.
- CONTRIBUTING.md (72 dòng) mô tả quy trình RFC: thay đổi nội dung cần đồng thuận cả nhóm, sửa lỗi chính tả và bản dịch thì không, nhóm gồm đại diện npm, Cargo, Bundler, CocoaPods.

**Học được:**

- Viết đặc tả thành danh sách điều khoản đánh số, mỗi điều một nghĩa vụ, dùng MUST/SHOULD/MAY đúng nghĩa.
- Kèm văn phạm hoặc regex chính thức để người triển khai kiểm máy thay vì đoán từ văn xuôi.
- Đặt FAQ sau đặc tả để gom các ca biên và tình huống sửa sai, không làm phình phần điều khoản.
- Nêu rõ cái gì cần RFC và cái gì không (typo, bản dịch) trong tài liệu quản trị.

**Cách áp dụng:** Đọc semver.md từ Specification đến hết FAQ, rồi CONTRIBUTING.md. Bắt chước khung điều khoản đánh số + FAQ + RFC khi viết đặc tả nội bộ (quy ước commit, định dạng tệp cấu hình, hợp đồng API).

**Tránh/giới hạn:** Nội dung theo CC BY 3.0 (ghi ở cuối semver.md; repo không có file LICENSE riêng): phải ghi công khi dùng lại văn bản. Không sao chép logo semver.svg. Chưa đọc các bản dịch (nằm ở repo khác).

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `semver.md`, `CONTRIBUTING.md`, `README.md`.

Nguồn ghim: [semver.md](<https://github.com/semver/semver/blob/f99d5485190a47c0863949e7da810a5553e0ed4d/semver.md>), [CONTRIBUTING.md](<https://github.com/semver/semver/blob/f99d5485190a47c0863949e7da810a5553e0ed4d/CONTRIBUTING.md>).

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

Nguồn ghim: [source/en/2.0.0/index.html.md](<https://github.com/olivierlacan/keep-a-changelog/blob/08d0df5a7e93b71d902def8be0f0d40025b56289/source/en/2.0.0/index.html.md>), [docs/tone-and-voice.md](<https://github.com/olivierlacan/keep-a-changelog/blob/08d0df5a7e93b71d902def8be0f0d40025b56289/docs/tone-and-voice.md>), [AGENTS.md](<https://github.com/olivierlacan/keep-a-changelog/blob/08d0df5a7e93b71d902def8be0f0d40025b56289/AGENTS.md>), [CHANGELOG.md](<https://github.com/olivierlacan/keep-a-changelog/blob/08d0df5a7e93b71d902def8be0f0d40025b56289/CHANGELOG.md>).

## opensource.guide: mô hình nội dung, front matter có schema và test lint (8/10)

**Là khuôn chuẩn cho:** Cách vận hành một bộ hướng dẫn dài: định nghĩa loại nội dung, nguyên tắc giọng văn, và kiểm front matter bằng test.

[liên kết](https://github.com/github/opensource.guide/tree/e7ac98e94600c5eea834f9a026c000d26b28df24/docs) · `github/opensource.guide` · license: Creative Commons Attribution 4.0 International (LICENSE) · ★ 15.873 (2026-12-18) · đọc mã tại `e7ac98e9`

Hồ sơ đầy đủ trong kho: [github-opensource.guide](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-github-opensource.guide).

**Vì sao hay:**

- docs/content-model.md chỉ cho phép hai loại nội dung (concept guide đọc tuần tự, FAQ đọc nhảy) và liệt kê phần tử thiết kế (pull quote, vignette dữ liệu, vignette lịch sử, danh sách) kèm vai trò của từng cái.
- \_data/fields.yml là schema front matter: title bắt buộc kiểu String, order kiểu Integer, related kiểu Array; test/lint\_test.rb duyệt mọi file .md và báo 'Unexpected metadata' nếu có khóa lạ.
- docs/styleguide.md nêu ba nguyên tắc (Approachability, Brevity, Curation), quy tắc @mention và viết hoa kèm cặp ví dụ tốt/xấu, và nói rõ test tự động thực thi một phần quy tắc.
- CONTRIBUTING.md xếp loại đóng góp theo mức cần (sửa sai sót trước, rồi dịch) và quy định thêm nội dung phải có giá trị rộng, không chèn liên kết sản phẩm của người đóng góp; bài mẫu starting-a-project.md bắt đầu bằng front matter lang/title/description/order/related.

**Học được:**

- Giới hạn số loại nội dung và mô tả khi nào dùng loại nào.
- Viết schema front matter và để test lint từ chối khóa lạ.
- Ghi nguyên tắc giọng văn rút gọn thành ba từ khóa, mỗi từ có phép thử.
- Chặn quảng bá trong luật đóng góp để tài liệu giữ tính trung lập.

**Cách áp dụng:** Đọc docs/content-model.md, docs/styleguide.md, \_data/fields.yml, test/lint\_test.rb theo thứ tự. Bắt chước schema front matter và test lint cho site tài liệu Jekyll/Markdown của dự án.

**Tránh/giới hạn:** Nội dung CC BY 4.0: phải ghi công, và logo/ảnh avatar trích dẫn, ảnh card trong assets không được sao chép. Phần test/prose rỗng trong bản clone nên chưa kiểm cách thực thi luật văn phong. Test viết bằng Ruby/minitest gắn với Jekyll.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `docs/content-model.md`, `docs/styleguide.md`, `_data/fields.yml`, `test/lint_test.rb`, `CONTRIBUTING.md`, `_articles/starting-a-project.md`, `LICENSE`.

Nguồn ghim: [docs/content-model.md](<https://github.com/github/opensource.guide/blob/e7ac98e94600c5eea834f9a026c000d26b28df24/docs/content-model.md>), [docs/styleguide.md](<https://github.com/github/opensource.guide/blob/e7ac98e94600c5eea834f9a026c000d26b28df24/docs/styleguide.md>), [\_data/fields.yml](<https://github.com/github/opensource.guide/blob/e7ac98e94600c5eea834f9a026c000d26b28df24/_data/fields.yml>), [test/lint\_test.rb](<https://github.com/github/opensource.guide/blob/e7ac98e94600c5eea834f9a026c000d26b28df24/test/lint_test.rb>).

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

Nguồn ghim: [content/v1.0.0/index.md](<https://github.com/conventional-commits/conventionalcommits.org/blob/7d293dc59e88abc8ce6c6698344d4da518ff3f27/content/v1.0.0/index.md>), [CONTRIBUTING.md](<https://github.com/conventional-commits/conventionalcommits.org/blob/7d293dc59e88abc8ce6c6698344d4da518ff3f27/CONTRIBUTING.md>), [config.yaml](<https://github.com/conventional-commits/conventionalcommits.org/blob/7d293dc59e88abc8ce6c6698344d4da518ff3f27/config.yaml>).

## VS Code docs: sổ vòng đời tính năng và máy kiểm tuyên bố tài liệu (8/10)

**Là khuôn chuẩn cho:** Cách giữ tài liệu sản phẩm đúng và nhất quán ở quy mô lớn: một sổ JSON làm nguồn sự thật cho nhãn Preview/Experimental/Deprecated, siêu dữ liệu bài, và bộ kiểm tuyên bố/liên kết chỉ báo cáo.

[liên kết](https://github.com/microsoft/vscode-docs/blob/0f8c8340ba4c3cfeee0946b69cc1eae0b6f192bc/CONTRIBUTING.md) · `microsoft/vscode-docs` · license: Tài liệu: Creative Commons Attribution 3.0 US; mã: MIT; loại trừ nhãn hiệu Microsoft (LICENSE.md) · ★ 6.726 (2026-12-18) · đọc mã tại `0f8c8340`

**Vì sao hay:**

- CONTRIBUTING.md (888 dòng) nêu build/feature-lifecycle.json là nguồn sự thật cho trạng thái tính năng (experimental, preview, deprecated, pending-deprecation); tiêu đề H1 không được gõ tay nhãn, build tự thêm.
- build/feature-lifecycle.schema.json ràng buộc khóa là kebab-case bằng regex và state chỉ nhận 4 giá trị, nên sổ sai hình dạng bị bắt khi build.
- Khi tính năng ổn định, quy trình 3 bước (xóa mục khỏi sổ, xóa metadata FeatureStatus, sửa văn xuôi) được ghi rõ; build bỏ nhãn dư thay vì hỏng và báo cáo không chặn.
- DOCS-AGENT-WORKFLOW.md (1063 dòng) mô tả máy kiểm tuyên bố chỉ-báo-cáo: exit code 1 khi biến dữ liệu/ID vòng đời sai, còn tuyên bố về sản phẩm giữ trạng thái 'unverified' chứ không giả vờ đã xác minh; không bước nào tự commit hay đăng lên GitHub.

**Học được:**

- Giữ trạng thái vòng đời tính năng ở một sổ máy đọc được kèm schema, không rải nhãn tay trong tiêu đề.
- Định nghĩa 'ổn định' thành quy trình gỡ nhãn có thứ tự.
- Máy kiểm tài liệu tách rõ lỗi cứng (ID sai, link hỏng) với tuyên bố chưa xác minh được.
- Quy trình dùng agent viết tài liệu phải cấm tự commit/đăng và coi nội dung TPI/issue là bằng chứng chứ không phải lệnh.

**Cách áp dụng:** Đọc mục Feature lifecycle statuses trong CONTRIBUTING.md, rồi build/feature-lifecycle.schema.json và mục 'Check documentation claims' trong DOCS-AGENT-WORKFLOW.md. Áp sổ trạng thái + schema + kiểm báo cáo cho site tài liệu có nhiều tính năng preview.

**Tránh/giới hạn:** Tài liệu theo CC BY 3.0 US, mã theo MIT, và LICENSE.md loại trừ nhãn hiệu/logo Microsoft: không sao chép tên, ảnh, logo. DOCS-AGENT-WORKFLOW.md gắn chặt với harness Copilot/Windows và ghi rõ nhiều phần còn kế hoạch; đừng áp nguyên. Chưa đọc mã kiểm trong build/checks.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `CONTRIBUTING.md`, `DOCS-AGENT-WORKFLOW.md`, `build/feature-lifecycle.json`, `build/feature-lifecycle.schema.json`, `LICENSE.md`.

Nguồn ghim: [CONTRIBUTING.md](<https://github.com/microsoft/vscode-docs/blob/0f8c8340ba4c3cfeee0946b69cc1eae0b6f192bc/CONTRIBUTING.md>), [DOCS-AGENT-WORKFLOW.md](<https://github.com/microsoft/vscode-docs/blob/0f8c8340ba4c3cfeee0946b69cc1eae0b6f192bc/DOCS-AGENT-WORKFLOW.md>), [build/feature-lifecycle.schema.json](<https://github.com/microsoft/vscode-docs/blob/0f8c8340ba4c3cfeee0946b69cc1eae0b6f192bc/build/feature-lifecycle.schema.json>).

## Vue docs: style guide chia bốn bậc ưu tiên, ví dụ Bad/Good, neo ổn định (8/10)

**Là khuôn chuẩn cho:** Cách viết hướng dẫn quy ước mã có xếp hạng ưu tiên (ngăn lỗi, nên làm, chọn mặc định, dùng thận trọng) để người đọc biết quy tắc nào cứng.

[liên kết](https://github.com/vuejs/docs/tree/f66b5825d64a722ea6abc6eaae9974aa09c0c109/src/style-guide) · `vuejs/docs` · license: CC BY 4.0 cho nội dung trừ mọi file ảnh (LICENSE); API báo NOASSERTION · ★ 3.245 (2026-12-18) · đọc mã tại `f66b5825`

**Vì sao hay:**

- src/style-guide/index.md chia quy tắc thành 4 bậc A Essential, B Strongly Recommended, C Recommended, D Use with Caution, mỗi bậc nói rõ hậu quả khi vi phạm (ví dụ bậc A: ngoại lệ rất hiếm, chỉ người có kiến thức chuyên gia).
- Mỗi bậc là một file riêng (rules-essential.md 422 dòng, rules-strongly-recommended.md 874 dòng); tổng 26 quy tắc (5, 15, 4, 2) và mỗi tiêu đề có neo tường minh dạng {#use-multi-word-component-names}, nên liên kết sâu và bản dịch không vỡ.
- rules-essential.md đặt mỗi quy tắc theo mẫu: câu quy tắc, lý do một câu, khối 'Detailed Explanation' gập được, rồi hai khối div style-example-bad và style-example-good song song.
- src/error-reference/index.md giao bảng mã lỗi production cho component ErrorsTable lấy từ errors.data.ts, nên tra cứu lỗi là dữ liệu, không viết tay.

**Học được:**

- Xếp quy tắc theo bậc có định nghĩa hậu quả và mức chấp nhận ngoại lệ, thay vì danh sách phẳng.
- Mỗi quy tắc: một câu quy tắc, lý do, cặp ví dụ Bad/Good đặt cạnh nhau.
- Gán neo tường minh cho mọi tiêu đề để dịch hoặc đổi chữ không làm gãy liên kết.
- Sinh bảng tra cứu (mã lỗi) từ dữ liệu có cấu trúc.

**Cách áp dụng:** Đọc src/style-guide/index.md rồi đầu src/style-guide/rules-essential.md. Dùng cấu trúc bậc A-D và cặp Bad/Good cho tài liệu quy ước mã của dự án riêng, nội dung quy tắc tự viết.

**Tránh/giới hạn:** Nội dung CC BY 4.0, riêng mọi file ảnh giữ bản quyền gốc: không sao chép ảnh, logo Vue. Cú pháp div/aside và component Vue chỉ chạy trong site VitePress của họ. Chưa đọc rules-recommended.md và rules-use-with-caution.md ngoài việc đếm quy tắc.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `src/style-guide/index.md`, `src/style-guide/rules-essential.md`, `src/error-reference/index.md`, `src/translations/index.md`, `LICENSE`.

Nguồn ghim: [src/style-guide/index.md](<https://github.com/vuejs/docs/blob/f66b5825d64a722ea6abc6eaae9974aa09c0c109/src/style-guide/index.md>), [src/style-guide/rules-essential.md](<https://github.com/vuejs/docs/blob/f66b5825d64a722ea6abc6eaae9974aa09c0c109/src/style-guide/rules-essential.md>), [src/error-reference/index.md](<https://github.com/vuejs/docs/blob/f66b5825d64a722ea6abc6eaae9974aa09c0c109/src/error-reference/index.md>).

## MADR: mẫu ADR có phần tùy chọn đánh dấu rõ và bốn biến thể (8/10)

**Là khuôn chuẩn cho:** Khuôn bản ghi quyết định kiến trúc (ADR) bằng Markdown: front matter YAML tùy chọn, phần bắt buộc tách bạch khỏi phần tùy chọn, có bản đầy đủ lẫn bản tối giản.

[liên kết](https://github.com/adr/madr/tree/0aeec91ad7d208ecc1e8244b4d8b73ee11aeb26d/template) · `adr/madr` · license: MIT OR CC0-1.0 (file LICENSE ghi đúng chuỗi này, kèm LICENSE.MIT và LICENSE.CC0-1.0) · ★ 2.738 (2026-12-18) · đọc mã tại `0aeec91a`

Hồ sơ đầy đủ trong kho: [madr-markdown-adr](../09-engineering-checklists/README.md#ch-madr-markdown-adr).

**Vì sao hay:**

- template/adr-template.md (81 dòng) đặt 7 chú thích "This is an optional element. Feel free to remove" ngay trên từng phần không bắt buộc (Decision Drivers, Consequences, Confirmation, Pros and Cons, More Information), nên người viết biết ngay phần nào được bỏ.
- Front matter dùng khóa nhỏ: status (liệt kê sẵn proposed/rejected/accepted/deprecated/superseded by ADR-0123), date, decision-makers, consulted, informed; nhờ đó trạng thái đọc được bằng máy mà vẫn nằm trong file Markdown.
- template/README.md liệt kê 4 biến thể (đầy đủ, minimal, bare, bare-minimal) kèm một dòng nói khi nào dùng; adr-template-minimal.md chỉ giữ Context, Considered Options, Decision Outcome, Consequences.
- CHANGELOG.md ghi từng đổi tên có lý do và liên kết issue (ví dụ đổi Validation thành Confirmation, Deciders thành decision-makers), cho thấy khuôn được giữ như một đặc tả có phiên bản.

**Học được:**

- Mỗi phần tùy chọn của mẫu tài liệu phải có chú thích 'tùy chọn' ngay trên tiêu đề để người điền được phép xóa.
- Cho sẵn tập giá trị trạng thái (proposed, accepted, deprecated, superseded by ...) trong front matter thay vì để người viết tự đặt.
- Phát hành nhiều độ dày của cùng một mẫu (đầy đủ, tối giản, rỗng) thay vì một mẫu cho mọi đội.
- Tách phần Decision Outcome (chọn gì, vì sao) khỏi Pros and Cons chi tiết của từng phương án.

**Cách áp dụng:** Đọc template/adr-template.md rồi template/README.md trước. Dùng bản minimal cho docs/adr/ của dự án nhỏ, bản đầy đủ cho quyết định kiến trúc lớn; giữ cách đánh dấu phần tùy chọn khi tự viết mẫu cho loại tài liệu khác (RFC, post-mortem).

**Tránh/giới hạn:** Giấy phép kép MIT OR CC0-1.0 cho phép dùng tự do nhưng nên giữ ghi công tên MADR khi dùng nguyên mẫu. Chưa đọc thư mục template/i18n và công cụ trong docs/. Không phải hệ thống quản lý ADR (đánh số, mục lục) mà chỉ là khuôn nội dung.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `template/adr-template.md`, `template/adr-template-minimal.md`, `template/README.md`, `CHANGELOG.md`, `LICENSE`.

Nguồn ghim: [template/adr-template.md](<https://github.com/adr/madr/blob/0aeec91ad7d208ecc1e8244b4d8b73ee11aeb26d/template/adr-template.md>), [template/adr-template-minimal.md](<https://github.com/adr/madr/blob/0aeec91ad7d208ecc1e8244b4d8b73ee11aeb26d/template/adr-template-minimal.md>), [template/README.md](<https://github.com/adr/madr/blob/0aeec91ad7d208ecc1e8244b4d8b73ee11aeb26d/template/README.md>), [CHANGELOG.md](<https://github.com/adr/madr/blob/0aeec91ad7d208ecc1e8244b4d8b73ee11aeb26d/CHANGELOG.md>).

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

Nguồn ghim: [STYLEGUIDE.md](<https://github.com/excaliburjs/Excalibur/blob/24ecb2fd840a8d0fb388b674ca4ee2f63c9083b9/STYLEGUIDE.md>), [CHANGELOG.md](<https://github.com/excaliburjs/Excalibur/blob/24ecb2fd840a8d0fb388b674ca4ee2f63c9083b9/CHANGELOG.md>), [vitest.config.ts](<https://github.com/excaliburjs/Excalibur/blob/24ecb2fd840a8d0fb388b674ca4ee2f63c9083b9/vitest.config.ts>), [LICENSE.md](<https://github.com/excaliburjs/Excalibur/blob/24ecb2fd840a8d0fb388b674ca4ee2f63c9083b9/LICENSE.md>).

## arc42: mẫu tài liệu kiến trúc 12 mục, hướng dẫn nằm trong khối bật/tắt (8/10)

**Là khuôn chuẩn cho:** Khuôn tài liệu kiến trúc phần mềm 12 mục cố định, mỗi mục kèm hướng dẫn Content/Motivation/Form có thể bật hoặc tắt khi dựng.

[liên kết](https://github.com/arc42/arc42-template/tree/b0620339647143e1f15a689a97e36ab7fd886b74/EN/adoc) · `arc42/arc42-template` · license: Creative Commons Attribution-ShareAlike 4.0 International (LICENSE.txt); API báo NOASSERTION · ★ 1.350 (2026-12-18) · đọc mã tại `b0620339`

**Vì sao hay:**

- EN/adoc có 12 file đánh số 01 đến 12 (bối cảnh và mục tiêu, ràng buộc, phạm vi, chiến lược, khối xây dựng, runtime, triển khai, khái niệm xuyên suốt, quyết định, chất lượng, rủi ro, thuật ngữ), mỗi mục một file nên ghép/bỏ từng mục dễ.
- Hướng dẫn nằm trong khối ifdef::arc42help[] ... endif; config.adoc bật bằng thuộc tính :arc42help:, vì vậy gỡ một dòng là ra tài liệu sạch không còn lời dặn.
- Mỗi khối trợ giúp theo bộ ba .Content / .Motivation / .Form (ví dụ 10\_quality\_requirements.adoc đòi yêu cầu chất lượng 'cụ thể và đo được') kèm liên kết sang docs.arc42.org.
- 09\_architecture\_decisions.adoc (37 dòng) chỉ cách dùng ADR, bảng hoặc mục riêng cho quyết định và dặn tránh lặp với mục 4, nên mẫu này nối trực tiếp với thực hành ADR.

**Học được:**

- Tách tài liệu lớn thành file theo mục đánh số, mỗi mục một mục đích.
- Đặt hướng dẫn điền mẫu vào khối điều kiện để xuất bản bản sạch bằng một cờ.
- Mỗi mục có ba câu hỏi: chứa gì, vì sao cần, viết dưới hình thức nào.
- Dặn tránh trùng lặp giữa các mục bằng tham chiếu chéo.

**Cách áp dụng:** Đọc EN/adoc/config.adoc, 01\_introduction\_and\_goals.adoc, rồi 09\_architecture\_decisions.adoc và 10\_quality\_requirements.adoc. Khi dự án M/L cần tài liệu kiến trúc, bám 12 mục này, viết lại phần hướng dẫn bằng lời riêng.

**Tránh/giới hạn:** CC BY-SA 4.0 có điều khoản chia sẻ tương tự: tài liệu phái sinh công bố ra ngoài tổ chức phải dùng cùng license, và phải ghi công arc42. Không sao chép logo/tên thương hiệu arc42. Chưa đọc các bản dịch và định dạng other-formats; chỉ đọc bản EN/adoc.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `EN/adoc/config.adoc`, `EN/adoc/01_introduction_and_goals.adoc`, `EN/adoc/09_architecture_decisions.adoc`, `EN/adoc/10_quality_requirements.adoc`, `LICENSE.txt`.

Nguồn ghim: [EN/adoc/config.adoc](<https://github.com/arc42/arc42-template/blob/b0620339647143e1f15a689a97e36ab7fd886b74/EN/adoc/config.adoc>), [EN/adoc/01\_introduction\_and\_goals.adoc](<https://github.com/arc42/arc42-template/blob/b0620339647143e1f15a689a97e36ab7fd886b74/EN/adoc/01_introduction_and_goals.adoc>), [EN/adoc/09\_architecture\_decisions.adoc](<https://github.com/arc42/arc42-template/blob/b0620339647143e1f15a689a97e36ab7fd886b74/EN/adoc/09_architecture_decisions.adoc>), [EN/adoc/10\_quality\_requirements.adoc](<https://github.com/arc42/arc42-template/blob/b0620339647143e1f15a689a97e36ab7fd886b74/EN/adoc/10_quality_requirements.adoc>).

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

Nguồn ghim: [source/compass.rst](<https://github.com/evildmp/diataxis-documentation-framework/blob/957c09ca40b4a1edc23874f713e01937d50d54d5/source/compass.rst>), [source/how-to-guides.rst](<https://github.com/evildmp/diataxis-documentation-framework/blob/957c09ca40b4a1edc23874f713e01937d50d54d5/source/how-to-guides.rst>), [source/reference.rst](<https://github.com/evildmp/diataxis-documentation-framework/blob/957c09ca40b4a1edc23874f713e01937d50d54d5/source/reference.rst>), [source/quality.rst](<https://github.com/evildmp/diataxis-documentation-framework/blob/957c09ca40b4a1edc23874f713e01937d50d54d5/source/quality.rst>).

## Awesome README: các yếu tố của README tốt, rút từ danh sách tuyển chọn (6/10)

**Là khuôn chuẩn cho:** Danh mục ví dụ README kèm lý do chọn, dùng để học các yếu tố bố cục README.

[liên kết](https://github.com/matiassingers/awesome-readme/blob/49fcdc2e30d9224fca37a03dc30f00c2fa1c3a0c/readme.md) · `matiassingers/awesome-readme` · license: Không có file LICENSE trong clone (API: null) · ★ 21.862 (2026-12-18) · đọc tài liệu tại `49fcdc2e`

Hồ sơ đầy đủ trong kho: [matiassingers-awesome-readme](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-matiassingers-awesome-readme).

**Vì sao hay:**

- readme.md liệt kê 143 mục dạng `- [repo](link#readme) - lý do`, mỗi lý do nêu yếu tố cụ thể: logo, mô tả rõ, ảnh/GIF, TOC, huy hiệu, hướng dẫn cài đặt.
- Có mục riêng 'Architecture Examples' (README có sơ đồ kiến trúc) và 'Creating GIFs' (công cụ làm GIF demo).
- contributing.md đặt quy tắc: mô tả tập trung vào README chứ không phải dự án, do người viết, link dùng neo #readme, xếp thứ tự chữ cái.

**Học được:**

- README tốt thường có: mô tả một câu, hình/GIF demo, mục lục, cài đặt ngắn, ví dụ dùng, link đọc thêm.
- Khi cần mẫu, duyệt danh sách để chọn README cùng loại dự án rồi đọc nguyên bản ở repo gốc.
- Với kho gom tài nguyên, đặt quy tắc đóng góp ngắn và kiểm được (xếp A-Z, một PR một đề xuất).

**Cách áp dụng:** Đọc readme.md (các mục Examples, Architecture Examples, Tools) và contributing.md. Dùng làm danh sách yếu tố kiểm khi viết README cho thư viện hoặc CLI, rồi mở README gốc của repo hợp loại.

**Tránh/giới hạn:** Repo không có giấy phép (API trả null, không thấy file LICENSE): quyền = 0, chỉ học khuôn, không chép văn bản mô tả. Chỉ đọc 2 file nên mức đọc là docs-read; không kiểm chất lượng từng README được dẫn. Huy hiệu ở đầu là hình ngoài; không sao chép logo/icon.png.

Điểm: nổi tiếng 3/3 · chất lượng 1/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `readme.md`, `contributing.md`.

Nguồn ghim: [readme.md](<https://github.com/matiassingers/awesome-readme/blob/49fcdc2e30d9224fca37a03dc30f00c2fa1c3a0c/readme.md>), [contributing.md](<https://github.com/matiassingers/awesome-readme/blob/49fcdc2e30d9224fca37a03dc30f00c2fa1c3a0c/contributing.md>).
