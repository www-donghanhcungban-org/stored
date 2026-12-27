# 13 · Huấn luyện và phục vụ mô hình

**Đích:** mô hình tinh chỉnh thắng rõ phương án không tinh chỉnh trên việc của bạn, và phục vụ được với độ trễ, giá đã định.

Gồm các hạng mục: `model-training`, `data-curation`, `inference`.

> Làm một việc cụ thể: xem [huấn luyện, phục vụ mô hình theo 12 loại việc](13-mo-hinh-chi-tiet.md) (chạy tại máy, nén, phục vụ, dữ liệu, LoRA).

## Thế nào là đạt

| Kiểm | Ngưỡng | Cách đo | Căn cứ |
|---|---|---|---|
| Có bộ đánh giá trước | Có trước khi tạo dữ liệu huấn luyện | Xem [nhóm 06](06-prompt-danh-gia-ai.md) | [OpenAI](https://developers.openai.com/api/docs/guides/supervised-fine-tuning): chỉ tinh chỉnh sau khi đã có evals |
| Thắng mốc gốc | Hơn prompt tốt nhất của model gốc trên tập giữ lại, vượt dao động giữa các lần chạy | Chạy nhiều seed | Đề xuất |
| Không quên | Khả năng chung không giảm quá mức đã đặt | [EleutherAI/lm-evaluation-harness](../07-eval-observability/README.md#ch-lm-evaluation-harness) cộng bộ ca riêng | Ngưỡng tự đặt |
| Không rò rỉ | Không có mẫu thử nằm trong tập huấn luyện, kể cả gần giống | Trùng nguyên văn: [google-research/deduplicate-text-datasets](../24-ai-data-engineering/README.md#n2-deduplicate-text-datasets) (mã nghiên cứu, commit cuối 5/2024). Gần giống: MinHash của [huggingface/datatrove](../24-ai-data-engineering/README.md#datatrove). Câu diễn đạt lại vẫn lọt, phải đọc tay mẫu nghi ngờ | Đề xuất |
| Phục vụ | Thời gian ra token đầu, tốc độ sinh, thông lượng, ở phân vị 95 và mức tải thật | Thử tải với độ dài thật | Ngưỡng tự đặt |
| Quyền | Biết license của model gốc, dữ liệu và đầu ra | Phiếu kê khai mô hình | [Hugging Face model card](https://huggingface.co/docs/hub/model-cards) |

## Làm theo thứ tự

1. **Thử theo thang rẻ trước:** prompt tốt → vài ví dụ → RAG → model lớn hơn → tinh chỉnh. Tinh chỉnh hợp với định dạng, giọng văn, phân loại hẹp, hoặc ép model nhỏ làm việc của model lớn. Nó không phải cách tốt để nạp kiến thức hay thay đổi.
2. **Bắt đầu nhỏ:** khoảng 50 ví dụ viết kỹ rồi đánh giá. Theo OpenAI, 50 ví dụ mà không thấy tác động thì nên xem lại bài toán hoặc prompt trước khi thêm dữ liệu.
3. **Làm sạch dữ liệu:** bỏ trùng, bỏ mẫu sai nhãn, che dữ liệu cá nhân, cân các nhóm. **Đọc tay 100 mẫu ngẫu nhiên** (đề xuất).
4. **Chia tập theo nguồn hoặc thời gian**, không chia ngẫu nhiên từng dòng khi các dòng liên quan nhau.
5. **LoRA hoặc QLoRA trước.** Kiểm đúng mẫu hội thoại của model; sai mẫu là lỗi phổ biến và khó thấy.
6. **Thử nhanh:** cho học thuộc 10 mẫu. Không học thuộc nổi thì đường ống có lỗi.
7. **Theo dõi** lỗi trên tập kiểm và mẫu sinh ra, dừng khi hết tiến bộ.
8. **Phục vụ:** chọn mức lượng tử hóa bằng bộ đánh giá của mình, không bằng con số chung. Ghim phiên bản model, tokenizer, mẫu hội thoại và máy phục vụ cùng nhau.

## Công cụ tối thiểu

| Cần | Chọn | Ghi chú |
|---|---|---|
| Tinh chỉnh dễ bắt đầu | [hiyouga/LlamaFactory](../25-model-adaptation-post-training/README.md#llamafactory) hoặc [unslothai/unsloth](../25-model-adaptation-post-training/README.md#unsloth) | Unsloth: phần lõi Apache-2.0, Studio AGPL |
| Thư viện nền | [huggingface/trl](../25-model-adaptation-post-training/README.md#trl) + [huggingface/peft](../25-model-adaptation-post-training/README.md#peft) | |
| Lọc văn bản lớn | [huggingface/datatrove](../24-ai-data-engineering/README.md#datatrove) | |
| Tìm nhãn sai | [cleanlab/cleanlab](../24-ai-data-engineering/README.md#cleanlab) | |
| Dữ liệu tổng hợp | [argilla-io/distilabel](../24-ai-data-engineering/README.md#distilabel) | Kiểm điều khoản của model sinh dữ liệu |
| Chạy trên máy cá nhân | [ollama/ollama](../10-local-llm-rag-memory/README.md#ch-ollama) hoặc [ggml-org/llama.cpp](../10-local-llm-rag-memory/README.md#ch-llama-cpp) | Không mở cổng ra mạng khi chưa có xác thực |
| Phục vụ nhiều người | [vllm-project/vllm](../10-local-llm-rag-memory/README.md#ch-vllm) | |
| Nén model | [vllm-project/llm-compressor](../10-local-llm-rag-memory/README.md#n2-llm-compressor) | |

## Sai hay gặp

- Tinh chỉnh để "dạy kiến thức công ty", rồi phải làm lại mỗi khi tài liệu đổi.
- Dữ liệu do model sinh, model khác khen, không người nào đọc.
- Chọn điểm dừng theo chính tập dùng để báo cáo kết quả.
- Tải model dạng pickle từ nguồn lạ. Ưu tiên [safetensors/safetensors](../10-local-llm-rag-memory/README.md#nt-safetensors).
- So hai cấu hình khác nhau về độ dài đầu ra rồi kết luận bên nào nhanh.

## Câu giao việc

> Việc: [phân loại phiếu hỗ trợ thành 12 nhóm]. Có [800] mẫu đã gán nhãn. Bước 1: mốc gốc bằng prompt tốt nhất trên 150 mẫu giữ lại, chia theo tháng. Bước 2: chỉ tinh chỉnh nếu mốc gốc chưa đạt [ngưỡng]. Báo theo từng nhóm, kèm ma trận nhầm lẫn, dao động qua 3 seed, giá và độ trễ. Nêu rõ khi nào không đáng tinh chỉnh.

## Nguồn và giới hạn

Trang OpenAI đọc ngày 27/12/2026 ghi dịch vụ tinh chỉnh tự phục vụ của họ **đã đóng từ 15/12/2026**; ở đây chỉ dùng lời khuyên về số mẫu và thứ tự làm. Kho chưa huấn luyện model nào. Chi tiết: [mục 25](../25-model-adaptation-post-training/README.md), [mục 10](../10-local-llm-rag-memory/README.md).
