# Đọc lỗi và lập bộ ca

Mục lục: [Đọc vết](#đọc-vết) · [Chưa có dữ liệu thật](#chưa-có-dữ-liệu-thật) · [Bộ ca](#bộ-ca) · [Chia phần](#chia-phần)

## Đọc vết

Vết là toàn bộ một lượt chạy: prompt thật đã gửi, đoạn được nạp, công cụ gọi, kết quả trả về, đầu ra cuối. Chỉ có đầu ra cuối thì không biết hỏng ở khâu nào.

1. Lấy khoảng 100 vết (evals-skills). Trộn: ngẫu nhiên, ca bị phàn nàn, ca có dấu hiệu lạ (dài bất thường, gọi công cụ nhiều, người dùng hỏi lại). Luôn giữ phần ngẫu nhiên, vì nhóm kia chỉ cho thấy lỗi đã ngờ.
2. Với mỗi vết, người hiểu nghiệp vụ chấm Đạt, Hỏng hoặc Để sau, và viết **lỗi đầu tiên** bằng câu thường. Lỗi phía sau thường là hệ quả.
3. Sau 30–50 vết mới gom thành nhóm. Không lập danh mục trước rồi đi tìm lỗi khớp vào.
4. Tách hai lỗi có cách sửa khác nhau dù trông giống nhau. "Bịa giá" và "lấy giá cũ từ tài liệu" là hai nhóm.
5. Gắn lại nhãn toàn bộ theo nhóm đã chốt, vì chuẩn của người chấm đổi dần trong lúc đọc.
6. Đếm, nhân với thiệt hại, xếp thứ tự. Dừng khi 20 vết mới không ra nhóm mới.

Phần của AI: gom ghi chú, tìm thêm vết giống, dựng màn xem. Phần của người: nhận ra lỗi. Để model đọc thay hết thì nó bỏ qua đúng thứ mà nó không biết là sai.

Với mỗi nhóm, hỏi theo thứ tự này rồi mới nghĩ tới bộ chấm:

| Câu hỏi | Có thì |
|---|---|
| Prompt đã bao giờ yêu cầu điều đó chưa? | Chưa: thêm một câu, chạy lại, thường là hết |
| Dữ liệu cần thiết có trong ngữ cảnh không? | Không: sửa khâu tìm hoặc công cụ, đừng sửa prompt |
| Có phải lỗi mã, lỗi phân tích, bị cắt vì hết trần token? | Có: sửa mã |
| Đã sửa mà còn tái phát, hoặc hỏng là mất tiền? | Có: đáng làm bộ chấm |

Màn xem vết: một vết mỗi trang, hiện đủ ngữ cảnh gập được, ba nút, ô ghi chú tự do, phím tắt, tự lưu. Đầu ra của model là nội dung lạ: làm sạch HTML và chặn ảnh từ xa, kẻo mở màn chấm là gửi dữ liệu ra ngoài.

## Chưa có dữ liệu thật

Hỏi "sinh cho tôi 50 câu hỏi thử" sẽ ra 50 câu lịch sự, đủ dấu, dài như nhau. Làm hai bước tách nhau:

1. Chọn 3 trục **nhắm vào chỗ dễ hỏng**: loại việc, kiểu người hỏi, kiểu rắc rối. Viết tay 20 tổ hợp, để người hiểu nghiệp vụ gạch tổ hợp không có thật.
2. Mỗi tổ hợp mới nhờ model viết thành câu, ở lượt gọi riêng. Đưa cho nó vài câu thật làm mẫu giọng.

Câu tiếng Việt của khách thật có: không dấu, viết tắt (ko, dc, sdt), lỗi gõ Telex, trộn tiếng Anh, chia làm ba tin nhắn. Đưa các dạng đó vào trục.

Không dùng dữ liệu giả cho tiếng địa phương, y tế, pháp lý phức tạp: model không biết nó thiếu gì ở đó (evals-skills). Xin dữ liệu thật đã che.

## Bộ ca

- Bắt đầu 20–50 ca, lấy từ lỗi thật (Anthropic, qua trang nền). Mỗi ca ghi: đầu vào, trạng thái ban đầu, điều phải đúng, cách chấm, nguồn, nhóm lỗi.
- Với một sự cố, lưu **cặp**: ca hỏng và ca gần giống mà đã làm đúng. Chỉ có ca hỏng thì bản sửa quá tay vẫn được điểm cao.
- Có ca **không** được làm: câu ngoài phạm vi, thiếu thông tin phải hỏi lại, yêu cầu phải từ chối.
- Tách nhóm để báo điểm riêng (4–8 nhóm). Một điểm gộp che được nhóm quan trọng đang tụt.
- Hệ thống hiện tại đạt 100% ngay lần đầu là bộ ca quá dễ, không phải hệ thống tốt.
- Ca nằm trong ví dụ của prompt thì bỏ khỏi bộ chấm.
- Che tên, số điện thoại, địa chỉ, số tài khoản trước khi đưa vào git.

Thử skill hoặc prompt được kích hoạt tự động thì cần bốn nhóm: gọi thẳng tên, nói gián tiếp, chìm trong ngữ cảnh dài, và ca **không** được kích hoạt. Chạy có và không có nó trên cùng ca; không hơn thì bỏ.

## Chia phần

| Phần | Dùng để | Được xem |
|---|---|---|
| Sửa | Đọc lỗi, chỉnh prompt | Thoải mái |
| Giữ lại | Quyết có nhận bản mới | Chỉ xem điểm |
| Hồi quy | Ca từng hỏng, nay phải luôn đúng | Mỗi lần đổi |

- Các biến thể của **cùng một sự cố** hay cùng tài liệu gốc nằm cùng một phần. Rải ra hai phần là lộ đáp án.
- Đã nhìn ca trong phần giữ lại để sửa prompt thì phần đó đã hỏng; chuyển nó sang phần sửa và lấy ca mới.
- Agent chạy thử không được đọc thấy đáp án, tên thư mục `eval` hay tệp chấm. Tách thư mục, đổi tên trung tính.
