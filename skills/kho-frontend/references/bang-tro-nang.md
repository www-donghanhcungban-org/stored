# Bảng, danh sách lớn, trợ năng

## Danh sách dài: chọn cách

Nguồn nói khác nhau (một bên bảo trên 50 mục là ảo hóa, một bên bảo để CSS lo). Chọn theo thứ tự này, dừng ở mức đầu tiên đủ:

| Mức | Khi | Đổi lại |
|---|---|---|
| Phân trang, lọc, sắp xếp ở **máy chủ** | mặc định cho dữ liệu nghiệp vụ | không |
| `content-visibility: auto` | vài trăm tới vài nghìn khối, cần Ctrl+F và trình đọc màn hình thấy đủ | DOM vẫn còn, bộ nhớ vẫn tốn |
| Ảo hóa (chỉ dựng dòng đang thấy) | hàng nghìn dòng phải cuộn liền, đã đo thấy DOM là nút thắt | Ctrl+F hỏng, in hỏng, phải tự lo focus và số dòng |

```css
.khoi-duoi { content-visibility: auto; contain-intrinsic-size: auto none auto 150px; }
```

Đặt cho phần dưới nếp gấp, không đặt cho khối chứa LCP. `auto` trong `contain-intrinsic-size` nhớ cỡ thật sau lần vẽ đầu, nên thanh cuộn bớt nhảy. Hỗ trợ đủ các trình duyệt chính mới từ 9/2025 (modern-web-guidance): không có thì trang chỉ chậm hơn, không hỏng.

Sắp xếp và lọc phải áp cho **toàn bộ** dữ liệu. Sắp 25 dòng đang hiện của bảng phân trang là lỗi dữ liệu, không phải lỗi giao diện.

## Bảng

```html
<div role="region" tabindex="0" aria-labelledby="ten-bang" class="cuon">
  <table>
    <caption id="ten-bang">Đơn hàng tháng 12</caption>
    <thead><tr>
      <th scope="col" aria-sort="descending"><button type="button">Tổng tiền</button></th>
      <th scope="col"><button type="button">Khách</button></th>
    </tr></thead>
```

- Khung cuộn ngang cần `tabindex="0"` và tên, nếu không người dùng bàn phím không cuộn được.
- Hàng đầu dính: `border-collapse: separate; border-spacing: 0`. Với `collapse`, viền trôi khỏi ô dính.
- `aria-sort` chỉ đặt ở cột **đang** sắp; gỡ khỏi cột khác thay vì ghi `none`. Nút nằm **trong** `th`, không gắn sự kiện vào `th`.
- Sắp theo giá trị gốc ở `data-value`, không theo chữ đã định dạng: "1.200" đứng trước "900" nếu so chuỗi.
- Chữ tiếng Việt: `new Intl.Collator("vi", { numeric: true })`. So bằng `<` đẩy "Đ" xuống sau "Z".
- Di chuyển lại các `tr` đang có, đừng dựng lại bằng `innerHTML`: mất focus, mất ô đang sửa.
- Báo kết quả sắp, lọc bằng **một** `role="status"` riêng ("Đã sắp theo tổng tiền, giảm dần. 312 đơn"). Không đặt `aria-live` lên cả bảng.
- Số căn phải, `font-variant-numeric: tabular-nums`.
- Đặt `display: block` hay `grid` lên `table`, `tr`, `td` có thể làm mất vai trò bảng ở trình đọc màn hình; muốn bố cục thẻ trên điện thoại thì thêm lại vai trò hoặc dựng danh sách riêng. Kiểm trong cây trợ năng của DevTools.
- Chỉ dùng `role="grid"` khi làm đủ di chuyển bằng phím mũi tên. Bảng để đọc thì giữ `table`.

## Vùng thông báo

- Vùng live có sẵn và **rỗng** từ lúc tải trang; sau đó mới đổi chữ. Tạo cùng lúc với nội dung thì nhiều trình đọc màn hình bỏ qua.
- `role="status"` cho việc xong bình thường; `role="alert"` chỉ khi cần cắt ngang.
- Một vùng dùng chung cho cả trang. Mười vùng cho mười ô là mười câu chen nhau.
- Nội dung chảy liên tục (trả lời của AI, nhật ký) không cho đọc từng mẩu: báo "Đang trả lời", rồi "Đã trả lời xong".
- Thông báo nổi tự tắt không được là nơi duy nhất chứa lỗi.

## Dễ sai với trình đọc màn hình

- `list-style: none` làm VoiceOver của Safari thôi đọc là danh sách: thêm `role="list"` khi số mục có nghĩa.
- Nút chỉ có hình: chữ thật ẩn bằng lớp `visually-hidden`, hoặc `aria-label`. `title` không đủ.
- Tên đọc lên phải chứa chữ nhìn thấy, nếu không người ra lệnh bằng giọng nói bấm không trúng.
- `aria-hidden="true"` trên phần tử còn nhận focus: focus rơi vào chỗ im lặng. Dùng `inert`.
- `role="menu"` là menu ứng dụng có phím mũi tên, không phải menu trang web. Điều hướng trang: `nav` và danh sách liên kết.
- Chuyển trang trong ứng dụng một trang: đổi `document.title` và đưa focus về `h1` (có `tabindex="-1"`), nếu không người nghe không biết trang đã đổi.

## Kiểm

1. Tự động: axe hoặc Lighthouse trên trang **đã dựng**, ở từng trạng thái (mở menu, có lỗi, hộp thoại mở), không chỉ lúc vừa tải.
2. Bàn phím: Tab xuôi, Shift+Tab ngược, Esc, mũi tên ở nhóm radio và tab.
3. Phóng 200%, rộng 320 px, `prefers-reduced-motion`, chế độ tương phản cao của Windows.
4. Trình đọc màn hình: NVDA với Firefox hoặc Chrome, VoiceOver với Safari. Không có máy thì ghi đúng cụm cần người nghe thử: "nghe xem đổi sắp xếp có đọc lại không".

Ghi mỗi phát hiện: ai bị chặn, ở bước nào, tiêu chí WCAG, cách sửa. Đừng viết "đã đạt WCAG AA" từ kết quả máy quét.
