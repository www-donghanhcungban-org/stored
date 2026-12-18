<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Dữ liệu, ML và biểu đồ (3 mẫu)

Mẫu mã dữ liệu, học máy và trực quan hoá viết gọn, đọc được, có thể học theo. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## nanoGPT: kịch bản huấn luyện GPT một file, cấu hình bằng biến toàn cục (10/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho mã ML nhỏ đọc hết được: mô hình, vòng huấn luyện, chuẩn bị dữ liệu và cấu hình mỗi thứ một file ngắn.

[liên kết](https://github.com/karpathy/nanoGPT) · `karpathy/nanoGPT` · license: MIT (LICENSE đọc trực tiếp, Copyright 2022 Andrej Karpathy) · ★ 65.707 (2026-12-18) · đọc mã tại `3adf61e1`

**Vì sao hay:**

- model.py 330 dòng định nghĩa LayerNorm, CausalSelfAttention, MLP, Block, GPTConfig, GPT (có configure\_optimizers, estimate\_mfu, generate, from\_pretrained); chọn flash attention bằng hasattr(torch.nn.functional, 'scaled\_dot\_product\_attention').
- train.py 336 dòng: khối cấu hình đầu file có chú thích từng tham số (gradient\_accumulation\_steps, block\_size, learning\_rate = 6e-4...), get\_lr là warmup tuyến tính rồi giảm cosine tới min\_lr, hỗ trợ DDP, bfloat16/float16 kèm GradScaler, torch.compile, và chú thích vì sao tạo lại np.memmap mỗi batch để tránh rò bộ nhớ.
- data/shakespeare\_char/prepare.py tách 90% train/10% val, mã hóa thành uint16 và ghi train.bin, val.bin; config/train\_shakespeare\_char.py là file override ngắn (n\_layer 6, n\_embd 384, block\_size 256).
- configurator.py (47 dòng) ghi thẳng trong docstring rằng đây là cách 'có thể tệ' và lý do (tránh phức tạp cấu hình), dùng literal\_eval và kiểm kiểu khi ghi đè.

**Học được:**

- Mỗi bước pipeline (chuẩn bị dữ liệu, mô hình, huấn luyện, lấy mẫu) là một file độc lập, đọc được trong một lần.
- Cấu hình là biến cấp module có giá trị mặc định kèm chú thích, ghi đè bằng file hoặc --key=value có kiểm kiểu.
- Dữ liệu token lưu dạng nhị phân uint16, đọc bằng memmap theo cửa sổ ngẫu nhiên.
- Ghi chú lý do cho mẹo hiệu năng ngay tại dòng mã.

**Cách áp dụng:** Đọc train.py (khối cấu hình, get\_lr, get\_batch), model.py (CausalSelfAttention, GPT.configure\_optimizers) và data/shakespeare\_char/prepare.py. Bắt chước khi viết kịch bản huấn luyện nhỏ có thể tái lập.

**Tránh/giới hạn:** README ghi (cập nhật Nov 2025) repo đã 'very old and deprecated', người dùng nên xem nanochat. configurator.py dùng exec nên không an toàn với cấu hình không tin cậy; torch.cuda.amp.GradScaler là API cũ so với PyTorch hiện hành (chưa kiểm). Chưa huấn luyện hay chạy lại số tuyên bố trong README. Trọng số GPT-2 và dữ liệu OpenWebText có điều khoản riêng, chưa kiểm.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `README.md`, `model.py`, `train.py`, `configurator.py`, `config/train_shakespeare_char.py`, `data/shakespeare_char/prepare.py`.

## micrograd: autograd 94 dòng được kiểm bằng PyTorch làm chuẩn (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho cài đặt tối giản dễ đọc của một thuật toán lõi (lan truyền ngược) kèm kiểm thử đối chiếu với thư viện tham chiếu.

[liên kết](https://github.com/karpathy/micrograd) · `karpathy/micrograd` · license: MIT (LICENSE đọc trực tiếp, Copyright 2020 Andrej Karpathy) · ★ 19.438 (2026-12-18) · đọc mã tại `7bc720e9`

**Vì sao hay:**

- micrograd/engine.py 94 dòng: lớp Value giữ data, grad, \_prev, \_op; mỗi toán tử gán một closure \_backward; backward() sắp xếp topo bằng build\_topo rồi duyệt ngược áp dụng quy tắc chuỗi.
- micrograd/nn.py 60 dòng: Module, Neuron, Layer, MLP chồng trên Value, có zero\_grad và parameters, giao diện giống PyTorch.
- test/test\_engine.py 67 dòng: test\_sanity\_check và test\_more\_ops dựng cùng một biểu thức bằng Value và torch.Tensor (double) rồi so data và grad, test\_more\_ops dùng dung sai tol = 1e-6.
- Chỉ 3 file mã đều ngắn, không phụ thuộc ngoài trừ torch cho test; hợp để học.

**Học được:**

- Cài thuật toán lõi ở cỡ đọc hết trong một lần, mỗi phép toán gói cả tiến và lùi.
- Dùng thư viện chuẩn làm oracle trong test: cùng biểu thức, so cả kết quả và đạo hàm với dung sai.
- Dùng độ chính xác kép (double) khi đối chiếu số học.
- Đặt API giống thư viện lớn để người học chuyển tiếp dễ.

**Cách áp dụng:** Đọc micrograd/engine.py, micrograd/nn.py rồi test/test\_engine.py. Bắt chước khi viết bản tham chiếu nhỏ của một thuật toán và test đối chiếu với thư viện chuẩn.

**Tránh/giới hạn:** Chỉ vô hướng, không vector hóa nên chậm; không đủ cho dùng thực tế. Chỉ hỗ trợ lũy thừa int/float (assert trong \_\_pow\_\_). Chưa chạy test (cần torch). Ảnh puppy.jpg, moon\_mlp.png, gout.svg và notebook không sao chép.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `micrograd/engine.py`, `micrograd/nn.py`, `test/test_engine.py`.

## Observable Plot: test snapshot SVG cho thư viện biểu đồ (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho kiểm thử thư viện trực quan hóa: mỗi biểu đồ là một hàm xác định, đầu ra SVG so với snapshot trong repo, cộng test đơn vị cho helper.

[liên kết](https://github.com/observablehq/plot) · `observablehq/plot` · license: ISC (LICENSE đọc trực tiếp, Copyright 2020-2025 Observable, Inc.) · ★ 5.466 (2026-12-18) · đọc mã tại `fddb8ce1`

**Vì sao hay:**

- CONTRIBUTING.md chia hai loại: unit test (-test.js) và snapshot test trong test/plots (đăng ký ở test/plots/index.ts), nói rõ snapshot phải xác định, không phụ thuộc dữ liệu sống/thời gian, dùng d3.randomLcg cho ngẫu nhiên; test/plots có 371 mục, test/output có 832 mục.
- test/plot-snapshot.js chuẩn hóa đầu ra trước khi so: đánh lại chỉ số id (clip, filter, marker, pattern), beautify HTML, giới hạn độ chính xác số bằng regex, rồi toMatchFileSnapshot; khi lệch ghi file '-changed' để xem khác biệt.
- test/plots/aapl-candlestick.ts là ví dụ mẫu: đọc CSV cố định, cắt 120 dòng cuối, dựng Plot.plot với ruleX, màu cố định.
- src/marks/dot.js: lớp Dot extends Mark với defaults tách riêng, nhận channel x/y/r/rotate/symbol, tái dùng helper chung (maybeNumberChannel, applyChannelStyles) giúp mỗi mark có cùng khuôn.

**Học được:**

- Test biểu đồ bằng snapshot SVG đã chuẩn hóa (id, số thực) để diff ổn định.
- Dữ liệu test là file tĩnh trong repo; ngẫu nhiên dùng bộ sinh có seed.
- Mỗi mark là một lớp kế thừa Mark với defaults và channels khai báo rõ.
- Giữ test đơn vị cho helper và snapshot cho đầu ra tích hợp.

**Cách áp dụng:** Đọc CONTRIBUTING.md phần Testing, test/plot-snapshot.js, test/plots/aapl-candlestick.ts và vitest.config.ts. Bắt chước khi viết test cho thư viện sinh SVG/HTML hoặc báo cáo biểu đồ.

**Tránh/giới hạn:** CONTRIBUTING.md vẫn nói unit test viết bằng Mocha trong khi vitest.config.ts dùng Vitest, nên tài liệu lệch cấu hình. Snapshot cần canvas native nên môi trường cài đặt có thể khó. Chưa chạy test. Tên và logo Observable không sao chép; dữ liệu mẫu trong test/data chưa kiểm license.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `CONTRIBUTING.md`, `test/plot-snapshot.js`, `test/plots/aapl-candlestick.ts`, `vitest.config.ts`, `src/marks/dot.js`.
