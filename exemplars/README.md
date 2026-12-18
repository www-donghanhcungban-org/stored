<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: hay, đẹp, nổi tiếng

282 mẫu cụ thể để agent nhìn vào, học cách làm rồi áp dụng vào dự án của mình (khác với [adoption/](../adoption/README.md): đó là công cụ nên dùng, đây là khuôn nên bắt chước). Mỗi mẫu ghi vì sao hay (có bằng chứng từ file đã đọc), học được gì, cách áp dụng, và điều không được sao chép. Tra bằng thư viện: `stored-kb exemplars --type ui` hoặc `load().exemplars(type="ui")`.

| Loại | Số mẫu | Một số mẫu đầu |
|---|---|---|
| [Giao diện và hệ thiết kế](ui.md) | 19 | shadcn/ui: token ngữ nghĩa + Button cva, Ant Design: seed token, thuật toán dẫn xuất (default/dark/compact) và token theo thành phần, Vuetify: theme composable, defaults theo cây thành phần và biến Sass !default của VBtn, Mantine: biến CSS sinh tự động, Button module CSS, focus và giảm chuyển động |
| [Chỉ dẫn, skill và prompt cho agent](prompt.md) | 24 | AGENTS.md của mattpocock/skills (hợp đồng bảo trì bộ skill), Skill `writing-for-agents` (viết tài liệu cho agent) của mattpocock, Superpowers: skill test-driven-development và verification-before-completion, huggingface/transformers: AGENTS.md chặn PR rác do agent + luật reviewer tự động |
| [Mã và kiến trúc dự án](code.md) | 19 | fastapi: mã ví dụ tài liệu là mã được test, coverage 100% và pytest nghiêm, create-vite (packages/create-vite/template-\*), ripgrep: workspace Rust tách crate thư viện, quy trình phát hành thành văn bản, rich: giao thức render bằng duck typing và cấu hình kiểu strict với uv |
| [Chuyển động, hoạt ảnh và video](motion.md) | 18 | 3b1b/manim (ManimGL): lõi hoạt ảnh tối giản và scene mẫu thực hành, anime.js: hợp đồng hành vi, test xác định và benchmark, Manim Community: Animation API có tài liệu đầy đủ, rate function có kiểu và decorator, Motion (ex Framer Motion): cơ chế animation (spring/tween mặc định, frameloop, reduced motion) |
| [Tài liệu và quy ước viết](docs.md) | 18 | Prometheus: AGENTS.md rút từ review của maintainer + docs/stability.md, Material for MkDocs: bộ tài liệu có ký hiệu chuẩn cho từng thuộc tính, tldr-pages: khuôn trang cheat-sheet và style guide có linter, Google docguide: hướng dẫn viết Markdown, README và tài liệu sống |
| [Thiết kế và đặc tả API](api.md) | 17 | tRPC: bảng mã lỗi một nguồn ánh xạ JSON-RPC, HTTP và retry, OpenAPI Specification: cấu trúc đặc tả theo Object và style guide cho văn bản chuẩn, Microsoft/Azure REST API Guidelines: quy tắc có neo, nhãn DO/SHOULD/MAY và quy trình ngoại lệ, GraphQL spec: STYLE_GUIDE và quy trình RFC theo giai đoạn |
| [CI/CD, phát hành và hạ tầng](ops.md) | 16 | github/gitignore: bộ mẫu .gitignore có luật biên tập và kiểm định dạng, Awesome Compose: khuôn mẫu ứng dụng nhiều dịch vụ bằng Compose, microservices-demo: Kustomize base + components và manifest cứng hóa, actions/checkout: CI chống lệch dist và kiểm e2e bằng script verify |
| [Chiến lược và mã kiểm thử](test.md) | 16 | Playwright: bố cục test, quy tắc một khía cạnh một test, ranh giới DEPS, Jest: chỉ dẫn agent tách test đơn vị và e2e, cạm bẫy snapshot/Windows, GoogleTest: primer assertion fatal/nonfatal và mô hình kỳ vọng của gMock, Locust: ví dụ locustfile (kiểm phản hồi, hình dạng tải, dừng theo ngưỡng) |
| [Dữ liệu, ML và biểu đồ](data.md) | 17 | d3: gói tổng hợp vi mô-đun, test xuất đủ và test liên kết tài liệu, nanoGPT: kịch bản huấn luyện GPT một file, cấu hình bằng biến toàn cục, llm.c dev/cuda: mỗi kernel một file, nhiều phiên bản tăng dần, llm.c: test đối chiếu C với PyTorch từng tensor và từng bước |
| [Bảo mật và chuỗi cung ứng](security.md) | 16 | Trivy secret scanner: quét luồng có chồng lấn, lọc từ khoá Aho-Corasick và allow-rule, Trivy: nguyên tắc dự án + kiểm thử tích hợp bằng golden file, Gitleaks: luật phát hiện bí mật sinh từ Go, bắt buộc có ca đúng/sai, OWASP Cheat Sheet Series: luật viết và luật cho agent AI |
| [Khả năng truy cập](a11y.md) | 15 | Lighthouse: lớp AxeAudit bọc luật axe thành kiểm toán, Radix FocusScope và VisuallyHidden: bẫy focus có ngăn xếp và style ẩn chuẩn, Radix RovingFocusGroup: điều hướng bằng phím mũi tên trong nhóm, Lighthouse: trọng số điểm a11y theo impact/tag và cấu hình axe cố định |
| [Dòng lệnh và giao diện terminal](cli.md) | 16 | fzf: test tương tác TUI qua tmux, bat: kho hồi quy tô màu 162 ngôn ngữ, bat: snapshot test cho mọi tổ hợp --style, fd: mã thoát, NO_COLOR/TTY và bộ test tích hợp trên thư mục tạm |
| [Cơ sở dữ liệu và migration](db.md) | 16 | TypeORM: bộ tiện ích test đa driver (enabledDrivers, dropSchema, reloadTestingDatabases), TypeORM: MigrationExecutor với ba chế độ giao dịch all/each/none và cờ ghi đè từng migration, Drizzle ORM: schema-as-code và suy luận kiểu từ builder, Sequelize: bảng năng lực dialect (DialectSupports) kế thừa và mở rộng theo từng CSDL |
| [Ứng dụng di động](mobile.md) | 13 | expo-haptics: một gói module native hoàn chỉnh (TS + Swift + Kotlin + web), Android architecture-samples: ViewModel + Repository + fake test, react-navigation: bộ kiểm tra kiểu (type test) cho API điều hướng, react-navigation: e2e di động bằng Maestro, chạy lại trên web bằng Playwright |
| [Trò chơi và engine](game.md) | 15 | Bevy: ecs_guide và cách đăng ký ví dụ, raylib — CONVENTIONS.md (quy ước mã C và bố cục tài nguyên game), raylib — mẫu ví dụ một tệp (core_2d_camera.c) và bảng chỉ mục ví dụ, libGDX — ApplicationListener/Gdx và backend headless để test |
| [Quan sát hệ thống và i18n](obs.md) | 12 | zap: Core.Check/Write tách quyết định khỏi ghi và sampler đếm theo (mức, thông điệp), pino: redaction theo đường dẫn, khóa đối tượng không kế thừa và test ca khóa nguy hiểm, node_exporter: registry collector theo cờ CLI và AGENTS.md ghi luật vận hành, zerolog: Event gom từ sync.Pool, giới hạn bộ đệm và các Sampler kết hợp được |
| [Học tập và giáo trình](edu.md) | 15 | TheAlgorithms/Python: mỗi hàm một doctest, luật đóng góp do máy cưỡng chế, ossu/computer-science: giáo trình tự học dạng bảng khoá, thời lượng, tiền đề và trang khoá riêng, trekhleb/javascript-algorithms: bộ ba README, mã, test mỗi thuật toán và ngưỡng coverage, Web-Dev-For-Beginners: manifest bài học điều khiển CI và thư mục your-work/solution |

## Tiêu chí và điểm

Điểm 0-10 = **nổi tiếng** (0-3: sao và mức dùng; chỉ là chỉ báo) + **chất lượng đáng học** (0-3: đã đọc file thấy cách làm chặt chẽ; mục chỉ đọc tài liệu tối đa 1; 3 điểm cần đọc từ 3 file) + **áp dụng được** (0-2) + **quyền dùng** (0-2: license dễ dãi 2, có điều kiện 1, không 0). Chỉ giữ mẫu từ 6 điểm.

## Cách agent dùng

1. Chọn loại mẫu khớp việc, đọc phần **Học được** và **Cách áp dụng**, rồi mở liên kết ghim commit để xem file gốc.
2. Bắt chước quy tắc và cấu trúc, không chép nội dung: đọc mục **Tránh/giới hạn** về license, nhãn hiệu, asset trước khi dùng.
3. Kiểm phiên bản hiện tại của mẫu (đã đổi gì kể từ commit ghi ở đây) trước khi dựa vào chi tiết.

Dữ liệu nguồn: `data/exemplars.json`; kiểm bằng `python3 -I scripts/build_exemplars.py --check`.
