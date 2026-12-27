# Chọn hướng: có nên huấn luyện không

## Câu hỏi quyết định

Hỏi "mô hình đang thiếu gì", không hỏi "nên dùng kỹ thuật nào".

| Thiếu | Hướng | Vì sao |
|---|---|---|
| Dữ kiện hay đổi: giá, tồn kho, quy định | RAG hoặc gọi công cụ | Huấn luyện đóng băng dữ kiện, không trích nguồn được |
| Hành vi còn đổi theo tuần | Prompt có ví dụ mẫu | Sửa trong một phút, không phải huấn luyện lại |
| Phân loại, gắn nhãn, rút vài trường, lượng lớn | Mô hình nhỏ chuyên việc, tiếng Việt có PhoBERT | Rẻ và nhanh hơn, có điểm tự tin để đẩy ca khó lên mô hình lớn |
| Giọng văn, định dạng, cách gọi công cụ đã ổn định, có ví dụ tốt | SFT bằng LoRA | Đây là việc LoRA làm tốt nhất |
| Có cặp "tốt hơn, kém hơn" | DPO, sau khi đã SFT | Chỉnh cái tinh, không dạy từ đầu |
| Chỉ có nút thích, không thích rời rạc | KTO | Không cần ghép cặp; đừng tự bịa vế còn lại để có cặp |
| Đáp án kiểm được bằng mã, mô hình **thỉnh thoảng** đã làm đúng | GRPO | Không bao giờ đúng thì phần thưởng toàn 0, không có gì để học |
| Ngôn ngữ hoặc chuyên ngành mô hình chưa từng thấy | Học tiếp trên văn bản thô rồi SFT | Tốn nhất, chỉ khi có rất nhiều văn bản |

Mốc theo lượng văn bản chuyên ngành (wshobson finetuning-method-selection): dưới 10 MB dùng RAG; 10–500 MB thì RAG kèm tinh chỉnh; trên 500 MB mới tính tới học tiếp trên văn bản thô. Đây là mốc kinh nghiệm của nguồn, không phải luật.

## Dừng ở đâu

- Chưa có bộ chấm hoặc chưa có mốc: dừng, dựng trước. wshobson coi đây là cổng cứng.
- Prompt đạt mức cần: dừng, không huấn luyện. Mô hình gốc bản sau thường làm bản tinh chỉnh thừa.
- Đổi thuật toán học hiếm khi cứu kết quả: nghiên cứu 240 lượt chạy mà wshobson dẫn cho thấy chọn hàm mất mát chênh khoảng 1 điểm, còn cỡ mô hình chênh khoảng 50 điểm. Kém xa mục tiêu thì đổi mô hình gốc hoặc sửa dữ liệu trước.

## Số ca chấm đủ để kết luận

Nửa khoảng tin cậy 95% ở tỷ lệ đúng 70%:

| Số ca | Nửa khoảng | Dùng được cho |
|---|---|---|
| 50 | khoảng 13 điểm | Chỉ thấy khác biệt rất lớn |
| 200 | khoảng 6,3 điểm | Thấy mức tăng lớn ở việc chính; sàng mức tụt khả năng chung |
| 1.300 | khoảng 2,5 điểm | Chốt là khả năng chung không tụt quá 5 điểm; so hai bản gần nhau |

Hai bản chạy trên **cùng** bộ ca thì so theo từng ca (bản nào đúng khi bản kia sai) sẽ nhạy hơn so hai tỷ lệ rời.

## DPO và GRPO: chỗ hay hỏng

**DPO.** Điểm khởi đầu của wshobson: β 0,1, tốc độ học 5e-7 đến 1e-6, 1–2 lượt. Tốc độ học của SFT mang sang DPO là quá lớn. Nếu vế "tốt" luôn dài hơn vế "kém", mô hình học viết dài; kiểm phân bố độ dài hai vế trước khi chạy.

**GRPO.**

- Đọc tay 50–100 câu sinh ra cùng điểm thưởng trước khi chạy. Thử câu rỗng, câu dài, câu lặp đáp án nhiều kiểu.
- Mỗi câu hỏi sinh ít nhất 8 lời giải (wshobson). Ít hơn thì phần so tương đối quá nhiễu.
- Dừng khi điểm thưởng tăng mà bộ chấm độc lập không tăng: mô hình đang lừa hàm chấm.

## Chọn mô hình gốc

1. Giấy phép cho phép việc bạn định làm, kể cả thương mại và phân phối bản sửa.
2. Có mẫu hội thoại chính thức; phần mềm phục vụ định dùng đã hỗ trợ kiến trúc đó.
3. Chấm tiếng Việt trên bộ ca của mình. Điểm xếp hạng tiếng Anh không nói gì về dấu, tên riêng, số tiền viết chữ.
4. Lấy cỡ nhỏ nhất đạt, vì cỡ quyết định tiền phục vụ mỗi tháng, còn tiền huấn luyện chỉ trả một lần.
