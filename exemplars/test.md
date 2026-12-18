<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Chiến lược và mã kiểm thử (5 mẫu)

Mẫu khung test, bộ test và hướng dẫn kiểm thử để agent viết test có giá trị. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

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

## MSW: ma trận test theo môi trường và nhật ký quyết định (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho bộ test của thư viện chạy nhiều môi trường (Node, trình duyệt, Playwright, bộ nhớ, kiểu), với quy ước đặt tên file quyết định nơi test chạy.

[liên kết](https://github.com/mswjs/msw/tree/main/test) · `mswjs/msw` · license: MIT (LICENSE.md đọc trực tiếp, Copyright 2018-present Artem Zakharchenko) · ★ 18.392 (2026-12-18) · đọc mã tại `abc8e470`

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

## Hypothesis: triết lý test coverage 100% và bố cục thư mục test (8/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho cách một thư viện property-based tự kiểm thử: coi mọi bug là bug của bộ test, ép 100% branch coverage làm điểm xuất phát, và có sổ tay chỉ chỗ đặt test.

[liên kết](https://github.com/HypothesisWorks/hypothesis/blob/master/guides/testing-hypothesis.rst) · `HypothesisWorks/hypothesis` · license: MPL-2.0 (LICENSE.txt và hypothesis/LICENSE.txt đọc trực tiếp; copyleft cấp file, không phải OSI-permissive); file vendor/pretty.py riêng BSD; API ghi NOASSERTION · ★ 9.423 (2026-12-18) · đọc mã tại `446ed4f0`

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
