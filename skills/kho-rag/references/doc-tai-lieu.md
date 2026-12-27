# Đọc tài liệu: PDF, bản quét, bảng, biểu mẫu

Đọc khi đầu vào không phải chữ sạch. Phân loại từng **trang**, không phải từng tệp: một PDF hay lẫn trang có chữ và trang ảnh.

## Chọn cách đọc

| Trang | Dùng | Ghi nhớ |
|---|---|---|
| Có lớp chữ | Docling, hoặc pdfplumber khi chỉ cần chữ và tọa độ | Kiểm lớp chữ có đọc được không; phông lạ cho ra chữ rác dù nhìn vẫn đẹp |
| Ảnh quét, chỉ cần tìm được chữ | `ocrmypdf -l vie+eng --skip-text vao.pdf ra.pdf` | `--force-ocr` biến mọi trang thành ảnh, tránh dùng cho tệp lẫn |
| Ảnh quét, cần bố cục, bảng | PaddleOCR hoặc Docling | Đọc riêng giấy phép của trọng số |
| Chữ viết tay tiếng Việt | VietOCR trên từng dòng đã cắt | Phải tự cắt dòng trước |
| Word, Excel, email | MarkItDown; cần cấu trúc sâu thì Docling | MarkItDown chỉ lấy **giá trị đã lưu** của Excel. Cần công thức thì mở bằng `openpyxl`; ô công thức ra rỗng thì tính lại tệp trước. Thư `.eml` đọc bằng module `email` của Python (MarkItDown chỉ có bộ đọc `.msg`); bỏ phần trích thư cũ |

Trước OCR: 300 DPI trở lên, xoay thẳng. Có bản điện tử (Word gốc, hóa đơn XML) thì đọc bản đó, không OCR bản in.

## Kiểm sau khi đọc

- Số trang ra bằng số trang vào; trang ra dưới 20 ký tự thì chuyển sang OCR hoặc báo người.
- Trang hai cột: đọc thử vài trang xem câu có liền mạch không.
- Dấu tiếng Việt: đếm tỷ lệ ký tự có dấu. Tụt hẳn so với tài liệu cùng loại là thiếu gói `vie` hoặc lỗi phông.
- Đo lỗi trên 100 dòng gõ tay, và đo **riêng** số tiền, ngày, mã số.

## Bảng

1. Bảng ngắn: để nguyên bảng trong một đoạn, kèm tên bảng và đơn vị. Bảng dài: mỗi dòng một đoạn, lặp lại hàng tiêu đề.
2. Bảng qua trang: ghép, bỏ tiêu đề lặp.
3. Đổi số: `1.250` là một nghìn hai trăm năm mươi, `1,5` là một phẩy năm. Quyết định theo tài liệu, không theo từng ô.
4. Cộng lại, so với hàng tổng. Lệch thì vào hàng người xem.
5. Ô trống giữ trống. Không lấp bằng ô phía trên trừ khi thấy rõ là ô gộp.

## Rút trường từ biểu mẫu, hợp đồng

Mỗi trường trả về đủ ba phần: giá trị, đoạn gốc nguyên văn, trang. Thiếu đoạn gốc thì coi như không tìm thấy.

```json
{"truong": "tong_tien", "gia_tri": 12500000, "doan_goc": "Tổng cộng: 12.500.000 đ", "trang": 2}
```

Sau đó kiểm bằng mã: đoạn gốc **có thật** trong trang đó, kiểu đúng, ngày hợp lệ, tổng khớp, mã số thuế đúng cấu trúc. Không tìm thấy thì để `null` kèm lý do. Điểm tin cậy của OCR hay của model không phải xác suất đúng: đặt ngưỡng theo số đo thật của từng trường.

Báo cáo độ đúng theo từng trường. "95% cả tờ" có thể đang giấu trường tiền sai 10%.

## Che thông tin

Che là **xóa chữ bên dưới**, không phải vẽ ô đen. Kiểm bằng cách lấy hết chữ của tệp kết quả rồi tìm phần đã che; kiểm cả thông tin ẩn của tệp.
