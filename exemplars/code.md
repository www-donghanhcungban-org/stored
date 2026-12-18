<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Mã và kiến trúc dự án (5 mẫu)

Mẫu repo khởi tạo, template và dự án mẫu có cấu trúc, cấu hình, test, CI chuẩn. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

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
