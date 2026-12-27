# 06 · Prompt và đánh giá AI

**Đích:** biết chắc một thay đổi làm hệ thống tốt lên hay xấu đi, trước khi người dùng biết.

Gồm các hạng mục: `prompt`, `eval-observability` (phần đánh giá, benchmark và tracing LLM).

> Làm một việc cụ thể: xem [prompt và đánh giá AI theo 13 loại việc](06-danh-gia-chi-tiet.md) (bộ ca, cách chấm, RAG, agent, chọn model, ghi vết).

## Thế nào là đạt

| Kiểm | Ngưỡng | Cách đo | Căn cứ |
|---|---|---|---|
| Bộ ca | Bắt đầu 20–50 việc lấy từ lỗi thật | Đếm, ghi nguồn từng ca | [Anthropic, evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) |
| Cân bằng | Có ca nên làm và ca không nên làm | Đếm hai phía | Như trên |
| Độc lập | Mỗi lần chạy bắt đầu từ môi trường sạch | Tạo lại môi trường | Như trên |
| Chấm kết quả | Chấm sản phẩm cuối, không bắt buộc đường đi | Kiểm trạng thái cuối | Như trên |
| Người chấm bằng model | Khớp với người trên mẫu đã chấm tay, báo rõ độ khớp | So trên 100–200 ví dụ có nhãn người cho mỗi loại lỗi, ít nhất 50 đạt và 50 không đạt; dưới mức đó chỉ là thăm dò | [Hamel Husain, evals FAQ](https://hamel.dev/blog/posts/evals-faq/) |
| Tập giữ lại | Không dùng để sửa prompt; chỉ chạy khi chốt | Tách tệp, ghi lần chạy | Đề xuất |

## Làm theo thứ tự

1. **Định nghĩa "đúng" bằng ví dụ.** Hai người cùng chấm 20 ca. Còn cãi nhau thì tiêu chí chưa rõ, chưa đo được.
2. **Chọn cách chấm rẻ nhất còn đúng:** so khớp hoặc chạy test → luật kiểm định dạng → model chấm đạt hay không đạt cho từng loại lỗi → người chấm. Ưu tiên bên trái.
3. **Chạy mốc gốc** với prompt ngắn nhất. Nhiều khi thế là đủ.
4. **Đọc bản ghi.** Điểm thấp có thể do bộ chấm sai chứ không phải hệ thống.
5. **Sửa một thứ mỗi lần:** đề bài, ví dụ, ngữ cảnh, công cụ, rồi mới đến model.
6. **Chạy lặp** để biết độ dao động. Chênh lệch nhỏ hơn dao động thì coi như chưa khác.
7. **Đưa vào CI:** bộ nhỏ chạy mỗi PR, bộ lớn chạy trước phát hành.
8. **Nối với thực tế:** lấy mẫu phiên thật đã che dữ liệu riêng, ca hỏng quay lại thành ca kiểm.

### Khung prompt đủ dùng

Vai trò và bối cảnh → việc cần làm → dữ liệu đầu vào, có thẻ phân ranh → ràng buộc kèm **lý do** → 2–3 ví dụ khác nhau, có ca biên → định dạng đầu ra → phải làm gì khi thiếu thông tin. Dữ liệu dài đặt trước câu hỏi. Cần JSON thì dùng tính năng đầu ra có cấu trúc rồi vẫn kiểm bằng schema.

## Công cụ tối thiểu

| Cần | Chọn | Ghi chú |
|---|---|---|
| So prompt và model nhanh | [promptfoo/promptfoo](../07-eval-observability/README.md#core-eval-validity) | Tắt cache khi đo dao động |
| Đánh giá agent nghiêm túc | [UKGovernmentBEIS/inspect_ai](../07-eval-observability/README.md#core-eval-validity) | Có sandbox |
| Tối ưu prompt theo số đo | [stanfordnlp/dspy](../17-prompt-engineering/README.md#factory-prompt-release-2026-11-04) | Chỉ có ích khi đã có bộ ca và cách chấm |
| Ghi vết | [langfuse/langfuse](../07-eval-observability/README.md#ch-langfuse) | Tự host được phần lõi; che dữ liệu trước khi gửi |
| Chấm đường đi khi cần | [langchain-ai/agentevals](../03-agentic-patterns-loops/README.md#factory-trajectory-oracles-2026-11-04) | Dùng khi thứ tự bước là yêu cầu thật |
| Dò lỗ hổng | [NVIDIA/garak](../12-ai-security-guardrails/README.md#factory-2026-11-04-garak) | Xem [nhóm 09](09-bao-mat.md) |

## Sai hay gặp

- Sửa prompt theo một ví dụ vừa thấy, làm hỏng mười ví dụ khác.
- Dùng điểm benchmark công khai thay cho bộ ca của mình.
- Model chấm chính bài của nó, thích câu dài và câu đứng trước.
- Báo điểm trung bình mà giấu nhóm bị tệ đi.
- Prompt toàn chữ in hoa "TUYỆT ĐỐI" thay vì nói lý do.

## Câu giao việc

> Đây là 30 ca trong `eval/cases.jsonl` và prompt hiện tại. Viết bộ chấm, ưu tiên kiểm bằng mã; chỗ nào phải dùng model chấm thì viết một câu hỏi đạt hay không đạt cho từng loại lỗi và đo độ khớp với nhãn của tôi (30 ca mới là thăm dò). Chạy mốc gốc 5 lần, báo trung bình và dao động. Sau đó thử tối đa 3 thay đổi, mỗi lần một thứ. Giữ 10 ca trong `eval/holdout.jsonl` tới lúc chốt. Bảng cuối nêu cả ca bị tệ đi.

## Nguồn và giới hạn

Bài của Anthropic đọc nguyên văn ngày 27/12/2026; trang hỏi đáp của Hamel Husain đọc một phần cùng ngày. Khung prompt là tổng hợp thực hành, chưa được đo trong kho. Chi tiết: [mục 07](../07-eval-observability/README.md), [mục 17](../17-prompt-engineering/README.md).
