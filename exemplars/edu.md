<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Học tập và giáo trình (3 mẫu)

Mẫu giáo trình, bài tập thực hành có cấu trúc để agent dựng tài liệu học. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Rustlings: bài tập lỗi biên dịch + lời giải có chú thích + info.toml (10/10)

**Là khuôn chuẩn cho:** Khuôn bài tập lập trình tự học: một tệp lỗi có dấu TODO, một tệp lời giải giải thích, một bản ghi metadata kèm gợi ý.

[liên kết](https://github.com/rust-lang/rustlings/blob/main/CONTRIBUTING.md) · `rust-lang/rustlings` · license: MIT (LICENSE đã đọc) · ★ 65.082 (2026-12-18) · đọc mã tại `e636ebef`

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

## Generative AI for Beginners: cấu trúc bài học + AGENTS.md cho giáo trình (9/10)

**Là khuôn chuẩn cho:** Khuôn giáo trình nhiều bài (Learn/Build) với mẫu README bài học cố định, hướng dẫn học và test cho tiện ích dùng chung.

[liên kết](https://github.com/microsoft/generative-ai-for-beginners/blob/main/AGENTS.md) · `microsoft/generative-ai-for-beginners` · license: MIT (LICENSE đã đọc: Copyright (c) Microsoft Corporation); ảnh/nhãn hiệu chưa kiểm · ★ 125.625 (2026-12-18) · đọc mã tại `899f0de4`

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

## ML for Beginners: thư mục bài học, quiz kiểm dữ liệu, báo cáo sức khoẻ trung thực (9/10)

**Là khuôn chuẩn cho:** Khuôn giáo trình ML: mỗi bài một thư mục chuẩn (README, notebook, solution, assignment, quiz), có quy tắc cho agent và báo cáo kiểm kê sạch lỗi.

[liên kết](https://github.com/microsoft/ML-For-Beginners/blob/main/AGENTS.md) · `microsoft/ML-For-Beginners` · license: MIT (LICENSE gốc đã đọc: Copyright (c) Microsoft Corporation); quiz-app/LICENSE MIT riêng (2020 Arpan Adhikari); ảnh/dataset chưa kiểm · ★ 92.898 (2026-12-18) · đọc mã tại `85988824`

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
