<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: CI/CD, phát hành và hạ tầng (16 mẫu)

Mẫu workflow CI, cấu hình phát hành, hạ tầng như mã và công cụ vận hành mẫu mực. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## github/gitignore: bộ mẫu .gitignore có luật biên tập và kiểm định dạng (10/10)

**Là khuôn chuẩn cho:** Khuôn viết và duy trì file .gitignore theo công nghệ: phạm vi hẹp, tách rule theo hệ điều hành/editor, chú thích lý do, kiểm định dạng bằng CI.

[liên kết](https://github.com/github/gitignore) · `github/gitignore` · license: CC0-1.0 · ★ 176.562 (2026-12-18) · đọc mã tại `2dd7806f`

Hồ sơ đầy đủ trong kho: [gitignore](../13-dev-stack-devops/README.md#chuyen-gitignore).

**Vì sao hay:**

- CONTRIBUTING.md buộc phạm vi hẹp: chỉ sửa một template mỗi PR, rule riêng của macOS chỉ nằm ở Global/macOS.gitignore, cấm rule trùng, mỗi thay đổi phải kèm liên kết tài liệu.
- Python.gitignore để rule ở dạng comment cho thứ có tranh luận (ví dụ `# poetry.lock`) kèm giải thích nên commit hay không, thay vì ép một lựa chọn lên mọi người.
- Global/Agents.gitignore liệt kê file cấu hình agent (AGENTS.md, .codex/) ở dạng comment vì chúng thường được commit; chỉ rule lịch sử/cục bộ như `.aider.chat.history.md` mới bật sẵn.
- Workflow gitignore-formatting.yml chạy dos2unix, trailing-whitespace-fixer, end-of-file-fixer rồi `git diff --exit-code` để thất bại nếu file cần sửa; PR template hỏi trang chủ, lý do, tài liệu.

**Học được:**

- Tách .gitignore theo tầng: ngôn ngữ/framework, OS/editor (Global), cộng đồng (community).
- Rule gây tranh cãi để dạng comment kèm lý do, rule chắc chắn (artifact, cache, secret cục bộ) mới bật.
- Mỗi rule hoặc nhóm có tiêu đề comment nói nó sinh từ công cụ nào.
- Kiểm định dạng file cấu hình bằng CI dựa trên diff, không dựa vào tay người.

**Cách áp dụng:** Đọc CONTRIBUTING.md, Python.gitignore và Global/Agents.gitignore, rồi workflow gitignore-formatting.yml. Dùng khi tạo .gitignore cho repo mới hoặc đặt luật đóng góp cho bộ template.

**Tránh/giới hạn:** Template là điểm khởi đầu, phải rà lại theo stack thật (không ignore lock file nếu dự án cần). Không phải mọi rule ở dạng comment nên bật. Giấy phép CC0 cho phép dùng tự do, nhưng vẫn kiểm từng template mới.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `CONTRIBUTING.md`, `.github/workflows/gitignore-formatting.yml`, `.github/PULL_REQUEST_TEMPLATE.md`, `Python.gitignore`, `Global/Agents.gitignore`, `Global/macOS.gitignore`, `Terraform.gitignore`.

Nguồn ghim: [CONTRIBUTING.md](<https://github.com/github/gitignore/blob/2dd7806f98e9d52e8568c52afe126c0721f38dcf/CONTRIBUTING.md>), [.github/workflows/gitignore-formatting.yml](<https://github.com/github/gitignore/blob/2dd7806f98e9d52e8568c52afe126c0721f38dcf/.github/workflows/gitignore-formatting.yml>), [.github/PULL\_REQUEST\_TEMPLATE.md](<https://github.com/github/gitignore/blob/2dd7806f98e9d52e8568c52afe126c0721f38dcf/.github/PULL_REQUEST_TEMPLATE.md>), [Python.gitignore](<https://github.com/github/gitignore/blob/2dd7806f98e9d52e8568c52afe126c0721f38dcf/Python.gitignore>), [Global/Agents.gitignore](<https://github.com/github/gitignore/blob/2dd7806f98e9d52e8568c52afe126c0721f38dcf/Global/Agents.gitignore>), [Global/macOS.gitignore](<https://github.com/github/gitignore/blob/2dd7806f98e9d52e8568c52afe126c0721f38dcf/Global/macOS.gitignore>), [Terraform.gitignore](<https://github.com/github/gitignore/blob/2dd7806f98e9d52e8568c52afe126c0721f38dcf/Terraform.gitignore>).

## Awesome Compose: khuôn mẫu ứng dụng nhiều dịch vụ bằng Compose (10/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho một sample Compose: thư mục tự chứa có compose.yaml, README mô tả cấu trúc và cách chạy, kèm bí mật qua file và healthcheck.

[liên kết](https://github.com/docker/awesome-compose) · `docker/awesome-compose` · license: CC0-1.0 (LICENSE đọc trực tiếp: Creative Commons Legal Code, CC0 1.0 Universal) · ★ 46.862 (2026-12-18) · đọc mã tại `2fee7d3e`

Hồ sơ đầy đủ trong kho: [docker-awesome-compose](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-docker-awesome-compose).

**Vì sao hay:**

- Repo có 40 thư mục mẫu, 39 file compose.y\*ml được theo dõi; mỗi mẫu là thư mục độc lập (nginx-golang-postgres gồm backend/, db/, proxy/, README.md, compose.yaml).
- nginx-golang-postgres/compose.yaml dùng secrets với POSTGRES\_PASSWORD\_FILE=/run/secrets/db-password, healthcheck pg\_isready (interval 10s, timeout 5s, retries 5) và depends\_on với condition: service\_healthy; bind mount nginx.conf đặt read\_only: true.
- nginx-flask-mongo/compose.yaml có ghi chú vì sao đặt stop\_signal: SIGINT (Flask cần SIGINT để dừng êm) nên cấu hình lạ luôn có lý do cạnh dòng.
- CONTRIBUTING.md quy định quy trình thêm mẫu: mở issue đề xuất trước, mỗi mẫu có README riêng và phải sửa README gốc để liệt kê.

**Học được:**

- Dùng secret qua \*\_FILE thay vì biến môi trường chứa mật khẩu; chờ phụ thuộc bằng healthcheck thay vì chỉ depends\_on.
- Mỗi sample một thư mục, README có cây thư mục và lệnh chạy; mục lục gốc được cập nhật cùng lúc.
- Chú thích lý do cho cấu hình không hiển nhiên (stop\_signal).

**Cách áp dụng:** Đọc nginx-golang-postgres/compose.yaml trước, rồi nginx-flask-mongo/compose.yaml để thấy phiên bản thiếu bí mật/healthcheck và CONTRIBUTING.md. Bắt chước khi viết compose cho môi trường dev hoặc ví dụ onboarding.

**Tránh/giới hạn:** Không nhất quán: chỉ 8 trong 39 file compose có healthcheck; nginx-flask-mongo dùng image: mongo không ghim tag và không có secret; nhiều mẫu dùng tag trôi (postgres:alpine). Là mẫu dev, không phải cấu hình production. Ảnh/biểu tượng (awesome-compose.jpg, \*.svg) không sao chép dù CC0 không bắt buộc ghi nguồn, nhãn hiệu Docker vẫn áp dụng.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `CONTRIBUTING.md`, `nginx-golang-postgres/compose.yaml`, `nginx-flask-mongo/compose.yaml`, `nginx-flask-mongo/README.md`.

Nguồn ghim: [LICENSE](<https://github.com/docker/awesome-compose/blob/2fee7d3e736cd8a6576bdbc8ac8b85508b5f5959/LICENSE>), [CONTRIBUTING.md](<https://github.com/docker/awesome-compose/blob/2fee7d3e736cd8a6576bdbc8ac8b85508b5f5959/CONTRIBUTING.md>), [nginx-golang-postgres/compose.yaml](<https://github.com/docker/awesome-compose/blob/2fee7d3e736cd8a6576bdbc8ac8b85508b5f5959/nginx-golang-postgres/compose.yaml>), [nginx-flask-mongo/compose.yaml](<https://github.com/docker/awesome-compose/blob/2fee7d3e736cd8a6576bdbc8ac8b85508b5f5959/nginx-flask-mongo/compose.yaml>), [nginx-flask-mongo/README.md](<https://github.com/docker/awesome-compose/blob/2fee7d3e736cd8a6576bdbc8ac8b85508b5f5959/nginx-flask-mongo/README.md>).

## microservices-demo: Kustomize base + components và manifest cứng hóa (10/10)

**Là khuôn chuẩn cho:** Khuôn tổ chức manifest Kubernetes: base nhỏ, tính năng tùy chọn tách thành Kustomize Component bật/tắt bằng comment, kèm CI build thử mọi tổ hợp.

[liên kết](https://github.com/GoogleCloudPlatform/microservices-demo) · `GoogleCloudPlatform/microservices-demo` · license: Apache-2.0 · ★ 21.280 (2026-12-18) · đọc mã tại `10186d66`

Hồ sơ đầy đủ trong kho: [googlecloudplatform-microservices-demo](../29-software-architecture-api-contracts/README.md#anhkysuai-2026-11-23-googlecloudplatform-microservices-demo).

**Vì sao hay:**

- kustomize/kustomization.yaml chỉ gồm `resources: base` và danh sách component dạng comment, ghi rõ ba component ảnh phải chạy cuối theo đúng thứ tự.
- Mỗi component (memorystore, network-policies, service-mesh-istio, ...) có kustomization riêng loại Component; memorystore dùng patch thay REDIS\_ADDR và `$patch: delete` xóa redis-cart thay vì sửa base.
- network-policies bật deny-all (podSelector rỗng, cả Ingress và Egress) rồi mở lẻ từng dịch vụ bằng file riêng, tổng 13 tài nguyên.
- kustomize/tests chứa ba tổ hợp (memorystore, istio, spanner kèm toàn bộ component) và workflow kustomize-build-ci.yaml chạy `kustomize build` cho từng thư mục khi file thay đổi.
- cartservice.yaml cứng hóa: `runAsNonRoot`, drop ALL capabilities, `readOnlyRootFilesystem: true`, `allowPrivilegeEscalation: false`, có requests/limits.

**Học được:**

- Giữ base tối giản, mỗi tùy chọn là một Component độc lập có README.
- Kiểm CI bằng cách build thử các tổ hợp component, kích hoạt theo `paths:` chỉ khi thư mục kustomize đổi.
- Cách mặc định an toàn: deny-all rồi allow từng đường đi, container không root, rootfs chỉ đọc.
- Component sửa tag/registry ảnh đặt cuối để kết quả không phụ thuộc thứ tự khác.

**Cách áp dụng:** Đọc kustomize/kustomization.yaml, một component (memorystore) và kustomize-build-ci.yaml, rồi cartservice.yaml. Dùng khi dựng bộ manifest nhiều biến thể môi trường mà không muốn nhân đôi YAML.

**Tránh/giới hạn:** Là demo: ảnh trỏ registry của Google, tên dự án CI và branding (Cymbal) không được sao chép. Tag action trong CI chưa ghim SHA. File README/branding thuộc thương hiệu riêng.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `kustomize/kustomization.yaml`, `kustomize/components/network-policies/kustomization.yaml`, `kustomize/components/network-policies/network-policy-deny-all.yaml`, `kustomize/components/memorystore/kustomization.yaml`, `kustomize/components/container-images-tag/kustomization.yaml`, `kustomize/tests/README.md`, `.github/workflows/kustomize-build-ci.yaml`, `kubernetes-manifests/cartservice.yaml`.

Nguồn ghim: [kustomize/kustomization.yaml](<https://github.com/GoogleCloudPlatform/microservices-demo/blob/10186d6661521cf38c5e542a7868623d4f4c4c29/kustomize/kustomization.yaml>), [kustomize/components/network-policies/kustomization.yaml](<https://github.com/GoogleCloudPlatform/microservices-demo/blob/10186d6661521cf38c5e542a7868623d4f4c4c29/kustomize/components/network-policies/kustomization.yaml>), [kustomize/components/network-policies/network-policy-deny-all.yaml](<https://github.com/GoogleCloudPlatform/microservices-demo/blob/10186d6661521cf38c5e542a7868623d4f4c4c29/kustomize/components/network-policies/network-policy-deny-all.yaml>), [kustomize/components/memorystore/kustomization.yaml](<https://github.com/GoogleCloudPlatform/microservices-demo/blob/10186d6661521cf38c5e542a7868623d4f4c4c29/kustomize/components/memorystore/kustomization.yaml>), [kustomize/components/container-images-tag/kustomization.yaml](<https://github.com/GoogleCloudPlatform/microservices-demo/blob/10186d6661521cf38c5e542a7868623d4f4c4c29/kustomize/components/container-images-tag/kustomization.yaml>), [kustomize/tests/README.md](<https://github.com/GoogleCloudPlatform/microservices-demo/blob/10186d6661521cf38c5e542a7868623d4f4c4c29/kustomize/tests/README.md>), [.github/workflows/kustomize-build-ci.yaml](<https://github.com/GoogleCloudPlatform/microservices-demo/blob/10186d6661521cf38c5e542a7868623d4f4c4c29/.github/workflows/kustomize-build-ci.yaml>), [kubernetes-manifests/cartservice.yaml](<https://github.com/GoogleCloudPlatform/microservices-demo/blob/10186d6661521cf38c5e542a7868623d4f4c4c29/kubernetes-manifests/cartservice.yaml>).

## actions/checkout: CI chống lệch dist và kiểm e2e bằng script verify (10/10)

**Là khuôn chuẩn cho:** Khuôn CI cho một GitHub Action viết bằng TypeScript: bắt bản build lệch mã nguồn, sinh tài liệu từ action.yml, kiểm e2e bằng chính action trên ba hệ điều hành.

[liên kết](https://github.com/actions/checkout) · `actions/checkout` · license: MIT · ★ 9.075 (2026-12-18) · đọc mã tại `f548e57e`

**Vì sao hay:**

- check-dist.yml cài, build rồi `git diff --ignore-space-at-eol dist/` và thoát lỗi nếu khác, kèm giải thích ở đầu file vì sao dist/index.js phải khớp.
- test.yml chạy job build (npm ci, build, format-check, lint, test) rồi `__test__/verify-no-unstaged-changes.sh`; script này in git status/diff và gợi ý lệnh sửa cục bộ.
- Job test dùng ma trận ubuntu/macos/windows, gọi `uses: ./` với nhánh dữ liệu test-data/... rồi chạy từng script verify-\*.sh khẳng định trạng thái .git, sparse-checkout, submodule.
- generate-docs.ts viết lại mục usage trong README giữa hai mốc `<!-- start usage -->` và `<!-- end usage -->` từ action.yml, nên tài liệu không lệch khai báo input.
- unsafe-pr-checkout-helper.ts chặn checkout PR không tin cậy khi sự kiện là pull\_request\_target hoặc workflow\_run, trừ khi người dùng bật cờ cho phép rõ ràng.

**Học được:**

- Mọi file sinh ra (dist, tài liệu) có bước CI dựng lại rồi so diff.
- Test e2e của action: dùng chính action với dữ liệu cố định rồi verify bằng script shell nhỏ, mỗi script một khẳng định.
- Thông báo lỗi nêu lệnh sửa cục bộ chính xác.
- Mặc định an toàn với sự kiện nguy hiểm, mở cổng bằng cờ đặt tên rõ ràng.

**Cách áp dụng:** Đọc check-dist.yml, test.yml, \_\_test\_\_/verify-no-unstaged-changes.sh, rồi generate-docs.ts. Áp dụng cho action/CLI có artifact build commit vào repo hoặc tài liệu sinh từ metadata.

**Tránh/giới hạn:** Workflow dùng tag (@v7, @v6) chưa ghim SHA; dependabot gom minor/patch, duyệt tay major. Phần dữ liệu test nằm ở các nhánh test-data riêng nên không tái dùng được nguyên xi. Chưa chạy thử.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `.github/workflows/check-dist.yml`, `.github/workflows/test.yml`, `__test__/verify-no-unstaged-changes.sh`, `__test__/verify-basic.sh`, `src/misc/generate-docs.ts`, `.github/dependabot.yml`, `src/unsafe-pr-checkout-helper.ts`.

Nguồn ghim: [.github/workflows/check-dist.yml](<https://github.com/actions/checkout/blob/f548e57e544e1ff5a4c46bf1e1b8685f8e4a348a/.github/workflows/check-dist.yml>), [.github/workflows/test.yml](<https://github.com/actions/checkout/blob/f548e57e544e1ff5a4c46bf1e1b8685f8e4a348a/.github/workflows/test.yml>), [\_\_test\_\_/verify-no-unstaged-changes.sh](<https://github.com/actions/checkout/blob/f548e57e544e1ff5a4c46bf1e1b8685f8e4a348a/__test__/verify-no-unstaged-changes.sh>), [\_\_test\_\_/verify-basic.sh](<https://github.com/actions/checkout/blob/f548e57e544e1ff5a4c46bf1e1b8685f8e4a348a/__test__/verify-basic.sh>), [src/misc/generate-docs.ts](<https://github.com/actions/checkout/blob/f548e57e544e1ff5a4c46bf1e1b8685f8e4a348a/src/misc/generate-docs.ts>), [.github/dependabot.yml](<https://github.com/actions/checkout/blob/f548e57e544e1ff5a4c46bf1e1b8685f8e4a348a/.github/dependabot.yml>), [src/unsafe-pr-checkout-helper.ts](<https://github.com/actions/checkout/blob/f548e57e544e1ff5a4c46bf1e1b8685f8e4a348a/src/unsafe-pr-checkout-helper.ts>).

## cert-manager: Makefile module dùng chung, verify/generate và Renovate cho biến (9/10)

**Là khuôn chuẩn cho:** Khuôn dùng Makefile như giao diện chuẩn của dự án lớn: module chung ghim hash bằng klone, nhóm target verify/generate, Renovate cập nhật biến phiên bản trong .mk.

[liên kết](https://github.com/cert-manager/cert-manager) · `cert-manager/cert-manager` · license: Apache-2.0 · ★ 14.215 (2026-12-18) · đọc mã tại `7b260711`

**Vì sao hay:**

- klone.yaml liệt kê các module Makefile chung của tổ chức, mỗi module ghim `repo_hash` 19330d8...; Makefile gốc nạp theo thứ tự 00\_mod.mk, 01\_mod.mk, 02\_mod.mk của repo rồi của module (`-include make/_shared/*/00_mod.mk`).
- make/ci.mk đăng ký kiểm tra vào danh sách chung bằng `shared_verify_targets += verify-errexit` (và các target generate), nên một lệnh verify chạy cả bộ.
- make/02\_mod.mk đặt chú thích `# renovate: datasource=go packageName=sigs.k8s.io/gateway-api` ngay trên biến phiên bản; renovate.json5 có customManagers regex đọc cú pháp này, và base\_images.mk ghim ảnh distroless theo `@sha256:` từng kiến trúc.
- hack/verify-errexit.sh tự kiểm mọi script shell phải bật errexit, như một hàng rào lặp lại.

**Học được:**

- Dùng Make làm điểm vào duy nhất, chia thành các file .mk theo chủ đề.
- Ghim module chung theo hash và có lệnh nâng cấp rõ ràng.
- Gắn chú thích `renovate:` vào biến phiên bản để bot nâng được cả trong Makefile.
- Biến mỗi quy ước lặp lại thành script verify và đăng ký vào nhóm verify chung.

**Cách áp dụng:** Đọc klone.yaml, Makefile (phần include), make/ci.mk, make/02\_mod.mk và renovate.json5. Dùng cho dự án Go/đa dịch vụ muốn gom lệnh chuẩn và tự động hóa cập nhật phụ thuộc.

**Tránh/giới hạn:** Phụ thuộc kho makefile-modules riêng của cert-manager và hệ công cụ bin\_dir tự lập; đây là hạ tầng nặng, không nên sao chép cho dự án nhỏ. Chưa chạy `make`. Logo và nhãn hiệu cert-manager không được sao chép.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `klone.yaml`, `Makefile`, `make/ci.mk`, `make/02_mod.mk`, `make/base_images.mk`, `.github/renovate.json5`, `hack/verify-errexit.sh`.

Nguồn ghim: [klone.yaml](<https://github.com/cert-manager/cert-manager/blob/7b2607114d947aee4a26d96e726a6728401522bc/klone.yaml>), [Makefile](<https://github.com/cert-manager/cert-manager/blob/7b2607114d947aee4a26d96e726a6728401522bc/Makefile>), [make/ci.mk](<https://github.com/cert-manager/cert-manager/blob/7b2607114d947aee4a26d96e726a6728401522bc/make/ci.mk>), [make/02\_mod.mk](<https://github.com/cert-manager/cert-manager/blob/7b2607114d947aee4a26d96e726a6728401522bc/make/02_mod.mk>), [make/base\_images.mk](<https://github.com/cert-manager/cert-manager/blob/7b2607114d947aee4a26d96e726a6728401522bc/make/base_images.mk>), [.github/renovate.json5](<https://github.com/cert-manager/cert-manager/blob/7b2607114d947aee4a26d96e726a6728401522bc/.github/renovate.json5>), [hack/verify-errexit.sh](<https://github.com/cert-manager/cert-manager/blob/7b2607114d947aee4a26d96e726a6728401522bc/hack/verify-errexit.sh>).

## Changesets: tệp thay đổi theo PR và workflow phát hành bảo mật (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho versioning monorepo bằng tệp changeset do tác giả PR viết, cộng workflow chọn chế độ version/publish với quyền tối thiểu.

[liên kết](https://github.com/changesets/changesets) · `changesets/changesets` · license: MIT (LICENSE đọc trực tiếp) · ★ 12.624 (2026-12-18) · đọc mã tại `1cba7cac`

Hồ sơ đầy đủ trong kho: [changesets](../32-platform-delivery-engineering/README.md#n2-changesets).

**Vì sao hay:**

- docs/guide/writing-changesets.md hướng dẫn mỗi changeset trả lời WHAT, WHY, HOW (migrate), kèm ví dụ frontmatter patch/major; .changeset/dotdot-package-paths.md là một mẫu thật chỉ một câu cho gói @changesets/git.
- docs/guide/technical-decisions.md ghi quyết định thiết kế (cách gộp changeset, cách nâng phụ thuộc, khác biệt với công cụ dựa trên commit).
- docs/guide/\_snippets/automating-trusted-publishing.yaml: permissions: {} ở đầu, mỗi job khai quyền riêng, persist-credentials: false, package-manager-cache: false để tránh nhiễm cache, publish dùng id-token: write (trusted publishing).
- .github/workflows/publish.yml của repo tách job select-mode, version, pack, publish, đặt timeout-minutes: 20 và dùng GitHub App token cho bước tạo PR; .github/workflows/actions.lock do gh actions-lock sinh ra.

**Học được:**

- Người viết PR ghi thay đổi dưới dạng file nhỏ có loại bump, gộp lại khi phát hành, thay vì suy từ message commit.
- Tách pipeline phát hành thành các job với quyền riêng; chỉ job publish mới có id-token và quyền ghi release.
- Bật trusted publishing (OIDC) thay vì token npm lâu dài.
- Tắt cache ở job phát hành để chống cache poisoning.

**Cách áp dụng:** Đọc docs/guide/\_snippets/automating-trusted-publishing.yaml, rồi docs/guide/writing-changesets.md và .github/workflows/publish.yml. Bắt chước khi cần quy trình phát hành monorepo npm có kiểm soát quyền.

**Tránh/giới hạn:** Gắn với hệ sinh thái npm/pnpm và gói changesets/action. publish.yml dùng cú pháp '$/...' cho action cục bộ (của gh actions-lock) không có ở mọi runner; dùng snippet trong docs thay vì file của repo. Chưa chạy workflow. Logo/ảnh trong assets/ không sao chép.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `docs/guide/writing-changesets.md`, `docs/guide/technical-decisions.md`, `docs/guide/_snippets/automating-trusted-publishing.yaml`, `.github/workflows/publish.yml`, `.changeset/config.json`, `.changeset/dotdot-package-paths.md`, `.github/workflows/actions.lock`.

Nguồn ghim: [LICENSE](<https://github.com/changesets/changesets/blob/1cba7cacb18f766654a8e1a77b6f31f35763c95b/LICENSE>), [docs/guide/writing-changesets.md](<https://github.com/changesets/changesets/blob/1cba7cacb18f766654a8e1a77b6f31f35763c95b/docs/guide/writing-changesets.md>), [docs/guide/technical-decisions.md](<https://github.com/changesets/changesets/blob/1cba7cacb18f766654a8e1a77b6f31f35763c95b/docs/guide/technical-decisions.md>), [docs/guide/\_snippets/automating-trusted-publishing.yaml](<https://github.com/changesets/changesets/blob/1cba7cacb18f766654a8e1a77b6f31f35763c95b/docs/guide/_snippets/automating-trusted-publishing.yaml>), [.github/workflows/publish.yml](<https://github.com/changesets/changesets/blob/1cba7cacb18f766654a8e1a77b6f31f35763c95b/.github/workflows/publish.yml>), [.changeset/config.json](<https://github.com/changesets/changesets/blob/1cba7cacb18f766654a8e1a77b6f31f35763c95b/.changeset/config.json>), [.changeset/dotdot-package-paths.md](<https://github.com/changesets/changesets/blob/1cba7cacb18f766654a8e1a77b6f31f35763c95b/.changeset/dotdot-package-paths.md>), [.github/workflows/actions.lock](<https://github.com/changesets/changesets/blob/1cba7cacb18f766654a8e1a77b6f31f35763c95b/.github/workflows/actions.lock>).

## GitHub starter-workflows: mẫu workflow CI kèm siêu dữ liệu và validator (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho một thư viện workflow GitHub Actions theo ngôn ngữ: mỗi mẫu là một cặp file YAML và JSON mô tả, có validator chạy trong CI.

[liên kết](https://github.com/actions/starter-workflows/tree/e3c451d60f119b71caebf13c98ac45da6e15b4b7/ci) · `actions/starter-workflows` · license: MIT (LICENSE đọc trực tiếp: 'MIT License' Copyright 2020 GitHub, câu cuối loại trừ nhãn hiệu; API ghi NOASSERTION) · ★ 12.368 (2026-12-18) · đọc mã tại `e3c451d6`

**Vì sao hay:**

- ci/ có 53 file .yml và 53 file properties/\*.properties.json tương ứng: mỗi workflow luôn đi kèm name, description, iconName, categories (ci/properties/node.js.properties.json).
- script/validate-data/index.ts kiểm schema JSON (name không rỗng, iconName bắt buộc), parse YAML và báo lỗi khi trùng tên mẫu ('already exists'); .github/workflows/validate-data.yaml chạy nó với permissions contents: read.
- ci/node.js.yml gọn: ma trận Node 18.x/20.x/22.x, cache npm, chuỗi npm ci rồi build --if-present rồi test, nhánh đích dùng biến $default-branch để mẫu tái dùng được.
- ci/docker-publish.yml ghim action bằng SHA 40 ký tự kèm chú thích phiên bản và khai báo permissions tối thiểu theo job.

**Học được:**

- Mỗi mẫu CI = file workflow + file mô tả cùng tên, và một script kiểm tính đầy đủ chạy ở CI.
- Dùng placeholder cho nhánh mặc định thay vì viết cứng main/master.
- Khai báo permissions ở cấp job; mẫu liên quan phát hành ghim action theo SHA.
- Chạy bước build với --if-present để mẫu không vỡ khi dự án thiếu script.

**Cách áp dụng:** Đọc ci/node.js.yml, ci/properties/node.js.properties.json rồi script/validate-data/index.ts. Bắt chước khi tạo thư viện template CI nội bộ hoặc bộ workflow chuẩn cho nhiều repo; ghim SHA theo ci/docker-publish.yml.

**Tránh/giới hạn:** Mức ghim không đồng nhất: ci/node.js.yml dùng thẻ @v4, chỉ docker-publish.yml ghim SHA; ma trận Node 18.x đã cũ so với ngày hôm nay, phải cập nhật phiên bản trước khi dùng. LICENSE là MIT kèm câu loại trừ quyền dùng tên, logo, nhãn hiệu của contributors; icons/ là tài nguyên thương hiệu, không sao chép. Chưa chạy validator.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `LICENSE`, `ci/node.js.yml`, `ci/properties/node.js.properties.json`, `ci/docker-publish.yml`, `script/validate-data/index.ts`, `.github/workflows/validate-data.yaml`.

Nguồn ghim: [LICENSE](<https://github.com/actions/starter-workflows/blob/e3c451d60f119b71caebf13c98ac45da6e15b4b7/LICENSE>), [ci/node.js.yml](<https://github.com/actions/starter-workflows/blob/e3c451d60f119b71caebf13c98ac45da6e15b4b7/ci/node.js.yml>), [ci/properties/node.js.properties.json](<https://github.com/actions/starter-workflows/blob/e3c451d60f119b71caebf13c98ac45da6e15b4b7/ci/properties/node.js.properties.json>), [ci/docker-publish.yml](<https://github.com/actions/starter-workflows/blob/e3c451d60f119b71caebf13c98ac45da6e15b4b7/ci/docker-publish.yml>), [script/validate-data/index.ts](<https://github.com/actions/starter-workflows/blob/e3c451d60f119b71caebf13c98ac45da6e15b4b7/script/validate-data/index.ts>), [.github/workflows/validate-data.yaml](<https://github.com/actions/starter-workflows/blob/e3c451d60f119b71caebf13c98ac45da6e15b4b7/.github/workflows/validate-data.yaml>).

## fluxcd/flux2: workflow phát hành có SLSA, cosign và quyền theo job (9/10)

**Là khuôn chuẩn cho:** Khuôn pipeline phát hành CLI + image + manifest OCI: quyền tối thiểu theo job, ký keyless, provenance SLSA tách job riêng, ma trận phiên bản Kubernetes khi kiểm tra.

[liên kết](https://github.com/fluxcd/flux2) · `fluxcd/flux2` · license: Apache-2.0 · ★ 8.814 (2026-12-18) · đọc mã tại `6aedc27d`

**Vì sao hay:**

- release.yaml đặt `permissions: contents: read` ở gốc; chỉ job phát hành mới nâng `contents: write`, `id-token: write # needed for keyless signing`, `packages: write`, mỗi quyền có chú thích lý do.
- Mọi action ghim SHA kèm phiên bản (checkout, setup-go, goreleaser-action, cosign-installer...); job phát hành xuất `hashes`, `image_url`, `image_digest` làm output cho job sau.
- Provenance tách thành ba job gọi `generator_generic_slsa3.yml` và `generator_container_slsa3.yml` của slsa-framework (ghim v2.1.0), mỗi job chỉ có quyền `actions: read`, `id-token: write` và quyền tải lên cần thiết.
- conformance.yaml chạy e2e trên ma trận `KUBERNETES_VERSION: [1.35.2, 1.36.1, 1.37.0]` kèm chú thích đồng bộ với endoflife.date; dependabot gom mọi cập nhật actions thành một PR hằng tháng.

**Học được:**

- Tách job build/ký khỏi job provenance, truyền hash và digest bằng outputs.
- Chú thích lý do ngay cạnh mỗi quyền được nâng.
- Đẩy artifact (manifest) lên OCI rồi ký bằng cosign sau khi đẩy.
- Ma trận kiểm thử theo các phiên bản nền còn được hỗ trợ, có nguồn tham chiếu.

**Cách áp dụng:** Đọc release.yaml từ đầu đến hết, sau đó conformance.yaml và dependabot.yml. Dùng khi thiết kế pipeline phát hành có chữ ký và chứng nhận nguồn gốc.

**Tránh/giới hạn:** Dùng runner lớn riêng (nhóm Default Larger Runners), tài khoản bot và secret của dự án: không bắt chước. Một số action ghim `# main` thay vì tag, không phải điểm nên theo. Chưa chạy thử.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `.github/workflows/release.yaml`, `.github/workflows/conformance.yaml`, `.github/workflows/scan.yaml`, `.github/dependabot.yml`.

Nguồn ghim: [.github/workflows/release.yaml](<https://github.com/fluxcd/flux2/blob/6aedc27d4ce7a3966234b8b9be194245ce41103f/.github/workflows/release.yaml>), [.github/workflows/conformance.yaml](<https://github.com/fluxcd/flux2/blob/6aedc27d4ce7a3966234b8b9be194245ce41103f/.github/workflows/conformance.yaml>), [.github/workflows/scan.yaml](<https://github.com/fluxcd/flux2/blob/6aedc27d4ce7a3966234b8b9be194245ce41103f/.github/workflows/scan.yaml>), [.github/dependabot.yml](<https://github.com/fluxcd/flux2/blob/6aedc27d4ce7a3966234b8b9be194245ce41103f/.github/dependabot.yml>).

## release-please: cấu hình manifest cho phát hành bằng Release PR (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn để tự động hóa phát hành từ Conventional Commits bằng hai file cấu hình trong repo (config và manifest), kể cả monorepo.

[liên kết](https://github.com/googleapis/release-please/blob/5a80913c74c1eba59edc23631dbd0b77fec09f46/docs/manifest-releaser.md) · `googleapis/release-please` · license: Apache-2.0 (LICENSE đọc trực tiếp) · ★ 7.896 (2026-12-18) · đọc mã tại `5a80913c`

Hồ sơ đầy đủ trong kho: [release-please](../13-dev-stack-devops/README.md#ch-release-please).

**Vì sao hay:**

- docs/manifest-releaser.md (687 dòng) giải thích cặp release-please-config.json và .release-please-manifest.json, tối thiểu chỉ cần một khóa packages; có bootstrap thủ công lẫn bằng CLI.
- Tài liệu cấu hình nêu rõ các khóa cứu hộ: bootstrap-sha (giới hạn lịch sử lần đầu) và last-release-sha (không bao giờ bị bỏ qua, dùng khi lỡ merge Release PR sai).
- schemas/config.json là JSON schema đầy đủ (separate-pull-requests, extra-files, changelog-sections...) và release-please-config.json của chính repo tham chiếu schema đó với release-type node.
- src/strategies/ có 31 file strategy theo loại repo; simple.ts chỉ cập nhật CHANGELOG và version.txt, cho thấy strategy mỏng, tách riêng updater.

**Học được:**

- Giữ cấu hình phát hành là dữ liệu trong repo, có schema, thay vì lệnh rải rác trong CI.
- Release PR gộp nhiều gói; người duyệt merge PR để phát hành (quyết định của con người nằm ở PR).
- Dùng extra-files và chú thích x-release-please-version để cập nhật số phiên bản trong file tùy ý.
- Chuẩn bị đường cứu hộ khi release sai (last-release-sha).

**Cách áp dụng:** Đọc docs/manifest-releaser.md phần Configfile, schemas/config.json, rồi release-please-config.json của repo. Bắt chước khi dựng phát hành tự động theo Conventional Commits cho một hoặc nhiều gói.

**Tránh/giới hạn:** Chỉ đọc cấu hình, tài liệu và một strategy, chưa chạy bot. Cần commit theo Conventional Commits mới sinh đúng phiên bản. Số phiên bản trong .release-please-manifest.json thay đổi từng lần phát hành, không sao chép.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `docs/manifest-releaser.md`, `docs/customizing.md`, `schemas/config.json`, `release-please-config.json`, `src/strategies/simple.ts`.

Nguồn ghim: [LICENSE](<https://github.com/googleapis/release-please/blob/5a80913c74c1eba59edc23631dbd0b77fec09f46/LICENSE>), [docs/manifest-releaser.md](<https://github.com/googleapis/release-please/blob/5a80913c74c1eba59edc23631dbd0b77fec09f46/docs/manifest-releaser.md>), [docs/customizing.md](<https://github.com/googleapis/release-please/blob/5a80913c74c1eba59edc23631dbd0b77fec09f46/docs/customizing.md>), [schemas/config.json](<https://github.com/googleapis/release-please/blob/5a80913c74c1eba59edc23631dbd0b77fec09f46/schemas/config.json>), [release-please-config.json](<https://github.com/googleapis/release-please/blob/5a80913c74c1eba59edc23631dbd0b77fec09f46/release-please-config.json>), [src/strategies/simple.ts](<https://github.com/googleapis/release-please/blob/5a80913c74c1eba59edc23631dbd0b77fec09f46/src/strategies/simple.ts>).

## pre-commit-hooks: kho hook mẫu kèm test và tự dùng chính nó (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho một kho hook pre-commit: manifest .pre-commit-hooks.yaml, mỗi hook một module và một file test, và test đồng bộ README với manifest.

[liên kết](https://github.com/pre-commit/pre-commit-hooks) · `pre-commit/pre-commit-hooks` · license: MIT (LICENSE đọc trực tiếp) · ★ 6.766 (2026-12-18) · đọc mã tại `cc3b3aa7`

**Vì sao hay:**

- .pre-commit-hooks.yaml (213 dòng) khai báo 34 hook; mỗi hook có id, name, description, entry, language, types; hook đã gỡ vẫn giữ lại với entry pre-commit-hooks-removed để báo lỗi rõ.
- Hook cần chạy cho cả push và thủ công ghi stages kèm minimum\_pre\_commit\_version: 3.2.0; no-commit-to-branch dùng pass\_filenames: false và always\_run: true.
- tests/ có 34 file \*\_test.py; tests/readme\_test.py duyệt manifest và khẳng định README nhắc tới từng id; tests/check\_json\_test.py dùng parametrize với cặp (tên file, mã trả về) và file mẫu trong testing/.
- tox.ini chạy coverage run -m pytest cùng môi trường pre-commit run --all-files; .pre-commit-config.yaml của repo tự dùng hook của mình (rev v6.0.0) cùng mypy, flake8, autopep8.

**Học được:**

- Mỗi hook = một module nhỏ trả mã thoát 0/1, được test bằng dữ liệu mẫu tĩnh.
- Có test tự động giữ tài liệu khớp manifest (README liệt kê đủ hook).
- Khai báo phiên bản pre-commit tối thiểu cho tính năng mới.
- Chạy chính pre-commit trên repo trong tox/CI (dogfooding).

**Cách áp dụng:** Đọc .pre-commit-hooks.yaml, tests/readme\_test.py, tests/check\_json\_test.py và tox.ini. Bắt chước khi viết bộ hook nội bộ cho tổ chức hoặc kiểm tra tài liệu-khớp-cấu hình.

**Tránh/giới hạn:** Chỉ đọc manifest, test và config, chưa chạy tox hay hook. Hook đã deprecated/removed được giữ để báo lỗi nên không phải mọi id đều nên dùng. CI repo gọi workflow tái dùng ngoài (asottile/workflows@v1.11.1) theo thẻ, không ghim SHA.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `.pre-commit-hooks.yaml`, `.pre-commit-config.yaml`, `tox.ini`, `tests/readme_test.py`, `tests/check_json_test.py`, `.github/workflows/main.yml`.

Nguồn ghim: [LICENSE](<https://github.com/pre-commit/pre-commit-hooks/blob/cc3b3aa750dede728c7b218135ccb7d4fe36a59f/LICENSE>), [.pre-commit-hooks.yaml](<https://github.com/pre-commit/pre-commit-hooks/blob/cc3b3aa750dede728c7b218135ccb7d4fe36a59f/.pre-commit-hooks.yaml>), [.pre-commit-config.yaml](<https://github.com/pre-commit/pre-commit-hooks/blob/cc3b3aa750dede728c7b218135ccb7d4fe36a59f/.pre-commit-config.yaml>), [tox.ini](<https://github.com/pre-commit/pre-commit-hooks/blob/cc3b3aa750dede728c7b218135ccb7d4fe36a59f/tox.ini>), [tests/readme\_test.py](<https://github.com/pre-commit/pre-commit-hooks/blob/cc3b3aa750dede728c7b218135ccb7d4fe36a59f/tests/readme_test.py>), [tests/check\_json\_test.py](<https://github.com/pre-commit/pre-commit-hooks/blob/cc3b3aa750dede728c7b218135ccb7d4fe36a59f/tests/check_json_test.py>), [.github/workflows/main.yml](<https://github.com/pre-commit/pre-commit-hooks/blob/cc3b3aa750dede728c7b218135ccb7d4fe36a59f/.github/workflows/main.yml>).

## Cosign: workflow quyền tối thiểu, ghim SHA, kiểm lệch tài liệu sinh (9/10)

**Là khuôn chuẩn cho:** Khuôn CI cho công cụ bảo mật chuỗi cung ứng: permissions rỗng mặc định, action ghim SHA, kiểm tài liệu sinh tự động không lệch.

[liên kết](https://github.com/sigstore/cosign/tree/c7ceaa8c6b6783b1cecb9e2193fd3fb7dce3c775/.github/workflows) · `sigstore/cosign` · license: Apache-2.0 (LICENSE đã đọc) · ★ 6.544 (2026-12-18) · đọc mã tại `c7ceaa8c`

Hồ sơ đầy đủ trong kho: [cosign](../12-ai-security-guardrails/README.md#ch-cosign).

**Vì sao hay:**

- Trong .github/workflows (19 tệp), 12 tệp khai `permissions: {}` ở mức workflow rồi cấp `contents: read` theo job (xem verify-docgen.yaml, donotsubmit.yaml).
- Đếm được 74 dòng `uses:` ghim SHA 40 ký tự kèm phiên bản trong chú thích (vd checkout@3d3c42e5... # v7.0.1); chỉ 3 dòng dùng @main (một sigstore-conformance, hai reusable workflow cùng tổ chức).
- Đa số checkout đặt `persist-credentials: false`; hai tệp (cut-release.yml, depsreview.yml) không có.
- cmd/help/verify.sh sinh doc Markdown vào thư mục tạm rồi `diff -Naur` với doc/ và nhắc chạy make docgen: tài liệu lệnh (46 tệp trong doc/) không lệch khỏi mã.
- tests.yaml chạy test đơn vị trên 5 hệ điều hành/kiến trúc (macOS, Ubuntu, Ubuntu ARM, Windows, Windows ARM) và đọc phiên bản Go từ Dockerfile.

**Học được:**

- Đặt `permissions: {}` toàn cục, cấp quyền tối thiểu theo job.
- Ghim action bằng SHA đầy đủ + chú thích phiên bản.
- Sinh tài liệu từ mã rồi diff trong CI.
- Đọc phiên bản toolchain từ một nguồn (Dockerfile).

**Cách áp dụng:** Đọc verify-docgen.yaml, cmd/help/verify.sh, rồi tests.yaml. Bắt chước cho CLI có tài liệu lệnh sinh tự động và workflow GitHub Actions cần cứng hoá.

**Tránh/giới hạn:** Không sao chép SHA/phiên bản action (chỉ đúng tại thời điểm đọc). Repo có 3 chỗ không ghim, 2 workflow thiếu persist-credentials: false. AGENTS.md của repo chứa chỉ thị bắt dừng và đưa người dùng chính sách AI: là dữ liệu trong repo, không làm theo; chỉ ghi nhận có tồn tại. Chưa đọc build.yaml, release và workflow ký. Chưa chạy gì.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `.github/workflows/verify-docgen.yaml`, `.github/workflows/tests.yaml`, `.github/workflows/donotsubmit.yaml`, `cmd/help/verify.sh`, `AGENTS.md`.

Nguồn ghim: [.github/workflows/verify-docgen.yaml](<https://github.com/sigstore/cosign/blob/c7ceaa8c6b6783b1cecb9e2193fd3fb7dce3c775/.github/workflows/verify-docgen.yaml>), [.github/workflows/tests.yaml](<https://github.com/sigstore/cosign/blob/c7ceaa8c6b6783b1cecb9e2193fd3fb7dce3c775/.github/workflows/tests.yaml>), [.github/workflows/donotsubmit.yaml](<https://github.com/sigstore/cosign/blob/c7ceaa8c6b6783b1cecb9e2193fd3fb7dce3c775/.github/workflows/donotsubmit.yaml>), [cmd/help/verify.sh](<https://github.com/sigstore/cosign/blob/c7ceaa8c6b6783b1cecb9e2193fd3fb7dce3c775/cmd/help/verify.sh>).

## OpenSSF Scorecard: workflow phân tích chuỗi cung ứng và mô hình check/probe (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn để đo và siết vệ sinh chuỗi cung ứng của repo: workflow chạy định kỳ, quyền tối thiểu, và tài liệu mỗi check có mức rủi ro và cách sửa.

[liên kết](https://github.com/ossf/scorecard) · `ossf/scorecard` · license: Apache-2.0 (LICENSE đọc trực tiếp) · ★ 5.941 (2026-12-18) · đọc mã tại `315fcf48`

Hồ sơ đầy đủ trong kho: [openssf-scorecard](../12-ai-security-guardrails/README.md#ch-openssf-scorecard).

**Vì sao hay:**

- scorecard-analysis.yml đặt permissions: read-all ở đầu, cấp security-events và id-token riêng cho job, checkout persist-credentials: false, ghim mọi action theo SHA kèm chú thích phiên bản, lịch cron '30 1 \* \* 6'.
- ARCHITECTURE.md (93 dòng) mô tả chuỗi quét: check thu dữ liệu thô, probe đổi thành finding có/không kèm vị trí và cách sửa, điểm 0-10 hoặc -1 khi không kết luận; công cụ chỉ đọc file, không build hay chạy mã của repo bị quét.
- docs/checks.md ghi mỗi check kèm mức rủi ro và bước khắc phục; mục Token-Permissions nêu rõ điểm tối đa khi quyền read-only ở cấp trên cùng và quyền ghi khai báo theo job; Dangerous-Workflow nêu mẫu pull\_request\_target kèm checkout PR.
- probes/ có 52 thư mục probe, mỗi thư mục tách khai báo (def.yml), cài đặt (impl.go) và test (impl\_test.go), ví dụ probes/pinsDependencies.

**Học được:**

- Đặt permissions tối thiểu ở cấp workflow, nâng quyền theo job; không lưu credential checkout.
- Tách thu thập dữ liệu thô khỏi phán định (finding) khỏi chấm điểm, và có giá trị 'không kết luận' riêng.
- Mỗi quy tắc bảo mật phải có mô tả rủi ro, tiêu chí điểm và bước sửa viết thành tài liệu cạnh mã.
- Dùng chính công cụ đánh giá lên repo của mình theo lịch.

**Cách áp dụng:** Đọc .github/workflows/scorecard-analysis.yml, rồi ARCHITECTURE.md và các mục Token-Permissions, Dangerous-Workflow trong docs/checks.md. Bắt chước khi dựng checklist siết CI/CD hoặc khi thiết kế bộ quy tắc kiểm có điểm số.

**Tránh/giới hạn:** publish\_results: true trong workflow gửi kết quả ra dịch vụ công khai của dự án; chỉ bật có chủ ý. Repo lớn (386924 KB theo probe); chỉ đọc một phần, chưa chạy công cụ. Logo/artwork trong artwork/ là tài nguyên thương hiệu, không sao chép.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `ARCHITECTURE.md`, `AGENTS.md`, `docs/checks.md`, `.github/workflows/scorecard-analysis.yml`, `probes/pinsDependencies/def.yml`.

Nguồn ghim: [LICENSE](<https://github.com/ossf/scorecard/blob/315fcf486ec33d15721263037cf7d5394251e386/LICENSE>), [ARCHITECTURE.md](<https://github.com/ossf/scorecard/blob/315fcf486ec33d15721263037cf7d5394251e386/ARCHITECTURE.md>), [AGENTS.md](<https://github.com/ossf/scorecard/blob/315fcf486ec33d15721263037cf7d5394251e386/AGENTS.md>), [docs/checks.md](<https://github.com/ossf/scorecard/blob/315fcf486ec33d15721263037cf7d5394251e386/docs/checks.md>), [.github/workflows/scorecard-analysis.yml](<https://github.com/ossf/scorecard/blob/315fcf486ec33d15721263037cf7d5394251e386/.github/workflows/scorecard-analysis.yml>), [probes/pinsDependencies/def.yml](<https://github.com/ossf/scorecard/blob/315fcf486ec33d15721263037cf7d5394251e386/probes/pinsDependencies/def.yml>).

## docker/build-push-action: ghim action theo SHA, zizmor, Renovate có tuổi bản phát hành (9/10)

**Là khuôn chuẩn cho:** Khuôn bảo mật chuỗi cung ứng cho workflow GitHub Actions: ghim mọi action theo SHA kèm chú thích semver, quét workflow bằng zizmor, cập nhật bằng Renovate có độ trễ an toàn.

[liên kết](https://github.com/docker/build-push-action) · `docker/build-push-action` · license: Apache-2.0 · ★ 5.449 (2026-12-18) · đọc mã tại `37a9a50a`

**Vì sao hay:**

- Mọi `uses:` trong ci.yml/validate.yml ghim theo SHA 40 ký tự kèm chú thích phiên bản (ví dụ actions/checkout@3d3c42e... # v7.0.1), không dùng tag trôi.
- Mọi workflow đều khai `permissions: contents: read` ở cấp gốc và `concurrency` với `cancel-in-progress: true`; chỉ job zizmor mới được nâng thêm `security-events: write`.
- zizmor.yml chạy ở mức `persona: pedantic` với ngưỡng `min-severity: medium`; file .github/zizmor.yml chỉ loại trừ có lý do một workflow tái sử dụng (.e2e-run.yml) khỏi luật excessive-permissions.
- renovate.json5 dùng preset `helpers:pinGitHubActionDigestsToSemver`, `minimumReleaseAge` 2 ngày, và tắt tự nâng devDependencies; tiền tố commit tách theo trình quản lý (`deps(ci)`, `deps(npm)`).

**Học được:**

- Ghim action theo SHA đầy đủ, ghi phiên bản trong chú thích để Renovate nâng được.
- Mặc định quyền tối thiểu ở cấp workflow, nâng quyền theo từng job và có chú thích lý do.
- Đặt độ trễ phát hành (minimumReleaseAge) cho bản mới, miễn trừ có chủ đích cho nguồn tin cậy của chính mình.
- Ngoại lệ của linter workflow đặt trong file cấu hình riêng, kèm câu giải thích.

**Cách áp dụng:** Đọc zizmor.yml, .github/zizmor.yml rồi renovate.json5 trước, sau đó xem đầu ci.yml để thấy cách ghim. Bắt chước trong mọi repo dùng GitHub Actions: thêm job zizmor, ghim SHA, bật Renovate với preset ghim digest.

**Tránh/giới hạn:** Workflow zizmor gọi workflow tái sử dụng của tổ chức crazy-max (ghim SHA); dự án khác phải tự có hoặc gọi trực tiếp zizmor. Giá trị version/runner (ubuntu-26.04) chỉ đúng tại thời điểm đọc. Không sao chép tên tổ chức, tài khoản registry hay thông tin e2e.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `.github/workflows/zizmor.yml`, `.github/zizmor.yml`, `.github/renovate.json5`, `.github/workflows/ci.yml`, `.github/workflows/validate.yml`.

Nguồn ghim: [.github/workflows/zizmor.yml](<https://github.com/docker/build-push-action/blob/37a9a50a6e0ab3f85e96699f7746522ae80dce0c/.github/workflows/zizmor.yml>), [.github/zizmor.yml](<https://github.com/docker/build-push-action/blob/37a9a50a6e0ab3f85e96699f7746522ae80dce0c/.github/zizmor.yml>), [.github/renovate.json5](<https://github.com/docker/build-push-action/blob/37a9a50a6e0ab3f85e96699f7746522ae80dce0c/.github/renovate.json5>), [.github/workflows/ci.yml](<https://github.com/docker/build-push-action/blob/37a9a50a6e0ab3f85e96699f7746522ae80dce0c/.github/workflows/ci.yml>), [.github/workflows/validate.yml](<https://github.com/docker/build-push-action/blob/37a9a50a6e0ab3f85e96699f7746522ae80dce0c/.github/workflows/validate.yml>).

## terraform-aws-vpc: cấu trúc module Terraform cộng đồng (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho một module Terraform tái dùng: tách file chuẩn, nhiều thư mục examples, wrapper for\_each, kiểm bằng pre-commit và phát hành tự động.

[liên kết](https://github.com/terraform-aws-modules/terraform-aws-vpc) · `terraform-aws-modules/terraform-aws-vpc` · license: Apache-2.0 (LICENSE đọc trực tiếp) · ★ 3.287 (2026-12-18) · đọc mã tại `de96717f`

**Vì sao hay:**

- Bố cục chuẩn: versions.tf (required\_version >= 1.0, provider aws >= 6.28), variables.tf 1703 dòng, outputs.tf 669 dòng, main.tf 1549 dòng, thư mục modules/ (flow-log, vpc-endpoints), 13 thư mục examples/ (simple, complete, ipv6-only...).
- .pre-commit-config.yaml chạy terraform\_fmt, terraform\_docs, tflint với các luật terraform\_documented\_variables, terraform\_documented\_outputs, terraform\_typed\_variables, terraform\_module\_pinned\_source, và terraform\_validate.
- wrappers/main.tf bao module bằng for\_each = var.items với try(each.value.x, var.defaults.x, giá\_trị\_mặc\_định) để tạo nhiều thể hiện từ một biến.
- Phát hành: .releaserc.json dùng semantic-release preset conventionalcommits; .github/workflows/pr-title.yml kiểm tiêu đề PR theo loại fix/feat/docs/ci/chore.

**Học được:**

- Mỗi tính năng bật/tắt bằng biến bool và count, mọi biến/đầu ra đều có mô tả và kiểu, ép bằng tflint trong pre-commit.
- Một thư mục examples/ chạy được cho mỗi kịch bản (ipv6, ipam, network-acls...).
- Dùng locals để chuẩn hóa độ dài danh sách subnet và local.vpc\_id để ép thứ tự xóa.
- Tiêu đề PR theo Conventional Commits để tự sinh phiên bản và changelog.

**Cách áp dụng:** Đọc versions.tf, rồi variables.tf (đầu file) và main.tf (khối locals, aws\_vpc), sau đó examples/simple/main.tf và .pre-commit-config.yaml. Bắt chước khi viết module hạ tầng dùng lại nhiều dự án.

**Tránh/giới hạn:** Biến putin\_khuylo (default true) trong variables.tf gắn vào create\_vpc: đặt false thì module không tạo VPC; đây là thông điệp chính trị của tác giả, không nên sao chép vào module của bạn. Ràng buộc provider >= 6.28 và region theo từng resource chỉ hợp với AWS provider 6.x. Terraform CLI chạy module có license riêng của HashiCorp (chưa kiểm trong clone). Chưa chạy terraform validate.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `versions.tf`, `variables.tf`, `main.tf`, `wrappers/main.tf`, `examples/simple/main.tf`, `.pre-commit-config.yaml`, `.releaserc.json`, `.github/workflows/pr-title.yml`.

Nguồn ghim: [LICENSE](<https://github.com/terraform-aws-modules/terraform-aws-vpc/blob/de96717ffa9ef9315ea14687055c0d53f85db5c6/LICENSE>), [versions.tf](<https://github.com/terraform-aws-modules/terraform-aws-vpc/blob/de96717ffa9ef9315ea14687055c0d53f85db5c6/versions.tf>), [variables.tf](<https://github.com/terraform-aws-modules/terraform-aws-vpc/blob/de96717ffa9ef9315ea14687055c0d53f85db5c6/variables.tf>), [main.tf](<https://github.com/terraform-aws-modules/terraform-aws-vpc/blob/de96717ffa9ef9315ea14687055c0d53f85db5c6/main.tf>), [wrappers/main.tf](<https://github.com/terraform-aws-modules/terraform-aws-vpc/blob/de96717ffa9ef9315ea14687055c0d53f85db5c6/wrappers/main.tf>), [examples/simple/main.tf](<https://github.com/terraform-aws-modules/terraform-aws-vpc/blob/de96717ffa9ef9315ea14687055c0d53f85db5c6/examples/simple/main.tf>), [.pre-commit-config.yaml](<https://github.com/terraform-aws-modules/terraform-aws-vpc/blob/de96717ffa9ef9315ea14687055c0d53f85db5c6/.pre-commit-config.yaml>), [.releaserc.json](<https://github.com/terraform-aws-modules/terraform-aws-vpc/blob/de96717ffa9ef9315ea14687055c0d53f85db5c6/.releaserc.json>), [.github/workflows/pr-title.yml](<https://github.com/terraform-aws-modules/terraform-aws-vpc/blob/de96717ffa9ef9315ea14687055c0d53f85db5c6/.github/workflows/pr-title.yml>).

## GoReleaser: cấu hình phát hành đa nền tảng có ký và xác minh (8/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho pipeline phát hành nhị phân Go: một file .goreleaser.yaml khai báo build, archive, changelog, ký, SBOM, và workflow tự xác minh bản phát hành.

[liên kết](https://github.com/goreleaser/goreleaser) · `goreleaser/goreleaser` · license: MIT (LICENSE.md đọc trực tiếp, Copyright 2016-2026 Carlos Alexandro Becker); EULA.md thương mại riêng cho GoReleaser Pro, không phải OSI · ★ 16.226 (2026-12-18) · đọc mã tại `7e81ddfe`

Hồ sơ đầy đủ trong kho: [goreleaser](../13-dev-stack-devops/README.md#goreleaser).

**Vì sao hay:**

- .goreleaser.yaml (471 dòng): builds với CGO\_ENABLED=0, 3 hệ điều hành, 7 kiến trúc, cờ -trimpath, ldflags nhúng version/commit/date; report\_sizes: true; changelog nhóm theo feat/sec/fix/docs và lọc commit test/chore/ci.
- Cùng file khai báo signs và docker\_signs bằng cosign, sboms, và khối verify; .github/workflows/release.yml có job verify chạy shasum --check, cosign verify-blob và gh attestation verify sau khi phát hành.
- release.yml đặt permissions: contents: read ở cấp workflow, job goreleaser mới nâng contents/id-token/packages/attestations; action ghim SHA kèm chú thích.
- Repo có 15 file workflow (build, codeql, govulncheck, grype, gitleaks, scorecard, depsreview...) cạnh THREAT\_MODEL.md và AGENTS.md (17 dòng) tách luật 'không do công cụ cưỡng chế' ra khỏi lệnh build.

**Học được:**

- Một file cấu hình khai báo toàn bộ chuỗi phát hành; build tái lập (mod\_timestamp, -trimpath).
- Phát hành xong phải tự tải lại và xác minh checksum, chữ ký, attestation.
- Nhóm changelog bằng regexp trên tiền tố commit và loại commit nhiễu.
- AGENTS.md ngắn: chỉ ghi luật mà công cụ không ép, trỏ Taskfile.yml cho lệnh build.

**Cách áp dụng:** Đọc .goreleaser.yaml (builds, changelog, signs) rồi .github/workflows/release.yml phần verify. Bắt chước khi dựng phát hành CLI/nhị phân nhiều nền tảng có chữ ký.

**Tránh/giới hạn:** Repo có hai tầng license: LICENSE.md là MIT cho phần OSS, còn EULA.md quy định GoReleaser Pro thương mại. Chính .goreleaser.yaml đặt pro: true và dùng tính năng Pro nên có thể chứa khóa chỉ dành cho Pro (chưa đối chiếu từng khóa); kiểm schema OSS trước khi sao chép. Chưa chạy goreleaser. Tên/logo thương hiệu không sao chép.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `LICENSE.md`, `EULA.md`, `.goreleaser.yaml`, `.github/workflows/release.yml`, `AGENTS.md`, `THREAT_MODEL.md`.

Nguồn ghim: [LICENSE.md](<https://github.com/goreleaser/goreleaser/blob/7e81ddfe739f170a5a3d2c31ebd2ecf56e72aaf6/LICENSE.md>), [EULA.md](<https://github.com/goreleaser/goreleaser/blob/7e81ddfe739f170a5a3d2c31ebd2ecf56e72aaf6/EULA.md>), [.goreleaser.yaml](<https://github.com/goreleaser/goreleaser/blob/7e81ddfe739f170a5a3d2c31ebd2ecf56e72aaf6/.goreleaser.yaml>), [.github/workflows/release.yml](<https://github.com/goreleaser/goreleaser/blob/7e81ddfe739f170a5a3d2c31ebd2ecf56e72aaf6/.github/workflows/release.yml>), [AGENTS.md](<https://github.com/goreleaser/goreleaser/blob/7e81ddfe739f170a5a3d2c31ebd2ecf56e72aaf6/AGENTS.md>), [THREAT\_MODEL.md](<https://github.com/goreleaser/goreleaser/blob/7e81ddfe739f170a5a3d2c31ebd2ecf56e72aaf6/THREAT_MODEL.md>).

## geerlingguy/ansible-role-docker: role Ansible kiểm thử Molecule đa distro (8/10)

**Là khuôn chuẩn cho:** Khuôn role Ansible dùng lại được: biến theo họ hệ điều hành, kiểm bằng Molecule trên ma trận distro trong CI, lint tách job riêng, chạy lịch hằng tuần.

[liên kết](https://github.com/geerlingguy/ansible-role-docker) · `geerlingguy/ansible-role-docker` · license: MIT · ★ 2.311 (2026-12-18) · đọc mã tại `5daab495`

**Vì sao hay:**

- ci.yml có job Lint (yamllint) tách khỏi job Molecule và ma trận 8 distro (rockylinux10 đến opensuseleap16), chạy cả theo lịch `0 7 * * 0` để bắt vỡ do phía thượng nguồn.
- molecule.yml chọn distro qua biến `MOLECULE_DISTRO` (mặc định rockylinux9) nên cùng một kịch bản chạy cục bộ và trong CI; chạy container privileged với cgroup host để có systemd.
- verify.yml kiểm hành vi thật: `docker version`, dịch vụ đang active, kéo hello-world; các lệnh chỉ đọc có `changed_when: false` để bảo đảm tính lũy đẳng.
- tasks/main.yml nạp biến theo `first_found` (distribution, os\_family, main) và tách setup-Debian/RedHat/Suse; defaults/main.yml khai các tùy chọn như `docker_edition`, `docker_install_compose_plugin`, `docker_users`.

**Học được:**

- Mỗi role có converge + verify riêng, verify khẳng định kết quả chứ không chỉ chạy qua.
- Chọn biến theo `first_found` từ tên distro đến os\_family đến mặc định, thay cho chuỗi if.
- Ma trận distro trong CI thông qua biến môi trường, thêm lịch tuần để phát hiện hồi quy ngoài ý muốn.
- Mặc định ở defaults/, giá trị theo OS ở vars/, tài liệu hóa trong README.

**Cách áp dụng:** Đọc molecule.yml, ci.yml rồi verify.yml, sau đó tasks/main.yml. Dùng làm khuôn khi viết role/hạ tầng như mã cần kiểm trên nhiều bản Linux.

**Tránh/giới hạn:** Cần Docker privileged và cgroup host nên không chạy được trên runner thiếu đặc quyền; `.ansible-lint` bỏ qua vài luật (yaml, risky-shell-pipe, role-name) nên không coi đó là chuẩn lint nghiêm. Action đang dùng tag (checkout@v4) chưa ghim SHA. Chưa chạy thử.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `molecule/default/molecule.yml`, `molecule/default/verify.yml`, `molecule/default/converge.yml`, `.github/workflows/ci.yml`, `tasks/main.yml`, `defaults/main.yml`, `.ansible-lint`.

Nguồn ghim: [molecule/default/molecule.yml](<https://github.com/geerlingguy/ansible-role-docker/blob/5daab495728fb2b6fa35613039bd26b4034cf414/molecule/default/molecule.yml>), [molecule/default/verify.yml](<https://github.com/geerlingguy/ansible-role-docker/blob/5daab495728fb2b6fa35613039bd26b4034cf414/molecule/default/verify.yml>), [molecule/default/converge.yml](<https://github.com/geerlingguy/ansible-role-docker/blob/5daab495728fb2b6fa35613039bd26b4034cf414/molecule/default/converge.yml>), [.github/workflows/ci.yml](<https://github.com/geerlingguy/ansible-role-docker/blob/5daab495728fb2b6fa35613039bd26b4034cf414/.github/workflows/ci.yml>), [tasks/main.yml](<https://github.com/geerlingguy/ansible-role-docker/blob/5daab495728fb2b6fa35613039bd26b4034cf414/tasks/main.yml>), [defaults/main.yml](<https://github.com/geerlingguy/ansible-role-docker/blob/5daab495728fb2b6fa35613039bd26b4034cf414/defaults/main.yml>), [.ansible-lint](<https://github.com/geerlingguy/ansible-role-docker/blob/5daab495728fb2b6fa35613039bd26b4034cf414/.ansible-lint>).
