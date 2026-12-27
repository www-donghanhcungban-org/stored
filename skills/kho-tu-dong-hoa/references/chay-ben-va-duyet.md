# Quy trình dài ngày và duyệt

## Cần máy chạy bền chưa

Bảng trạng thái cộng hàng đợi đủ cho tới khoảng 3–4 bước ghi (đề xuất). Cần Temporal hoặc tương tự khi có **hai** trong số này: nhiều bước ghi ở nhiều hệ thống, chờ người hay chờ ngày, phải bù khi hỏng, cần xem từng hồ sơ đang ở đâu.

Chỉ một việc nền, không có bước thứ hai: Temporal có Standalone Activity, không cần bọc trong workflow.

## Temporal

Mã workflow được **chạy lại từ đầu** mỗi khi khôi phục, so từng lệnh với lịch sử. Từ đó ra mọi luật:

- Gọi mạng, CSDL, đọc biến môi trường, tệp: nằm trong activity. Giờ, số ngẫu nhiên, UUID: dùng hàm của SDK, không dùng của ngôn ngữ.
- Duyệt tập hợp không có thứ tự cố định cũng làm lệch.
- Ghi nhật ký bằng hàm của workflow, không thì mỗi lần phát lại in thêm một lần.

**Activity có thể chạy hơn một lần**, kể cả khi lần trước đã làm xong mà chưa kịp báo.

- Khóa chống trùng: mã nghiệp vụ, hoặc `workflow id + tên activity`. **Không ghép số lần thử** vào khóa; một tệp hướng dẫn của Temporal liệt kê cách đó là tốt, nhưng khi ấy mỗi lần thử là một khóa mới.
- "Kiểm rồi mới làm" không đủ khi hai lần chạy chồng nhau. Chèn dòng giữ chỗ với ràng buộc duy nhất, hoặc để hệ thống đích chống trùng.
- Đặt `StartToClose` cho mỗi lần thử. Mặc định **thử lại mãi**: lỗi dữ liệu sai phải khai là không thử lại, không thì kẹt vĩnh viễn mà trông như đang chạy.
- `maximum_attempts` đếm **tổng số lần**, không phải số lần thử lại: chuyển từ Celery `max_retries=3` thành 4.
- Việc dài gửi nhịp tim và lưu tiến độ trong đó; `HeartbeatTimeout` ngắn hơn `StartToClose`. Không có nhịp tim thì thường không nhận được lệnh hủy.
- Đừng tự viết vòng thử lại bên trong activity. Hỏi định kỳ thưa: để activity ném lỗi, đặt hệ số giãn bằng 1.

**Giới hạn:** 2 MB mỗi giá trị, lịch sử tối đa 51.200 sự kiện hoặc 50 MB. Chuyền đường dẫn tới tệp, không chuyền tệp. Vòng lặp dài thì `continue-as-new` ở vài nghìn sự kiện.

### Sửa mã khi còn việc đang chạy

Thêm, bớt, đổi thứ tự, đổi tên activity hay timer làm lệch lịch sử. Lỗi này thường làm hỏng **một lượt xử lý**, không phải cả workflow: trạng thái vẫn là đang chạy, chỉ không nhúc nhích. Phải canh "không tiến triển", không chỉ canh "thất bại".

| Tình huống | Cách |
|---|---|
| Đổi ruột activity, cách thử lại, thêm bộ nhận tín hiệu | Cứ triển khai |
| Đổi chuỗi bước, việc đang chạy ít | `patched`: giữ cả hai nhánh → đợi hết việc cũ → bỏ nhánh cũ → bỏ dấu |
| Triển khai thường xuyên, việc ngắn | Đánh phiên bản worker, ghim việc cũ vào bản cũ |
| Viết lại hẳn | Kiểu workflow mới, việc mới vào kiểu mới |

Trước khi triển khai: phát lại lịch sử thật đã tải về với mã mới, trong CI.

### Bù khi hỏng

- **Đăng ký bước bù trước khi chạy bước chính.** Chạy xong mới đăng ký thì hết giờ chờ ở giữa sẽ không bù cho thứ có thể đã xảy ra.
- Vì vậy bước bù phải chịu được "chưa có gì để bù", và chạy lại được.
- Bù theo thứ tự ngược. Bước không bù được đặt cuối.
- Bù cũng có thể hỏng: thử lại lâu, rồi vào hàng chờ người có tên người chịu trách nhiệm.
- Workflow bị **hủy** thì phần dọn dẹp không tự chạy; đặt nó trong vùng không bị hủy.

### Cloudflare Workflows

Cùng nguyên tắc: tên bước và nhánh rẽ dựa trên đầu vào hoặc kết quả đã lưu; biến trong bộ nhớ mất khi ngủ dậy; ghi ra ngoài phải nằm trong bước. Đọc trang giới hạn hiện hành trước khi thiết kế thời gian chờ và thời gian giữ.

## Duyệt nhiều cấp

Trước hết xem quy trình **đang chạy thật**, gồm cả chỗ gọi điện xin duyệt gấp.

**Trạng thái:** nháp → chờ cấp N → trả lại → đã duyệt → đã thực hiện; và hủy, quá hạn. "Đã duyệt" tách khỏi "đã thực hiện", vì bước chuyển tiền có thể hỏng.

- **Duyệt một bản cụ thể.** Lưu mã băm hoặc số phiên bản của nội dung đã duyệt; lúc thực hiện so lại. Sửa bất kỳ trường ảnh hưởng nào thì quay về cấp đầu.
- Hiện **giá trị thật** sắp gửi đi: số tiền, tài khoản nhận, người nhận. Không để AI viết lời tóm tắt thay cho chúng. Nút ghi rõ "Duyệt chi 50.000.000 đ".
- Người tạo không tự duyệt, kể cả qua ủy quyền. Kiểm quyền ở máy chủ **lúc bấm**, không phải lúc gửi thư.
- Hai người bấm cùng lúc: đổi trạng thái bằng một câu `UPDATE … WHERE trang_thai = 'cho_cap_2'`, 0 dòng là đã có người xử lý.
- Tách hồ sơ để né hạn mức: cộng dồn theo người, nhà cung cấp, kỳ.
- **Đường dẫn trong thư:** mở ra trang xác nhận, đăng nhập, bấm nút gửi `POST`. Bộ quét thư tự mở mọi đường dẫn. Mã dùng một lần, có hạn.
- **Quá hạn** thì từ chối hoặc chuyển cấp, không tự duyệt. Nhắc trước hạn. Người vắng có người thay ghi sẵn.
- Nhật ký chỉ thêm: ai, lúc nào, bản nào, lý do, qua kênh nào.

**Chờ lâu thì xem giới hạn của nền tảng.** n8n: bước chờ duyệt đặt rõ `limitWaitTime`, vì luồng dừng chờ không hạn sẽ dồn lại. Google Application Integration: tối đa 31 ngày, và phát hành bản mới **hủy** mọi hồ sơ đang chờ. Quy trình nào cũng hỏi câu đó: nâng cấp thì hồ sơ đang chờ ra sao?

Bước nào duyệt 100% suốt ba tháng thì đề xuất bỏ hoặc thay bằng luật.
