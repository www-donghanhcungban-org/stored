# Form và hộp thoại

## Thời điểm báo lỗi

| Sự kiện | Làm |
|---|---|
| Đang gõ lần đầu | Không báo gì |
| Rời ô, đã sửa nội dung | Kiểm ô đó, báo nếu sai |
| Gõ lại ở ô đang báo lỗi | Xóa lỗi ngay khi đúng |
| Rời ô mà chưa gõ gì | Không báo "bắt buộc"; để lúc gửi |
| Gửi | Kiểm hết, đưa focus về **ô sai đầu tiên**, form dài thì thêm danh sách lỗi ở đầu |
| Máy chủ trả lỗi | Gắn vào đúng ô, giữ nguyên mọi chữ đã nhập |

- CSS: `:user-invalid` thay cho `:invalid`.
- Đặt `aria-invalid="false"` sẵn, đổi thành `"true"` sau khi kiểm: ô `required` còn trống bị vài trình duyệt đọc là "không hợp lệ" ngay từ đầu.
- `aria-describedby` chỉ trỏ tới phần tử lỗi **khi đang có lỗi**. Chữ ẩn bằng `hidden` hay `display:none` vẫn được đọc nếu bị trỏ tới.
- Gợi ý ("ít nhất 8 ký tự") đặt **trên** ô: bên dưới sẽ bị bàn phím ảo hoặc danh sách tự điền che.
- Thu gọn khối gợi ý lúc `blur` làm nút Gửi dịch lên giữa lúc nhấn và nhả chuột, cú bấm rơi ra ngoài. Ẩn bằng `visibility` để giữ chỗ.

## Nút gửi

- Không tắt nút để ngăn gửi khi form chưa hợp lệ: người dùng không biết vì sao, bàn phím bỏ qua nút. Để bấm được rồi chỉ ra lỗi.
- Tắt **sau** khi đã gửi hợp lệ để chống bấm đúp; bật lại khi lỗi. Đây chỉ là lớp ngoài: máy chủ phải có khóa chống trùng, vì mạng tự gửi lại không đi qua nút.
- Gọi `form.requestSubmit()`, không gọi `form.submit()`: hàm sau bỏ qua kiểm tra và sự kiện `submit`.
- Ô `disabled` **không** được gửi lên; `readonly` thì có. Khóa ô để hiển thị mà vẫn cần giá trị thì dùng `readonly`.

Enter để gửi trong ô nhiều dòng:

```js
o.addEventListener("keydown", (e) => {
  if (e.key !== "Enter" || e.shiftKey) return;
  if (e.isComposing || e.keyCode === 229) return; // bộ gõ đang soạn
  e.preventDefault();
  o.form.requestSubmit();
});
```

Ô một dòng trong `<form>` có nút gửi thì trình duyệt đã tự làm, đừng viết lại.

## Thuộc tính ô nhập

| Ô | Đặt |
|---|---|
| Đăng nhập | `autocomplete="username"`, `autocomplete="current-password"` |
| Đặt mật khẩu mới | `autocomplete="new-password"`, cho dán, có nút hiện |
| Email | `type="email" autocomplete="email"` |
| Điện thoại | `type="tel" autocomplete="tel"`, nhận dấu cách và `+84` |
| Họ tên | **một** ô, `autocomplete="name"` |
| Số tiền | `type="text" inputmode="decimal"`; `type="number"` làm mất số khi cuộn chuột và không nhận dấu phân cách |
| OTP | một ô: `type="text" inputmode="numeric" autocomplete="one-time-code"` |
| 2–5 lựa chọn | radio, không dùng danh sách sổ xuống |

- OTP: không tách thành 6 ô (hỏng dán, tự điền, trình đọc màn hình), không dùng `type="number"` (mất số 0 đầu). Muốn tự điền từ SMS theo tên miền thì dòng cuối tin nhắn là `@tenmien.vn #123456`.
- Cỡ chữ ô nhập từ 16 px, nếu không Safari trên iPhone phóng to trang khi chạm vào. Đừng chữa bằng `maximum-scale=1`: chặn phóng to là lỗi trợ năng.
- `<select>` gốc là mặc định đúng: bàn phím, điện thoại, trình đọc màn hình đều sẵn. Chỉ tự viết combobox khi cần tìm trong danh sách dài.
- Checkbox trạng thái giữa: gán `el.indeterminate = true`, không thêm `aria-checked`. Nhãn không chứa trạng thái ("Đã bật thông báo"), vì trạng thái được đọc riêng.
- Chữ mờ trong ô không thay được nhãn.

## Hộp thoại

```html
<dialog id="xoa" aria-labelledby="xoa-td">
  <h2 id="xoa-td">Xóa 3 đơn?</h2>
  <p>Không khôi phục được.</p>
  <form method="dialog">
    <button value="huy" autofocus>Giữ lại</button>
    <button value="xoa">Xóa 3 đơn</button>
  </form>
</dialog>
```

- Mở bằng `showModal()`. Có sẵn: lớp phủ, phần ngoài thành trơ, Esc để đóng, trả focus. Tự thêm bẫy focus hoặc `keydown` cho Esc là làm hai lần.
- `autofocus` vào hành động **an toàn** khi việc không hoàn tác được.
- Không viết `dialog { display: flex }` vô điều kiện: ghi đè `display: none` nên hộp thoại hiện cả lúc đóng. Viết `dialog[open] { display: flex }`.
- Đặt lại `dialog.returnValue = ""` trước mỗi lần mở; đóng bằng Esc giữ nguyên giá trị lần trước, dễ chạy nhầm nhánh "Xóa".
- `closedby="any"` (bấm ra ngoài để đóng) chưa có ở Safari theo nguồn; kiểm Baseline, và vẫn có nút đóng.

Chặn cuộn nền: `body { overflow: hidden }` làm trang nhảy và không chắc trên iOS. Để hộp thoại tự giữ cuộn:

```css
dialog:modal { overflow: auto; overscroll-behavior: contain; }
dialog::backdrop { overflow: hidden; overscroll-behavior: contain; }
```

Trên vùng **không** cuộn được, `overscroll-behavior` chỉ có tác dụng từ Chrome, Edge 144 và Firefox 150; Safari chưa có (theo nguồn, 12/2026), và `@supports` không dò ra khác biệt này. Coi nó là nâng cấp dần: hộp thoại vẫn phải dùng được khi nền còn cuộn.

## Cập nhật trước khi máy chủ trả lời

Chỉ dùng cho việc dễ hoàn tác (thích, đổi tên, kéo thả). Với TanStack Query, đủ bốn bước: `cancelQueries` → lưu bản chụp → ghi giá trị mới → `onError` trả lại bản chụp, `onSettled` gọi `invalidateQueries`. Thiếu `cancelQueries` thì yêu cầu cũ về sau ghi đè giá trị mới. Không dùng cho thanh toán, đặt chỗ, xóa vĩnh viễn.
