# Cờ tính năng và mở dần

## Bốn loại cờ, bốn vòng đời

| Loại | Sống bao lâu | Ai đổi |
|---|---|---|
| Phát hành | Tới 100% rồi gỡ trong 2–4 tuần | Kỹ sư |
| Thử nghiệm | Tới ngày đọc kết quả | Người làm sản phẩm |
| Vận hành (nút tắt khẩn) | Lâu dài, thử tắt mỗi quý | Người trực |
| Quyền theo gói cước | Lâu dài | **Không dùng cờ**; để ở hệ thống phân quyền |

Mỗi cờ ghi lúc tạo: chủ, loại, giá trị mặc định, ngày gỡ. Không có ngày gỡ thì không tạo.

## Đánh giá cờ

- Hỏng dịch vụ cờ thì ứng dụng vẫn chạy: lời gọi không ném lỗi, có giới hạn thời gian chờ, trả về mặc định. Mặc định là **hành vi cũ**, không phải hành vi mới.
- Mặc định trả về im lặng, nên gõ sai tên cờ trông y hệt "cờ đang tắt". Cờ lạ thì xem lý do trả về (`reason`, `errorCode` trong OpenFeature), và có kiểm tra tên cờ lúc dựng.
- Khóa chia phải ổn định: mã người dùng, không phải mã phiên. Thiếu khóa thì có hệ thống chia **ngẫu nhiên mỗi lần gọi**, người dùng thấy giao diện nhảy qua lại. Khách chưa đăng nhập: dùng mã thiết bị, và quyết trước chuyện gì xảy ra khi họ đăng nhập.
- Đọc cờ một lần mỗi yêu cầu rồi truyền xuống. Đọc hai chỗ có thể ra hai giá trị giữa lúc đổi cờ.
- Cờ quyết ở máy chủ và gửi kèm trang. Đọc ở trình duyệt sau khi vẽ thì chớp bản cũ rồi mới ra bản mới.
- Trình duyệt thấy được mọi cờ gửi xuống. Không đặt tên kiểu `mua_lai_cong_ty_x`; không dùng cờ ở giao diện làm lớp chặn quyền.
- Luật cờ xét **theo thứ tự**, luật đầu khớp thì thắng. Người khớp điều kiện nhưng rơi ngoài phần trăm có thể rơi xuống luật kế và vẫn được bật (Cloudflare Flagship). Luật hẹp đặt trước, thử với vài người cụ thể.

## Mở dần

Mặc định: nội bộ → 1% → 10% → 50% → 100%. Mỗi nấc giữ ít nhất 24 giờ để qua giờ cao điểm; thay đổi có việc chạy theo tuần thì giữ một tuần.

| Chỉ số, so với nhóm chưa bật cùng giờ | Đi tiếp | Dừng xem | Quay lại |
|---|---|---|---|
| Tỷ lệ lỗi | Chênh trong 10% | 10–100% | Gấp đôi trở lên |
| Độ trễ p95 | Chênh trong 20% | 20–50% | Trên 50% |

Ngưỡng của Addy Osmani; ở nấc 1% phải kiểm có đủ người chưa: 1% của 2.000 người là 20 người, không nói lên gì về tỷ lệ lỗi hiếm. Ít người thì nấc đầu dùng 10%, và đọc nhật ký lỗi thay vì đọc tỷ lệ.

- Đổi tỷ lệ giữa lúc chạy A/B làm hỏng phép thử: người vào tuần đầu và tuần sau có tỷ lệ chia khác nhau. Mở dần để an toàn trước, rồi giữ nguyên 50/50 để đo.
- Tắt cờ không hoàn tác dữ liệu. Bản mới đã ghi định dạng mới thì bản cũ phải đọc được, nếu không nút tắt là nút hỏng. Kiểm bằng cách bật, ghi, tắt, đọc lại.
- Thử nút tắt trên môi trường thật khi chưa có sự cố, đo mất bao lâu có hiệu lực.

## Kiểm thử

Chạy bộ kiểm với cờ tắt và bật. Không lồng cờ trong cờ: 5 cờ độc lập đã là 32 tổ hợp. Phải lồng thì liệt kê tổ hợp nào được phép và chặn phần còn lại.

## Gỡ cờ

Thứ tự bắt buộc, vì làm ngược là đưa mọi người về bản cũ mà không báo lỗi:

1. Cờ ở 100% đã đủ lâu, không còn luật riêng cho ai.
2. Xóa nhánh cũ và lời gọi cờ **trong mã**, cả thử nghiệm và cấu hình; phát hành.
3. Tìm tên cờ trong mọi repo, app điện thoại, công việc nền. App cũ trên máy khách còn hỏi cờ này nhiều tháng: giữ cờ tới khi phiên bản đó hết người dùng.
4. Xem số lượt đánh giá về 0.
5. Xóa cờ ở máy chủ. **Không dùng lại tên**: mã cũ còn sót sẽ sống dậy với nghĩa khác.

AI hay gỡ nhầm nhánh: cờ có thể đặt tên phủ định (`disable_new_checkout`). Ghi giá trị cuối đang phục vụ người dùng trước khi xóa, giữ đúng nhánh đó.
