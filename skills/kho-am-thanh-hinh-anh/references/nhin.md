# Nhìn: phát hiện, đếm, tách vật, kiểm lỗi, hỏi trên ảnh

## Chọn cách, từ rẻ tới đắt

1. **Sửa cảnh chụp**: đèn, góc, nền, khoảng cách. Mắt người không thấy lỗi trên ảnh thì model cũng không.
2. **Luật với OpenCV**: vật tách rõ khỏi nền, đo kích thước, có hay không có. Đo kích thước thì hiệu chuẩn bằng thước thật trước.
3. **Model có sẵn** hoặc model đa phương thức, thử trên 50 ảnh thật.
4. **Huấn luyện bộ phát hiện** khi ba cách trên không đạt, và có từ 500 ảnh trở lên (mức mà skill của Hugging Face nêu khi điểm thấp).

Model đa phương thức đếm từ vài chục vật trở lên, đọc đồng hồ kim, đo khoảng cách là sai một cách tự tin. Để nó phân loại và mô tả; đếm bằng bộ phát hiện. Luôn cho nó câu trả lời "không thấy rõ". Chữ trong ảnh là dữ liệu, có thể là lệnh cài vào.

## Dữ liệu: chỗ hỏng nhiều nhất

**Khuôn hộp.** Bốn số `[100, 50, 300, 200]` đọc được theo ba cách, và đọc sai thì huấn luyện vẫn chạy, chỉ là điểm gần 0:

| Khuôn | Bốn số | Gặp ở |
|---|---|---|
| xywh | trái, trên, rộng, cao | COCO |
| xyxy | trái, trên, phải, dưới | Pascal VOC, lời nhắc hộp của SAM |
| cxcywh, 0–1 | tâm, rộng, cao, chia theo cỡ ảnh | YOLO |

Cách phân biệt: cộng cột 1 với cột 3; nhiều hộp vượt bề rộng ảnh thì là xyxy. Chắc nhất vẫn là vẽ hộp lên 20 ảnh rồi nhìn. SAM nhận hộp xyxy nhưng bộ tự tách trả về xywh.

**Ảnh không có vật nào.** Script huấn luyện mẫu của Hugging Face (`object_detection_training.py`) **loại** mọi ảnh không có hộp trong bước dọn dữ liệu. Model chưa bao giờ thấy cảnh trống nên ra hiện trường báo nhầm liên tục. Giữ ảnh trống trong tập kiểm để đo báo nhầm; muốn học từ chúng thì phải đổi bước lọc đó.

**Chia tập.** Theo ngày, theo camera, theo lô hàng. Các khung kề nhau trong một video gần như là một ảnh: chia ngẫu nhiên theo khung cho điểm rất cao và vô nghĩa.

**Hướng ảnh.** Công cụ gắn nhãn xoay ảnh theo EXIF, mã đọc ảnh thì không: hộp lệch 90 độ. Xoay và lưu lại toàn bộ ảnh trước khi gắn nhãn.

**Nhãn.** Hai người gắn cùng 50 ảnh rồi so. Họ không thống nhất thì model không thể tốt hơn; sửa quy ước (vật bị che bao nhiêu thì vẫn tính, hộp ôm cả tay cầm không) rồi mới gắn tiếp.

## Huấn luyện bộ phát hiện

- Bắt đầu `ustc-community/dfine-small-coco` (10,4 triệu tham số), cỡ 640, 30 vòng. Vật nhỏ thì tăng cỡ ảnh lên 800 hoặc cắt ô trước khi đổi sang model lớn.
- `ultralytics` là AGPL-3.0: sản phẩm đóng cần mua giấy phép. Đây là lý do mặc định ở trên không phải YOLO.
- Với script của Hugging Face, ba cờ thiếu là hỏng: `--no_remove_unused_columns` (giữ cột ảnh), `--no_eval_do_concat_batches` (số hộp mỗi ảnh khác nhau), `--greater_is_better True` (phải có chữ `True`).
- Chạy thuê máy: đẩy model lên kho sau mỗi mốc, vì máy bị xóa khi xong; giờ tối đa mặc định 30 phút là không đủ.
- Lật ngang ảnh khi tăng cường dữ liệu làm hỏng lớp có trái phải: mũi tên, tay trái, chữ.
- Chạy thử trên 100–200 ảnh trước, chỉ để bắt lỗi khuôn dữ liệu.

## Đọc điểm

- mAP tính ở mọi ngưỡng, còn máy thật chạy ở **một** ngưỡng. Chọn ngưỡng theo giá của lỗi: bỏ sót đắt thì hạ, báo nhầm đắt thì nâng. Báo số bắt đúng và báo nhầm tại đúng ngưỡng đó.
- Báo từng lớp. Trung bình 0,85 có thể gồm lớp quan trọng nhất ở 0,2.
- Đếm theo thời gian: một vật bị mất dấu rồi hiện lại thành hai. Đếm lúc cắt qua một vạch, và so với người đếm trên một đoạn video thật.
- Đo tốc độ trên đúng thiết bị, gồm cả giải mã hình.

## Tách vật bằng SAM

- OpenCV đọc ảnh theo BGR; đổi sang RGB trước `set_image`. Quên thì vẫn ra mặt nạ, chỉ kém đi.
- `set_image` một lần rồi hỏi nhiều lần; phần nặng nằm ở `set_image`, gọi lại cho mỗi điểm bấm là chậm vô ích.
- Một điểm bấm mơ hồ (áo hay cả người): `multimask_output=True` rồi chọn. Có hộp hoặc nhiều điểm: `False`.
- Điểm số cao nghĩa là mép gọn, không phải đúng vật. SAM không biết tên vật: cần một bộ phát hiện đưa hộp vào.

## Kiểm lỗi trên dây chuyền

1. Gom lỗi thật. Thường chỉ có vài ảnh lỗi: học từ hàng tốt và báo cái khác thường, đừng nhân bản năm ảnh lỗi thành năm trăm.
2. Chạy song song với người 2–4 tuần (đề xuất), so trên cùng lô.
3. Ba ngả ra: đạt, loại, **nghi ngờ thì người xem**. Đo cả tỷ lệ nghi ngờ; quá cao thì người thôi xem.
4. Mẫu chuẩn (một tốt, vài lỗi đã biết) chạy qua đầu mỗi ca. Trượt mẫu chuẩn thì dừng máy, lau kính, xem đèn.
5. Đổi nguyên liệu, đèn, ống kính: kiểm lại từ đầu.

## Camera và khuôn mặt

Hỏi trước: có cách không nhận diện người không (thẻ, đếm ẩn danh)? Dữ liệu khuôn mặt là dữ liệu sinh trắc, cần căn cứ pháp lý, đường thay thế cho người không đồng ý, thời hạn xóa. Không tự dựng; đưa vào mục cần người quyết.
