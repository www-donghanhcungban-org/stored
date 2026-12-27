<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Học tập và giáo trình (15 mẫu)

Mẫu giáo trình, bài tập thực hành có cấu trúc để agent dựng tài liệu học. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## TheAlgorithms/Python: mỗi hàm một doctest, luật đóng góp do máy cưỡng chế (10/10)

**Là khuôn chuẩn cho:** Khuôn kho thuật toán giáo dục mà mỗi file là một bài học tự kiểm: type hint đầy đủ, doctest chạy được và luật PR do CI cùng bot cưỡng chế.

[liên kết](https://github.com/TheAlgorithms/Python) · `TheAlgorithms/Python` · license: MIT (LICENSE.md, Copyright TheAlgorithms and contributors) · ★ 226.864 (2026-12-18) · đọc mã tại `9059f70e`

Hồ sơ đầy đủ trong kho: [python](../08-awesome-lists-learning/README.md#6c521-thuật-toán--phỏng-vấn).

**Vì sao hay:**

- AGENTS.md (62 dòng) nói rõ kho ưu tiên sự rõ ràng hơn tối ưu, mỗi hàm cần ít nhất một doctest, mọi tham số và giá trị trả về có type hint, và bot algorithms-keeper đóng PR không tick ô nào.
- pyproject.toml đặt --doctest-modules trong addopts của pytest, nên doctest trong docstring chạy như test thường mà không cần thư mục test riêng.
- searches/binary\_search.py: docstring có :param/:return và các ví dụ ca biên (danh sách rỗng, phần tử trùng lặp, lo/hi tuỳ chỉnh), kèm link tài liệu chuẩn của bisect.
- Một workflow riêng (directory\_writer.yml) chạy scripts/build\_directory\_md.py để sinh DIRECTORY.md (1686 dòng) thay vì viết tay mục lục.

**Học được:**

- Viết ví dụ thành doctest trong docstring: người học đọc được và CI chạy được cùng một nội dung.
- Mỗi file thuật toán gồm mô tả, tham số, ví dụ ca biên và link tham khảo; tên file chữ thường gạch dưới.
- Mục lục sinh bằng script trong CI, không sửa tay.
- Một PR một thuật toán; không đổi code và doctest trong cùng PR.

**Cách áp dụng:** Đọc AGENTS.md rồi pyproject.toml (addopts của pytest, lint.select của ruff), sau đó searches/binary\_search.py làm khuôn từng file. Dùng khi dựng kho thuật toán, bài tập hay ví dụ code có nhiều người đóng góp.

**Tránh/giới hạn:** Là kho giáo dục: không tối ưu hiệu năng, chất lượng từng file không đồng đều vì hàng nghìn file; không chép tên và logo tổ chức. Chưa kiểm hành vi của bot algorithms-keeper (nằm ngoài kho).

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `pyproject.toml`, `searches/binary_search.py`, `.github/workflows/directory_writer.yml`.

Nguồn ghim: [AGENTS.md](<https://github.com/TheAlgorithms/Python/blob/9059f70e80e3be3c987b9e7c20d63f5053b0d440/AGENTS.md>), [pyproject.toml](<https://github.com/TheAlgorithms/Python/blob/9059f70e80e3be3c987b9e7c20d63f5053b0d440/pyproject.toml>), [searches/binary\_search.py](<https://github.com/TheAlgorithms/Python/blob/9059f70e80e3be3c987b9e7c20d63f5053b0d440/searches/binary_search.py>), [.github/workflows/directory\_writer.yml](<https://github.com/TheAlgorithms/Python/blob/9059f70e80e3be3c987b9e7c20d63f5053b0d440/.github/workflows/directory_writer.yml>).

## ossu/computer-science: giáo trình tự học dạng bảng khoá, thời lượng, tiền đề và trang khoá riêng (10/10)

**Là khuôn chuẩn cho:** Khuôn lộ trình tự học dài hạn gồm các khoá miễn phí có sẵn, mỗi khoá ghi thời lượng, cường độ, tiền đề và đối chiếu với chuẩn chương trình.

[liên kết](https://github.com/ossu/computer-science) · `ossu/computer-science` · license: MIT (LICENSE, Copyright 2015-2023 Open Source Society University) · ★ 213.706 (2026-12-18) · đọc mã tại `17275e47`

Hồ sơ đầy đủ trong kho: [computer-science](../08-awesome-lists-learning/README.md#6c519-sách-khóa-học--lộ-trình).

**Vì sao hay:**

- README.md (453 dòng) trình bày bảng Courses | Duration | Effort | Prerequisites | Discussion cho từng nhóm, cùng mục Process: nên học Core CS theo thứ tự, Advanced CS là tự chọn theo chuyên đề.
- Có mục Duration (khoảng 2 năm với 20 giờ mỗi tuần) và Cost (nhiều khoá miễn phí, có thể tốn phí chấm bài) nói thẳng chi phí.
- coursepages/ostep/README.md đưa hai hướng Base (khoảng 80 giờ, 8 tuần) và Extended (hơn 200 giờ), liệt kê link sách, bài tập, kho nghiệm.
- CURRICULAR\_GUIDELINES.md đối chiếu lộ trình với báo cáo CS2013 của ACM/IEEE và ghi rằng khuyến nghị vẫn được đánh giá theo CS2013 dù CS2023 đã ra.

**Học được:**

- Mỗi khoá trong lộ trình có thời lượng, cường độ và tiền đề rõ để người học tự lập kế hoạch.
- Cho hai mức Base và Extended cho khoá cần độ sâu khác nhau.
- Đối chiếu lộ trình với một chuẩn ngoài và nói rõ phiên bản chuẩn đang dùng.
- Nói rõ chi phí và chính sách nội dung (không đăng bài giải nếu khoá cấm).

**Cách áp dụng:** Đọc README.md (phần Process, Duration, bảng Core CS), coursepages/ostep/README.md và CURRICULAR\_GUIDELINES.md. Dùng khi soạn lộ trình học hay chương trình đào tạo tự học.

**Tránh/giới hạn:** Repo chỉ trỏ tới khoá của bên thứ ba; mỗi khoá có license và điều khoản riêng, không chép nội dung khoá. Link ngoài có thể chết, chưa kiểm. Giấy phép MIT áp lên phần tài liệu của OSSU, không áp lên khoá được liên kết.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `README.md`, `coursepages/ostep/README.md`, `CURRICULAR_GUIDELINES.md`.

Nguồn ghim: [README.md](<https://github.com/ossu/computer-science/blob/17275e47f3279992637d35383e6ac103f153d56e/README.md>), [coursepages/ostep/README.md](<https://github.com/ossu/computer-science/blob/17275e47f3279992637d35383e6ac103f153d56e/coursepages/ostep/README.md>), [CURRICULAR\_GUIDELINES.md](<https://github.com/ossu/computer-science/blob/17275e47f3279992637d35383e6ac103f153d56e/CURRICULAR_GUIDELINES.md>).

## trekhleb/javascript-algorithms: bộ ba README, mã, test mỗi thuật toán và ngưỡng coverage (10/10)

**Là khuôn chuẩn cho:** Khuôn thư mục một thuật toán gồm README giải thích, file cài đặt có chú thích từng bước và test, được khoá bằng ngưỡng coverage trong jest.

[liên kết](https://github.com/trekhleb/javascript-algorithms) · `trekhleb/javascript-algorithms` · license: MIT (LICENSE) · ★ 196.782 (2026-12-18) · đọc mã tại `85293e3e`

Hồ sơ đầy đủ trong kho: [javascript-algorithms](../08-awesome-lists-learning/README.md#6c521-thuật-toán--phỏng-vấn).

**Vì sao hay:**

- src/algorithms/search/binary-search có đúng ba phần: README.md (định nghĩa, độ phức tạp O(log(n)), tham khảo), binarySearch.js và \_\_test\_\_/binarySearch.test.js.
- binarySearch.js chú thích gần như từng dòng bằng ngôn ngữ thường và dùng Comparator chung để cùng hàm chạy cho số lẫn đối tượng.
- binarySearch.test.js kiểm mảng rỗng, một phần tử, hai đầu mảng, giá trị không có, và mảng đối tượng có comparator.
- jest.config.js đặt coverageThreshold toàn cục: statements 100, branches 95, functions 100, lines 100; README gắn nhãn B (Beginner) hoặc A (Advanced) cho từng mục.

**Học được:**

- Mỗi khái niệm một thư mục tự chứa: README lý thuyết, mã, thư mục test.
- Chú thích mã theo mạch suy nghĩ của người học, không chỉ mô tả cú pháp.
- Đặt ngưỡng coverage cao cho kho học để ví dụ không chứa nhánh chưa kiểm.
- Gắn nhãn độ khó cạnh mỗi mục trong mục lục.

**Cách áp dụng:** Đọc src/algorithms/search/binary-search (3 file), rồi jest.config.js và README gốc phần nhãn B/A. Áp dụng cho kho ví dụ hoặc giáo trình lập trình bằng JS/TS.

**Tránh/giới hạn:** README gốc có hàng chục bản dịch tự duy trì không đồng bộ; một số README thuật toán chỉ chép định nghĩa Wikipedia, đừng bắt chước phần đó. Ảnh trong assets và link video là của bên thứ ba.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/algorithms/search/binary-search/binarySearch.js`, `src/algorithms/search/binary-search/__test__/binarySearch.test.js`, `src/algorithms/search/binary-search/README.md`, `jest.config.js`, `README.md`.

Nguồn ghim: [src/algorithms/search/binary-search/binarySearch.js](<https://github.com/trekhleb/javascript-algorithms/blob/85293e3e2b88f4d2ce330d956b139cf628aa1e82/src/algorithms/search/binary-search/binarySearch.js>), [src/algorithms/search/binary-search/\_\_test\_\_/binarySearch.test.js](<https://github.com/trekhleb/javascript-algorithms/blob/85293e3e2b88f4d2ce330d956b139cf628aa1e82/src/algorithms/search/binary-search/__test__/binarySearch.test.js>), [src/algorithms/search/binary-search/README.md](<https://github.com/trekhleb/javascript-algorithms/blob/85293e3e2b88f4d2ce330d956b139cf628aa1e82/src/algorithms/search/binary-search/README.md>), [jest.config.js](<https://github.com/trekhleb/javascript-algorithms/blob/85293e3e2b88f4d2ce330d956b139cf628aa1e82/jest.config.js>), [README.md](<https://github.com/trekhleb/javascript-algorithms/blob/85293e3e2b88f4d2ce330d956b139cf628aa1e82/README.md>).

## Web-Dev-For-Beginners: manifest bài học điều khiển CI và thư mục your-work/solution (10/10)

**Là khuôn chuẩn cho:** Khuôn giáo trình lập trình theo dự án trong đó một file manifest quyết định mỗi bài chạy kiểm tra nào, và AGENTS.md dặn agent sửa nguồn thật thay vì bản dịch sinh tự động.

[liên kết](https://github.com/microsoft/Web-Dev-For-Beginners) · `microsoft/Web-Dev-For-Beginners` · license: MIT (LICENSE, Copyright Microsoft Corporation) · ★ 97.340 (2026-12-18) · đọc mã tại `7e700814`

Hồ sơ đầy đủ trong kho: [web-dev-for-beginners](../08-awesome-lists-learning/README.md#6c519-sách-khóa-học--lộ-trình).

**Vì sao hay:**

- tests/lessons.json (44 dòng) liệt kê mỗi bài với id, path, type (content, static, extension, node-api, python...) và spec; workflow lesson-ci.yml đọc file này để chọn bước chạy.
- tests/README.md mục Add a test for a new lesson kèm bảng type -> bước cài, lint, build, unit test, test trình duyệt; bài thuần nội dung chỉ chạy lint markdown và kiểm link.
- AGENTS.md (33 dòng): chỉ sửa bản tiếng Anh, không sửa translations/ sinh tự động, thư mục your-work/ có thể cố ý chưa hoàn chỉnh, không commit khoá, dùng echo server cục bộ thay gọi LLM thật.
- lesson-template/README.md cố định khung bài: video, câu hỏi trước bài, Topic, Knowledge Check, Challenge, Post-lecture quiz, Review & Self Study và assignment.md.

**Học được:**

- Khai báo bài học trong một manifest máy đọc được và để CI suy ra việc cần chạy từ đó.
- Chia mỗi dự án thành starter, your-work (chưa xong) và solution để người học có đường tự làm.
- Cho bài tập AI dùng echo server cục bộ để học và test không cần khoá, gọi thật chỉ khi chọn.
- AGENTS.md ghi rõ phần nào sinh tự động không được sửa tay.

**Cách áp dụng:** Đọc AGENTS.md, tests/lessons.json rồi tests/README.md; sao chép cấu trúc manifest cho khoá học nhiều dự án con. Dùng lesson-template làm khung bài mới.

**Tránh/giới hạn:** Repo rất lớn (hàng nghìn file dịch, ảnh); không sao chép sketchnote, ảnh, logo Microsoft hay nhãn hiệu. Chưa chạy workflow nên chưa kiểm cách lesson-ci.yml dùng manifest ngoài mô tả trong README.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `tests/lessons.json`, `tests/README.md`, `lesson-template/README.md`.

Nguồn ghim: [AGENTS.md](<https://github.com/microsoft/Web-Dev-For-Beginners/blob/7e700814d51ec0ad2fad6e17283db404c1130733/AGENTS.md>), [tests/lessons.json](<https://github.com/microsoft/Web-Dev-For-Beginners/blob/7e700814d51ec0ad2fad6e17283db404c1130733/tests/lessons.json>), [tests/README.md](<https://github.com/microsoft/Web-Dev-For-Beginners/blob/7e700814d51ec0ad2fad6e17283db404c1130733/tests/README.md>), [lesson-template/README.md](<https://github.com/microsoft/Web-Dev-For-Beginners/blob/7e700814d51ec0ad2fad6e17283db404c1130733/lesson-template/README.md>).

## AI-For-Beginners: AGENTS.md nhãn bằng chứng chạy notebook và quy tắc mô hình còn hỗ trợ (10/10)

**Là khuôn chuẩn cho:** Khuôn AGENTS.md cho giáo trình có notebook: mọi kiểm tra phải gắn một trong bốn nhãn bằng chứng, và có bộ chạy notebook lưu báo cáo tái lập được.

[liên kết](https://github.com/microsoft/AI-For-Beginners) · `microsoft/AI-For-Beginners` · license: MIT (LICENSE, Copyright Microsoft Corporation) · ★ 72.002 (2026-12-18) · đọc mã tại `46ee499a`

Hồ sơ đầy đủ trong kho: [ai-for-beginners](../08-awesome-lists-learning/README.md#6c512-học-ai--machine-learning).

**Vì sao hay:**

- AGENTS.md (238 dòng) định nghĩa bốn nhãn EXECUTED-FULL, EXECUTED-SMOKE, STATIC-ONLY, NOT RUN, mỗi nhãn có định nghĩa riêng và cấm trình bày nhãn này như nhãn khác.
- Cùng file cấm mô hình đã deprecated/legacy/preview trong mẫu và bài tập, kèm ngày xem lại cuối (2026-12-12) và luật: nguồn có ngày mới hơn thì thắng.
- etc/notebook-tests/README.md mô tả runner chạy notebook với kernel mới, lưu bản đã chạy cùng báo cáo JSON ra ngoài thư mục nguồn, và notebook thiếu thì lỗi rõ ràng thay vì bị bỏ qua.
- study\_guide.md có bảng chọn lộ trình theo người học (người mới, ít thời gian, đã biết ML, không GPU, chọn TF hay PyTorch).

**Học được:**

- Bắt agent ghi nhãn cho mọi kiểm tra: chạy đủ, chạy mẫu, chỉ đọc, hay chưa chạy.
- Ghi ngày xem xét cuối và quy tắc nguồn mới thắng cho tài liệu có phụ thuộc dịch vụ thay đổi.
- Lưu đầu ra notebook ở thư mục bằng chứng ngoài nguồn kèm revision và môi trường.
- Viết study guide theo tình huống người học thay vì chỉ liệt kê bài.

**Cách áp dụng:** Đọc phần Evidence và Models must be current trong AGENTS.md, rồi etc/notebook-tests/README.md. Áp dụng cho khoá học hay kho notebook cần chứng minh ví dụ còn chạy.

**Tránh/giới hạn:** Quy tắc mô hình có ngày nên sẽ lỗi thời; không chép tên mô hình cụ thể. Chưa chạy run\_notebooks.py. Không dùng sketchnote hay ảnh Microsoft.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `study_guide.md`, `etc/notebook-tests/README.md`.

Nguồn ghim: [AGENTS.md](<https://github.com/microsoft/AI-For-Beginners/blob/46ee499a1a394a39e0dede586361d477fa982d25/AGENTS.md>), [study\_guide.md](<https://github.com/microsoft/AI-For-Beginners/blob/46ee499a1a394a39e0dede586361d477fa982d25/study_guide.md>), [etc/notebook-tests/README.md](<https://github.com/microsoft/AI-For-Beginners/blob/46ee499a1a394a39e0dede586361d477fa982d25/etc/notebook-tests/README.md>).

## Rustlings: bài tập lỗi biên dịch + lời giải có chú thích + info.toml (10/10)

**Là khuôn chuẩn cho:** Khuôn bài tập lập trình tự học: một tệp lỗi có dấu TODO, một tệp lời giải giải thích, một bản ghi metadata kèm gợi ý.

[liên kết](https://github.com/rust-lang/rustlings/blob/e636ebeffee74f77b0bb1d6efa6e3f530447fa51/CONTRIBUTING.md) · `rust-lang/rustlings` · license: MIT (LICENSE đã đọc) · ★ 65.082 (2026-12-18) · đọc mã tại `e636ebef`

Hồ sơ đầy đủ trong kho: [rust-lang-rustlings](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-rust-lang-rustlings).

**Vì sao hay:**

- Thấy đúng 95 tệp .rs trong exercises/ (25 thư mục chủ đề 00\_intro..24\_async), 95 tệp trong solutions/ và 95 khối [[exercises]] trong info.toml: ba nơi khớp 1-1.
- exercises/06\_move\_semantics/move\_semantics2.rs chứa lỗi biên dịch trong test kèm một dòng `// TODO:` nêu mục tiêu; solutions/ cùng tên sửa lỗi bằng clone và có chú thích giải thích lý do.
- info.toml mỗi bài có name, dir, hint nhiều dòng, và cờ test = false/skip\_check\_unsolved cho trường hợp riêng; có format\_version = 1 và welcome/final message.
- CONTRIBUTING.md quy trình thêm bài 5 bước (đặt tên, README chủ đề trỏ sách, TODO, lời giải có chú thích, metadata) và Chính sách dùng LLM (ghi rõ cấm sinh mô tả PR).
- tests/integration\_tests.rs có các ca run\_compilation\_success/failure, run\_test\_success/failure, hint, init: bản thân công cụ chạy bài có test.

**Học được:**

- Mỗi bài = đề lỗi + lời giải có chú thích + metadata gợi ý, giữ khớp số lượng.
- Một dòng TODO định vị chỗ học viên phải sửa.
- Gợi ý trong metadata chỉ trỏ tài liệu, không lộ đáp án.
- README chủ đề liên kết sách giáo trình, nêu nguồn gốc bài.

**Cách áp dụng:** Đọc CONTRIBUTING.md (Adding An Exercise), một cặp exercises/06\_move\_semantics/move\_semantics2.rs với solutions/ cùng tên, rồi info.toml. Bắt chước cho khoá học thực hành bất kỳ ngôn ngữ nào.

**Tránh/giới hạn:** Một số bài chuyển thể từ tác giả khác (README 06\_move\_semantics ghi nguồn pnkfelix): giữ ghi công. Tên/logo Rust và hình cua là nhãn hiệu, không sao chép. Chưa chạy công cụ hoặc test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `CONTRIBUTING.md`, `info.toml`, `exercises/06_move_semantics/move_semantics2.rs`, `solutions/06_move_semantics/move_semantics2.rs`, `exercises/06_move_semantics/README.md`, `tests/integration_tests.rs`.

Nguồn ghim: [CONTRIBUTING.md](<https://github.com/rust-lang/rustlings/blob/e636ebeffee74f77b0bb1d6efa6e3f530447fa51/CONTRIBUTING.md>), [info.toml](<https://github.com/rust-lang/rustlings/blob/e636ebeffee74f77b0bb1d6efa6e3f530447fa51/info.toml>), [exercises/06\_move\_semantics/move\_semantics2.rs](<https://github.com/rust-lang/rustlings/blob/e636ebeffee74f77b0bb1d6efa6e3f530447fa51/exercises/06_move_semantics/move_semantics2.rs>), [solutions/06\_move\_semantics/move\_semantics2.rs](<https://github.com/rust-lang/rustlings/blob/e636ebeffee74f77b0bb1d6efa6e3f530447fa51/solutions/06_move_semantics/move_semantics2.rs>), [tests/integration\_tests.rs](<https://github.com/rust-lang/rustlings/blob/e636ebeffee74f77b0bb1d6efa6e3f530447fa51/tests/integration_tests.rs>).

## donnemartin/system-design-primer: quy trình bốn bước và lời giải mẫu có tính toán công suất (9/10)

**Là khuôn chuẩn cho:** Khuôn dạy thiết kế hệ thống: một quy trình bốn bước cố định áp lên từng bài giải mẫu, có ước lượng số liệu bằng tay.

[liên kết](https://github.com/donnemartin/system-design-primer) · `donnemartin/system-design-primer` · license: CC BY 4.0 (LICENSE.txt) · ★ 380.747 (2026-12-18) · đọc mã tại `ae9bbd7b`

Hồ sơ đầy đủ trong kho: [system-design-primer](../08-awesome-lists-learning/README.md#ch-system-design-primer).

**Vì sao hay:**

- README.md (1839 dòng) định nghĩa Step 1 phạm vi, ràng buộc, giả định; Step 2 thiết kế mức cao; Step 3 thành phần lõi; Step 4 mở rộng, với danh sách câu hỏi cần hỏi lại.
- solutions/system\_design/pastebin/README.md theo đúng bốn bước, tách use case trong và ngoài phạm vi, rồi mục Additional talking points.
- Phần Calculate usage tính từ số cụ thể: mỗi paste khoảng 1.27 KB, 12.7 GB mỗi tháng, 4 lần ghi và 40 lần đọc mỗi giây, kèm bảng quy đổi (1 request mỗi giây là 2.5 triệu mỗi tháng).
- LICENSE.txt ghi CC BY 4.0 và nói quyền của tác giả cá nhân, không thuộc công ty chủ quản.

**Học được:**

- Áp cùng một khung bốn bước cho mọi bài thiết kế để so sánh được.
- Luôn ước lượng dung lượng và lưu lượng từ giả định ghi rõ.
- Tách use case trong và ngoài phạm vi trước khi vẽ.
- Cuối mỗi lời giải liệt kê điểm có thể bàn thêm (cache, bất đồng bộ, bảo mật).

**Cách áp dụng:** Đọc README.md phần bốn bước, rồi solutions/system\_design/pastebin/README.md làm khuôn một bài giải. Dùng khi soạn tài liệu ôn thiết kế hệ thống hay ADR có ước lượng.

**Tránh/giới hạn:** Giấy phép CC BY 4.0 theo LICENSE.txt (API ghi NOASSERTION): phải ghi công; không sao chép hình trong images. Một số con số và công nghệ trong lời giải đã cũ, chưa kiểm.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `README.md`, `solutions/system_design/pastebin/README.md`, `LICENSE.txt`.

Nguồn ghim: [README.md](<https://github.com/donnemartin/system-design-primer/blob/ae9bbd7b02d90b9866215de185217d33f39ab733/README.md>), [solutions/system\_design/pastebin/README.md](<https://github.com/donnemartin/system-design-primer/blob/ae9bbd7b02d90b9866215de185217d33f39ab733/solutions/system_design/pastebin/README.md>), [LICENSE.txt](<https://github.com/donnemartin/system-design-primer/blob/ae9bbd7b02d90b9866215de185217d33f39ab733/LICENSE.txt>).

## Generative AI for Beginners: cấu trúc bài học + AGENTS.md cho giáo trình (9/10)

**Là khuôn chuẩn cho:** Khuôn giáo trình nhiều bài (Learn/Build) với mẫu README bài học cố định, hướng dẫn học và test cho tiện ích dùng chung.

[liên kết](https://github.com/microsoft/generative-ai-for-beginners/blob/899f0de456385848e639b37ec639ad6ea097f97a/AGENTS.md) · `microsoft/generative-ai-for-beginners` · license: MIT (LICENSE đã đọc: Copyright (c) Microsoft Corporation); ảnh/nhãn hiệu chưa kiểm · ★ 125.625 (2026-12-18) · đọc mã tại `899f0de4`

Hồ sơ đầy đủ trong kho: [generative-ai-for-beginners](../08-awesome-lists-learning/README.md#ch-generative-ai-for-beginners).

**Vì sao hay:**

- Có 22 thư mục bài đánh số 00-21; STUDY\_GUIDE.md gán mỗi bài nhãn Learn hoặc Build và đưa 5 lộ trình (Foundations, Build your first apps, Low code, Ship responsibly, Go further) kèm quy trình học 5 bước.
- 04-prompt-engineering-fundamentals/README.md (404 dòng) theo khung cố định: Introduction, Learning Goals, Key Terms, ví dụ, Assignment, Knowledge check, Challenge, Continue Your Learning.
- AGENTS.md (346 dòng) quy ước: ví dụ đơn giản, tự chứa chạy được, đặt tên tiền tố theo nhà cung cấp (aoai-, oai-), liên kết tương đối bắt đầu ./ hoặc ../, ảnh trong ./images, không bắt tay dịch máy.
- tests/ có 5 tệp pytest (test\_api\_utils, test\_env\_utils, test\_input\_validation, test\_model\_requests, test\_scientific\_samples) và AGENTS.md nói rõ chúng dùng giao vận giả, không kiểm dịch vụ thật.
- STUDY\_GUIDE.md dặn đặt khoá trong .env, không commit và không dán vào issue/ảnh chụp.

**Học được:**

- Mỗi bài cùng một khung tiêu đề; nhãn Learn/Build cho người học chọn.
- Có tệp lộ trình theo mục tiêu người học.
- Ghi rõ test nào kiểm được và không kiểm được (không kiểm dịch vụ thật).
- Đặt tên tệp mẫu theo nhà cung cấp để biết cần thiết lập nào.

**Cách áp dụng:** Đọc STUDY\_GUIDE.md, một README bài học (04-prompt-engineering-fundamentals), rồi AGENTS.md mục Code Style/Documentation Guidelines. Bắt chước khung bài và tệp lộ trình cho khoá học nhiều bài.

**Tránh/giới hạn:** AGENTS.md chứa tên model, ngày và phiên bản dịch vụ rất cụ thể (kể cả mô hình 'gpt-6-luna' và các mốc 2026): chưa xác minh, không sao chép. Link Microsoft có ID theo dõi ?WT.mc\_id=, là quy ước riêng của họ. Ảnh, banner, sketchnote và nhãn hiệu Microsoft không được sao chép; chưa kiểm giấy phép từng ảnh. LICENSE gốc là MIT; chưa chạy test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `AGENTS.md`, `STUDY_GUIDE.md`, `04-prompt-engineering-fundamentals/README.md`, `tests/test_input_validation.py`.

Nguồn ghim: [AGENTS.md](<https://github.com/microsoft/generative-ai-for-beginners/blob/899f0de456385848e639b37ec639ad6ea097f97a/AGENTS.md>), [STUDY\_GUIDE.md](<https://github.com/microsoft/generative-ai-for-beginners/blob/899f0de456385848e639b37ec639ad6ea097f97a/STUDY_GUIDE.md>), [04-prompt-engineering-fundamentals/README.md](<https://github.com/microsoft/generative-ai-for-beginners/blob/899f0de456385848e639b37ec639ad6ea097f97a/04-prompt-engineering-fundamentals/README.md>), [tests/test\_input\_validation.py](<https://github.com/microsoft/generative-ai-for-beginners/blob/899f0de456385848e639b37ec639ad6ea097f97a/tests/test_input_validation.py>).

## ML for Beginners: thư mục bài học, quiz kiểm dữ liệu, báo cáo sức khoẻ trung thực (9/10)

**Là khuôn chuẩn cho:** Khuôn giáo trình ML: mỗi bài một thư mục chuẩn (README, notebook, solution, assignment, quiz), có quy tắc cho agent và báo cáo kiểm kê sạch lỗi.

[liên kết](https://github.com/microsoft/ML-For-Beginners/blob/85988824debace5f01a9fef79f1f5cb9f862f81a/AGENTS.md) · `microsoft/ML-For-Beginners` · license: MIT (LICENSE gốc đã đọc: Copyright (c) Microsoft Corporation); quiz-app/LICENSE MIT riêng (2020 Arpan Adhikari); ảnh/dataset chưa kiểm · ★ 92.898 (2026-12-18) · đọc mã tại `85988824`

Hồ sơ đầy đủ trong kho: [ml-for-beginners](../08-awesome-lists-learning/README.md#6c512-học-ai--machine-learning).

**Vì sao hay:**

- AGENTS.md (141 dòng) mô tả thư mục bài chuẩn: README.md, notebook.ipynb, solution/ (Python và R), assignment.md, images/; cấm sửa translations/ do công cụ dịch sinh; giữ ID quiz, số bài, tên dataset ổn định.
- Quy tắc nội dung: giữ đoạn mã trong README giống notebook/solution, đặt random\_state, bắt buộc xoá traceback khỏi output, dùng API hiện hành (gymnasium, không np.float).
- 2-Regression/1-Tools/README.md theo khung: quiz trước bài, mục tiêu, bài thực hành, Challenge, quiz sau bài, Review & Self Study, Assignment.
- quiz-app/tests/quizzes.test.mjs kiểm dữ liệu quiz: id 1..52 đủ, mỗi bài 3 câu, mỗi câu đúng một đáp án đúng.
- REVIEW\_REPORT.md tự đánh giá 5/10 tạm thời, ghi '51 notebooks: 20 passed, 22 failed, 9 blocked' và danh sách rủi ro còn lại; for-teachers.md hướng dẫn dùng GitHub Classroom.

**Học được:**

- Chuẩn hoá thư mục bài học và tên tệp; ghi luật 'không đụng vào vùng sinh tự động'.
- Test dữ liệu quiz bằng bất biến (đủ ID, một đáp án đúng).
- Công khai báo cáo kiểm kê với số đo chạy được, kể cả số lỗi.
- Có tệp riêng cho giáo viên.

**Cách áp dụng:** Đọc AGENTS.md, một README bài (2-Regression/1-Tools), quiz-app/tests/quizzes.test.mjs, rồi REVIEW\_REPORT.md. Bắt chước cho giáo trình có notebook/quiz cần rà soát định kỳ.

**Tránh/giới hạn:** Không sao chép sketchnote (tác giả ngoài, ví dụ Tomomi Imura) và hình ảnh. quiz-app có LICENSE riêng (MIT, Copyright 2020 Arpan Adhikari). Dữ liệu bài có thể lệ thuộc nguồn ngoài (Kaggle) với điều kiện riêng. Số kiểm kê trong REVIEW\_REPORT.md là tuyên bố của repo → chưa tự đo. Không đọc thư mục translations theo luật của AGENTS.md; chưa chạy test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `AGENTS.md`, `for-teachers.md`, `2-Regression/1-Tools/README.md`, `quiz-app/tests/quizzes.test.mjs`, `REVIEW_REPORT.md`.

Nguồn ghim: [AGENTS.md](<https://github.com/microsoft/ML-For-Beginners/blob/85988824debace5f01a9fef79f1f5cb9f862f81a/AGENTS.md>), [for-teachers.md](<https://github.com/microsoft/ML-For-Beginners/blob/85988824debace5f01a9fef79f1f5cb9f862f81a/for-teachers.md>), [2-Regression/1-Tools/README.md](<https://github.com/microsoft/ML-For-Beginners/blob/85988824debace5f01a9fef79f1f5cb9f862f81a/2-Regression/1-Tools/README.md>), [quiz-app/tests/quizzes.test.mjs](<https://github.com/microsoft/ML-For-Beginners/blob/85988824debace5f01a9fef79f1f5cb9f862f81a/quiz-app/tests/quizzes.test.mjs>), [REVIEW\_REPORT.md](<https://github.com/microsoft/ML-For-Beginners/blob/85988824debace5f01a9fef79f1f5cb9f862f81a/REVIEW_REPORT.md>).

## d2l-ai/d2l-en: sách tương tác viết bằng Markdown chạy được, một nguồn nhiều framework (9/10)

**Là khuôn chuẩn cho:** Khuôn sách giáo khoa lập trình mà mỗi mục là file Markdown thực thi được, một mã nguồn nhiều framework, kèm style guide thống nhất thuật ngữ.

[liên kết](https://github.com/d2l-ai/d2l-en) · `d2l-ai/d2l-en` · license: CC BY-SA 4.0 cho văn bản (LICENSE) và MIT-0 cho mã mẫu (LICENSE-SAMPLECODE; config.ini ghi CC-BY-SA-4.0 and MIT-0) · ★ 30.202 (2026-12-18) · đọc mã tại `23d7a5ae`

Hồ sơ đầy đủ trong kho: [dive-into-deep-learning](../08-awesome-lists-learning/README.md#learning-prerequisites-evidence).

**Vì sao hay:**

- chapter\_linear-regression/linear-regression-scratch.md dùng khối %%tab mxnet, pytorch, tensorflow, jax cho cùng một đoạn và đầu file có tab.interact\_select để chọn framework.
- STYLE\_GUIDE.md (183 dòng) quy định mỗi mục nhất quán cấu trúc (Summary, Exercises), thuật ngữ cố định (function không phải method, weight, bias, label) và cách ghi tham chiếu, hình, URL.
- config.ini (223 dòng) khai báo notebooks = \*.md \*/\*.md, danh sách resources, các file loại trừ khỏi build, và bản quyền Licensed under CC-BY-SA-4.0 and MIT-0.
- Mục có :label:, :numref:, ## Exercises và liên kết thảo luận; STYLE\_GUIDE.md mục Edit and Test Code in One Framework nói cách kích hoạt từng framework khi sửa.

**Học được:**

- Viết bài thành Markdown chạy được thành notebook, một nguồn cho nhiều framework.
- Chốt thuật ngữ và cấu trúc mục (Summary, Exercises) trong style guide.
- Dùng nhãn và numref để tham chiếu chéo thay vì số cố định.
- Cho phép sửa với một framework rồi kích hoạt lại tất cả trước khi đẩy.

**Cách áp dụng:** Đọc STYLE\_GUIDE.md, config.ini rồi một mục mẫu như chapter\_linear-regression/linear-regression-scratch.md. Áp dụng khi viết sách hay khoá học có mã chạy được cho nhiều thư viện.

**Tránh/giới hạn:** Văn bản CC BY-SA 4.0 (ghi công, chia sẻ tương tự); mã mẫu theo LICENSE-SAMPLECODE kiểu MIT-0. Không sao chép hình trong img hay nội dung chương. Cần công cụ d2lbook, chưa chạy build. Repo lần đẩy cuối 2024-08.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `STYLE_GUIDE.md`, `config.ini`, `chapter_linear-regression/linear-regression-scratch.md`, `LICENSE`.

Nguồn ghim: [STYLE\_GUIDE.md](<https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/STYLE_GUIDE.md>), [config.ini](<https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/config.ini>), [chapter\_linear-regression/linear-regression-scratch.md](<https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/chapter_linear-regression/linear-regression-scratch.md>), [LICENSE](<https://github.com/d2l-ai/d2l-en/blob/23d7a5aecceee57d1292c56e90cce307f183bb0a/LICENSE>).

## karpathy/nn-zero-to-hero: notebook theo bài giảng, mỗi bước đối chiếu gradient tự viết với autograd (9/10)

**Là khuôn chuẩn cho:** Khuôn dạy mạng nơ-ron bằng cách tự viết từ đầu rồi đối chiếu từng đạo hàm với kết quả của framework.

[liên kết](https://github.com/karpathy/nn-zero-to-hero) · `karpathy/nn-zero-to-hero` · license: MIT (LICENSE, Copyright 2022 Andrej Karpathy) · ★ 26.577 (2026-12-18) · đọc mã tại `73c3fcc7`

Hồ sơ đầy đủ trong kho: [nn-zero-to-hero](../08-awesome-lists-learning/README.md#ch-nn-zero-to-hero).

**Vì sao hay:**

- README.md liệt kê từng bài kèm video, thư mục notebook và repo mã đi kèm (micrograd, makemore), nói rõ kiến thức đầu vào và mỗi bài có bộ bài tập trong mô tả video.
- makemore\_part4\_backprop.ipynb định nghĩa hàm cmp(s, dt, t) in ra exact, approximate và maxdiff so với t.grad của PyTorch, rồi dùng nó sau mỗi dòng đạo hàm tay.
- Cùng notebook có bốn bài tập tăng dần: backprop thủ công toàn bộ, cross\_entropy gộp một bước, batchnorm gộp một bước, ráp lại thành mô hình hoàn chỉnh.
- Series đi từ micrograd tới makemore 5 phần, mỗi phần một notebook nối tiếp phần trước.

**Học được:**

- Viết lại thành phần từ đầu, sau mỗi bước đối chiếu bằng hàm so sánh số (maxdiff) với bản chuẩn.
- Chia bài giảng thành notebook nối tiếp, phần sau mở rộng cùng một mô hình.
- Đặt bài tập cuối bài là bản gộp hiệu quả của phần vừa viết thủ công.
- Nêu kiến thức đầu vào ngay đầu mỗi bài.

**Cách áp dụng:** Đọc README.md rồi lectures/makemore/makemore\_part4\_backprop.ipynb, tìm hàm cmp và bốn Exercise. Áp dụng cho bài dạy thuật toán có đạo hàm hay đối chiếu với thư viện chuẩn.

**Tránh/giới hạn:** Notebook gắn với video YouTube, thiếu video thì khó theo; bài tập không có đáp án trong repo. Chưa chạy notebook. Nội dung video không có trong kho.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `README.md`, `lectures/makemore/makemore_part4_backprop.ipynb`, `lectures/makemore/makemore_part1_bigrams.ipynb`.

Nguồn ghim: [README.md](<https://github.com/karpathy/nn-zero-to-hero/blob/73c3fcc741f0ec104ca850b1fb0df90e7e8d4cde/README.md>), [lectures/makemore/makemore\_part4\_backprop.ipynb](<https://github.com/karpathy/nn-zero-to-hero/blob/73c3fcc741f0ec104ca850b1fb0df90e7e8d4cde/lectures/makemore/makemore_part4_backprop.ipynb>), [lectures/makemore/makemore\_part1\_bigrams.ipynb](<https://github.com/karpathy/nn-zero-to-hero/blob/73c3fcc741f0ec104ca850b1fb0df90e7e8d4cde/lectures/makemore/makemore_part1_bigrams.ipynb>).

## huggingface/deep-rl-class: mỗi unit có quiz giải thích từng đáp án và hands-on có ngưỡng đạt (9/10)

**Là khuôn chuẩn cho:** Khuôn khoá học theo unit: lý thuyết, quiz tự kiểm, hands-on notebook có tiêu chí đạt đo được, glossary do cộng đồng góp.

[liên kết](https://github.com/huggingface/deep-rl-class) · `huggingface/deep-rl-class` · license: Apache-2.0 (LICENSE.md) · ★ 5.119 (2026-12-18) · đọc mã tại `dbc53d83`

**Vì sao hay:**

- units/en/\_toctree.yml (260 dòng) khai báo thứ tự mọi unit; mỗi unit gồm introduction, các mục nội dung, glossary, quiz, hands-on, summary, conclusion, additional-readings (xem unit1).
- quiz.mdx mở bằng lý do sư phạm (tránh ảo giác thành thạo) và dùng component Question với từng lựa chọn có trường explain, đáp án đúng đánh dấu correct: true.
- hands-on.mdx đặt tiêu chí cụ thể: đẩy mô hình lên Hub và đạt kết quả từ 200, tính bằng mean\_reward trừ độ lệch chuẩn, có bảng xếp hạng công khai.
- glossary.mdx ghi rõ là glossary do cộng đồng tạo và mời đóng góp, mỗi thuật ngữ một định nghĩa ngắn.

**Học được:**

- Mỗi unit kết thúc bằng quiz mà đáp án sai cũng có lời giải thích.
- Đặt tiêu chí hoàn thành là con số kiểm được chứ không chỉ chạy xong notebook.
- Để glossary theo từng unit, ngắn, cho cộng đồng bổ sung.
- Dùng file mục lục duy nhất làm nguồn thứ tự bài.

**Cách áp dụng:** Đọc units/en/unit1/quiz.mdx, hands-on.mdx và \_toctree.yml. Áp dụng khi thiết kế khoá học có bài thực hành chấm tự động hoặc bảng xếp hạng.

**Tránh/giới hạn:** Hands-on gắn với Hugging Face Hub, Discord và Colab của bên thứ ba; ảnh nằm ở dataset ngoài, không sao chép. Chưa chạy notebook trong notebooks/.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `units/en/_toctree.yml`, `units/en/unit1/quiz.mdx`, `units/en/unit1/hands-on.mdx`, `units/en/unit1/glossary.mdx`.

Nguồn ghim: [units/en/\_toctree.yml](<https://github.com/huggingface/deep-rl-class/blob/dbc53d83582884d06fb2a4b9e388405afdd34b18/units/en/_toctree.yml>), [units/en/unit1/quiz.mdx](<https://github.com/huggingface/deep-rl-class/blob/dbc53d83582884d06fb2a4b9e388405afdd34b18/units/en/unit1/quiz.mdx>), [units/en/unit1/hands-on.mdx](<https://github.com/huggingface/deep-rl-class/blob/dbc53d83582884d06fb2a4b9e388405afdd34b18/units/en/unit1/hands-on.mdx>), [units/en/unit1/glossary.mdx](<https://github.com/huggingface/deep-rl-class/blob/dbc53d83582884d06fb2a4b9e388405afdd34b18/units/en/unit1/glossary.mdx>).

## huggingface/course: một nguồn MDX sinh notebook và kiểm bản dịch thiếu mục (9/10)

**Là khuôn chuẩn cho:** Khuôn kho khoá học nhiều ngôn ngữ: kiểm bản dịch bằng script so mục lục, và sinh notebook trực tiếp từ MDX thay vì duy trì hai bản.

[liên kết](https://github.com/huggingface/course) · `huggingface/course` · license: Apache-2.0 (LICENSE) · ★ 4.457 (2026-12-18) · đọc mã tại `8b893f0e`

Hồ sơ đầy đủ trong kho: [hugging-face-course](../08-awesome-lists-learning/README.md#ch-hugging-face-course).

**Vì sao hay:**

- utils/validate\_translation.py đọc \_toctree.yml của en và của ngôn ngữ chỉ định rồi in danh sách section còn thiếu (Missing sections) hoặc báo đủ.
- utils/generate\_notebooks.py tách khối mã trong MDX (regex cho khối python, khối out) và tách phiên bản pt/tf theo cú pháp điều kiện framework để tạo notebook; ngôn ngữ fr bị loại vì notebook làm tay.
- Makefile chỉ có hai đích: quality chạy utils/code\_formatter.py --check\_only và style tự định dạng mã trong tài liệu; quality.yml chạy đích này trên mỗi PR.
- quality.yml đặt permissions rỗng ở cấp workflow và chỉ cấp contents: read cho job.

**Học được:**

- Giữ một nguồn duy nhất (MDX) rồi sinh notebook bằng script.
- Kiểm bản dịch bằng so sánh mục lục với bản gốc và in phần thiếu.
- Định dạng mã trong tài liệu bằng công cụ và kiểm trong CI.
- Workflow giáo trình cũng nên khai báo quyền tối thiểu.

**Cách áp dụng:** Đọc utils/validate\_translation.py và utils/generate\_notebooks.py rồi Makefile và quality.yml. Dùng cho giáo trình có nhiều bản dịch hoặc có notebook đi kèm.

**Tránh/giới hạn:** Script phụ thuộc cú pháp riêng của doc-builder (điều kiện framework); không chạy được ngoài hệ đó. Workflow quality.yml dùng Python 3.8 đã cũ. Chưa chạy các script.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `utils/validate_translation.py`, `utils/generate_notebooks.py`, `Makefile`, `.github/workflows/quality.yml`.

Nguồn ghim: [utils/validate\_translation.py](<https://github.com/huggingface/course/blob/8b893f0ede6c781045692a7f892f25a0c92b4805/utils/validate_translation.py>), [utils/generate\_notebooks.py](<https://github.com/huggingface/course/blob/8b893f0ede6c781045692a7f892f25a0c92b4805/utils/generate_notebooks.py>), [Makefile](<https://github.com/huggingface/course/blob/8b893f0ede6c781045692a7f892f25a0c92b4805/Makefile>), [.github/workflows/quality.yml](<https://github.com/huggingface/course/blob/8b893f0ede6c781045692a7f892f25a0c92b4805/.github/workflows/quality.yml>).

## jlevy/the-art-of-command-line: một trang cô đọng với phạm vi rõ và quy tắc dịch có người duy trì (8/10)

**Là khuôn chuẩn cho:** Khuôn tài liệu học một công cụ (dòng lệnh) cô đọng trong một trang: nêu phạm vi, ba mục tiêu và cách chia mục từ cơ bản đến hiếm dùng.

[liên kết](https://github.com/jlevy/the-art-of-command-line) · `jlevy/the-art-of-command-line` · license: CC BY-SA 4.0 (mục License trong README.md; không có file LICENSE) · ★ 162.974 (2026-12-18) · đọc mã tại `6b50745d`

**Vì sao hay:**

- README.md (624 dòng) mở bằng mục Meta nêu ba mục tiêu breadth, specificity, brevity và nói nội dung chỉ trỏ tới cái cần tra thêm, người đọc tự tìm tiếp.
- Các mục xếp từ Basics, Everyday use, Processing files and data, System debugging, One-liners tới Obscure but useful, rồi macOS only và Windows only tách riêng.
- Mẹo cụ thể có phím và lệnh nguyên văn, ví dụ ctrl-r tìm lịch sử, và khuyến nghị set -euo pipefail cho script.
- CONTRIBUTING.md ghi mỗi bản dịch cần một người duy trì và đặt tên README-xx.md theo thẻ ngôn ngữ IETF.

**Học được:**

- Nêu phạm vi và nguyên tắc chọn mục ngay đầu tài liệu.
- Mỗi mẹo kèm lệnh hay phím cụ thể cho trường hợp thường gặp nhất.
- Tách nội dung riêng hệ điều hành thành mục cuối thay vì rải khắp.
- Chỉ nhận bản dịch khi có người nhận duy trì.

**Cách áp dụng:** Đọc mục Meta, Basics và One-liners trong README.md, rồi CONTRIBUTING.md. Dùng để viết cheat sheet hay hướng dẫn nhập môn cho một công cụ.

**Tránh/giới hạn:** Giấy phép CC BY-SA 4.0 (ghi trong README; repo không có file LICENSE): bản phái sinh phải ghi công và chia sẻ tương tự. Hình cowsay.png không sao chép. Mẹo có thể lỗi thời theo bản công cụ, chưa kiểm từng lệnh.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `README.md`, `CONTRIBUTING.md`.

Nguồn ghim: [README.md](<https://github.com/jlevy/the-art-of-command-line/blob/6b50745d2e788add2e8f1ed29010e72659a9a074/README.md>), [CONTRIBUTING.md](<https://github.com/jlevy/the-art-of-command-line/blob/6b50745d2e788add2e8f1ed29010e72659a9a074/CONTRIBUTING.md>).

## TheOdinProject/curriculum: hướng dẫn bố cục bài học và luật markdownlint tự viết (7/10)

**Là khuôn chuẩn cho:** Khuôn viết bài học Markdown thống nhất: bố cục bài, dự án và hướng dẫn được mô tả bằng mẫu, và các luật bố cục được lint bằng máy.

[liên kết](https://github.com/TheOdinProject/curriculum) · `TheOdinProject/curriculum` · license: CC BY-NC-SA 4.0 cho nội dung (license.md); package.json ghi CC BY-NC-SA 4.0; kèm điều khoản sử dụng riêng · ★ 13.362 (2026-12-18) · đọc mã tại `821dca6e`

**Vì sao hay:**

- LAYOUT\_STYLE\_GUIDE.md (683 dòng) định nghĩa ba bố cục: lesson, project, guide; bài gồm Introduction, Lesson overview, Assignment, Additional resources, kèm điều kiện bỏ mục rỗng.
- Hướng dẫn đặt giới hạn cụ thể: lesson overview nên không quá 7 mục, assignment nên 3-5 mục, mỗi mục giao việc phải nói vì sao có và hướng dẫn cụ thể.
- Thư mục markdownlint/ chứa 13 luật TOP001 đến TOP013 (ví dụ TOP004\_lessonHeadings, TOP009\_lessonOverviewItemsSentenceStructure), package.json có script lint bằng markdownlint-cli2.
- templates/lesson-template.md kèm lesson-example.md, project-template.md, project-example.md làm điểm khởi đầu.

**Học được:**

- Viết hướng dẫn bố cục kèm mẫu để người đóng góp điền chỗ trống.
- Biến luật bố cục thành luật lint tuỳ biến thay vì chỉ để trong tài liệu.
- Đặt giới hạn số mục để bài ngắn và có trọng tâm.
- Mỗi mục giao việc phải kèm lý do và chỉ dẫn phần cần đọc.

**Cách áp dụng:** Đọc LAYOUT\_STYLE\_GUIDE.md, templates/lesson-template.md rồi thư mục markdownlint/ và script lint trong package.json. Áp dụng khi nhiều người viết bài học cho cùng một khoá.

**Tránh/giới hạn:** Giấy phép CC BY-NC-SA 4.0: phi thương mại, phải ghi công và chia sẻ tương tự; điều khoản sử dụng riêng của The Odin Project. Chỉ học cách làm, không chép nội dung bài, không dùng tên và logo. Chưa chạy markdownlint.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `LAYOUT_STYLE_GUIDE.md`, `templates/lesson-template.md`, `package.json`, `license.md`.

Nguồn ghim: [LAYOUT\_STYLE\_GUIDE.md](<https://github.com/TheOdinProject/curriculum/blob/821dca6e574d634ad8dbeefea98043176766b665/LAYOUT_STYLE_GUIDE.md>), [templates/lesson-template.md](<https://github.com/TheOdinProject/curriculum/blob/821dca6e574d634ad8dbeefea98043176766b665/templates/lesson-template.md>), [package.json](<https://github.com/TheOdinProject/curriculum/blob/821dca6e574d634ad8dbeefea98043176766b665/package.json>), [license.md](<https://github.com/TheOdinProject/curriculum/blob/821dca6e574d634ad8dbeefea98043176766b665/license.md>).
