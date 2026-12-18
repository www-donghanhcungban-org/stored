<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Dòng lệnh và giao diện terminal (6 mẫu)

Mẫu nguyên tắc và mã mẫu cho công cụ dòng lệnh, TUI có trải nghiệm tốt. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## fd: mã thoát, NO_COLOR/TTY và bộ test tích hợp trên thư mục tạm (10/10)

**Là khuôn chuẩn cho:** Khuôn CLI Rust nhỏ gọn đúng tập quán Unix: enum mã thoát, tự tắt màu khi không phải terminal, test tích hợp chạy nhị phân thật trên cây thư mục tạm.

[liên kết](https://github.com/sharkdp/fd/blob/d5e53849ce96ee1dd8a9a8daa50942bc820d7811/tests/testenv/mod.rs) · `sharkdp/fd` · license: MIT OR Apache-2.0 (Cargo.toml; LICENSE-MIT + LICENSE-APACHE) · ★ 45.428 (2026-12-18) · đọc mã tại `d5e53849`

Hồ sơ đầy đủ trong kho: [sharkdp-fd](../13-dev-stack-devops/README.md#anhkysuai-sharkdp-fd).

**Vì sao hay:**

- src/exit\_codes.rs định nghĩa enum ExitCode (Success, HasResults, GeneralError, KilledBySigint) với KilledBySigint => 130, hàm merge\_exitcodes có 3 unit test, và khi bị SIGINT thì gỡ handler rồi raise lại tín hiệu.
- src/main.rs chọn màu bằng IsTerminal của stdout và biến NO\_COLOR (bỏ qua nếu rỗng), tôn trọng chuẩn hệ sinh thái.
- tests/testenv/mod.rs tạo thư mục tạm tiền tố fd-tests, giả làm kho git bằng thư mục .git để test .gitignore, chuẩn hoá dấu phân cách đường dẫn, và khi sai in diff giữa mong đợi và thực tế; tests/tests.rs có 116 hàm #[test] dùng chung môi trường đó.

**Học được:**

- Mô hình hoá mã thoát bằng enum, hợp nhất kết quả nhiều tác vụ, thoát bằng tín hiệu đúng khi bị ngắt.
- Chỉ tô màu khi stdout là TTY và NO\_COLOR không đặt.
- Test tích hợp: dựng cây tệp tạm cố định, chạy nhị phân thật, so sánh đầu ra đã chuẩn hoá, in diff khi sai.
- Chuẩn hoá khác biệt nền tảng (dấu / và \\\\) ngay trong helper test.

**Cách áp dụng:** Đọc src/exit\_codes.rs, tests/testenv/mod.rs rồi vài test đầu trong tests/tests.rs. Bắt chước helper TestEnv và enum mã thoát cho CLI của dự án khác (Rust hoặc ngôn ngữ có khái niệm tương đương).

**Tránh/giới hạn:** Cargo.toml ghi MIT OR Apache-2.0 (probe: Apache-2.0). Không sao chép logo/screencast/tên fd trong doc/. Không chạy cargo test. Chưa đọc src/walk.rs và logic song song. Các test phụ thuộc hệ điều hành (symlink, owner) dùng cfg riêng.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/exit_codes.rs`, `tests/testenv/mod.rs`, `tests/tests.rs`, `src/main.rs`.

## Textual: kiểm thử TUI bằng Pilot và snapshot (10/10)

**Là khuôn chuẩn cho:** Khuôn kiểm thử ứng dụng giao diện terminal: mô phỏng phím qua Pilot và so khớp ảnh chụp màn hình (snapshot) cho từng ví dụ.

[liên kết](https://github.com/Textualize/textual/blob/f69e7d783f28bea326823a6a8d03ac7c2f4e6a18/tests/snapshot_tests/test_snapshots.py) · `Textualize/textual` · license: MIT (LICENSE trong repo) · ★ 37.927 (2026-12-18) · đọc mã tại `f69e7d78`

Hồ sơ đầy đủ trong kho: [textualize-textual](../06-ui-ux-design/README.md#anhkysuai-textualize-textual).

**Vì sao hay:**

- tests/test\_pilot.py dùng 'async with TestApp().run\_test() as pilot' rồi pilot.press(...) trên bộ ký tự 'akTW03' + dấu câu, và kiểm tra ngoại lệ trong compose vẫn nổi lên qua Pilot.
- tests/snapshot\_tests/test\_snapshots.py (4996 dòng, 345 hàm test) mỗi test một dòng 'assert snap\_compare(<đường dẫn app>)', trỏ vào docs/examples hoặc snapshot\_apps, nên ví dụ trong tài liệu cũng là test.
- pyproject.toml phụ thuộc pytest-textual-snapshot và loại thư mục \_\_snapshots\_\_ khỏi lint, còn tests/snapshot\_tests/snapshot\_apps có 155 mục ứng dụng nhỏ chuyên cho test.
- src/textual/widgets/\_button.py khai báo giao diện bằng DEFAULT\_CSS với biến chủ đề ($border-blurred) và biến thể (Button:ansi.-style-flat), tách kiểu khỏi logic.

**Học được:**

- Mô phỏng thao tác người dùng bằng đối tượng pilot thay vì gọi nội bộ.
- Mỗi ví dụ tài liệu là một test snapshot một dòng; đổi giao diện thì snapshot báo diff.
- Giữ app nhỏ chuyên cho test trong thư mục riêng.
- Gắn kiểu mặc định của widget vào DEFAULT\_CSS dùng biến chủ đề.

**Cách áp dụng:** Đọc tests/test\_pilot.py, tests/snapshot\_tests/test\_snapshots.py rồi DEFAULT\_CSS trong src/textual/widgets/\_button.py. Bắt chước mô hình Pilot + snap\_compare cho ứng dụng TUI Python của dự án khác.

**Tránh/giới hạn:** MIT. AI\_POLICY.md: PR tạm đóng do nhiều PR kém chất lượng từ agent, tin nhắn do agent viết bị bỏ qua: không gửi PR bằng agent. Không sao chép ảnh trong imgs/ hay tên Textual/Textualize. Không chạy pytest; chưa mở file .svg snapshot. Số đếm 345 là số dòng chứa 'def test\_', chưa loại trừ test bị skip.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `tests/test_pilot.py`, `tests/snapshot_tests/test_snapshots.py`, `pyproject.toml`, `src/textual/widgets/_button.py`, `AI_POLICY.md`.

## commander.js: lỗi CLI có mã ổn định và exitOverride để kiểm thử (10/10)

**Là khuôn chuẩn cho:** Khuôn làm CLI Node test được: mọi lỗi/thoát đi qua một lớp lỗi có exitCode và code ổn định, có thể chặn process.exit.

[liên kết](https://github.com/tj/commander.js/blob/6d7d1143f1a681dae2116f216cf255212a6208f8/tests/command.exitOverride.test.js) · `tj/commander.js` · license: MIT (LICENSE trong repo) · ★ 28.472 (2026-12-18) · đọc mã tại `6d7d1143`

**Vì sao hay:**

- lib/error.js (36 dòng) định nghĩa CommanderError(exitCode, code, message) và InvalidArgumentError dùng mã 'commander.invalidArgument', exit code 1.
- lib/command.js có \_exit(exitCode, code, message) chung và các mã như commander.unknownOption, commander.missingArgument, commander.helpDisplayed; outputError mặc định ghi qua tham số write có thể thay.
- tests/command.exitOverride.test.js ghi chú rằng exitCode và code ổn định theo semver minor, test từng lỗi (unknown option, unknown command) kiểm instanceof, exitCode, code và cả message.

**Học được:**

- Gom mọi đường thoát vào một hàm, mỗi lỗi có mã chuỗi ổn định và exit code, công bố là phần của API.
- Cho phép thay thế hành vi thoát/ghi đầu ra (exitOverride, configureOutput) để test không phải spawn tiến trình.
- Test cả mã lỗi lẫn thông điệp để phát hiện đổi hành vi ngoài ý muốn.
- Tách mỗi nhóm hành vi một file test (112 file trong tests/).

**Cách áp dụng:** Đọc lib/error.js, tests/command.exitOverride.test.js rồi các chỗ gọi \_exit trong lib/command.js. Bắt chước cách định nghĩa lớp lỗi có mã và đường thoát tiêm được cho CLI Node (hoặc ngôn ngữ khác) trong dự án khác.

**Tránh/giới hạn:** MIT, dùng thoải mái. AI\_POLICY.md có luật riêng cho đóng góp có AI. lib/command.js dài 2803 dòng, chỉ đọc các đoạn liên quan (exitOverride, \_exit, outputError). Chưa chạy test node:test. Chưa đọc typings/ và docs/.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `lib/error.js`, `tests/command.exitOverride.test.js`, `lib/command.js`.

## gum: TUI ghép với shell qua stdin/stdout, mã thoát và biến môi trường (10/10)

**Là khuôn chuẩn cho:** Khuôn biến một thành phần TUI thành lệnh dùng được trong script: đầu vào qua stdin hoặc đối số, kết quả ra stdout, mã thoát có nghĩa, mỗi cờ có biến môi trường.

[liên kết](https://github.com/charmbracelet/gum/blob/b4a8eceee6552a61d683934ff736b998e3d4c80b/choose/options.go) · `charmbracelet/gum` · license: MIT (LICENSE trong repo) · ★ 24.800 (2026-12-18) · đọc mã tại `b4a8ecee`

Hồ sơ đầy đủ trong kho: [charmbracelet-gum](../06-ui-ux-design/README.md#anhkysuai-charmbracelet-gum).

**Vì sao hay:**

- internal/exit/exit.go (15 dòng) định nghĩa hằng StatusTimeout = 124 và StatusAborted = 130, nên script phân biệt được hết giờ và người dùng huỷ.
- choose/options.go khai báo mọi tuỳ chọn bằng struct tag của kong, mỗi cờ có help, default và env dạng GUM\_CHOOSE\_\* (ví dụ GUM\_CHOOSE\_HEIGHT), cho phép cấu hình bằng biến môi trường.
- choose/command.go nhận lựa chọn từ đối số hoặc stdin (stdin.Read, có tuỳ chọn bỏ ANSI), báo lỗi chỉ dẫn ('see `gum choose --help`') khi rỗng, và có SelectIfOne để bỏ qua giao diện khi chỉ có một lựa chọn.

**Học được:**

- Thành phần tương tác vẫn tuân hợp đồng Unix: đọc stdin/đối số, in kết quả ra stdout.
- Dùng mã thoát riêng cho hết giờ (124) và huỷ (130) để script rẽ nhánh.
- Mỗi cờ có biến môi trường tương ứng theo quy ước tên tiền tố nhất quán.
- Có lối tắt không tương tác khi chỉ có một lựa chọn.

**Cách áp dụng:** Đọc internal/exit/exit.go, choose/options.go rồi choose/command.go. Bắt chước hợp đồng stdin/stdout/mã thoát/env cho công cụ CLI có bước chọn tương tác trong dự án khác (Go + kong hoặc ngôn ngữ khác).

**Tránh/giới hạn:** MIT, dùng thoải mái. Không sao chép màu/kiểu thương hiệu Charm (mã màu 212/99), logo, tape/GIF trong examples/. Chưa chạy gum hay đọc phần Bubble Tea rendering. Chưa kiểm telemetry (không thấy trong các file đã đọc, chưa quét toàn repo).

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `internal/exit/exit.go`, `choose/options.go`, `choose/command.go`, `main.go`.

## clap: ví dụ CLI là tài liệu chạy được (derive + trycmd) (10/10)

**Là khuôn chuẩn cho:** Khuôn khai báo CLI nhiều lệnh con bằng derive và giữ trợ giúp/đầu ra luôn đúng nhờ ví dụ Markdown được test tự động.

[liên kết](https://github.com/clap-rs/clap/blob/275db34ea9ac56b0f07bba784ab77a535bb492cc/examples/git-derive.rs) · `clap-rs/clap` · license: MIT OR Apache-2.0 (Cargo.toml; LICENSE-MIT + LICENSE-APACHE) · ★ 17.038 (2026-12-18) · đọc mã tại `275db34e`

**Vì sao hay:**

- examples/git-derive.rs khai báo cả CLI bằng struct/enum với doc comment thành help: Subcommand cho clone/diff/push/add/stash, arg\_required\_else\_help = true, external\_subcommand cho lệnh ngoài, ValueEnum cho --color.
- examples/git-derive.md chứa phiên console thật ('$ git-derive add' ... 'Usage: git-derive[EXE] add <PATH>...') để làm tài liệu hiển thị.
- tests/examples.rs chỉ ~40 dòng nhưng chạy t.case("examples/\*\*/\*.md") bằng trycmd trên mọi ví dụ, biên dịch với tập feature khai báo rõ, nên tài liệu và hành vi không lệch.

**Học được:**

- Khai báo CLI như kiểu dữ liệu (derive) để help, parse, kiểm lỗi sinh từ cùng một nguồn.
- Mỗi ví dụ có tệp .md chứa lệnh và đầu ra mong đợi; một test duy nhất chạy toàn bộ.
- Dùng arg\_required\_else\_help để lệnh thiếu đối số in trợ giúp thay vì lỗi trơ.
- Dùng enum cho giá trị cố định (when: always/auto/never) và đặt giá trị mặc định/thiếu rõ ràng.

**Cách áp dụng:** Đọc examples/git-derive.rs, git-derive.md rồi tests/examples.rs. Bắt chước mô hình 'ví dụ + .md + một test trycmd' cho CLI Rust, hoặc ý tưởng tài liệu chạy được (golden file) cho CLI ngôn ngữ khác.

**Tránh/giới hạn:** Dual license MIT OR Apache-2.0 (Cargo.toml; hai file LICENSE-MIT và LICENSE-APACHE). AI\_POLICY.md: PR có AI cần xin phép trên issue trước, bình luận không được do AI viết. Ví dụ dùng tính năng cargo (derive) phải bật feature. Chưa chạy trycmd; chưa đọc crate clap\_complete/clap\_mangen.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `examples/git-derive.rs`, `examples/git-derive.md`, `tests/examples.rs`, `AI_POLICY.md`.

## Command Line Interface Guidelines (clig.dev): luật thiết kế CLI hiện đại (8/10)

**Là khuôn chuẩn cho:** Bộ luật thiết kế chương trình dòng lệnh: stdout/stderr, mã thoát, cờ, trợ giúp, tương tác, cấu hình, khả năng tương thích.

[liên kết](https://github.com/cli-guidelines/cli-guidelines/blob/697d6a29fc8c93d3981a755c0c7683507ad39c3e/content/_index.md) · `cli-guidelines/cli-guidelines` · license: CC-BY-SA-4.0 (LICENSE trong repo; ShareAlike) · ★ 3.945 (2026-12-18) · đọc mã tại `697d6a29`

**Vì sao hay:**

- content/\_index.md (1242 dòng) chia thành Philosophy (8 nguyên tắc) và Guidelines (The Basics, Help, Output, Errors, Arguments and flags, Interactivity, Subcommands, Robustness, Signals, Configuration, Environment variables, Naming, Analytics...), mỗi luật là một câu in đậm rồi lý do.
- Phần The Basics tách bốn luật bắt buộc (mã thoát, output ra stdout, thông báo ra stderr, dùng thư viện parse) khỏi các luật 'nên có', và nói rõ được phép bỏ luật nếu có lý do.
- Mục Output nêu cách phân biệt người và máy bằng TTY, rồi cờ --plain và --json cho đầu ra máy đọc, kèm ví dụ git push cho trường hợp thay đổi trạng thái.
- hugo.toml khai báo output format llmstxt (baseName = "llms") nên cùng nội dung được xuất thêm dạng văn bản thuần cho agent.

**Học được:**

- Mỗi luật một câu mệnh lệnh in đậm, giải thích bên dưới, ví dụ lệnh thật; có luật bắt buộc và luật nên có.
- Đầu ra cho người đọc là mặc định, đầu ra cho máy bật qua cờ (--json, --plain), thông báo đi stderr.
- Ưu tiên cờ hơn đối số vị trí và luôn có dạng dài cho mọi cờ.
- Cho phép bỏ luật khi có lý do, nói rõ không có cơ quan nào bắt buộc.

**Cách áp dụng:** Đọc content/\_index.md các mục The Basics, Output, Arguments and flags, rồi hugo.toml để xem cách xuất llms. Dùng làm checklist review cho mọi CLI/script mới và làm nền cho luật CLI trong AGENTS.md của dự án khác.

**Tránh/giới hạn:** CC-BY-SA-4.0 (ShareAlike): không chép đoạn văn; trích ngắn phải ghi nguồn. Không sao chép asset (CLIG-social-card.jpg, favicon), logo hay font trong assets/. Trong repo, layouts/index.llmstxt.txt chỉ 17 byte, không đọc được gì đáng kể. Chưa kiểm phần Authors/Foreword. Sẵn có vài chỗ 'TK' (TODO) trong nội dung.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `content/_index.md`, `hugo.toml`, `README.md`, `LICENSE`.
