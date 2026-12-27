# Thiết bị, OEE và thử nghiệm

## OEE

```text
sẵn sàng  = thời gian chạy / thời gian kế hoạch
hiệu suất = chu kỳ chuẩn × tổng số làm ra / thời gian chạy
chất lượng = số đạt ngay lần đầu / tổng số làm ra
OEE = sẵn sàng × hiệu suất × chất lượng
    = chu kỳ chuẩn × số đạt / thời gian kế hoạch      ← dùng để kiểm chéo
```

Hai cách tính phải ra cùng số. Lệch là có thời gian bị tính hai lần hoặc triệt tiêu: hồ sơ kho ghi một phần mềm mã mở cộng rồi lại trừ thời gian hỏng máy, nên sự cố biến mất khỏi mức sẵn sàng.

- Hiệu suất trên 100% nghĩa là chu kỳ chuẩn sai hoặc số đếm sai. Phần mềm hay cắt về 100% và giấu mất lỗi này: tìm trong mã hoặc cài đặt.
- Hàng làm lại không tính là đạt ngay lần đầu.
- Gộp nhiều máy, nhiều ca: cộng tử và mẫu rồi mới chia, đừng lấy trung bình các phần trăm.
- Đổi mã hàng có phải thời gian kế hoạch không: chốt một lần, giữ nguyên. Đổi định nghĩa thì cắt chuỗi số, đừng nối.
- So máy với chính nó theo thời gian. 85% không phải mốc chung cho mọi ngành (oee.com).
- Máy không phải nút thắt mà chạy đẹp OEE chỉ làm đầy kho. Đo ở nút thắt trước.
- Lý do dừng tối đa 8 loại (đề xuất), ghi lúc dừng. "Khác" vượt 10% thì chia lại danh sách (đề xuất). Dừng ngắn dưới vài phút nên để máy đếm, người không ghi hết.

### Số lấy từ máy

Chỉ đọc, mạng tách riêng, đồng bộ giờ, lưu tạm khi mất mạng. Nghiệm thu bằng đếm tay trọn một ca. Chỗ hay sai khi tính (timescale):

- Bộ đếm về 0 khi máy khởi động lại. Lấy số cuối trừ số đầu ra số âm hoặc thiếu; phải cộng từng đoạn giữa các lần về 0.
- Cảm biến gửi không đều thì trung bình cộng nghiêng về lúc gửi dày. Dùng trung bình theo thời gian: nội suy cho nhiệt độ, giữ giá trị cuối cho trạng thái và điểm đặt.
- Trạng thái bắt đầu ca trước và kéo sang ca này: phải mang trạng thái cuối của ca trước sang, nếu không đầu ca bị hụt thời gian.
- Trạng thái cuối cùng chỉ được tính tới bản ghi cuối. Đóng ca bằng một bản ghi giờ kết thúc.
- Mất tín hiệu là "không biết", không phải "máy dừng". Để thành loại riêng trong báo cáo.

## Bảo trì

1. Xếp hạng máy theo hậu quả khi hỏng: an toàn, dừng xưởng, chất lượng, thời gian chờ phụ tùng. Chỉ nhóm đầu cần kế hoạch kỹ.
2. Chọn cách theo **kiểu hỏng**, không theo máy: mòn dần đo được thì theo dõi tình trạng; mòn theo số chu kỳ thì thay định kỳ; hỏng ngẫu nhiên thì dự phòng phụ tùng; rẻ, không nguy hiểm thì chạy tới hỏng. Thay định kỳ cho hỏng ngẫu nhiên chỉ tốn tiền và thêm lỗi lắp.
3. Bước kiểm có số và ngưỡng: "rung dưới X mm/s" thay cho "kiểm tra rung". Ngưỡng theo nhà chế tạo.
4. Phiếu hỏng tách: triệu chứng, bộ phận, nguyên nhân, việc đã làm, thời gian **chờ** và thời gian **sửa**. Thời gian chờ thường là phần lớn và sửa bằng kho phụ tùng, không phải bằng thợ giỏi hơn.
5. Kế hoạch sinh phiếu: phiếu cũ còn mở thì không sinh thêm, nếu không người ta bỏ qua cả chồng.
6. Ba lần hỏng chưa đủ để nói thời gian giữa hai lần hỏng đã tốt lên. Báo số lần và số giờ chạy, đừng chỉ báo trung bình.

Khóa nguồn, treo biển, xả năng lượng còn tích (khí nén, thủy lực, lò xo, tụ điện, vật treo) trước khi chạm vào máy. Không cách làm nhanh nào được bỏ bước này; AI không viết hướng dẫn vô hiệu hóa khóa liên động.

## Thử đổi thông số máy

Dùng khi muốn biết thông số nào làm lỗi giảm. Đổi từng thứ một bỏ sót **tương tác**: nhiệt độ tốt nhất ở áp cao có thể khác ở áp thấp.

| Mục đích | Bố trí |
|---|---|
| Lọc từ 5 yếu tố trở lên | Giai thừa từng phần hoặc Plackett-Burman |
| 2–4 yếu tố, cần tương tác | Giai thừa đủ hai mức, thêm 3–5 lần chạy ở điểm giữa |
| Tìm điểm tối ưu, có độ cong | Mặt đáp ứng (trung tâm hoặc Box-Behnken) |
| So 2–3 phương án có sẵn | Khối ngẫu nhiên theo ca hoặc lô |

- Bố trí từng phần độ phân giải III: hiệu ứng chính trộn với tương tác đôi. Chỉ để lọc; yếu tố "có ý nghĩa" có thể là một tương tác. Xem bảng trộn trước khi kết luận.
- Trộn thứ tự chạy. Chạy hết mức thấp rồi tới mức cao thì máy nóng dần cũng thành "hiệu ứng".
- Yếu tố khó đổi (nhiệt độ lò, đổi khuôn) nên không trộn được hoàn toàn: đó là bố trí chia ô, có hai loại sai số. Phân tích như trộn đủ sẽ thấy "có ý nghĩa" giả.
- 30 sản phẩm từ một lần chỉnh máy là **một** mẫu cho thông số đó, không phải 30. Phải chỉnh lại máy giữa các lần lặp.
- Điểm giữa chạy lặp 3–5 lần, rải đều từ đầu tới cuối dãy, không trộn ngẫu nhiên như các lần khác (NIST): cho biết có độ cong không, quá trình có trôi không, và dao động nền. Chạy một lần thì không có sai số thuần.
- Phép đo phải đạt trước, nếu không thử nghiệm chỉ đo tiếng ồn của thước.
- Chạy xác nhận ở điểm được chọn, trên lô khác, rồi mới sửa tiêu chuẩn vận hành.
- Dải thử nằm trong giới hạn an toàn của máy và vật liệu, do người phụ trách máy duyệt.
