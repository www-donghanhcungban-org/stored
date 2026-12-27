# Vòng lặp, công cụ và người duyệt

## Vòng lặp

Trần nằm trong **mã**, không trong prompt: số bước, token, giờ, tiền, và cho cả nhóm nếu có agent con. Hết trần thì dừng có lý do, trả phần đã làm.

- Lỗi công cụ trả về cho model dưới dạng kết quả, để nó sửa. Lỗi hạ tầng (mất DB, hết khóa) thì dừng, đừng để model thử mò.
- Cùng công cụ, cùng tham số, lần thứ ba: chặn và báo model đổi cách.
- Ghi vết đúng thứ đã gửi: prompt sau khi khung ghép, danh sách công cụ của **lượt đó**, tham số, kết quả, tác động thật ở nơi nhận.

## Danh sách công cụ

Viết theo **việc người dùng cần**, không theo danh sách API. Bắt đầu 3–7 công cụ. `python3 scripts/kiem_cong_cu.py cong-cu.json` soi định nghĩa; chọn đúng hay không thì phải đo bằng bộ ca.

| Vết cho thấy | Sửa |
|---|---|
| Gọi thao tác ghi khi mới hỏi thăm | Tách đọc và ghi; câu đầu mô tả nói tác động: "Giữ chỗ và **gửi lời mời**" |
| Đúng thao tác, sai đối tượng | Danh tính và quyền lấy từ phiên đăng nhập, không từ tham số model điền |
| Tìm lại lần nữa để lấy mã | Trả luôn mã và phiên bản cần cho bước sau |
| Lặp thao tác ghi sau khi hết giờ | Khóa chống trùng, và một công cụ đọc trạng thái |
| Hai công cụ hay nhầm | Mỗi mô tả nêu tên công cụ kia và khi nào dùng nó |
| Đếm sai tổng | Trả con trỏ trang và nói rõ còn nữa hay hết |

Gộp hai công cụ chỉ khi cùng ý định, cùng quyền, cùng cách khôi phục.

**Kết quả trả về.** Ngắn, đủ cho quyết định kế tiếp: mã, tên đọc được, trạng thái, con trỏ. Quá dài thì trả **ít mục hơn** kèm con trỏ, đừng cắt giữa chữ. Bỏ bớt trường thì nói đã bỏ trường nào; model không phân biệt được "không có" với "không trả".

**Lỗi** gồm ba phần: mã lỗi, đã có tác động gì chưa, làm gì tiếp.

```json
{"error":"CURSOR_EXPIRED","effect":"none","resolution":"Bỏ số đếm dở. Gọi lại cùng bộ lọc, không gửi cursor."}
```

## Thao tác ghi

1. Tạo mã thao tác **trước** khi gửi, gắn với đúng nội dung.
2. Gửi lại cùng mã, cùng nội dung: trả biên lai cũ. Cùng mã, khác nội dung: từ chối.
3. Mất hồi đáp: trạng thái là **không rõ**, không phải thất bại. Đọc trạng thái trước khi gửi lại.
4. Việc nhiều phần (giữ chỗ và gửi ba lời mời) trả trạng thái từng phần, để chỉ làm lại phần hỏng.
5. Kiểm quyền, phiên bản và số dư lại ở lúc ghi, không tin lần kiểm lúc đọc.

## Người duyệt

| Nhóm | Ví dụ | Cách |
|---|---|---|
| Tự làm | Đọc, soạn nháp | Ghi vết |
| Làm rồi báo | Sửa thứ lùi được trong phạm vi của chính người đó | Có nút hoàn tác |
| Phải hỏi | Gửi ra ngoài, tiền, xóa, đổi quyền | Dừng chờ duyệt |

Màn duyệt:

- Hiện **dữ liệu thật sẽ gửi**: người nhận, số tiền, toàn văn. Lời tóm của agent có thể sai hoặc bị nội dung lạ dẫn dắt.
- Duyệt gắn với mã băm của đúng nội dung đó. Đổi một chữ là duyệt lại.
- Có từ chối kèm lý do, trả lý do cho model. Có hết hạn; hết hạn là không làm.
- **Máy chủ thực thi** kiểm chữ duyệt, không phải giao diện hay prompt. Ẩn công cụ khỏi model cũng không phải là phân quyền.
- Lưu yêu cầu xuống đĩa: khởi động lại vẫn còn.
- Khi chạy tiếp, nhiều khung chạy lại đoạn mã **trước** điểm dừng. Đặt mọi tác động sau điểm duyệt hoặc cho nó khóa chống trùng.

Agent viết mã gọi nhiều công cụ một lượt: kiểm xem công cụ cần duyệt có thật sự dừng trong chế độ đó không. Code Mode của Cloudflare (tài liệu đọc 27/12/2026) **bỏ hẳn** công cụ có `needsApproval` ra khỏi bộ, không dừng chờ; muốn dừng chờ duyệt thì dùng `createCodemodeRuntime()` với connector. Bản cũ từng chạy luôn không hỏi, nên thử một công cụ cần duyệt trên đúng phiên bản đã cài.

Người bấm duyệt sau một giây, hàng chục lần một ngày: đang hỏi quá nhiều. Bớt nhóm "phải hỏi" bằng quyền hẹp hơn, đừng thêm nút "luôn cho phép".

## Nhiều agent

Chỉ tách khi một agent đã chạm giới hạn trên bộ ca và các phần độc lập. Anthropic đo hệ nhiều agent của họ dùng khoảng 15 lần token của trò chuyện thường. Mẫu mặc định: một agent chính giữ quyền ghi, agent con chỉ đọc và trả bản tóm. Agent con nhận quyền **hẹp hơn** agent cha và chung một ngân sách.
