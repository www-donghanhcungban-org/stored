---
name: kho-mo-hinh
description: "Quyết định có nên tinh chỉnh mô hình ngôn ngữ, làm dữ liệu huấn luyện, chạy LoRA hoặc QLoRA, chọn máy, nén và phục vụ mô hình bằng vLLM hoặc llama.cpp, chạy tại máy. Dùng khi muốn có mô hình riêng, mô hình tinh chỉnh nói mãi không dừng hoặc tệ đi sau khi nén, cần biết mô hình có vừa GPU không, phục vụ bị chậm hoặc tràn bộ nhớ, chọn mức nén GGUF, so hai bản mô hình. Keywords: fine-tuning, LoRA, QLoRA, SFT, DPO, GRPO, TRL, Unsloth, vLLM, llama.cpp, GGUF, quantization, VRAM, KV cache."
---

# Huấn luyện, nén và phục vụ mô hình

Phần lớn lỗi ở đây **im lặng**: vẫn chạy, vẫn giảm sai số, vẫn sinh chữ trôi chảy mà kết quả sai. Vì vậy có bộ chấm và mốc trước, rồi sau mỗi lần biến đổi (gắn mẫu hội thoại, gộp, nén, đổi máy phục vụ) đều chấm lại.

## Chọn nhánh

| Tình huống | Làm |
|---|---|
| "Muốn có mô hình riêng", chưa rõ có cần huấn luyện | Quy trình từ bước 1, bảng ở [chọn hướng](references/chon-huong.md) |
| Có ví dụ, cần làm hoặc sửa bộ dữ liệu | [dữ liệu](references/du-lieu.md) |
| Chuẩn bị chạy LoRA, hoặc đã chạy mà kết quả lạ | [tinh chỉnh](references/tinh-chinh.md) |
| Chọn máy, nén, phục vụ nhiều người, chạy tại máy | [nén và phục vụ](references/nen-va-phuc-vu.md) |
| Chỉ hỏi "có vừa GPU không" | `python3 -I scripts/uoc_bo_nho.py --help` |

## Quy trình

1. **Dựng bộ chấm và mốc.** 100–200 ca thật có cách chấm rõ (đề xuất), cất riêng, ghi mã băm từng ca. Chấm mô hình gốc với prompt tốt nhất đang có.
   Xong khi: có điểm mốc kèm nửa khoảng tin cậy. Chưa có thì không huấn luyện.
2. **Thử hướng rẻ hơn.** Đi theo bảng ở [chọn hướng](references/chon-huong.md): prompt, RAG, mô hình nhỏ chuyên việc, rồi mới LoRA.
   Xong khi: có số của từng hướng đã thử và một câu nói rõ mô hình đang thiếu **hành vi** nào.
3. **Làm dữ liệu.** Theo [dữ liệu](references/du-lieu.md). Bỏ trùng với bộ chấm trước khi làm gì khác.
   Xong khi: đọc tay 100 dòng ngẫu nhiên, và phép giao với bộ chấm bằng rỗng.
4. **Nhìn vào thứ mô hình thật sự học.** Giải mã phần token được tính lỗi của vài mẫu, theo [tinh chỉnh](references/tinh-chinh.md).
   Xong khi: chỉ thấy câu trả lời của trợ lý, có dấu kết thúc, không có câu hỏi của người dùng.
5. **Chạy nhỏ rồi chạy thật.** Học thuộc 10 mẫu để thử đường ống, chạy ngắn 60 bước, rồi mới chạy đủ. Mỗi lần đổi một thứ, ít nhất hai hạt giống cho cấu hình cuối.
   Xong khi: có đường sai số tập kiểm và câu sinh ra ở mỗi mốc lưu.
6. **Quyết định thăng cấp.** So với mốc ở việc chính **và** ở khả năng chung, theo cổng trong [tinh chỉnh](references/tinh-chinh.md).
   Xong khi: hơn mốc nhiều hơn nửa khoảng tin cậy, và khả năng chung tụt không quá ngưỡng đã đặt trước, trên đủ ca để nói được điều đó (khoảng 1.300 ca cho ngưỡng 5 điểm).
7. **Gộp, nén, phục vụ rồi chấm lại.** Theo [nén và phục vụ](references/nen-va-phuc-vu.md). Chạy ca mẫu trong đúng phần mềm sẽ dùng thật, nhiệt độ 0.
   Xong khi: bản đang phục vụ, không phải bản trong máy huấn luyện, đạt cùng cổng ở bước 6.

## Bẫy

- Mẫu hội thoại hỏng không báo lỗi. Triệu chứng: nói mãi không dừng, lặp vai "user", chữ rác. Đừng tự ghép chuỗi mẫu; giữ dữ liệu dạng `messages` để thư viện áp mẫu.
- Token kết thúc lượt nằm ngoài phần học thì mô hình không bao giờ học cách dừng. Ở TRL, nguyên nhân là mẫu hội thoại đặt token đó ngoài `{% generation %}`: bản 1.8.0 chỉ cảnh báo "may not learn to stop" rồi chạy tiếp. Đệm trùng token kết thúc chỉ gây lỗi này với bộ gom che theo mã đệm (`DataCollatorForLanguageModeling` của transformers, mã tự viết); TRL đệm nhãn theo độ dài nên không bị.
- Chuỗi đã áp mẫu có sẵn token mở đầu; mã hóa lần nữa sinh **hai** token mở đầu và giảm chất lượng. Mã hóa với `add_special_tokens=False`.
- Đường dữ liệu dạng văn bản phẳng (`dataset_text_field`) tính lỗi trên cả câu hỏi. Mô hình học đóng vai người dùng, sai số vẫn giảm đẹp.
- Sai số huấn luyện xuống dưới 0,2 thường là học vẹt (Unsloth), không phải thành công.
- Khả năng chung tụt hơn 5 điểm: bỏ bản đó dù việc chính tăng bao nhiêu. Tụt 2–5 điểm chưa phải đạt: chạy lại hạt giống khác, vẫn tụt quá 1 điểm thì cũng bỏ (wshobson).
- 50 ca chấm có nửa khoảng khoảng 13 điểm; một chuỗi 46, 64, 72, 46 qua bốn lượt chạy khác cấu hình, chấm trên 50 ca, hóa ra chủ yếu là nhiễu lấy mẫu (wshobson). Đừng chọn cấu hình hay mốc lưu bằng đỉnh của đường nhiễu.
- Gộp LoRA vào bản **đã lượng tử hóa** làm lệch trọng số. Nạp lại bản gốc 16 bit rồi gộp, sau đó mới nén.
- "Vừa GPU" theo dung lượng tệp là sai: bộ nhớ khóa-giá trị tăng theo ngữ cảnh nhân số luồng. Với mô hình 8B kiểu Llama 3, mỗi 8.192 token của mỗi luồng tốn khoảng 1 GiB.
- vLLM có thể không nén theo tham số bạn đặt mà chạy 16 bit, không dừng. Đọc nhật ký khởi động và đo bộ nhớ.

## Kiểm trước khi báo xong

- [ ] Có mốc prompt tốt nhất để so, không so với prompt trần.
- [ ] Đã giải mã và đọc phần token tính lỗi.
- [ ] Không dòng chấm nào, kể cả gần trùng, nằm trong dữ liệu học.
- [ ] Điểm có nửa khoảng tin cậy; phần chênh nhỏ hơn thì ghi "chưa kết luận".
- [ ] Đã chấm bản cuối ở đúng mức nén, đúng phần mềm phục vụ, có nhóm ca tiếng Việt riêng.
- [ ] Ghi đủ: mã phiên bản mô hình gốc, dữ liệu, thư viện, mẫu hội thoại, hạt giống.
- [ ] Đã đọc giấy phép của mô hình gốc và của mô hình sinh dữ liệu.

## Cần người quyết

Dùng dữ liệu khách hoặc dữ liệu cá nhân để huấn luyện; đưa dữ liệu ra dịch vụ thuê máy; công bố trọng số; chi tiền thuê GPU; ngưỡng tụt khả năng chung chấp nhận được; đưa mô hình vào quyết định ảnh hưởng tới người.

## Giao lại

Bảng `cấu hình · điểm việc chính ± nửa khoảng · điểm khả năng chung · bộ nhớ · tốc độ · chi phí`; adapter và bản đã gộp; phiếu dữ liệu; lệnh chạy phục vụ có ghim phiên bản; danh sách ca còn sai; điều kiện nào thì quay lại dùng mô hình gốc.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
