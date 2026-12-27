# Viết và sửa prompt

Mục lục: [Có đúng là lỗi prompt](#có-đúng-là-lỗi-prompt) · [Viết bản đầu](#viết-bản-đầu) · [Sửa theo vòng](#sửa-theo-vòng) · [Triệu chứng và cách sửa](#triệu-chứng-và-cách-sửa) · [Đầu ra đúng khuôn](#đầu-ra-đúng-khuôn) · [Viết hộ prompt cho công cụ khác](#viết-hộ-prompt-cho-công-cụ-khác)

## Có đúng là lỗi prompt

Xem prompt **đã ráp xong** lúc gửi, không xem tệp mẫu. Biến rỗng, tài liệu bị cắt, hai phần dán nhầm chỗ chỉ thấy ở đó.

| Dấu hiệu | Sửa ở |
|---|---|
| Dữ kiện cần thiết không có trong ngữ cảnh | Khâu tìm, công cụ |
| Gọi nhầm công cụ, sai tham số | Tên, mô tả, schema của công cụ |
| Câu bị đứt giữa chừng | Trần token đầu ra |
| Prompt tốt nhất viết tay, chạy 5 lần đều sai | Model, hoặc chẻ việc |
| Lúc đúng lúc sai trên cùng ca | Định nghĩa còn mơ hồ, hoặc cần mã chốt |
| Hỏng là mất tiền, lộ dữ liệu | Mã cưỡng chế; prompt chỉ là lớp phụ |

## Viết bản đầu

Viết ngắn nhất mà đủ, chạy, rồi thêm theo lỗi thấy được.

1. Kết quả cần có và ai dùng nó. Tiêu chí xong đo được.
2. Ràng buộc kèm **lý do**: "không quá 160 ký tự vì gửi SMS". Có lý do thì model xử đúng cả ca bạn không nghĩ tới.
3. Làm gì khi thiếu dữ liệu, ngoài phạm vi, hoặc hai nguồn trái nhau. Bỏ trống là model đoán.
4. Dữ kiện và luật để hai khối riêng. Dữ liệu từ người dùng hay web bọc trong thẻ có tên, nói rõ đó là dữ liệu.
5. Tài liệu dài đặt trước, câu hỏi và yêu cầu đặt cuối.
6. 2–3 ví dụ **khác nhau**, gồm một ca từ chối hoặc thiếu dữ liệu. Ví dụ mạnh hơn lời dặn: ví dụ nào cũng dài ba câu thì đầu ra sẽ dài ba câu.
7. Phần cố định ở đầu, phần đổi theo lượt ở cuối. Giờ hiện tại hay mã khách ở dòng đầu làm mất cache cả prompt.

Những thứ model hay tự thêm mà nên bỏ:

- "Bạn là chuyên gia hàng đầu với 20 năm kinh nghiệm". Vai chỉ có ích khi nó đổi quyết định; nêu quyết định đó.
- "Suy nghĩ từng bước" cho model có sẵn chế độ suy luận. Dùng tham số mức suy luận của nhà cung cấp.
- Đòi in ra toàn bộ suy nghĩ bên trong. Xin kết luận, giả định, bằng chứng và phép kiểm.
- "Đóng vai năm chuyên gia tranh luận" trong một lượt gọi. Đó là một người kể chuyện năm người; cần góc nhìn độc lập thì gọi riêng.
- Schema công cụ chép lại vào prompt. Để ở tham số `tools`; prompt chỉ nói khi nào dùng, khi nào không.

## Sửa theo vòng

1. Ghi lại hợp đồng: đầu vào, đầu ra, điều không được đổi. Chạy bản hiện tại lấy mốc.
2. Đọc ca hỏng, gom theo **nguyên nhân**, chọn một nhóm.
3. Viết 2–4 bản thử, trong đó một bản sửa ít chữ nhất. Mỗi bản kiểm một giả thuyết. Có một bản **xóa** bớt.
4. Chạy cùng phần ca, cùng cấu hình. Ghi: giả thuyết, sửa gì, kết quả, giữ hay bỏ. Giữ cả danh sách đã loại, kẻo vòng sau thử lại.
5. Bản thắng chạy trên phần giữ lại và toàn bộ ca từng hỏng. Nhận khi hơn ngoài mức dao động, theo [so sánh](so-sanh-va-van-hanh.md), và không nhóm nào tụt.
6. Dừng khi hai vòng không hơn, khi sửa A làm hỏng B rồi ngược lại, hoặc điểm phần sửa tăng mà phần giữ lại đứng yên.

Để máy tự sửa prompt thì phần giữ lại là thứ bắt buộc. Trong một thử nghiệm của SkillOpt, tự nhận mọi "bài học" kéo điểm từ 0,554 xuống 0,026 sau năm vòng; có cổng kiểm thì giữ nguyên 0,570 (số của tác giả, một lần chạy). Giới hạn mỗi vòng vài chỗ thêm, sửa, xóa; không cho viết lại cả tệp.

Mỗi luật có một chỗ ở duy nhất. Cùng một luật ở prompt hệ thống, mô tả công cụ và ví dụ thì sửa một nơi sẽ thành mâu thuẫn.

## Triệu chứng và cách sửa

| Triệu chứng | Nguyên nhân hay gặp | Thử |
|---|---|---|
| Đầy "TUYỆT ĐỐI KHÔNG", càng thêm càng loạn | Vá từng ca | Gộp thành một nguyên tắc có lý do, xóa các câu vá |
| Từ chối cả việc hợp lệ | Lệnh cấm quá rộng | Nói rõ việc được làm, thêm ví dụ sát ranh giới được làm |
| Chép y ví dụ | Ví dụ giống nhau | Ví dụ khác hẳn về nội dung và độ dài |
| Bỏ qua luật ở giữa prompt dài | Quá nhiều luật ngang hàng | Xóa thử từng câu; đưa luật cứng sang mã |
| Bịa khi không có dữ liệu | Không có lối ra | Cho phép "không thấy", kèm ví dụ |
| Dài dòng | Không biết ai đọc | Nêu độ dài và người đọc, ví dụ ngắn |
| Đổi model là hỏng | Prompt vá theo tật của model cũ | Về bản lõi, chạy lại bộ ca, thêm phần riêng thật mỏng |

## Đầu ra đúng khuôn

- Dùng tính năng đầu ra có cấu trúc của nhà cung cấp, không chỉ xin "trả JSON". Tên tham số tra ở tài liệu hiện hành.
- Trường có thể thiếu thì cho phép `null`. Bắt buộc điền là bắt bịa.
- Danh sách đóng luôn có "khác", và theo dõi tỷ lệ "khác".
- Trường bằng chứng, lời phê đứng trước trường kết luận.
- Kiểm hai tầng: đúng schema, rồi đúng nghiệp vụ (tổng bằng các dòng, ngày kết thúc sau ngày bắt đầu).
- Hỏng thì gửi lại **một** lần kèm lỗi cụ thể, sau đó chuyển người. Lặp mãi chỉ ra JSON đúng khuôn với số bịa.
- Lược đồ 80 trường: chẻ theo nhóm trường.

## Viết hộ prompt cho công cụ khác

Hỏi tối đa ba câu, chỉ những câu đổi kết quả: công cụ nào, đầu ra ra sao, điều gì là cấm. Giao **một** prompt chép dán được, không giao ba bản cho người ta chọn. Nêu điều đã thử và đã hỏng, phạm vi tệp được sửa, lúc nào phải dừng hỏi. Tham số riêng của công cụ tạo ảnh, video, mã đổi liên tục: tra tài liệu chính thức, không lấy từ trí nhớ.
