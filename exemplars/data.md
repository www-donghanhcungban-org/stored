<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Dữ liệu, ML và biểu đồ (17 mẫu)

Mẫu mã dữ liệu, học máy và trực quan hoá viết gọn, đọc được, có thể học theo. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## d3: gói tổng hợp vi mô-đun, test xuất đủ và test liên kết tài liệu (10/10)

**Là khuôn chuẩn cho:** Cách một thư viện trực quan hoá lớn ghép nhiều mô-đun nhỏ thành một gói, kiểm không rơi mất xuất khẩu nào và giữ tài liệu API không gãy liên kết.

[liên kết](https://github.com/d3/d3/tree/04628441044a8259892ea722146872eb7c58a41e) · `d3/d3` · license: ISC (LICENSE, Copyright 2010-2026 Mike Bostock) · ★ 114.157 (2026-12-18) · đọc mã tại `04628441`

Hồ sơ đầy đủ trong kho: [d3](../06-ui-ux-design/README.md#chuyen-d3).

**Vì sao hay:**

- src/index.js chỉ 30 dòng `export * from "d3-..."` cho từng mô-đun (d3-array, d3-axis, d3-brush ...), danh sách này khớp với `dependencies` trong package.json.
- test/d3-test.js (20 dòng) lặp qua package.json dependencies, import từng mô-đun và assert mọi tên xuất đều có trong `d3`: thêm mô-đun mà quên re-export sẽ đỏ.
- test/docs-test.js (74 dòng) quét toàn bộ docs/\*.md, thu anchor và liên kết, báo lỗi dạng `points to missing`: test tài liệu bắt liên kết gãy.
- docs/d3-scale/linear.md mỗi mục có anchor tường minh (`## scaleLinear(*domain*, *range*) {#scaleLinear}`) kèm liên kết Examples · Source và ví dụ mã nhỏ.

**Học được:**

- Meta-package nên được kiểm bằng test sinh từ manifest, không liệt kê tay.
- Đặt anchor tường minh cho từng mục tham chiếu API và kiểm liên kết nội bộ bằng test thay vì dựa vào con mắt.
- Mỗi mục API: chữ ký, một câu định nghĩa, liên kết ví dụ/nguồn, mã minh hoạ ngắn.
- Quy trình kiểm tối thiểu: `vitest` rồi `eslint` ở CI (test.yml).

**Cách áp dụng:** Đọc test/d3-test.js, test/docs-test.js, rồi một trang docs như docs/d3-scale/linear.md. Dùng khi dựng thư viện gồm nhiều gói con hoặc bộ tài liệu API dạng markdown.

**Tránh/giới hạn:** Chỉ học khuôn; không chép tài liệu d3 hay ví dụ Observable (nội dung của tác giả). Mã d3 ISC nhưng ví dụ liên kết ngoài có điều khoản riêng. Không chạy vitest.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/index.js`, `test/d3-test.js`, `test/docs-test.js`, `docs/d3-scale/linear.md`, `package.json`, `LICENSE`.

Nguồn ghim: [src/index.js](<https://github.com/d3/d3/blob/04628441044a8259892ea722146872eb7c58a41e/src/index.js>), [test/d3-test.js](<https://github.com/d3/d3/blob/04628441044a8259892ea722146872eb7c58a41e/test/d3-test.js>), [test/docs-test.js](<https://github.com/d3/d3/blob/04628441044a8259892ea722146872eb7c58a41e/test/docs-test.js>), [docs/d3-scale/linear.md](<https://github.com/d3/d3/blob/04628441044a8259892ea722146872eb7c58a41e/docs/d3-scale/linear.md>).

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

Nguồn ghim: [LICENSE](<https://github.com/karpathy/nanoGPT/blob/3adf61e154c3fe3fca428ad6bc3818b27a3b8291/LICENSE>), [README.md](<https://github.com/karpathy/nanoGPT/blob/3adf61e154c3fe3fca428ad6bc3818b27a3b8291/README.md>), [model.py](<https://github.com/karpathy/nanoGPT/blob/3adf61e154c3fe3fca428ad6bc3818b27a3b8291/model.py>), [train.py](<https://github.com/karpathy/nanoGPT/blob/3adf61e154c3fe3fca428ad6bc3818b27a3b8291/train.py>), [configurator.py](<https://github.com/karpathy/nanoGPT/blob/3adf61e154c3fe3fca428ad6bc3818b27a3b8291/configurator.py>), [config/train\_shakespeare\_char.py](<https://github.com/karpathy/nanoGPT/blob/3adf61e154c3fe3fca428ad6bc3818b27a3b8291/config/train_shakespeare_char.py>), [data/shakespeare\_char/prepare.py](<https://github.com/karpathy/nanoGPT/blob/3adf61e154c3fe3fca428ad6bc3818b27a3b8291/data/shakespeare_char/prepare.py>).

## llm.c dev/cuda: mỗi kernel một file, nhiều phiên bản tăng dần (10/10)

**Là khuôn chuẩn cho:** Khuôn phát triển kernel GPU: mỗi phép toán một file có bản CPU tham chiếu, nhiều phiên bản kernel đánh số, kiểm đúng rồi đo thời gian.

[liên kết](https://github.com/karpathy/llm.c/tree/f1e2ace651495b74ae22d45d1723443fd00ecd3a/dev/cuda) · `karpathy/llm.c` · license: MIT (Copyright 2024 Andrej Karpathy) · ★ 31.741 (2026-12-18) · đọc mã tại `f1e2ace6`

**Vì sao hay:**

- dev/cuda có 22 file .cu, mỗi phép toán một file; layernorm\_forward.cu (628 dòng) mở đầu bằng chú thích liệt kê version 1..N kèm lệnh `./layernorm_forward 4` và ý tưởng khác biệt (ví dụ var(x) = mean(x\*\*2) - mean(x)\*\*2 cho một lượt đọc).
- Các file dùng chung common.h (384 dòng): validate\_result so kết quả GPU với CPU bằng dung sai hiệu dụng `tolerance + |ref| * epsilon`, epsilon đổi theo FP32/BF16.
- benchmark\_kernel đo thời gian từng cấu hình block size; README.md mô tả quy trình: chọn kernel nhanh nhất, chỉnh tay rồi chép vào train\_gpt2.cu.
- dev/cuda/benchmark\_on\_modal.py cho người không có GPU chạy benchmark trên dịch vụ ngoài.

**Học được:**

- Giữ kernel thử nghiệm ngoài mã sản phẩm: mỗi phiên bản đánh số, ghi lý do khác biệt ngay đầu file.
- Luôn kiểm đúng với bản CPU trước khi đo thời gian; dung sai dựa trên epsilon của kiểu dữ liệu.
- Một tham số dòng lệnh chọn phiên bản để so sánh công bằng cùng harness.
- Chỉ đưa bản thắng vào mã chính, kèm lệnh tái lập trong chú thích.

**Cách áp dụng:** Đọc dev/cuda/README.md, layernorm\_forward.cu phần chú thích đầu và launcher, rồi common.h. Dùng khi tối ưu kernel/hàm nóng và cần lưu vết lý do mỗi bước tối ưu.

**Tránh/giới hạn:** Cần GPU NVIDIA và nvcc; tôi không build hay chạy. Lệnh Modal gọi dịch vụ trả phí bên ngoài. Số đo hiệu năng phụ thuộc phần cứng, không sao chép số.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `dev/cuda/README.md`, `dev/cuda/layernorm_forward.cu`, `dev/cuda/common.h`, `LICENSE`.

Nguồn ghim: [dev/cuda/README.md](<https://github.com/karpathy/llm.c/blob/f1e2ace651495b74ae22d45d1723443fd00ecd3a/dev/cuda/README.md>), [dev/cuda/layernorm\_forward.cu](<https://github.com/karpathy/llm.c/blob/f1e2ace651495b74ae22d45d1723443fd00ecd3a/dev/cuda/layernorm_forward.cu>), [dev/cuda/common.h](<https://github.com/karpathy/llm.c/blob/f1e2ace651495b74ae22d45d1723443fd00ecd3a/dev/cuda/common.h>).

## llm.c: test đối chiếu C với PyTorch từng tensor và từng bước (10/10)

**Là khuôn chuẩn cho:** Kiểm chứng một bản cài lại huấn luyện LLM bằng C so với bản tham chiếu PyTorch: logits, loss và toàn bộ gradient, rồi chạy trong CI đa nền tảng.

[liên kết](https://github.com/karpathy/llm.c/blob/f1e2ace651495b74ae22d45d1723443fd00ecd3a/test_gpt2.c) · `karpathy/llm.c` · license: MIT (Copyright 2024 Andrej Karpathy) · ★ 31.741 (2026-12-18) · đọc mã tại `f1e2ace6`

**Vì sao hay:**

- test\_gpt2.c (195 dòng) include thẳng train\_gpt2.c qua `#define TESTING`, nạp checkpoint kèm logits, loss và gradient mong đợi do bản PyTorch xuất ra.
- check\_tensor so từng phần tử với ngưỡng cố định `float tol = 2e-2f`, in 5 phần tử đầu để người nhìn được, rồi test kiểm 16 nhóm gradient (dwte, dwpe, dln1w ... dlnfb).
- Sau mỗi bước gpt2\_update test so loss với mảng expected\_losses (sai số < 1e-2) và in `overall okay` cuối cùng: một cờ pass/fail duy nhất.
- .github/workflows/ci.yml chạy `make test_gpt2 train_gpt2` trên ubuntu, macos, windows (matrix) và có nhánh `NO_OMP=1` để thử không OpenMP.

**Học được:**

- Khi cài lại thuật toán, xuất giá trị trung gian từ bản tham chiếu và so từng tensor thay vì chỉ so loss cuối.
- Ghi rõ dung sai trong mã và in vài phần tử mẫu để lỗi dung sai dễ nhìn.
- Chạy bản test ở cả cấu hình có và không có tối ưu (OpenMP) và trên nhiều hệ điều hành.
- Một biến `allok` gộp mọi kiểm tra thành mã thoát duy nhất cho CI.

**Cách áp dụng:** Đọc test\_gpt2.c rồi .github/workflows/ci.yml và dev/loss\_checker\_ci.py. Dùng khi cài lại thuật toán số học/ML sang ngôn ngữ khác và cần chứng minh khớp với bản gốc.

**Tránh/giới hạn:** Dung sai 2e-2 khá rộng nên không bắt lỗi nhỏ; bản test cần file checkpoint tải riêng. Không chạy được ở đây (cấm build). CI một phần phụ thuộc runner GPU và tải make từ bên ngoài (Windows).

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `test_gpt2.c`, `dev/loss_checker_ci.py`, `.github/workflows/ci.yml`, `LICENSE`.

Nguồn ghim: [test\_gpt2.c](<https://github.com/karpathy/llm.c/blob/f1e2ace651495b74ae22d45d1723443fd00ecd3a/test_gpt2.c>), [.github/workflows/ci.yml](<https://github.com/karpathy/llm.c/blob/f1e2ace651495b74ae22d45d1723443fd00ecd3a/.github/workflows/ci.yml>), [dev/loss\_checker\_ci.py](<https://github.com/karpathy/llm.c/blob/f1e2ace651495b74ae22d45d1723443fd00ecd3a/dev/loss_checker_ci.py>).

## minGPT: GPT tối giản, config cây + Trainer có callback (10/10)

**Là khuôn chuẩn cho:** Cài lại một mô hình ngôn ngữ trong khoảng 300 dòng PyTorch, tách model, vòng huấn luyện và cấu hình để đọc hiểu và kiểm chứng được.

[liên kết](https://github.com/karpathy/minGPT/tree/37baab71b9abea1b76ab957409a1cc2fbfba8a26/mingpt) · `karpathy/minGPT` · license: MIT (Copyright 2020 Andrej Karpathy) · ★ 25.119 (2026-12-18) · đọc mã tại `37baab71`

**Vì sao hay:**

- mingpt/model.py (310 dòng) gói toàn bộ GPT trong 4 lớp (NewGELU, CausalSelfAttention, Block, GPT), không phụ thuộc framework huấn luyện nào.
- GPT.configure\_optimizers chia mọi tham số vào hai tập decay/no\_decay rồi assert giao rỗng và hợp đủ (`len(inter_params) == 0`), nên thêm lớp mới mà quên phân loại sẽ lỗi ngay thay vì âm thầm sai.
- mingpt/trainer.py (109 dòng) có get\_default\_config() cho siêu tham số (weight\_decay 0.1 chỉ áp cho trọng số matmul, grad\_norm\_clip 1.0) và hệ callback add\_callback/set\_callback/trigger\_callbacks thay vì nhét logging vào vòng lặp.
- tests/test\_huggingface\_import.py nạp trọng số GPT-2 của Hugging Face vào model tự viết rồi so logits bằng torch.allclose và so mẫu sinh bằng torch.equal: một kiểm chứng tương đương với bản tham chiếu.

**Học được:**

- Mỗi lớp có `get_default_config()` trả về cây cấu hình; mã chạy chỉ ghi đè trường cần đổi, bắt buộc điền các trường None từ ngoài.
- Gắn kiểm chứng khép kín vào chính việc tái hiện: so đầu ra với bản tham chiếu đã công nhận (logits khớp) thay vì chỉ nhìn loss giảm.
- Phân loại tham số tường minh và assert phủ kín để lỗi cấu hình lộ ra sớm.
- Dùng callback sự kiện (`on_batch_end`) cho log/lưu checkpoint; dự án con (projects/chargpt, projects/adder) chỉ cắm callback.

**Cách áp dụng:** Đọc mingpt/model.py rồi mingpt/trainer.py, sau đó tests/test\_huggingface\_import.py. Bắt chước khuôn config + callback + test đối chiếu khi viết mã huấn luyện nhỏ, cần đọc được trong một buổi.

**Tránh/giới hạn:** Repo không cập nhật từ 2024-08; dùng NewGELU tự viết và dropout cố định, chưa có flash attention hay mixed precision. Test phải tải trọng số từ mạng nên không chạy được offline; tôi không chạy test này. Không sao chép ảnh mingpt.jpg.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `mingpt/model.py`, `mingpt/trainer.py`, `tests/test_huggingface_import.py`, `projects/chargpt/chargpt.py`, `LICENSE`.

Nguồn ghim: [mingpt/model.py](<https://github.com/karpathy/minGPT/blob/37baab71b9abea1b76ab957409a1cc2fbfba8a26/mingpt/model.py>), [mingpt/trainer.py](<https://github.com/karpathy/minGPT/blob/37baab71b9abea1b76ab957409a1cc2fbfba8a26/mingpt/trainer.py>), [tests/test\_huggingface\_import.py](<https://github.com/karpathy/minGPT/blob/37baab71b9abea1b76ab957409a1cc2fbfba8a26/tests/test_huggingface_import.py>).

## Prefect: chính sách cache ghép bằng toán tử + và - (10/10)

**Là khuôn chuẩn cho:** Mẫu thiết kế cache khoá cho tác vụ pipeline dữ liệu: chính sách nhỏ, ghép bằng toán tử, cấu hình xung đột bị từ chối, kèm AGENTS.md theo thư mục nêu hợp đồng bất biến.

[liên kết](https://github.com/PrefectHQ/prefect/blob/e70f2bdb0582e263b51a18cf38f2d11def74e329/src/prefect/cache_policies.py) · `prefecthq/prefect` · license: Apache-2.0 (LICENSE) · ★ 24.348 (2026-12-18) · đọc mã tại `e70f2bdb`

Hồ sơ đầy đủ trong kho: [prefect](../08-awesome-lists-learning/README.md#6c55-container--devops).

**Vì sao hay:**

- src/prefect/cache\_policies.py (439 dòng): các chính sách nhỏ Inputs, TaskSource, FlowParameters, RunId, \_None dưới lớp cơ sở CachePolicy; mặc định `DEFAULT = INPUTS + TASK_SOURCE + RUN_ID` được dựng bằng toán tử.
- `__add__` trả CompoundCachePolicy và ném ValueError khi hai chính sách có key\_storage, isolation\_level hoặc lock\_manager khác nhau; cộng với NO\_CACHE là no-op; `Inputs.__sub__` trả bản mới có exclude thêm tên tham số.
- Inputs.compute\_key bắt HashError và đổi thành thông báo gợi ý hai cách xử lý (cache\_key\_fn tự viết hoặc `cache_policy=NO_CACHE`).
- tests/test\_cache\_policies.py (733 dòng) chia lớp TestNonePolicy, TestInputsPolicy, TestCompoundPolicy, có test khoá ổn định giữa các tiến trình (test\_dataframe\_key\_is\_stable\_across\_processes).
- src/prefect/AGENTS.md ghi hợp đồng như 'Sync and async must stay in sync' cho flow\_engine/task\_engine.

**Học được:**

- Chính sách cache là giá trị bất biến có toán tử ghép, thay vì nhiều cờ boolean.
- Từ chối ghép khi cấu hình xung đột bằng lỗi rõ, không chọn ngầm.
- Thông báo lỗi băm nêu nguyên nhân thường gặp và hướng xử lý cụ thể.
- Kiểm khoá cache ổn định giữa các tiến trình, vì khoá phải tái lập khi chạy lại pipeline.

**Cách áp dụng:** Đọc cache\_policies.py rồi tests/test\_cache\_policies.py và src/prefect/AGENTS.md. Bắt chước khi thiết kế cache/khoá idempotency cho tác vụ ETL hoặc workflow.

**Tránh/giới hạn:** Kho rất lớn (5.563 file) nhiều phần liên quan server/UI không thuộc mẫu này; tôi chỉ duyệt tên test trong test\_cache\_policies.py. Không sao chép logo/thương hiệu Prefect. Không chạy test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/prefect/cache_policies.py`, `tests/test_cache_policies.py`, `src/prefect/AGENTS.md`, `LICENSE`.

Nguồn ghim: [src/prefect/cache\_policies.py](<https://github.com/PrefectHQ/prefect/blob/e70f2bdb0582e263b51a18cf38f2d11def74e329/src/prefect/cache_policies.py>), [tests/test\_cache\_policies.py](<https://github.com/PrefectHQ/prefect/blob/e70f2bdb0582e263b51a18cf38f2d11def74e329/tests/test_cache_policies.py>), [src/prefect/AGENTS.md](<https://github.com/PrefectHQ/prefect/blob/e70f2bdb0582e263b51a18cf38f2d11def74e329/src/prefect/AGENTS.md>).

## datasets: khuôn builder đọc CSV sang Arrow theo lô (10/10)

**Là khuôn chuẩn cho:** Khuôn thêm một định dạng dữ liệu vào thư viện: BuilderConfig dataclass + ArrowBasedBuilder với \_split\_generators và \_generate\_tables, sinh bảng Arrow theo lô.

[liên kết](https://github.com/huggingface/datasets/blob/d3e75e657a64c552c5f1588f213d8629cb2de681/src/datasets/packaged_modules/csv/csv.py) · `huggingface/datasets` · license: Apache-2.0 (LICENSE) · ★ 22.265 (2026-12-18) · đọc mã tại `d3e75e65`

Hồ sơ đầy đủ trong kho: [datasets](../25-model-adaptation-post-training/README.md#chuyen-datasets).

**Vì sao hay:**

- csv.py (206 dòng): CsvConfig là dataclass kế thừa BuilderConfig, mỗi trường tương ứng một tham số pandas.read\_csv, còn lớp Csv chỉ khai BUILDER\_CONFIG\_CLASS và 4 hook (\_info, \_split\_generators, \_cast\_table, \_generate\_tables).
- \_split\_generators báo lỗi rõ khi thiếu data\_files, tải và giải nén rồi tạo một SplitGenerator mỗi split; \_generate\_tables đọc theo `iterator=True` và yield cặp (Key(shard\_idx, batch\_idx), pa\_table) để không nạp hết file vào RAM.
- \_cast\_table có đường rẻ (xây lại bảng từ schema khi không cần ép kiểu lưu trữ) và đường đắt (table\_cast) cho chuyển đổi str sang int/Image.
- tests/packaged\_modules/test\_csv.py (192 dòng) dùng fixture tmp\_path tạo csv\_file, malformed\_csv\_file, csv\_file\_with\_image thay vì tải dữ liệu thật.

**Học được:**

- Mỗi nguồn dữ liệu = config dataclass + builder với số hook cố định; logic chung nằm ở lớp cha builder.py.
- Sinh dữ liệu theo lô và khoá (shard, batch) để hỗ trợ streaming và tiếp tục.
- Phân đường ép kiểu rẻ/đắt theo nhu cầu thực sự.
- Test bằng fixture file nhỏ tạo ngay trong tmp\_path, gồm cả file hỏng có chủ đích.

**Cách áp dụng:** Đọc csv.py rồi json.py cùng thư mục, sau đó tests/packaged\_modules/test\_csv.py. Bắt chước khi viết trình đọc định dạng dữ liệu mới theo kiểu plugin có kiểm thử.

**Tránh/giới hạn:** Phụ thuộc nhiều vào builder.py (1.934 dòng, tôi chỉ duyệt các điểm gọi hook bằng grep). Kho có AGENTS.md riêng chặn PR rà lỗi tĩnh: nếu agent đóng góp phải theo đó. Không chạy test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/datasets/packaged_modules/csv/csv.py`, `tests/packaged_modules/test_csv.py`, `src/datasets/builder.py`, `AGENTS.md`, `LICENSE`.

Nguồn ghim: [src/datasets/packaged\_modules/csv/csv.py](<https://github.com/huggingface/datasets/blob/d3e75e657a64c552c5f1588f213d8629cb2de681/src/datasets/packaged_modules/csv/csv.py>), [tests/packaged\_modules/test\_csv.py](<https://github.com/huggingface/datasets/blob/d3e75e657a64c552c5f1588f213d8629cb2de681/tests/packaged_modules/test_csv.py>), [src/datasets/builder.py](<https://github.com/huggingface/datasets/blob/d3e75e657a64c552c5f1588f213d8629cb2de681/src/datasets/builder.py>).

## Bokeh: test bất biến toàn kho, baseline mặc định và CI định tuyến (10/10)

**Là khuôn chuẩn cho:** Dùng test để giữ các bất biến của cả kho (license đồng bộ, lint, cấu hình CI, mặc định API) thay vì dựa vào quy ước miệng.

[liên kết](https://github.com/bokeh/bokeh/tree/6776dbedb04d486bef4bbefc1aae244e504164c3/tests/codebase) · `bokeh/bokeh` · license: BSD-3-Clause (LICENSE.txt, Anaconda, Inc. và Bokeh Contributors) · ★ 20.515 (2026-12-18) · đọc mã tại `6776dbed`

Hồ sơ đầy đủ trong kho: [bokeh](../15-ai-for-data/README.md#anhkysuai-2026-11-23-bokeh).

**Vì sao hay:**

- tests/codebase có 14 file test\_\*.py, mỗi file khoá một bất biến: test\_license.py so LICENSE.txt gốc với bản trong src/bokeh bằng `diff`, test\_ruff.py chạy ruff hai cấu hình (general và tornado), test\_vermin.py, test\_typing.py, test\_pixi.py.
- tests/test\_defaults.py thu mọi mặc định thuộc tính của model vào tests/baselines/defaults.json5 (8.643 dòng) rồi `git diff --exit-code`: đổi mặc định công khai mà không cập nhật baseline sẽ đỏ.
- tests/codebase/test\_ci\_workflows.py parse chính workflow YAML (bokeh-ci.yml, bokehjs-ci.yml) và assert kiểu sự kiện, `concurrency`, bước 'Classify changed paths' dùng .github/ci-path-filters.yml: CI cũng được test.
- tests/examples.yaml khai báo theo glob nhóm ví dụ với skip, no\_js, slow; test\_examples.py chạy các ví dụ trong trình duyệt Playwright.

**Học được:**

- Chuyển quy tắc kho (license, lint, kiểu, phiên bản Python tối thiểu) thành test pytest ở một thư mục riêng.
- Dùng baseline file được git theo dõi cho hành vi công khai, so bằng `git diff --exit-code`.
- Test cả cấu hình CI để bảo vệ cổng merge (job result, concurrency).
- Khai báo ví dụ chạy được bằng YAML với cờ skip/slow theo nhóm.

**Cách áp dụng:** Đọc tests/codebase/test\_license.py, test\_ruff.py, test\_ci\_workflows.py rồi tests/test\_defaults.py. Bắt chước khi cần chốt bất biến của monorepo Python/JS bằng test.

**Tránh/giới hạn:** Nghi vấn chưa chạy: test\_no\_request\_host.py chỉ xét đường dẫn bắt đầu bằng `bokeh/server` nhưng git ls-files trả đường dẫn dạng src/bokeh/..., nên có thể không quét được gì; đừng sao chép mà không kiểm. Tôi không chạy test. Không chép logo/nhãn hiệu Bokeh/Anaconda.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `tests/codebase/test_license.py`, `tests/codebase/test_ruff.py`, `tests/codebase/test_ci_workflows.py`, `tests/codebase/test_no_request_host.py`, `tests/test_defaults.py`, `tests/examples.yaml`, `LICENSE.txt`.

Nguồn ghim: [tests/codebase/test\_license.py](<https://github.com/bokeh/bokeh/blob/6776dbedb04d486bef4bbefc1aae244e504164c3/tests/codebase/test_license.py>), [tests/codebase/test\_ruff.py](<https://github.com/bokeh/bokeh/blob/6776dbedb04d486bef4bbefc1aae244e504164c3/tests/codebase/test_ruff.py>), [tests/codebase/test\_ci\_workflows.py](<https://github.com/bokeh/bokeh/blob/6776dbedb04d486bef4bbefc1aae244e504164c3/tests/codebase/test_ci_workflows.py>), [tests/test\_defaults.py](<https://github.com/bokeh/bokeh/blob/6776dbedb04d486bef4bbefc1aae244e504164c3/tests/test_defaults.py>).

## LLMs-from-scratch: gói thư viện + test song song từng chương + CI chọn lọc (9/10)

**Là khuôn chuẩn cho:** Cách một kho giáo trình mã nguồn giữ cho notebook, script chương và gói pip nhất quán bằng test tham số hóa và CI.

[liên kết](https://github.com/rasbt/LLMs-from-scratch/tree/5c086406c49b09a1186f2a68c6db92d343b038ef/pkg/llms_from_scratch) · `rasbt/LLMs-from-scratch` · license: Apache-2.0 (LICENSE.txt, loại trừ sách và hình ảnh liên quan) · ★ 110.161 (2026-12-18) · đọc mã tại `5c086406`

Hồ sơ đầy đủ trong kho: [llms-from-scratch](../08-awesome-lists-learning/README.md#ch-llms-from-scratch).

**Vì sao hay:**

- pkg/llms\_from\_scratch/ có ch02..ch07, llama3.py, qwen3.py, kv\_cache cùng 14 file test trong tests/ (test\_ch04.py, test\_qwen3.py 877 dòng ...): mã dạy học được đóng gói để import lại.
- test\_ch04.py tham số hóa `@pytest.mark.parametrize` trên ba lớp mô hình (GPTModel, GPTModelFast, GPTModelKV) và hai hàm sinh, đặt seed `torch.manual_seed(123)` rồi assert chuỗi token sinh ra bằng đúng mảng mong đợi: các biến thể tối ưu phải cho kết quả y hệt bản gốc.
- .github/workflows/basic-tests-linux-uv.yml liệt kê từng script test của chương (ch04/03\_kv-cache/tests.py, ch05/07\_gpt\_to\_llama/tests/...) và chạy `pytest --nbval` trên notebook chọn lọc; có workflow riêng cho Windows, macOS, pixi, pip, PyTorch cũ và rc.
- Workflow dùng `concurrency` với cancel-in-progress và bộ lọc `paths` (\*.py, \*.ipynb, \*.yml, \*.sh) để chỉ chạy khi đổi mã.

**Học được:**

- Mọi biến thể tối ưu (KV cache, GQA, MoE...) phải có test đồng nhất đầu ra với bản cơ sở.
- Kiểm notebook bằng nbval với danh sách chọn lọc thay vì chạy tất cả.
- Ma trận CI theo môi trường cài đặt (uv, pip, pixi, OS, PyTorch cũ/rc) để bắt lỗi cài đặt người học gặp.
- Giữ một gói import được song song với notebook để test không phụ thuộc định dạng notebook.

**Cách áp dụng:** Đọc pkg/llms\_from\_scratch/tests/test\_ch04.py, ch04/03\_kv-cache/tests.py rồi .github/workflows/basic-tests-linux-uv.yml. Dùng cho kho giáo trình/ML có nhiều notebook cần giữ đúng khi tái cấu trúc.

**Tránh/giới hạn:** License Apache-2.0 loại trừ rõ sách và hình ảnh liên quan (LICENSE.txt, mục định nghĩa Source): chỉ học khuôn mã/CI, không sao chép nội dung sách hay hình. Test tải trọng số/dữ liệu từ ngoài nên tôi không chạy.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `pkg/llms_from_scratch/tests/test_ch04.py`, `ch04/03_kv-cache/tests.py`, `.github/workflows/basic-tests-linux-uv.yml`, `LICENSE.txt`.

Nguồn ghim: [pkg/llms\_from\_scratch/tests/test\_ch04.py](<https://github.com/rasbt/LLMs-from-scratch/blob/5c086406c49b09a1186f2a68c6db92d343b038ef/pkg/llms_from_scratch/tests/test_ch04.py>), [ch04/03\_kv-cache/tests.py](<https://github.com/rasbt/LLMs-from-scratch/blob/5c086406c49b09a1186f2a68c6db92d343b038ef/ch04/03_kv-cache/tests.py>), [.github/workflows/basic-tests-linux-uv.yml](<https://github.com/rasbt/LLMs-from-scratch/blob/5c086406c49b09a1186f2a68c6db92d343b038ef/.github/workflows/basic-tests-linux-uv.yml>).

## PEFT: một bộ test chung chạy cho mọi phương pháp tinh chỉnh (9/10)

**Là khuôn chuẩn cho:** Tổ chức test cho thư viện có hàng chục phương pháp cùng giao diện: một lớp test chung và bảng ca kiểm chứ không viết bộ test riêng cho từng phương pháp.

[liên kết](https://github.com/huggingface/peft/blob/30d89ba9b2925fa0c4aa45b3afa0c66651141c9d/tests/README.md) · `huggingface/peft` · license: Apache-2.0 (LICENSE) · ★ 22.033 (2026-12-18) · đọc mã tại `30d89ba9`

Hồ sơ đầy đủ trong kho: [peft](../25-model-adaptation-post-training/README.md#peft).

**Vì sao hay:**

- tests/README.md (85 dòng) mô tả 'Common test matrix': các `_test_*` trong PeftCommonTester (tests/testing\_common.py, 2.575 dòng) kiểm hành vi mọi phương pháp phải có: tạo adapter, lưu/nạp, merge, tắt, nhiều adapter, sinh văn bản.
- tests/test\_custom\_models.py (10.074 dòng) có danh sách TEST\_CASES (bộ ba model, lớp config, kwargs) và lớp TestPeftCustomModel(PeftCommonTester) tham số hóa trên danh sách đó; có hàng chục tên như `_test_merge_layers_is_idempotent`, `_test_safe_merge`.
- README cho cây quyết định 6 bước 'Where does a new test go?' và quy trình thêm phương pháp mới: thêm vào TEST\_CASES, rồi các file kiến trúc, rồi ALL\_CONFIG\_CLASSES trong test\_config.py.
- Test cần GPU tách sang test\_gpu\_examples.py/test\_common\_gpu.py với marker, chạy nightly, không lẫn vào CI CPU.

**Học được:**

- Khi nhiều biến thể chung giao diện, viết một lớp test cơ sở và bảng ca kiểm, thêm biến thể là thêm một dòng.
- Ghi cây quyết định 'test mới đặt ở đâu' để cộng tác viên và agent không rải file test.
- Tách test cần phần cứng đặc biệt và chạy ở lịch riêng.
- Ưu tiên mở rộng test sẵn có bằng tham số hóa hơn viết file mới.

**Cách áp dụng:** Đọc tests/README.md trước, rồi tests/testing\_common.py (xem tên \_test\_\*) và đầu tests/test\_custom\_models.py. Dùng cho thư viện ML có nhiều plug-in/phương pháp cùng giao diện.

**Tránh/giới hạn:** Ma trận rất lớn (10.074 dòng chỉ một file) nên chậm và khó đọc; tôi chỉ đọc README đầy đủ, còn testing\_common.py và test\_custom\_models.py mới duyệt bằng grep cấu trúc, chưa đọc hết thân hàm. Không chạy test.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `tests/README.md`, `tests/testing_common.py`, `tests/test_custom_models.py`, `LICENSE`.

Nguồn ghim: [tests/README.md](<https://github.com/huggingface/peft/blob/30d89ba9b2925fa0c4aa45b3afa0c66651141c9d/tests/README.md>), [tests/testing\_common.py](<https://github.com/huggingface/peft/blob/30d89ba9b2925fa0c4aa45b3afa0c66651141c9d/tests/testing_common.py>), [tests/test\_custom\_models.py](<https://github.com/huggingface/peft/blob/30d89ba9b2925fa0c4aa45b3afa0c66651141c9d/tests/test_custom_models.py>).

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

Nguồn ghim: [LICENSE](<https://github.com/karpathy/micrograd/blob/7bc720e951fe422b8f8814aa5aa1b64121d26b4c/LICENSE>), [micrograd/engine.py](<https://github.com/karpathy/micrograd/blob/7bc720e951fe422b8f8814aa5aa1b64121d26b4c/micrograd/engine.py>), [micrograd/nn.py](<https://github.com/karpathy/micrograd/blob/7bc720e951fe422b8f8814aa5aa1b64121d26b4c/micrograd/nn.py>), [test/test\_engine.py](<https://github.com/karpathy/micrograd/blob/7bc720e951fe422b8f8814aa5aa1b64121d26b4c/test/test_engine.py>).

## seaborn.objects: ngữ pháp đồ thị bất biến Plot + Mark + Stat + Move (9/10)

**Là khuôn chuẩn cho:** Thiết kế API đồ thị khai báo: đặc tả tích luỹ bằng chuỗi gọi, trả bản sao, chỉ xử lý khi hiển thị, với Mark/Stat/Move là các đối tượng nhỏ có tham số.

[liên kết](https://github.com/mwaskom/seaborn/blob/c1cb287835852406691aed60ea0c62710f2c6b18/seaborn/_core/plot.py) · `mwaskom/seaborn` · license: BSD-3-Clause (LICENSE.md, Copyright 2012-2023 Michael L. Waskom) · ★ 14.153 (2026-12-18) · đọc mã tại `c1cb2878`

**Vì sao hay:**

- seaborn/\_core/plot.py (1.824 dòng): docstring của Plot nêu rõ 'The methods of this class return a copy of the instance' và đặc tả chỉ xử lý khi show/save; mỗi phương thức (add, pair, facet, scale, share, limit, label, layout, theme) bắt đầu bằng `new = self._clone()`.
- seaborn/\_stats/base.py định nghĩa Stat là dataclass chỉ giữ tham số khởi tạo (chú thích: không thêm trạng thái ngoài tham số) và có `_check_param_one_of` ném lỗi với thông điệp nêu tên lớp và tham số.
- seaborn/\_marks/base.py có lớp Mappable: thuộc tính mark có thể đặt trực tiếp hoặc lấy từ dữ liệu, với mặc định theo `val`, `depend`, `rc` (rcParam của matplotlib) hoặc `auto`.
- tests/\_core/test\_plot.py (2.329 dòng) dùng helper assert\_vector\_equal bọc pandas assert\_series\_equal; Makefile chạy `pytest -n auto --cov` và `ruff check` riêng.

**Học được:**

- API trả bản sao thay vì sửa tại chỗ giúp ghép chuỗi gọi và tái dùng đặc tả.
- Tách đặc tả khỏi biên dịch: tích luỹ lựa chọn, chỉ giải quyết mặc định khi render.
- Biến đổi thống kê/vị trí là đối tượng dataclass thuần tham số, dễ test từng cái.
- Kiểm đối số hợp lệ bằng hàm dùng chung với thông điệp lỗi có tên lớp.

**Cách áp dụng:** Đọc docstring Plot và add() trong plot.py, sau đó stats/base.py và marks/base.py. Dùng khi thiết kế API tạo biểu đồ/báo cáo theo kiểu khai báo trong thư viện Python.

**Tránh/giới hạn:** Module `_core` là nội bộ và seaborn.objects còn được ghi là đang tiến hoá; không coi là API ổn định. Thư mục licences/ chứa giấy phép bên thứ ba cho font/màu đi kèm, không chép. Tôi không chạy test.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `seaborn/_core/plot.py`, `seaborn/_stats/base.py`, `seaborn/_marks/base.py`, `tests/_core/test_plot.py`, `Makefile`, `LICENSE.md`.

Nguồn ghim: [seaborn/\_core/plot.py](<https://github.com/mwaskom/seaborn/blob/c1cb287835852406691aed60ea0c62710f2c6b18/seaborn/_core/plot.py>), [seaborn/\_stats/base.py](<https://github.com/mwaskom/seaborn/blob/c1cb287835852406691aed60ea0c62710f2c6b18/seaborn/_stats/base.py>), [seaborn/\_marks/base.py](<https://github.com/mwaskom/seaborn/blob/c1cb287835852406691aed60ea0c62710f2c6b18/seaborn/_marks/base.py>), [tests/\_core/test\_plot.py](<https://github.com/mwaskom/seaborn/blob/c1cb287835852406691aed60ea0c62710f2c6b18/tests/_core/test_plot.py>).

## Vega-Lite: kho ví dụ đặc tả được kiểm bằng schema và biên dịch (9/10)

**Là khuôn chuẩn cho:** Dùng một kho đặc tả ví dụ làm bộ test hồi quy: mỗi ví dụ phải hợp lệ theo JSON Schema, biên dịch không cảnh báo và cho Vega hợp lệ.

[liên kết](https://github.com/vega/vega-lite/blob/3b5f5d4c3f084420d8abbbfc7a8dd5bdbf7b1adc/examples/examples.test.ts) · `vega/vega-lite` · license: BSD-3-Clause (LICENSE, University of Washington Interactive Data Lab) · ★ 5.590 (2026-12-18) · đọc mã tại `3b5f5d4c`

**Vì sao hay:**

- examples/specs có 636 file .vl.json và examples/compiled có 636 file .vg.json (cộng .svg/.png), ví dụ bar.vl.json chỉ ~15 dòng với `$schema` trỏ v6.
- examples/examples.test.ts tạo một khối describe cho mỗi ví dụ với 4 kiểm: không đột biến spec đầu vào, hợp lệ theo schema Vega-Lite, không sinh cảnh báo, và biên dịch ra Vega hợp lệ theo vega-schema.json (Ajv).
- Ví dụ lỗi cố ý được gắn hậu tố `_broken.vl.json`/`_future.vl.json` thay vì xoá, test bỏ qua đúng kiểm tương ứng.
- scripts/build-example.sh biên dịch bằng bin/vl2vg rồi render SVG/PNG với `--seed 123456789` để ảnh tái lập và diff được; test/compile/mark/bar.test.ts kiểm từng thuộc tính mã hoá của mark.

**Học được:**

- Dùng kho ví dụ như bộ test: thêm ví dụ là thêm ca kiểm, không phải viết test riêng.
- Đặt hậu tố tên file để đánh dấu ví dụ lỗi có chủ đích hoặc tính năng tương lai.
- Cố định seed khi sinh ảnh để diff bằng git có nghĩa.
- Kiểm hai tầng: schema đầu vào và schema đầu ra sau biên dịch.

**Cách áp dụng:** Đọc examples/examples.test.ts, scripts/build-example.sh rồi test/compile/mark/bar.test.ts. Dùng cho thư viện có DSL/đặc tả khai báo cần bộ ví dụ vừa làm tài liệu vừa làm test.

**Tránh/giới hạn:** Chỉ học khuôn kiểm; ví dụ và dữ liệu vega-datasets có nguồn/điều khoản riêng. Chạy cần node\_modules và build schema trước nên tôi không chạy. Repo rất lớn (3.507 file).

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `examples/examples.test.ts`, `examples/specs/bar.vl.json`, `scripts/build-example.sh`, `test/compile/mark/bar.test.ts`, `package.json`, `LICENSE`.

Nguồn ghim: [examples/examples.test.ts](<https://github.com/vega/vega-lite/blob/3b5f5d4c3f084420d8abbbfc7a8dd5bdbf7b1adc/examples/examples.test.ts>), [scripts/build-example.sh](<https://github.com/vega/vega-lite/blob/3b5f5d4c3f084420d8abbbfc7a8dd5bdbf7b1adc/scripts/build-example.sh>), [test/compile/mark/bar.test.ts](<https://github.com/vega/vega-lite/blob/3b5f5d4c3f084420d8abbbfc7a8dd5bdbf7b1adc/test/compile/mark/bar.test.ts>).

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

Nguồn ghim: [LICENSE](<https://github.com/observablehq/plot/blob/fddb8ce10b4a7dc459038321178d02ffa53dc2e8/LICENSE>), [CONTRIBUTING.md](<https://github.com/observablehq/plot/blob/fddb8ce10b4a7dc459038321178d02ffa53dc2e8/CONTRIBUTING.md>), [test/plot-snapshot.js](<https://github.com/observablehq/plot/blob/fddb8ce10b4a7dc459038321178d02ffa53dc2e8/test/plot-snapshot.js>), [test/plots/aapl-candlestick.ts](<https://github.com/observablehq/plot/blob/fddb8ce10b4a7dc459038321178d02ffa53dc2e8/test/plots/aapl-candlestick.ts>), [vitest.config.ts](<https://github.com/observablehq/plot/blob/fddb8ce10b4a7dc459038321178d02ffa53dc2e8/vitest.config.ts>), [src/marks/dot.js](<https://github.com/observablehq/plot/blob/fddb8ce10b4a7dc459038321178d02ffa53dc2e8/src/marks/dot.js>).

## pandera: schema tách khỏi backend kiểm, đăng ký lúc chạy (9/10)

**Là khuôn chuẩn cho:** Kiến trúc ba tầng (API - backend - engine) cho thư viện kiểm dữ liệu dùng được trên nhiều khung dataframe, cùng luật tương thích ngược cho người và agent.

[liên kết](https://github.com/unionai-oss/pandera/blob/e48026352e03f0d17c6631d5ea94a61fdd97d33b/AGENTS.md) · `unionai-oss/pandera` · license: MIT (LICENSE.txt, Copyright 2018 Niels Bantilan) · ★ 4.569 (2026-12-18) · đọc mã tại `e4802635`

Hồ sơ đầy đủ trong kho: [pandera](../15-ai-for-data/README.md#n2-pandera).

**Vì sao hay:**

- AGENTS.md (276 dòng) vẽ cây thư mục và nêu ba tầng: pandera/api (schema, model, check), pandera/backends (logic kiểm theo pandas, polars, pyspark, ibis) và pandera/engines (đăng ký kiểu dữ liệu).
- pandera/api/base/schema.py khai `BACKEND_REGISTRY: dict[tuple[type, type], type[BaseSchemaBackend]]` và register\_backend/get\_backend: schema ủy quyền kiểm cho backend đã đăng ký theo cặp (lớp schema, lớp dữ liệu).
- pandera/backends/pandas/register.py bọc đăng ký trong `@lru_cache` và đếm check đã đăng ký để đăng ký lại khi đổi cờ narwhals lúc chạy; builtin\_checks.py đăng ký từng check bằng decorator `@register_builtin_check`.
- AGENTS.md mục 'Backward Compatibility' cấm sửa test cũ cho vừa cài đặt mới và bắt PR sửa test phải có mục `## Backward compatibility`; adrs/ ghi quyết định (ADR 20260819-02 tách 'cột bắt buộc' khỏi 'giá trị nullable').

**Học được:**

- Tách đặc tả (schema) khỏi cơ chế thực thi (backend) bằng registry khoá theo cặp kiểu để thêm backend mà không đụng API.
- Check dựng sẵn đăng ký bằng decorator theo từng backend, đồng nhất tên.
- Nêu hợp đồng tương thích ngược trong file chỉ dẫn agent: không viết lại test cũ, cần mục giải thích khi đổi.
- Ghi quyết định gây tranh cãi bằng ADR có Context/Decision.

**Cách áp dụng:** Đọc AGENTS.md, pandera/api/base/schema.py, pandera/backends/pandas/register.py rồi adrs/20260819-02. Bắt chước khi thiết kế thư viện đa backend (dataframe, DB, engine) cần mở rộng bằng plug-in.

**Tránh/giới hạn:** Tôi chỉ duyệt container.py (1.049 dòng) bằng grep. Repo đã chuyển tổ chức (README trỏ pandera-dev) nên URL có thể đổi. Cờ narwhals còn mới, chưa kiểm. Không chạy test.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `pandera/api/base/schema.py`, `pandera/backends/pandas/register.py`, `pandera/backends/pandas/builtin_checks.py`, `adrs/20260819-02-dataframe-model-optionality.md`, `LICENSE.txt`.

Nguồn ghim: [AGENTS.md](<https://github.com/unionai-oss/pandera/blob/e48026352e03f0d17c6631d5ea94a61fdd97d33b/AGENTS.md>), [pandera/api/base/schema.py](<https://github.com/unionai-oss/pandera/blob/e48026352e03f0d17c6631d5ea94a61fdd97d33b/pandera/api/base/schema.py>), [pandera/backends/pandas/register.py](<https://github.com/unionai-oss/pandera/blob/e48026352e03f0d17c6631d5ea94a61fdd97d33b/pandera/backends/pandas/register.py>), [adrs/20260819-02-dataframe-model-optionality.md](<https://github.com/unionai-oss/pandera/blob/e48026352e03f0d17c6631d5ea94a61fdd97d33b/adrs/20260819-02-dataframe-model-optionality.md>).

## makemore: một file, sáu họ mô hình chuỗi cùng một giao diện (8/10)

**Là khuôn chuẩn cho:** Một script duy nhất so sánh Bigram, MLP, RNN, GRU, BoW và Transformer trên cùng dữ liệu, cùng vòng huấn luyện và cùng CLI.

[liên kết](https://github.com/karpathy/makemore/blob/988aa59e4d8fefa526d06f3b453ad116258398d4/makemore.py) · `karpathy/makemore` · license: MIT (xem LICENSE) · ★ 4.654 (2026-12-18) · đọc mã tại `988aa59e`

**Vì sao hay:**

- makemore.py (719 dòng) định nghĩa các lớp Bigram, MLP, RNN/GRUCell, CausalBoW/BoW và Transformer chung một ModelConfig dataclass (block\_size, vocab\_size, n\_layer, n\_embd, n\_embd2, n\_head).
- Cờ `--type` chọn họ mô hình (bigram|mlp|rnn|gru|bow|transformer) trong khi toàn bộ phần dữ liệu, huấn luyện, đánh giá giữ nguyên: so sánh công bằng vì chỉ đổi một biến.
- Vòng huấn luyện ghi test loss mỗi 500 bước, chỉ lưu model.pt khi test loss tốt nhất (`best_loss`), và in mẫu sinh mỗi 200 bước.
- InfiniteDataLoader tự thú nhận là hack ngay trong docstring, kèm `--seed` mặc định 3407 để tái lập.

**Học được:**

- Một dataclass config chung cho nhiều kiến trúc, mỗi lớp lấy trường nó cần.
- Đặt các biến thể mô hình sau cùng một hàm forward(idx, targets) -> (logits, loss) để vòng huấn luyện không biết kiểu mô hình.
- Lưu checkpoint theo điều kiện cải thiện trên tập kiểm, không lưu mù theo bước.
- Đánh giá định tính bằng mẫu sinh ra định kỳ cạnh loss định lượng.

**Cách áp dụng:** Đọc makemore.py từ ModelConfig xuống khối `if __name__` cuối file. Bắt chước khi cần benchmark nhiều kiến trúc trên một bài toán nhỏ, trong dự án thử nghiệm ML.

**Tránh/giới hạn:** Chỉ có một file nên không test tự động và không CI; dữ liệu names.txt là tên người (kiểm điều kiện dùng nếu đem sang dữ liệu thật). Tôi chỉ đọc, không chạy huấn luyện.

Điểm: nổi tiếng 2/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `makemore.py`, `LICENSE`.

Nguồn ghim: [makemore.py](<https://github.com/karpathy/makemore/blob/988aa59e4d8fefa526d06f3b453ad116258398d4/makemore.py>).

## Hands-On ML 3: notebook dự án ML đầu-cuối và checklist 8 bước (7/10)

**Là khuôn chuẩn cho:** Khuôn trình bày một dự án ML đầu-cuối (dữ liệu -> tập kiểm -> pipeline -> tinh chỉnh -> lưu mô hình) trong notebook có kiểm phiên bản và seed.

[liên kết](https://github.com/ageron/handson-ml3/blob/ef1c9f5ab11083584635b9b3a7846f49c58a6084/02_end_to_end_machine_learning_project.ipynb) · `ageron/handson-ml3` · license: Apache-2.0 (LICENSE; README không nêu thêm điều kiện cho nội dung sách) · ★ 14.702 (2026-12-18) · đọc mã tại `ef1c9f5a`

**Vì sao hay:**

- 02\_end\_to\_end\_machine\_learning\_project.ipynb có 286 cell; đầu notebook assert phiên bản (`sys.version_info >= (3, 7)`, Scikit-Learn >= 1.0.1) trước khi chạy gì khác.
- Tách tập kiểm sớm và có chủ đích: đi từ hàm tự viết, hash crc32 theo định danh, tới train\_test\_split với random\_state=42 và StratifiedShuffleSplit theo income\_cat, kèm tính xác suất mẫu lệch 10,7%.
- Dùng Pipeline/ColumnTransformer, lớp ClusterSimilarity(BaseEstimator, TransformerMixin), rồi GridSearchCV, RandomizedSearchCV, khoảng tin cậy bootstrap và lưu mô hình bằng joblib.
- ml-project-checklist.md liệt kê 8 bước từ 'Frame the problem' tới 'Launch, monitor, and maintain' với từng câu hỏi đánh số.

**Học được:**

- Khóa phiên bản thư viện bằng assert ở đầu notebook để lỗi môi trường hiện ngay.
- Tách và đóng băng tập kiểm trước khi khám phá để tránh rò rỉ dữ liệu; phân tầng theo biến quan trọng.
- Gói tiền xử lý thành Pipeline để cùng một biến đổi dùng cho huấn luyện, CV và suy luận.
- Đánh dấu cell phụ trợ là `# extra code` để tách luồng chính khỏi phần minh hoạ.

**Cách áp dụng:** Đọc ml-project-checklist.md rồi notebook chương 2 theo thứ tự cell. Dùng làm khung cho báo cáo/notebook ML tabular và danh sách việc cho dự án dữ liệu.

**Tránh/giới hạn:** Notebook kèm nội dung sách thương mại và hình ảnh trong images/: chỉ học cấu trúc, không chép văn bản hay hình. Dùng API scikit-learn 1.x và monkey patch cho 1.0.\*, có thể cũ. Tôi chỉ đọc cấu trúc cell, không chạy.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 1/2. Đã đọc: `02_end_to_end_machine_learning_project.ipynb`, `ml-project-checklist.md`, `requirements.txt`, `LICENSE`.

Nguồn ghim: [02\_end\_to\_end\_machine\_learning\_project.ipynb](<https://github.com/ageron/handson-ml3/blob/ef1c9f5ab11083584635b9b3a7846f49c58a6084/02_end_to_end_machine_learning_project.ipynb>), [ml-project-checklist.md](<https://github.com/ageron/handson-ml3/blob/ef1c9f5ab11083584635b9b3a7846f49c58a6084/ml-project-checklist.md>).
