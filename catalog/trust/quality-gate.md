<!-- File sinh tự động bởi scripts/build_catalog_views.py; sửa data/projects.json hoặc data/taxonomy.json rồi chạy lại. -->

# quality-gate — Đánh giá, an toàn & chất lượng

[← Mục lục catalog](../README.md) · 127 hồ sơ.

## Test unit/integration (`unit-integration`, 28)

| Dự án | Repo | License | ★ | Bằng chứng | Mục | Tóm tắt |
|---|---|---|---|---|---|---|
| [Storybook Vitest addon](../../06-ui-ux-design/README.md#storybook-addon-vitest-factory) | `storybookjs/storybook` | MIT | 92.092 | đọc mã 2026-11-04 | 06 | Thực thể addon kiểm thử, khác Storybook thư viện; |
| [Jest](../../30-software-testing-quality/README.md#anhkysuai-jestjs-jest) | `jestjs/jest` | MIT | 45.472 | đọc tài liệu 2026-11-23 | 30 | Bộ chạy kiểm thử JavaScript với matcher, watch mode và snapshot. |
| [Testify](../../30-software-testing-quality/README.md#anhkysuai-stretchr-testify) | `stretchr/testify` | MIT | 26.261 | đọc mã 2026-11-23 | 30 | Bộ assertion, mock và test suite cho Go. |
| [Mocha](../../30-software-testing-quality/README.md#anhkysuai-mochajs-mocha) | `mochajs/mocha` | MIT | 22.900 | đọc tài liệu 2026-11-23 | 30 | Test framework JavaScript cho Node.js và browser. |
| [jsdom](../../30-software-testing-quality/README.md#anhkysuai-jsdom-jsdom) | `jsdom/jsdom` | MIT; dữ liệu và thuật toán kèm theo có thông báo W3C và Unicode | 21.787 | đọc tài liệu 2026-11-23 | 30 | Mô phỏng nhiều API DOM và HTML trong Node.js để kiểm thử logic giao diện hoặc phân tích trang. |
| [Catch2](../../30-software-testing-quality/README.md#anhkysuai-catchorg-catch2) | `catchorg/Catch2` | BSL-1.0 | 21.654 | đọc tài liệu 2026-11-23 | 30 | Framework unit test C++ với assertion tự nhiên, section chia sẻ setup, macro BDD và microbenchmark cơ bản. |
| [AVA](../../30-software-testing-quality/README.md#anhkysuai-avajs-ava) | `avajs/ava` | MIT | 20.821 | đọc tài liệu 2026-11-23 | 30 | Test runner Node.js với cú pháp ngắn, assertion chi tiết và chạy đồng thời các test độc lập. |
| [keploy](../../30-software-testing-quality/README.md#chuyen-keploy) | `keploy/keploy` | Apache License 2.0 | 20.483 | đọc tài liệu 2026-11-18 | 30 | Công cụ kiểm thử API và tích hợp, ghi lại lưu lượng thật (API, truy vấn DB, sự kiện streaming) bằng eBPF rồi phát lại thành test và mock. |
| [Mock Service Worker](../../30-software-testing-quality/README.md#n2-msw) | `mswjs/msw` | MIT | 18.405 | đọc mã 2026-11-24 | 30 | Mock API ở tầng mạng cho Node và trình duyệt, dùng chung cho dev và test, viết handler kiểu Express. |
| [Vitest](../../30-software-testing-quality/README.md#vitest-factory) | `vitest-dev/vitest` | MIT | 17.683 | đọc mã 2026-11-04 | 30 | Runner JS/TS Vite Node/browser; |
| [pytest](../../30-software-testing-quality/README.md#pytest-factory) | `pytest-dev/pytest` | MIT | 15.037 | đọc mã 2026-11-04 | 30 | Runner Python fixture/parametrization; |
| [OSS-Fuzz](../../30-software-testing-quality/README.md#nt-google-oss-fuzz) | `google/oss-fuzz` | Apache-2.0 | 13.052 | đọc mã 2026-11-23 | 30 | Dịch vụ fuzz liên tục do Google vận hành cho dự án mã nguồn mở được nhận, cũng là kho định dạng chuẩn: mỗi dự án có Dockerfile, build.sh và project.yaml (engine, sanitiz… |
| [Toxiproxy](../../30-software-testing-quality/README.md#nt-shopify-toxiproxy) | `Shopify/toxiproxy` | MIT | 12.622 | đọc mã 2026-11-23 | 30 | Proxy TCP viết bằng Go để mô phỏng lỗi mạng trong test tích hợp: tạo proxy qua API HTTP hoặc client rồi gắn các toxic (latency, bandwidth, timeout, reset_peer, slicer, l… |
| [Great Expectations (GX Core)](../../15-ai-for-data/README.md#ch-great-expectations-gx-core) | `fivetran/great_expectations` | Apache-2.0 | 12.010 | đọc tài liệu 2026-11-23 | 15 | Unit test cho dữ liệu (Expectation + Checkpoint), v1.24.1; |
| [Hypothesis](../../30-software-testing-quality/README.md#hypothesis-factory) | `HypothesisWorks/hypothesis` | MPL-2.0 | 9.461 | đọc mã 2026-11-04 | 30 | Property-based Python và thu nhỏ phản ví dụ; |
| [Chaos Mesh](../../33-reliability-observability-operations/README.md#n2-chaos-mesh) | `chaos-mesh/chaos-mesh` | Apache-2.0 | 8.028 | đọc mã 2026-11-24 | 33 | Nền tảng chaos engineering CNCF cho Kubernetes khai báo bằng CRD, có StatusCheck làm điều kiện hủy. |
| [AFL++](../../30-software-testing-quality/README.md#n2-aflplusplus) | `AFLplusplus/AFLplusplus` | AGPL-3.0-or-later (cả repo); nhiều file riêng Apache-2.0 theo SPDX; có giấy phép thương mại tuỳ chọn | 6.969 | đọc mã 2026-11-24 | 30 | Fuzzer coverage-guided: biên dịch mã mục tiêu với instrumentation (LLVM/GCC/QEMU/Frida), rồi đột biến đầu vào theo độ phủ cạnh. |
| [Pandera](../../15-ai-for-data/README.md#n2-pandera) | `unionai-oss/pandera` | MIT | 4.575 | đọc mã 2026-11-24 | 15 | Thư viện Python kiểm schema và ràng buộc dữ liệu cho dataframe (pandas, Polars, PySpark, Ibis và khác), dùng được như test trong pipeline hoặc hàm decorator. |
| [StrykerJS](../../13-dev-stack-devops/README.md#ch-strykerjs) | `stryker-mutator/stryker-js` | Apache-2.0 | 3.540 | đọc tài liệu 2026-11-23 | 13 | Công cụ mutation testing cho JavaScript và TypeScript, cố ý làm sai mã để đo bộ test có bắt được lỗi không. |
| [data-diff](../../15-ai-for-data/README.md#n2-datafold-data-diff) | `datafold/data-diff` | MIT | 2.981 | đọc mã 2026-11-24 | 15 | Công cụ Python so sánh hàng giữa hai bảng SQL (cùng hoặc khác database) bằng checksum chia đôi đệ quy, hữu ích kiểm migration. |
| [Soda Core](../../15-ai-for-data/README.md#ch-soda-core) | `sodadata/soda-core` | Elastic-2.0 (ELv2; pyproject khai "Proprietary") | 2.477 | đọc tài liệu 2026-11-23 | 15 | Data contract YAML, 50+ check, CLI/Python trên Postgres/Snowflake/BigQuery/DuckDB…; |
| [Elementary (OSS CLI)](../../15-ai-for-data/README.md#n2-elementary-data) | `elementary-data/elementary` | Apache-2.0 | 2.456 | đọc mã 2026-11-24 | 15 | CLI Python đọc kết quả test và artifact dbt mà gói dbt `elementary` (repo dbt-data-reliability) đã ghi vào kho dữ liệu, rồi dựng báo cáo quan sát dữ liệu và gửi cảnh báo… |
| [Testcontainers Python](../../30-software-testing-quality/README.md#testcontainers-python-factory) | `testcontainers/testcontainers-python` | Apache-2.0 | 2.352 | đọc mã 2026-11-04 | 30 | Dependency container thật và wait/cleanup; |
| [Stryker.NET](../../30-software-testing-quality/README.md#n2-stryker-net) | `stryker-mutator/stryker-net` | Apache-2.0 | 2.168 | đọc mã 2026-11-24 | 30 | Mutation testing cho C#/.NET: chèn lỗi (đổi toán tử, điều kiện, chuỗi, LINQ, regex) rồi chạy lại test, mutant sống nghĩa là test chưa bắt được. |
| [Chaos Toolkit](../../30-software-testing-quality/README.md#n2-chaostoolkit) | `chaostoolkit/chaostoolkit` | Apache-2.0 | 2.040 | đọc mã 2026-11-24 | 30 | CLI chạy thí nghiệm chaos khai báo (JSON/YAML): giả thuyết trạng thái ổn định, phương pháp (action/probe), phần rollback, nhật ký journal. |
| [Atheris](../../30-software-testing-quality/README.md#n2-atheris) | `google/atheris` | Apache-2.0 | 1.719 | đọc mã 2026-11-24 | 30 | Fuzzer Python theo coverage trên libFuzzer, chèn đo vào bytecode. |
| [mutmut](../../30-software-testing-quality/README.md#n2-mutmut) | `boxed/mutmut` | BSD-3-Clause | 1.663 | đọc mã 2026-11-24 | 30 | Mutation testing Python bù cho Stryker (JS) trong kho. |
| [cargo-mutants](../../30-software-testing-quality/README.md#n2-cargo-mutants) | `sourcefrog/cargo-mutants` | MIT | 1.452 | đọc mã 2026-11-24 | 30 | Mutation testing Rust ít cấu hình với mã thoát phân biệt từng trạng thái cho CI. |

## E2E & trình duyệt (`e2e-browser`, 7)

| Dự án | Repo | License | ★ | Bằng chứng | Mục | Tóm tắt |
|---|---|---|---|---|---|---|
| [Playwright](../../11-browser-computer-use-sandbox/README.md#playwright) | `microsoft/playwright` | Apache-2.0 | 103.556 | đọc mã 2026-11-02 | 11 | Framework của Microsoft để kiểm thử và tự động hóa web trên Chromium, Firefox, WebKit bằng một bộ API chung. |
| [Selenium](../../30-software-testing-quality/README.md#anhkysuai-seleniumhq-selenium) | `SeleniumHQ/selenium` | Apache-2.0 | 34.677 | đọc tài liệu 2026-11-23 | 30 | Hạ tầng tự động hóa trình duyệt theo W3C WebDriver. |
| [Appium](../../30-software-testing-quality/README.md#anhkysuai-appium-appium) | `appium/appium` | Apache-2.0 | 22.382 | đọc tài liệu 2026-11-23 | 30 | Framework tự động hóa kiểm thử ứng dụng native, hybrid, mobile web, desktop và thiết bị qua WebDriver. |
| [Bombadil](../../30-software-testing-quality/README.md#ch-antithesishq-bombadil) | `antithesishq/bombadil` | MIT | 4.394 | đọc tài liệu 2026-12-27 | 30 | Kiểm thử theo tính chất cho UI web và terminal: khai điều luôn đúng, công cụ tự khám phá tìm vi phạm. |
| [TestZeus Hercules](../../06-ui-ux-design/README.md#ux-testzeus-hercules) | `test-zeus-ai/testzeus-hercules` | AGPL-3.0-only | 1.297 | đọc mã 2026-11-23 | 06 | Engine QA mã nguồn mở: viết bước kiểm thử bằng ngôn ngữ tự nhiên, model đọc bước và quyết định, mã thực hiện hành động và kiểm kết quả trong Chromium thật, có CLI, UI cụ… |
| [Harness (user-test agent)](../../06-ui-ux-design/README.md#ux-awizemann-harness) | `awizemann/harness` | MIT | 369 | đọc mã 2026-11-23 | 06 | Ứng dụng macOS (alpha) cho agent LLM đóng vai người dùng thật với persona và mục tiêu, lái iOS Simulator, app macOS hoặc web (WKWebView) qua ảnh chụp màn hình có đánh số… |
| [WebQA Agent](../../06-ui-ux-design/README.md#ux-webqa-agent) | `MigoXLab/webqa-agent` | Apache-2.0 | 242 | đọc mã 2026-11-23 | 06 | Agent kiểm thử web đa phương thức với ba chế độ (Flash qua chrome-devtools-mcp, Standard Generate, Run YAML) và MCP server cho Cursor/Claude Code. |

## Visual regression & accessibility (`visual-a11y`, 19)

| Dự án | Repo | License | ★ | Bằng chứng | Mục | Tóm tắt |
|---|---|---|---|---|---|---|
| [Responsively App](../../30-software-testing-quality/README.md#anhkysuai-responsively-org-responsively-app) | `responsively-org/responsively-app` | AGPL-3.0 | 25.658 | đọc tài liệu 2026-11-23 | 30 | Browser Electron hiển thị nhiều viewport để kiểm tra responsive. |
| [axe-core](../../06-ui-ux-design/README.md#ch-axe-core) | `dequelabs/axe-core` | MPL-2.0 | 8.076 | đọc tài liệu 2026-11-23 | 06 | Engine a11y runtime: 105 luật WCAG 2.0/2.1/2.2 A–AAA + best practice, v4.14.0; |
| [pixelmatch](../../06-ui-ux-design/README.md#ch-pixelmatch) | `mapbox/pixelmatch` | ISC | 7.055 | đọc tài liệu 2026-11-23 | 06 | So ảnh pixel ~600 dòng, không phụ thuộc, OKLab + HyAB, dò khử răng cưa; |
| [VMAF](../../19-agentic-video-media/README.md#ch-vmaf) | `Netflix/vmaf` | BSD-2-Clause-Patent | 5.700 | đọc tài liệu 2026-11-23 | 19 | Chỉ số chất lượng video cảm nhận + PSNR/SSIM/MS-SSIM/CIEDE2000/CAMBI; |
| [Pa11y](../../06-ui-ux-design/README.md#ux-pa11y) | `pa11y/pa11y` | LGPL-3.0-only | 4.617 | đọc mã 2026-11-23 | 06 | CLI/thư viện Node chạy Chromium (Puppeteer) rồi áp HTML_CodeSniffer (mặc định) và/hoặc axe-core lên trang, in lỗi dạng error/warning/notice và thoát mã 2 nếu có lỗi vượt… |
| [eslint-plugin-jsx-a11y](../../06-ui-ux-design/README.md#ch-eslint-plugin-jsx-a11y) | `jsx-eslint/eslint-plugin-jsx-a11y` | MIT | 3.633 | đọc tài liệu 2026-11-23 | 06 | Plugin ESLint phát hiện lỗi khả năng truy cập trong mã JSX bằng phân tích tĩnh, ví dụ ảnh thiếu chữ thay thế. |
| [AIPex: skill wcag22-a11y-audit](../../06-ui-ux-design/README.md#ux-aipex-wcag22-a11y-audit) | `AIPexStudio/AIPex` | MIT | 1.297 | đọc tài liệu 2026-11-23 | 06 | Skill tích hợp sẵn của tiện ích trình duyệt AIPex: audit trang đang mở theo 8 tiêu chí (1.1.1, 1.4.3, 1.4.11, 2.1.1, 2.1.2, 2.4.3, 2.4.7, 4.1.2), mỗi tiêu chí có bước ki… |
| [Argos](../../06-ui-ux-design/README.md#ch-argos) | `argos-ci/argos` | MIT | 684 | đọc tài liệu 2026-11-23 | 06 | Nền tảng visual testing review ảnh chụp trong PR (Playwright/Storybook/Cypress), so ảnh bằng odiff-bin; |
| [Pa11y CI](../../06-ui-ux-design/README.md#ux-pa11y-ci) | `pa11y/pa11y-ci` | LGPL-3.0-only | 652 | đọc tài liệu 2026-11-23 | 06 | Bộ chạy Pa11y trên danh sách URL, file cục bộ (glob) hoặc sitemap, dùng một trình duyệt chung, in kết quả cuối và JSON để chặn CI. |
| [Guidepup](../../06-ui-ux-design/README.md#ux-guidepup) | `guidepup/guidepup` | MIT | 615 | đọc mã 2026-11-23 | 06 | Thư viện TypeScript điều khiển screen reader thật (NVDA trên Windows, Orca trên Linux, VoiceOver trên macOS) qua một API chung (`next`, `nextHeading`, `act`, `spokenPhra… |
| [ffmpeg-quality-metrics](../../19-agentic-video-media/README.md#ch-ffmpeg-quality-metrics) | `slhck/ffmpeg-quality-metrics` | MIT | 572 | đọc tài liệu 2026-11-23 | 19 | CLI/Python bọc ffmpeg tính PSNR/SSIM/VIF/MSAD/VMAF từng frame + thống kê + GUI; |
| [HappyHands](../../06-ui-ux-design/README.md#ux-happyhands) | `ShuaiMXu/happyhands` | MIT (Copyright 2026 HappyHands contributors; kèm vendor MIT/Apache-2.0 trong THIRD_PARTY_NOTICES.md) | 548 | đọc tài liệu 2026-11-23 | 06 | Harness cục bộ cho coding agent: chụp trang thật ở nhiều viewport/trạng thái, chẩn đoán, sửa trong git worktree cô lập, chụp lại và nhờ reviewer độc lập chấm trên bằng c… |
| [Happo (client)](../../06-ui-ux-design/README.md#ux-happo) | `happo/happo` | — | 516 | đọc mã 2026-11-23 | 06 | Thư viện/CLI client của dịch vụ happo.io: chụp snapshot DOM và tài sản (Storybook, Cypress, Playwright, custom), tải lên SaaS để so ảnh trên Chrome/Firefox/Safari/iOS và… |
| [Accessibility Agents (Community-Access)](../../06-ui-ux-design/README.md#ux-accessibility-agents-community-access) | `Community-Access/accessibility-agents` | MIT | 480 | đọc mã 2026-11-23 | 06 | Gói 113 skill WCAG 2.2 AA (6 router + chuyên gia + kb-\*) chạy trên nhiều client, kèm hook chặn sửa file UI cho đến khi `accessibility-lead` hoàn tất và MCP server 39 too… |
| [Video Quality Metrics (VQM)](../../19-agentic-video-media/README.md#n2-video-quality-metrics-vqm) | `CrypticSignal/video-quality-metrics` | MIT | 144 | đọc mã 2026-11-24 | 19 | Công cụ Python nhỏ so VMAF/SSIM/PSNR giữa các giá trị tham số encoder bằng FFmpeg libvmaf, xuất báo cáo HTML. |
| [a11y-specialist-skills (masuP9)](../../06-ui-ux-design/README.md#ux-a11y-specialist-skills) | `masup9/a11y-specialist-skills` | MIT | 62 | đọc mã 2026-11-23 | 06 | Sáu skill WCAG 2.2 A/AA cho Claude Code và Codex, nổi bật là `auditing-wcag`: quy trình 6 bước gán Pass/Fail/NT/NA cho từng tiêu chí kèm bằng chứng, chạy CLI `@a11y-skil… |
| [VMAFx](../../19-agentic-video-media/README.md#n2-vmafx) | `vidiko/vmafx` | EUPL-1.2 (mã do fork viết) + BSD-2-Clause-Patent (mã kế thừa Netflix) + giấy phép riêng từng file | 10 | đọc mã 2026-11-24 | 19 | Fork Netflix/vmaf (EUPL-1.2 cho mã mới, giữ BSD-2-Clause-Patent cho mã Netflix) với backend GPU và SIMD. |
| [MotionSpec](../../22-motion-design-animation/README.md#n2-motionspec) | `MasterPlayspots/motionspec` | MIT | 2 | đọc mã 2026-11-24 | 22 | MCP và CLI web animation: biên dịch spec thành GSAP và CSS tất định có reduced-motion mặc định, và kiểm tĩnh CSS của URL theo WCAG 2.2.2 và 2.3.3. |
| [Motion Reduction Auditor](../../22-motion-design-animation/README.md#n2-motion-reduction-auditor) | `edilec/motion-reduction-auditor` | MIT | 0 | đọc mã 2026-11-24 | 22 | CLI Node đọc kiểm kê hoạt ảnh dạng JSON và kiểm đường reduced-motion theo vai trò, với trạng thái bằng chứng thiếu là kết quả hạng nhất (exit 2). |

## Phân tích tĩnh & lint (`static-analysis`, 26)

| Dự án | Repo | License | ★ | Bằng chứng | Mục | Tóm tắt |
|---|---|---|---|---|---|---|
| [Prettier](../../30-software-testing-quality/README.md#anhkysuai-prettier-prettier) | `prettier/prettier` | MIT | 52.854 | đọc tài liệu 2026-11-23 | 30 | Formatter phân tích cú pháp rồi in lại mã với quy tắc thống nhất. |
| [ruff](../../13-dev-stack-devops/README.md#ch-ruff) | `astral-sh/ruff` | MIT | 52.138 | đọc tài liệu 2026-11-23 | 13 | Linter/formatter Python (Astral); |
| [Black](../../30-software-testing-quality/README.md#anhkysuai-psf-black) | `psf/black` | MIT | 42.353 | đọc tài liệu 2026-11-23 | 30 | Formatter Python theo bộ quy tắc cố định để giảm tranh luận định dạng. |
| [ShellCheck](../../30-software-testing-quality/README.md#anhkysuai-koalaman-shellcheck) | `koalaman/shellcheck` | GPL-3.0 | 40.573 | đọc tài liệu 2026-11-23 | 30 | Phân tích tĩnh script bash/sh để tìm lỗi cú pháp, quoting và portability. |
| [ESLint](../../30-software-testing-quality/README.md#anhkysuai-eslint-eslint) | `eslint/eslint` | MIT | 27.815 | đọc tài liệu 2026-11-23 | 30 | Phân tích mẫu lỗi và quy tắc trong mã JavaScript theo AST. |
| [Biome](../../13-dev-stack-devops/README.md#ch-biome) | `biomejs/biome` | MIT OR Apache-2.0 (hai file LICENSE-MIT và LICENSE-APACHE) | 26.534 | đọc tài liệu 2026-11-23 | 13 | Format + lint JS/TS, 500+ rule; |
| [oxlint](../../13-dev-stack-devops/README.md#ch-oxlint) | `oxc-project/oxc` | MIT | 24.026 | đọc tài liệu 2026-11-23 | 13 | Linter cho JavaScript và TypeScript viết bằng Rust, là một thành phần trong bộ công cụ Oxc. |
| [Mypy](../../30-software-testing-quality/README.md#anhkysuai-python-mypy) | `python/mypy` | MIT cho mypy/mypyc; một số tệp và thành phần có PSF/BSD hoặc thông báo riêng | 20.791 | đọc tài liệu 2026-11-23 | 30 | Bộ kiểm kiểu tĩnh cho Python, cho phép thêm type hint từng phần mà không đổi cách chương trình chạy. |
| [pyright](../../13-dev-stack-devops/README.md#ch-pyright) | `microsoft/pyright` | MIT | 15.794 | đọc tài liệu 2026-11-23 | 13 | Trình kiểm tra kiểu tĩnh cho Python của Microsoft, dùng qua dòng lệnh hoặc extension VS Code. |
| [react-doctor](../../30-software-testing-quality/README.md#chuyen-react-doctor) | `millionco/react-doctor` | MIT sửa đổi: phải xin phép bằng văn bản trước khi dùng mã để huấn luyện, tinh chỉnh, đánh giá AI hoặc bán dạng dịch vụ trả phí | 15.358 | đọc tài liệu 2026-11-18 | 30 | Công cụ quét tĩnh có tính tất định cho dự án React, báo lỗi về state/effect, hiệu năng, kiến trúc, bảo mật, a11y và khả năng bảo trì. |
| [knip](../../13-dev-stack-devops/README.md#ch-knip) | `webpro-nl/knip` | ISC | 12.897 | đọc tài liệu 2026-11-23 | 13 | Tìm file/export/dependency chết; |
| [Stylelint](../../06-ui-ux-design/README.md#ch-stylelint) | `stylelint/stylelint` | MIT | 11.582 | đọc tài liệu 2026-11-23 | 06 | Công cụ lint CSS bắt lỗi cú pháp và quy ước, cấu hình được để cấm màu hoặc giá trị nằm ngoài design token. |
| [Lean 4](../../30-software-testing-quality/README.md#ch-lean4) | `leanprover/lean4` | Apache-2.0 (bản nhị phân kèm thành phần LGPL) | 11.226 | đọc tài liệu 2026-12-27 | 30 | Ngôn ngữ và trợ lý chứng minh; |
| [SQLFluff](../../15-ai-for-data/README.md#ch-sqlfluff) | `sqlfluff/sqlfluff` | MIT | 10.077 | đọc tài liệu 2026-11-23 | 15 | Linter + auto-fix SQL, 28 file dialect, templater Jinja/dbt, lõi Rust sqlfluffrs; |
| [dependency-cruiser](../../29-software-architecture-api-contracts/README.md#dependency-cruiser-architecture-gates) | `sverweij/dependency-cruiser` | MIT | 7.571 | đọc mã 2026-11-04 | 29 | Kiểm graph/rule dependency JS/TS; |
| [zizmor](../../31-software-supply-chain-security/README.md#ch-zizmor) | `zizmorcore/zizmor` | MIT | 7.388 | đọc tài liệu 2026-11-23 | 31 | Phân tích tĩnh bảo mật GitHub Actions, 41 audit, SARIF, offline/online; |
| [jscpd](../../13-dev-stack-devops/README.md#ch-jscpd) | `kucherenko/jscpd` | MIT | 6.746 | đọc tài liệu 2026-11-23 | 13 | Công cụ phát hiện đoạn mã trùng lặp trong dự án nhiều ngôn ngữ, dùng ở dòng lệnh hoặc trong CI. |
| [actionlint](../../13-dev-stack-devops/README.md#ch-actionlint) | `rhysd/actionlint` | MIT | 4.509 | đọc tài liệu 2026-11-23 | 13 | Lint workflow GitHub Actions: kiểm kiểu ${{ }}, shellcheck/pyflakes; |
| [@shadcn/lint](../../06-ui-ux-design/README.md#ch-shadcn-lint) | `shadcn-ui/lint` | MIT | 3.885 | đọc tài liệu 2026-11-23 | 06 | Bộ luật cho ESLint và Oxlint bắt mã giao diện làm sai design system Tailwind, thông báo lỗi viết để coding agent tự sửa. |
| [TLA+ (TLC)](../../30-software-testing-quality/README.md#ch-tlaplus) | `tlaplus/tlaplus` | MIT | 3.532 | đọc tài liệu 2026-12-27 | 30 | Ngôn ngữ đặc tả và bộ kiểm mô hình TLC cho hệ đồng thời, phân tán. |
| [Google robots.txt](../../39-web-seo-geo/README.md#google-robotstxt) | `google/robotstxt` | Apache-2.0 | 3.483 | đọc tài liệu 2026-12-26 | 39 | Kiểm cặp user-agent và URL bằng bộ phân tích C++ của Google. |
| [Shadscan](../../06-ui-ux-design/README.md#ux-shadscan) | `TheOrcDev/shadscan` | MIT (Copyright 2026 TheOrcDev) | 566 | đọc mã 2026-11-23 | 06 | CLI audit tĩnh tất định cho app React/shadcn: 62 luật, 6 hạng mục, điểm 0-100 và chia báo cáo thành Fixes/Decisions/Advisories/Not applicable, kèm lệnh --check-ui đo trà… |
| [squirrelscan](../../06-ui-ux-design/README.md#ux-squirrelscan) | `squirrelscan/squirrelscan` | MIT (Copyright 2026 squirrelscan; tên và logo theo TRADEMARKS.md) | 358 | đọc mã 2026-11-23 | 06 | CLI/Bun audit website 350+ luật trong 22 nhóm (SEO, a11y 63 luật, mobile, content, performance, security, agent experience...), điểm 0-100 theo trọng số luật và xuất báo… |
| [crapper / dryer / mutator (Uncle Bob)](../../20-claude-plugins-ecosystem/README.md#ch-crapper-dryer-mutator-uncle-bob) | `unclebob/crapper` | 0BSD | 285 | đọc tài liệu 2026-11-23 | 20 | Bộ cổng chất lượng Python của Robert C. |
| [driftlint](../../20-claude-plugins-ecosystem/README.md#nt-driftlint) | `alifurkangokce/driftlint` | MIT | 60 | đọc mã 2026-11-23 | 20 | CLI Node/TypeScript (không phụ thuộc runtime) tìm điều CLAUDE.md, AGENTS.md, skill, rule Cursor khẳng định mà mã không còn ủng hộ: đường dẫn chết, lệnh npm/make đã xóa,… |
| [agents-md-kit](../../20-claude-plugins-ecosystem/README.md#n2-agents-md-kit) | `reaatech/agents-md-kit` | MIT | 2 | đọc mã 2026-11-24 | 20 | Monorepo TypeScript gồm parser, validator, linter, scaffold, reporter và MCP server cho AGENTS.md và SKILL.md. |

## Eval skill/agent (`ai-skill-eval`, 10)

| Dự án | Repo | License | ★ | Bằng chứng | Mục | Tóm tắt |
|---|---|---|---|---|---|---|
| [NVIDIA SkillEvaluator](../../20-claude-plugins-ecosystem/README.md#ch-nvidia-skillevaluator) | `NVIDIA/SkillEvaluator` | Apache-2.0 | 5.157 | đọc tài liệu 2026-11-23 | 20 | Eval skill 3 tầng: chất lượng + scanner, trùng lặp, chạy agent có/không skill; |
| [SkillsBench](../../20-claude-plugins-ecosystem/README.md#xlsx-2026-11-23-skillsbench) | `benchflow-ai/skillsbench` | Apache-2.0 | 1.986 | đọc mã 2026-11-23 | 20 | Benchmark skill của agent: task.md + Docker + oracle + verifier (reward 1/0 từ pytest, phụ thuộc ghim); |
| [agent-skills-eval](../../20-claude-plugins-ecosystem/README.md#ch-agent-skills-eval) | `darkrishabh/agent-skills-eval` | MIT | 829 | đọc tài liệu 2026-11-23 | 20 | Test runner skill with_skill vs without_skill có judge, báo cáo HTML; |
| [skillgrade](../../20-claude-plugins-ecosystem/README.md#ch-skillgrade) | `mgechev/skillgrade` | MIT | 741 | đọc tài liệu 2026-11-23 | 20 | Unit test cho skill: eval.yaml, chạy nhiều harness trong Docker, grader tất định/LLM/người, --ci --threshold, JUnit; |
| [agnix](../../20-claude-plugins-ecosystem/README.md#factory-skill-admission-2026-11-04) | `agent-sh/agnix` | MIT OR Apache-2.0 | 531 | đọc mã 2026-11-04 | 20 | Linter 757 luật cho CLAUDE.md, SKILL.md, hooks, MCP, plugin của nhiều harness; |
| [Caliper](../../20-claude-plugins-ecosystem/README.md#n2-caliper) | `edonadei/caliper` | MIT | 250 | đọc mã 2026-11-24 | 20 | Công cụ Python đánh giá một skill bằng cách chạy chính agent (Claude Code, Codex, Pi, Hermes, Antigravity, OpenCode) k lần trên mỗi tác vụ, tách riêng tỷ lệ thành công,… |
| [Coder Eval](../../20-claude-plugins-ecosystem/README.md#ch-coder-eval) | `UiPath/coder_eval` | Apache-2.0 | 169 | đọc tài liệu 2026-11-23 | 20 | Eval coding agent trong sandbox, kiểm skill_triggered theo harness, A/B, GitHub Action; |
| [EvalView](../../07-eval-observability/README.md#n2-evalview) | `hidai25/eval-view` | Apache-2.0 | 146 | đọc mã 2026-11-24 | 07 | Snapshot testing cho agent: ghi baseline hành vi (tool, thứ tự, tham số, đầu ra) rồi diff từng thay đổi, có GitHub Action và MCP/skill. |
| [SQS (Skill Quality Suite)](../../20-claude-plugins-ecosystem/README.md#n2-sqs-skills) | `letsloose501/sqs-skills` | Apache-2.0 | 6 | đọc mã 2026-11-24 | 20 | Bộ công cụ Python chỉ dùng thư viện chuẩn cho skill SKILL.md: lint, kiểm theo spec, quét bảo mật, tương thích 10 agent, đề xuất skill nên sửa từ bản ghi phiên Claude Cod… |
| [Agent Skills Eval Playbook](../../20-claude-plugins-ecosystem/README.md#n2-agent-skills-eval-playbook) | `M2LabOrg/agent-skills-eval-playbook` | MIT | 2 | đọc mã 2026-11-24 | 20 | Bài hướng dẫn nhỏ kèm bộ chạy chuẩn chỉ dùng thư viện chuẩn Python, điều khiển claude -p để đo hai thứ: skill có kích hoạt đúng lúc (precision, recall) và skill có làm o… |

## Hợp đồng API & schema (`api-contract`, 14)

| Dự án | Repo | License | ★ | Bằng chứng | Mục | Tóm tắt |
|---|---|---|---|---|---|---|
| [Bruno](../../30-software-testing-quality/README.md#anhkysuai-usebruno-bruno) | `usebruno/bruno` | MIT cho code; logo OpenMoji CC-BY-SA-4.0 | 49.004 | đọc tài liệu 2026-11-23 | 30 | API client desktop và CLI lưu collection bằng file cục bộ để quản lý bằng Git. |
| [Zod](../../30-software-testing-quality/README.md#anhkysuai-colinhacks-zod) | `colinhacks/zod` | MIT | 44.688 | đọc mã 2026-11-23 | 30 | Schema validation JavaScript/TypeScript đồng thời suy luận kiểu dữ liệu. |
| [Insomnia](../../30-software-testing-quality/README.md#anhkysuai-kong-insomnia) | `Kong/insomnia` | Apache-2.0 cho mã repo; tính năng dịch vụ theo gói riêng | 40.234 | đọc tài liệu 2026-11-23 | 30 | API client và bộ công cụ thiết kế, chạy thử REST, GraphQL, gRPC và WebSocket. |
| [Pydantic](../../30-software-testing-quality/README.md#anhkysuai-pydantic-pydantic) | `pydantic/pydantic` | MIT | 30.437 | đọc tài liệu 2026-11-23 | 30 | Validation dữ liệu Python qua type hint và model. |
| [Schemathesis](../../30-software-testing-quality/README.md#schemathesis-factory) | `schemathesis/schemathesis` | MIT | 3.935 | đọc mã 2026-11-04 | 30 | Schema-based OpenAPI/GraphQL/gRPC testing và stateful sequences; |
| [Spectral](../../29-software-architecture-api-contracts/README.md#ch-spectral) | `stoplightio/spectral` | Apache-2.0 | 3.276 | đọc tài liệu 2026-11-23 | 29 | Linter JSON/YAML, ruleset sẵn OpenAPI/AsyncAPI/Arazzo v1 (hỗ trợ Arazzo 1.1 chưa xác minh); |
| [Microcks](../../29-software-architecture-api-contracts/README.md#nt-microcks) | `microcks/microcks` | Apache-2.0 | 2.111 | đọc mã 2026-11-23 | 29 | Nền tảng mock và test hợp đồng đa giao thức từ cùng một tài sản đặc tả. |
| [Redocly CLI](../../29-software-architecture-api-contracts/README.md#n2-redocly-cli) | `Redocly/redocly-cli` | MIT | 1.575 | đọc mã 2026-11-24 | 29 | CLI lint, bundle và dựng tài liệu cho OpenAPI 3.2/3.1/3.0, Swagger 2.0, AsyncAPI và Arazzo; |
| [oasdiff](../../29-software-architecture-api-contracts/README.md#oasdiff-compatibility-gates) | `oasdiff/oasdiff` | Apache-2.0 | 1.528 | đọc mã 2026-11-04 | 29 | Breaking diff OpenAPI base/revision; |
| [vacuum (OpenAPI, AsyncAPI, Arazzo linter)](../../29-software-architecture-api-contracts/README.md#nt-vacuum) | `daveshanley/vacuum` | MIT | 1.169 | đọc mã 2026-11-23 | 29 | Linter Go rất nhanh cho OpenAPI, AsyncAPI, JSON Schema và Arazzo; |
| [Data Contract CLI](../../15-ai-for-data/README.md#nt-datacontract-cli) | `datacontract/datacontract-cli` | MIT | 1.145 | đọc mã 2026-11-23 | 15 | CLI Python MIT lint và test dữ liệu thật theo Open Data Contract Standard, có `ci --fail-on` và xuất JUnit. |
| [Zally](../../29-software-architecture-api-contracts/README.md#n2-zalando-zally) | `zalando/zally` | MIT | 946 | đọc mã 2026-11-24 | 29 | Linter OpenAPI của Zalando, rule viết bằng Kotlin gắn số điều guideline và severity, cấu hình HOCON, bỏ qua bằng x-zally-ignore. |
| [OpenTelemetry Weaver](../../07-eval-observability/README.md#ch-opentelemetry-weaver) | `open-telemetry/weaver` | Apache-2.0 | 574 | đọc tài liệu 2026-11-23 | 07 | registry check/live-check OTLP so với semconv, GitHub Action fail theo severity; |
| [JSON Schema CLI (Sourcemeta)](../../29-software-architecture-api-contracts/README.md#n2-sourcemeta-jsonschema) | `sourcemeta/jsonschema` | AGPL-3.0 | 326 | đọc tài liệu 2026-11-24 | 29 | CLI C++ cho JSON Schema: lint có fix, bộ test schema xuất CTRF, fmt, bundle (cả OpenAPI), upgrade giữa dialect. |

## Hiệu năng & tải (`perf-load`, 16)

| Dự án | Repo | License | ★ | Bằng chứng | Mục | Tóm tắt |
|---|---|---|---|---|---|---|
| [Grafana k6](../../30-software-testing-quality/README.md#k6-factory) | `grafana/k6` | AGPL-3.0 | 32.621 | đọc mã 2026-11-04 | 30 | Công cụ kiểm thử tải cho API và dịch vụ web, viết kịch bản bằng JavaScript và đặt ngưỡng đạt hoặc trượt cho CI. |
| [Lighthouse](../../30-software-testing-quality/README.md#anhkysuai-googlechrome-lighthouse) | `GoogleChrome/lighthouse` | Apache-2.0 | 31.434 | đọc tài liệu 2026-11-23 | 30 | Audit trang web về hiệu năng và các thực hành phát triển. |
| [LeakCanary](../../30-software-testing-quality/README.md#anhkysuai-square-leakcanary) | `square/leakcanary` | Apache-2.0 | 30.023 | đọc tài liệu 2026-11-23 | 30 | Phát hiện rò rỉ bộ nhớ trong ứng dụng Android. |
| [Hyperfine](../../30-software-testing-quality/README.md#anhkysuai-sharkdp-hyperfine) | `sharkdp/hyperfine` | MIT OR Apache-2.0 | 29.555 | đọc tài liệu 2026-11-23 | 30 | Benchmark lệnh qua nhiều lần chạy và xuất thống kê. |
| [Locust](../../30-software-testing-quality/README.md#anhkysuai-locustio-locust) | `locustio/locust` | MIT | 28.374 | đọc tài liệu 2026-11-23 | 30 | Công cụ viết kịch bản kiểm tải bằng Python cho HTTP và giao thức mở rộng. |
| [Vegeta](../../30-software-testing-quality/README.md#nt-vegeta) | `tsenart/vegeta` | MIT | 25.274 | đọc mã 2026-11-23 | 30 | Công cụ tải HTTP bằng Go, điều khiển theo tốc độ cố định, dùng được như dòng lệnh hoặc thư viện. |
| [React Scan](../../30-software-testing-quality/README.md#anhkysuai-aidenybai-react-scan) | `aidenybai/react-scan` | MIT | 21.888 | đọc tài liệu 2026-11-23 | 30 | Công cụ hiển thị component và điểm nóng hiệu năng khi quan sát ứng dụng React đang chạy. |
| [oha](../../30-software-testing-quality/README.md#nt-oha) | `hatoo/oha` | MIT | 10.831 | đọc mã 2026-11-23 | 30 | Bộ sinh tải HTTP Rust có TUI, đọc nhanh, ghi kết quả vào SQLite. |
| [Artillery](../../30-software-testing-quality/README.md#n2-artillery) | `artilleryio/artillery` | MPL-2.0 (đa số); BUSL-1.1 cho module Azure | 9.138 | đọc mã 2026-11-24 | 30 | Công cụ test tải khai báo bằng YAML (HTTP, WebSocket, Socket.io, gRPC, Playwright) chạy cục bộ hoặc phân tán trên AWS Lambda/Fargate, có plugin `ensure` đặt SLO làm cổng… |
| [web-vitals](../../30-software-testing-quality/README.md#ch-web-vitals) | `GoogleChrome/web-vitals` | Apache-2.0 | 8.729 | đọc tài liệu 2026-11-23 | 30 | Thư viện chính thức đo LCP/INP/CLS ở người dùng thật, build attribution chỉ ra nguyên nhân; |
| [Lighthouse CI](../../13-dev-stack-devops/README.md#ch-lighthouse-ci) | `GoogleChrome/lighthouse-ci` | Apache-2.0 | 7.199 | đọc tài liệu 2026-11-23 | 13 | Bộ công cụ chạy Lighthouse để đo chất lượng trang web trong CI, lưu kết quả và chặn thay đổi làm điểm tụt dưới ngưỡng. |
| [Gatling](../../30-software-testing-quality/README.md#n2-gatling) | `gatling/gatling` | Apache-2.0 (Community); gRPC/MQTT/GraphQL/JDBC dưới Gatling Enterprise Component License | 6.978 | đọc mã 2026-11-24 | 30 | Engine test tải viết dưới dạng mã (Java/Kotlin/Scala/JS/TS), người dùng ảo là thông điệp trên Netty không dùng thread hệ điều hành, sinh báo cáo HTML. |
| [LitmusChaos](../../33-reliability-observability-operations/README.md#n2-litmuschaos) | `litmuschaos/litmus` | Apache-2.0 | 5.764 | đọc tài liệu 2026-11-24 | 33 | Nền tảng chaos engineering CNCF chạy trên Kubernetes: định nghĩa lỗi bằng CRD (ChaosExperiment/ChaosEngine/ChaosResult), kiểm giả thuyết ổn định bằng probe và ra điểm kh… |
| [Web Quality Skills](../../06-ui-ux-design/README.md#ch-web-quality-skills) | `addyosmani/web-quality-skills` | MIT | 3.365 | đọc tài liệu 2026-11-23 | 06 | Bộ skill cho coding agent kiểm chất lượng web: hiệu năng, Core Web Vitals, khả năng tiếp cận, SEO; đo trước rồi mới sửa. |
| [GuideLLM](../../10-local-llm-rag-memory/README.md#nt-guidellm) | `vllm-project/guidellm` | Apache-2.0 | 1.875 | đọc mã 2026-11-23 | 10 | Công cụ benchmark tải cho endpoint LLM, ra phân phối TTFT/ITL và tìm mức tải an toàn theo SLO. |
| [AIPerf](../../10-local-llm-rag-memory/README.md#aiperf) | `ai-dynamo/aiperf` | Apache-2.0 | 994 | đọc mã 2026-11-02 | 10 | Load generator đo TTFT/ITL/throughput; |

## Cổng phát hành & review (`release-gate`, 7)

| Dự án | Repo | License | ★ | Bằng chứng | Mục | Tóm tắt |
|---|---|---|---|---|---|---|
| [Renovate](../../13-dev-stack-devops/README.md#ch-renovate) | `renovatebot/renovate` | AGPL-3.0 | 23.646 | đọc tài liệu 2026-11-23 | 13 | Công cụ tự phát hiện thư viện phụ thuộc đã cũ và mở pull request cập nhật cho nhiều trình quản lý gói. |
| [cz-cli](../../13-dev-stack-devops/README.md#chuyen-cz-cli) | `commitizen/cz-cli` | MIT | 17.502 | đọc tài liệu 2026-11-18 | 13 | Công cụ dòng lệnh nhắc người dùng điền các trường bắt buộc khi commit để thông điệp commit theo quy ước (ví dụ conventional-changelog). |
| [pre-commit](../../13-dev-stack-devops/README.md#ch-pre-commit) | `pre-commit/pre-commit` | MIT | 15.745 | đọc tài liệu 2026-11-23 | 13 | Framework quản lý hook git nhiều ngôn ngữ, tự cài và chạy các bước kiểm tra trước mỗi lần commit. |
| [reviewdog](../../13-dev-stack-devops/README.md#ch-reviewdog) | `reviewdog/reviewdog` | MIT | 9.832 | đọc tài liệu 2026-11-23 | 13 | Kết quả linter → comment review PR; |
| [release-please](../../13-dev-stack-devops/README.md#ch-release-please) | `googleapis/release-please` | Apache-2.0 | 7.914 | đọc tài liệu 2026-11-23 | 13 | Conventional commits → changelog + release PR; |
| [Sloth](../../33-reliability-observability-operations/README.md#sloth-slo-generator) | `slok/sloth` | Apache-2.0 | 2.588 | đọc mã 2026-11-04 | 33 | Công cụ dòng lệnh sinh luật ghi và cảnh báo Prometheus từ định nghĩa SLO, có bước kiểm tra tệp đặc tả. |
| [OpenSSF Best Practices Badge](../../09-engineering-checklists/README.md#ch-openssf-best-practices-badge) | `ossf/best-practices-badge` | MIT | 1.393 | đọc tài liệu 2026-11-23 | 09 | App bestpractices.dev: tiêu chí Baseline 1–3 (64 control sinh từ OSPS 2026-08-28) + Metal passing/silver/gold; |
