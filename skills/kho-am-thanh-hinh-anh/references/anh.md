# Ảnh: tạo, sửa, tách nền, phóng to

## Chọn đường

| Việc | Làm |
|---|---|
| Vài ảnh minh họa, không cần làm lại y hệt | Dịch vụ tạo ảnh |
| Bộ ảnh đồng bộ, cần làm lại, dữ liệu không rời máy | ComfyUI, lưu luồng cùng hạt giống |
| Nằm trong mã sản phẩm | diffusers |
| Ảnh sản phẩm bán hàng | **Chụp thật**, chỉ thay nền; AI vẽ lại sản phẩm thì hàng giao khác ảnh |
| Logo, sơ đồ, biểu đồ, ảnh nhiều chữ | SVG hoặc HTML; không dùng model tạo ảnh |

Giấy phép trọng số khác giấy phép mã: một số bản FLUX.2 cấm thương mại. Đọc đúng trang của bản đang dùng.

## Lời nhắc

Viết theo thứ tự: chủ thể và hành động, bối cảnh, ánh sáng, góc máy và ống kính, chất liệu. Kèm ba điều hay quên:

- Chừa chỗ: "khoảng trống phẳng ở một phần ba bên trái để đặt tiêu đề".
- Không chữ: yêu cầu không có chữ, rồi đặt chữ thật bằng công cụ thiết kế. Dấu tiếng Việt do model vẽ hay sai, và sai mà nhìn lướt không thấy.
- Người Việt, phố Việt: nêu chi tiết cụ thể (loại xe, biển hiệu, đồng phục), nếu không sẽ ra một nơi châu Á chung chung.

Model dùng CLIP (SD 1.5, SDXL) cắt phần quá 77 token mà không báo: ý quan trọng để đầu. Cú pháp `(red:1.5)` là của giao diện như ComfyUI; diffusers thuần đọc nó như chữ thường.

## Sửa ảnh

Nói **đúng một thay đổi**, rồi liệt kê thứ phải giữ: "chỉ đổi áo thành vest xám; giữ nguyên khuôn mặt, tóc, tư thế, ánh sáng, nền". Thiếu phần giữ thì model vẽ lại cả khuôn mặt.

Sửa nhiều bước: đưa kết quả bước trước vào, chỉ mô tả thay đổi mới; giữ bản của từng bước vì ảnh mòn dần qua mỗi vòng. Từ vòng thứ ba nên quay về bản gốc và gộp yêu cầu (đề xuất).

Mặt nạ vẽ lại: trắng là vùng **được vẽ lại**, đen là giữ. Đưa ngược thì cả nền đổi còn vật đứng yên.

## Gọi dịch vụ có tính tiền

1. Tra tham số của đúng model đó. Tỷ lệ, cỡ, hạt giống, nền trong suốt mỗi model một khác, và tham số lạ có thể bị bỏ qua mà không báo.
2. Bản nháp rẻ trước, chọn xong mới tạo bản lớn.
3. Hết giờ chờ hoặc đứt mạng thì kết quả là **chưa biết**, không phải thất bại. Xem lịch sử ở dịch vụ trước khi gửi lại, nếu không sẽ trả tiền hai lần.
4. Kiểm kiểu tệp thật nhận về: tên `.png` có thể chứa JPEG. Nền trong suốt không tồn tại trong JPEG.
5. Ảnh tham chiếu được tải lên bên thứ ba. Ảnh người thật, bản vẽ chưa công bố thì hỏi trước.

## ComfyUI

- Chạy bằng API cần tệp luồng dạng **API format**. Tệp lưu bình thường có khóa `nodes` và `links` thì máy chủ không nhận; xuất lại bằng `File → Export Workflow (API)` (bản cũ: bật Dev mode rồi bấm Save (API)).
- Trước lượt chạy dài: kiểm node và model trong luồng đã có đủ. Thiếu một model là lỗi sau khi đã chờ nạp.
- Máy chủ chết thì dừng và báo. Kiểm bằng `GET /system_stats` ở cổng 8188. Từ WSL hoặc container, `127.0.0.1` là chính container đó chứ không phải máy đang chạy ComfyUI.
- Node cộng đồng là mã chạy với quyền của bạn. Luồng tải trên mạng đòi cài node lạ thì đọc mã node trước, hoặc chạy trong container không có khóa và dữ liệu.
- Truyền cả rộng lẫn cao. Truyền một chiều thì chiều kia giữ số cũ, ảnh méo.

## diffusers

| Triệu chứng | Nguyên nhân hay gặp | Sửa |
|---|---|---|
| Hai đầu, hai thân | Cỡ xa cỡ gốc của model | SDXL làm ở 1024, SD 1.5 ở 512, rồi phóng to |
| Báo lỗi kích thước | Cạnh không chia hết cho 8 | Làm tròn về bội của 8 |
| Ảnh đen toàn bộ | VAE tràn số ở fp16 | Chạy VAE ở fp32; tắt bộ lọc an toàn chỉ giấu triệu chứng |
| Màu cháy, viền gắt | Guidance quá cao (từ 20) | Về 7,5 rồi chỉnh trong khoảng 7–12 |
| LCM ra ảnh rối | Dùng số bước, guidance của model thường | 4–8 bước, guidance khoảng 1 |
| Bật tiết kiệm bộ nhớ mà vẫn tràn | Gọi `.to("cuda")` rồi mới `enable_model_cpu_offload()` | Bỏ `.to("cuda")` |

Cùng hạt giống chỉ cho ảnh giống nhau khi cùng model, cùng bộ lấy mẫu, cùng phiên bản, cùng loại máy. Muốn làm lại thì lưu cả năm thứ.

## Tách nền

- Thử 20 ảnh khó trước: tóc bay, kính, ly, ren, vật cùng màu nền. Ảnh dễ thì công cụ nào cũng đẹp.
- Xem kết quả trên **cả nền đen lẫn nền trắng**: viền sáng chỉ hiện trên nền tối.
- Lưu PNG hoặc WebP. Đổi ảnh trong suốt sang RGB bằng `convert("RGB")` làm hiện lại màu ẩn dưới vùng trong suốt (đã thử với Pillow 13); ghép lên nền màu trước.
- Tách vật ra để lại một lỗ. Muốn nền sạch phía sau thì cần thêm bước vẽ lấp, và phần lấp là tưởng tượng.

## Phóng to và xử lý hàng loạt

- Phóng to bằng model **bịa** chi tiết: mặt người, chữ, biển số, vết nứt. Không dùng cho giấy tờ, y tế, bằng chứng, ảnh nghiệm thu. Ở đó dùng nội suy thường và nói rõ độ phân giải gốc.
- Ảnh điện thoại dựng đứng nhờ thẻ hướng EXIF. Mở bằng Pillow ra ảnh **nằm ngang**, lưu lại thì mất thẻ và ảnh nằm ngang mãi. Gọi `ImageOps.exif_transpose(anh)` ngay sau khi mở.
- Ghi ra thư mục khác, không đè bản gốc. Đếm: số tệp vào bằng số ra cộng số lỗi.
- Đăng công khai thì gỡ EXIF: ảnh chụp ở nhà có tọa độ nhà.

## Nhìn lại ảnh trước khi giao

Mở ảnh thật ở 200%: bàn tay, tai, mắt, chữ và logo nền, bóng đổ, đường thẳng bị cong. So từng ảnh trong bộ cạnh nhau về màu và góc máy. Ảnh tạo ra là minh họa: không dùng làm bằng chứng, ảnh khách hàng, kết quả trước và sau.
