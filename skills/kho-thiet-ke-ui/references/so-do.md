# Số đo: chữ, màu, nhịp, chuyển động

Dùng làm mặc định khi dự án chưa có luật. Dự án đã có `DESIGN.md` hoặc token thì theo dự án.

## Chữ

| | Thao tác | Thuyết phục, đọc |
|---|---|---|
| Số họ chữ | 1 | 1–2 (họ thứ hai chỉ cho tiêu đề) |
| Thang | cố định theo rem, tỷ lệ 1.125–1.2 (impeccable) | co giãn `clamp()`, tiêu đề lớn ≥ 2,5 lần thân (ux-ui-agent-skills) |
| Tiêu đề lớn nhất | 24–32 px (đề xuất) | 56–72 px máy tính, 36–44 px điện thoại (unslop); trần 6 rem (impeccable) |
| Dòng dài | theo cột | 65–75 ký tự (impeccable) |
| Giãn chữ tiêu đề | 0 | không âm quá −0,04 em (impeccable) |

- **Cao dòng cho tiếng Việt** (đề xuất): thân từ 1,5; tiêu đề nhiều dòng từ 1,2; ô một dòng có `truncate` từ 1,4. Nguồn tiếng Anh khuyên 1,02–1,08 cho tiêu đề: dấu của "Ế" chạm chân chữ "g" dòng trên, và bị cắt khi có `overflow: hidden`.
- Chữ sáng trên nền tối trông mảnh hơn: tăng cao dòng, nới giãn chữ một chút, tăng độ đậm một bậc (impeccable).
- Tiêu đề dùng `text-wrap: balance`, đoạn thân dùng `text-wrap: pretty`.
- Số trong bảng, giá, đồng hồ: `font-variant-numeric: tabular-nums`.
- Chữ HOA tiếng Việt chồng dấu cao hơn khung chữ hoa Latin. Nhãn nút viết hoa chữ đầu, không viết HOA cả cụm.
- Kiểm phông: DevTools → Computed → Rendered Fonts phải chỉ có **một** phông cho chuỗi có "ợ", "ữ", "ẵ". Danh sách phông có và không có dấu Việt đầy đủ hơn nằm ở skill `kho-mau-ngon-ngu` nếu có cài.

## Màu

1. Nền trung tính trước, sau đó **một** màu nhấn. App: nhấn chiếm vài phần trăm diện tích, chỉ ở thứ bấm được hoặc đang chọn.
2. Đặt tên theo vai trò: `nen`, `be-mat`, `chu`, `chu-phu`, `vien`, `nhan`, `nguy-hiem`. Nút Xóa ở danh sách và nút Xác nhận xóa dùng chung `nguy-hiem`.
3. Chữ phụ trên nền có màu phải **nhuộm theo nền**, không lấy xám trung tính: xám trên nền xanh trông như bẩn.
4. Màu tường minh cho từng lớp thay vì chồng alpha. Alpha làm tương phản đổi theo thứ nằm dưới, không kiểm trước được.
5. Dựng thang trong OKLCH: giảm chroma khi gần trắng hoặc gần đen, không giữ một chroma cho cả thang.

Ngưỡng tương phản: chữ thường 4,5; chữ lớn (≥ 24 px, hoặc ≥ 18,66 px đậm) 3; viền ô nhập, biểu tượng có nghĩa, vòng focus 3. Kiểm **cả** trạng thái di chuột, đang nhấn, đã chọn: đạt ở trạng thái thường mà trượt khi di chuột là lỗi hay gặp nhất. Điều khiển **đang tắt** được miễn ([WCAG 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)): giữ nó nhạt hơn nút bật, đừng tô đậm cho đủ 4,5.

Chữ trên ảnh hoặc gradient: đo ở điểm xấu nhất, không đo trung bình. Không đạt thì đặt lớp nền đặc sau chữ, đừng thêm bóng chữ.

### Chế độ tối

- Viết riêng ở tầng vai trò. Đảo màu máy móc làm bề mặt nổi thành tối hơn nền, bóng biến mất.
- Bề mặt càng nổi càng **sáng** hơn một bậc; bóng thay bằng viền sáng nhẹ.
- Hạ chroma màu nhấn và màu trạng thái, chữ trắng không để `#FFF` trên đen tuyền.
- Ảnh, logo, biểu đồ cần bản riêng hoặc nền lót.

## Khoảng cách và mật độ

- Một thang, ví dụ 4, 8, 12, 16, 24, 32, 48, 64, 96, 128. Giá trị lẻ là lỗi trừ khi bù quang học và có chú thích.
- Gần nhau là cùng nhóm: khoảng trong nhóm phải nhỏ hơn rõ khoảng giữa nhóm (ít nhất gấp đôi, đề xuất).
- Thanh bên 240–280 px, hàng điều hướng cao 32–36 px, nhãn nhóm cách trên 24 dưới 8 (unslop). Trên màn cảm ứng hàng cao từ 44 px.
- Màn thao tác: hàng dữ liệu đầu tiên phải nằm trên nếp gấp ở 1280 × 800 (gstack).
- Bo góc lồng nhau: trong = ngoài − padding, không dưới 4 px. Bo của thẻ và nút khác nhau có chủ đích, không cùng một số cho mọi thứ.
- Tách lớp bằng **một** cách: viền, hoặc bóng, hoặc đổi nền. Bóng có độ lệch dọc và độ nhòe, không phải viền xám mờ quanh hộp.

## Chuyển động

| Thứ | Thời lượng |
|---|---|
| Phản hồi nhấn, di chuột | 120–180 ms (unslop) |
| Đổi trạng thái, mở menu | 160–220 ms (unslop) |
| Màn thao tác nói chung | 150–250 ms (impeccable) |
| Màn thuyết phục, một khoảnh khắc | 300–500 ms (unslop) |

- Vào chậm dần: `cubic-bezier(0.22, 1, 0.36, 1)`. Ra nhanh hơn vào.
- Màn thao tác không có màn trình diễn lúc tải trang. Người dùng mở nó 40 lần một ngày.
- Thông báo tự tắt phải còn đủ lâu để đọc: tối thiểu 4 giây, hoặc số từ × 400 ms + 2 giây, lấy số lớn hơn (gstack). Lỗi thì không tự tắt.
- `prefers-reduced-motion: reduce`: thay dịch chuyển bằng đổi độ mờ, không chỉ đặt thời lượng 0 rồi để nội dung kẹt ở trạng thái ẩn.

## Trạng thái phải có cho mỗi điều khiển

Thường, di chuột, focus bàn phím, đang nhấn, đã chọn, tắt, đang tải, lỗi. Di chuột và đã chọn phải phân biệt được với nhau; focus không được chỉ là đổi màu nền nhạt.

Hộp thoại là lựa chọn cuối ở màn thao tác: thử sửa tại chỗ, ngăn kéo hoặc hoàn tác trước.
