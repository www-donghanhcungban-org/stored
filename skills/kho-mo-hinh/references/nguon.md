# Nguồn

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Các bước chưa được chạy lại trên dự án thật.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [wshobson/agents](https://github.com/wshobson/agents) `6bd8827` | `llm-finetuning`: finetuning-method-selection, lora-qlora-recipes, dataset-curation, quantized-export, eval-harness-first, checkpoint-promotion, preference-optimization, grpo-rlvr-training; một phần trace-to-training-data, dgx-spark | MIT | Cổng thăng cấp, bộ nhớ, lỗi mẫu hội thoại, lỗi im lặng của Unsloth, thử khói sau khi xuất |
| [huggingface/skills](https://github.com/huggingface/skills) `a369959` | trl-training, hf-mem, hf-cloud-serving-image-selection | Apache-2.0 (hf-mem ghi MIT ở đầu tệp) | Tính bộ nhớ, chọn phần mềm phục vụ, trạng thái TGI |
| [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) `773a529` | peft, unsloth, vllm, llama-cpp, gguf, lm-evaluation-harness, ml-training-recipes; một phần axolotl, awq | MIT | Chỉnh vLLM, mốc theo lượng văn bản, lệnh `lm_eval`, triệu chứng huấn luyện |
| [Trang nền của kho](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/13-mo-hinh-chi-tiet.md) | toàn trang | kho này | Bảng dung lượng llama.cpp, an toàn vLLM, thứ tự trước khi huấn luyện |

## Chỗ các nguồn không khớp và cách chọn

| Điểm | Khác nhau | Kho chọn |
|---|---|---|
| Số dòng tối thiểu | 50, 100, 1.000 | 50 để thử đường ống, tăng dần tới khi đường điểm phẳng |
| `lora_alpha` | 2r, hoặc bằng r | 2r; bằng r cũng chấp nhận |
| Hết bộ nhớ | PEFT: bớt lớp; wshobson: không bớt | Giảm lô, độ dài, hạng trước |
| Kiểu số | ví dụ PEFT dùng fp16; các nguồn khác bf16 | bf16 |
| QLoRA 70B | 24 GB; hoặc 40–48 GB | Theo phép nhân trọng số, 24 GB không đủ |
| Thử khói GGUF | `llama-cli`; `llama-completion` | `llama-completion` |
| Dựng llama.cpp | `make`; `cmake` | `cmake` |
| Cổng `/metrics` của vLLM | riêng 9090; cùng cổng API | Theo tài liệu vLLM, kiểm bằng `--help` |

## Chưa chắc

- Nghiên cứu 240 lượt chạy và chuỗi 46, 64, 72, 46 lấy lại từ wshobson, chưa mở nguồn gốc.
- Ngưỡng gần trùng 0,92 và tỷ lệ chống quên 10–30% chưa có số cho tiếng Việt.
- Mốc fp8, NVFP4 theo đời GPU thay đổi theo bản vLLM.
