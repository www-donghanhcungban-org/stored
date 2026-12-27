# Tinh chỉnh bằng LoRA

Tên tham số dưới đây lấy từ skill nói về TRL 1.8.0 và Unsloth 2026.7.x. Thư viện đổi nhanh: mở tài liệu của đúng bản đang cài (`pip show trl`) trước khi chạy.

## Cấu hình khởi đầu

| Mục | Giá trị | Ghi chú |
|---|---|---|
| Lớp gắn LoRA | mọi lớp tuyến tính (`all-linear`) | Phần MLP đóng góp nhiều nhất; chỉ gắn lớp chú ý là kiểu cũ |
| Hạng `r` | 16, lên 32 nếu thiếu khớp | Hạng rất cao gần như không đáng tiền với SFT nhỏ |
| `lora_alpha` | 2 × r | Unsloth cho phép bằng r; đừng để tỷ lệ dưới 1 |
| `lora_dropout` | 0 | Unsloth cần 0 để đi đường nhanh |
| Tốc độ học | 2e-4 | Cao hơn huấn luyện toàn phần khoảng 10 lần; chỉnh cái này trước mọi thứ khác |
| Lô hiệu dụng | dưới 32 | Bằng lô mỗi máy × tích lũy × số máy |
| Số lượt | 1–3 | |
| Kiểu số | bf16 | fp16 dễ tràn số; máy không có bf16 thì ghi rõ |
| QLoRA | nf4, tính bằng bf16 | Chỉ khi bản thường không vừa |

rsLoRA chỉ đáng thử khi `r` từ 32. Hết bộ nhớ thì giảm theo thứ tự: lô mỗi máy (tăng tích lũy), độ dài, bật lưu điểm gradient, QLoRA, rồi mới tới hạng. Skill `peft` của Orchestra gợi ý gắn ít lớp hơn; wshobson phản đối vì mất chất lượng ngay ở phần quan trọng nhất. Kho theo wshobson: bớt lớp là lựa chọn cuối.

## Đường chuẩn với TRL

- Dữ liệu cột `messages`; `SFTConfig(assistant_only_loss=True, max_length=...)`.
- `assistant_only_loss` cần mẫu hội thoại có thẻ `{% generation %}`. Thiếu thẻ thì TRL 1.8.0 **tự thay** bằng mẫu huấn luyện có sẵn nếu mẫu gốc khớp đúng từng ký tự với danh sách của nó; không khớp thì báo lỗi. Không thấy lỗi chưa có nghĩa là đang học đúng mẫu đi kèm mô hình.
- Gặp lỗi đó thì thêm thẻ vào bản sao của mẫu gốc, đặt token kết thúc lượt **bên trong** thẻ, chỉ nạp vào bộ nhớ, không ghi đè tệp của mô hình gốc. Đừng né bằng cách chuyển sang văn bản phẳng.
- Thấy cảnh báo "may not learn to stop" thì dừng, sửa mẫu rồi mới chạy: TRL không tự dừng.
- Tên cũ hay gặp trong ví dụ trên mạng: `tokenizer=` nay là `processing_class=`, `max_seq_length` nay là `max_length`.

**Nhìn phần được học.** Bắt buộc, trước mọi lần chạy thật:

```python
batch = next(iter(trainer.get_train_dataloader()))
giu = batch["labels"][0] != -100
print(tokenizer.decode(batch["input_ids"][0][giu]))
```

Phải thấy: chỉ lời trợ lý, có token kết thúc lượt. Bật gói nhiều mẫu vào một chuỗi thì giải mã 5–10 chuỗi, xem ranh giới mẫu. Gói mẫu cũng làm số bước mỗi lượt giảm mạnh, nên lịch tốc độ học theo số bước cũ sẽ sai.

## Unsloth: một chỗ báo lỗi, hai chỗ im lặng

Theo wshobson, ở bản 2026.7.x:

1. Không có đường `messages` với `assistant_only_loss=True`: báo lỗi ngay khi dựng trainer. wshobson chuyển hẳn sang TRL thuần; tài liệu Unsloth có `train_on_responses_only(trainer, instruction_part=..., response_part=...)`. Dùng cách nào cũng phải giải mã để kiểm.
2. Chỉ cần nạp thư viện là `trl.SFTTrainer` bị thay ngầm. Muốn chạy TRL thuần thì đừng nạp Unsloth trong cùng tiến trình.
3. `attn_implementation` bị bỏ qua không báo.

Chọn: một GPU, mô hình phổ biến, cần nhanh thì Unsloth. Cần đúng phần học và ít phép thuật thì TRL với PEFT. Nhiều GPU hoặc muốn cấu hình bằng tệp thì Axolotl.

## Bộ nhớ khi huấn luyện

- Trọng số: số tham số × byte (bf16 là 2, int8 là 1, nf4 là 0,5).
- AdamW: khoảng 8 byte cho mỗi tham số **được học**, bản 8 bit khoảng 2.
- Phần kích hoạt tăng theo lô × độ dài, thường là thứ làm tràn.

Skill `peft` của Orchestra nói QLoRA 70B vừa máy 24 GB. Riêng trọng số nf4 của 70B đã là 35 GB theo phép nhân, thực tế quanh 40 GB. Vì vậy một máy 24 GB không đủ nếu không đẩy bớt ra ngoài; wshobson lấy mốc 48 GB cho cỡ 65B.

## Đọc triệu chứng

| Thấy | Nghi trước tiên |
|---|---|
| Sinh mãi không dừng | Token kết thúc lượt nằm ngoài phần học (mẫu hội thoại, hoặc bộ gom che theo mã đệm), hoặc mẫu lúc chạy khác lúc học |
| Tự viết cả câu của người dùng | Tính lỗi trên cả chuỗi |
| Sai số không giảm | Tốc độ học, hoặc phần được học rỗng vì che hết |
| Sai số học xuống dưới 0,2, sai số kiểm đi lên | Học vẹt: bớt lượt, thêm dữ liệu khác loại |
| Sai số kiểm tốt mà câu sinh ra dở | Bộ kiểm cùng lỗi với tập học; đọc câu sinh |
| Tốt trong sổ tay, dở khi phục vụ | Mẫu hội thoại, hai token mở đầu, hoặc bước nén |
| Tiếng Việt lẫn tiếng Anh | Dữ liệu chống quên toàn tiếng Anh, hoặc mô hình gốc yếu tiếng Việt |

## Cổng thăng cấp

Đặt ngưỡng **trước** khi xem điểm.

1. Việc chính: hơn mốc nhiều hơn nửa khoảng tin cậy.
2. Khả năng chung (bộ chung nhỏ, chạy bằng `lm_eval` trên cả bản gốc lẫn bản mới, cùng phần mềm chạy): tụt tới 1 điểm coi là nhiễu; 2–5 điểm thì chạy lại hạt giống khác, chỉ qua khi lần chạy lại tụt không quá 1 điểm, còn lại là loại; hơn 5 điểm là loại. Khoảng cách từ mức tụt đo được tới mốc loại 5 điểm nhỏ hơn nửa khoảng tin cậy thì ghi "chưa đủ bằng chứng", không thăng cấp, và tăng số ca. 200 ca có nửa khoảng khoảng 6 điểm, nên đo được tụt 0 điểm vẫn chưa loại trừ mức tụt 5: cỡ đó chỉ để sàng. Quyết định cuối cần khoảng 1.300 ca, nửa khoảng 2,5 điểm (wshobson).
3. Ca vàng: 20–50 ca không được phép sai, sai một là loại (đề xuất).
4. Không ai chọn mốc lưu bằng bộ chấm cuối. Chọn bằng tập kiểm, chấm cuối một lần.

Bộ chấm chung chỉ dùng để phát hiện tụt. Điểm cao ở đó không chứng minh bản tinh chỉnh tốt cho việc của bạn.
