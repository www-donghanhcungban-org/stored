<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: hay, đẹp, nổi tiếng

147 mẫu cụ thể để agent nhìn vào, học cách làm rồi áp dụng vào dự án của mình (khác với [adoption/](../adoption/README.md): đó là công cụ nên dùng, đây là khuôn nên bắt chước). Mỗi mẫu ghi vì sao hay (có bằng chứng từ file đã đọc), học được gì, cách áp dụng, và điều không được sao chép. Tra bằng thư viện: `stored-kb exemplars --type ui` hoặc `load().exemplars(type="ui")`.

| Loại | Số mẫu | Một số mẫu đầu |
|---|---|---|
| [Giao diện và hệ thiết kế](ui.md) | 19 | shadcn/ui: token ngữ nghĩa + Button cva, Ant Design: seed token, thuật toán dẫn xuất (default/dark/compact) và token theo thành phần, Vuetify: theme composable, defaults theo cây thành phần và biến Sass !default của VBtn, Mantine: biến CSS sinh tự động, Button module CSS, focus và giảm chuyển động |
| [Chỉ dẫn, skill và prompt cho agent](prompt.md) | 24 | AGENTS.md của mattpocock/skills (hợp đồng bảo trì bộ skill), Skill `writing-for-agents` (viết tài liệu cho agent) của mattpocock, Superpowers: skill test-driven-development và verification-before-completion, huggingface/transformers: AGENTS.md chặn PR rác do agent + luật reviewer tự động |
| [Mã và kiến trúc dự án](code.md) | 19 | fastapi: mã ví dụ tài liệu là mã được test, coverage 100% và pytest nghiêm, create-vite (packages/create-vite/template-\*), ripgrep: workspace Rust tách crate thư viện, quy trình phát hành thành văn bản, rich: giao thức render bằng duck typing và cấu hình kiểu strict với uv |
| [Chuyển động, hoạt ảnh và video](motion.md) | 18 | 3b1b/manim (ManimGL): lõi hoạt ảnh tối giản và scene mẫu thực hành, anime.js: hợp đồng hành vi, test xác định và benchmark, Manim Community: Animation API có tài liệu đầy đủ, rate function có kiểu và decorator, Motion (ex Framer Motion): cơ chế animation (spring/tween mặc định, frameloop, reduced motion) |
| [Tài liệu và quy ước viết](docs.md) | 9 | Prometheus: AGENTS.md rút từ review của maintainer + docs/stability.md, Material for MkDocs: bộ tài liệu có ký hiệu chuẩn cho từng thuộc tính, tldr-pages: khuôn trang cheat-sheet và style guide có linter, The Rust Book: ví dụ mã tách file, CI chạy test và kiểm link |
| [Thiết kế và đặc tả API](api.md) | 5 | OpenAPI Specification: cấu trúc đặc tả theo Object và style guide cho văn bản chuẩn, Microsoft/Azure REST API Guidelines: quy tắc có neo, nhãn DO/SHOULD/MAY và quy trình ngoại lệ, AsyncAPI spec: đặc tả sự kiện, ví dụ được CI kiểm và quy trình phát hành theo lịch, Zalando RESTful API Guidelines: quy tắc đánh số, mức MUST/SHOULD/MAY |
| [CI/CD, phát hành và hạ tầng](ops.md) | 9 | Awesome Compose: khuôn mẫu ứng dụng nhiều dịch vụ bằng Compose, Changesets: tệp thay đổi theo PR và workflow phát hành bảo mật, GitHub starter-workflows: mẫu workflow CI kèm siêu dữ liệu và validator, release-please: cấu hình manifest cho phát hành bằng Release PR |
| [Chiến lược và mã kiểm thử](test.md) | 5 | React Testing Library: cô lập test, tự cleanup và chặn console bất ngờ, MSW: ma trận test theo môi trường và nhật ký quyết định, pytest: cấu hình strict cho chính nó và hướng dẫn bố cục test, JavaScript Testing Best Practices: bộ 50 thực hành kiểm thử |
| [Dữ liệu, ML và biểu đồ](data.md) | 3 | nanoGPT: kịch bản huấn luyện GPT một file, cấu hình bằng biến toàn cục, micrograd: autograd 94 dòng được kiểm bằng PyTorch làm chuẩn, Observable Plot: test snapshot SVG cho thư viện biểu đồ |
| [Bảo mật và chuỗi cung ứng](security.md) | 7 | Trivy: nguyên tắc dự án + kiểm thử tích hợp bằng golden file, Gitleaks: luật phát hiện bí mật sinh từ Go, bắt buộc có ca đúng/sai, OWASP Cheat Sheet Series: luật viết và luật cho agent AI, TruffleHog: hợp đồng detector bí mật (chỉ để học cách viết) |
| [Khả năng truy cập](a11y.md) | 3 | axe-core: quy tắc khai báo bằng JSON ghép từ các check nhỏ, The A11Y Project: checklist truy cập dựng từ dữ liệu JSON, W3C ARIA Authoring Practices: ví dụ Tabs kèm kiểm thử thuộc tính ARIA |
| [Dòng lệnh và giao diện terminal](cli.md) | 6 | fd: mã thoát, NO_COLOR/TTY và bộ test tích hợp trên thư mục tạm, Textual: kiểm thử TUI bằng Pilot và snapshot, commander.js: lỗi CLI có mã ổn định và exitOverride để kiểm thử, gum: TUI ghép với shell qua stdin/stdout, mã thoát và biến môi trường |
| [Cơ sở dữ liệu và migration](db.md) | 5 | Drizzle ORM: schema-as-code và suy luận kiểu từ builder, golang-migrate: giao ước Driver + bộ test dùng chung, sqlc: test golden-file theo thư mục testdata, Atlas: bộ phân tích lint migration (analyzer + diagnostic có mã) |
| [Ứng dụng di động](mobile.md) | 5 | expo-haptics: một gói module native hoàn chỉnh (TS + Swift + Kotlin + web), Android architecture-samples: ViewModel + Repository + fake test, Now in Android: convention plugin và chia module core/feature api-impl, flutter/samples compass_app: MVVM phân lớp, repository local/remote |
| [Trò chơi và engine](game.md) | 3 | Bevy: ecs_guide và cách đăng ký ví dụ, Phaser: kiến trúc plugin Global/CoreScene/DefaultScene và vòng đời ScenePlugin, Godot demo projects: bộ điều khiển nhân vật 2D platformer |
| [Quan sát hệ thống và i18n](obs.md) | 4 | OpenTelemetry semantic-conventions: chính sách Rego cục bộ có test, MJML: thành phần email khai báo kiểu thuộc tính + validator, OpenTelemetry Demo: telemetry-schema (Weaver registry) kèm luật AGENTS.md, Project Fluent: đặc tả EBNF sinh từ ngữ pháp + fixture ftl/json |
| [Học tập và giáo trình](edu.md) | 3 | Rustlings: bài tập lỗi biên dịch + lời giải có chú thích + info.toml, Generative AI for Beginners: cấu trúc bài học + AGENTS.md cho giáo trình, ML for Beginners: thư mục bài học, quiz kiểm dữ liệu, báo cáo sức khoẻ trung thực |

## Tiêu chí và điểm

Điểm 0-10 = **nổi tiếng** (0-3: sao và mức dùng; chỉ là chỉ báo) + **chất lượng đáng học** (0-3: đã đọc file thấy cách làm chặt chẽ; mục chỉ đọc tài liệu tối đa 1; 3 điểm cần đọc từ 3 file) + **áp dụng được** (0-2) + **quyền dùng** (0-2: license dễ dãi 2, có điều kiện 1, không 0). Chỉ giữ mẫu từ 6 điểm.

## Cách agent dùng

1. Chọn loại mẫu khớp việc, đọc phần **Học được** và **Cách áp dụng**, rồi mở liên kết ghim commit để xem file gốc.
2. Bắt chước quy tắc và cấu trúc, không chép nội dung: đọc mục **Tránh/giới hạn** về license, nhãn hiệu, asset trước khi dùng.
3. Kiểm phiên bản hiện tại của mẫu (đã đổi gì kể từ commit ghi ở đây) trước khi dựa vào chi tiết.

Dữ liệu nguồn: `data/exemplars.json`; kiểm bằng `python3 -I scripts/build_exemplars.py --check`.
