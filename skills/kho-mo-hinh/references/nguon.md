# Nguồn

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Các bước chưa được chạy lại trên dự án thật.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [wshobson/agents](https://github.com/wshobson/agents) `6bd8827` | `llm-finetuning`: finetuning-method-selection, lora-qlora-recipes, dataset-curation, quantized-export, eval-harness-first, checkpoint-promotion, preference-optimization, grpo-rlvr-training; một phần trace-to-training-data, dgx-spark | MIT | Cổng thăng cấp, mốc theo lượng văn bản, bộ nhớ, lỗi mẫu hội thoại, lỗi im lặng của Unsloth, thử khói sau khi xuất |
| [huggingface/skills](https://github.com/huggingface/skills) `a369959` | trl-training, hf-mem, hf-cloud-serving-image-selection | Apache-2.0 (hf-mem ghi MIT ở đầu tệp) | Tính bộ nhớ, chọn phần mềm phục vụ, trạng thái TGI |
| [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) `773a529` | peft, unsloth, vllm, llama-cpp, gguf, lm-evaluation-harness, ml-training-recipes; một phần axolotl, awq | MIT | Chỉnh vLLM, lệnh `lm_eval`, triệu chứng huấn luyện |
| [Trang nền của kho](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/13-mo-hinh-chi-tiet.md) | toàn trang | kho này | Bảng dung lượng llama.cpp, an toàn vLLM, thứ tự trước khi huấn luyện |

## Chỗ các nguồn không khớp và cách chọn

| Điểm | Khác nhau | Kho chọn |
|---|---|---|
| Số dòng tối thiểu | 50, 100, 1.000 | 50 để thử đường ống, tăng dần tới khi đường điểm phẳng |
| `lora_alpha` | 2r, hoặc bằng r | 2r; bằng r cũng chấp nhận |
| Hết bộ nhớ | Orchestra peft: bớt lớp; wshobson: không bớt | Giảm lô, độ dài, hạng trước |
| Kiểu số | ví dụ của Orchestra peft dùng fp16; các nguồn khác bf16 | bf16 |
| QLoRA 70B | Orchestra peft: 24 GB; nơi khác 40–48 GB | Theo phép nhân trọng số, 24 GB không đủ |
| Thử khói GGUF | `llama-cli`; `llama-completion` | `llama-completion` |
| Dựng llama.cpp | `make`; `cmake` | `cmake` |
| Cổng `/metrics` của vLLM | riêng 9090; cùng cổng API | Theo tài liệu vLLM, kiểm bằng `--help` |

## Đính chính theo tài liệu và mã gốc (27/12/2026)

| Điểm | Skill nguồn nói | Tài liệu, mã gốc |
|---|---|---|
| FP8 theo đời GPU | wshobson: Hopper trở lên, đời trước dùng AWQ | [Tài liệu vLLM](https://github.com/vllm-project/vllm/blob/main/docs/features/quantization/llm_compressor/fp8.md): Ada, Hopper, Blackwell chạy đủ; Turing, Ampere chỉ nén trọng số |
| Bộ đệm tiền tố | Orchestra: thêm `--enable-prefix-caching` | `vllm/config/cache.py` nhánh main: `enable_prefix_caching = True` sẵn |
| Đường dẫn không cần khóa | trang nền nêu ba đường | [Trang an toàn vLLM](https://github.com/vllm-project/vllm/blob/main/docs/usage/security.md) liệt kê hơn chục đường: dùng danh sách cho phép |
| Đệm trùng kết thúc | bản trước của skill này coi là nguyên nhân chung | TRL 1.8.0 `sft_trainer.py` đệm nhãn bằng -100 theo độ dài; chỉ bộ gom của transformers che theo mã đệm |
| KV theo từng lớp | công thức nhân đều mọi lớp | `config.json` thật: Qwen3-Next (`full_attention_interval`) và MiniMax-Text-01 (`attn_type_list`) có lớp chú ý tuyến tính mà không khai `layer_types`; Gemma 4 có `global_head_dim` riêng cho lớp toàn phần |
| `--gpu-memory-utilization` | tăng để có thêm KV | `docs/configuration/optimization.md` nhánh main: trên CUDA mặc định 1.0, đặt thấp hơn chỉ làm mất chỗ của KV |
| Cỡ gốc trong bảng llama.cpp | trang nền không ghi số bit | 32,1 GB và 280,9 GB là cỡ 32 bit (số tham số × 4 byte) |

## Chưa chắc

- Nghiên cứu 240 lượt chạy và chuỗi 46, 64, 72, 46 lấy lại từ wshobson, chưa mở nguồn gốc. wshobson nói chuỗi đó là nhiễu nằm trên một mức tụt thật, lớn; không phải "không có gì xảy ra".
- Ngưỡng gần trùng 0,92 và tỷ lệ chống quên 10–30% chưa có số cho tiếng Việt.
- Mốc FP8, NVFP4 theo đời GPU, bộ đệm tiền tố và danh sách đường mở thay đổi theo bản vLLM: kiểm lại với bản đang cài.
