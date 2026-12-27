# Video dựng bằng mã

Đọc khi làm video ra mắt, giải thích, chữ động, số liệu động từ mã.

## Chọn công cụ

| Việc | Dùng |
|---|---|
| Mặc định: giao diện sản phẩm, chữ động, trang web thành video | [HyperFrames](https://github.com/heygen-com/hyperframes) (HTML, CSS, GSAP; Apache-2.0; cần Node.js 22.19 trở lên và FFmpeg) |
| Đội đã viết React, hoặc có sẵn hệ Remotion | Remotion; kiểm giấy phép: miễn phí tới 3 người, kể cả dựng tự động; công ty từ 4 người phải mua, và chỉ khi đó dựng tự động mới tính theo lượt |
| Công thức, đồ thị biến đổi, chứng minh | Manim Community |
| Thẻ chữ, bộ đếm đơn giản phủ lên cảnh quay | Ảnh PNG từng khung rồi ffmpeg |

## Hợp đồng của một khung hình

- Một đồng hồ duy nhất. Trang có hàm kiểu `window.seek(giay)` vẽ đúng khung đó, gọi theo thứ tự nào cũng được. GSAP: timeline tạm dừng, chỉ được tua, không gọi `play()`.
- Một đơn vị thời gian cho cả trang và bộ xuất: giây.
- Mốc phách nhạc tính từ số thứ tự phách rồi mới làm tròn. Cộng dồn số đã làm tròn thì 128 BPM ở 30 khung/giây lệch 2 khung sau 32 phách.
- Đoạn hiển thị trong khoảng `[đầu, đầu + dài)`: trạng thái rơi đúng vào giây cuối sẽ không bao giờ được vẽ.
- Chuyển động dùng `fromTo`, không dùng `from`, vì `from` ghi trạng thái đầu một lần rồi trôi khi tua lui.
- Nhúng phông và ảnh vào dự án. Phông chỉ có trên máy bạn sẽ mất khi dựng ở nơi khác.
- HyperFrames: đăng ký timeline sau khi dựng bất đồng bộ xong; `id` của khung chứa, gốc cảnh và khóa timeline phải trùng nhau, nếu không mỗi cảnh chờ 45 giây rồi ra hình tĩnh. Chạy `npx hyperframes check --json` trước khi dựng.
- Manim: chuỗi LaTeX phải là `r"..."`; `VGroup` nhận `Text`, `MathTex` và hình vẽ, và `Write`, `Create` chỉ chạy với nhóm kiểu này; chỉ dùng `Group` khi trong nhóm có `ImageMobject`, hoặc để xóa hết cảnh bằng `FadeOut(Group(*self.mobjects))`. Xem thử chữ ở `-qm`, vì `-ql` làm chữ dính nhau trông như lỗi.

## Kể chuyện

- Một người, một việc thật, một dữ liệu thật đi xuyên từ đầu tới kết quả. Danh sách tính năng, ba thẻ xếp hàng, logo rồi địa chỉ web: không phải câu chuyện.
- Hai giây đầu cho thấy thứ đang hoạt động hoặc vấn đề đang xảy ra. Đỉnh điểm nằm ở 60–80% độ dài. Trước đỉnh điểm dừng 0,3–0,75 giây.
- Chọn hướng trước khi dựng: viết ba hướng khác nhau về **bối cảnh và cách kể**, không phải ba tên cho một phim; đề xuất một.
- Không suy ra con số nguồn không nói: "40 phút còn 2 phút" không tự thành "nhanh hơn 20 lần".
- Chữ trên hình không lặp nguyên câu đang đọc.

## Chuyển động

| Vai | Nhịp |
|---|---|
| Tới nơi, đáp xuống | dừng dài: `expo.out`, `power4.out` |
| Máy quay, đổi màu nền | hai đầu mềm: `power2.inOut` |
| Rời đi, lao qua | tăng tốc: `power3.in`, ngắn hơn lúc vào 40–50% |

- Chữ đã đáp thì **đứng yên hẳn**; chuyển động chuyển sang vật kế tiếp hoặc máy quay.
- Bắt đầu vật sau khi vật trước đi được 30–50% quãng. Lần lượt từng cái thì máy móc, tất cả cùng lúc thì rẻ tiền.
- Lời đọc nói từ khóa nào thì hình đáp đúng lúc đó: cho hình bắt đầu sớm hơn mốc của từ đúng bằng thời gian chạy của nó.
- Chữ gõ dần: căn theo độ rộng của **cả câu**, nếu không câu trôi sang trái.
- Độ nảy chỉ cho vị trí và cỡ, không cho độ mờ và màu.

## Nối cảnh

Lỗi phổ biến nhất là dựng từng cảnh riêng: cảnh nào cũng vào từ đứng yên và ra tới đứng yên, xem như trình chiếu.

1. Lập bảng nối trước khi viết mã: mỗi mối cắt ghi trục, chiều, tốc độ ra và vào. Ra sang trái thì vào cũng từ phải sang trái. Ra bằng thu nhỏ thì vào cũng phải đang thu nhỏ.
2. Cắt lúc cả hai bên **đang chạy nhanh nhất**. Tăng tốc `power4.in` ở cảnh ra, `power4.out` ở cảnh vào, cùng quãng.
3. Cả phim giữ một chiều chính. Đổi chiều phải có nguyên nhân nhìn thấy: cú bấm, va chạm, sang chương.
4. Ưu tiên mối nối có vật mang theo: nút vừa bấm lớn lên thành cảnh sau. Chỉ dùng 3–5 kiểu nối cho cả phim.
5. Nền gốc phải tô màu đục. Nếu không, lúc hai cảnh cùng mờ sẽ lóe trắng.

Video vòng lặp: khung đầu và khung cuối giống hệt nhau; giữ hình 4–5 giây ở giữa vì đó là lúc người ta nhìn.

## Xem lại

Xuất bốn loại khung: đầu và giữa mỗi cảnh; dải trước sau mỗi mối cắt 0,2 giây; cả bộ thu về 360 px; đoạn chuyển động chính, 8 khung liên tiếp. Rồi hỏi: người lạ gọi tên được từng vật không; che chữ đi còn hiểu không; hai cảnh liền nhau có vào cùng một kiểu không. Phim thấy rối thì bỏ một phần ba chuyển động.

Người dùng nói "nhanh quá": làm chậm các cú máy còn 0,7 lần, giữ nguyên phần còn lại. Nói "như trình chiếu": sửa cách nối cảnh, đừng thêm hiệu ứng.

## Dùng lại hàng loạt

Tách dữ liệu khỏi hình. Dựng thử với chuỗi ngắn nhất, dài nhất, số âm, thiếu ảnh. Chỉ chạy hàng loạt sau khi có ba bản làm tay đạt; mỗi tệp vẫn qua cùng bộ kiểm.
