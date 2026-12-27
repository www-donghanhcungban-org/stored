# 03 · Giọng nói, tạo ảnh và thị giác máy

**Đích:** chất lượng được chứng minh trên chính dữ liệu của bạn, không phải trên bản demo của tác giả, và quyền dùng model, giọng, ảnh đều rõ.

Gồm các hạng mục: `speech`, `image-gen`, `computer-vision`.

> Làm một việc cụ thể: xem [giọng nói, ảnh, thị giác máy theo 13 loại việc](03-giong-noi-hinh-anh-chi-tiet.md) (chép lời, đọc tiếng Việt, tạo ảnh, kiểm lỗi bằng camera).

## Thế nào là đạt

| Kiểm | Ngưỡng | Cách đo | Căn cứ |
|---|---|---|---|
| Chép lời (ASR) | Tỷ lệ lỗi từ (WER) và lỗi ký tự (CER) thấp hơn mức việc cần; báo riêng theo vùng giọng, nhiễu, micro | [jitsi/jiwer](../14-voice-multimodal/README.md#ch-jiwer) trên bản chép tay của bạn | Ngưỡng tự đặt trước khi thử |
| Tên riêng, số, thuật ngữ | Đếm riêng, không gộp vào WER | Danh sách từ bắt buộc đúng | Đề xuất |
| Giọng đọc (TTS) | Người nghe không biết trước hệ thống nào, chấm từng câu; không sai số, ngày, chữ viết tắt | Nghe mù ít nhất 20 câu khó (đề xuất) | Đề xuất |
| Trợ lý thoại | Đo từ lúc người nói dứt đến lúc có tiếng trả lời, ở phân vị 50 và 95; ngắt lời được | Ghi mốc ở từng khâu | Ngưỡng tự đặt |
| Nhận diện ảnh | Precision và recall **theo từng lớp**, tại ngưỡng sẽ dùng thật | [voxel51/fiftyone](../24-ai-data-engineering/README.md#n2-fiftyone) | Ngưỡng tính từ giá của báo sót so với báo nhầm |
| Tạo ảnh | Đúng đề bài, đúng chữ, đúng giải phẫu, không giống tác phẩm hay người thật ngoài ý muốn | Người duyệt theo danh sách | Đề xuất |

## Làm theo thứ tự

1. **Gom bộ thử trước.** 50–100 mẫu thật (đề xuất), có ca khó: ồn, giọng địa phương, ảnh tối, vật bị che. Khóa bộ này, không dùng để chỉnh.
2. **Gắn nhãn có quy ước.** Hai người gắn cùng một phần rồi so. Người còn không thống nhất thì model không thể "đúng".
3. **Chạy 2–3 phương án có sẵn** trên cùng bộ thử, ghi chất lượng, độ trễ, bộ nhớ và giá.
4. **Đọc từng lỗi**, xếp nhóm nguyên nhân: thu âm, tiền xử lý, model hay hậu xử lý. Sửa khâu gây nhiều lỗi nhất trước. Lỗi thường nằm ở dữ liệu vào.
5. **Hậu xử lý có quy tắc:** chuẩn hóa số, ngày, đơn vị, thuật ngữ, chữ Việt NFC.
6. **Đặt ngưỡng tin cậy.** Dưới ngưỡng thì chuyển người xem lại, không đoán.
7. **Theo dõi sau phát hành.** Lấy mẫu định kỳ và bổ sung ca hỏng vào bộ thử mới.

### Thứ tự cho tạo ảnh

Đề bài (chủ thể, bối cảnh, ánh sáng, góc máy, tỷ lệ) → nhiều bản nhỏ → chọn → sửa cục bộ → phóng to → thêm chữ bằng công cụ thiết kế, không để model vẽ chữ dài. Lưu model, seed, tham số để làm lại.

## Công cụ tối thiểu

| Cần | Chọn | Ghi chú |
|---|---|---|
| Chép lời có mốc từng từ | [SYSTRAN/faster-whisper](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026), [m-bain/whisperX](../14-voice-multimodal/README.md#factory-2026-11-04-whisperx) | Căn mốc và tách người nói là bước riêng, có lỗi riêng |
| Phát hiện có tiếng nói | [snakers4/silero-vad](../14-voice-multimodal/README.md#5e-voice-reliability) | Giảm chữ bịa ở đoạn im lặng |
| Đọc tiếng Việt | [pnnbao97/VieNeu-TTS](../18-vietnam-community/README.md#ch-vieneu-tts) | Kiểm license của trọng số, không chỉ của mã |
| Trợ lý thoại | [pipecat-ai/pipecat](../14-voice-multimodal/README.md#ch-pipecat) hoặc [livekit/agents](../14-voice-multimodal/README.md#ch-livekit-agents) | |
| Tạo ảnh cục bộ | [Comfy-Org/ComfyUI](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026) | Node bên thứ ba là mã chạy trên máy bạn |
| Gắn nhãn ảnh | [cvat-ai/cvat](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính) | |
| Xem và lọc lỗi | [voxel51/fiftyone](../24-ai-data-engineering/README.md#n2-fiftyone) | |
| Phát hiện vật thể | [ultralytics/ultralytics](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính) | AGPL-3.0: sản phẩm đóng cần license thương mại |

## Sai hay gặp

- Chọn model theo bảng xếp hạng tiếng Anh cho bài toán tiếng Việt.
- Báo "độ chính xác 98%" khi lớp cần bắt chỉ chiếm 2% dữ liệu.
- Ảnh cùng một video nằm ở cả tập huấn luyện lẫn tập thử.
- Coi mã nguồn mở là được dùng thương mại, trong khi trọng số có license khác.
- Nhân bản giọng hay khuôn mặt người thật không có đồng ý.

## Câu giao việc

> Tôi có [50 đoạn ghi âm] và bản chép tay trong `eval/`. So [A] với [B] trên đúng bộ này: WER, CER, số tên riêng sai, độ trễ p50/p95, bộ nhớ. Không chỉnh tham số theo bộ này. Liệt kê 10 lỗi nặng nhất kèm nguyên nhân. Kết luận chọn bên nào và trong trường hợp nào nên chuyển người kiểm.

## Nguồn và giới hạn

Phần lớn ngưỡng ở nhóm này phải tự đặt, vì phụ thuộc giá của lỗi trong việc của bạn. Kho chưa chạy so sánh các model trên. Chi tiết: [mục 14](../14-voice-multimodal/README.md), [PLAYBOOK §3](../PLAYBOOK.md#3-thiết-kế-giao-diện-motion--media).
