# Nén và phục vụ

## Có vừa máy không

```text
KV mỗi token = 2 × số lớp × số đầu KV × cỡ mỗi đầu × byte
bộ nhớ      = trọng số + KV mỗi token × ngữ cảnh × số luồng + phần chừa
```

`scripts/uoc_bo_nho.py` tính từ `config.json`; mã thoát 0 là vừa, 2 là không vừa, 1 là sai đầu vào hoặc kiến trúc nó không tính được. Mô hình lai như Nemotron-H, Qwen3-Next chỉ có KV ở vài lớp, nhân cho mọi lớp là ra số lớn gấp nhiều lần, nên script từ chối: dùng công cụ dưới đây. Công cụ đầy đủ hơn, đọc thẳng từ kho mô hình: `uvx hf-mem <mô hình>` (Hugging Face); nhớ truyền độ dài ngữ cảnh và số luồng thật, vì mặc định nó lấy ngữ cảnh tối đa của mô hình và một luồng.

Số luồng thật lấy từ nhật ký. Ngữ cảnh là vào **cộng** ra.

## Chọn mức nén

| Nơi chạy | Mặc định | Đổi khi |
|---|---|---|
| Máy cá nhân, llama.cpp | GGUF Q4_K_M có ma trận quan trọng | Q5_K_M hoặc Q6_K khi viết mã, toán, hoặc bộ ca tiếng Việt tụt |
| vLLM, GPU Ada (RTX 4090, L4, L40S), Hopper trở lên | FP8 | Bản 16 bit khi còn chỗ và cần đúng từng số |
| vLLM, GPU Turing, Ampere (A100, A10) | AWQ 4 bit khi thiếu chỗ | FP8 khi còn chỗ, ngữ cảnh dài, mã, toán: vẫn chạy nhưng chỉ nén trọng số (W8A16) |
| GPU Blackwell | FP8, thử NVFP4 | NVFP4 không dành cho GB10 (wshobson) |

Cỡ thật của Q4_K_M: khoảng 4,9 bit mỗi trọng số chứ không phải 4. 8B từ 32,1 GB ở 32 bit (khoảng 16 GB ở 16 bit) còn 4,9 GB; 70B từ 280,9 GB ở 32 bit (khoảng 140 GB ở 16 bit) còn 43,1 GB (llama.cpp).

Ngữ cảnh dài, mã, toán và gọi công cụ chịu nén kém nhất: giữ 8 bit trừ khi bộ ca nói khác. Chấm tiếng Việt thành nhóm riêng, vì dữ liệu hiệu chỉnh mặc định thường là tiếng Anh; dùng văn bản tiếng Việt thật làm dữ liệu hiệu chỉnh.

## Từ adapter tới bản phục vụ

1. Nạp lại mô hình gốc **đúng mã phiên bản** ở 16 bit, không nạp bản 4 bit.
2. Gộp adapter, lưu, chạy ca mẫu. Bước này gần như không mất gì: nhiệt độ 0 phải ra cùng câu trả lời.
3. Nén từ bản 16 bit đã gộp. Không nén lại bản đã nén.
4. Chạy ca mẫu trong **đúng phần mềm phục vụ**. Bước này có mất: so kết luận của bộ chấm, không so từng chữ.

Đọc triệu chứng sau khi xuất: chữ rác hoặc nói mãi là sai mẫu hội thoại; câu trôi chảy nhưng vô nghĩa thường là lớp đầu ra (`lm_head`) bị nén.

Có thể không gộp mà để vLLM nạp adapter lúc chạy: hợp khi nhiều adapter chung một mô hình gốc. Adapter chỉ đúng với đúng mã phiên bản gốc.

## GGUF với llama.cpp

```bash
python convert_hf_to_gguf.py THU_MUC --outfile f16.gguf --outtype f16
llama-imatrix  -m f16.gguf -f hieu_chinh.txt -o imatrix.dat
llama-quantize --imatrix imatrix.dat f16.gguf ra-Q4_K_M.gguf Q4_K_M
llama-completion -m ra-Q4_K_M.gguf -p "..." -n 128
```

- Thử khói bằng `llama-completion`. `llama-cli` mở giao diện trò chuyện và treo khi chạy trong script (wshobson).
- Dựng bằng `cmake`; hướng dẫn `make LLAMA_CUDA=1` còn gặp ở vài skill là cách cũ.
- Đặt ngữ cảnh rõ bằng `-c`. `-np` chia ngữ cảnh đó cho nhiều luồng, nên tăng luồng mà không tăng `-c` làm mỗi luồng ngắn đi: kiểm số in ra lúc khởi động.
- llama.cpp tự thêm token mở đầu; chuỗi bạn gửi đừng có sẵn.
- Cỡ tệp hiệu chỉnh: nguồn nói từ vài trăm KB (wshobson) tới cỡ 100 MB (Orchestra). Bắt đầu nhỏ nhưng đúng miền, đúng ngôn ngữ.

## vLLM

Chạy cấu hình mặc định, đo, rồi đổi từng thứ.

| Triệu chứng | Thử |
|---|---|
| Hết bộ nhớ lúc khởi động | Giảm `--max-model-len` xuống nhu cầu thật |
| Hay bị dừng để tính lại (preemption) | Giảm `--max-num-seqs`, hoặc tăng `--gpu-memory-utilization` nếu đang đặt thấp. Bản vLLM mới trên GPU NVIDIA tự lấy hết chỗ trống khi không đặt cờ này |
| Chữ chảy giật | Giảm `--max-num-batched-tokens` |
| Ra chữ đầu chậm | Tăng `--max-num-batched-tokens`. Bộ đệm tiền tố đã bật mặc định: đưa phần chung lên đầu lời nhắc, giữ y nguyên từng ký tự, rồi xem tỷ lệ trúng đệm ở `/metrics` |
| Cần nhiều GPU | số đầu chú ý phải chia hết cho `--tensor-parallel-size`. Orchestra khuyên lũy thừa của 2, nhưng ràng buộc thật là phép chia hết |

- `/metrics` nằm ở cùng cổng API theo tài liệu vLLM; một skill ghi cổng riêng 9090. Theo tài liệu, và kiểm bằng `vllm serve --help` của bản đang cài.
- Khóa API chỉ che một số đường dẫn. Vẫn mở: `/invocations`, `/pooling`, `/classify`, `/score`, `/rerank` (chạy được mô hình), `/tokenize`, `/metrics`, `/scale_elastic_ep`, và `/adapters` khi cho nạp LoRA lúc chạy. Đặt sau cổng có đăng nhập, **chỉ cho qua** các đường `/v1/...` cần dùng, chặn mọi đường còn lại; danh sách chặn sẽ luôn thiếu. Không đặt `VLLM_SERVER_DEV_MODE=1` ở máy phục vụ thật.
- Không bật `--trust-remote-code` theo thói quen: cờ này chạy mã Python trong kho mô hình. Cần thì đọc mã, ghim mã phiên bản.
- Ưu tiên trọng số `safetensors`. Tệp pickle chạy được mã khi mở.
- TGI đã được lưu trữ, chỉ còn trong hướng dẫn cũ (Hugging Face); dự án mới đừng chọn.
- Mô hình xếp hạng lại (reranker): xem `architectures` trong `config.json`. `ForCausalLM` chạy vLLM, `ForSequenceClassification` hợp TEI (Hugging Face).

## Đo tải cho đúng

- Dùng phân bố độ dài thật; câu 20 token cho số đẹp giả.
- Trộn yêu cầu khác nhau, nếu không bộ đệm tiền tố làm đẹp kết quả.
- Tách thời gian ra chữ đầu với nhịp ra chữ; lấy p95, không lấy trung bình.
- So hai cấu hình ở cùng độ dài đầu ra.
- Tính tiền theo **việc xong**, gồm giờ máy rảnh, rồi so với giá API ngoài.
