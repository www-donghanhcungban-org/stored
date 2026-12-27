<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Dòng lệnh và giao diện terminal (16 mẫu)

Mẫu nguyên tắc và mã mẫu cho công cụ dòng lệnh, TUI có trải nghiệm tốt. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## fzf: test tương tác TUI qua tmux (10/10)

**Là khuôn chuẩn cho:** Khuôn kiểm thử công cụ TUI thật bằng cách chạy trong tmux, gửi phím và chờ màn hình thỏa điều kiện.

[liên kết](https://github.com/junegunn/fzf/blob/5d312265f353812de3ae41fb04477c11cca380ca/test/lib/common.rb) · `junegunn/fzf` · license: MIT · ★ 84.944 (2026-12-18) · đọc mã tại `5d312265`

Hồ sơ đầy đủ trong kho: [fzf](../13-dev-stack-devops/README.md#chuyen-fzf).

**Vì sao hay:**

- test/lib/common.rb định nghĩa class Tmux với send\_keys, kill, focus và hàm until chụp màn hình rồi assert; wait() thử lại mỗi 0,05 giây tới hết DEFAULT\_TIMEOUT = 10 thay vì sleep cố định.
- FZF trong common.rb chốt FZF\_DEFAULT\_OPTS (--no-scrollbar, --pointer '>', --marker '>') và xóa FZF\_DEFAULT\_COMMAND để môi trường người chạy không làm lệch kết quả.
- test/test\_core.rb (3212 dòng) kiểm hành vi bằng cách gửi phím rồi assert dòng cụ thể trên màn hình, kể cả ca lỗi như FZF\_DEFAULT\_COMMAND=false hiển thị '[Command failed: false]'.
- Kết quả đầu ra đi qua tệp tạm (TEMPNAME, fzf\_output) nên kiểm được cả stdout lẫn màn hình; CI chạy riêng 'make test' (Go) và 'ruby test/runner.rb' sau khi cài, kèm fuzz test 5 giây.

**Học được:**

- Test E2E cho TUI: tmux làm terminal ảo, gửi phím, chụp màn hình, assert với vòng chờ có timeout.
- Chờ theo điều kiện (poll nhỏ, hạn tổng) thay vì sleep cố định để giảm test chập chờn.
- Chốt hết biến môi trường ảnh hưởng giao diện ở một hằng chung; test ca lỗi hiển thị cho người dùng, không chỉ ca vui.
- Tách lớp: unit test Go cho thuật toán/parse, E2E Ruby cho hành vi tương tác.

**Cách áp dụng:** Đọc test/lib/common.rb (Tmux, wait, until) rồi vài test đầu test/test\_core.rb và bước CI trong .github/workflows/linux.yml. Dùng cho TUI/REPL hay công cụ cần terminal thật.

**Tránh/giới hạn:** Cần tmux, Ruby và nhiều shell nên nặng và dễ chập chờn trên môi trường lạ; không sao chép thuật toán khớp mờ. Chưa chạy test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `test/lib/common.rb`, `test/test_core.rb`, `.github/workflows/linux.yml`, `Makefile`.

Nguồn ghim: [test/lib/common.rb](<https://github.com/junegunn/fzf/blob/5d312265f353812de3ae41fb04477c11cca380ca/test/lib/common.rb>), [test/test\_core.rb](<https://github.com/junegunn/fzf/blob/5d312265f353812de3ae41fb04477c11cca380ca/test/test_core.rb>), [.github/workflows/linux.yml](<https://github.com/junegunn/fzf/blob/5d312265f353812de3ae41fb04477c11cca380ca/.github/workflows/linux.yml>), [Makefile](<https://github.com/junegunn/fzf/blob/5d312265f353812de3ae41fb04477c11cca380ca/Makefile>).

## bat: kho hồi quy tô màu 162 ngôn ngữ (10/10)

**Là khuôn chuẩn cho:** Khuôn chống hồi quy cho đầu ra CLI phức tạp: một tệp nguồn mỗi ngôn ngữ, bản đã tô màu được commit, so sánh bằng script.

[liên kết](https://github.com/sharkdp/bat/blob/1d9aea070de8633084778705826ad2b7ec0632af/tests/syntax-tests/regression_test.sh) · `sharkdp/bat` · license: MIT hoặc Apache-2.0 (hai tệp LICENSE-MIT, LICENSE-APACHE, chọn một) · ★ 61.841 (2026-12-18) · đọc mã tại `1d9aea07`

Hồ sơ đầy đủ trong kho: [sharkdp-bat](../13-dev-stack-devops/README.md#anhkysuai-sharkdp-bat).

**Vì sao hay:**

- tests/syntax-tests/source có 162 mục (mỗi ngôn ngữ một thư mục) và highlighted có 162 mục tương ứng: đầu vào và đầu ra chuẩn nằm cạnh nhau trong repo.
- regression\_test.sh chỉ ba bước: tạo thư mục tạm, chạy create\_highlighted\_versions.py, rồi compare\_highlighted\_versions.py so với thư mục highlighted đã commit.
- create\_highlighted\_versions.py cố định BAT\_OPTIONS (--style=plain, --color=always, --theme=Monokai Extended) và ghi chú rõ không dùng theme 'default' vì nó đổi theo cài đặt giao diện macOS.
- update.sh chạy cùng script với -O highlighted để cập nhật chuẩn có chủ ý, tách khỏi lệnh so sánh.

**Học được:**

- Đầu ra chuẩn là dữ liệu được commit; script 'tạo' và script 'so' tách riêng, cập nhật chuẩn là lệnh riêng có chủ ý.
- Cố định mọi tham số làm đầu ra phụ thuộc môi trường (theme, màu) và ghi lý do cạnh dòng cấu hình.
- Dùng thư mục tạm cho kết quả mới, không ghi đè bản chuẩn khi chỉ kiểm.
- Cho phép thêm ca bằng cách bỏ một tệp nguồn vào thư mục, không sửa mã test.

**Cách áp dụng:** Đọc regression\_test.sh, create\_highlighted\_versions.py và update.sh; áp dụng cho trình sinh/định dạng/biên dịch có nhiều ngôn ngữ hoặc kiểu đầu vào.

**Tránh/giới hạn:** Bản chuẩn chứa mã nguồn mẫu nhiều ngôn ngữ và dữ liệu cú pháp riêng; không sao chép kho nguồn mẫu hay tệp syntax. Chưa chạy script.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `tests/syntax-tests/regression_test.sh`, `tests/syntax-tests/create_highlighted_versions.py`, `tests/syntax-tests/update.sh`, `tests/syntax-tests/compare_highlighted_versions.py`.

Nguồn ghim: [tests/syntax-tests/regression\_test.sh](<https://github.com/sharkdp/bat/blob/1d9aea070de8633084778705826ad2b7ec0632af/tests/syntax-tests/regression_test.sh>), [tests/syntax-tests/create\_highlighted\_versions.py](<https://github.com/sharkdp/bat/blob/1d9aea070de8633084778705826ad2b7ec0632af/tests/syntax-tests/create_highlighted_versions.py>), [tests/syntax-tests/update.sh](<https://github.com/sharkdp/bat/blob/1d9aea070de8633084778705826ad2b7ec0632af/tests/syntax-tests/update.sh>), [tests/syntax-tests/compare\_highlighted\_versions.py](<https://github.com/sharkdp/bat/blob/1d9aea070de8633084778705826ad2b7ec0632af/tests/syntax-tests/compare_highlighted_versions.py>).

## bat: snapshot test cho mọi tổ hợp --style (10/10)

**Là khuôn chuẩn cho:** Khuôn kiểm thử đầu ra CLI bằng snapshot văn bản, sinh từ macro một dòng mỗi tổ hợp cờ.

[liên kết](https://github.com/sharkdp/bat/blob/1d9aea070de8633084778705826ad2b7ec0632af/tests/snapshot_tests.rs) · `sharkdp/bat` · license: MIT hoặc Apache-2.0 (hai tệp LICENSE-MIT, LICENSE-APACHE, chọn một) · ★ 61.841 (2026-12-18) · đọc mã tại `1d9aea07`

Hồ sơ đầy đủ trong kho: [sharkdp-bat](../13-dev-stack-devops/README.md#anhkysuai-sharkdp-bat).

**Vì sao hay:**

- tests/snapshot\_tests.rs dùng macro snapshot\_tests! liệt kê 27 tổ hợp cờ style (changes, grid, header, numbers, rule và các kết hợp) chỉ bằng một dòng mỗi ca, không lặp thân test.
- tests/tester/mod.rs chạy binary thật trong thư mục tạm với bộ cờ cố định (--no-config, --paging=never, --color=never, --terminal-width=80) nên kết quả không phụ thuộc máy người chạy.
- Snapshot thay cả đường dẫn phụ thuộc thư mục làm việc ('tests/snapshots/') trước khi so, và so bằng assert\_eq trên toàn chuỗi nên lệch một ký tự là đỏ.
- tests/system\_wide\_config.rs đặt BAT\_CONFIG\_PATH qua .env() để cô lập cấu hình, và integration\_tests.rs dùng NO\_COLOR theo từng ca.

**Học được:**

- Mỗi tổ hợp tùy chọn ảnh hưởng đầu ra là một snapshot tên theo tổ hợp, sinh bằng macro.
- Luôn tắt cấu hình người dùng, pager, màu và cố định độ rộng terminal khi chạy test.
- Chạy trong thư mục tạm với dữ liệu mẫu dựng tại chỗ, chuẩn hóa chuỗi phụ thuộc môi trường trước khi so.
- Cô lập môi trường bằng biến env đặt riêng cho từng lệnh con thay vì sửa env toàn tiến trình.

**Cách áp dụng:** Đọc tests/snapshot\_tests.rs rồi tests/tester/mod.rs. Bắt chước cho CLI in văn bản có nhiều cờ định dạng: một macro/bảng tham số, một hàm chạy binary, thư mục snapshot theo tên.

**Tránh/giới hạn:** Rust và gắn với tính năng git của crate; không chép tệp snapshot hay mã mẫu sample.rs. Chưa chạy test. Snapshot dễ phình nếu số cờ tăng theo tổ hợp.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `tests/snapshot_tests.rs`, `tests/tester/mod.rs`, `tests/system_wide_config.rs`, `tests/integration_tests.rs`.

Nguồn ghim: [tests/snapshot\_tests.rs](<https://github.com/sharkdp/bat/blob/1d9aea070de8633084778705826ad2b7ec0632af/tests/snapshot_tests.rs>), [tests/tester/mod.rs](<https://github.com/sharkdp/bat/blob/1d9aea070de8633084778705826ad2b7ec0632af/tests/tester/mod.rs>), [tests/system\_wide\_config.rs](<https://github.com/sharkdp/bat/blob/1d9aea070de8633084778705826ad2b7ec0632af/tests/system_wide_config.rs>), [tests/integration\_tests.rs](<https://github.com/sharkdp/bat/blob/1d9aea070de8633084778705826ad2b7ec0632af/tests/integration_tests.rs>).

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

Nguồn ghim: [src/exit\_codes.rs](<https://github.com/sharkdp/fd/blob/d5e53849ce96ee1dd8a9a8daa50942bc820d7811/src/exit_codes.rs>), [tests/testenv/mod.rs](<https://github.com/sharkdp/fd/blob/d5e53849ce96ee1dd8a9a8daa50942bc820d7811/tests/testenv/mod.rs>), [tests/tests.rs](<https://github.com/sharkdp/fd/blob/d5e53849ce96ee1dd8a9a8daa50942bc820d7811/tests/tests.rs>), [src/main.rs](<https://github.com/sharkdp/fd/blob/d5e53849ce96ee1dd8a9a8daa50942bc820d7811/src/main.rs>).

## Ink: bộ test giả stdout/stdin và pty cho React TUI (10/10)

**Là khuôn chuẩn cho:** Khuôn kiểm thử ứng dụng terminal: stdout/stdin giả cho test nhanh, node-pty cho test cần terminal thật.

[liên kết](https://github.com/vadimdemedes/ink/blob/011b1d1eea07ef16cfd0c2c8e1e8ef45ef03f098/test/helpers/create-stdout.ts) · `vadimdemedes/ink` · license: MIT · ★ 40.401 (2026-12-18) · đọc mã tại `011b1d1e`

Hồ sơ đầy đủ trong kho: [vadimdemedes-ink](../06-ui-ux-design/README.md#anhkysuai-vadimdemedes-ink).

**Vì sao hay:**

- test/helpers/create-stdout.ts dựng stdout giả từ EventEmitter với columns mặc định 100, isTTY cấu hình và sinon spy trên write; get() lấy lần ghi cuối không rỗng, getWrites() lấy toàn bộ.
- test/helpers/create-stdin.ts giả TTY với setRawMode là stub và emitReadable() đẩy một chunk qua sự kiện 'readable', nên test gõ phím không cần terminal.
- test/helpers/render-to-string.ts render với debug: true vào stdout giả rồi đọc kết quả, có bản đồng bộ và bản async dùng act().
- test/helpers/run.ts và term.ts spawn fixture .tsx bằng node-pty (xterm-color, 100 cột) với CI='false' và NODE\_NO\_WARNINGS='1', resolve khi mã thoát 0, reject nếu khác 0.

**Học được:**

- Hai tầng: giả luồng I/O cho test nhanh, pty thật cho ca phụ thuộc terminal.
- Giả lập TTY có kiểm soát (columns, isTTY, raw mode) thay vì mock rải rác.
- Fixture là chương trình nhỏ chạy độc lập; test chỉ so đầu ra và mã thoát.
- Ép biến môi trường CI về giá trị xác định khi chạy test.

**Cách áp dụng:** Đọc test/helpers/create-stdout.ts, create-stdin.ts, render-to-string.ts, run.ts. Áp dụng cho CLI Node/React hoặc bất kỳ ứng dụng ghi ra TTY cần test đầu ra theo cột.

**Tránh/giới hạn:** Cần node-pty (mã native) cho phần pty; không sao chép logo/media. Chưa chạy test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `test/helpers/create-stdout.ts`, `test/helpers/create-stdin.ts`, `test/helpers/render-to-string.ts`, `test/helpers/run.ts`, `test/helpers/term.ts`.

Nguồn ghim: [test/helpers/create-stdout.ts](<https://github.com/vadimdemedes/ink/blob/011b1d1eea07ef16cfd0c2c8e1e8ef45ef03f098/test/helpers/create-stdout.ts>), [test/helpers/create-stdin.ts](<https://github.com/vadimdemedes/ink/blob/011b1d1eea07ef16cfd0c2c8e1e8ef45ef03f098/test/helpers/create-stdin.ts>), [test/helpers/render-to-string.ts](<https://github.com/vadimdemedes/ink/blob/011b1d1eea07ef16cfd0c2c8e1e8ef45ef03f098/test/helpers/render-to-string.ts>), [test/helpers/run.ts](<https://github.com/vadimdemedes/ink/blob/011b1d1eea07ef16cfd0c2c8e1e8ef45ef03f098/test/helpers/run.ts>), [test/helpers/term.ts](<https://github.com/vadimdemedes/ink/blob/011b1d1eea07ef16cfd0c2c8e1e8ef45ef03f098/test/helpers/term.ts>).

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

Nguồn ghim: [tests/test\_pilot.py](<https://github.com/Textualize/textual/blob/f69e7d783f28bea326823a6a8d03ac7c2f4e6a18/tests/test_pilot.py>), [tests/snapshot\_tests/test\_snapshots.py](<https://github.com/Textualize/textual/blob/f69e7d783f28bea326823a6a8d03ac7c2f4e6a18/tests/snapshot_tests/test_snapshots.py>), [pyproject.toml](<https://github.com/Textualize/textual/blob/f69e7d783f28bea326823a6a8d03ac7c2f4e6a18/pyproject.toml>), [src/textual/widgets/\_button.py](<https://github.com/Textualize/textual/blob/f69e7d783f28bea326823a6a8d03ac7c2f4e6a18/src/textual/widgets/_button.py>).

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

Nguồn ghim: [lib/error.js](<https://github.com/tj/commander.js/blob/6d7d1143f1a681dae2116f216cf255212a6208f8/lib/error.js>), [tests/command.exitOverride.test.js](<https://github.com/tj/commander.js/blob/6d7d1143f1a681dae2116f216cf255212a6208f8/tests/command.exitOverride.test.js>), [lib/command.js](<https://github.com/tj/commander.js/blob/6d7d1143f1a681dae2116f216cf255212a6208f8/lib/command.js>).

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

Nguồn ghim: [internal/exit/exit.go](<https://github.com/charmbracelet/gum/blob/b4a8eceee6552a61d683934ff736b998e3d4c80b/internal/exit/exit.go>), [choose/options.go](<https://github.com/charmbracelet/gum/blob/b4a8eceee6552a61d683934ff736b998e3d4c80b/choose/options.go>), [choose/command.go](<https://github.com/charmbracelet/gum/blob/b4a8eceee6552a61d683934ff736b998e3d4c80b/choose/command.go>), [main.go](<https://github.com/charmbracelet/gum/blob/b4a8eceee6552a61d683934ff736b998e3d4c80b/main.go>).

## urfave/cli: nguồn giá trị cờ và nhóm cờ loại trừ (10/10)

**Là khuôn chuẩn cho:** Khuôn khai báo cờ CLI nhận giá trị từ chuỗi nguồn (env, tệp), có validator, và nhóm cờ loại trừ nhau.

[liên kết](https://github.com/urfave/cli/blob/4c1724660be5c7dc4bd65e3cc1a686172d2da758/value_source.go) · `urfave/cli` · license: MIT · ★ 24.339 (2026-12-18) · đọc mã tại `4c172466`

**Vì sao hay:**

- value\_source.go định nghĩa ValueSourceChain với LookupWithSource duyệt tuần tự các nguồn và trả cả nguồn trúng; EnvVars() và Files() dựng chuỗi nên cờ khai báo Sources: EnvVars("DEBUG") một dòng.
- flag\_impl.go gom cấu hình cờ vào một struct generic: Sources, Required, Action, Validator, và cờ nội bộ fromSource để biết giá trị đến từ đâu; Validator chạy cả với giá trị mặc định khi ValidateDefaults.
- flag\_mutex.go cho MutuallyExclusiveFlags {Flags [][]Flag; Required; Category}, mỗi phần tử là một nhóm cờ cùng dùng được, các nhóm loại trừ nhau; trả lỗi riêng khi nhóm bắt buộc mà không có cờ nào.
- suggestions.go gợi ý lệnh/cờ gần đúng bằng Jaro-Winkler và không gợi ý cờ ẩn; errors.go có ExitCoder/Exit(message, code) để lỗi mang mã thoát.

**Học được:**

- Thứ tự ưu tiên giá trị: dòng lệnh, rồi chuỗi nguồn (env/tệp), rồi mặc định; ghi nhớ nguồn để báo lỗi chính xác.
- Mô hình lỗi mang mã thoát (Exit) và hook xử lý lỗi thay vì os.Exit rải rác.
- Nhóm cờ loại trừ khai báo bằng dữ liệu, không code kiểm tay.
- Gợi ý chính tả khi gõ sai lệnh/cờ, nhưng bỏ qua mục ẩn.

**Cách áp dụng:** Đọc value\_source.go, flag\_impl.go, flag\_mutex.go rồi các test tương ứng (flag\_validation\_test.go). Áp dụng khi thiết kế thư viện CLI hoặc lớp cấu hình cờ/env/tệp cho công cụ Go.

**Tránh/giới hạn:** API v3 thay đổi khác v2 (xem docs/migrate-v2-to-v3.md); đừng trộn ví dụ giữa các bản. Chưa chạy test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `value_source.go`, `flag_impl.go`, `flag_mutex.go`, `suggestions.go`, `errors.go`.

Nguồn ghim: [value\_source.go](<https://github.com/urfave/cli/blob/4c1724660be5c7dc4bd65e3cc1a686172d2da758/value_source.go>), [flag\_impl.go](<https://github.com/urfave/cli/blob/4c1724660be5c7dc4bd65e3cc1a686172d2da758/flag_impl.go>), [flag\_mutex.go](<https://github.com/urfave/cli/blob/4c1724660be5c7dc4bd65e3cc1a686172d2da758/flag_mutex.go>), [suggestions.go](<https://github.com/urfave/cli/blob/4c1724660be5c7dc4bd65e3cc1a686172d2da758/suggestions.go>), [errors.go](<https://github.com/urfave/cli/blob/4c1724660be5c7dc4bd65e3cc1a686172d2da758/errors.go>).

## Ratatui: TestBackend và Buffer::with_lines để kiểm widget (10/10)

**Là khuôn chuẩn cho:** Khuôn kiểm thử TUI không cần terminal thật: backend trong bộ nhớ và assert trên lưới ký tự.

[liên kết](https://github.com/ratatui/ratatui/blob/87dd4e3b853bd2edc622112243c00deae1f47590/ratatui-core/src/backend/test.rs) · `ratatui/ratatui` · license: MIT · ★ 23.621 (2026-12-18) · đọc mã tại `87dd4e3b`

**Vì sao hay:**

- ratatui-core/src/backend/test.rs định nghĩa TestBackend::new(width, height) cùng assert\_buffer, assert\_buffer\_lines, assert\_scrollback\_lines, assert\_cursor\_position, nên test kiểm cả nội dung, cuộn và con trỏ.
- ratatui-widgets/src/paragraph.rs dùng Buffer::with\_lines(["foo   ", "      "]) làm kỳ vọng, nên mong đợi đọc được như ảnh chụp văn bản ngay trong mã test.
- ratatui-core/src/terminal/buffers.rs gọi terminal.backend().assert\_buffer\_lines([...]) sau khi vẽ, tức test đi qua Terminal thật chỉ khác backend.
- ARCHITECTURE.md mô tả tách workspace (ratatui-core, ratatui-widgets, các backend crossterm/termion/termwiz...) và CI chạy cargo build --target x86\_64-unknown-none cho crate lõi để giữ no\_std.

**Học được:**

- Tách backend khỏi logic vẽ để test bằng backend trong bộ nhớ.
- Kỳ vọng là lưới chuỗi viết thẳng trong test, so cả lớp scrollback và con trỏ.
- Test widget qua hai đường: gọi render trực tiếp vào Buffer và qua Terminal.
- Chia crate lõi/widget/backend; kiểm no\_std bằng build target không có hệ điều hành.

**Cách áp dụng:** Đọc ratatui-core/src/backend/test.rs, vài test trong ratatui-widgets/src/paragraph.rs, ratatui-core/src/terminal/buffers.rs và ARCHITECTURE.md. Áp dụng khi viết framework TUI/đồ họa ký tự hoặc widget.

**Tránh/giới hạn:** Rust; có tài nguyên assets (logo, mascot) không sao chép. Chưa chạy test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `ratatui-core/src/backend/test.rs`, `ratatui-widgets/src/paragraph.rs`, `ratatui-core/src/terminal/buffers.rs`, `ARCHITECTURE.md`, `.github/workflows/ci.yml`.

Nguồn ghim: [ratatui-core/src/backend/test.rs](<https://github.com/ratatui/ratatui/blob/87dd4e3b853bd2edc622112243c00deae1f47590/ratatui-core/src/backend/test.rs>), [ratatui-widgets/src/paragraph.rs](<https://github.com/ratatui/ratatui/blob/87dd4e3b853bd2edc622112243c00deae1f47590/ratatui-widgets/src/paragraph.rs>), [ratatui-core/src/terminal/buffers.rs](<https://github.com/ratatui/ratatui/blob/87dd4e3b853bd2edc622112243c00deae1f47590/ratatui-core/src/terminal/buffers.rs>), [ARCHITECTURE.md](<https://github.com/ratatui/ratatui/blob/87dd4e3b853bd2edc622112243c00deae1f47590/ARCHITECTURE.md>), [.github/workflows/ci.yml](<https://github.com/ratatui/ratatui/blob/87dd4e3b853bd2edc622112243c00deae1f47590/.github/workflows/ci.yml>).

## Typer: ví dụ tài liệu là mã chạy được và được test (10/10)

**Là khuôn chuẩn cho:** Khuôn tài liệu CLI: mọi đoạn mã trong hướng dẫn là tệp thật trong docs\_src, được nhúng vào markdown và có test riêng.

[liên kết](https://github.com/fastapi/typer/blob/0d02a7dd8781bdb5f8354291e0e92f53b582869d/tests/test_tutorial/test_first_steps/test_tutorial001.py) · `fastapi/typer` · license: MIT · ★ 20.601 (2026-12-18) · đọc mã tại `0d02a7dd`

Hồ sơ đầy đủ trong kho: [fastapi-typer](../13-dev-stack-devops/README.md#anhkysuai-fastapi-typer).

**Vì sao hay:**

- docs/tutorial/first-steps.md nhúng ví dụ bằng cú pháp {\* docs\_src/first\_steps/tutorial001.py \*} thay vì chép mã, nên tài liệu luôn khớp mã chạy được.
- docs\_src có 304 tệp .py theo chủ đề (first\_steps, options, arguments, commands...) đánh số tutorial001...; tests/test\_tutorial phản chiếu cùng cấu trúc thư mục.
- test\_tutorial001.py kiểm hai đường: CliRunner.invoke so output == 'Hello World\\n', và subprocess chạy tệp với --help rồi assert có 'Usage'.
- scripts/test.sh đặt TERMINAL\_WIDTH=3000 và \_TYPER\_FORCE\_DISABLE\_TERMINAL=1 để đầu ra không bị ngắt dòng/tô màu theo môi trường, chạy pytest --cov song song.

**Học được:**

- Mã trong tài liệu là tệp riêng được nhúng, không chép tay; mỗi ví dụ có test cùng đường dẫn.
- Hai tầng test: gọi in-process bằng CliRunner và chạy tiến trình thật cho ca script/--help.
- Cố định biến môi trường terminal (độ rộng, tắt màu) trong script chạy test.
- Đặt tên ví dụ tuần tự trong thư mục theo chủ đề để dễ ánh xạ docs-test.

**Cách áp dụng:** Đọc docs/tutorial/first-steps.md, docs\_src/first\_steps/tutorial001.py, test tương ứng và scripts/test.sh. Áp dụng cho thư viện/CLI Python hoặc bất kỳ dự án muốn tài liệu không lỗi thời.

**Tránh/giới hạn:** Cú pháp nhúng {\* \*} là phần mở rộng mkdocs riêng của dự án; không sao chép nội dung tài liệu hay banner. Chưa chạy test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `docs/tutorial/first-steps.md`, `docs_src/first_steps/tutorial001.py`, `tests/test_tutorial/test_first_steps/test_tutorial001.py`, `scripts/test.sh`.

Nguồn ghim: [docs/tutorial/first-steps.md](<https://github.com/fastapi/typer/blob/0d02a7dd8781bdb5f8354291e0e92f53b582869d/docs/tutorial/first-steps.md>), [docs\_src/first\_steps/tutorial001.py](<https://github.com/fastapi/typer/blob/0d02a7dd8781bdb5f8354291e0e92f53b582869d/docs_src/first_steps/tutorial001.py>), [tests/test\_tutorial/test\_first\_steps/test\_tutorial001.py](<https://github.com/fastapi/typer/blob/0d02a7dd8781bdb5f8354291e0e92f53b582869d/tests/test_tutorial/test_first_steps/test_tutorial001.py>), [scripts/test.sh](<https://github.com/fastapi/typer/blob/0d02a7dd8781bdb5f8354291e0e92f53b582869d/scripts/test.sh>).

## Click: CliRunner gọi lệnh trong môi trường cô lập (10/10)

**Là khuôn chuẩn cho:** Khuôn bộ chạy thử CLI in-process: bắt stdin/stdout/env, trả Result có exit\_code, và warning thành lỗi.

[liên kết](https://github.com/pallets/click/blob/656c391b60c93f2cb052967f7e9c66a8d678900d/src/click/testing.py) · `pallets/click` · license: BSD-3-Clause · ★ 17.889 (2026-12-18) · đọc mã tại `656c391b`

**Vì sao hay:**

- src/click/testing.py có CliRunner.invoke(cli, args, input, env, catch\_exceptions, color, ...) trả Result gồm exit\_code, nên test khẳng định mã thoát mà không cần tiến trình con.
- CliRunner.isolation dựng stdin/stdout giả, và catch\_exceptions mặc định True và exit\_code là 1 khi gặp ngoại lệ lạ.
- tests/test\_testing.py gồm 45 hàm test, ví dụ truyền input='Hello World!\\n' rồi assert result.output và result.exception; tests/test\_basic.py assert exit\_code == 2 cho lỗi dùng sai.
- pyproject.toml đặt filterwarnings = ["error"] nên cảnh báo thành lỗi test, và marker 'stress' bị loại mặc định bằng addopts.

**Học được:**

- Cung cấp runner chạy lệnh trong tiến trình với đầu vào/biến môi trường tiêm sẵn, trả kết quả có cấu trúc.
- Mã thoát có ý nghĩa: 0 thành công, 1 lỗi ngoại lệ, 2 lỗi cách dùng; test đều assert.
- Cảnh báo là lỗi trong test; test nặng gắn marker và tắt mặc định.
- Giữ bộ test cạnh từng hành vi (arguments, options, chain, shell\_completion...).

**Cách áp dụng:** Đọc src/click/testing.py, tests/conftest.py, tests/test\_testing.py và mục pytest trong pyproject.toml. Dùng cho thư viện CLI Python hoặc thiết kế API kiểm thử cho bất kỳ khung CLI nào.

**Tránh/giới hạn:** Mã thoát cụ thể và API là của Click; đừng giả định khung khác cùng quy ước. Chưa chạy test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/click/testing.py`, `tests/conftest.py`, `tests/test_testing.py`, `tests/test_basic.py`, `pyproject.toml`.

Nguồn ghim: [src/click/testing.py](<https://github.com/pallets/click/blob/656c391b60c93f2cb052967f7e9c66a8d678900d/src/click/testing.py>), [tests/conftest.py](<https://github.com/pallets/click/blob/656c391b60c93f2cb052967f7e9c66a8d678900d/tests/conftest.py>), [tests/test\_testing.py](<https://github.com/pallets/click/blob/656c391b60c93f2cb052967f7e9c66a8d678900d/tests/test_testing.py>), [tests/test\_basic.py](<https://github.com/pallets/click/blob/656c391b60c93f2cb052967f7e9c66a8d678900d/tests/test_basic.py>), [pyproject.toml](<https://github.com/pallets/click/blob/656c391b60c93f2cb052967f7e9c66a8d678900d/pyproject.toml>).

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

Nguồn ghim: [examples/git-derive.rs](<https://github.com/clap-rs/clap/blob/275db34ea9ac56b0f07bba784ab77a535bb492cc/examples/git-derive.rs>), [examples/git-derive.md](<https://github.com/clap-rs/clap/blob/275db34ea9ac56b0f07bba784ab77a535bb492cc/examples/git-derive.md>), [tests/examples.rs](<https://github.com/clap-rs/clap/blob/275db34ea9ac56b0f07bba784ab77a535bb492cc/tests/examples.rs>).

## oclif: ma trận CI kiểm CLI được sinh ra (9/10)

**Là khuôn chuẩn cho:** Khuôn kiểm CLI do trình sinh tạo ra: chạy chính bộ sinh rồi kiểm sản phẩm trên ma trận trình quản lý gói x loại module x hệ điều hành.

[liên kết](https://github.com/oclif/oclif/blob/1393d337e95954d8be29b136a4772944890ab89e/.github/workflows/test.yml) · `oclif/oclif` · license: MIT · ★ 9.617 (2026-12-18) · đọc mã tại `1393d337`

**Vì sao hay:**

- test.yml có job cli-integration với matrix package\_manager [yarn, npm, pnpm], module\_type [CommonJS, ESM], os [ubuntu-latest, windows-latest], có exclude cho tổ hợp không hỗ trợ và fail-fast: false.
- test/integration/cli.test.ts đọc OCLIF\_INTEGRATION\_MODULE\_TYPE và OCLIF\_INTEGRATION\_PACKAGE\_MANAGER từ env, tạo CLI 'mycli' trong thư mục tạm rồi chạy bin/run và bin/dev, bỏ qua ca pack tarball trên Windows/pnpm bằng maybeSkip.
- templates/test/command.test.ts.ejs là test mẫu sinh sẵn cho người dùng, dùng runCommand của @oclif/test để assert stdout 'hello world' và 'hello oclif'.
- Các job tích hợp đều needs: linux-unit-tests, nên test đắt chỉ chạy sau khi unit xanh; test:integration chạy mocha với timeout 900000.

**Học được:**

- Với trình sinh dự án: test bằng cách sinh thật, cài và chạy sản phẩm trong thư mục tạm.
- Ma trận khai báo trục biến thể, exclude rõ tổ hợp không hỗ trợ, fail-fast false để thấy hết lỗi.
- Test đắt phụ thuộc job rẻ; tham số biến thể truyền bằng biến môi trường vào mocha.
- Sinh kèm test mẫu cho người dùng cuối cùng với mã lệnh mẫu.

**Cách áp dụng:** Đọc .github/workflows/test.yml, test/integration/cli.test.ts và templates/test/command.test.ts.ejs. Dùng cho dự án có generator (create-\*, scaffold, cookiecutter) hoặc CLI đa nền tảng.

**Tránh/giới hạn:** Workflow gọi workflow dùng lại của salesforcecli (không nằm trong repo) và cần secret AWS cho job publish; không sao chép nhãn hiệu Salesforce/oclif. Chưa chạy.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `.github/workflows/test.yml`, `test/integration/cli.test.ts`, `templates/test/command.test.ts.ejs`, `test/integration/util.ts`.

Nguồn ghim: [.github/workflows/test.yml](<https://github.com/oclif/oclif/blob/1393d337e95954d8be29b136a4772944890ab89e/.github/workflows/test.yml>), [test/integration/cli.test.ts](<https://github.com/oclif/oclif/blob/1393d337e95954d8be29b136a4772944890ab89e/test/integration/cli.test.ts>), [templates/test/command.test.ts.ejs](<https://github.com/oclif/oclif/blob/1393d337e95954d8be29b136a4772944890ab89e/templates/test/command.test.ts.ejs>), [test/integration/util.ts](<https://github.com/oclif/oclif/blob/1393d337e95954d8be29b136a4772944890ab89e/test/integration/util.ts>).

## bubbles: key.Binding, KeyMap và golden test cho TUI (9/10)

**Là khuôn chuẩn cho:** Khuôn thành phần TUI Bubble Tea: phím là dữ liệu (Binding kèm help), KeyMap thay được, và kiểm bằng golden.

[liên kết](https://github.com/charmbracelet/bubbles/blob/e209d47ae15d0c36428dbcff20cd39c95d018267/key/key.go) · `charmbracelet/bubbles` · license: MIT · ★ 9.121 (2026-12-18) · đọc mã tại `e209d47a`

**Vì sao hay:**

- key/key.go định nghĩa Binding(keys, help, disabled) dựng bằng NewBinding(WithKeys, WithHelp); key.Matches chỉ khớp khi binding còn Enabled nên tắt một phím không cần sửa logic Update.
- viewport/keymap.go có DefaultKeyMap() trả KeyMap đầy đủ (PageDown 'pgdown','space','f'...) và Model giữ trường KeyMap, nên ứng dụng đổi phím bằng gán trường.
- help/help.go định nghĩa giao diện KeyMap với ShortHelp() và FullHelp() nên một nguồn phím vừa điều khiển vừa sinh dòng trợ giúp.
- viewport\_test.go dùng golden.RequireEqual(t, view) với thư mục testdata để so đầu ra view; spinner.go ngăn tick lạc bằng id/tag trong TickMsg.

**Học được:**

- Mỗi thành phần: Model, Update trả (Model, Cmd), View; có New(opts...) và cấu hình bằng trường.
- Phím khai báo thành dữ liệu có help đi kèm; dùng Matches thay vì so chuỗi phím rải rác.
- Cung cấp DefaultKeyMap() để người dùng tuỳ biến.
- Kiểm View bằng golden file, và dùng id/tag trong message bất đồng bộ để loại message cũ.

**Cách áp dụng:** Đọc key/key.go, viewport/keymap.go, help/help.go, viewport/viewport\_test.go. Áp dụng khi viết thành phần TUI tái sử dụng (Go) hoặc bất kỳ framework nào có vòng Elm.

**Tránh/giới hạn:** Phiên bản v2 dùng tea.KeyPressMsg, khác các hướng dẫn v1 trên mạng. Chưa chạy test.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `key/key.go`, `viewport/keymap.go`, `help/help.go`, `viewport/viewport_test.go`, `spinner/spinner.go`.

Nguồn ghim: [key/key.go](<https://github.com/charmbracelet/bubbles/blob/e209d47ae15d0c36428dbcff20cd39c95d018267/key/key.go>), [viewport/keymap.go](<https://github.com/charmbracelet/bubbles/blob/e209d47ae15d0c36428dbcff20cd39c95d018267/viewport/keymap.go>), [help/help.go](<https://github.com/charmbracelet/bubbles/blob/e209d47ae15d0c36428dbcff20cd39c95d018267/help/help.go>), [viewport/viewport\_test.go](<https://github.com/charmbracelet/bubbles/blob/e209d47ae15d0c36428dbcff20cd39c95d018267/viewport/viewport_test.go>), [spinner/spinner.go](<https://github.com/charmbracelet/bubbles/blob/e209d47ae15d0c36428dbcff20cd39c95d018267/spinner/spinner.go>).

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

Nguồn ghim: [content/\_index.md](<https://github.com/cli-guidelines/cli-guidelines/blob/697d6a29fc8c93d3981a755c0c7683507ad39c3e/content/_index.md>), [hugo.toml](<https://github.com/cli-guidelines/cli-guidelines/blob/697d6a29fc8c93d3981a755c0c7683507ad39c3e/hugo.toml>), [README.md](<https://github.com/cli-guidelines/cli-guidelines/blob/697d6a29fc8c93d3981a755c0c7683507ad39c3e/README.md>).
