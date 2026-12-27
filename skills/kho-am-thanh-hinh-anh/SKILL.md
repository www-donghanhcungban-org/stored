---
name: kho-am-thanh-hinh-anh
description: "Chép lời từ ghi âm, tách người nói, làm biên bản từ bản ghi, đọc văn bản thành tiếng Việt, nhân bản giọng có phép, trợ lý thoại; tạo ảnh, sửa ảnh, tách nền, phóng to; phát hiện, đếm vật và kiểm lỗi bằng camera. Dùng khi chép ra câu không ai nói, sai số tiền hoặc tên riêng, giọng đọc sai số và viết tắt, bot nói chồng lời khách, ảnh AI hỏng tay hoặc chữ, ComfyUI báo lỗi, viền tóc bẩn, model đếm sai hoặc báo nhầm ngoài hiện trường. Đã có ghi chú họp, cần chia việc dùng kho-du-an-ho-tro; phụ đề, video dùng kho-motion-video; tài liệu quét dùng kho-rag. Keywords: speech to text, Whisper, diarization, TTS, voice cloning, voice agent, image generation, ComfyUI, SAM, object detection."
---

# Âm thanh và hình ảnh

Model nghe, đọc, vẽ, nhìn đều **trả kết quả trôi chảy cả khi sai**, và không báo gì. Việc của bạn là dựng phép kiểm bắt được cái sai đó trên mẫu thật của người dùng.

## Chọn nhánh

| Tình huống | Đọc |
|---|---|
| Chép lời, tách người nói, biên bản, chữ hiện lúc đang nói | [nghe](references/nghe.md) |
| Đọc thành tiếng, nhân bản hoặc đổi giọng, lồng tiếng, trợ lý thoại | [nói](references/noi.md) |
| Tạo, sửa ảnh, tách nền, phóng to, xử lý hàng loạt | [ảnh](references/anh.md) |
| Phát hiện, đếm, tách vật, kiểm lỗi, hỏi đáp trên ảnh, camera | [nhìn](references/nhin.md) |

Một ảnh, một đoạn ghi âm ngắn thì làm thẳng, chỉ giữ bước 1, 5 và mục kiểm. Quy trình đủ dành cho việc chạy nhiều lần hoặc có người dựa vào kết quả.

## Quy trình

1. **Kiểm quyền và đường đi của tệp.** Ai có trong ghi âm hoặc ảnh, họ đồng ý chưa, tệp có được gửi ra dịch vụ ngoài không, giấy phép **trọng số** có cho mục đích này không.
   Xong khi: mỗi câu có câu trả lời của người chịu trách nhiệm, hoặc đã chuyển sang mục cần người quyết.
2. **Lập bộ mẫu trước khi chọn model.** 50–100 mẫu thật kèm đáp án (đề xuất), lấy đúng nơi sẽ dùng, có cả mẫu xấu và **mẫu trống**: im lặng, ảnh không có vật. Ghi giá của từng loại lỗi: bỏ sót, bịa ra, sai số.
   Xong khi: có tệp đáp án và một ngưỡng đạt cho từng nhóm (vùng giọng, ca sáng, loại vật).
3. **Chạy thử bản mặc định của nhánh** trên bộ mẫu, chưa chỉnh gì.
   Xong khi: có con số theo từng nhóm, không chỉ một số trung bình.
4. **Xem mẫu sai rồi mới sửa, sửa đầu vào trước.** Thứ tự: tách kênh, đèn, góc, chuẩn hóa chữ; rồi tham số; cuối cùng mới tới model lớn hơn hoặc huấn luyện.
   Xong khi: mỗi thay đổi có số trước và sau trên cùng bộ mẫu.
5. **Kiểm bằng đường thứ hai.** Giọng đọc thì chép lời ngược; ảnh thì mở ở 200%; hộp phát hiện thì vẽ lên ảnh; số tiền, tên người thì đối chiếu nguồn khác.
   Xong khi: `python3 scripts/doi_chieu_loi.py` (âm thanh) hoặc bảng xem tay (hình) có kết quả lưu lại.
6. **Chạy lô, giữ gốc.** Ghi ra thư mục mới; mỗi tệp có trạng thái: xong, hỏng, chưa biết.
   Xong khi: số vào bằng số xong cộng số hỏng, và phần kém tin cậy đã sang hàng chờ người xem.

## Bẫy

- Đưa tiếng Việt vào model chỉ nghe tiếng Anh (`.en`, mặc định của nhiều công cụ) vẫn ra câu tiếng Anh hoàn chỉnh. Luôn ghi rõ model và `language="vi"`.
- Đoạn im lặng và nhạc chờ thành câu bịa kiểu "Cảm ơn các bạn đã theo dõi". Lọc bằng VAD, và có mẫu trống trong bộ chấm.
- Tỷ lệ lỗi từ thấp che việc sai số tiền. So không chuẩn hóa thì "1.500.000đ" và "một triệu năm trăm nghìn đồng" bị tính là sai.
- Kokoro, Qwen3-TTS, F5-TTS bản gốc không có tiếng Việt nhưng không từ chối.
- Công cụ tự tải thêm model phụ với giấy phép khác: WhisperX căn từ tiếng Việt bằng model cấm thương mại.
- Chen ngang mà chỉ dừng ở máy chủ: khách vẫn nghe hết phần tiếng đã xếp hàng ở điện thoại.
- Yêu cầu tạo ảnh hết giờ chờ là **chưa biết**, không phải hỏng. Gửi lại ngay là trả tiền hai lần.
- Ảnh điện thoại mở bằng thư viện ra nằm ngang rồi lưu mất thẻ hướng; hộp gắn nhãn cũng lệch theo.
- Bốn số của hộp đọc nhầm khuôn (xywh, xyxy) thì huấn luyện vẫn chạy, điểm gần 0.
- Bỏ ảnh không có vật khỏi tập huấn luyện làm model báo nhầm ở cảnh trống. Vài script mẫu làm việc này mà không nói.
- Phóng to bằng model bịa chi tiết: biển số, chữ, vết nứt trông rõ hơn nhưng không có thật.

## Kiểm trước khi báo xong

- [ ] Có số theo từng nhóm trên mẫu thật, gồm mẫu trống.
- [ ] Số tiền, ngày, tên riêng được chấm riêng, không gộp vào tỷ lệ chung.
- [ ] Đã mở kết quả thật: ảnh xem ở 200%, hộp vẽ lên ảnh; tiếng thì ghi rõ **đã có người nghe hay chưa**.
- [ ] Bản gốc còn nguyên; tổng số tệp khớp.
- [ ] Không có khóa API trong mã chạy ở trình duyệt hoặc app.
- [ ] Giấy phép trọng số ghi kèm, gồm cả model phụ do công cụ tự tải, và đúng với mục đích dùng.

## Cần người quyết

Ghi âm và dùng giọng người thật (phải có thư đồng ý); nhận diện khuôn mặt và mọi dữ liệu sinh trắc; gửi ghi âm, ảnh khách hàng ra dịch vụ ngoài; chi tiền chạy lô hoặc thuê GPU; bỏ kiểm tay ở đặc tính an toàn; dùng bản chép làm chứng cứ; đăng ảnh người do AI tạo.

## Giao lại

Kết quả kèm: tên và phiên bản model, tham số, hạt giống; bộ mẫu và bảng số theo nhóm; luật chuẩn hóa và danh sách tên riêng; danh sách tệp hỏng, đoạn kém tin cậy; giấy phép trọng số; hạn xóa ghi âm và mẫu giọng; điều chưa có người nghe hoặc nhìn.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
