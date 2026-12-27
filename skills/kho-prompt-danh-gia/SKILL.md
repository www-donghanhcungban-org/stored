---
name: kho-prompt-danh-gia
description: "Viết và sửa prompt có căn cứ, lập bộ ca thử, chấm bằng mã và bằng model đã đo với người, so hai phiên bản, chọn model, ghi vết và theo dõi chi phí của tính năng AI. Dùng khi prompt lúc đúng lúc sai, sửa prompt được ca này hỏng ca kia, không biết bản mới có tốt hơn thật không, muốn đo chất lượng chatbot, cho AI chấm AI, model trả JSON sai hoặc bịa, phân vân dùng model nào cho rẻ, tiền API tăng không rõ vì sao. Bịa khi hỏi trên tài liệu dùng kho-rag; gói công cụ viết mã dùng kho-vong-lap-agent; model riêng cho tiếng Việt dùng kho-viet-nam. Keywords: prompt engineering, evals, LLM judge, golden dataset, error analysis, structured output, tracing, Langfuse, promptfoo, model selection."
---

# Prompt và đánh giá

Đọc lỗi thật trước, rồi mới viết bộ chấm, rồi mới sửa prompt. Làm ngược lại là tối ưu một con số không ai cần.

## Chọn nhánh

| Tình huống | Làm |
|---|---|
| "Muốn đo chất lượng", chưa biết đang sai gì | Quy trình dưới đây, từ bước 1 |
| Có vết hoặc lời phàn nàn, cần bộ ca | [đọc lỗi và bộ ca](references/doc-loi-va-bo-ca.md) |
| Cần chấm tự động, cho AI chấm AI | [chấm điểm](references/cham-diem.md) |
| Prompt sai, JSON hỏng, bịa, viết prompt mới | [viết và sửa prompt](references/viet-va-sua-prompt.md) |
| Bản mới có hơn không, chọn model, ghi vết, tiền | [so sánh và vận hành](references/so-sanh-va-van-hanh.md) |

Viết một prompt dùng một lần: chỉ cần phần "Viết bản đầu" trong [viết và sửa prompt](references/viet-va-sua-prompt.md), không cần bộ ca.

Đo khâu tìm của hỏi đáp tài liệu: skill `kho-rag`. Thiết kế công cụ và quyền của agent: `kho-xay-agent`. Viết `AGENTS.md`, skill cho agent viết mã: `kho-agent-code`.

## Quy trình

1. **Lấy vết.** Khoảng 100 lượt thật đã che dữ liệu; chưa có thì bật ghi vết, hoặc dựng ca theo cách hai bước.
   Xong khi: mở được prompt đã ráp và mọi bước của một lượt bất kỳ.
2. **Đọc và gom lỗi.** Người hiểu nghiệp vụ ghi lỗi đầu tiên của từng vết, sau 30–50 vết mới gom nhóm.
   Xong khi: có bảng nhóm lỗi kèm số đếm, và 20 vết mới không ra nhóm mới.
3. **Sửa cái hiển nhiên.** Prompt chưa từng yêu cầu, thiếu dữ liệu, lỗi mã, hết trần token.
   Xong khi: mỗi nhóm lỗi còn lại đã được thử sửa ít nhất một lần.
4. **Lập bộ ca** 20–50 ca từ nhóm lỗi còn lại, gồm cặp hỏng và gần giống mà đúng, ca phải từ chối. Khóa một phần lại.
   Xong khi: hai người chấm cùng ca ra cùng kết quả, và bản hiện tại chưa đạt 100%.
5. **Viết bộ chấm.** Mã trước; model chỉ cho tiêu chí mã không làm được, mỗi kiểu lỗi một câu hỏi đạt hay hỏng.
   Xong khi: bộ chấm bắt được các bản làm sai có chủ ý; model chấm qua `python3 scripts/do_giam_khao.py nhan.jsonl` ở mức đã đặt.
6. **Sửa từng thứ một**, chạy cả bộ, ghi cả lần thử bị loại.
   Xong khi: có bảng ca mới đúng và ca mới hỏng cho từng bản.
7. **Quyết trên phần khóa.** Dùng bảng ở [so sánh và vận hành](references/so-sanh-va-van-hanh.md).
   Xong khi: hơn ngoài mức dao động và không nhóm nào tụt, hoặc viết rõ "chưa phân biệt được".
8. **Giữ cho khỏi tụt.** Ca hồi quy chạy mỗi lần đổi prompt, model, công cụ; hẹn ngày đọc lại vết.
   Xong khi: cố tình làm hỏng prompt thì cổng đỏ.

## Bẫy

- Mở đầu bằng "chấm độ hữu ích 1–5". Không ai thống nhất được 3 khác 4 chỗ nào, và điểm đó không chỉ ra phải sửa gì.
- "Model chấm khớp người 95%" khi 95% ca vốn đạt. Đòi hai số riêng: bắt đúng ca tốt, bắt đúng ca xấu.
- "Tăng từ 41 lên 43 trên 50". Nhìn ca mới đúng và ca mới hỏng; chênh cỡ đó thường là nhiễu.
- Chạy 20 ca 5 lần rồi coi là 100 mẫu.
- Vá từng ca bằng câu cấm viết hoa. Vài tuần sau các câu cấm mâu thuẫn nhau.
- Lượt lỗi, hết giờ bị bỏ khỏi mẫu số, nên hệ thống càng hỏng điểm càng đẹp.
- Ví dụ trong prompt lấy từ chính bộ ca chấm.
- Bắt buộc điền mọi trường JSON: đúng khuôn 100%, số thì bịa.
- Đổi model và prompt cùng lúc, rồi không biết cái nào có công.
- Tin trí nhớ về tên, giá, tham số của model. Tra trang chính thức.

## Kiểm trước khi báo xong

- [ ] Mỗi bộ chấm trỏ về một nhóm lỗi đã thấy trong vết thật.
- [ ] Bộ chấm đã thử với đáp án đúng và đáp án cố tình sai.
- [ ] Model chấm có TPR, TNR, số nhãn, phiên bản ghim; đo trên phần khóa đúng một lần.
- [ ] Báo cáo có số ca, số không kiểm được, ca mới hỏng, không chỉ một trung bình.
- [ ] Không có dữ liệu cá nhân trong bộ ca, vết, git.
- [ ] Prompt nằm trong git kèm kết quả của đúng phiên bản đó.

## Cần người quyết

Thế nào là đạt với việc của họ; gắn nhãn; lỗi nào không được phép xảy ra dù một lần; mức đủ để dùng; dữ liệu khách được gửi cho nhà cung cấp nào và lưu bao lâu; trần tiền; bật bản mới cho khách.

## Giao lại

Bảng nhóm lỗi · bộ ca và cách thêm · bộ chấm kèm độ khớp với người · bảng so bản cũ và mới theo ca · prompt đã chọn và các bản đã loại · điều chưa kết luận được · lệnh chạy lại.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
