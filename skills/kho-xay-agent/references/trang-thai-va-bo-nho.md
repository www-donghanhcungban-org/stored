# Trạng thái, ngữ cảnh, bộ nhớ

Ba thứ khác nhau, để ba chỗ khác nhau:

| | Sống bao lâu | Ở đâu |
|---|---|---|
| Ngữ cảnh | Một lượt gọi model | Ghép lại mỗi lượt |
| Trạng thái phiên | Một việc, qua khởi động lại | CSDL, một dòng mỗi bước |
| Bộ nhớ | Qua nhiều phiên | CSDL, tách theo người dùng |

Danh tính người dùng, quyền, kết nối truyền qua ngữ cảnh chạy của mã, không nằm trong hội thoại.

## Trạng thái phiên

- Bộ lưu trong bộ nhớ của LangGraph mất hết khi khởi động lại; chỉ dùng để thử. Thật thì PostgreSQL.
- Lưu **trước** khi gửi (ý định, mã thao tác, nội dung) và **sau** khi nhận (biên lai). Thử bằng cách giết tiến trình ở cả hai phía của lần ghi.
- Tiếp tục: hỏi nơi nhận về mã thao tác còn treo, rồi mới đi tiếp.
- Hai yêu cầu cùng một phiên: khóa phiên hoặc kiểm phiên bản khi ghi. Người dùng bấm gửi hai lần là chuyện thường.
- Đổi mã khi còn phiên dở của bản cũ: ghi phiên bản vào trạng thái, có đường cho phiên cũ chạy nốt.
- Không lưu khóa bí mật trong trạng thái; lưu tên chỗ để lấy.
- Việc chạy nhiều ngày, chờ người lâu: cân nhắc công cụ thực thi bền (Temporal, DBOS) thay vì tự viết.

## Ngữ cảnh

Mở nguyên văn ngữ cảnh ở bước 30 của một phiên thật trước khi chỉnh. Tính phần nào chiếm nhiều nhất **nhân số lượt**: một schema 3.000 token lặp 40 lượt lớn hơn một kết quả 20.000 token dùng một lần.

| Thấy | Làm trước |
|---|---|
| Kết quả công cụ cũ đi theo hàng chục lượt | Thay bằng một dòng: mã lần gọi, kết luận, chỗ đọc lại |
| Một kết quả suýt tràn | Bắt công cụ phân trang, chặn cỡ ngay ở công cụ |
| Bộ đệm trượt từ đầu | Tìm token đầu tiên khác nhau: giờ hiện tại, mã ngẫu nhiên, thứ tự công cụ |
| Điều tra dài che mất việc chính | Tóm giai đoạn đã xong, giữ vài lượt gần nhất |

- Cắt bớt một kết quả **cũ** làm hỏng bộ đệm từ điểm đó trở đi. Gộp nhiều lần cắt thành một, đừng cắt mỗi lượt.
- Trước khi thay nội dung bằng chỗ đọc lại, thử đọc lại thật.
- Khi tóm giữ bằng được: lời người dùng sửa, điều cấm, việc đã gửi chưa rõ kết quả, cách đã thử hỏng. Lời gọi công cụ đang chờ kết quả thì không cắt.
- Luật hệ thống, quyền và danh sách công cụ do mã ghép lại mỗi lượt, không nằm trong bản tóm.

Thử: nói một điều cấm ở bước 1, chạy qua một lần tóm, tới bước 100 xem agent còn giữ không.

## Bộ nhớ

Bắt đầu từ câu hỏi cần nhớ mới trả lời được, viết 10 câu kèm bản ghi chứng minh. Mốc so: bảng CSDL hoặc tệp, tìm theo khóa. Chỉ thêm vector khi thấy trượt vì khác cách nói; chỉ thêm đồ thị khi câu hỏi cần đi qua quan hệ.

Mỗi điều nhớ là một dòng: `ai · thuộc tính · giá trị · nguồn · có hiệu lực từ · ghi lúc · thay cho`.

- **Hai mốc giờ.** Có hiệu lực từ thứ Hai nhưng thứ Tư mới biết. Hỏi "hôm thứ Ba ta đã biết gì" và "hôm thứ Ba điều gì đúng" ra hai đáp án.
- Sửa là thêm dòng mới trỏ về dòng cũ, không ghi đè. Bản nhập muộn của tin cũ không được lật lại tin mới.
- "Lần này dùng bản đỏ" là việc của phiên, không phải sở thích lâu dài.
- Điều suy ra phải gắn nhãn suy ra. Mười ghi chú chép lại một nguồn vẫn là **một** nguồn.
- Trùng tên thì hỏi lại; độ tương tự không quyết được ai là ai.
- Không tìm thấy khác với kho đang hỏng; trả hai kết quả khác nhau.

**An toàn.** Lọc theo người dùng ở tầng lưu, qua mọi bước kể cả đường dự phòng. Nội dung từ web, thư, tệp không được tự ghi thành điều nhớ: một câu lệnh giấu sẽ sống lại ở mọi phiên sau. Cùng luật cho tệp luật, skill và danh sách công cụ tự nạp: agent không được sửa thứ mà chính nó sẽ nạp lại, trừ khi có người duyệt đúng bản đó.

**Xóa.** Xóa gốc rồi còn bản tóm, chỉ mục, bộ đệm, nhật ký. Thử: xóa một điều, khởi động lại, chạy lại lần nhập cũ, hỏi lại; điều đó không được hiện về.

Bộ nhớ chỉ được giữ khi bộ ca có bộ nhớ **hơn** không có, trên câu chưa dùng để chỉnh.
