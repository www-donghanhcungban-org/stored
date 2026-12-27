# 10 · Kiểm thử theo từng loại việc

Hạng mục `quality-gate` tách thành 15 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung và câu giao việc nằm ở [trang nhóm 10](10-kiem-thu.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất, hãy đo lại trên dự án của bạn. Công cụ là thứ nên thử trước; kho chưa cài chạy chúng.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Máy bắt trước | [1 Định dạng, lint, kiểu](#1-định-dạng-lint-và-kiểu) · [2 Cổng CI](#2-cổng-ci) |
| Logic | [3 Test đơn vị](#3-test-đơn-vị) · [4 Test theo tính chất](#4-test-theo-tính-chất) · [5 Đo chất lượng test](#5-đo-chất-lượng-của-test) |
| Ghép nối | [6 Test tích hợp](#6-test-tích-hợp) · [7 Hợp đồng API](#7-hợp-đồng-api) · [8 E2E trình duyệt](#8-e2e-trên-trình-duyệt) |
| Giao diện | [9 So ảnh](#9-so-ảnh-giao-diện) · [10 Tiếp cận](#10-kiểm-khả-năng-tiếp-cận) |
| Sức chịu | [11 Kiểm tải](#11-kiểm-tải) · [12 Đo hiệu năng nhỏ](#12-đo-hiệu-năng-đoạn-mã-và-trang) · [13 Tiêm lỗi, fuzz](#13-tiêm-lỗi-và-fuzz) |
| Giữ bộ test khỏe | [14 Test chập chờn](#14-test-chập-chờn) · [15 Kiểm skill, agent](#15-kiểm-skill-và-agent) |

**Thứ tự cho dự án mới:** 1 → 3 → 6 → 2 → 8, rồi 7, 10, 11 khi có người dùng. Dự án cũ chưa có test: bắt đầu ở 8 với 3 luồng quan trọng nhất, rồi thêm test ở chỗ sắp sửa.

## Máy bắt trước

### 1. Định dạng, lint và kiểu

1. **Chuẩn bị:** thống nhất dùng công cụ nào, thôi tranh luận về dấu cách.
2. **Bắt đầu từ:** Python: [astral-sh/ruff](../13-dev-stack-devops/README.md#ch-ruff) và [microsoft/pyright](../13-dev-stack-devops/README.md#ch-pyright). JS/TS: [biomejs/biome](../13-dev-stack-devops/README.md#ch-biome) hoặc [eslint/eslint](../30-software-testing-quality/README.md#anhkysuai-eslint-eslint) với [prettier/prettier](../30-software-testing-quality/README.md#anhkysuai-prettier-prettier). Shell: [koalaman/shellcheck](../30-software-testing-quality/README.md#anhkysuai-koalaman-shellcheck). SQL: [sqlfluff/sqlfluff](../15-ai-for-data/README.md#ch-sqlfluff). CI: [rhysd/actionlint](../13-dev-stack-devops/README.md#ch-actionlint).
3. **Làm:** định dạng toàn repo trong **một** commit riêng → bật luật bắt lỗi thật trước, luật kiểu cách sau → repo cũ thì chốt đường nền, chỉ chặn lỗi mới → thêm luật ranh giới mô-đun bằng [sverweij/dependency-cruiser](../29-software-architecture-api-contracts/README.md#dependency-cruiser-architecture-gates).
4. **Đạt khi:** chạy dưới 30 giây ở máy; 0 cảnh báo, vì cảnh báo không chặn thì không ai đọc.
5. **Bàn giao:** phiên bản công cụ được ghim, cùng cấu hình ở máy và CI.
6. **Theo dõi:** số chỗ tắt luật; mỗi chỗ có lý do.

**Hay hỏng:** bật 500 luật một lúc; máy và CI khác phiên bản; `any` khắp nơi để qua kiểm kiểu.

### 2. Cổng CI

1. **Chuẩn bị:** điều gì hỏng thì không được gộp; mục tiêu thời gian.
2. **Bắt đầu từ:** cổng nhanh ở máy bằng [pre-commit/pre-commit](../13-dev-stack-devops/README.md#ch-pre-commit), cổng đầy đủ ở CI.
3. **Làm:** việc nhanh và hay đỏ chạy trước → chạy song song, cache theo tệp khóa → một mục kiểm tổng hợp làm điều kiện gộp → mỗi cổng có **ca cố tình sai** chứng minh nó chặn.
4. **Đạt khi:** phản hồi đầu tiên dưới 3 phút, toàn bộ dưới 10 phút; công cụ lỗi thì cổng đỏ, không xanh.
5. **Bàn giao:** danh sách cổng, lý do, ai được bỏ qua và ghi lại ở đâu.
6. **Theo dõi:** thời gian p95, tỷ lệ đỏ rồi xanh trên cùng commit.

**Hay hỏng:** bước bị bỏ qua được tính là đạt; `|| true`; "0 test đã chạy" vẫn xanh.

## Logic

### 3. Test đơn vị

1. **Chuẩn bị:** danh sách hành vi, không phải danh sách hàm.
2. **Bắt đầu từ:** [pytest-dev/pytest](../30-software-testing-quality/README.md#pytest-factory), [vitest-dev/vitest](../30-software-testing-quality/README.md#vitest-factory), [stretchr/testify](../30-software-testing-quality/README.md#anhkysuai-stretchr-testify) tùy ngôn ngữ. Tầng này nên [nhiều nhất, nhỏ và nhanh](https://martinfowler.com/articles/practical-test-pyramid.html).
3. **Làm:** tách phần tính toán khỏi phần gọi ngoài → mỗi test một hành vi, tên là câu mô tả → ca biên: rỗng, một, biên, vượt biên, trùng, `null`, múi giờ, chữ có dấu → tiêm đồng hồ và số ngẫu nhiên.
4. **Đạt khi:** cả bộ chạy trong vài giây; đổi cách viết bên trong mà hành vi giữ nguyên thì test vẫn xanh.
5. **Bàn giao:** bảng ca biên của phần khó.
6. **Theo dõi:** test phải sửa mỗi lần tái cấu trúc là test gắn quá chặt.

**Hay hỏng:** giả mọi thứ rồi kiểm chính cái giả; chép công thức của mã vào test; khẳng định "không lỗi" mà không kiểm kết quả.

### 4. Test theo tính chất

1. **Chuẩn bị:** điều luôn đúng với mọi đầu vào: mã hóa rồi giải mã ra bản gốc; tổng các phần bằng tổng; sắp xếp hai lần như một lần.
2. **Bắt đầu từ:** [HypothesisWorks/hypothesis](../30-software-testing-quality/README.md#hypothesis-factory) cho Python, [mặc định thử 100 đầu vào ngẫu nhiên](https://hypothesis.readthedocs.io/en/latest/tutorial/introduction.html). Giao diện: [antithesishq/bombadil](../30-software-testing-quality/README.md#ch-antithesishq-bombadil) tự bấm để tìm chỗ vi phạm, chỉ ở môi trường thử. Tranh chấp đồng thời, thử lại, hàng đợi: mô hình nhỏ bằng [tlaplus/tlaplus](../30-software-testing-quality/README.md#ch-tlaplus).
3. **Làm:** khai miền đầu vào đúng thực tế → viết tính chất → ca hỏng tìm được thì ghi lại thành test cố định → phần có trạng thái: sinh chuỗi thao tác và so với mô hình đơn giản.
4. **Đạt khi:** cài một lỗi biên vào mã thì tính chất bắt được.
5. **Bàn giao:** danh sách tính chất, viết cả bằng lời.
6. **Theo dõi:** chạy nhiều ca hơn trong lịch hằng đêm.

**Hay hỏng:** mô hình TLA+ lệch với mã mà vẫn báo đạt; tính chất lặp lại chính mã; lọc bỏ gần hết đầu vào; coi nó thay được test ví dụ, trong khi tài liệu nói là [bổ sung](https://hypothesis.readthedocs.io/en/latest/).

### 5. Đo chất lượng của test

1. **Chuẩn bị:** phần mã sai là mất tiền; bộ test đang xanh và nhanh.
2. **Bắt đầu từ:** [stryker-mutator/stryker-js](../13-dev-stack-devops/README.md#ch-strykerjs), [boxed/mutmut](../30-software-testing-quality/README.md#n2-mutmut) hoặc [sourcefrog/cargo-mutants](../30-software-testing-quality/README.md#n2-cargo-mutants) trên **một** mô-đun.
3. **Làm:** công cụ sửa mã ở nhiều chỗ, [test đỏ là bắt được, test xanh là để lọt](https://stryker-mutator.io/docs/) → đọc từng chỗ lọt: thiếu test, mã thừa, hay thay đổi vô hại → bổ sung.
4. **Đạt khi:** không còn chỗ lọt nào ở phần tiền và quyền mà không có lời giải thích; điểm chỉ tăng.
5. **Bàn giao:** điểm nền, các chỗ chấp nhận và lý do.
6. **Theo dõi:** chạy trên phần thay đổi của PR; chạy đủ theo lịch.

**Hay hỏng:** đặt mục tiêu 100%; đo cả mã giao diện; coi độ phủ dòng là chất lượng.

## Ghép nối

### 6. Test tích hợp

1. **Chuẩn bị:** các điểm nối: CSDL, hàng đợi, kho tệp, API ngoài.
2. **Bắt đầu từ:** CSDL thật cùng phiên bản với production qua [testcontainers/testcontainers-python](../30-software-testing-quality/README.md#testcontainers-python-factory); API ngoài thì giả ở tầng mạng bằng [mswjs/msw](../30-software-testing-quality/README.md#n2-msw) hoặc [microcks/microcks](../29-software-architecture-api-contracts/README.md#nt-microcks).
3. **Làm:** mỗi test dữ liệu riêng → kiểm migration từ trống và từ bản trước → kiểm ràng buộc, giao dịch, hai yêu cầu đồng thời → ca dịch vụ ngoài chậm, lỗi 500, trả sai dạng.
4. **Đạt khi:** chạy song song và đảo thứ tự vẫn xanh; đổi truy vấn sai thì đỏ.
5. **Bàn giao:** một lệnh dựng môi trường.
6. **Theo dõi:** thời gian; phiên bản CSDL lệch production.

**Hay hỏng:** SQLite thay PostgreSQL; test phụ thuộc dữ liệu test trước để lại; gọi dịch vụ thật trong CI.

### 7. Hợp đồng API

1. **Chuẩn bị:** ai gọi API này, họ dùng trường nào.
2. **Bắt đầu từ:** đặc tả OpenAPI được lint bằng [stoplightio/spectral](../29-software-architecture-api-contracts/README.md#ch-spectral); [oasdiff/oasdiff](../29-software-architecture-api-contracts/README.md#oasdiff-compatibility-gates) bắt thay đổi phá vỡ.
3. **Làm:** sinh ca từ đặc tả bằng [schemathesis/schemathesis](../30-software-testing-quality/README.md#schemathesis-factory) chạy vào máy chủ thật → so đặc tả của PR với nhánh chính → nhiều dịch vụ do nhiều nhóm giữ thì thêm hợp đồng do bên dùng định, [hợp nhất ở môi trường nhiều dịch vụ](https://docs.pact.io/).
4. **Đạt khi:** xóa một trường bắt buộc thì CI đỏ trước khi gộp; máy chủ trả đúng đặc tả, kể cả khi lỗi.
5. **Bàn giao:** đặc tả, chính sách thay đổi phá vỡ.
6. **Theo dõi:** lời gọi vào phiên bản cũ.

**Hay hỏng:** đặc tả viết tay lệch với mã; chỉ kiểm mã 200; thêm giá trị mới vào danh sách đóng mà tưởng là an toàn.

### 8. E2E trên trình duyệt

1. **Chuẩn bị:** 3–10 luồng hỏng là mất tiền; tài khoản và dữ liệu thử tạo bằng API.
2. **Bắt đầu từ:** [microsoft/playwright](../11-browser-computer-use-sandbox/README.md#playwright). Giữ số lượng ít vì tầng này tốn công nuôi.
3. **Làm:** tìm phần tử theo vai trò và nhãn → dùng khẳng định [tự chờ và thử lại](https://playwright.dev/docs/best-practices) → mỗi test tách hẳn kho lưu, cookie, dữ liệu → ghi vết ở lần chạy lại đầu tiên → tệp phiên đăng nhập [không đưa vào git](https://playwright.dev/docs/auth).
4. **Đạt khi:** 20 lần liên tiếp xanh; đỏ thì xem vết là biết vì sao.
5. **Bàn giao:** danh sách luồng, dữ liệu, cách chạy ở máy.
6. **Theo dõi:** thời gian từng luồng, tỷ lệ chập chờn.

**Hay hỏng:** chờ bằng số giây; kiểm mọi quy tắc nhập liệu qua trình duyệt; chuỗi 15 bước mà test sau cần test trước.

## Giao diện

### 9. So ảnh giao diện

1. **Chuẩn bị:** màn ổn định, dữ liệu cố định, giờ cố định, phông đã tải xong.
2. **Bắt đầu từ:** ảnh component trong [storybookjs/storybook](../06-ui-ux-design/README.md#storybook-addon-vitest-factory) trước ảnh cả trang; so bằng Playwright hoặc [mapbox/pixelmatch](../06-ui-ux-design/README.md#ch-pixelmatch).
3. **Làm:** chạy trong cùng một image để phông giống nhau → tắt chuyển động → che vùng thay đổi → chụp 3 bề rộng, sáng và tối → người duyệt khi ảnh gốc đổi.
4. **Đạt khi:** đổi màu một nút thì đỏ; chạy lại 10 lần không báo nhầm.
5. **Bàn giao:** ảnh gốc trong repo hoặc dịch vụ, ai được duyệt.
6. **Theo dõi:** tỷ lệ ảnh gốc bị cập nhật mà không ai xem.

**Hay hỏng:** ảnh gốc tạo trên máy cá nhân; ngưỡng sai khác quá rộng; so ảnh thay cho kiểm chức năng.

### 10. Kiểm khả năng tiếp cận

1. **Chuẩn bị:** mức cần đạt, thường là WCAG 2.2 AA; các luồng chính.
2. **Bắt đầu từ:** [dequelabs/axe-core](../06-ui-ux-design/README.md#ch-axe-core) chạy trong E2E, [jsx-eslint/eslint-plugin-jsx-a11y](../06-ui-ux-design/README.md#ch-eslint-plugin-jsx-a11y) lúc viết mã.
3. **Làm:** máy quét từng **trạng thái**, gồm hộp thoại mở và form lỗi → đi hết bằng bàn phím → thử trình đọc màn hình, tự động một phần bằng [guidepup/guidepup](../06-ui-ux-design/README.md#ux-guidepup) → phóng chữ 200% → [tương phản chữ 4,5:1, vùng chạm 24 × 24 px](https://www.w3.org/WAI/WCAG22/quickref/).
4. **Đạt khi:** 0 lỗi máy, và bảng kiểm tay đủ dòng: đạt, trượt hoặc **chưa kiểm**.
5. **Bàn giao:** bảng tiêu chí, lỗi còn lại, hạn sửa.
6. **Theo dõi:** cổng chặn lỗi mới; thử với người dùng thật mỗi năm.

**Hay hỏng:** điểm 100 của công cụ bị đọc là "đạt WCAG"; chỉ quét trang chủ; gắn tiện ích phủ lên trang thay cho sửa.

## Sức chịu

### 11. Kiểm tải

1. **Chuẩn bị:** mục tiêu bằng số: bao nhiêu người, p95 bao nhiêu, tỷ lệ lỗi; môi trường và dữ liệu giống thật; báo trước cho người vận hành.
2. **Bắt đầu từ:** [bài thử khói tải thấp](https://grafana.com/docs/k6/latest/testing-guides/test-types/) với [grafana/k6](../30-software-testing-quality/README.md#k6-factory) hoặc [locustio/locust](../30-software-testing-quality/README.md#anhkysuai-locustio-locust).
3. **Làm:** tải trung bình 5–60 phút → tải cao → tăng tới gãy để biết giới hạn → tải trung bình nhiều giờ để tìm rò rỉ → tải nhọn. Đặt [ngưỡng để công cụ trả mã lỗi](https://grafana.com/docs/k6/latest/using-k6/thresholds/); với k6, `check` hỏng một mình **không** làm bài thử trượt.
4. **Đạt khi:** biết ba con số: chịu bao nhiêu, gãy ở đâu trước, hồi phục mất bao lâu.
5. **Bàn giao:** kịch bản, cấu hình máy, biểu đồ, chỗ nghẽn.
6. **Theo dõi:** chạy lại trước sự kiện lớn; so với lượng thật.

**Hay hỏng:** máy bắn tải nghẽn trước máy chủ; mọi người dùng ảo xem cùng một sản phẩm nên cache che hết; báo trung bình thay vì p95. Không bắn vào hệ thống của người khác.

### 12. Đo hiệu năng đoạn mã và trang

1. **Chuẩn bị:** câu hỏi cụ thể và mốc hiện tại; máy yên tĩnh.
2. **Bắt đầu từ:** lệnh: [sharkdp/hyperfine](../30-software-testing-quality/README.md#anhkysuai-sharkdp-hyperfine); trang: [GoogleChrome/lighthouse-ci](../13-dev-stack-devops/README.md#ch-lighthouse-ci); React vẽ lại thừa: [aidenybai/react-scan](../30-software-testing-quality/README.md#anhkysuai-aidenybai-react-scan); Android rò bộ nhớ: [square/leakcanary](../30-software-testing-quality/README.md#anhkysuai-square-leakcanary).
3. **Làm:** đo nhiều lần, có làm nóng → ghi hồ sơ để tìm chỗ tốn → đổi **một** thứ → đo lại cùng điều kiện.
4. **Đạt khi:** cải thiện lớn hơn độ dao động; người dùng thật cũng thấy.
5. **Bàn giao:** số trước, số sau, độ lệch, máy đo.
6. **Theo dõi:** ngân sách trong CI, cảnh báo khi vượt.

**Hay hỏng:** tối ưu chỗ chiếm 1% thời gian; so hai lần chạy đơn; đo bản dựng để phát triển.

### 13. Tiêm lỗi và fuzz

1. **Chuẩn bị:** giả thuyết "khi X chết, người dùng vẫn làm được Y"; nút dừng; bắt đầu ở môi trường thử.
2. **Bắt đầu từ:** mạng chậm và đứt bằng [Shopify/toxiproxy](../30-software-testing-quality/README.md#nt-shopify-toxiproxy); trình phân tích dữ liệu lạ: [google/atheris](../30-software-testing-quality/README.md#n2-atheris) hoặc [AFLplusplus/AFLplusplus](../30-software-testing-quality/README.md#n2-aflplusplus); cụm Kubernetes: [chaos-mesh/chaos-mesh](../33-reliability-observability-operations/README.md#n2-chaos-mesh).
3. **Làm:** một lỗi mỗi lần, phạm vi nhỏ → xem thời gian chờ, thử lại, ngắt mạch, cảnh báo có đúng không → sửa → giữ làm test. Fuzz: chạy dài trong máy tách biệt, mọi ca sập thành test hồi quy.
4. **Đạt khi:** giả thuyết đúng, hoặc có việc sửa cụ thể; cảnh báo tới đúng người.
5. **Bàn giao:** kịch bản, kết quả, việc đã sửa.
6. **Theo dõi:** lặp lại hằng quý.

**Hay hỏng:** thử ở production khi chưa có giám sát; fuzz 5 phút rồi kết luận an toàn.

**Cần người quyết:** mọi thí nghiệm trên hệ thống thật.

## Giữ bộ test khỏe

### 14. Test chập chờn

1. **Chuẩn bị:** đếm lần đỏ rồi xanh **trên cùng commit**, theo từng test.
2. **Bắt đầu từ:** 5 test tệ nhất; chúng thường gây phần lớn lần đỏ oan.
3. **Làm:** chạy lặp 100 lần, đảo thứ tự, giảm CPU để tái hiện → tìm nguyên nhân: chờ sai cách, dữ liệu chung, đồng hồ, mạng, thứ tự → sửa gốc → chưa sửa kịp thì tách ra khỏi cổng, **có chủ và hạn**.
4. **Đạt khi:** 100 lần liên tiếp xanh ở điều kiện đã làm nó đỏ.
5. **Bàn giao:** nguyên nhân và hàng rào chống loại đó.
6. **Theo dõi:** tỷ lệ chập chờn toàn bộ; danh sách tách ra không dài thêm.

**Hay hỏng:** tự chạy lại 3 lần cho xanh; tăng thời gian chờ; bỏ qua vĩnh viễn. Đôi khi test đúng và **sản phẩm** mới là thứ chập chờn.

### 15. Kiểm skill và agent

1. **Chuẩn bị:** 10–20 việc thật, môi trường sạch cho mỗi lần chạy, cách chấm bằng mã.
2. **Bắt đầu từ:** [agent-sh/agnix](../20-claude-plugins-ecosystem/README.md#factory-skill-admission-2026-11-04) kiểm cú pháp tệp cấu hình; [mgechev/skillgrade](../20-claude-plugins-ecosystem/README.md#ch-skillgrade) hoặc [UiPath/coder_eval](../20-claude-plugins-ecosystem/README.md#ch-coder-eval) cho kết quả.
3. **Làm:** chạy có và không có skill, mỗi ca vài lần → chấm sản phẩm cuối → thêm ca **không** nên kích hoạt → ghi chi phí.
4. **Đạt khi:** hơn mốc, vượt dao động; không kích hoạt nhầm.
5. **Bàn giao:** bộ ca, kết quả, phiên bản model và skill.
6. **Theo dõi:** chạy lại khi đổi model.

**Hay hỏng:** để model tự chấm bài của nó; kết luận từ một ca đẹp. Đầy đủ hơn: [đánh giá AI theo loại việc](06-danh-gia-chi-tiet.md).

## Nguồn và giới hạn

Playwright, k6, Pact, Stryker, Hypothesis và WCAG đọc ngày 27/12/2026; bài kim tự tháp kiểm thử chỉ đọc nguyên văn phần đầu. Bài của Google về test chập chờn không mở được phần thân, nên mục 14 không dẫn con số nào của họ. Các mốc 30 giây, 3 phút, 100 lần là đề xuất. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo. Chi tiết công cụ: [mục 30](../30-software-testing-quality/README.md).
