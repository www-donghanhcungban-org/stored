# Thử dữ liệu xấu và rà soát

## Dữ liệu xấu nhất nhưng có thật

Đổi **dữ liệu**, không đổi component: thêm công tắc chỉ có ở môi trường dev "Mẫu đẹp / Xấu nhất", bật được cho từng màn. Chuỗi `aaaaaaaa` không thuyết phục ai; dùng giá trị có thể xảy ra.

| Loại | Giá trị thử |
|---|---|
| Tên người | `Ý`, `Công Tằng Tôn Nữ Nguyễn Phước Hoàng Bảo Ngọc` |
| Email, đường dẫn | 60 ký tự không có chỗ ngắt |
| Tệp | `Bao_cao_tai_chinh_hop_nhat_quy_4_2026_ban_cuoi_v7.xlsx` |
| Số lượng | 0, đúng 1, 1.000 |
| Tiền | 0 ₫, 1.250.000.000 ₫, số âm |
| Ảnh | thiếu, dọc trong khung ngang, nền trong suốt |
| Quyền | thấy màn nhưng không được làm gì |
| Chữ dấu chồng | `Ểnh Ưỡng`, `ẤP ĐỒNG KHỞI` |

## Triệu chứng → nguyên nhân → sửa

| Thấy | Do | Sửa |
|---|---|---|
| Ảnh đại diện bị bóp méo | con của flex được phép co | `flex-shrink: 0` cho ảnh |
| Chữ dài đẩy vỡ hàng, `truncate` không ăn | con flex/grid có `min-width: auto` | `min-width: 0` cho phần chứa chữ |
| Email tràn khung | không có điểm ngắt | `overflow-wrap: anywhere` |
| Mất đuôi tệp, mất tên miền email | cắt ở cuối | cắt **giữa**, giữ phần đuôi |
| Số tiền thành `1.250…` | cắt số | không bao giờ cắt số; xuống dòng hoặc cho cuộn |
| Dấu trên chữ hoa mất | cao dòng chật + `overflow: hidden` | tăng cao dòng, hoặc `padding-block` bù |
| Chữ cái đầu ở ảnh đại diện thành ký tự lạ | cắt theo mã, gặp NFD hoặc emoji | tách bằng `Intl.Segmenter`, chuẩn hóa NFC trước |
| Tiêu đề lẻ một chữ ở dòng cuối | ngắt dòng tham lam | `text-wrap: balance` |
| Thẻ trong lưới cao thấp lộn xộn | nút trôi theo chữ | đẩy chân thẻ bằng `margin-top: auto` |

Sau mỗi lần sửa xem lại **cả** bản đẹp: chỗ thêm `min-width: 0` hay `anywhere` có thể làm chữ thường ngắt giữa từ.

Rộng để thử: 320, 390, 768, 1280, 1440. Ở 320 px không được cuộn ngang. Bỏ hết `@media` rồi mở ở 320 px: trang vẫn dùng được nghĩa là nền đúng; vỡ nghĩa là đang chữa bằng ngoại lệ.

## Rà soát (chỉ nhận xét, không sửa mã)

1. Phân loại **trước**: trang thuyết phục hay màn thao tác. Chê dashboard vì "thiếu cảm xúc" hoặc chê landing vì "thiếu mật độ" là sai thước.
2. Nhìn 3 giây rồi viết ra: đây là gì, cho ai, bấm vào đâu. Không viết được là phát hiện số 1.
3. Chạy hai bảng dưới. Mỗi phát hiện ghi: chỗ nào, thấy gì, vì sao hại người dùng, sửa thế nào.
4. Xếp theo mức hại, không theo thứ tự màn. Nhiều nhất 7 mục; phần còn lại một dòng.
5. Tìm 2–3 sản phẩm cùng ngành làm tốt, đặt khung **yếu nhất** của mình cạnh khung tương ứng của họ.

**Loại ngay (một cái là làm lại):**

- Người lạ không nói được sản phẩm làm gì sau màn đầu.
- Màn đầu là lưới thẻ biểu tượng, hoặc hero chỉ có số.
- Ảnh đẹp nhưng không cho thấy sản phẩm.
- Tiêu đề khớp với mọi đối thủ.
- Màn thao tác mở ra bằng trang trí, dữ liệu nằm dưới nếp gấp.
- Có nút, tab, ô tìm không làm gì.
- Số liệu, lời khen, logo không có nguồn.

**Câu thử (trả lời "không" là một phát hiện):**

- Đọc riêng tiêu đề có hiểu mạch trang?
- Mỗi khối có đúng một việc?
- Bỏ thẻ và viền, nhóm còn rõ nhờ khoảng cách?
- Bỏ bóng và gradient, màn còn trông có chủ ý?
- Chuyển động có giải thích điều gì, hay chỉ để có?
- Nút chính nhìn thấy trong 1 giây, và chỉ có một?
- Màn rỗng của tài khoản mới có nói việc tiếp theo?

## Báo cáo trung thực

- Tách **đo được** (tương phản 3,2; tràn 14 px ở 320 px) khỏi **nhận định** (thấy chung chung vì…). Không gắn số cho thứ chưa đo.
- Chưa mở được trang thì nói "đọc từ mã, chưa nhìn"; ảnh chụp là điều kiện của mọi câu "trông ổn".
- Nêu ít nhất một điều đang tốt và nên giữ, để lần sửa sau không xóa mất.
