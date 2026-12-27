# So sánh phương án, chọn model, ghi vết

Mục lục: [So hai bản](#so-hai-bản) · [Chấm agent](#chấm-agent) · [Chọn model](#chọn-model) · [Ghi vết](#ghi-vết) · [Cổng tự động](#cổng-tự-động)

## So hai bản

Cùng ca, cùng cấu hình, đổi **một** thứ. So theo từng ca, không so hai trung bình rời.

1. Đếm hai số: ca **mới đúng** và ca **mới hỏng**. Ca hai bản cùng kết quả không nói gì về việc bản nào hơn.
2. Tra bảng. Đây là phép kiểm dấu hai phía, mức 0,05, kho tự tính:

| Số ca mới hỏng | Cần ít nhất bao nhiêu ca mới đúng |
|---|---|
| 0 | 6 |
| 1 | 8 |
| 2 | 10 |
| 3 | 12 |
| 4 | 13 |
| 5 | 15 |
| 6 | 17 |
| 8 | 20 |
| 10 | 23 |

   Ngoài bảng thì tính, đừng ngoại suy. Với `h` ca mới hỏng, `d` ca mới đúng, `h < d`: `p = 2 * sum(math.comb(h + d, i) for i in range(h + 1)) / 2 ** (h + d)`, cần dưới 0,05.

   Ví dụ từ 41 lên 43 trên 50: 5 ca mới đúng, 3 ca mới hỏng thì chưa phân biệt được (p khoảng 0,73). Nói đúng như vậy, không nói "tăng 4%".
3. Mỗi ca chạy vài lần thì lấy trung bình **trong ca** trước. 20 ca chạy 5 lần vẫn là 20 ca, không phải 100.
4. Nhiều ca chung một tài liệu gốc: bốc lại theo tài liệu. Bỏ qua điều này có thể làm sai số nhỏ đi hơn ba lần (Anthropic, qua trang nền).
5. Đọc từng ca mới hỏng. Một ca lộ dữ liệu nặng hơn mười ca đúng thêm.
6. Chạy bản cũ với chính nó một lần. Mức chênh đó là nhiễu nền.

Thử 15 bản rồi báo bản tốt nhất là chọn may mắn: chạy bản đó trên phần ca chưa ai xem.

Chưa phân biệt được thì có ba lối: thêm ca khó, giữ bản đơn giản hơn, hoặc chọn theo giá và độ trễ. Không có lối "chắc là tốt hơn".

## Chấm agent

- Dựng lại môi trường sạch cho mỗi lượt. Tệp, dòng CSDL, email còn sót từ lượt trước làm lượt sau đúng nhờ may.
- Bắt đầu 20 việc, mỗi việc 5 lượt (đề xuất). Báo hai số: đúng ít nhất một lần, và **đúng cả 5**. Việc khách dùng một lần mà thôi thì số thứ hai mới đáng kể.
- Lượt lỗi môi trường, hết giờ vẫn tính vào tổng, kèm lý do.
- Có ca đối chứng: không có công cụ hoặc skill mới. Bản đối chứng làm được hết thì ca quá dễ.
- Đọc vết các lượt **đạt** nữa: agent có thể sửa tệp chấm hoặc tìm thấy đáp án.

## Chọn model

1. Viết ràng buộc loại trước: dữ liệu được gửi đi đâu, độ trễ p95, giấy phép, trần tiền.
2. Bảng xếp hạng chỉ để lọc còn 3–4 ứng viên. Tên, giá, giới hạn tra ở trang chính thức **hôm nay**; trí nhớ của model về các model khác thường cũ.
3. Cho mỗi ứng viên một lượt chỉnh prompt công bằng. Dùng prompt vá riêng cho model cũ là chấm sự quen thuộc.
4. So tiền trên mỗi **việc đạt**: tổng tiền kể cả lượt thử lại chia cho số việc đạt. Model rẻ mỗi token mà phải thử ba lần có thể đắt hơn.
5. Tiếng Việt: xem riêng ca không dấu, tên riêng, số tiền. Cùng một câu tiếng Việt có thể tốn số token rất khác nhau giữa các model, nên đo token thật.
6. Ghim phiên bản có ngày. Ghi điều gì sẽ khiến chọn lại, và model dự phòng đã chạy qua bộ ca.

Chia việc dễ cho model nhỏ chỉ khi có cách nhận ra việc dễ rẻ hơn khoản tiết kiệm.

## Ghi vết

Mỗi việc một vết: prompt thật đã ráp, phiên bản prompt và model, từng lần gọi công cụ, token (tách phần đọc từ cache), thời gian, kết quả, phản hồi của người dùng.

- Che dữ liệu cá nhân **trước khi gửi** đi, ở mã của mình. Che ở màn hiển thị là dữ liệu đã nằm trong kho rồi.
- Gửi vết không đồng bộ, có hạn chờ. Kho vết sập thì dịch vụ vẫn chạy; thử bằng cách trỏ sang địa chỉ chết.
- Tiến trình ngắn (hàm serverless, script) phải đẩy hết hàng đợi trước khi thoát, nếu không vết biến mất đúng lúc lỗi.
- Tên trường theo quy ước GenAI của OpenTelemetry để đổi công cụ được. Quy ước còn thay đổi, ghi lại bản đang dùng.
- Công cụ tự đặt nên thử trước: Langfuse; hoặc Phoenix (giấy phép ELv2, hạn chế bán lại dạng dịch vụ).
- Ba số nhìn hằng tuần: tiền mỗi việc đạt, tỷ lệ đọc từ cache, năm việc tốn nhất.

Đạt khi: từ một lời phàn nàn, tìm ra đúng vết trong 2 phút (đề xuất).

## Cổng tự động

- Mỗi lần đổi prompt, model, công cụ: chạy chấm bằng mã trên bộ hồi quy. Phải 100% ca hồi quy, vì đó là lỗi đã sửa.
- Model chấm chỉ được chặn khi đã qua mức đo với người. Chưa qua thì ghi cảnh báo.
- Bộ chấm phải **đỏ** khi tệp ca rỗng, thiếu nhóm, hoặc số kết quả khác số ca. Cổng xanh vì không chạy ca nào là lỗi hay gặp nhất.
- Công cụ: promptfoo khi so prompt bằng tệp cấu hình; Inspect khi cần môi trường cô lập cho agent. Dưới 50 ca, một script gọi API và ghi JSONL là đủ.
