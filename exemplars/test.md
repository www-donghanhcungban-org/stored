<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Chiến lược và mã kiểm thử (16 mẫu)

Mẫu khung test, bộ test và hướng dẫn kiểm thử để agent viết test có giá trị. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Playwright: bố cục test, quy tắc một khía cạnh một test, ranh giới DEPS (10/10)

**Là khuôn chuẩn cho:** Khuôn chỉ dẫn agent chọn thư mục test theo fixture cần dùng và viết test hồi quy không có setup thủ công.

[liên kết](https://github.com/microsoft/playwright/blob/41a99d723a042d28b14f413bf5c13fea2d487f71/AGENTS.md) · `microsoft/playwright` · license: Apache-2.0 · ★ 102.824 (2026-12-18) · đọc mã tại `41a99d72`

Hồ sơ đầy đủ trong kho: [playwright](../11-browser-computer-use-sandbox/README.md#playwright).

**Vì sao hay:**

- AGENTS.md có bảng thư mục test (page, library, playwright-test, mcp) với cột import và fixture chính, kèm một Decision rule chọn thư mục theo việc test cần browser/context hay chỉ page + server.
- Luật phạm vi test cụ thể: "One aspect, one test", và chỉ gộp assertion khi cùng use case và không cần dựng thêm trang.
- tests/page/pageTest.ts chọn bản cài đặt test theo biến PWPAGE\_IMPL (android, electron, webkit-webview), nên cùng một file spec chạy trên nhiều nền tảng.
- Ranh giới import được máy kiểm: AGENTS.md nói có từ 52 file DEPS.list trở lên (đếm trong clone: 51), ví dụ packages/playwright-core/src/client/DEPS.list liệt kê rõ cái được import, gồm @protocol/\*\*.
- Test hồi quy gắn annotation loại issue và cấm beforeAll/afterAll/http.createServer; dùng fixture server.setRoute và page.setContent.

**Học được:**

- Lập bảng thư mục test: thư mục nào, import gì, fixture nào, kiểm gì, kèm một câu quy tắc chọn.
- Mỗi test một khía cạnh; chỉ gộp assertion khi không cần dựng lại trạng thái.
- Test hồi quy gắn link issue bằng annotation, dựng trạng thái qua fixture, không tự mở server.
- Khai báo ranh giới import trong file DEPS.list gần mã và cho lint cưỡng chế.

**Cách áp dụng:** Đọc AGENTS.md mục Test Directories and Fixtures và Regression tests, rồi tests/page/pageTest.ts. Bắt chước ở dự án có nhiều tầng test dùng chung fixture.

**Tránh/giới hạn:** Phần Language đầu AGENTS.md là sở thích giao tiếp riêng; không sao chép. Số DEPS.list trong clone là 51 so với "52+" ghi trong tài liệu (có thể lệch bản). Chưa chạy flint hay test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `tests/page/pageTest.ts`, `packages/playwright-core/src/client/DEPS.list`.

Nguồn ghim: [AGENTS.md](<https://github.com/microsoft/playwright/blob/41a99d723a042d28b14f413bf5c13fea2d487f71/AGENTS.md>), [tests/page/pageTest.ts](<https://github.com/microsoft/playwright/blob/41a99d723a042d28b14f413bf5c13fea2d487f71/tests/page/pageTest.ts>), [packages/playwright-core/src/client/DEPS.list](<https://github.com/microsoft/playwright/blob/41a99d723a042d28b14f413bf5c13fea2d487f71/packages/playwright-core/src/client/DEPS.list>).

## Jest: chỉ dẫn agent tách test đơn vị và e2e, cạm bẫy snapshot/Windows (10/10)

**Là khuôn chuẩn cho:** Khuôn chỉ dẫn ghi những cạm bẫy test có thật (snapshot ANSI, đường dẫn Windows, flake) và quy tắc riêng cho e2e.

[liên kết](https://github.com/jestjs/jest/blob/a47fa649a8f20e79f7740d59941e2388cfe89a51/.github/copilot-instructions.md) · `jestjs/jest` · license: MIT · ★ 45.462 (2026-12-18) · đọc mã tại `a47fa649`

Hồ sơ đầy đủ trong kho: [jestjs-jest](../30-software-testing-quality/README.md#anhkysuai-jestjs-jest).

**Vì sao hay:**

- copilot-instructions.md (CLAUDE.md chỉ import nó) nói rõ test đơn vị chạy từ src qua babel-jest còn e2e chạy trên build, nên phải yarn build:js sau khi sửa gói khác.
- Quy tắc e2e kiểm được bằng lint: e2e/\_\_tests\_\_ không dùng jest.mock hay jest.fn mà dùng thư mục fixture; e2e/\_\_tests\_\_/autoRestoreMocks.test.ts đúng khuôn này, chỉ gọi runJest trên fixture và kiểm exitCode.
- Mục cạm bẫy ghi lệnh chính xác cập nhật snapshot có màu: FORCE\_COLOR=1 yarn jest <path> -u, vì chạy thiếu sẽ ghi snapshot sai.
- jest.config.mjs đặt testTimeout 70\_000 và tách tên đường dẫn bị bỏ khỏi test thành danh sách testPathIgnorePatterns dài, mỗi dòng gắn một fixture cụ thể.
- Ghi nhận CI thử lại tối đa 3 lần khi flake, và dặn agent nghi ngờ flake bị retry che khi local đỏ mà CI xanh.

**Học được:**

- Tách rõ test chạy từ nguồn và test chạy từ bản build; nêu bước build bắt buộc.
- Ghi lệnh chính xác, kèm biến môi trường, cho việc dễ sai như cập nhật snapshot.
- Cấm mock trong lớp e2e và ép bằng lint; dùng fixture thật.
- Ghi hành vi CI (retry, ma trận hệ điều hành) vào chỉ dẫn để agent đọc đúng tín hiệu xanh/đỏ.

**Cách áp dụng:** Đọc .github/copilot-instructions.md mục Testing và Test gotchas, rồi e2e/Utils.ts và một file trong e2e/\_\_tests\_\_. Áp cho monorepo vừa có test đơn vị vừa có test chạy CLI.

**Tránh/giới hạn:** Các quy tắc lint (graceful-fs, sort-keys, header Meta) là luật riêng của Jest, không áp nguyên. Chưa chạy yarn nào. Không sao chép logo/nhãn hiệu Jest.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `.github/copilot-instructions.md`, `CLAUDE.md`, `jest.config.mjs`, `e2e/__tests__/autoRestoreMocks.test.ts`, `e2e/Utils.ts`.

Nguồn ghim: [.github/copilot-instructions.md](<https://github.com/jestjs/jest/blob/a47fa649a8f20e79f7740d59941e2388cfe89a51/.github/copilot-instructions.md>), [CLAUDE.md](<https://github.com/jestjs/jest/blob/a47fa649a8f20e79f7740d59941e2388cfe89a51/CLAUDE.md>), [jest.config.mjs](<https://github.com/jestjs/jest/blob/a47fa649a8f20e79f7740d59941e2388cfe89a51/jest.config.mjs>), [e2e/\_\_tests\_\_/autoRestoreMocks.test.ts](<https://github.com/jestjs/jest/blob/a47fa649a8f20e79f7740d59941e2388cfe89a51/e2e/__tests__/autoRestoreMocks.test.ts>), [e2e/Utils.ts](<https://github.com/jestjs/jest/blob/a47fa649a8f20e79f7740d59941e2388cfe89a51/e2e/Utils.ts>).

## GoogleTest: primer assertion fatal/nonfatal và mô hình kỳ vọng của gMock (10/10)

**Là khuôn chuẩn cho:** Khuôn tài liệu và mẫu test C++: ASSERT dừng, EXPECT tiếp tục, kỳ vọng mock dính (sticky) và quy ước ca biên.

[liên kết](https://github.com/google/googletest/blob/784e0bed096412f1ce2e623283478ad0019411a8/docs/primer.md) · `google/googletest` · license: BSD-3-Clause · ★ 39.895 (2026-12-18) · đọc mã tại `784e0bed`

**Vì sao hay:**

- docs/primer.md giải thích cặp ASSERT\_\* (fatal, dừng hàm) và EXPECT\_\* (nonfatal) kèm lý do: ưu tiên EXPECT để báo nhiều lỗi một lượt, ASSERT khi không thể tiếp tục.
- docs/primer.md có mục 'Beware of the Nomenclature' phân biệt Test, Test Case, Test Suite so với thuật ngữ ISTQB, tránh hiểu sai API cũ.
- docs/gmock\_for\_dummies.md dạy từng thành phần kỳ vọng (matcher, cardinality, action) và mục 'All Expectations Are Sticky' bằng câu đố cụ thể với GoTo(0, 0).
- Cùng tài liệu có mục 'Uninteresting Calls': không nói về một phương thức thì gọi nó chỉ cảnh báo, không fail; đổi hành vi bằng NiceMock/StrictMock.
- googletest/samples/sample1\_unittest.cc đặt tên TEST theo ca biên (Negative, Zero, Positive) cho Factorial và IsPrime.

**Học được:**

- Dùng EXPECT mặc định, ASSERT chỉ khi lỗi làm phần còn lại vô nghĩa (con trỏ null, kích thước sai).
- Mock: chỉ ghi kỳ vọng cho phần quan tâm; hiểu thứ tự khớp kỳ vọng (sau thắng trước) trước khi chồng nhiều EXPECT\_CALL.
- Đặt tên test theo ca đầu vào: Negative, Zero, Positive; mỗi ca một test nhỏ.
- Viết tài liệu kèm bảng đối chiếu thuật ngữ khi thư viện đổi tên khái niệm.

**Cách áp dụng:** Đọc docs/primer.md, docs/gmock\_for\_dummies.md rồi googletest/samples/sample1\_unittest.cc. Áp cho bất kỳ dự án C++ cần viết test và mock.

**Tránh/giới hạn:** LICENSE là BSD 3 điều khoản, cần giữ thông báo bản quyền khi sao chép mã mẫu, không dùng tên Google để quảng bá. Chưa đọc hết gmock\_cook\_book.md (4449 dòng).

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `docs/primer.md`, `docs/gmock_for_dummies.md`, `googletest/samples/sample1_unittest.cc`, `docs/gmock_cook_book.md`.

Nguồn ghim: [docs/primer.md](<https://github.com/google/googletest/blob/784e0bed096412f1ce2e623283478ad0019411a8/docs/primer.md>), [docs/gmock\_for\_dummies.md](<https://github.com/google/googletest/blob/784e0bed096412f1ce2e623283478ad0019411a8/docs/gmock_for_dummies.md>), [googletest/samples/sample1\_unittest.cc](<https://github.com/google/googletest/blob/784e0bed096412f1ce2e623283478ad0019411a8/googletest/samples/sample1_unittest.cc>), [docs/gmock\_cook\_book.md](<https://github.com/google/googletest/blob/784e0bed096412f1ce2e623283478ad0019411a8/docs/gmock_cook_book.md>).

## Locust: ví dụ locustfile (kiểm phản hồi, hình dạng tải, dừng theo ngưỡng) (10/10)

**Là khuôn chuẩn cho:** Khuôn viết kịch bản kiểm tải: xác nhận phản hồi có lý do, hình dạng tải theo giai đoạn và dừng khi vượt ngưỡng lỗi.

[liên kết](https://github.com/locustio/locust/blob/95cad0ba06979bcaacdcfd595d3bcc7c0567b601/examples/response_validations.py) · `locustio/locust` · license: MIT · ★ 28.364 (2026-12-18) · đọc mã tại `95cad0ba`

Hồ sơ đầy đủ trong kho: [locustio-locust](../30-software-testing-quality/README.md#anhkysuai-locustio-locust).

**Vì sao hay:**

- examples/response\_validations.py đối chiếu BadUser (không kiểm gì) với GoodUser dùng resp.failure(...) kèm lý do cụ thể cho từng bước, và RescheduleTask để bỏ tác vụ khi có request lỗi.
- examples/custom\_shape/stages.py định nghĩa StagesShape(LoadTestShape): danh sách giai đoạn gồm duration, users, spawn\_rate, hàm tick trả None khi hết giai đoạn.
- examples/stop\_on\_threshold.py chạy greenlet theo dõi fail\_ratio > 0.2 rồi gọi environment.runner.quit(), chỉ trên runner không phải worker.
- AGENTS.md dặn import Locust trước các thư viện khác (để gevent monkey patch), test dùng pytest, ví dụ mới đặt trong examples/.

**Học được:**

- Mỗi request quan trọng cần kiểm nội dung phản hồi, báo lỗi bằng thông điệp cụ thể.
- Mô tả hồ sơ tải thành bảng giai đoạn (thời lượng, số user, tốc độ tăng).
- Đặt ngưỡng dừng tự động theo tỷ lệ lỗi, chỉ ở nút điều phối.
- Ghi quy ước thứ tự import cho thư viện cần monkey patch.

**Cách áp dụng:** Đọc examples/response\_validations.py, examples/custom\_shape/stages.py, examples/stop\_on\_threshold.py, rồi AGENTS.md. Áp khi viết kịch bản kiểm tải cho API.

**Tránh/giới hạn:** Ví dụ dùng host ngoài (google.com) hoặc giả định endpoint; chỉ làm mẫu cấu trúc, không chạy tải vào hệ thống thật. Chưa chạy mã. Không sao chép logo Locust.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `examples/response_validations.py`, `examples/custom_shape/stages.py`, `examples/stop_on_threshold.py`, `AGENTS.md`.

Nguồn ghim: [examples/response\_validations.py](<https://github.com/locustio/locust/blob/95cad0ba06979bcaacdcfd595d3bcc7c0567b601/examples/response_validations.py>), [examples/custom\_shape/stages.py](<https://github.com/locustio/locust/blob/95cad0ba06979bcaacdcfd595d3bcc7c0567b601/examples/custom_shape/stages.py>), [examples/stop\_on\_threshold.py](<https://github.com/locustio/locust/blob/95cad0ba06979bcaacdcfd595d3bcc7c0567b601/examples/stop_on_threshold.py>), [AGENTS.md](<https://github.com/locustio/locust/blob/95cad0ba06979bcaacdcfd595d3bcc7c0567b601/AGENTS.md>).

## testify: một bộ assertion sinh ra nhiều biến thể bằng codegen, cùng suite và mock (10/10)

**Là khuôn chuẩn cho:** Khuôn thư viện assertion Go: giao diện TestingT tối thiểu, bản require sinh từ bản assert, và suite/mock có hook tùy chọn.

[liên kết](https://github.com/stretchr/testify/blob/87a7b9d57689f6579db2da795ab8deeab29cb724/assert/assertions.go) · `stretchr/testify` · license: MIT · ★ 26.258 (2026-12-18) · đọc mã tại `87a7b9d5`

Hồ sơ đầy đủ trong kho: [stretchr-testify](../30-software-testing-quality/README.md#anhkysuai-stretchr-testify).

**Vì sao hay:**

- assert/assertions.go định nghĩa giao diện TestingT nhỏ và tHelper tùy chọn; mọi assertion nhận TestingT nên dùng được với mock của testing.T.
- Bản require không viết tay: require/require.go.tmpl chỉ gọi assert rồi t.FailNow(); \_codegen/main.go sinh file, chạy bằng chỉ thị go:generate trong assertions.go.
- Có bốn lớp sinh (format, forward, require, forward của require) từ cùng một nguồn, nên thêm assertion chỉ cần viết một chỗ.
- suite/interfaces.go tách hook thành nhiều giao diện nhỏ (SetupSubTest, TearDownSubTest...), suite.go chỉ gọi khi suite cài đặt, tránh buộc cài hết.
- mock/mock.go có AssertExpectations(t TestingT), cho phép kiểm mock đã được gọi đúng kỳ vọng mà không phụ thuộc testing.T thật.

**Học được:**

- Cho assertion nhận giao diện hẹp thay vì \*testing.T để tự kiểm thử chính thư viện.
- Biến thể sinh từ mẫu (template) chứ không chép tay, kèm go:generate ở nơi nguồn.
- Hook tùy chọn qua nhiều giao diện một phương thức, kiểm bằng type assertion.
- Mọi lỗi dừng bằng FailNow ở require, tiếp tục ở assert: hai chế độ cho cùng một kiểm tra.

**Cách áp dụng:** Đọc assert/assertions.go (đầu file và Eventually), require/require.go.tmpl, \_codegen/main.go, suite/interfaces.go. Áp cho thư viện kiểm thử hoặc bộ tiện ích test ở ngôn ngữ có sinh mã.

**Tránh/giới hạn:** Chưa chạy go generate. Một số phần suite (stats, parallel) chưa đọc. API kiểu interface{} là của Go cũ; dự án mới nên dùng generic khi có thể.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `assert/assertions.go`, `require/require.go.tmpl`, `_codegen/main.go`, `suite/interfaces.go`, `mock/mock.go`, `assert/assertion_format.go.tmpl`.

Nguồn ghim: [assert/assertions.go](<https://github.com/stretchr/testify/blob/87a7b9d57689f6579db2da795ab8deeab29cb724/assert/assertions.go>), [require/require.go.tmpl](<https://github.com/stretchr/testify/blob/87a7b9d57689f6579db2da795ab8deeab29cb724/require/require.go.tmpl>), [\_codegen/main.go](<https://github.com/stretchr/testify/blob/87a7b9d57689f6579db2da795ab8deeab29cb724/_codegen/main.go>), [suite/interfaces.go](<https://github.com/stretchr/testify/blob/87a7b9d57689f6579db2da795ab8deeab29cb724/suite/interfaces.go>), [mock/mock.go](<https://github.com/stretchr/testify/blob/87a7b9d57689f6579db2da795ab8deeab29cb724/mock/mock.go>), [assert/assertion\_format.go.tmpl](<https://github.com/stretchr/testify/blob/87a7b9d57689f6579db2da795ab8deeab29cb724/assert/assertion_format.go.tmpl>).

## Catch2: baseline approval có chuẩn hóa và test script cho hành vi runner (10/10)

**Là khuôn chuẩn cho:** Khuôn kiểm thử đầu ra reporter bằng file approved.txt, chuẩn hóa phần dao động, cộng test script cho thứ tự ngẫu nhiên.

[liên kết](https://github.com/catchorg/Catch2/blob/d516f21139b479f28b4feb20829e8bb77c602bda/tools/scripts/approvalTests.py) · `catchorg/Catch2` · license: BSL-1.0 (Boost Software License 1.0) · ★ 21.653 (2026-12-18) · đọc mã tại `d516f211`

Hồ sơ đầy đủ trong kho: [catchorg-catch2](../30-software-testing-quality/README.md#anhkysuai-catchorg-catch2).

**Vì sao hay:**

- tools/scripts/approvalTests.py so đầu ra thật của SelfTest với tests/SelfTest/Baselines/\*.approved.txt, trước đó chuẩn hóa số dòng, hex, thời lượng (junitDurationsParser), timestamp, phiên bản.
- tests/CMakeLists.txt chạy SelfTest với --order rand --rng-seed time và có hàng loạt add\_test kiểm --list-tests, --list-tags theo từng reporter (xml, json).
- tests/TestScripts/testRandomOrder.py kiểm tính bất biến: chọn tập con test thì thứ tự tương đối vẫn giữ như khi chạy tất cả, bằng ba lần chạy xml.
- docs/test-cases-and-sections.md định nghĩa thẻ đặc biệt như [!shouldfail] (đảo kết quả: lỡ pass thì fail) và [.] (ẩn khỏi mặc định), dùng được cho ca đang biết lỗi.

**Học được:**

- Với đầu ra văn bản phức tạp, dùng baseline approved + bộ lọc chuẩn hóa phần động (đường dẫn, thời gian, địa chỉ).
- Chạy suite ở thứ tự ngẫu nhiên với seed in ra, và có test riêng cho tính tái lập của thứ tự.
- Đánh dấu lỗi đã biết bằng thẻ cho phép fail (mayfail) hoặc đảo (shouldfail) để lỡ được sửa thì phát hiện.
- Kiểm hành vi của runner bằng script ngoài chạy file thực thi.

**Cách áp dụng:** Đọc tools/scripts/approvalTests.py, tests/CMakeLists.txt quanh RunTests, tests/TestScripts/testRandomOrder.py. Áp cho dự án có đầu ra CLI/reporter cần giữ ổn định.

**Tránh/giới hạn:** Chưa chạy bộ test (cần build C++). Boost Software License 1.0 dễ dãi nhưng yêu cầu giữ thông báo khi phát hành mã nguồn; không sao chép tên/logo Catch2.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `tools/scripts/approvalTests.py`, `tests/CMakeLists.txt`, `tests/TestScripts/testRandomOrder.py`, `docs/test-cases-and-sections.md`.

Nguồn ghim: [tools/scripts/approvalTests.py](<https://github.com/catchorg/Catch2/blob/d516f21139b479f28b4feb20829e8bb77c602bda/tools/scripts/approvalTests.py>), [tests/CMakeLists.txt](<https://github.com/catchorg/Catch2/blob/d516f21139b479f28b4feb20829e8bb77c602bda/tests/CMakeLists.txt>), [tests/TestScripts/testRandomOrder.py](<https://github.com/catchorg/Catch2/blob/d516f21139b479f28b4feb20829e8bb77c602bda/tests/TestScripts/testRandomOrder.py>), [docs/test-cases-and-sections.md](<https://github.com/catchorg/Catch2/blob/d516f21139b479f28b4feb20829e8bb77c602bda/docs/test-cases-and-sections.md>).

## React Testing Library: cô lập test, tự cleanup và chặn console bất ngờ (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho thư viện test giao diện: tự dọn sau mỗi test, kiểm bằng DOM thay vì chi tiết cài đặt, và ép test thất bại khi có console.error/warn không được khai báo.

[liên kết](https://github.com/testing-library/react-testing-library) · `testing-library/react-testing-library` · license: MIT (LICENSE đọc trực tiếp, Copyright 2017-Present Kent C. Dodds) · ★ 19.713 (2026-12-18) · đọc mã tại `20ce75f2`

**Vì sao hay:**

- src/index.js tự đăng ký afterEach(cleanup) khi runner hỗ trợ, có lối thoát qua biến RTL\_SKIP\_AUTO\_CLEANUP hoặc import 'pure'; src/\_\_tests\_\_/auto-cleanup.js kiểm hành vi này bằng hai test liên tiếp: test thứ hai khẳng định document.body rỗng.
- tests/failOnUnexpectedConsoleCalls.js vá console.error/warn, gom stack, rồi ném lỗi ở afterEach nếu test không khai báo cảnh báo; thông báo lỗi hướng dẫn cách khai báo. Tệp ghi rõ là fork từ React (giấy phép MIT của Facebook).
- jest.config.js đặt coverageThreshold theo file: src/act-compat branches 90, src/pure branches 95 / functions 88 / lines 92, kèm chú thích vì sao thấp hơn 100 (ma trận React 18 và 19, phần còn lại kiểm bằng codecov).
- src/\_\_tests\_\_/render.js dùng testGateReact18/testGateReact19 để chạy theo phiên bản React và test cả trường hợp portal bằng DOM thật.

**Học được:**

- Dọn trạng thái toàn cục tự động sau mỗi test và cho lối tắt rõ ràng.
- Biến cảnh báo console thành lỗi test, trừ khi test khai báo mong đợi.
- Đặt ngưỡng coverage theo từng file kèm lý do khi không đạt 100%.
- Gác test theo phiên bản thư viện bằng test.skip có điều kiện.

**Cách áp dụng:** Đọc src/index.js, tests/failOnUnexpectedConsoleCalls.js, tests/setup-env.js, jest.config.js rồi src/\_\_tests\_\_/auto-cleanup.js. Bắt chước khi dựng setup test chung cho dự án React hoặc bộ test thư viện có nhiều phiên bản phụ thuộc.

**Tránh/giới hạn:** Phụ thuộc Jest/kcd-scripts và React 18/19; tests/failOnUnexpectedConsoleCalls.js chứa khối giấy phép của Facebook cần giữ nếu sao chép. Chưa chạy test.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `src/index.js`, `tests/failOnUnexpectedConsoleCalls.js`, `tests/setup-env.js`, `jest.config.js`, `src/__tests__/auto-cleanup.js`, `src/__tests__/render.js`.

Nguồn ghim: [LICENSE](<https://github.com/testing-library/react-testing-library/blob/20ce75f2907ca0e5c5a8ae595c0e9a4e368c7800/LICENSE>), [src/index.js](<https://github.com/testing-library/react-testing-library/blob/20ce75f2907ca0e5c5a8ae595c0e9a4e368c7800/src/index.js>), [tests/failOnUnexpectedConsoleCalls.js](<https://github.com/testing-library/react-testing-library/blob/20ce75f2907ca0e5c5a8ae595c0e9a4e368c7800/tests/failOnUnexpectedConsoleCalls.js>), [tests/setup-env.js](<https://github.com/testing-library/react-testing-library/blob/20ce75f2907ca0e5c5a8ae595c0e9a4e368c7800/tests/setup-env.js>), [jest.config.js](<https://github.com/testing-library/react-testing-library/blob/20ce75f2907ca0e5c5a8ae595c0e9a4e368c7800/jest.config.js>), [src/\_\_tests\_\_/auto-cleanup.js](<https://github.com/testing-library/react-testing-library/blob/20ce75f2907ca0e5c5a8ae595c0e9a4e368c7800/src/__tests__/auto-cleanup.js>), [src/\_\_tests\_\_/render.js](<https://github.com/testing-library/react-testing-library/blob/20ce75f2907ca0e5c5a8ae595c0e9a4e368c7800/src/__tests__/render.js>).

## MSW: ma trận test theo môi trường và nhật ký quyết định (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho bộ test của thư viện chạy nhiều môi trường (Node, trình duyệt, Playwright, bộ nhớ, kiểu), với quy ước đặt tên file quyết định nơi test chạy.

[liên kết](https://github.com/mswjs/msw/tree/abc8e47049c033ce4db6f178bbb74a306c50ed05/test) · `mswjs/msw` · license: MIT (LICENSE.md đọc trực tiếp, Copyright 2018-present Artem Zakharchenko) · ★ 18.392 (2026-12-18) · đọc mã tại `abc8e470`

Hồ sơ đầy đủ trong kho: [msw](../30-software-testing-quality/README.md#n2-msw).

**Vì sao hay:**

- test/README.md: hậu tố quyết định môi trường (\*.test.ts chạy Node và Vitest Browser Mode, \*.node.test.ts chỉ Node, \*.browser.test.ts chỉ trình duyệt, \*.pw.test.ts dùng Playwright), thư mục chia theo protocols/ và msw-api/; dưới test/ có 250 file \*.test.ts.
- vitest.config.ts định nghĩa 7 project (unit, node, memory, browser memory, browser, types, e2e) với sequence.groupOrder từ 0 đến 6, test bộ nhớ chạy pool forks với execArgv ['--expose-gc'] và timeout 120\_000.
- test/memory/2735-memory-leak.memory.test.ts đặt tên theo số issue, bắn TOTAL\_REQUESTS = 5\_000 request với độ song song 20 và ghi heap snapshot, biến lỗi rò bộ nhớ thành hồi quy kiểm được.
- decisions/\*.md (4 file) ghi quyết định công khai, ví dụ jest-support.md: không hỗ trợ Jest chính thức và yêu cầu tái hiện ngoài Jest; typescript-versioning.md bắt buộc mỗi phiên bản TS trong dải peer có test tuân thủ.

**Học được:**

- Đặt hậu tố file test theo môi trường chạy và ánh xạ vào project của runner.
- Đặt tên test hồi quy theo số issue; test rò bộ nhớ là một loại test riêng với timeout và cờ riêng.
- Viết quyết định ràng buộc dưới decisions/ để bảo trì viên trỏ vào khi từ chối yêu cầu.
- Kiểm kiểu bằng project 'types' dùng tsc.

**Cách áp dụng:** Đọc test/README.md, vitest.config.ts, một test trong test/memory/ và decisions/jest-support.md. Bắt chước khi tổ chức test cho thư viện chạy cả Node lẫn trình duyệt.

**Tránh/giới hạn:** Cần Playwright/Chromium và nhiều hạ tầng, chưa chạy gì. Cấu hình gắn chặt vào cấu trúc build của MSW (alias mswExports, plugin msw()), không chép nguyên. Logo/ảnh trong media/ là nhãn hiệu, không sao chép.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE.md`, `test/README.md`, `vitest.config.ts`, `test/memory/2735-memory-leak.memory.test.ts`, `decisions/jest-support.md`, `decisions/typescript-versioning.md`.

Nguồn ghim: [LICENSE.md](<https://github.com/mswjs/msw/blob/abc8e47049c033ce4db6f178bbb74a306c50ed05/LICENSE.md>), [test/README.md](<https://github.com/mswjs/msw/blob/abc8e47049c033ce4db6f178bbb74a306c50ed05/test/README.md>), [vitest.config.ts](<https://github.com/mswjs/msw/blob/abc8e47049c033ce4db6f178bbb74a306c50ed05/vitest.config.ts>), [test/memory/2735-memory-leak.memory.test.ts](<https://github.com/mswjs/msw/blob/abc8e47049c033ce4db6f178bbb74a306c50ed05/test/memory/2735-memory-leak.memory.test.ts>), [decisions/jest-support.md](<https://github.com/mswjs/msw/blob/abc8e47049c033ce4db6f178bbb74a306c50ed05/decisions/jest-support.md>), [decisions/typescript-versioning.md](<https://github.com/mswjs/msw/blob/abc8e47049c033ce4db6f178bbb74a306c50ed05/decisions/typescript-versioning.md>).

## Vitest: luật viết test cho agent (AGENTS.md + test-utils) (9/10)

**Là khuôn chuẩn cho:** Khuôn chỉ dẫn agent viết test e2e ổn định: dựng fixture bằng hàm tiện ích, không mock, snapshot thay cho toContain.

[liên kết](https://github.com/vitest-dev/vitest/blob/eb03e649296d7eb08716bb824542d7056e13d74d/AGENTS.md) · `vitest-dev/vitest` · license: MIT · ★ 17.630 (2026-12-18) · đọc mã tại `eb03e649`

Hồ sơ đầy đủ trong kho: [vitest](../30-software-testing-quality/README.md#vitest-factory).

**Vì sao hay:**

- AGENTS.md cấm mock trong test ("No mocking policy") và bắt dùng runInlineTests khi fixture có hơn một file, nên test chạy trên hành vi thật.
- AGENTS.md ghi cụ thể mặc định của runVitest (watch false, maxWorkers 1, reporter verbose); test/test-utils/index.ts có đúng các giá trị đó (maxWorkers ?? 1, reporters: ['verbose']).
- Test e2e song song nên cấm sửa fixture đã commit; ca cần file git đi vào danh sách serialTests trong test/e2e/vitest.config.ts, tách khỏi nhóm chạy song song.
- Thư mục tạm của runInlineTests xóa sau test, chỉ giữ lại khi đặt VITEST\_FS\_CLEANUP=false để gỡ lỗi (test-utils/index.ts).
- ci.yml chạy ma trận suite x hệ điều hành gồm windows-latest nên luật chuẩn hóa dấu gạch chéo có lý do kiểm được.

**Học được:**

- Viết hàm dựng fixture riêng (ghi file tạm, chạy, dọn) rồi bắt agent dùng nó thay vì tự dựng thư mục.
- Ghi mặc định của hàm chạy test vào chỉ dẫn kèm cách ghi đè, để agent không đoán.
- Test song song: cấm sửa fixture chung, gom ca bắt buộc tuần tự vào một danh sách tên riêng.
- Ưu tiên snapshot nội tuyến mang cả lỗi/stack thay cho kiểm chuỗi con; ghi rõ vào chỉ dẫn.

**Cách áp dụng:** Đọc AGENTS.md phần Testing và Writing Reliable Tests, sau đó test/test-utils/index.ts (runVitest, runInlineTests). Áp cho monorepo có nhiều bộ test e2e cần chạy CLI thật.

**Tránh/giới hạn:** Đoạn đầu AGENTS.md là chính sách riêng về PR do AI (cần người duyệt) của dự án; đó là luật dự án, không sao chép. Không sao chép tên thương hiệu. Chưa chạy test nào.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `test/test-utils/index.ts`, `test/e2e/vitest.config.ts`, `.github/workflows/ci.yml`.

Nguồn ghim: [AGENTS.md](<https://github.com/vitest-dev/vitest/blob/eb03e649296d7eb08716bb824542d7056e13d74d/AGENTS.md>), [test/test-utils/index.ts](<https://github.com/vitest-dev/vitest/blob/eb03e649296d7eb08716bb824542d7056e13d74d/test/test-utils/index.ts>), [test/e2e/vitest.config.ts](<https://github.com/vitest-dev/vitest/blob/eb03e649296d7eb08716bb824542d7056e13d74d/test/e2e/vitest.config.ts>), [.github/workflows/ci.yml](<https://github.com/vitest-dev/vitest/blob/eb03e649296d7eb08716bb824542d7056e13d74d/.github/workflows/ci.yml>).

## pytest: cấu hình strict cho chính nó và hướng dẫn bố cục test (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho cấu hình test Python nghiêm ngặt (warning thành lỗi, strict) cùng hướng dẫn bố cục src/tests và ma trận tox.

[liên kết](https://github.com/pytest-dev/pytest) · `pytest-dev/pytest` · license: MIT (LICENSE đọc trực tiếp, Copyright 2004 Holger Krekel and others) · ★ 14.912 (2026-12-18) · đọc mã tại `8b0f1863`

Hồ sơ đầy đủ trong kho: [pytest](../30-software-testing-quality/README.md#pytest-factory).

**Vì sao hay:**

- pyproject.toml mục [tool.pytest] đặt strict = true, filterwarnings đầu tiên là 'error' (mọi warning thành lỗi, ngoại lệ liệt kê kèm chú thích nguồn), testpaths = testing, norecursedirs loại example\_scripts.
- tox.ini yêu cầu tox >= 4 và tox-uv >= 1.25, envlist gồm linting, py310 đến py315, pypy3, các môi trường theo plugin (xdist, twisted, numpy...), doctesting, docs-checklinks.
- .github/workflows/test.yml: permissions: {} ở đầu, concurrency cancel-in-progress: true, job package build và kiểm gói bằng action ghim SHA, ma trận có tên môi trường rõ ràng.
- doc/en/explanation/goodpractices.rst nói dùng virtualenv/uv và cảnh báo không dùng --break-system-packages, mô tả hai bố cục (src/ và tests/ cạnh nhau), khuyến nghị src layout; testing/ có 58 file .py cấp trên và test dùng fixture pytester (testing/test\_skipping.py).

**Học được:**

- Bật strict và biến warning thành lỗi; mỗi ngoại lệ có chú thích lý do.
- Dùng tox với ma trận phiên bản Python và môi trường theo tích hợp.
- Ưu tiên src layout, cài editable và dependency-groups cho dev.
- Kiểm công cụ bằng chính nó (pytester) với mã chạy trong thư mục tạm.

**Cách áp dụng:** Đọc pyproject.toml mục [tool.pytest], tox.ini, .github/workflows/test.yml rồi doc/en/explanation/goodpractices.rst. Bắt chước khi dựng cấu hình pytest/CI cho dự án Python có ma trận phiên bản.

**Tránh/giới hạn:** Cấu hình của pytest tối ưu cho một công cụ test chứ không phải ứng dụng: filterwarnings dài và nhiều ngoại lệ lịch sử không cần chép. Chưa chạy tox/pytest. Repo lớn (43180 KB), chỉ đọc các file nêu.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `pyproject.toml`, `tox.ini`, `.github/workflows/test.yml`, `doc/en/explanation/goodpractices.rst`, `testing/test_skipping.py`.

Nguồn ghim: [LICENSE](<https://github.com/pytest-dev/pytest/blob/8b0f186316f578f82ccc844a5202e94817b1a5ae/LICENSE>), [pyproject.toml](<https://github.com/pytest-dev/pytest/blob/8b0f186316f578f82ccc844a5202e94817b1a5ae/pyproject.toml>), [tox.ini](<https://github.com/pytest-dev/pytest/blob/8b0f186316f578f82ccc844a5202e94817b1a5ae/tox.ini>), [.github/workflows/test.yml](<https://github.com/pytest-dev/pytest/blob/8b0f186316f578f82ccc844a5202e94817b1a5ae/.github/workflows/test.yml>), [doc/en/explanation/goodpractices.rst](<https://github.com/pytest-dev/pytest/blob/8b0f186316f578f82ccc844a5202e94817b1a5ae/doc/en/explanation/goodpractices.rst>), [testing/test\_skipping.py](<https://github.com/pytest-dev/pytest/blob/8b0f186316f578f82ccc844a5202e94817b1a5ae/testing/test_skipping.py>).

## nock: cô lập test HTTP bằng reset toàn cục sau mỗi test (9/10)

**Là khuôn chuẩn cho:** Khuôn test HTTP chạy offline: reset trạng thái mock sau mỗi test, kiểm rò bộ nhớ, dùng tên miền dành riêng cho test.

[liên kết](https://github.com/nock/nock/blob/6a4ef3428b461fb0722fe7a359a9909bc39678c5/tests/setup.js) · `nock/nock` · license: MIT · ★ 13.140 (2026-12-18) · đọc mã tại `6a4ef342`

**Vì sao hay:**

- tests/setup.js đăng ký afterEach toàn cục: restore, abortPendingRequests, cleanAll, enableNetConnect, gỡ listener, sau đó sinon.restore() rồi nock.activate(); comment giải thích vì sao thứ tự này.
- .mocharc.json bật check-leaks và nạp setup.js, nên mọi file test dùng chung dọn dẹp.
- scripts/test-leak.js tạo và xóa 1000 mock, ép gc, ngưỡng tăng heap 2MB, nên rò rỉ bị bắt bằng số đo.
- CONTRIBUTING.md nói mọi test chạy offline, không chạm mạng; tests dùng tên miền example.test (982 lần xuất hiện trong thư mục tests).
- tests/test\_abort.js đi qua vòng đời ClientRequest từ abort sớm đến muộn, kiểm thứ tự sự kiện bằng sinon.spy.

**Học được:**

- Đặt dọn dẹp mock/stub vào một hook toàn cục, không lặp từng file; ghi lý do thứ tự dọn.
- Test mạng không bao giờ ra Internet; dùng tên miền dành riêng (.test).
- Thêm một script đo rò bộ nhớ với ngưỡng cụ thể cho thư viện giữ trạng thái toàn cục.
- Sắp thứ tự test theo vòng đời đối tượng để dễ thấy chỗ thiếu.

**Cách áp dụng:** Đọc tests/setup.js, .mocharc.json, scripts/test-leak.js, rồi tests/test\_abort.js. Áp cho thư viện can thiệp module http/fetch hoặc có trạng thái toàn cục.

**Tránh/giới hạn:** Chưa chạy test hay script. Cặp chai/sinon là lựa chọn của dự án, không bắt buộc. Không sao chép tên thương hiệu nock.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `tests/setup.js`, `.mocharc.json`, `scripts/test-leak.js`, `tests/test_abort.js`, `CONTRIBUTING.md`.

Nguồn ghim: [tests/setup.js](<https://github.com/nock/nock/blob/6a4ef3428b461fb0722fe7a359a9909bc39678c5/tests/setup.js>), [.mocharc.json](<https://github.com/nock/nock/blob/6a4ef3428b461fb0722fe7a359a9909bc39678c5/.mocharc.json>), [scripts/test-leak.js](<https://github.com/nock/nock/blob/6a4ef3428b461fb0722fe7a359a9909bc39678c5/scripts/test-leak.js>), [tests/test\_abort.js](<https://github.com/nock/nock/blob/6a4ef3428b461fb0722fe7a359a9909bc39678c5/tests/test_abort.js>), [CONTRIBUTING.md](<https://github.com/nock/nock/blob/6a4ef3428b461fb0722fe7a359a9909bc39678c5/CONTRIBUTING.md>).

## cucumber-js: kiểm thử chấp nhận bằng feature tự mô tả và bộ CCK (9/10)

**Là khuôn chuẩn cho:** Khuôn acceptance test cho CLI: tạo file trong thư mục tạm, chạy công cụ thật, kiểm trạng thái; cộng bộ tương thích dùng chung.

[liên kết](https://github.com/cucumber/cucumber-js/blob/0369d75277c58194a269cc632ce7c87478e354ac/features/fail_fast.feature) · `cucumber/cucumber-js` · license: MIT · ★ 5.419 (2026-12-18) · đọc mã tại `0369d752`

**Vì sao hay:**

- features/fail\_fast.feature dựng file feature và step bằng bước 'a file named ... with:' rồi 'I run cucumber-js with `--fail-fast`' và kiểm trạng thái skipped; bước nằm trong features/step\_definitions/cli\_steps.ts, file\_steps.ts.
- features/support/hooks.ts tạo thư mục tạm riêng theo tên feature và dòng (tmp/<file>\_<line>), fsExtra.removeSync trước khi chạy, nên các kịch bản độc lập và tái lập.
- cucumber.json bật parallel 3, retry 2 chỉ cho ca gắn retryTagFilter '@flaky', còn lại lỗi là lỗi thật.
- compatibility/cck\_spec.ts chạy bộ compatibility-kit dùng chung, có danh sách UNSUPPORTED ghi lý do từng mục bỏ qua.

**Học được:**

- Test CLI bằng kịch bản chạy lệnh thật trong thư mục tạm dựng từ file ghi sẵn.
- Chỉ cho retry các ca gắn thẻ flaky, không retry toàn bộ.
- Dùng bộ tương thích chung để kiểm nhiều triển khai cùng đặc tả, và ghi lý do mọi ca bỏ qua.
- Cô lập mỗi kịch bản bằng thư mục tạm theo tên.

**Cách áp dụng:** Đọc features/fail\_fast.feature, features/step\_definitions/cli\_steps.ts, features/support/hooks.ts, cucumber.json, compatibility/cck\_spec.ts. Áp cho CLI hoặc công cụ có đầu ra cần kiểm bằng kịch bản.

**Tránh/giới hạn:** Chưa chạy bộ test. Bộ CCK là gói riêng (@cucumber/compatibility-kit), chưa đọc nội dung. Không sao chép logo/tên Cucumber.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `features/fail_fast.feature`, `features/step_definitions/cli_steps.ts`, `features/step_definitions/file_steps.ts`, `features/support/hooks.ts`, `cucumber.json`, `compatibility/cck_spec.ts`.

Nguồn ghim: [features/fail\_fast.feature](<https://github.com/cucumber/cucumber-js/blob/0369d75277c58194a269cc632ce7c87478e354ac/features/fail_fast.feature>), [features/step\_definitions/cli\_steps.ts](<https://github.com/cucumber/cucumber-js/blob/0369d75277c58194a269cc632ce7c87478e354ac/features/step_definitions/cli_steps.ts>), [features/step\_definitions/file\_steps.ts](<https://github.com/cucumber/cucumber-js/blob/0369d75277c58194a269cc632ce7c87478e354ac/features/step_definitions/file_steps.ts>), [features/support/hooks.ts](<https://github.com/cucumber/cucumber-js/blob/0369d75277c58194a269cc632ce7c87478e354ac/features/support/hooks.ts>), [cucumber.json](<https://github.com/cucumber/cucumber-js/blob/0369d75277c58194a269cc632ce7c87478e354ac/cucumber.json>), [compatibility/cck\_spec.ts](<https://github.com/cucumber/cucumber-js/blob/0369d75277c58194a269cc632ce7c87478e354ac/compatibility/cck_spec.ts>).

## StrykerJS: tự chạy mutation testing, cấu hình chung và e2e có snapshot điểm (9/10)

**Là khuôn chuẩn cho:** Khuôn cấu hình mutation testing dùng chung cho monorepo, chạy tăng dần trong CI và kiểm e2e bằng snapshot số liệu.

[liên kết](https://github.com/stryker-mutator/stryker-js/blob/e2c69b1387be02ca72bfa5516c055bb6c07c659e/stryker.parent.conf.json) · `stryker-mutator/stryker-js` · license: Apache-2.0 · ★ 3.523 (2026-12-18) · đọc mã tại `e2c69b13`

Hồ sơ đầy đủ trong kho: [strykerjs](../13-dev-stack-devops/README.md#ch-strykerjs).

**Vì sao hay:**

- stryker.parent.conf.json đặt coverageAnalysis: perTest, ignoreStatic: true, checker typescript; mỗi gói (packages/core/stryker.conf.js) đọc file cha rồi chỉ ghi đè tên module dashboard.
- .github/workflows/ci.yml có job incremental\_mutation\_test chạy test:mutation:incremental sau khi tải báo cáo cũ, nên chỉ đột biến phần thay đổi.
- Workflow mutation-testing.yml chia theo nhóm gói qua lerna --scope với --concurrency thấp, vì tốn tài nguyên.
- e2e/test/command/verify/verify.js kiểm 'should report 64% mutation score' qua snapshot, rồi xác nhận log không có ERROR hay WARN.
- CONTRIBUTING.md hướng dẫn tự chạy Stryker lên Stryker từ thư mục gói.

**Học được:**

- Giữ một cấu hình mutation chung ở gốc, gói con chỉ ghi đè phần riêng.
- Chạy incremental trong CI, chạy đầy đủ theo lịch, chia theo nhóm gói.
- Kiểm e2e bằng điểm số đột biến dạng snapshot để phát hiện suy giảm chất lượng test.
- Tắt ignoreStatic để tránh đột biến tĩnh tốn kém khi không cần.

**Cách áp dụng:** Đọc stryker.parent.conf.json, packages/core/stryker.conf.js, .github/workflows/ci.yml, e2e/test/command/verify/verify.js. Áp khi muốn đo độ mạnh test bằng mutation trong monorepo TypeScript.

**Tránh/giới hạn:** Dashboard cần STRYKER\_DASHBOARD\_API\_KEY (bí mật, không chép). Chưa chạy Stryker. Logo ảnh trong repo là tài sản thương hiệu, không sao chép.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `stryker.parent.conf.json`, `packages/core/stryker.conf.js`, `.github/workflows/ci.yml`, `.github/workflows/mutation-testing.yml`, `e2e/test/command/verify/verify.js`, `CONTRIBUTING.md`.

Nguồn ghim: [stryker.parent.conf.json](<https://github.com/stryker-mutator/stryker-js/blob/e2c69b1387be02ca72bfa5516c055bb6c07c659e/stryker.parent.conf.json>), [packages/core/stryker.conf.js](<https://github.com/stryker-mutator/stryker-js/blob/e2c69b1387be02ca72bfa5516c055bb6c07c659e/packages/core/stryker.conf.js>), [.github/workflows/ci.yml](<https://github.com/stryker-mutator/stryker-js/blob/e2c69b1387be02ca72bfa5516c055bb6c07c659e/.github/workflows/ci.yml>), [.github/workflows/mutation-testing.yml](<https://github.com/stryker-mutator/stryker-js/blob/e2c69b1387be02ca72bfa5516c055bb6c07c659e/.github/workflows/mutation-testing.yml>), [e2e/test/command/verify/verify.js](<https://github.com/stryker-mutator/stryker-js/blob/e2c69b1387be02ca72bfa5516c055bb6c07c659e/e2e/test/command/verify/verify.js>), [CONTRIBUTING.md](<https://github.com/stryker-mutator/stryker-js/blob/e2c69b1387be02ca72bfa5516c055bb6c07c659e/CONTRIBUTING.md>).

## DOM Testing Library: thứ tự ưu tiên query được mã hóa thành gợi ý (9/10)

**Là khuôn chuẩn cho:** Khuôn biến nguyên tắc 'truy vấn như người dùng' thành mã: query theo role trước, test id sau cùng, và gợi ý khi viết sai.

[liên kết](https://github.com/testing-library/dom-testing-library/blob/6049cc0bc7cf2201625c476c95fa6299d0e2fa8b/src/suggestions.js) · `testing-library/dom-testing-library` · license: MIT · ★ 3.350 (2026-12-18) · đọc mã tại `6049cc0b`

**Vì sao hay:**

- src/suggestions.js xếp thứ tự thử query cố định: Role, rồi LabelText, PlaceholderText, Text, DisplayValue, AltText, Title, và TestId cuối cùng; mỗi bước qua canSuggest.
- Tùy chọn throwSuggestions trong src/config.ts mặc định false (opt in), tức công cụ gợi ý nhưng không ép.
- Lỗi getBy thất bại in cây DOM rút gọn và gắn error.name = 'TestingLibraryElementError', giúp người/agent sửa query mà không cần chạy lại.
- jest.config.js chia hai project (dom và node) và gom mã kiểm thử vào src/\_\_tests\_\_ và src/\_\_node\_tests\_\_, tách ca cần môi trường DOM khỏi ca chỉ cần Node.
- src/\_\_tests\_\_/suggestions.js kiểm cả ca 'không gợi ý' (ví dụ script, style, query cho ra phần tử khác), chứ không chỉ ca gợi ý được.

**Học được:**

- Ưu tiên query theo ngữ nghĩa người dùng thấy (role, label, text), test id là phương án cuối.
- Cho lỗi thất bại mang đủ ngữ cảnh (DOM đã rút gọn, tên lỗi riêng) để sửa ngay.
- Công cụ gợi ý tính năng tốt hơn nên tắt mặc định, cho bật bằng cấu hình.
- Test các ca không nên gợi ý để tránh gợi ý sai.

**Cách áp dụng:** Đọc src/suggestions.js rồi src/config.ts và src/\_\_tests\_\_/suggestions.js. Bắt chước thứ tự ưu tiên khi viết hướng dẫn chọn selector cho agent làm test UI.

**Tránh/giới hạn:** Chỉ đọc mã nguồn; tài liệu người dùng của dự án nằm ngoài repo này nên chưa kiểm. Không sao chép logo Testing Library hay hình con bạch tuộc.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/suggestions.js`, `src/config.ts`, `src/__tests__/suggestions.js`, `jest.config.js`.

Nguồn ghim: [src/suggestions.js](<https://github.com/testing-library/dom-testing-library/blob/6049cc0bc7cf2201625c476c95fa6299d0e2fa8b/src/suggestions.js>), [src/config.ts](<https://github.com/testing-library/dom-testing-library/blob/6049cc0bc7cf2201625c476c95fa6299d0e2fa8b/src/config.ts>), [src/\_\_tests\_\_/suggestions.js](<https://github.com/testing-library/dom-testing-library/blob/6049cc0bc7cf2201625c476c95fa6299d0e2fa8b/src/__tests__/suggestions.js>), [jest.config.js](<https://github.com/testing-library/dom-testing-library/blob/6049cc0bc7cf2201625c476c95fa6299d0e2fa8b/jest.config.js>).

## JavaScript Testing Best Practices: bộ 50 thực hành kiểm thử (8/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho cách viết hướng dẫn thực hành tốt: mỗi nguyên tắc có Do, Otherwise và ví dụ mã, gom theo phần backend, frontend, đo hiệu quả, CI.

[liên kết](https://github.com/goldbergyoni/javascript-testing-best-practices) · `goldbergyoni/javascript-testing-best-practices` · license: MIT (LICENSE đọc trực tiếp, Copyright 2019 Yoni Goldberg); package.json ghi ISC, không khớp · ★ 24.619 (2026-12-18) · đọc tài liệu tại `63a2bb07`

**Vì sao hay:**

- readme.md 2159 dòng với 50 mục đánh số (đếm '## ⚪'), chia Section 0 đến 5: Golden Rule, anatomy, backend, frontend, đo hiệu quả, CI.
- Mỗi mục cùng khuôn: 'Do' nêu hành động, 'Otherwise' nêu hậu quả cụ thể, ví dụ mã trong <details>, mục Credits; ví dụ mục 1.1 yêu cầu tên test gồm 3 phần (đối tượng, kịch bản, kết quả mong đợi).
- Mục 2.12 liệt kê 5 loại kết quả cần test (response, trạng thái mới, gọi ngoài, hàng đợi, quan sát được) và mục 4.1 đặt ngưỡng coverage quanh 80% với cách đặt ngưỡng theo thành phần.
- Luật vàng (mục 0) đặt tiêu chí chung: test phải ngắn, phẳng, hiểu ngay, cho phép bỏ bớt test để giữ đơn giản.

**Học được:**

- Viết tên test thành 3 phần; cấu trúc AAA; kiểm hành vi nhìn thấy từ ngoài (black-box).
- Cô lập phụ thuộc ở mức mạng (HTTP interceptor) thay vì mock mã; truy vấn phần tử theo thuộc tính ổn định.
- Đặt ngưỡng coverage hợp lý và bổ sung mutation testing để đo hiệu quả.
- Mỗi nguyên tắc viết kèm hậu quả nếu bỏ qua.

**Cách áp dụng:** Đọc Section 0, mục 1.1-1.5, 2.12 và Section 4 trong readme.md. Bắt chước khi soạn bộ quy ước test cho dự án JS/Node hoặc viết file chỉ dẫn test cho agent.

**Tránh/giới hạn:** Chỉ có tài liệu, index.js gần như rỗng (chú thích 'This is a book for now'), nên không có mã chạy được; ví dụ dùng Mocha/Jest/Nock đời cũ, lần push cuối 2024-06-27 theo probe. Không khớp license: LICENSE là MIT nhưng package.json ghi ISC. Hình trong assets/ và các bản dịch (readme-\*.md) chưa kiểm quyền, không sao chép.

Điểm: nổi tiếng 3/3 · chất lượng 1/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `readme.md`, `package.json`, `index.js`.

Nguồn ghim: [LICENSE](<https://github.com/goldbergyoni/javascript-testing-best-practices/blob/63a2bb07bb718d0a34a9c1249ef0df9b1266dad8/LICENSE>), [readme.md](<https://github.com/goldbergyoni/javascript-testing-best-practices/blob/63a2bb07bb718d0a34a9c1249ef0df9b1266dad8/readme.md>), [package.json](<https://github.com/goldbergyoni/javascript-testing-best-practices/blob/63a2bb07bb718d0a34a9c1249ef0df9b1266dad8/package.json>), [index.js](<https://github.com/goldbergyoni/javascript-testing-best-practices/blob/63a2bb07bb718d0a34a9c1249ef0df9b1266dad8/index.js>).

## Hypothesis: triết lý test coverage 100% và bố cục thư mục test (8/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho cách một thư viện property-based tự kiểm thử: coi mọi bug là bug của bộ test, ép 100% branch coverage làm điểm xuất phát, và có sổ tay chỉ chỗ đặt test.

[liên kết](https://github.com/HypothesisWorks/hypothesis/blob/446ed4f00e18c003aeb0883e8d507e3bf7bfaedc/guides/testing-hypothesis.rst) · `HypothesisWorks/hypothesis` · license: MPL-2.0 (LICENSE.txt và hypothesis/LICENSE.txt đọc trực tiếp; copyleft cấp file, không phải OSI-permissive); file vendor/pretty.py riêng BSD; API ghi NOASSERTION · ★ 9.423 (2026-12-18) · đọc mã tại `446ed4f0`

Hồ sơ đầy đủ trong kho: [hypothesis](../30-software-testing-quality/README.md#hypothesis-factory).

**Vì sao hay:**

- guides/testing-hypothesis.rst (55 dòng) nêu thái độ: lỗi thư viện cũng là lỗi bộ test; yêu cầu 100% branch coverage 'as a starting point'; CI chạy format, import order, lint, mypy để người review khỏi soi lỗi cú pháp.
- hypothesis/pyproject.toml bật branch = true và fail\_under = 100, kèm chú thích cho từng ngoại lệ omit.
- hypothesis/tests/README.md hướng dẫn theo tình huống: tăng coverage vào cover/, test nặng vào nocover/, test cần phụ thuộc tuỳ chọn vào thư mục cùng tên; hiện cover/ có 113 mục và nocover/ có 70 mục.
- guides/strategies-that-shrink.rst (264 dòng) giải thích thiết kế để rút gọn ví dụ tốt (shrink từ dưới lên), kèm ca nghiên cứu theo số issue.

**Học được:**

- Biến mỗi bug đã sửa thành test hồi quy và ép ngưỡng coverage trong cấu hình, không chỉ trong tài liệu.
- Tách test nhanh phải đủ coverage (cover/) khỏi test đắt (nocover/).
- Viết sổ tay 'đặt test ở đâu' dạng tình huống cho người mới.
- Dùng property-based test cho đầu vào lớn và để công cụ tự rút gọn.

**Cách áp dụng:** Đọc guides/testing-hypothesis.rst, hypothesis/tests/README.md và phần coverage trong hypothesis/pyproject.toml. Bắt chước khi đặt chính sách test và bố cục thư mục cho thư viện Python.

**Tránh/giới hạn:** License tầng dưới: phần lớn là MPL-2.0 (copyleft theo từng file, sửa file MPL phải công bố file đó); hypothesis/src/hypothesis/vendor/pretty.py ghi riêng ':license: BSD License' (Armin Ronacher); LICENSE.txt còn nói mã mượn từ dự án khác giữ license gốc. brand/ (logo chuồn chuồn) là nhãn hiệu, không sao chép. Probe/API ghi NOASSERTION. Chưa chạy bộ test; 100% là cấu hình đọc được, chưa tự đo.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `LICENSE.txt`, `hypothesis/LICENSE.txt`, `guides/testing-hypothesis.rst`, `guides/strategies-that-shrink.rst`, `hypothesis/tests/README.md`, `hypothesis/pyproject.toml`, `hypothesis/src/hypothesis/vendor/pretty.py`.

Nguồn ghim: [LICENSE.txt](<https://github.com/HypothesisWorks/hypothesis/blob/446ed4f00e18c003aeb0883e8d507e3bf7bfaedc/LICENSE.txt>), [hypothesis/LICENSE.txt](<https://github.com/HypothesisWorks/hypothesis/blob/446ed4f00e18c003aeb0883e8d507e3bf7bfaedc/hypothesis/LICENSE.txt>), [guides/testing-hypothesis.rst](<https://github.com/HypothesisWorks/hypothesis/blob/446ed4f00e18c003aeb0883e8d507e3bf7bfaedc/guides/testing-hypothesis.rst>), [guides/strategies-that-shrink.rst](<https://github.com/HypothesisWorks/hypothesis/blob/446ed4f00e18c003aeb0883e8d507e3bf7bfaedc/guides/strategies-that-shrink.rst>), [hypothesis/tests/README.md](<https://github.com/HypothesisWorks/hypothesis/blob/446ed4f00e18c003aeb0883e8d507e3bf7bfaedc/hypothesis/tests/README.md>), [hypothesis/pyproject.toml](<https://github.com/HypothesisWorks/hypothesis/blob/446ed4f00e18c003aeb0883e8d507e3bf7bfaedc/hypothesis/pyproject.toml>), [hypothesis/src/hypothesis/vendor/pretty.py](<https://github.com/HypothesisWorks/hypothesis/blob/446ed4f00e18c003aeb0883e8d507e3bf7bfaedc/hypothesis/src/hypothesis/vendor/pretty.py>).
