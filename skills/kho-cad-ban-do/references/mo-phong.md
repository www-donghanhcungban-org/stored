# Mô phỏng

Chạy xong, đường cong trơn, hình màu đẹp đều không phải bằng chứng. Ba câu hỏi tách rời: **giải đúng phương trình chưa** (lưới, bước), **đúng phương trình chưa** (giả định, biên), **khớp thực tế chưa** (số đo).

## Trước khi chạy

1. Viết câu hỏi mô phỏng phải trả lời và ngưỡng đổi quyết định.
2. Tính tay cỡ con số. Mô phỏng lệch hơn khoảng 20% so với bài tính tay hợp lý thì tìm lỗi trước (text-to-cad).
3. Chọn hệ đơn vị và ghi ra. Với mm, N, MPa thì khối lượng tính bằng tấn: khối lượng riêng của thép là 7,85e-9 tấn/mm³. Để nguyên 7.850 (kg/m³) là sai một nghìn tỷ lần.
4. Chạy một ca có đáp số biết trước bằng đúng quy trình sẽ dùng.

## Tính bền tuyến tính tĩnh

Trả lời được: ứng suất, chuyển vị nhỏ, vật liệu còn đàn hồi, tải đứng yên. **Không** trả lời: mất ổn định, mỏi, rung, va đập, dão, tiếp xúc trượt. Thanh mảnh chịu nén và chi tiết chịu tải lặp mà chỉ có bài tĩnh là chưa đủ.

- Tổng phản lực phải bằng và ngược tổng tải. Không bằng thì chưa đọc ứng suất.
- Ngàm cứng tuyệt đối thường quá lạc quan về chuyển vị và tạo đỉnh giả ở mép ngàm.
- Đỉnh ở góc nhọn, mép ngàm, điểm đặt lực là điểm kỳ dị: bo góc, hoặc đọc cách xa ra.
- Mịn lưới một bậc mà đỉnh đổi hơn 10% là chưa hội tụ (text-to-cad).
- Chuyển vị hơn 1% kích thước thì giả định biến dạng nhỏ đáng ngờ.
- Giới hạn chảy lấy đầu **thấp** của dải, đúng mác và trạng thái nhiệt luyện. Biết "nhôm" hay "thép" là chưa đủ, phải hỏi mác.
- Chi tiết in 3D: độ bền giữa các lớp thay đổi hơn hai lần theo máy và hướng in. Dùng để so phương án, không dùng để kết luận chịu tải.
- Không hạ hệ số an toàn cho hết cảnh báo. Hệ số lấy từ quy chuẩn áp dụng, người có thẩm quyền chốt.

## Lưới và bước

- Ba mức lưới, mịn dần theo tỷ lệ từ 1,1; hệ số an toàn sai số lưới 1,25 khi so ba lưới, 3,0 khi chỉ có hai (NASA, qua trang nền).
- Đổi lưới và bước thời gian **riêng nhau**. Đổi cả hai cùng lúc có thể bù trừ.
- Dòng chảy: báo cả sai số cân bằng khối lượng, và đại lượng cần dùng (lực, lưu lượng), không chỉ phần dư của bộ giải.
- Chất nổ, cháy: phần mềm chạy được với một cơ chế phản ứng không có nghĩa là cơ chế đó đúng ở nhiệt độ, áp suất của bạn. Kiểm dải đã được kiểm chứng (cantera).

## Hàng đợi, kho, chuyền sản xuất

- Chọn trước: một ca có điểm kết thúc, hay trạng thái ổn định lâu dài. Hai bài khác nhau về cách xử lý lúc đầu và hàng còn dở cuối giờ.
- Một lần chạy là **một** mẫu. Hàng nghìn khách trong cùng lần chạy phụ thuộc nhau; lấy khoảng tin cậy từ họ cho khoảng hẹp giả. Chạy nhiều lần độc lập, mỗi lần một số.
- So hai phương án: dùng cùng dòng ngẫu nhiên cho từng nguồn (khách đến, thời gian phục vụ), rồi phân tích **hiệu từng cặp**.
- Khách chưa xong lúc hết giờ phải được đếm và báo, nếu không thời gian chờ bị đẹp giả.
- SimPy: `env.run(until=T)` không xử lý sự kiện đúng tại T. Thời gian không có đơn vị, tự ghi ra. Vòng lặp chờ 0 giây chạy mãi mà đồng hồ không nhích: đặt trần số sự kiện.
- Kiểm bằng ca có công thức, và kiểm số vào bằng số ra cộng số còn trong hệ.

## Robot

- Khối lượng, trọng tâm, quán tính phải có nguồn: mô hình CAD có vật liệu, cân thật, hoặc bảng của hãng. Không gõ theo cảm giác; mọi bộ kiểm cú pháp đều cho qua số bịa.
- Vật in 3D nhẹ hơn khối đặc: dùng cân hoặc khối lượng sợi phần mềm cắt lớp báo.
- STEP của hãng vẽ khối đặc không có động cơ. Chia tổng khối lượng theo thể tích đặt trọng tâm xa khớp hơn thật; thêm khối động cơ tại khớp.
- STL không có đơn vị. Đặt tỷ lệ theo một kích thước đã biết, đừng chỉnh tới khi trông vừa.
- Đối xứng trái phải làm đổi dấu trục và các thành phần ngoài đường chéo của quán tính.
- Chạy máy thật cần người giữ nút dừng.

## Ghép khối FMI

Tệp FMU chứa mã máy chạy được bất cứ gì: chỉ mở tệp có nguồn, trong môi trường tách riêng. `fmpy validate` chỉ kiểm phần mô tả, không chứng minh mô hình đúng. Giảm nửa bước giao tiếp mà kết quả đổi nhiều là bước còn quá lớn.
