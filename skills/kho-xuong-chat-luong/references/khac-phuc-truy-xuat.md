# Khắc phục, truy xuất và hồ sơ

## Ba việc hay bị trộn

| Việc | Nghĩa | Hạn |
|---|---|---|
| Khoanh lại | Chặn hàng nghi lỗi đi tiếp | Ngay trong ca |
| Sửa hàng | Làm lại, phân loại, hủy lô này | Vài ngày |
| Khắc phục | Khử nguyên nhân để lô sau không lỗi | Có kiểm hiệu lực |

Phiếu đóng ở việc thứ hai là lý do lỗi quay lại.

## Trình tự

1. **Khoanh.** Tìm ở đủ các chỗ: trên máy, bán thành phẩm, kho, đang giao, đã ở khách, sản phẩm khác dùng chung khuôn hoặc lô vật liệu.
2. **Tả bằng số.** Cái gì lỗi, cái gì tương tự mà **không** lỗi; từ khi nào, trước đó ra sao; ở đâu, bao nhiêu trên tổng. Cột "không lỗi" thường chỉ thẳng tới nguyên nhân.
3. **Hai nguyên nhân.** Vì sao lỗi **sinh ra**, và vì sao nó **lọt qua** khâu kiểm. Thiếu nhánh thứ hai là khâu kiểm vẫn thủng.
4. **Chứng minh.** Bật nguyên nhân thì lỗi hiện, tắt thì mất. Chưa bật được, hoặc hai biện pháp áp cùng lúc, thì ghi "chưa xác nhận" và liệt kê từng giả thuyết kèm bằng chứng thuận, nghịch. Hỏi "vì sao" dừng ở nấc cuối còn bằng chứng, không cố cho đủ năm nấc. Lỗi hết ngay sau khi làm gì đó chưa có nghĩa là nhờ việc đó.
5. **Chọn cách sửa theo độ bền:** đổi thiết kế hoặc đồ gá để không làm sai được → máy tự dừng → máy báo → người kiểm → huấn luyện, nhắc nhở. Chỉ có hai cách cuối thì ghi rõ vì sao chưa làm được cách mạnh hơn.
6. **Đặt tiêu chí hiệu lực trước khi sửa:** mốc cũ, chỉ số, số mẫu, hạn, người kiểm không phải người sửa.
7. **Lan ra.** Chi tiết, máy, chi nhánh nào cùng kiểu? Cập nhật kế hoạch kiểm soát và phân tích sai hỏng.

Số sản phẩm sạch liên tiếp cần có để nói tỷ lệ lỗi đã thấp hơn mức cũ (tin cậy 95%):

| Tỷ lệ lỗi cũ | Cần không lỗi trên |
|---|---|
| 10% | 29 |
| 5% | 59 |
| 2% | 149 |
| 1% | 299 |
| 0,5% | 598 |

Lỗi hiếm thì theo dõi chỉ số đo được đứng trước nó (nhiệt độ, lực ép, kích thước), nhanh hơn nhiều so với đếm lỗi.

Phiếu tối thiểu: mã, nguồn phát hiện, mô tả, phạm vi, khoanh lại, đánh giá rủi ro và **ai quyết có phải báo khách hoặc cơ quan**, nguyên nhân kèm bằng chứng, hành động có người và hạn, tiêu chí hiệu lực, kết quả, người duyệt đóng. AI soạn được mọi mục trừ hai quyết định và chữ ký.

## Truy xuất

Hỏi trước: khi phải thu hồi, thu hồi **bao nhiêu** thì chịu được? Con số đó quyết định cỡ lô và chỗ phải ghi.

- Ghi tại **điểm biến đổi**: nhận, cắt, gộp, tách, lắp, đóng gói, giao. Giữa hai điểm không cần.
- Mỗi lần ghi trả lời: cái gì, khi nào, ở đâu, vì sao (bước nào).
- Gộp lô thì lô mới mang danh sách **mọi** lô mẹ. Đổ chung hai lô vào một phễu cũng là gộp.
- Làm lại, tái chế, phế liệu nghiền trộn vào: chỗ đứt chuỗi hay gặp nhất.
- Quét, không gõ. Thử tem qua sơn, nhiệt, nước, dầu trước khi in hàng loạt.
- Không xóa, không sửa đè; sai thì ghi dòng đính chính.
- Diễn tập hai chiều, bấm giờ, có đối chiếu lượng: vào bằng ra cộng tồn cộng phế. Lệch lượng nghĩa là chuỗi đứt dù phần mềm vẫn ra được cây.

Trao đổi với đối tác: EPCIS 2.0 của GS1. Kiểm công cụ đang ở bản nào; một thư viện trong hồ sơ kho chỉ có 1.2 và đã ngừng.

## Hồ sơ hệ thống chất lượng

- Bản đang hiệu lực là ISO 9001:2026 (xuất bản 16/09/2026); chứng chỉ theo bản 2015 có hạn chuyển tiếp 30/09/2029. Kiểm lại với tổ chức chứng nhận trước khi lập kế hoạch.
- Đếm số quy trình không nói lên gì. Bằng chứng là **bản ghi thật** cho thấy việc đang chạy, chọn ngẫu nhiên.
- Viết theo việc đang làm, mỗi quá trình một trang. Hỏi người đứng máy trước khi viết.
- Không chép, không để AI dựng lại lời văn điều khoản; chuẩn có bản quyền và AI hay bịa số điều. Chỉ ghi "đối chiếu bản chuẩn tại mục do người phụ trách điền".
- Tổ chức được **chứng nhận**, phòng thử nghiệm được **công nhận** theo phạm vi. Chứng chỉ hệ thống không phải chứng nhận sản phẩm và không thay kiểm tra của cơ quan nhà nước.
- Tài liệu có số bản, ngày hiệu lực, người duyệt; bản cũ thu về, kể cả bản dán ở máy.
- AI không được viết "đạt", "phù hợp", "sẵn sàng" thay đánh giá viên. Viết "có bằng chứng A, thiếu bằng chứng B".

## Hồ sơ hàn và thử áp

Máy nên **chặn** lúc nhập: thợ hết hạn chứng chỉ, quy trình hàn ngoài phạm vi vật liệu hoặc chiều dày, đồng hồ áp quá hạn, thiếu lô que. Mỗi mối hàn một mã, nối tới quy trình, thợ, vật liệu, máy, kết quả kiểm.

Thử áp có người chứng kiến, có khu cách ly. Giá trị áp, thời gian giữ, tiêu chí đạt lấy từ tiêu chuẩn và người có thẩm quyền; AI không đề xuất các số này. Ô trống phải có lý do, không điền bù theo trí nhớ.
