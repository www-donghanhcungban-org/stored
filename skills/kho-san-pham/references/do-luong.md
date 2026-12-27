# Đo: sự kiện, phễu, giữ chân

## Kế hoạch sự kiện

Bắt đầu từ quyết định, đi ngược về sự kiện. Dưới 15 sự kiện cho bản đầu; mỗi sự kiện có chủ và một báo cáo dùng nó.

```text
tên              checkout:order_completed      (chữ thường, gạch dưới, không đổi nghĩa về sau)
bắn khi          máy chủ ghi đơn thành công, KHÔNG phải khi bấm nút
thuộc tính       order_id, value (số nguyên đồng), plan, source
khóa chống trùng order_id
chủ, báo cáo     nhóm thanh toán, phễu mua hàng
```

- Đơn hàng, đăng ký, hủy gói: ghi từ máy chủ. Bản ghi ở trình duyệt mất do chặn quảng cáo, mất mạng, đóng tab, và mất **không đều** giữa các nhóm.
- Đổi nghĩa sự kiện thì đặt tên mới. Giữ tên cũ là làm sai mọi so sánh theo thời gian mà không ai biết.
- Ngữ cảnh để ở thuộc tính, không ở tên: một `button_clicked` với `location`, không phải 40 tên nút.
- Không email, số điện thoại, tên, địa chỉ trang có token trong thuộc tính.
- Tên do công cụ quy định (GA4 `sign_up`, `purchase`) thì giữ nguyên, nếu không báo cáo có sẵn sẽ trống.

**Kiểm trước khi tin:** làm một lần luồng thật, thấy đúng một dòng cho mỗi việc; bấm đúp, tải lại trang, quay lại: vẫn một. Đối chiếu số đơn một ngày với CSDL. Trước đăng nhập và sau đăng nhập phải nối thành **một** người; kiểm trên hai thiết bị và khi sang tên miền khác.

## Đọc số: chín cách ra kết luận sai mà trông đúng

1. **Mẫu số không nói ra.** "2% chuyển đổi" của mọi người và "32%" của người đã tới bước trước là cùng một dữ liệu. Mỗi phần trăm kèm "trên ai".
2. **Bộ lọc giấu người.** "Chỉ tính người hoạt động từ 10 phút" có thể bỏ gần nửa số người, đúng nhóm yếu nhất đang cần hiểu. Ghi số người còn lại sau mỗi bộ lọc.
3. **Chỉ nhìn người sống sót.** Đánh giá 4,8 sao là của người dùng tới cuối.
4. **Ở lâu nên làm nhiều.** Người ở lại chạm nhiều tính năng hơn, nên tính năng nào cũng "liên quan tới giữ chân". So những gì làm **trong 7 ngày đầu** với việc còn dùng ở tuần 4.
5. **Bước bắt buộc.** "Người làm A mua gấp 100 lần" khi luồng bắt đi qua A thì đó là kiến trúc, không phải hành vi.
6. **Cửa sổ chưa đóng.** Người dùng thử hôm qua chưa mua không phải là không mua. Chỉ tính nhóm đã đủ ngày; nhóm còn lại ghi "đang chờ".
7. **Tử và mẫu khác kỳ.** Chi phí cả tháng chia cho đơn nửa tháng.
8. **Ô nhỏ.** Dưới khoảng 30 người thì kèm số người và khoảng tin cậy, hoặc không vẽ phần trăm.
9. **Đếm sự kiện thay vì đếm người.** Tỷ lệ vượt 100% là dấu hiệu chắc chắn.

Mục 1–5, 8 là các ca đã gặp thật trong skill phân tích của Retentioneering.

## Phễu

- Cố định: thứ tự các bước, cửa sổ thời gian (bằng thời gian 90% người mua cần), đếm người.
- Tách theo thiết bị và nguồn trước khi kết luận; trung bình đứng yên có thể là di động rơi còn máy tính tăng.
- Chỗ rơi nhiều **người** nhất đáng xem trước chỗ có tỷ lệ rơi cao nhất.
- Phễu nói rơi ở đâu. Vì sao thì xem 10 phiên và gọi 5 người ở đúng bước đó.

## Giữ chân

- Định nghĩa "dùng thật" là hành vi mang lại giá trị (gửi hóa đơn), không phải mở app.
- Chọn chu kỳ theo việc: kế toán theo tháng, chat theo ngày. Sai chu kỳ thì đường nào cũng xấu.
- Nhóm theo tuần đăng ký. Đọc **ngang** xem đường có đi phẳng không (phẳng là có người ở lại), đọc **dọc** xem nhóm mới có tốt hơn nhóm cũ không.
- Con số giữ chân chung tăng khi ngừng quảng cáo, vì bớt người mới. Đừng nhận đó là sản phẩm tốt lên.

## Chỉ số chính

Một chỉ số gắn với giá trị người dùng nhận được, cùng 2–3 chỉ số chặn hại: tỷ lệ lỗi, hoàn tiền, hủy, thời gian tải. Thử bằng câu: "đẩy số này lên bằng cách tệ nhất có thể là gì?" Cách đó dễ làm thì thêm chỉ số chặn cho nó.

## Báo cáo

Tách thành bốn phần: **thấy** (số, mẫu số, kỳ) · **hiểu là** · **cách giải thích khác** · **đề xuất và phép kiểm**. Dữ liệu quan sát chỉ cho viết "đi kèm với", không viết "làm tăng"; muốn nói nguyên nhân thì cần thử nghiệm. Mọi tổng và tỷ lệ tính bằng mã hoặc SQL rồi đối chiếu bằng đường thứ hai, không cộng nhẩm từ bảng.

## Xem lại phiên

Che trước, ghi sau. PostHog trên web che ô nhập nhưng **không** che chữ thường: tên, số dư, địa chỉ hiện ra. Nhập một chuỗi giả rồi tìm nó trong dữ liệu ghi; thấy là chưa che đủ. Có bật hay không là việc người phụ trách dữ liệu cá nhân quyết.
