# Chuyển động trong giao diện

Đọc khi thêm, sửa hoặc gỡ chuyển động trong app, web, trang cuộn.

## Có nên chuyển động không

| Người dùng gặp bao lâu một lần | Quyết định |
|---|---|
| Bằng phím tắt, hoặc trên 100 lần mỗi ngày | Không chuyển động |
| Vài chục lần mỗi ngày (rê chuột, đổi tab, danh sách) | Bỏ, hoặc chỉ đổi màu, độ mờ ≤ 150 ms |
| Thỉnh thoảng (hộp thoại, ngăn kéo, thông báo) | Bình thường |
| Hiếm, lần đầu (chào mừng, hoàn thành) | Được phép vui hơn |

Biểu đồ vẽ lại từ 0 mỗi lần tải, con số đếm lên khi mở trang, mọi khối hiện dần khi cuộn: gỡ. Trước khi gỡ, kiểm trạng thái đầu có đang ẩn phần tử không (`opacity: 0` trong keyframe), gỡ xong nó có thể biến mất luôn.

## Thời lượng và nhịp

| Phần tử | Thời lượng |
|---|---|
| Nhấn nút | 100–160 ms, `scale(0.97)` |
| Chú thích, bong bóng nhỏ | 125–200 ms |
| Menu thả | 150–250 ms |
| Hộp thoại, ngăn kéo | 200–500 ms |

- Vào và ra đều `ease-out`, ra nhanh hơn vào: `cubic-bezier(0.23, 1, 0.32, 1)`. Di chuyển từ chỗ này sang chỗ khác trên màn: `ease-in-out`. Chỉ thanh tiến độ, băng chạy mới `linear`.
- Nhiều tài liệu dạy "ra thì `ease-in`". Đúng cho **video**, nơi cảnh sau tiếp lấy đà. Trong giao diện, `ease-in` làm chậm đúng lúc người dùng đang nhìn, nên không dùng.
- Bắt đầu từ `scale(0.9–0.97)` kèm mờ, không từ `scale(0)`. Menu nở ra từ nút đã bấm (`transform-origin`); hộp thoại giữa màn thì từ tâm.
- Nhóm nhiều phần tử: khung chứa vào thì nội dung có sẵn bên trong, không chạy hai lớp. Trễ nối tiếp 30–80 ms, tổng dưới 300 ms, chỉ cho vài phần tử đầu. Trang giới thiệu được dài hơn. Không trễ nối tiếp trong menu.

## Bị ngắt giữa chừng

Người thật đóng menu khi nó còn đang mở; AI thử thì bấm một lần rồi chờ. Tự ngắt ở khoảng 30% và 70% thời lượng.

| Thấy gì | Vì sao | Sửa |
|---|---|---|
| Nhảy tới mở hết rồi mới đóng | `@keyframes` | `transition` giữa hai trạng thái, vào bằng `@starting-style` |
| Chạy lại từ đầu mỗi lần bấm | `key` đổi, hoặc `initial` áp lại | Giữ phần tử, chỉ đổi trạng thái |
| Bấm không ăn tới khi chạy xong | Cờ `isAnimating`, nút bị khóa | Bỏ cờ; trạng thái đổi ngay lúc bấm |
| Nội dung mới chờ nội dung cũ đi hết | `AnimatePresence mode="wait"` | `popLayout`. Chỉ giữ `wait` khi hai khung nhiều chi tiết đổi cả rộng lẫn cao |
| Trang bị chặn sau khi đóng | Lớp phủ còn nhận bấm khi mờ dần | `pointer-events: none` ngay khi bắt đầu đóng |
| Biến mất hoặc kẹt lại sau khi bấm nhanh | `setTimeout`, `animationend` cũ vẫn nổ | Hủy ở mỗi lần đổi, kiểm trạng thái hiện tại |

Phần tử đã đóng nhưng còn trong trang: thêm `visibility: hidden`. Chỉ `opacity: 0` thì phím Tab vẫn vào được. Kéo để đóng: xét cả vận tốc, không chỉ quãng đường.

## Giật

Tìm nguyên nhân theo đúng thứ tự này, đừng rắc `will-change` trước:

1. Đang đổi thuộc tính nào? `width`, `height`, `top`, `margin` tính lại bố cục; `box-shadow` vẽ lại mỗi khung. Đổi sang `transform`, `opacity`. `transition: all` luôn là lỗi.
2. Giật đúng lúc trang bận (chuyển trang, tải dữ liệu)? GSAP và hoạt ảnh bố cục của Motion chạy trên luồng chính. Chuyển sang CSS hoặc `element.animate()`.
3. React gọi `setState` mỗi khung? Ghi thẳng `ref.current.style.transform`.
4. Càng nhiều nội dung càng giật? Đang đổi biến CSS ở phần tử cha, mọi con phải tính lại kiểu. Đặt `transform` trực tiếp.
5. `blur()` động trên 20 px, nhất là Safari.
6. Motion trước bản 14.2: `x`, `y`, `scale` chạy trên luồng chính; nâng bản hoặc viết cả chuỗi `transform`.
7. Còn lệch 1 px ở đầu hoặc cuối: lúc này mới thêm `will-change: transform` cho đúng phần tử đó.

Đo bằng bảng Performance trên điện thoại tầm trung thật; làm chậm CPU trên máy tính không giả lập được GPU yếu.

## Giảm chuyển động

Giảm không phải là tắt hết: bỏ di chuyển, giữ mờ và màu để người dùng vẫn hiểu. Quy tắc `prefers-reduced-motion` phải đủ độ ưu tiên để thắng trạng thái đầu (`[data-starting-style]`). Hiệu ứng rê chuột đặt trong `@media (hover: hover) and (pointer: fine)`.

## GSAP và ScrollTrigger

- React: `useGSAP(() => {...}, { scope: ref })`. Hoạt ảnh tạo trong hàm bấm chuột **không** được dọn trừ khi bọc bằng `contextSafe`. Không dùng hook thì `gsap.context()` và `ctx.revert()`.
- `scrollTrigger` chỉ đặt ở timeline ngoài cùng hoặc tween đứng riêng, không đặt trong tween con.
- Đừng ghim rồi di chuyển chính phần tử đó; di chuyển phần tử con.
- Cuộn ngang giả: tween ngang bắt buộc `ease: "none"`; các trigger bên trong khai `containerAnimation` và không dùng được ghim hay `snap`.
- Tạo trigger theo thứ tự từ trên xuống trang. Tạo lộn xộn (dữ liệu tải sau) thì đặt `refreshPriority`, nếu không khoảng đệm ghim tính sai. Số **cao hơn** được tính trước (mặc định 0), nên trigger nằm trên trang nhận số lớn hơn. Skill của GSAP ghi ngược; theo trang tài liệu.
- Nội dung, ảnh, phông tải xong làm trang dài ra: gọi `ScrollTrigger.refresh()`. Đổi cỡ cửa sổ thì nó tự gọi.
- `scrub` và `toggleActions` cùng lúc: `scrub` thắng. Chọn một.
- Hai `from()` cùng thuộc tính trên một phần tử: tween sau cần `immediateRender: false`, nếu không nó chạy mà không thấy gì.
- Ẩn bằng `autoAlpha` thay cho `opacity`, để phần tử vô hình không chặn bấm.
- `gsap.matchMedia()` cho cả cỡ màn và giảm chuyển động; nó tự hoàn nguyên. Đừng lồng `gsap.context()` bên trong.
- Bám chuột: `gsap.quickTo()`, không tạo tween mới mỗi lần rê.
- Gỡ `markers: true` trước khi phát hành.

Trang cuộn: viết HTML đọc được khi tắt hết chuyển động trước, rồi mới thêm. Thử cuộn nhanh, cuộn ngược, phím mũi tên, nút Quay lại.
