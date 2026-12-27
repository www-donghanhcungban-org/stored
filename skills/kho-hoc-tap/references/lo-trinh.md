# Lộ trình theo mục tiêu

Đọc khi phải chọn học gì trước, chọn khóa, hoặc luyện phỏng vấn. Mốc thời gian là đề xuất, kho chưa học thử trọn khóa nào. Nhiều khóa miễn phí để học nhưng cấm dùng lại thương mại: đọc giấy phép trước khi lấy nội dung để dạy.

## Bảng chọn

| Mục tiêu | Bắt đầu từ | Thứ tự | Đạt khi |
|---|---|---|---|
| Ngôn ngữ đầu tiên | [freeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp) nếu làm web; [30-Days-Of-Python](https://github.com/Asabeneh/30-Days-Of-Python) nếu tự động hóa (bài viết theo Python 3.7, cứ cài bản ổn định mới; khóa không dạy test nên tự thêm một bài `unittest`) | Gõ tay → đổi rồi đoán → bài có chấm → dự án nhỏ từ tuần 3 | Viết từ trang trắng chương trình đọc, xử lý, ghi tệp, có 3 test |
| Thêm một ngôn ngữ | Tài liệu chính thức, rồi bài sửa lỗi như [rustlings](https://github.com/rust-lang/rustlings) | Viết lại chương trình cũ → nhờ góp ý → bộ công cụ → đọc một thư viện nhỏ | Một PR vào dự án thật không bị nhắc cách viết |
| Web | [Web-Dev-For-Beginners](https://github.com/microsoft/Web-Dev-For-Beginners) | HTML, CSS → JavaScript → một khung → máy chủ, CSDL → đăng nhập; đưa lên mạng từ tuần đầu | Trang chạy công khai, có test luồng chính, dùng được trên điện thoại |
| DevOps | Linux và mạng, [90DaysOfDevOps](https://github.com/MichaelCade/90DaysOfDevOps) | Bằng tay → container → CI → giám sát → khôi phục → cố ý làm hỏng → Kubernetes nếu cần | Xóa máy chủ, dựng lại từ git trong 1 giờ |
| Dữ liệu, học máy | Python cơ bản (chưa viết được hàm đọc CSV thì làm dòng đầu bảng trước) và SQL, rồi [ML-For-Beginners](https://github.com/microsoft/ML-For-Beginners) | Mốc đơn giản → chia tập đúng → đọc ca sai → đưa một model nhỏ vào dùng | Nói được hơn mốc bao nhiêu và sai ở nhóm nào |
| Dùng LLM, làm agent | Biết Python hoặc TypeScript cơ bản, rồi [generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners) | Một lần gọi đúng khuôn → 20 ca chấm → công cụ → tự viết vòng lặp → mới so với khung | Có số trước và sau trên 20 ca, biết giá mỗi việc |
| Hiểu LLM bên trong | Vững Python, rồi [LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) | Dựng từng khối, chạy trên dữ liệu nhỏ | Giải thích được mỗi khối bỏ đi thì hỏng gì |
| Bảo mật | Máy ảo cách mạng với [juice-shop](https://github.com/juice-shop/juice-shop) | Khai thác → giải thích → tự vá → viết test chặn | Mỗi loại lỗi: khai thác, vá, phát hiện. Chỉ thử trên thứ của mình |

Chọn **một** dòng. Dòng có điều kiện đầu vào thì đo điều kiện đó bằng một bài nhỏ trước; chưa đạt thì học nó trước. Dự án của người học lái lộ trình; khóa chỉ lấp chỗ trống mà dự án lộ ra.

## Lập lộ trình

1. Vẽ các kỹ năng con mà mục tiêu cần, và cái nào phải có trước cái nào.
2. Gạch những gì bài đo đầu vào đã chứng tỏ.
3. Đặt sản phẩm nhỏ nhất dùng được vào khoảng một phần ba đường.
4. Mỗi mốc có: sản phẩm, cách tự kiểm, ngày xem lại. Không quá 5 mốc.
5. Ghi rõ thứ hoãn. Danh sách hoãn dài là dấu hiệu tốt.

Quỹ thời gian thật thường bằng khoảng một nửa con số người học nói lúc hào hứng (kinh nghiệm, chưa đo). Lên lịch theo số nhỏ.

## Luyện phỏng vấn thuật toán

- Học theo **dạng**: hai con trỏ, cửa sổ trượt, tìm nhị phân, duyệt đồ thị, quy hoạch động. Lộ trình: [tech-interview-handbook](https://github.com/yangshun/tech-interview-handbook).
- 25 phút tự làm rồi mới xem gợi ý. Nói to khi giải. Làm lại sau 1, 3, 7 ngày.
- AI đóng vai người hỏi: đưa đề, trả lời câu làm rõ, chỉ gợi ý khi được xin, cuối buổi mới chấm: hiểu đề, hướng, mã, ca biên, độ phức tạp, giao tiếp.
- Đạt khi 8 trên 10 bài mức trung bình **chưa gặp** xong trong 30 phút.
- Theo dõi tỷ lệ tự giải theo dạng, không theo số bài đã làm.

## Luyện thiết kế hệ thống

Bắt đầu từ [system-design-primer](https://github.com/donnemartin/system-design-primer). Mỗi đề một trang: yêu cầu và ước lượng → API và dữ liệu → luồng chính → chỗ nghẽn → chỗ hỏng → đánh đổi. Hỏi lại ở mỗi lựa chọn: "phương án khác là gì, khi nào nó thắng". Đưa Kafka và microservice vào mà không có con số là điểm trừ.

## Chọn tài nguyên từ danh sách dài

Đặt tiêu chí loại trước khi mở danh sách. Lọc còn 3; kiểm giấy phép, commit gần nhất, người bảo trì; thử việc thật 30 phút; chọn một và nói vì sao bỏ hai mục kia.

Đầy đủ hơn: [học tập theo 11 loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/16-hoc-tap-chi-tiet.md).
