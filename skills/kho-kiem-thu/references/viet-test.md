# Viết test đáng giữ

## Mục lục

- [Bốn câu trước khi viết](#bốn-câu-trước-khi-viết)
- [Giá trị mong đợi](#giá-trị-mong-đợi)
- [Khi nào giả](#khi-nào-giả)
- [Tích hợp](#tích-hợp)
- [Test theo tính chất](#test-theo-tính-chất)
- [Đo chất lượng test](#đo-chất-lượng-test)
- [Dọn test cũ](#dọn-test-cũ)

## Bốn câu trước khi viết

1. Bảo vệ hành vi hay cam kết nào người gọi nhìn thấy?
2. Thay đổi mã nào, có thể xảy ra thật, làm nó đỏ?
3. Vì sao test có sẵn chưa bắt được?
4. Có phải mở thêm hàm, cờ, lối vào chỉ để test không? Có thì chuyển sang ranh giới thật.

Thiếu một câu thì mở rộng test có sẵn hoặc bỏ. Hàm chuyển tiếp, getter, hằng số không cần test riêng.

**Test báo động nhầm:** chỉ đỏ khi có người đổi quyết định (câu chữ thông báo, giá trị hằng, tên hàm trong). Thay `expect(MAX_RETRIES).toBe(5)` bằng "gọi hỏng thì thử đúng 5 lần, không có lần 6".

## Giá trị mong đợi

```ts
// Sai: cùng một phép cộng ở hai bên
expect(tongDon(don)).toBe(don.reduce((t, d) => t + d.gia * d.sl, 0));

// Đúng: số tính tay, có ca lộ lỗi làm tròn
expect(tongDon([{ gia: 33333, sl: 3 }], { giam: 0.1 })).toBe(89999);
```

- Ca biên hay lộ lỗi nhất: rỗng, một phần tử, đúng ngưỡng, ngay trên ngưỡng, trùng, `null` khác `0`, chữ có dấu ở hai dạng Unicode (NFC, NFD), cuối tháng, múi giờ `Asia/Ho_Chi_Minh` so với UTC.
- Thông báo lỗi: kiểm loại lỗi và trường liên quan, không kiểm cả câu.
- Đợi một điều kiện, không đợi một khoảng thời gian. Luôn có hạn chót kèm mô tả đang đợi gì. Chỉ `sleep` khi chính khoảng thời gian là thứ được kiểm, sau khi đã đợi điểm bắt đầu.
- Đồng hồ và số ngẫu nhiên truyền vào từ ngoài; in hạt ngẫu nhiên khi đỏ.

## Khi nào giả

| Phụ thuộc | Mặc định |
|---|---|
| Mã của mình | Dùng thật |
| Cơ sở dữ liệu | Thật, cùng loại và phiên bản với production |
| Dịch vụ ngoài, thanh toán, thư | Giả ở tầng mạng, theo phản hồi đã ghi lại |
| Đồng hồ, ngẫu nhiên | Truyền vào |
| Hàng đợi, bộ nhớ đệm | Thật bằng container; giả khi test không nói về nó |

- Trước khi giả một hàm, liệt kê tác dụng phụ của nó. Hay gặp: giả hàm "dò công cụ" làm mất luôn bước ghi cấu hình mà test đang cần.
- Phần dựng vật giả dài hơn phần kiểm là dấu hiệu nên chuyển sang test tích hợp.
- Mỗi nhánh (đúng, lỗi, sai dạng) một vật giả riêng, để nhánh sai không thỏa nhầm.
- Hợp đồng với dịch vụ ngoài: thêm một test nhỏ gọi bản thử của họ theo lịch, để biết phản hồi đã ghi còn đúng không.

## Tích hợp

- Mỗi test tự tạo dữ liệu với mã riêng, tự dọn hoặc cuộn lại giao dịch. Test cần kiểm hành vi **commit** thì không bọc trong giao dịch.
- Không dùng SQLite thay PostgreSQL: khác về kiểu, khóa, `ON CONFLICT`, JSON.
- Kiểm migration ở cả hai đường: từ trống, và từ bản đang chạy có dữ liệu.
- Hai yêu cầu cùng lúc: chạy đồng thời thật với rào chắn để cả hai cùng tới điểm tranh chấp, kiểm trạng thái cuối, không kiểm thứ tự.
- Kiểm qua giao diện của mã (tạo rồi đọc lại), không thọc thẳng bảng, trừ khi bảng chính là cam kết.

## Test theo tính chất

Dùng khi mã có hình dạng đại số. Không có thì viết test ví dụ, đừng gượng.

| Tính chất | Hợp với |
|---|---|
| Mã hóa rồi giải mã ra bản gốc | Chuyển đổi, nhập xuất |
| Làm hai lần như làm một lần | Chuẩn hóa, sắp xếp, xử lý webhook trùng |
| Giống bản tham chiếu chậm mà chắc | Tối ưu, viết lại |
| Tổng được giữ | Chia tiền, phân bổ |

- Lọc đầu vào bằng `assume()` tới mức gần như không còn ca nào thì test vẫn xanh. Đưa ràng buộc vào chỗ sinh dữ liệu và xem thống kê số ca.
- Khi đỏ, hỏi theo thứ tự: tài liệu có hứa điều này không, đầu vào có trong miền cho phép không, rồi mới kết luận mã sai. Tên hàm là căn cứ yếu nhất.
- Mỗi ca hỏng tìm được thì ghi lại thành một test ví dụ cố định.

## Đo chất lượng test

Chạy công cụ mutation (StrykerJS, mutmut, cargo-mutants) trên **một** mô-đun tiền hoặc quyền, khi bộ test đã xanh và nhanh.

- Chỗ lọt: thiếu test, mã thừa, hoặc thay đổi vô hại. Chỉ ghi "vô hại" khi chứng minh được không có đầu vào nào làm kết quả khác. "Chưa test nào chạy tới" không phải vô hại.
- Hết giờ là không kết luận, không tính vào bắt được.
- Mức nặng theo việc đoạn mã làm, không theo loại thay đổi: lọt một dấu so sánh ở phần tính phí đáng lo hơn lọt cả nhánh ở phần ghi log.
- Không có công cụ: tự đổi năm chỗ (hằng số, nhánh, bỏ một dòng có tác dụng phụ, trả rỗng, bỏ kiểm đầu vào) và xem có test nào đỏ. Làm ở bản sao, trả lại sạch.

## Dọn test cũ

Xóa test chỉ khi có đủ: nó đang bảo vệ gì, test nào mạnh hơn đã bảo vệ điều đó, lịch sử vì sao nó được thêm (`git log --follow`), lệnh kiểm sau khi xóa. Chậm hoặc chỉ đọc mã nguồn chưa phải lý do. Giữ test canh định dạng tệp, giao thức, migration, quyền. Xóa theo lô nhỏ có người duyệt.

Đầu mối tìm: tệp test không có câu khẳng định nào, so một vật với chính nó, đọc tệp nguồn rồi tìm chuỗi, chép danh sách export.
