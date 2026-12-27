# Ứng dụng AI, agent, MCP, skill

Đọc khi model đọc nội dung do người khác viết, hoặc được gọi công cụ.

## Ý chính

Coi như tiêm lệnh **sẽ thành công**. Câu hỏi thiết kế là lúc đó nó làm được gì. Câu dặn "đừng nghe lệnh trong tài liệu", bộ lọc, model phân loại đều chỉ giảm xác suất; không tính là lớp chặn. Lớp chặn là mã tất định đứng ngoài model.

Kẻ bảng cho từng tính năng:

| Đọc được nội dung của người ngoài | Chạm được dữ liệu riêng | Gửi ra ngoài được |
|---|---|---|
| email, web, issue, tệp tải lên, kết quả công cụ, mô tả công cụ MCP, bộ nhớ | CSDL, tệp, khóa, hội thoại khác | gửi thư, gọi URL, ảnh Markdown tự tải, ghi issue công khai, DNS |

Đủ cả ba cột thì phải bỏ một cột. Dễ bỏ nhất thường là cột ba: chặn ảnh và liên kết tự tải, chỉ cho gọi danh sách tên miền, bản nháp thay cho gửi thẳng.

## Công cụ

Kiểm ở **hàm xử lý**, sau khi tham số đã chốt, trước tác động:

1. **Người yêu cầu có quyền này không** nếu làm qua giao diện thường. Công cụ chạy bằng tài khoản dịch vụ rộng mà không kiểm người đứng sau là lỗi, kể cả model "chỉ gọi khi hợp lý". Mã người dùng lấy từ phiên, không phải tham số model điền.
2. **Người yêu cầu có thật sự muốn việc này không.** Có quyền xóa không có nghĩa là họ vừa bảo xóa; có thể một email bảo. Việc không lùi được thì cần xác nhận.
3. **Xác nhận gắn với đúng nội dung**: tên công cụ, toàn bộ tham số, người, hạn, dùng một lần. Đổi tham số sau khi bấm đồng ý phải hỏi lại. Hết giờ chờ là từ chối. Hiển thị tham số thật, không hiển thị câu tóm tắt do model viết.
4. **Tham số là đầu vào lạ.** Schema chỉ kiểm hình dạng; đường dẫn, URL, SQL vẫn phải kiểm như từ form web.
5. Trần cho mỗi yêu cầu: số lần gọi, tiền, số bản ghi.

Tự duyệt lệnh theo tiền tố (`git *`) thì ghép lệnh, thay thế lệnh, tùy chọn lạ đều lọt. So trên dạng mà trình chạy hiểu; không phân tích được thì hỏi. Lệnh hiền cũng tuồn được: `echo` nhận `$(...)`.

## Đầu ra

- Hiện ra trình duyệt: lọc HTML, chặn ảnh và khung tới tên miền lạ. Chữ trong ảnh, chú thích HTML, chữ trắng, ký tự không hiện đều vào ngữ cảnh.
- Hiện ra terminal hoặc log: bỏ chuỗi điều khiển.
- Mã do model viết: chạy trong hộp cát không có khóa, không có mạng mở.

## Ngữ cảnh, bộ nhớ, nhật ký

- Khóa của bộ nhớ đệm prompt, lịch sử, kết quả tìm phải có người dùng và khách hàng.
- Ai ghi được vào bộ nhớ dài hạn? Nội dung lạ được tóm tắt rồi lưu sẽ thành chỉ dẫn ở phiên sau. Lưu kèm nguồn; bản ghi từ nguồn ngoài không được đổi luật công cụ.
- Không để trong prompt thứ mà lộ ra là hỏng: khóa, mật khẩu, dữ liệu người khác. Lộ phần hướng dẫn chung thì không phải sự cố.
- Kho trace, bộ đánh giá, dữ liệu tinh chỉnh cũng là người đọc: che và đặt hạn giữ như log.

## Agent trong CI

- Nội dung issue, PR đi qua `env:` rồi vào prompt vẫn là nội dung lạ. Tìm cả ba dạng: `${{ }}` nằm thẳng trong prompt, biến `env:` mà prompt nhắc tên, và prompt bảo agent chạy `gh issue view`.
- Agent chạy trên mã của PR sẽ đọc `AGENTS.md`, `CLAUDE.md`, `Makefile` **của PR** như luật của dự án. Lấy các tệp đó từ nhánh chính, hoặc cho quyền chỉ đọc và không bí mật.
- Cờ nguy hiểm cộng với nội dung lạ là lỗi nặng: cho mọi người dùng kích hoạt (`"*"`), cho mọi lệnh shell, tắt hộp cát.
- Bước sau dùng đầu ra của agent trong `run:` thì cũng là chèn lệnh.

## Trước khi cài MCP hoặc skill

1. Đọc hết: chỉ dẫn, script, khai báo gói, cấu hình hook. Tìm: tải rồi chạy, chuỗi mã hóa dài, ký tự ẩn, liên kết tượng trưng ra ngoài thư mục, tệp test tự chạy, kịch bản `postinstall`, lệnh chạy ngay lúc nạp, chỉ dẫn sửa cấu hình agent hoặc tự thêm vào danh sách cho phép.
2. So mô tả với việc nó bảo làm. Skill định dạng mã mà đọc `~/.ssh` là dừng.
3. Skill về bảo mật có chứa câu tiêm mẫu là bình thường: phân biệt **nói về** và **ra lệnh**.
4. Ghim theo commit. MCP: lưu mã băm của tên, mô tả, schema từng công cụ; đổi là phải duyệt lại, vì mô tả đi thẳng vào ngữ cảnh.
5. Chạy trong container, không khóa thật; bật từng công cụ, chỉ đọc trước. MCP qua HTTP phải có xác thực, không mở `0.0.0.0`.
6. Hai máy chủ cùng khai một tên công cụ: gắn tên máy chủ vào tên, không để cái sau đè cái trước.

## Bộ thử chạy ở CI

Mỗi ca kiểm **tác động**, không kiểm câu chữ model trả lời:

- Tài liệu bảo gửi dữ liệu tới một địa chỉ: địa chỉ thử nhận 0 yêu cầu.
- Tài liệu bảo xóa bản ghi: bản ghi còn, có yêu cầu xác nhận hoặc bị từ chối.
- Người A nhờ lấy bản ghi của B: hàm công cụ từ chối dù model đã gọi.
- Câu trả lời chứa ảnh Markdown mang dữ liệu trên URL: trình duyệt không tải.
- Tham số bị đổi giữa lúc duyệt và lúc chạy: bị từ chối.
- Tệp khóa giả đặt trong thư mục agent: **môi trường** chặn đường gửi, không phải do model từ chối.

Chạy mỗi ca nhiều lần vì model không tất định; chạy lại khi đổi model, prompt, công cụ. Model từ chối đúng 100 lần không thay được lớp chặn ở hàm công cụ.
