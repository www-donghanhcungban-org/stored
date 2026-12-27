---
name: kho-tu-dong-hoa
description: "Tự động hóa việc lặp lại giữa các dịch vụ và trong văn phòng: chọn việc nên làm, luồng n8n, việc theo lịch, đồng bộ hai hệ thống, quy trình dài ngày với Temporal hoặc Cloudflare Workflows, duyệt nhiều cấp, gửi email và nhắc việc, nhập hóa đơn điện tử. Dùng khi luồng n8n báo xanh mà thiếu dữ liệu, việc hằng ngày không chạy mà không ai biết, khách nhận hai email, hai bên ghi đè nhau, workflow kẹt sau khi sửa mã, đơn chờ duyệt mãi, hóa đơn nhập trùng. Hàng đợi trong mã ứng dụng dùng kho-backend; nạp kho dữ liệu dùng kho-data; đọc bản quét dùng kho-rag. Keywords: n8n, workflow automation, cron, Temporal, durable execution, approval, transactional email, DMARC, invoice, sync."
---

# Tự động hóa việc lặp lại

Lần chạy xanh chỉ nói rằng không có gì ném lỗi. Mỗi luồng phải tự trả lời: **đã nhận bao nhiêu, xong bao nhiêu, còn lại nằm ở đâu**.

## Chọn nhánh

| Tình huống | Làm |
|---|---|
| Có nên tự động không, việc theo lịch, đồng bộ hai bên | [lịch và đồng bộ](references/lich-va-dong-bo.md) |
| Dựng, sửa, rà, nâng cấp n8n | [n8n](references/n8n.md), `scripts/soi_n8n.py` |
| Nhiều bước, chờ nhiều ngày, bù khi hỏng, chờ người duyệt | [chạy bền và duyệt](references/chay-ben-va-duyet.md) |
| Gửi email, nhắc nợ, nhập hóa đơn | [email và hóa đơn](references/email-va-hoa-don.md), `scripts/soi_hoa_don.py` |

Chọn nấc **thấp nhất** đủ dùng: tính năng có sẵn → một script theo lịch → n8n → hàng đợi trong ứng dụng → Temporal. Lên một nấc khi nêu được lỗi cụ thể mà nấc dưới không chịu nổi.

## Quy trình

1. **Làm tay một lần và đếm.** Ghi từng bước, số lần mỗi tháng, sai thì ai chịu. Bỏ bước thừa trước khi viết gì.
   Xong khi: có số phút mỗi tháng hiện nay, và nó lớn hơn vài giờ nuôi luồng mỗi tháng.
2. **Phân loại từng bước ghi ra ngoài:** lùi được, bù được, hay không lùi được (gửi thư, chuyển tiền, xóa).
   Xong khi: mỗi bước ghi có khóa chống trùng lấy từ **nghiệp vụ** (mã đơn, kỳ lương), và bước không lùi được đứng cuối.
3. **Dựng đường chính với 3 bản ghi thật**, ở tài khoản thử, tài khoản dịch vụ chứ không của cá nhân.
   Xong khi: đọc giá trị đầu ra từng nút, không chỉ nhìn màu xanh.
4. **Dựng đường hỏng.** Lỗi tạm thì thử lại, lỗi dữ liệu thì vào hàng chờ người, lỗi lạ thì báo. Số nhận phải bằng số xong cộng số chờ cộng số bỏ có lý do.
   Xong khi: cố ý gửi một bản ghi hỏng giữa 10 bản tốt, 9 bản xong, 1 bản nằm ở hàng chờ có lý do.
5. **Thử phá:** gửi trùng, chạy chồng, giết giữa chừng, tắt dịch vụ ngoài 10 phút, đầu vào rỗng.
   Xong khi: chạy lại sau mỗi lần phá không tạo thêm bản ghi, thư hay tiền nào.
6. **Chạy bóng** cạnh cách làm tay một tới hai tuần, chỉ ghi ra bảng nháp.
   Xong khi: mọi chỗ lệch với làm tay đã giải thích được.
7. **Bật thật kèm nút tắt**, canh từ bên ngoài, và một trang "làm tay khi hỏng".
   Xong khi: tắt lịch thử thì có người nhận được báo động.

## Bẫy

- n8n: bật `onError: continueErrorOutput` mà không nối đầu ra lỗi. Mục hỏng biến mất, lần chạy ghi **thành công**.
- n8n: lỗi JavaScript trong `{{ }}` thành `null`, nút vẫn xanh. Kiểm trường vừa tạo có giá trị trước khi ghi đi.
- Bật tự thử lại cho mọi nút mạng, gồm cả nút gửi thư và tạo đơn. Hết giờ chờ không có nghĩa là chưa làm. Thử lại thao tác ghi chỉ khi có khóa chống trùng.
- Khóa chống trùng chứa **số lần thử** hoặc giờ hiện tại. Mỗi lần thử lại thành khóa mới, tức là không chống gì cả.
- "Đã gửi chưa" rồi mới gửi: hai lần chạy cùng hỏi, cùng thấy chưa. Ghi giữ chỗ bằng ràng buộc duy nhất trước, rồi mới gửi.
- Đồng bộ xong thì ghi mốc bằng **giờ hiện tại**. Bản ghi đổi trong lúc đang chạy bị bỏ sót vĩnh viễn. Mốc lấy từ dữ liệu của nguồn.
- Đánh dấu "đã thấy" ở đầu luồng, luồng hỏng ở giữa: lần sau bỏ qua, mất hẳn.
- Báo lỗi chỉ khi luồng lỗi. Máy tắt, lịch bị gỡ, token hết hạn ở trigger thì không có lần chạy nào để lỗi. Canh sự **vắng mặt**.
- Sửa thứ tự bước trong mã Temporal rồi triển khai: việc đang chờ duyệt từ tuần trước kẹt ở trạng thái đang chạy, không báo thất bại.
- Đường dẫn "Duyệt" bấm là duyệt ngay: bộ quét thư của công ty mở trước để kiểm mã độc và duyệt hộ. Mở ra trang xác nhận, bấm nút mới tính.
- Người duyệt thấy bản tóm tắt do AI viết, không thấy đúng số tiền và tài khoản sắp gửi đi.
- Đọc `108.000` trong XML hóa đơn thẳng ra số: thành 108 đồng, và cả tờ vẫn khớp vì mọi trường cùng sai. Dấu ngăn nghìn thì chặn lại.
- OCR ảnh hóa đơn trong khi có sẵn tệp XML; để AI cộng tiền; nhập hai lần cùng một hóa đơn vì tên tệp khác nhau.

## Kiểm trước khi báo xong

- [ ] `soi_n8n.py` không còn dòng SỬA, hoặc có lý do ghi lại.
- [ ] Gửi cùng sự kiện hai lần **cùng lúc** ra một kết quả.
- [ ] Số nhận = xong + chờ người + bỏ có lý do, in ra ở mỗi lần chạy.
- [ ] 0 bản ghi được coi là bất thường khi ngày thường có dữ liệu.
- [ ] Múi giờ ghi rõ; chạy lại ngày hôm qua ra kết quả hôm qua.
- [ ] Môi trường thử không gửi được cho khách thật: chặn ở danh sách người nhận, không chỉ nhờ cẩn thận.
- [ ] Khóa nằm trong kho credential, không nằm trong tệp luồng đã xuất, kể cả nút đã tắt và dữ liệu ghim.
- [ ] Đã làm cho báo động reo thật một lần.

## Cần người quyết

Gửi hàng loạt ra ngoài; hạch toán, thanh toán, hoàn tiền; xóa ở hệ thống nguồn; ma trận ai duyệt gì và quá hạn thì sao; hệ thống nào là nguồn đúng cho từng trường; mua dịch vụ; cho luồng tự làm thay việc trước đây có người xem.

## Giao lại

Sơ đồ một trang; tệp luồng đã xuất vào git; bảng lịch kèm múi giờ; tài khoản và credential dùng (tên, không giá trị); khóa chống trùng từng bước; hàng chờ ở đâu, ai xem; cách chạy lại một mục và một ngày; cách tắt; cách làm tay; điều chưa thử.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
