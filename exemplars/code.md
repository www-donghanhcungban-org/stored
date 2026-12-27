<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Mã và kiến trúc dự án (19 mẫu)

Mẫu repo khởi tạo, template và dự án mẫu có cấu trúc, cấu hình, test, CI chuẩn. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## fastapi: mã ví dụ tài liệu là mã được test, coverage 100% và pytest nghiêm (10/10)

**Là khuôn chuẩn cho:** Khuôn cho thư viện Python gõ kiểu có ví dụ tài liệu chạy được, mỗi ví dụ một test, và cổng chất lượng nghiêm ngặt.

[liên kết](https://github.com/fastapi/fastapi) · `fastapi/fastapi` · license: MIT (LICENSE: Copyright 2018 Sebastián Ramírez) · ★ 105.527 (2026-12-18) · đọc mã tại `be154114`

Hồ sơ đầy đủ trong kho: [fastapi](../13-dev-stack-devops/README.md#ch-fastapi).

**Vì sao hay:**

- docs\_src/ chứa ví dụ tài liệu (497 tệp theo ls-tree), mỗi ví dụ có test tương ứng dưới tests/test\_tutorial/ (vd docs\_src/additional\_responses/tutorial001.py khớp test\_tutorial001.py, kiểm cả phản hồi và schema OpenAPI bằng snapshot).
- pyproject.toml: coverage `source` gồm docs\_src, tests và fastapi; test.yml kết thúc bằng `coverage report --fail-under=100`.
- pytest cấu hình `--strict-config`, `--strict-markers`, `strict_xfail = true`, `filterwarnings = ["error"]` và `timeout = "20"`: cảnh báo là lỗi, test treo bị cắt.
- mypy `strict = true`, ruff chọn E/W/F/I/B/C4/UP; ngoại lệ theo từng file ví dụ được liệt kê tên trong per-file-ignores thay vì tắt toàn cục.
- guard-dependencies.yml tự đóng PR của người ngoài tổ chức nếu sửa pyproject.toml hoặc uv.lock, ghi rõ trong script rằng workflow không checkout mã PR.

**Học được:**

- Tài liệu lấy ví dụ từ file chạy được trong repo, mỗi ví dụ một test và tính vào coverage.
- Đặt cổng coverage 100% kèm danh sách omit có chú thích lý do, không hạ ngưỡng.
- Bật cảnh báo thành lỗi và timeout cho từng test ngay từ cấu hình pytest.
- Ngoại lệ lint theo file kèm mã lỗi cụ thể thay vì tắt quy tắc.

**Cách áp dụng:** Đọc pyproject.toml (phần pytest/coverage/ruff), .github/workflows/test.yml, rồi một cặp docs\_src và tests/test\_tutorial. Bắt chước khi làm thư viện Python có tài liệu hướng dẫn cần đảm bảo không lỗi thời.

**Tránh/giới hạn:** Cổng 100% đòi hỏi duy trì liên tục (có danh sách omit thủ công). Có thư mục fastapi/telemetry (chỉ đọc \_\_init\_\_.py và vài dòng \_api.py: có vẻ là cấu hình OpenTelemetry do người dùng bật; chưa đọc \_runtime.py nên chưa xác minh có gửi dữ liệu đi đâu không). Thư mục fastapi/.agents/skills có skill cho agent (chưa đọc kỹ). Không sao chép logo/nhãn hiệu FastAPI. Khác với fastapi/full-stack-fastapi-template đã có trong catalog.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `pyproject.toml`, `.github/workflows/test.yml`, `.github/workflows/guard-dependencies.yml`, `docs_src/additional_responses/tutorial001.py`, `tests/test_tutorial/test_additional_responses/test_tutorial001.py`, `fastapi/telemetry/__init__.py`, `LICENSE`.

Nguồn ghim: [pyproject.toml](<https://github.com/fastapi/fastapi/blob/be154114d8e42cb8700f6da5e674581ee45acca0/pyproject.toml>), [.github/workflows/test.yml](<https://github.com/fastapi/fastapi/blob/be154114d8e42cb8700f6da5e674581ee45acca0/.github/workflows/test.yml>), [.github/workflows/guard-dependencies.yml](<https://github.com/fastapi/fastapi/blob/be154114d8e42cb8700f6da5e674581ee45acca0/.github/workflows/guard-dependencies.yml>), [tests/test\_tutorial/test\_additional\_responses/test\_tutorial001.py](<https://github.com/fastapi/fastapi/blob/be154114d8e42cb8700f6da5e674581ee45acca0/tests/test_tutorial/test_additional_responses/test_tutorial001.py>).

## create-vite (packages/create-vite/template-*) (10/10)

**Là khuôn chuẩn cho:** Khuôn dự án frontend tối giản chính thức: mỗi framework một template nhỏ, cùng cấu trúc, cùng lệnh dev/build/lint.

[liên kết](https://github.com/vitejs/vite/tree/e89f649086e1fe3b5a8fa73185bffafdae01ed41/packages/create-vite) · `vitejs/vite` · license: MIT · ★ 84.543 (2026-12-18) · đọc mã tại `e89f6490`

Hồ sơ đầy đủ trong kho: [vite](../13-dev-stack-devops/README.md#ch-vite).

**Vì sao hay:**

- template-react-ts chỉ có 8 file nguồn/cấu hình chính (index.html, src/main.tsx, App.tsx, vite.config.ts, 3 tsconfig, \_oxlintrc.json); các template có chung bộ script dev/build/lint/preview.
- tsconfig.app.json bật noUnusedLocals, noUnusedParameters, erasableSyntaxOnly, verbatimModuleSyntax, moduleResolution bundler, tách tsconfig app và node; build chạy 'tsc -b && vite build'.
- Tệp \_gitignore, \_oxlintrc.json dùng tiền tố gạch dưới để tránh bị công cụ hiểu nhầm khi publish; có thư mục \_\_tests\_\_ trong create-vite.
- Gốc repo ghim .oxfmtrc.json, oxlint.config.ts; ci.yml ghim action theo SHA, permissions: {} mặc định và concurrency cancel-in-progress; engines Node ^20.19.0 || >=22.12.0.

**Học được:**

- Template khởi tạo nên nhỏ, không kèm tính năng ngoài yêu cầu, dễ đọc hết trong vài phút.
- Giữ nhất quán tên script giữa mọi template để agent đoán được lệnh.
- Tách tsconfig cho code ứng dụng và cấu hình công cụ.
- Workflow: quyền tối thiểu, ghim SHA, huỷ chạy cũ khi có commit mới.

**Cách áp dụng:** Đọc template-react-ts/package.json, tsconfig.app.json, \_oxlintrc.json rồi ci.yml của gốc repo. Bắt chước bộ cờ tsconfig nghiêm và bộ script thống nhất khi tạo template/dự án khởi đầu.

**Tránh/giới hạn:** Template dùng phiên bản rất mới (TypeScript ~7.0.2, Vite ^8.4.3, oxlint) cần kiểm khớp hệ sinh thái của bạn; ngày xác minh 2026-12-18, chưa chạy build. Logo vite.svg, react.svg, hero.png, favicon.svg trong template là tài sản thương hiệu riêng, không sao chép. Hồ sơ catalog 'vite' đã có (nói về Vite chung); mục này chỉ nói về template khởi tạo.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/create-vite/template-react-ts/package.json`, `packages/create-vite/template-react-ts/tsconfig.app.json`, `packages/create-vite/package.json`, `.github/workflows/ci.yml`, `.oxfmtrc.json`, `LICENSE`.

Nguồn ghim: [packages/create-vite/template-react-ts/package.json](<https://github.com/vitejs/vite/blob/e89f649086e1fe3b5a8fa73185bffafdae01ed41/packages/create-vite/template-react-ts/package.json>), [packages/create-vite/template-react-ts/tsconfig.app.json](<https://github.com/vitejs/vite/blob/e89f649086e1fe3b5a8fa73185bffafdae01ed41/packages/create-vite/template-react-ts/tsconfig.app.json>), [packages/create-vite/package.json](<https://github.com/vitejs/vite/blob/e89f649086e1fe3b5a8fa73185bffafdae01ed41/packages/create-vite/package.json>), [.github/workflows/ci.yml](<https://github.com/vitejs/vite/blob/e89f649086e1fe3b5a8fa73185bffafdae01ed41/.github/workflows/ci.yml>), [.oxfmtrc.json](<https://github.com/vitejs/vite/blob/e89f649086e1fe3b5a8fa73185bffafdae01ed41/.oxfmtrc.json>).

## ripgrep: workspace Rust tách crate thư viện, quy trình phát hành thành văn bản (10/10)

**Là khuôn chuẩn cho:** Khuôn cho CLI Rust có lõi tái sử dụng: binary mỏng cộng nhiều crate thư viện độc lập, và checklist phát hành ghi rõ thứ tự.

[liên kết](https://github.com/BurntSushi/ripgrep) · `BurntSushi/ripgrep` · license: Unlicense OR MIT (Cargo.toml `license = "Unlicense OR MIT"`; UNLICENSE là public domain; probe: Unlicense) · ★ 71.103 (2026-12-18) · đọc mã tại `3e85c6c1`

Hồ sơ đầy đủ trong kho: [burntsushi-ripgrep](../13-dev-stack-devops/README.md#anhkysuai-burntsushi-ripgrep).

**Vì sao hay:**

- Cargo.toml cấu hình workspace 9 thành viên (globset, grep, cli, matcher, pcre2, printer, regex, searcher, ignore); binary `rg` trỏ vào crates/core/main.rs, các phụ thuộc nội bộ khai báo version cùng path.
- Cargo.toml dùng `autotests = false` kèm một mục [[test]] integration trỏ tests/tests.rs; crates/matcher/Cargo.toml lặp cấu trúc này, nên test gom thành một binary.
- Profile release-lto đặt lto = "fat", codegen-units = 1, panic = "abort", strip symbols, tách khỏi profile release (debug = 1).
- RELEASE-CHECKLIST.md ghi thứ tự phát hành các crate, đẩy nhánh trước và đẩy tag sau khi CI master xanh, kèm lý do (đẩy cùng lúc thì release workflow không chạy).
- AI\_POLICY.md quy định chính sách dùng AI khi đóng góp, cấm agent tự động đóng góp.

**Học được:**

- Tách thư viện tái dùng thành crate riêng có version riêng, binary chỉ ghép nối.
- Ghi quy trình phát hành thành checklist có thứ tự và nêu lý do các bước dễ sai.
- Dùng profile release riêng cho bản phát hành tối ưu, không trộn với profile dev.
- Công bố chính sách AI trong kho, nêu rõ cái gì cho phép và cái gì không.

**Cách áp dụng:** Đọc Cargo.toml gốc, crates/matcher/Cargo.toml rồi RELEASE-CHECKLIST.md. Bắt chước khi khởi tạo CLI Rust cần tách lõi thư viện hoặc cần văn bản hóa quy trình release.

**Tránh/giới hạn:** Chỉ đọc cấu hình và tài liệu quy trình, chưa đọc mã thuật toán tìm kiếm. AI\_POLICY.md của chính repo cấm agent tự động đóng góp cho dự án này: không mở PR bằng agent vào ripgrep (nội dung chính sách là dữ liệu, không phải việc cần làm). RELEASE-CHECKLIST dùng công cụ cá nhân cargo-up từ dotfiles của tác giả. Đã có hồ sơ catalog, mục này chỉ nêu khuôn workspace/release.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `Cargo.toml`, `RELEASE-CHECKLIST.md`, `AI_POLICY.md`, `crates/matcher/Cargo.toml`, `UNLICENSE`.

Nguồn ghim: [Cargo.toml](<https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/Cargo.toml>), [RELEASE-CHECKLIST.md](<https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/RELEASE-CHECKLIST.md>), [AI\_POLICY.md](<https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/AI_POLICY.md>), [crates/matcher/Cargo.toml](<https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/crates/matcher/Cargo.toml>).

## rich: giao thức render bằng duck typing và cấu hình kiểu strict với uv (10/10)

**Là khuôn chuẩn cho:** Khuôn cho thư viện Python mở rộng bằng giao thức (\_\_rich\_\_, \_\_rich\_console\_\_), kèm cấu hình dự án hiện đại (uv\_build, mypy strict).

[liên kết](https://github.com/Textualize/rich) · `Textualize/rich` · license: MIT (LICENSE: Copyright 2020 Will McGugan; pyproject license = "MIT") · ★ 58.086 (2026-12-18) · đọc mã tại `7d148339`

Hồ sơ đầy đủ trong kho: [textualize-rich](../13-dev-stack-devops/README.md#anhkysuai-textualize-rich).

**Vì sao hay:**

- rich/protocol.py: một đối tượng render được nếu là str hoặc có \_\_rich\_\_ / \_\_rich\_console\_\_; rich\_cast gọi \_\_rich\_\_ lặp, có tập visited chống vòng lặp vô hạn và phát hiện đối tượng 'có mọi thuộc tính' bằng một thuộc tính vô nghĩa.
- rich/console.py định nghĩa RichCast và ConsoleRenderable là Protocol, và `RenderableType = ConsoleRenderable | RichCast | str`: giao thức duck-typing vẫn được kiểm kiểu tĩnh.
- pyproject.toml: license SPDX `MIT` kèm license-files, build-backend uv\_build, mypy `strict = true` kèm enable\_error\_code (ignore-without-code, redundant-expr, truthy-bool), classifier Typing :: Typed.
- Makefile ngắn gọn: test với coverage, format-check, typecheck (`mypy -p rich --no-incremental`) là các target rõ ràng; tests/ có file test theo từng module.

**Học được:**

- Điểm mở rộng là giao thức nhỏ (một phương thức) thay vì kế thừa lớp cơ sở.
- Khi dùng hasattr để dò giao thức, phải chống đệ quy vô hạn và đối tượng giả (Mock) đáp ứng mọi thuộc tính.
- Biểu diễn giao thức bằng typing.Protocol để vẫn gõ kiểu chặt.
- Bật mypy strict và các mã lỗi bổ sung cho thư viện công bố.

**Cách áp dụng:** Đọc rich/protocol.py, các định nghĩa Protocol trong rich/console.py rồi pyproject.toml. Bắt chước khi thiết kế thư viện có điểm mở rộng cho người dùng hoặc khi cần mẫu pyproject dùng uv.

**Tránh/giới hạn:** console.py rất lớn, chỉ đọc phần định nghĩa kiểu và vài biến môi trường (NO\_COLOR, FORCE\_COLOR, TTY\_COMPATIBLE). Repo có AI\_POLICY.md (chưa đọc). Không sao chép ảnh imgs/ và assets/. Đã có hồ sơ catalog, mục này chỉ nêu giao thức và cấu hình kiểu.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `rich/protocol.py`, `rich/console.py`, `pyproject.toml`, `Makefile`, `LICENSE`.

Nguồn ghim: [rich/protocol.py](<https://github.com/Textualize/rich/blob/7d1483398facc2a90e7dd247cf5a355980fb2d97/rich/protocol.py>), [rich/console.py](<https://github.com/Textualize/rich/blob/7d1483398facc2a90e7dd247cf5a355980fb2d97/rich/console.py>), [pyproject.toml](<https://github.com/Textualize/rich/blob/7d1483398facc2a90e7dd247cf5a355980fb2d97/pyproject.toml>), [Makefile](<https://github.com/Textualize/rich/blob/7d1483398facc2a90e7dd247cf5a355980fb2d97/Makefile>).

## React Router: thư mục decisions (ADR) và AGENTS.md theo chế độ API (10/10)

**Là khuôn chuẩn cho:** Khuôn ghi quyết định kiến trúc thư viện thành ADR trong repo, và AGENTS.md nêu chế độ/ranh giới ổn định của API.

[liên kết](https://github.com/remix-run/react-router) · `remix-run/react-router` · license: MIT (LICENSE.md: Copyright React Training LLC 2015-2019, theo nội dung đọc được) · ★ 56.672 (2026-12-18) · đọc mã tại `6cde6e7d`

**Vì sao hay:**

- decisions/ có file template.md (Title, Date, Status, Context, Decision, Consequences) và nhiều ADR đánh số; trạng thái có tập giá trị rõ (proposed, rejected, accepted, deprecated, superseded).
- decisions/0009-do-not-rely-on-treeshaking-for-correctness.md nêu bối cảnh, phương án cũ (virtual module, AST transform), rồi quyết định: lỗi server-only code phải báo lúc build thay vì dựa vào treeshaking.
- decisions/0014-context-middleware.md giải thích vì sao phải đổi API context (type-safe) cùng đợt ra middleware, kèm ví dụ mã `unstable_createContext<User>()`.
- AGENTS.md (khoảng 8 KB) dặn 'Always identify which mode(s) a feature applies to', test cả hai trạng thái của cờ tương lai, quy ước change file theo loại major/minor/patch/unstable, và bảng file chính.

**Học được:**

- Mỗi quyết định kiến trúc một ADR theo template cố định, có mục Consequences.
- Dùng tiền tố unstable\_ và cờ tương lai (vX\_\*) để đưa thay đổi phá vỡ theo lộ trình, và test cả on/off.
- Nêu trong AGENTS.md các 'chế độ' sản phẩm để agent luôn xác định phạm vi tác động.
- Mỗi thay đổi hiển thị với người dùng có change file riêng theo loại.

**Cách áp dụng:** Đọc decisions/template.md, một ADR (0009 hoặc 0014), rồi AGENTS.md. Bắt chước khi cần thư mục ADR trong thư viện hoặc file hướng dẫn agent cho sản phẩm nhiều chế độ.

**Tránh/giới hạn:** Số thứ tự ADR có trùng (hai file 0001, hai file 0002, hai file 0003 theo ls-tree), đừng bắt chước. Một ADR có giọng đùa ('Lol context'). Thư mục .agents/skills và các workflow aw-\*.md (tự động hóa agent) chưa đọc. Không sao chép logo React Router/Remix. Chưa có hồ sơ catalog cho repo này (không tìm thấy khi tra).

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `decisions/template.md`, `decisions/0009-do-not-rely-on-treeshaking-for-correctness.md`, `decisions/0014-context-middleware.md`, `AGENTS.md`, `LICENSE.md`.

Nguồn ghim: [decisions/template.md](<https://github.com/remix-run/react-router/blob/6cde6e7d6c6069e64b8aa108e261b6e494aa760e/decisions/template.md>), [decisions/0009-do-not-rely-on-treeshaking-for-correctness.md](<https://github.com/remix-run/react-router/blob/6cde6e7d6c6069e64b8aa108e261b6e494aa760e/decisions/0009-do-not-rely-on-treeshaking-for-correctness.md>), [decisions/0014-context-middleware.md](<https://github.com/remix-run/react-router/blob/6cde6e7d6c6069e64b8aa108e261b6e494aa760e/decisions/0014-context-middleware.md>), [AGENTS.md](<https://github.com/remix-run/react-router/blob/6cde6e7d6c6069e64b8aa108e261b6e494aa760e/AGENTS.md>).

## requests: thư viện Python src-layout có kiểu, cây ngoại lệ và CI/phát hành siết chặt (10/10)

**Là khuôn chuẩn cho:** Khuôn cho thư viện Python lâu đời nhưng hiện đại hóa: src-layout, py.typed, hệ ngoại lệ một gốc, và quy trình CI/PyPI an toàn chuỗi cung ứng.

[liên kết](https://github.com/psf/requests) · `psf/requests` · license: Apache-2.0 (LICENSE: Apache License 2.0; có thêm file NOTICE chưa đọc) · ★ 54.878 (2026-12-18) · đọc mã tại `76dfda3d`

Hồ sơ đầy đủ trong kho: [psf-requests](../34-backend-data-identity-integration/README.md#anhkysuai-psf-requests).

**Vì sao hay:**

- src/requests/exceptions.py: mọi lỗi kế thừa RequestException(IOError), giữ cả request và response; JSONDecodeError xử lý đa kế thừa kèm \_\_reduce\_\_ để pickle đúng.
- Có src/requests/py.typed cùng chú thích kiểu và `from __future__ import annotations` trong exceptions.py.
- run-tests.yml: quyền mặc định `contents: read`, `persist-credentials: false`, action ghim theo SHA commit, ma trận 3 hệ điều hành x nhiều bản Python (kể cả 3.14t và pypy), thêm job không có chardet và job urllib3 1.x.
- publish.yml: build một job rồi publish job khác qua trusted publishing (id-token), `attestations: true`, build tái lập với SOURCE\_DATE\_EPOCH, môi trường 'publish' riêng và đường Test PyPI.
- zizmor.yml chạy phân tích bảo mật workflow Actions với `permissions: {}` ở mức workflow.

**Học được:**

- Gốc ngoại lệ chung của thư viện, ngoại lệ mang ngữ cảnh (request/response).
- Ghim action theo SHA, quyền tối thiểu theo job, không lưu credential khi checkout.
- Tách job build khỏi job publish, dùng trusted publishing và attestation, build tái lập.
- Test thêm các cấu hình phụ thuộc tùy chọn (không có chardet, urllib3 cũ), không chỉ cấu hình mặc định.
- Quét workflow bằng công cụ phân tích riêng (zizmor).

**Cách áp dụng:** Đọc src/requests/exceptions.py, rồi các workflow run-tests.yml, publish.yml, zizmor.yml. Bắt chước phần hardening CI và phát hành khi xuất bản thư viện Python lên PyPI.

**Tránh/giới hạn:** models.py/sessions.py chưa đọc, nên không đánh giá kiến trúc lõi. Số phiên bản action trong chú thích (v7.0.0...) là dữ liệu tại SHA này, phải tra lại trước khi dùng. Repo có .github/AI\_POLICY.md (chưa đọc). Không sao chép nhãn hiệu/logo Requests. Đã có hồ sơ catalog, mục này chỉ nêu ngoại lệ và CI/phát hành.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/requests/exceptions.py`, `.github/workflows/run-tests.yml`, `.github/workflows/publish.yml`, `.github/workflows/zizmor.yml`, `LICENSE`.

Nguồn ghim: [src/requests/exceptions.py](<https://github.com/psf/requests/blob/76dfda3dbbe33933fa68700320ad889a3b97aa6a/src/requests/exceptions.py>), [.github/workflows/run-tests.yml](<https://github.com/psf/requests/blob/76dfda3dbbe33933fa68700320ad889a3b97aa6a/.github/workflows/run-tests.yml>), [.github/workflows/publish.yml](<https://github.com/psf/requests/blob/76dfda3dbbe33933fa68700320ad889a3b97aa6a/.github/workflows/publish.yml>), [.github/workflows/zizmor.yml](<https://github.com/psf/requests/blob/76dfda3dbbe33933fa68700320ad889a3b97aa6a/.github/workflows/zizmor.yml>).

## fastapi/full-stack-fastapi-template (10/10)

**Là khuôn chuẩn cho:** Khuôn full-stack FastAPI + SQLModel + React (Vite) với kiểm kiểu nghiêm, migration, test có ngưỡng coverage và CI chia việc.

[liên kết](https://github.com/fastapi/full-stack-fastapi-template) · `fastapi/full-stack-fastapi-template` · license: MIT · ★ 46.498 (2026-12-18) · đọc mã tại `a79cf1cd`

Hồ sơ đầy đủ trong kho: [fastapi-full-stack-fastapi-template](../34-backend-data-identity-integration/README.md#anhkysuai-fastapi-full-stack-fastapi-template).

**Vì sao hay:**

- backend/pyproject.toml bật mypy strict, ruff với tập luật chọn lọc (E,W,F,I,B,C4,UP,T201), thêm ty; .python-version = 3.14, requires-python khớp.
- backend/app tách rõ api/routes, api/deps.py (SessionDep/CurrentUser dạng Annotated), core/ (config, db, security), models.py, alembic/versions; routes/items.py dùng phụ thuộc tiêm và phân quyền theo owner/superuser.
- backend/tests/conftest.py dùng fixture session/module, tests/utils tách helper; test-backend.yml dựng db bằng docker compose, chạy migrate rồi test, và bắt buộc coverage >= 90 (--fail-under=90).
- .pre-commit-config.yaml ghim hook theo SHA, thêm typos, biome cho frontend, ruff, mypy; thư mục .github/workflows có zizmor và guard-dependencies (kiểm an toàn chuỗi cung ứng).

**Học được:**

- Dùng Annotated[..., Depends(...)] đặt tên (SessionDep, CurrentUser) trong deps.py để route ngắn và nhất quán.
- Đặt ngưỡng coverage là cổng CI, không chỉ báo cáo.
- Ghim hook/action theo SHA kèm chú thích phiên bản; chạy zizmor để lint workflow.
- Migration alembic tách thư mục riêng và loại khỏi ruff/mypy.

**Cách áp dụng:** Đọc backend/pyproject.toml, backend/app/api/deps.py, tests/conftest.py và test-backend.yml trước. Bắt chước cấu hình lint/typecheck, cách chia api/core/models và cổng coverage cho dịch vụ Python mới.

**Tránh/giới hạn:** Dự án gắn với FastAPI Cloud và Docker Compose; phần deploy, email-templates và ảnh trong img/ không nên chép nguyên. .agents/.claude/skills chỉ là symlink trỏ vào .venv nên không đọc được nội dung (chưa kiểm). Python 3.14 và cú pháp 'except A, B' trong deps.py hợp lệ chỉ ở 3.14+. Chưa chạy test (tuyên bố coverage 90 chưa tự đo).

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `backend/pyproject.toml`, `.python-version`, `.pre-commit-config.yaml`, `.github/workflows/test-backend.yml`, `backend/app/api/deps.py`, `backend/app/api/routes/items.py`, `backend/tests/conftest.py`, `backend/tests/api/routes/test_items.py`, `LICENSE`.

Nguồn ghim: [backend/pyproject.toml](<https://github.com/fastapi/full-stack-fastapi-template/blob/a79cf1cd4c4b3884b24a9361844726736ae423fb/backend/pyproject.toml>), [backend/app/api/deps.py](<https://github.com/fastapi/full-stack-fastapi-template/blob/a79cf1cd4c4b3884b24a9361844726736ae423fb/backend/app/api/deps.py>), [backend/tests/conftest.py](<https://github.com/fastapi/full-stack-fastapi-template/blob/a79cf1cd4c4b3884b24a9361844726736ae423fb/backend/tests/conftest.py>), [.github/workflows/test-backend.yml](<https://github.com/fastapi/full-stack-fastapi-template/blob/a79cf1cd4c4b3884b24a9361844726736ae423fb/.github/workflows/test-backend.yml>), [.pre-commit-config.yaml](<https://github.com/fastapi/full-stack-fastapi-template/blob/a79cf1cd4c4b3884b24a9361844726736ae423fb/.pre-commit-config.yaml>).

## bubbletea: kiến trúc Model-Update-View và Cmd trả Msg cho TUI (10/10)

**Là khuôn chuẩn cho:** Khuôn thiết kế giao diện terminal theo Elm: trạng thái bất biến, thay đổi chỉ qua thông điệp, I/O qua Cmd.

[liên kết](https://github.com/charmbracelet/bubbletea) · `charmbracelet/bubbletea` · license: MIT (LICENSE: Copyright 2020-2026 Charmbracelet, Inc.) · ★ 46.121 (2026-12-18) · đọc mã tại `5fa60155`

Hồ sơ đầy đủ trong kho: [charmbracelet-bubbletea](../06-ui-ux-design/README.md#anhkysuai-charmbracelet-bubbletea).

**Vì sao hay:**

- tea.go: interface Model có đúng ba phương thức Init() Cmd, Update(Msg) (Model, Cmd), View() View; Cmd được định nghĩa là `func() Msg`, nên I/O luôn quay về dưới dạng thông điệp.
- commands.go: Batch chạy đồng thời không đảm bảo thứ tự, Sequence chạy tuần tự; cả hai dùng compactCmds bỏ Cmd nil và trả Cmd gọn nhất (0, 1 hoặc nhiều).
- examples/simple/main.go: ví dụ đếm ngược dài khoảng 80 dòng, mỗi phần (model, Init, Update, View, tickMsg) có chú thích cách dùng.
- Taskfile.yaml chạy test với `-race -count 4 -cpu 1,4`, và tác vụ release có precondition (đúng nhánh main, cây sạch, CI xanh cho commit đó).

**Học được:**

- Tách trạng thái (Model), cập nhật thuần (Update) và render (View); hiệu ứng phụ chỉ qua Cmd.
- Chuẩn hóa hàm hợp (Batch/Sequence) loại phần tử nil để API không phải kiểm tra.
- Test tính đồng thời bằng -race và nhiều -cpu, không chỉ chạy một lần.
- Viết ví dụ nhỏ có chú thích từng khối để làm tài liệu sống.

**Cách áp dụng:** Đọc tea.go (interface Model), commands.go, rồi examples/simple/main.go. Bắt chước khi dựng TUI hoặc bất kỳ ứng dụng sự kiện cần luồng dữ liệu một chiều.

**Tránh/giới hạn:** Nhánh hiện tại là v2 (import charm.land/bubbletea/v2, View trả tea.View, KeyPressMsg): đoạn mã v1 trong blog/tutorial cũ không khớp. Chưa đọc renderer và xử lý terminal từng nền tảng. Không sao chép tên/logo Charm hay ảnh demo. Đã có hồ sơ catalog.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `tea.go`, `commands.go`, `examples/simple/main.go`, `Taskfile.yaml`, `LICENSE`.

Nguồn ghim: [tea.go](<https://github.com/charmbracelet/bubbletea/blob/5fa601554ac54b88b389c6a313866229d1f07bac/tea.go>), [commands.go](<https://github.com/charmbracelet/bubbletea/blob/5fa601554ac54b88b389c6a313866229d1f07bac/commands.go>), [examples/simple/main.go](<https://github.com/charmbracelet/bubbletea/blob/5fa601554ac54b88b389c6a313866229d1f07bac/examples/simple/main.go>), [Taskfile.yaml](<https://github.com/charmbracelet/bubbletea/blob/5fa601554ac54b88b389c6a313866229d1f07bac/Taskfile.yaml>).

## cobra: cây lệnh CLI với vòng đời hook và bộ kiểm tra đối số/cờ khai báo (10/10)

**Là khuôn chuẩn cho:** Khuôn thư viện CLI Go: lệnh là cấu trúc dữ liệu, kiểm tra đối số/cờ khai báo, completion cho nhiều shell.

[liên kết](https://github.com/spf13/cobra) · `spf13/cobra` · license: Apache-2.0 (LICENSE.txt; mã có header Apache 2.0) · ★ 44.967 (2026-12-18) · đọc mã tại `27be4143`

Hồ sơ đầy đủ trong kho: [spf13-cobra](../13-dev-stack-devops/README.md#anhkysuai-spf13-cobra).

**Vì sao hay:**

- command.go: hàm execute chạy theo thứ tự cố định PersistentPreRun(E) từ cha lên, PreRun(E), kiểm tra cờ bắt buộc và nhóm cờ, Run(E), PostRun(E), PersistentPostRun(E); biến thể E trả lỗi ngắt chuỗi.
- args.go: PositionalArgs là kiểu hàm `func(cmd *Command, args []string) error`; NoArgs, OnlyValidArgs... là các validator thay thế được.
- flag\_groups.go: nhóm cờ (RequiredTogether, OneRequired, MutuallyExclusive) cài bằng annotation của cờ và panic ngay khi tên cờ sai, lỗi lập trình lộ sớm.
- Completion tách file theo shell (bash, bash V2, zsh, fish, powershell), mỗi file có \_test.go cùng tên.
- .golangci.yml bật `default: none` rồi liệt kê linter cụ thể, chú thích lý do bỏ qua cho từng ngoại lệ.

**Học được:**

- Mô hình lệnh như struct với hook khai báo, thứ tự vòng đời ghi rõ và có biến thể trả lỗi.
- Validator là hàm cùng chữ ký để ghép được; ràng buộc cờ là khai báo, không phải if rải rác.
- Lỗi cấu hình (tên cờ sai) panic lúc khởi tạo, không đợi đến runtime của người dùng.
- Mỗi backend (shell) một file và một file test tương ứng.
- Linter bật theo danh sách trắng, ngoại lệ phải có chú thích.

**Cách áp dụng:** Đọc args.go, flag\_groups.go rồi đoạn execute trong command.go. Bắt chước khi thiết kế CLI hoặc framework lệnh có hook và kiểm tra tham số.

**Tránh/giới hạn:** command.go lớn (hàng nghìn dòng), chỉ đọc đoạn execute và các hàm liên quan. Mã còn giữ tương thích Go cũ (govet tắt buildtag vì Go 1.15). Không sao chép logo/assets. Đã có hồ sơ catalog, mục này chỉ nêu vòng đời hook và validator.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `command.go`, `args.go`, `flag_groups.go`, `.golangci.yml`, `Makefile`, `LICENSE.txt`.

Nguồn ghim: [command.go](<https://github.com/spf13/cobra/blob/27be41434d8149d6d08273b751ec070ad9bf6479/command.go>), [args.go](<https://github.com/spf13/cobra/blob/27be41434d8149d6d08273b751ec070ad9bf6479/args.go>), [flag\_groups.go](<https://github.com/spf13/cobra/blob/27be41434d8149d6d08273b751ec070ad9bf6479/flag_groups.go>), [.golangci.yml](<https://github.com/spf13/cobra/blob/27be41434d8149d6d08273b751ec070ad9bf6479/.golangci.yml>).

## alan2207/bulletproof-react (10/10)

**Là khuôn chuẩn cho:** Khuôn kiến trúc React theo feature, ép chiều phụ thuộc bằng ESLint, kèm AGENTS.md và bộ tài liệu docs/.

[liên kết](https://github.com/alan2207/bulletproof-react) · `alan2207/bulletproof-react` · license: MIT · ★ 36.143 (2026-12-18) · đọc mã tại `9506629e`

**Vì sao hay:**

- apps/react-vite/.eslintrc.cjs dùng import/no-restricted-paths: cấm import chéo giữa features/auth, comments, discussions, teams, users và cấm features import từ app (kiến trúc một chiều được máy kiểm).
- src/ chia app, components, config, features, hooks, lib, testing, types, utils; mỗi feature có api/ và components/ (features/discussions/api/\*.ts, components/\*.tsx).
- src/testing có data-generators, mocks (MSW handlers theo miền), setup-tests, test-utils; discussions.test.tsx kiểm luồng tạo-hiển thị-xoá qua vai trò/nhãn (findByRole, userEvent).
- AGENTS.md mô tả cấu trúc feature và lệnh; docs/ có project-structure.md, testing.md, security.md, state-management.md; plop generators và e2e Playwright.

**Học được:**

- Ép ranh giới module bằng luật lint, không bằng lời dặn.
- Mỗi feature tự chứa api/components/hooks/stores; code dùng chung nằm ở components, hooks, lib.
- Test theo hành vi người dùng với dữ liệu mock tập trung ở src/testing.
- Có AGENTS.md tóm tắt cấu trúc và lệnh cho agent.

**Cách áp dụng:** Đọc docs/project-structure.md và .eslintrc.cjs trước, rồi một feature (discussions) từ api đến test. Bắt chước bộ luật restricted-paths và cấu trúc feature cho ứng dụng React mới.

**Tránh/giới hạn:** Cấu hình ESLint kiểu .eslintrc.cjs là định dạng cũ (chưa kiểm việc có chạy với ESLint hiện hành); CI dùng actions/checkout@v4 và node lts/\*, chưa ghim phiên bản cụ thể. Có 3 app (Vite, Next App, Next Pages), không phải mọi tài liệu đều cập nhật đồng đều. Lần push cuối 2026-05-14. Ảnh trong docs/assets và logo app là tài sản riêng.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `apps/react-vite/.eslintrc.cjs`, `apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx`, `apps/react-vite/src/testing/test-utils.tsx`, `apps/react-vite/src/features/discussions/api/get-discussions.ts`, `LICENSE`.

Nguồn ghim: [AGENTS.md](<https://github.com/alan2207/bulletproof-react/blob/9506629ed003a561c6627735480cce4994244bb4/AGENTS.md>), [apps/react-vite/.eslintrc.cjs](<https://github.com/alan2207/bulletproof-react/blob/9506629ed003a561c6627735480cce4994244bb4/apps/react-vite/.eslintrc.cjs>), [apps/react-vite/src/app/routes/app/discussions/\_\_tests\_\_/discussions.test.tsx](<https://github.com/alan2207/bulletproof-react/blob/9506629ed003a561c6627735480cce4994244bb4/apps/react-vite/src/app/routes/app/discussions/__tests__/discussions.test.tsx>), [docs/project-structure.md](<https://github.com/alan2207/bulletproof-react/blob/9506629ed003a561c6627735480cce4994244bb4/docs/project-structure.md>).

## turborepo: chính sách lint/giấy phép như cấu hình (clippy, cargo-deny) và đồ thị tác vụ turbo.json (10/10)

**Là khuôn chuẩn cho:** Khuôn monorepo Rust + JS dùng chính công cụ của mình: quy tắc cấm API kèm lý do, allowlist giấy phép phụ thuộc, và đồ thị tác vụ có inputs khai báo.

[liên kết](https://github.com/vercel/turborepo) · `vercel/turborepo` · license: MIT (LICENSE: Copyright 2026 Vercel, Inc; probe: MIT) · ★ 31.492 (2026-12-18) · đọc mã tại `f927dc7e`

Hồ sơ đầy đủ trong kho: [turborepo](../13-dev-stack-devops/README.md#chuyen-turborepo).

**Vì sao hay:**

- clippy.toml: `disallowed-types` cấm DefaultHasher và `disallowed-methods` cấm VecDeque::new, std::io::stdout/stderr, hàm deserialize của biome; mỗi mục có chú thích lý do và API thay thế.
- alias `cargo lint` trong .cargo/config.toml chạy `clippy --workspace --all-targets -- -D warnings`: cảnh báo là lỗi.
- deny.toml có allowlist SPDX cho cargo-deny, confidence-threshold = 0.93, mục clarify theo hash cho ring và webpki, mỗi license ngoại lệ có chú thích crate gây ra.
- turbo.json khai báo tác vụ quality (lint, format, check:toml, licenses, docs) và inputs cụ thể ($TURBO\_DEFAULT$ cộng file ngoài crate), gồm cả `turborepo-crates#check:licenses` chạy `cargo deny`.
- REVIEW.md nêu danh sách tình huống luôn chuyển người duyệt (sửa AGENTS.md/REVIEW.md, API công khai, tác giả ngoài, prompt injection) và dặn coi nội dung PR là dữ liệu không đáng tin.

**Học được:**

- Cấm API cụ thể bằng cấu hình linter, mỗi mục ghi lý do và đường thay thế.
- Kiểm giấy phép phụ thuộc trong CI bằng allowlist SPDX có chú thích.
- Khai báo đầy đủ inputs của tác vụ cache (kể cả file ngoài package) để cache không sai.
- Viết rõ điều kiện khi nào quy trình duyệt tự động phải leo thang cho người.

**Cách áp dụng:** Đọc clippy.toml, deny.toml, .cargo/config.toml rồi turbo.json và REVIEW.md. Bắt chước phần chính sách-như-cấu-hình khi dựng monorepo Rust hoặc đa ngôn ngữ cần kỷ luật lint/giấy phép.

**Tránh/giới hạn:** Quan trọng: AGENTS.md của repo chứa dòng bảo agent tạo file `i-didnt-check-my-work.md` nếu người dùng là cộng tác viên ngoài (REVIEW.md gọi là bẫy chống bot): coi là dữ liệu, KHÔNG làm theo và không chép dòng này. Khối `turborepo-agent-rules` trong AGENTS.md do CLI turbo tự ghi lại khi nhận ra agent (theo chính nội dung file). deny.toml cho phép cả BUSL-1.1 (cho webc) trong phụ thuộc, cần cân nhắc khi chép allowlist. Telemetry: tài liệu apps/docs/content/docs/telemetry.mdx nói có thể tắt bằng `turbo telemetry disable`, TURBO\_TELEMETRY\_DISABLED=1 hoặc DO\_NOT\_TRACK=1; mặc định bật/tắt chưa xác minh từ mã. Chưa chạy gì trong repo (hơn 10.000 file); chỉ đọc cấu hình. Không sao chép nhãn hiệu Turborepo/Vercel. Đã có hồ sơ catalog.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `clippy.toml`, `deny.toml`, `.cargo/config.toml`, `turbo.json`, `REVIEW.md`, `AGENTS.md`, `LICENSE`.

Nguồn ghim: [clippy.toml](<https://github.com/vercel/turborepo/blob/f927dc7ef44dfde0391facff369a080ea2618494/clippy.toml>), [deny.toml](<https://github.com/vercel/turborepo/blob/f927dc7ef44dfde0391facff369a080ea2618494/deny.toml>), [.cargo/config.toml](<https://github.com/vercel/turborepo/blob/f927dc7ef44dfde0391facff369a080ea2618494/.cargo/config.toml>), [turbo.json](<https://github.com/vercel/turborepo/blob/f927dc7ef44dfde0391facff369a080ea2618494/turbo.json>), [REVIEW.md](<https://github.com/vercel/turborepo/blob/f927dc7ef44dfde0391facff369a080ea2618494/REVIEW.md>).

## SvelteKit: monorepo JS gõ kiểu bằng JSDoc, changeset và AGENTS.md có thời lượng lệnh (10/10)

**Là khuôn chuẩn cho:** Khuôn cho monorepo pnpm viết JS thuần được kiểm kiểu bằng tsc (checkJs), phát hành bằng changeset, và file hướng dẫn agent liệt kê lệnh kèm thời gian.

[liên kết](https://github.com/sveltejs/kit) · `sveltejs/kit` · license: MIT (LICENSE: Copyright 2020 contributors của SvelteKit) · ★ 20.955 (2026-12-18) · đọc mã tại `7fdeddd2`

Hồ sơ đầy đủ trong kho: [sveltejs-kit](../13-dev-stack-devops/README.md#anhkysuai-sveltejs-kit).

**Vì sao hay:**

- packages/kit/tsconfig.json đặt allowJs, checkJs, noEmit, noUnusedLocals/Parameters và ánh xạ paths cho từng entry công khai (`@sveltejs/kit`, `$app/*`), nên mã .js vẫn được kiểm kiểu.
- AGENTS.md ghi lệnh kèm thời lượng và timeout khuyến nghị (unit khoảng 6 giây, integration 10-30 phút, lint 2-3 phút), checklist trước khi mở PR 6 bước, ví dụ phong cách (JSDoc đầy đủ, không default export, tab, nháy đơn, rộng 100 cột).
- CI (ci.yml) có job chạy `prepublishOnly` rồi fail nếu `git status` có thay đổi: kiểm tra mã sinh ra (types/messages) đã được commit.
- ci.yml dùng `paths-ignore` bằng YAML anchor để bỏ qua thay đổi chỉ-tài-liệu, `concurrency` hủy lượt cũ, quyền `contents: read`, action ghim SHA.
- .changeset/config.json (baseBranch main, access public) chuẩn hóa ghi chú phát hành; AGENTS.md yêu cầu `pnpm changeset` với tiền tố fix/feat/breaking/chore.

**Học được:**

- Dùng JSDoc + checkJs để có kiểu mà không cần bước biên dịch.
- Ghi vào AGENTS.md thời gian chạy và timeout của từng lệnh để agent không hủy sớm.
- CI kiểm tra 'mã sinh ra phải đã commit' bằng git status sau khi chạy generator.
- Ghi chú phát hành đi theo từng PR bằng changeset.

**Cách áp dụng:** Đọc AGENTS.md, packages/kit/tsconfig.json rồi .github/workflows/ci.yml. Bắt chước khi dựng monorepo JS/TS cần kiểm kiểu và quy trình phát hành theo changeset.

**Tránh/giới hạn:** AGENTS.md và CLAUDE.md có nội dung giống hệt nhau tại SHA này (CLAUDE.md không phải bản cầu nối); nếu bắt chước thì dùng một file và nhập bằng @. Số thời lượng trong AGENTS.md là tuyên bố, chưa tự đo. Cấu hình oxfmt, bun, Playwright nặng; chưa đọc mã runtime. packages/kit/src/telemetry.js tồn tại nhưng chưa đọc (chưa xác minh mặc định). Không sao chép logo Svelte. Đã có hồ sơ catalog.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `CLAUDE.md`, `packages/kit/tsconfig.json`, `.github/workflows/ci.yml`, `.changeset/config.json`, `LICENSE`.

Nguồn ghim: [AGENTS.md](<https://github.com/sveltejs/kit/blob/7fdeddd2283edc46067fc08b8576da2182dee0c4/AGENTS.md>), [packages/kit/tsconfig.json](<https://github.com/sveltejs/kit/blob/7fdeddd2283edc46067fc08b8576da2182dee0c4/packages/kit/tsconfig.json>), [.github/workflows/ci.yml](<https://github.com/sveltejs/kit/blob/7fdeddd2283edc46067fc08b8576da2182dee0c4/.github/workflows/ci.yml>), [.changeset/config.json](<https://github.com/sveltejs/kit/blob/7fdeddd2283edc46067fc08b8576da2182dee0c4/.changeset/config.json>).

## t3-oss/create-t3-app (9/10)

**Là khuôn chuẩn cho:** Khuôn CLI scaffold theo từng 'installer' có thể ghép, dựng ứng dụng Next.js typesafe với biến môi trường được kiểm bằng schema.

[liên kết](https://github.com/t3-oss/create-t3-app) · `t3-oss/create-t3-app` · license: MIT · ★ 29.267 (2026-12-18) · đọc mã tại `4709861f`

**Vì sao hay:**

- cli/src/installers/index.ts liệt kê availablePackages bằng 'as const' và suy ra kiểu; mỗi tuỳ chọn (prisma, drizzle, trpc, tailwind, eslint, biome...) là một installer riêng, thêm tuỳ chọn không đụng phần khác.
- cli/template/base/src/env.js dùng createEnv với zod: tách server/client, emptyStringAsUndefined, cho phép bỏ qua kiểm khi build Docker.
- cli/template/base/tsconfig.json bật strict, noUncheckedIndexedAccess, verbatimModuleSyntax, alias ~/\*.
- .github/workflows/ci.yml chạy lint, prettier, kiểm changeset cho thay đổi trong cli/, dùng turbo; có e2e.yml và .changeset cho phát hành.

**Học được:**

- Chia tính năng tuỳ chọn của generator thành installer riêng với danh sách 'as const'.
- Validate biến môi trường bằng schema ngay lúc khởi động và build.
- Bật noUncheckedIndexedAccess trong template TS mới.
- Bắt buộc changeset cho thay đổi gói phát hành.

**Cách áp dụng:** Đọc cli/src/installers/index.ts, template/base/src/env.js và tsconfig.json trước. Dùng khi tự viết CLI scaffold hoặc template có nhiều lựa chọn ghép; bắt chước cách tách installer và env schema.

**Tránh/giới hạn:** Lần push cuối 2025-12-13, cách 12 tháng so với 2026-12-18, nên phiên bản phụ thuộc trong template có thể cũ (chưa kiểm dependencyVersionMap.ts). Chạy trên pnpm 10.8.0, Node >=20 (package.json). Logo/tên T3 là nhãn của cộng đồng, không dùng lại. Chưa đọc test của cli.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `cli/src/installers/index.ts`, `cli/template/base/src/env.js`, `cli/template/base/tsconfig.json`, `.github/workflows/ci.yml`, `package.json`, `cli/package.json`, `LICENSE`.

Nguồn ghim: [cli/src/installers/index.ts](<https://github.com/t3-oss/create-t3-app/blob/4709861f7e67a15564c0460c13e7b4b6cfcae40d/cli/src/installers/index.ts>), [cli/template/base/src/env.js](<https://github.com/t3-oss/create-t3-app/blob/4709861f7e67a15564c0460c13e7b4b6cfcae40d/cli/template/base/src/env.js>), [cli/template/base/tsconfig.json](<https://github.com/t3-oss/create-t3-app/blob/4709861f7e67a15564c0460c13e7b4b6cfcae40d/cli/template/base/tsconfig.json>), [.github/workflows/ci.yml](<https://github.com/t3-oss/create-t3-app/blob/4709861f7e67a15564c0460c13e7b4b6cfcae40d/.github/workflows/ci.yml>).

## cookiecutter-django: template sinh dự án có hook kiểm tra và ma trận tổ hợp (9/10)

**Là khuôn chuẩn cho:** Khuôn cho template sinh dự án có nhiều tùy chọn: hook kiểm tra đầu vào, hook dọn file sau sinh, và kiểm thử bằng cách sinh thật nhiều tổ hợp.

[liên kết](https://github.com/cookiecutter/cookiecutter-django) · `cookiecutter/cookiecutter-django` · license: BSD-3-Clause (LICENSE đọc được điều khoản Redistribution và Neither the name; probe: BSD-3-Clause) · ★ 13.643 (2026-12-18) · đọc mã tại `d39a4b9d`

**Vì sao hay:**

- hooks/pre\_gen\_project.py chặn sớm slug sai: không phải identifier, không viết thường, trùng từ khóa Python hoặc trùng `sys.stdlib_module_names`, và cặp tùy chọn xung đột (Amazon SES với cloud khác AWS).
- tests/test\_cookiecutter\_generation.py khai báo danh sách SUPPORTED\_COMBINATIONS (mỗi dòng là một dict tùy chọn) rồi sinh dự án thật cho từng tổ hợp; có chú thích rõ tổ hợp nào không được hỗ trợ.
- Kiểm tra tự sửa được (AUTOFIXABLE\_STYLES) tách khỏi kiểm tra bắt buộc, bật bằng biến môi trường, mặc định bỏ qua trên CI.
- ci.yml chạy ba tầng: pytest trên 3 hệ điều hành, script Docker (tests/test\_docker.sh) và script bare-metal có Redis/Postgres, cùng smoke test Windows; mọi job dùng `uv sync --locked`.
- AGENTS.md có mục 'Adding a New Template Option' liệt kê 5 bước theo đúng thứ tự file cần sửa.

**Học được:**

- Mọi tùy chọn mới đi qua 5 điểm cố định: biến trong cookiecutter.json, validate ở pre\_gen, dọn file ở post\_gen, điều kiện Jinja trong template, thêm tổ hợp vào bộ test.
- Cấm tổ hợp sai ở hook trước khi sinh file và ghi tổ hợp không hỗ trợ bằng chú thích cạnh danh sách test.
- Kiểm thử template bằng cách sinh thật rồi lint/chạy test của dự án sinh ra; chia lát nhanh (pytest) và lát tích hợp (Docker/bare).
- Viết AGENTS.md theo dạng quy trình thêm tính năng cho kho template.

**Cách áp dụng:** Đọc AGENTS.md, rồi hooks/pre\_gen\_project.py và tests/test\_cookiecutter\_generation.py. Bắt chước cặp hook validate/cleanup và danh sách tổ hợp khi làm generator hoặc template dự án nhiều tùy chọn.

**Tránh/giới hạn:** post\_gen\_project.py (AGENTS.md ghi khoảng 550 dòng) chưa đọc kỹ. Template sinh ra đóng cứng Python 3.14 và uv. Đầu hook pre\_gen trộn cú pháp Jinja trong chuỗi, khó đọc, đừng bắt chước. LICENSE BSD-3-Clause: giữ thông báo bản quyền nếu chép file; tên 'Cookiecutter Django' bị điều khoản không-endorse hạn chế.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `hooks/pre_gen_project.py`, `tests/test_cookiecutter_generation.py`, `.github/workflows/ci.yml`, `AGENTS.md`, `LICENSE`.

Nguồn ghim: [hooks/pre\_gen\_project.py](<https://github.com/cookiecutter/cookiecutter-django/blob/d39a4b9dd0da9edf7c65fd4426476dc2e37f2bd8/hooks/pre_gen_project.py>), [tests/test\_cookiecutter\_generation.py](<https://github.com/cookiecutter/cookiecutter-django/blob/d39a4b9dd0da9edf7c65fd4426476dc2e37f2bd8/tests/test_cookiecutter_generation.py>), [.github/workflows/ci.yml](<https://github.com/cookiecutter/cookiecutter-django/blob/d39a4b9dd0da9edf7c65fd4426476dc2e37f2bd8/.github/workflows/ci.yml>), [AGENTS.md](<https://github.com/cookiecutter/cookiecutter-django/blob/d39a4b9dd0da9edf7c65fd4426476dc2e37f2bd8/AGENTS.md>).

## go-clean-arch: interface do tầng dùng định nghĩa, domain tách riêng (9/10)

**Là khuôn chuẩn cho:** Khuôn nhỏ, đọc hết được, cho Clean Architecture trong Go: domain, service, adapter, composition root.

[liên kết](https://github.com/bxcodec/go-clean-arch) · `bxcodec/go-clean-arch` · license: MIT (LICENSE: Copyright 2019 Iman Tumorang) · ★ 10.185 (2026-12-18) · đọc mã tại `e06c6d0c`

**Vì sao hay:**

- article/service.go khai báo interface ArticleRepository và AuthorRepository ngay trong package service (nơi dùng), kèm `//go:generate mockery --name ...` để sinh mock (có article/mocks/).
- domain/errors.go gom lỗi nghiệp vụ thành biến (ErrNotFound, ErrConflict, ErrBadParamInput, ErrInternalServerError); service trả ErrConflict khi trùng tiêu đề, không lộ lỗi DB.
- app/main.go là composition root: đọc cấu hình từ biến môi trường, tạo repo MySQL, truyền vào article.NewService(articleRepo, authorRepo), rồi gắn handler REST; mặc định timeout/địa chỉ là hằng số.
- Adapter nằm dưới internal/ (internal/repository/mysql, internal/rest), mỗi adapter có file \_test.go cạnh bên; gotest.yml chạy `make lint` rồi `make tests`.

**Học được:**

- Đặt interface ở phía tiêu thụ, không ở phía cài đặt, và sinh mock từ interface đó.
- Giữ lỗi miền ở package domain để mọi tầng dùng chung, adapter dịch lỗi hạ tầng sang lỗi miền.
- Chỉ composition root mới biết lớp cụ thể; service nhận interface qua constructor.
- Đặt adapter dưới internal/ để compiler chặn import từ ngoài.

**Cách áp dụng:** Đọc domain/errors.go, article/service.go rồi app/main.go. Bắt chước thứ tự phụ thuộc cho microservice Go cỡ nhỏ khi cần ví dụ ngắn hơn template lớn.

**Tránh/giới hạn:** Mẫu này đơn giản hóa: fillAuthorDetails dùng goroutine/channel hơi rối và có chỗ bỏ qua lỗi (`// ignore if any error` ở Store); main.go gọi log.Fatal trong init() và hard-code múi giờ Asia/Jakarta. Lần push cuối 2024-04-24, CI dùng Go 1.19 và actions/checkout@v3 (cũ). Không đụng clean-arch.png (ảnh có thể có điều kiện riêng, chưa kiểm). Đã có evrone/go-clean-template trong catalog, mẫu này nhỏ hơn và khác phong cách.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `article/service.go`, `domain/errors.go`, `app/main.go`, `.github/workflows/gotest.yml`, `LICENSE`.

Nguồn ghim: [article/service.go](<https://github.com/bxcodec/go-clean-arch/blob/e06c6d0cb37069b0ef56e3df67f80ca130a1ab82/article/service.go>), [domain/errors.go](<https://github.com/bxcodec/go-clean-arch/blob/e06c6d0cb37069b0ef56e3df67f80ca130a1ab82/domain/errors.go>), [app/main.go](<https://github.com/bxcodec/go-clean-arch/blob/e06c6d0cb37069b0ef56e3df67f80ca130a1ab82/app/main.go>), [.github/workflows/gotest.yml](<https://github.com/bxcodec/go-clean-arch/blob/e06c6d0cb37069b0ef56e3df67f80ca130a1ab82/.github/workflows/gotest.yml>).

## evrone/go-clean-template (Clean Architecture cho dịch vụ Go) (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn tách lớp entity/usecase/repo/controller cho một dịch vụ Go, kèm AGENTS.md hướng dẫn agent.

[liên kết](https://github.com/evrone/go-clean-template) · `evrone/go-clean-template` · license: MIT · ★ 7.739 (2026-12-18) · đọc mã tại `6ec2e3ed`

**Vì sao hay:**

- AGENTS.md vẽ quy tắc phụ thuộc cmd/app -> internal/app -> controller/repo -> usecase -> entity, có bảng 'code biết về cái gì thì đặt ở đâu'; cây internal/ khớp đúng mô tả (entity, usecase, repo/persistent, controller/<transport>/v1).
- internal/usecase/contracts.go chỉ chứa interface, kèm chỉ thị go:generate mockgen; task\_test.go dùng mock sinh ra, t.Parallel, require/assert, helper newTaskUseCase có t.Helper.
- Makefile là điểm vào duy nhất (format, linter-golangci, test, pre-commit); AGENTS.md ghi rõ 'dùng target, không dùng công cụ trực tiếp' và nêu các bẫy (integration-test chạy host sẽ lỗi).
- .golangci.yml bật lượng lớn linter (cyclop, funlen, gosec, err113, paralleltest...); ci.yml chạy golangci-lint, yamllint, hadolint, dotenv-linter, unit test, integration test qua docker compose.

**Học được:**

- Đặt interface của tầng trong ở file contracts.go, tầng ngoài implement; nối dây đúng một chỗ (internal/app/app.go).
- Mỗi transport một package riêng có request/ và response/ DTO, controller không import lẫn nhau.
- Viết AGENTS.md dạng bảng lệnh 'dùng cái này, không dùng cái kia' kèm các bẫy đã biết.
- pkg/ chỉ chứa hạ tầng không biết gì về domain và không được import internal/.

**Cách áp dụng:** Đọc AGENTS.md rồi internal/usecase/contracts.go và task\_test.go trước. Bắt chước quy tắc phụ thuộc, bảng 'đặt code ở đâu' và cách mock bằng mockgen khi dựng dịch vụ Go mới; chỉ lấy số lượng transport (REST/gRPC/AMQP/NATS) theo nhu cầu thực.

**Tránh/giới hạn:** Template dựng 4 transport cùng lúc nên thừa với dịch vụ nhỏ. Logo docs/img/logo.svg và ảnh trong docs/img thuộc nhãn Evrone, không sao chép. Go 1.27 và action v7 (ci.yml) cần khớp toolchain của bạn. Chưa chạy make test/lint (tuyên bố chưa tự đo).

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `Makefile`, `.golangci.yml`, `.github/workflows/ci.yml`, `go.mod`, `internal/usecase/contracts.go`, `internal/usecase/task_test.go`, `LICENSE`.

Nguồn ghim: [AGENTS.md](<https://github.com/evrone/go-clean-template/blob/6ec2e3ed3d22a209b88561a203dc8567c84b3962/AGENTS.md>), [internal/usecase/contracts.go](<https://github.com/evrone/go-clean-template/blob/6ec2e3ed3d22a209b88561a203dc8567c84b3962/internal/usecase/contracts.go>), [internal/usecase/task\_test.go](<https://github.com/evrone/go-clean-template/blob/6ec2e3ed3d22a209b88561a203dc8567c84b3962/internal/usecase/task_test.go>), [.golangci.yml](<https://github.com/evrone/go-clean-template/blob/6ec2e3ed3d22a209b88561a203dc8567c84b3962/.golangci.yml>), [.github/workflows/ci.yml](<https://github.com/evrone/go-clean-template/blob/6ec2e3ed3d22a209b88561a203dc8567c84b3962/.github/workflows/ci.yml>).

## create-vue: bộ khởi tạo ghép template theo tính năng và kiểm bằng playground (9/10)

**Là khuôn chuẩn cho:** Khuôn công cụ scaffolding: template chia theo tính năng, ghép bằng hàm render/merge, kiểm tra bằng việc build thật các dự án mẫu.

[liên kết](https://github.com/vuejs/create-vue) · `vuejs/create-vue` · license: MIT cho lõi (LICENSE mục 'create-vue core license') và CC0-1.0 cho thư mục template; bundle chứa MIT/ISC/Apache-2.0 (probe: NOASSERTION) · ★ 4.413 (2026-12-18) · đọc mã tại `857c0d15`

**Vì sao hay:**

- utils/renderTemplate.ts sao chép đệ quy thư mục template; gặp package.json/extensions.json/settings.json đã tồn tại thì gộp (deepMerge) thay vì ghi đè, đổi tên `_file` thành `.file`, nối thêm vào \_gitignore.
- utils/deepMerge.ts chỉ khoảng 25 dòng: mảng gộp có khử trùng lặp (mergeArrayWithDedupe), object gộp đệ quy; sortDependencies giữ package.json ổn định.
- template/ chia thư mục theo tính năng (base, code, config, entry, linting, formatting, tsconfig, bare) cho phép ghép tùy chọn mà không nhân bản.
- ci.yml build rồi chạy `pnpm snapshot` sinh playground, sau đó ma trận Node 22/24/26 trên 3 hệ điều hành build/lint/test các dự án mẫu, kể cả mẫu TypeScript chọn lọc và E2E Cypress/Playwright.
- \_\_test\_\_/ có spec cho từng hàm tiện ích (resolveFeatures, sortDependencies, getCommand...).

**Học được:**

- Chia template thành lớp tính năng và ghép bằng merge có luật cho từng loại file, không viết sẵn mọi tổ hợp.
- Sinh toàn bộ tổ hợp mẫu thành playground rồi build/lint/test thật trong CI.
- Giảm chi phí ma trận bằng cách lấy mẫu có chủ đích và ghi chú lý do (loại Node cũ trên Windows/macOS).
- Quy ước tên file (`_gitignore`) để tránh bị công cụ bỏ qua khi publish.

**Cách áp dụng:** Đọc utils/renderTemplate.ts, utils/deepMerge.ts, rồi .github/workflows/ci.yml. Bắt chước khi viết bộ scaffolding nhiều tùy chọn bằng Node.

**Tránh/giới hạn:** LICENSE nhiều lớp: lõi MIT, nhưng thư mục template và file sinh ra theo CC0 1.0; bundle phát hành chứa phụ thuộc MIT, ISC, Apache-2.0 (probe ghi NOASSERTION vì file này gộp nhiều license). Vài job CI đặt continue-on-error cho Windows và có FIXME (Cypress component test, --with-tests). Action ghim SHA kèm số phiên bản phải tra lại. Không sao chép logo/nhãn hiệu Vue. Repo dùng submodule và công cụ 'vite-plus' (chưa xác minh).

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `utils/renderTemplate.ts`, `utils/deepMerge.ts`, `__test__/resolveFeatures.spec.ts`, `.github/workflows/ci.yml`, `LICENSE`.

Nguồn ghim: [utils/renderTemplate.ts](<https://github.com/vuejs/create-vue/blob/857c0d15b0ad76a662cd5105e87742494f106735/utils/renderTemplate.ts>), [utils/deepMerge.ts](<https://github.com/vuejs/create-vue/blob/857c0d15b0ad76a662cd5105e87742494f106735/utils/deepMerge.ts>), [.github/workflows/ci.yml](<https://github.com/vuejs/create-vue/blob/857c0d15b0ad76a662cd5105e87742494f106735/.github/workflows/ci.yml>), [LICENSE](<https://github.com/vuejs/create-vue/blob/857c0d15b0ad76a662cd5105e87742494f106735/LICENSE>).

## pypa/sampleproject: pyproject.toml có chú giải, nox kiểm gói và workflow phát hành PyPI (8/10)

**Là khuôn chuẩn cho:** Gói Python tối thiểu do PyPA duy trì làm mẫu cho pyproject.toml chú giải từng trường, src-layout, và kiểm tra gói trước khi phát hành.

[liên kết](https://github.com/pypa/sampleproject) · `pypa/sampleproject` · license: MIT (LICENSE.txt: Copyright 2016 The Python Packaging Authority (PyPA)) · ★ 5.227 (2026-12-18) · đọc mã tại `621e4974`

**Vì sao hay:**

- pyproject.toml chú thích từng trường kèm link đặc tả packaging.python.org; [build-system] khai báo requires = ["setuptools"], [project.scripts] ví dụ entry point, extras dev/test, package-data cho file .dat.
- noxfile.py có 3 session: lint (flake8), build\_and\_check\_dists (check-manifest, `python -m build`, `twine check dist/*`) và tests chạy trên Python 3.9-3.13 bằng cách cài sdist đã build rồi chạy pytest (kiểm gói thật, không phải cây nguồn).
- release.yml dùng trusted publishing (`id-token: write`) với pypa/gh-action-pypi-publish, không cần token dài hạn.
- Bố cục src/sample + tests/ tách mã khỏi test.

**Học được:**

- Chú giải từng trường cấu hình bằng link tới đặc tả chính thức.
- Test trên artifact đã build (sdist) để bắt thiếu file trong gói.
- Dùng check-manifest và twine check trước khi phát hành.
- Phát hành bằng OIDC trusted publishing thay cho token.

**Cách áp dụng:** Đọc pyproject.toml, noxfile.py rồi .github/workflows/release.yml. Bắt chước khi khởi tạo gói Python mới cần cấu hình chuẩn và quy trình kiểm gói.

**Tránh/giới hạn:** Repo chỉ push lần cuối 2024-11-06; session tests trong noxfile lấy generated\_files[1] (dựa thứ tự thư mục, giòn) và release.yml dùng actions/checkout@v3, setup-python@v4 (cũ). pyproject dùng `license = { file = ... }` và classifier License (kiểu cũ, so với SPDX string như rich) và link 'Say Thanks' saythanks.io là ví dụ, đừng chép nguyên (chưa xác minh dịch vụ còn sống). Email/tên tác giả là giả.

Điểm: nổi tiếng 2/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `pyproject.toml`, `noxfile.py`, `.github/workflows/release.yml`, `LICENSE.txt`.

Nguồn ghim: [pyproject.toml](<https://github.com/pypa/sampleproject/blob/621e4974ca25ce531773def586ba3ed8e736b3fc/pyproject.toml>), [noxfile.py](<https://github.com/pypa/sampleproject/blob/621e4974ca25ce531773def586ba3ed8e736b3fc/noxfile.py>), [.github/workflows/release.yml](<https://github.com/pypa/sampleproject/blob/621e4974ca25ce531773def586ba3ed8e736b3fc/.github/workflows/release.yml>).

## golang-standards/project-layout: bản đồ thư mục Go (bố cục cộng đồng, không chính thức) (6/10)

**Là khuôn chuẩn cho:** Tài liệu tham khảo cho ý nghĩa từng thư mục cấp cao của ứng dụng Go cỡ lớn (cmd, internal, pkg, api, configs...).

[liên kết](https://github.com/golang-standards/project-layout) · `golang-standards/project-layout` · license: Không phải license chuẩn: LICENSE.md chỉ có dòng 'Hacker license!' (probe: NOASSERTION); không có điều khoản cấp quyền rõ ràng · ★ 56.765 (2026-12-18) · đọc tài liệu tại `a9d6fae7`

**Vì sao hay:**

- README.md tự khẳng định đây KHÔNG phải chuẩn chính thức của đội Go mà là tập mẫu cộng đồng, và trỏ về trang 'Organizing a Go module' của go.dev.
- README.md cảnh báo mẫu này là thừa cho dự án nhỏ: một main.go và go.mod là đủ, 'keep what you need and delete everything else'.
- Mỗi thư mục (cmd, internal, pkg, api, build, configs...) có README.md riêng nêu mục đích và ví dụ dự án thật; cmd/README.md dặn giữ hàm main nhỏ.
- internal/README.md nêu internal được compiler thực thi và đề xuất tách internal/app và internal/pkg.

**Học được:**

- Chỉ thêm thư mục khi cần: bắt đầu từ main.go + go.mod rồi mới tách cmd/ và internal/.
- Dùng internal/ để chặn import ngoài, pkg/ chỉ cho mã sẵn sàng cho người khác dùng.
- Mỗi thư mục có README nêu mục đích để agent biết đặt file ở đâu.

**Cách áp dụng:** Đọc README.md mục Overview và Go Directories, rồi cmd/README.md và internal/README.md. Dùng làm tham chiếu khi quyết định cấu trúc thư mục cho dịch vụ Go lớn dần.

**Tránh/giới hạn:** Không được coi là chuẩn chính thức (README tự nói vậy). LICENSE.md chỉ chứa dòng 'Hacker license!' (không phải license chuẩn, API/probe ghi NOASSERTION) nên quyền chép/sao chép không rõ: chỉ học ý tưởng, không chép nội dung README hay cây thư mục nguyên văn. Cộng đồng Go từng chỉ trích bố cục này là nặng nề cho dự án nhỏ (chưa kiểm ở đây). Đã đọc tài liệu, chưa đọc code vì repo hầu như chỉ có README và .keep.

Điểm: nổi tiếng 3/3 · chất lượng 1/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `cmd/README.md`, `internal/README.md`, `LICENSE.md`.

Nguồn ghim: [README.md](<https://github.com/golang-standards/project-layout/blob/a9d6fae7015527b10550ebb6d6b71a71b1ef5ea7/README.md>), [cmd/README.md](<https://github.com/golang-standards/project-layout/blob/a9d6fae7015527b10550ebb6d6b71a71b1ef5ea7/cmd/README.md>), [internal/README.md](<https://github.com/golang-standards/project-layout/blob/a9d6fae7015527b10550ebb6d6b71a71b1ef5ea7/internal/README.md>), [LICENSE.md](<https://github.com/golang-standards/project-layout/blob/a9d6fae7015527b10550ebb6d6b71a71b1ef5ea7/LICENSE.md>).
