# Biểu mẫu và định dạng

Đọc khi làm ô nhập, trang hồ sơ, thanh toán, hóa đơn cho người Việt.

## Họ tên

- **Một ô "Họ và tên"**, đủ dài, nhận một chữ lẫn năm chữ trở lên. W3C cũng khuyên [dùng nguyên tên người dùng nhập khi có thể](https://www.w3.org/International/questions/qa-personal-names).
- Cần gọi thân mật: thêm ô "Muốn được gọi là", điền sẵn chữ cuối, cho sửa.
- Đừng tự viết hoa, đừng xóa dấu nối hay dấu nháy: làm sai tên dân tộc và tên nước ngoài.
- Đừng đoán giới tính, xưng hô từ "Văn", "Thị". Chưa biết thì "bạn" hoặc "quý khách".
- Sắp danh sách lớp, nhân sự theo tên: lấy chữ cuối, rồi tới họ và đệm.
- Bên thứ ba bắt hai ô họ, tên: tách lúc gửi đi và lưu rõ quy tắc đã tách.

## Số điện thoại

Dùng [libphonenumber](https://github.com/google/libphonenumber), vùng mặc định `VN`. Nhận `0…`, `84…`, `+84…`, dấu cách, chấm, gạch; **lưu dạng quốc tế** kiểu chuỗi; hiện dạng trong nước. "Hợp lệ" chỉ là đúng mẫu, không chứng minh số đang dùng hay thuộc về ai. Số bị thu hồi rồi cấp lại cho người khác, nên đừng coi số là danh tính vĩnh viễn.

## Địa chỉ

- Danh mục hành chính mới: 34 tỉnh, thành; không còn cấp huyện. Vẫn còn đổi: trong năm 2026 Đồng Nai (30/04), Quảng Ninh (01/09), Bắc Ninh (20/09) từ tỉnh thành thành phố trực thuộc trung ương. Dữ liệu có phiên bản: [vietnamese-provinces-database](https://github.com/thanglequoc/vietnamese-provinces-database), dùng từ v5.2.0 và đặt lịch kiểm bản mới (tác giả ghi không thuộc cơ quan nhà nước).
- Biểu mẫu: tỉnh → xã, phường, **đặc khu** (đảo) → ô chữ tự do "số nhà, đường, thôn". Có ô ghi chú cho người giao hàng.
- Lưu **mã kèm phiên bản danh mục**, và cả chuỗi hiển thị lúc nhập.
- Địa chỉ trên đơn, hóa đơn đã lập: giữ nguyên. Bảng nối cũ sang mới nằm riêng.
- Nhận cách gọi cũ khi tìm: người dùng còn gõ tên huyện nhiều năm.
- Hỏi trước bên vận chuyển, hóa đơn đang nhận danh mục nào; mỗi bên chuyển một lúc.

## Tiền và số

- `Intl.NumberFormat('vi-VN')` cho `1.234.567,5`; thêm `{style:'currency',currency:'VND'}` cho `1.500.000 ₫`. Khoảng trắng trước ₫ là loại không ngắt, nên so chuỗi trong test dễ trượt.
- Đồng lưu bằng số nguyên. Ghi rõ bước làm tròn nằm ở đâu: từng dòng hay tổng.
- Ô nhập: định dạng khi rời ô, không chèn dấu chấm lúc đang gõ rồi làm nhảy con trỏ. `1,500` và `0.500` thì hỏi lại; hai số trong một ô thì từ chối, đừng ghép. Hàm `doc_so` trả sẵn cờ cần xác nhận.
- "tr", "k", "tỷ" trong ô tìm giá: hiểu được nhưng phải hiện lại số đầy đủ.
- Số thành chữ trên phiếu thu: dùng hàm có test cho 0, 15, 21, 101, 1.005, 1.000.005. "Linh" hay "lẻ", "nghìn" hay "ngàn": chọn theo nơi dùng và giữ một kiểu.
- Bảng tiền: canh phải, chữ số rộng bằng nhau.

## Ngày giờ

- Hiện `27/12/2026`; dữ liệu trao đổi `2026-12-27`. Nhận `3/4` là 3 tháng 4 và hiện lại bằng chữ khi quan trọng.
- Lưu UTC, hiện theo `Asia/Ho_Chi_Minh`. Ngày sinh, ngày hóa đơn là **ngày**, đừng cho qua kiểu có giờ rồi lệch một hôm.
- Tuần bắt đầu thứ Hai. Âm lịch cần thư viện riêng; đừng tự tính Tết bằng cộng trừ ngày.

## Gõ tiếng Việt

Bộ gõ khác nhau: có loại dùng phiên soạn (composition), có loại xóa lùi rồi gõ lại. Vì thế:

- Phản ứng theo **giá trị ô**, chờ ngừng gõ một chút, không đếm phím. Không ghi đè giá trị ô trong lúc người dùng đang gõ.
- Enter để gửi: bỏ qua khi đang soạn.

```js
o.addEventListener('keydown', (e) => {
  if (e.key !== 'Enter' || e.shiftKey || e.ctrlKey || e.metaKey || e.altKey) return;
  e.preventDefault();
  if (e.isComposing || e.keyCode === 229) return; // 229: phòng Safari báo sai thứ tự
  if (!e.repeat) o.form.requestSubmit();
});
```

- Trong React đọc `event.nativeEvent.isComposing`. Đừng gửi ngay ở sự kiện kết thúc soạn: gõ xong chữ chưa phải là đồng ý gửi.
- Bàn phím ảo có thể không báo `Enter`, nên luôn có nút Gửi. Ô một dòng trong biểu mẫu thường thì để trình duyệt tự lo.
- Lọc ký tự hoặc giới hạn độ dài: áp khi rời ô, không áp giữa lúc soạn.
- Ca thử tay: gõ thật nhanh "Nguyễn Thị Ánh", sửa giữa chữ, Enter khi chữ cuối còn gạch chân.
