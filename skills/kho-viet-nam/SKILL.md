---
name: kho-viet-nam
description: "Xử lý đúng chữ, số và dữ liệu kiểu Việt Nam: chuẩn hóa Unicode, tìm có dấu và không dấu, họ tên, số điện thoại, địa chỉ sau sáp nhập, tiền và ngày vi-VN, đọc số thành chữ, gõ Telex, dịch và biên tập văn, tách từ, chọn model cho tiếng Việt, tra và dẫn văn bản pháp luật. Dùng khi tìm không ra vì dấu, trùng khách vì tên gõ khác dấu, tên bị gọi sai, số 1.500 hiểu nhầm, văn đọc như dịch, cần số hiệu và hiệu lực của luật. Chỉ vì giao diện có chữ Việt thì không cần. Phông, tách chuỗi dùng kho-mau-ngon-ngu; web có đúng luật chưa dùng kho-kiem-soat; văn đọc như máy viết dùng kho-marketing-seo. Keywords: vi-VN, NFC, diacritics, IME, VND, provinces, Vietnamese NLP, Vietnam law."
---

# Sản phẩm và dữ liệu cho người Việt

Chuẩn hóa chữ là nền. Sai ở đó thì tìm kiếm, so trùng và mọi phép đo sau đều sai theo mà không báo lỗi.

## Chọn nhánh

| Việc | Đọc |
|---|---|
| So khớp, tìm kiếm, sắp xếp, tên tệp | [Chữ và tìm kiếm](references/chu-va-tim-kiem.md) |
| Ô nhập tên, số điện thoại, địa chỉ, tiền, ngày; gõ Telex | [Biểu mẫu](references/bieu-mau.md) |
| Viết, biên tập, dịch | [Viết và ngôn ngữ](references/viet-va-ngon-ngu.md) |
| Tách từ, phân loại, chọn model, dữ liệu huấn luyện | [Viết và ngôn ngữ](references/viet-va-ngon-ngu.md#xử-lý-ngôn-ngữ-và-model) |
| Dẫn luật, nghị định | [Dẫn pháp luật](references/dan-phap-luat.md) |

Hàm dùng ngay, không phụ thuộc ngoài: [scripts/tieng_viet.py](scripts/tieng_viet.py) (chuẩn hóa, bỏ dấu, khóa so khớp, xếp hạng, số thành chữ, đọc số nhập). Chạy `python3 scripts/tieng_viet.py --tu-kiem` trước khi chép vào dự án.

## Quy trình

1. **Lấy mẫu thật.** 30–50 dòng dữ liệu thật đã che thông tin riêng, có: chuỗi tách dấu (NFD), "đ", "hoà" và "hòa", gõ không dấu, tên một chữ và năm chữ, địa chỉ có huyện cũ, "1.500" và "1,500".
   Xong khi: bộ ca nằm trong repo và biết kết quả đúng của từng dòng.
2. **Tìm mọi cửa vào và cửa ra.** Biểu mẫu, nhập Excel, API, tên tệp, webhook; xuất PDF, Excel, email, SMS.
   Xong khi: có danh sách, mỗi cửa ghi đang chuẩn hóa hay chưa.
3. **Đặt một hàm chuẩn hóa chung**, gọi ở cửa vào và ở phía truy vấn. Ô nhiều dòng (ghi chú, địa chỉ, tin nhắn) phải giữ xuống dòng: `chuan(s, nhieu_dong=True)`. Giữ chuỗi gốc nếu là chứng từ.
   Xong khi: không còn chỗ nào so sánh chuỗi thô.
4. **Làm phần việc theo tệp tham khảo.** Đổi ít nhất có thể; dữ liệu cũ thì xem trước bao nhiêu dòng đổi rồi mới ghi.
   Xong khi: bộ ca ở bước 1 xanh.
5. **Thử bằng tay điều máy không thấy.** Gõ Telex nhanh trên Windows, macOS, Android, iOS; xuất Excel mở ở máy tiếng Anh; đọc to đoạn văn đã viết.
   Xong khi: ghi được máy, bộ gõ, trình duyệt đã thử.
6. **Khóa lại bằng test** cho từng lỗi vừa gặp.
   Xong khi: test đỏ khi bỏ bản sửa.

## Bẫy

- "đ" không phải chữ "d" có dấu tách được: bỏ dấu bằng NFD mà quên đổi riêng thì "Đặng" thành "Đang".
- "Ð" (U+00D0) nhìn y hệt "Đ" (U+0110) nhưng là chữ khác, có thể lẫn trong dữ liệu chuyển mã cũ. Hàm `khoa` và `bo_dau` đã gộp; tự viết ở JS hay SQL thì phải gộp riêng.
- "hoà" và "hòa" vẫn là **hai chuỗi khác nhau sau NFC**. Muốn khớp thì so bằng khóa dời dấu thanh (hàm `khoa`), đừng sửa chính tả tên riêng của người ta.
- `1.500` là một nghìn rưỡi; hàm đọc số kiểu Mỹ ra 1,5. Ngược lại `0.500` là một nửa: xóa mọi dấu chấm thì ra 500. Nhập xong phải hiện lại cho người dùng thấy.
- Khóa cột "họ" và "tên" kiểu Mỹ dẫn tới "Chào Nguyễn".
- Địa chỉ cũ bị ghi đè sang danh mục mới làm chứng từ đã lập không còn khớp.
- Văn "đúng ngữ pháp" mà cứng: câu bị động dịch từ tiếng Anh, "một cách", "sự", "việc" dày đặc.
- AI dẫn điều khoản không có thật hoặc văn bản đã hết hiệu lực. Không mở được văn bản thì không ghi số điều.
- Chấm model bằng bảng xếp hạng công khai thay cho ca của mình.

## Kiểm trước khi báo xong

- [ ] Hai cách gõ cùng một tên ra một bản ghi; gõ không dấu vẫn tìm thấy; gõ có dấu thì đúng dấu đứng trước.
- [ ] Dấu còn nguyên sau khi nhập, lưu, xuất Excel, PDF.
- [ ] Tiền lưu số nguyên, giờ lưu UTC, ngày sinh không có giờ.
- [ ] Mỗi dẫn luật có số hiệu, ngày hiệu lực, liên kết đã mở, ngày tra.
- [ ] Nói rõ bộ gõ, máy, trình duyệt nào chưa thử.

## Cần người quyết

Sửa hàng loạt tên hoặc địa chỉ khách đã lưu; dùng dữ liệu khách để huấn luyện; kết luận pháp lý (luật sư); đổi cách xưng hô của cả sản phẩm.

## Giao lại

Hàm chung và nơi gọi, bộ ca, số dòng dữ liệu cũ bị ảnh hưởng, phần đã thử bằng tay, câu hỏi pháp lý còn mở.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
