# Chọn việc, chạy theo lịch, đồng bộ hai hệ thống

## Có nên tự động không

Nên: lặp nhiều, luật nói ra được, sai thì thấy và sửa được. Chưa nên: mỗi năm hai lần, luật còn đổi, sai thì mất tiền mà không ai thấy ngay.

Hỏi trước khi dựng: phần mềm đang dùng đã có tính năng này chưa? Rất nhiều "luồng" chỉ là một ô cài đặt nhắc hạn.

| Nấc | Khi | Thiếu gì |
|---|---|---|
| Script và lịch hệ điều hành | Một nguồn, một đích, dưới vài phút | Tự lo thử lại, báo lỗi |
| n8n | Nối 2–5 dịch vụ có sẵn nút, người không viết mã cũng sửa | Không có giao dịch chung giữa các nút, không bù giờ lỡ |
| Hàng đợi trong ứng dụng | Việc sinh ra từ chính ứng dụng (kho-backend) | Khó nhìn toàn quy trình |
| Temporal, Cloudflare Workflows | Nhiều bước ghi, chờ nhiều ngày, phải bù khi hỏng | Kỷ luật viết mã, thêm hạ tầng |

## Việc theo lịch

**Tham số là khoảng thời gian, không phải "hôm nay".** Lệnh nhận `--tu 2026-12-26 --den 2026-12-27`; lịch chỉ là nơi tính ra hai ngày đó. Có vậy mới chạy bù và chạy lại được.

**Chống chạy chồng.** Trên một máy: `flock -n`. Trên nhiều máy, dùng một câu nguyên tử, không "xem khóa có chưa rồi đặt":

```sql
INSERT INTO khoa_chay (ten, chu, het_han)
VALUES ('dong-bo-don', $1, now() + interval '30 minutes')
ON CONFLICT (ten) DO UPDATE
  SET chu = excluded.chu, het_han = excluded.het_han
  WHERE khoa_chay.het_han < now()
RETURNING chu;
```

Có dòng trả về là giữ được khóa; 0 dòng là người khác đang chạy. Trả khóa bằng `DELETE … WHERE ten = … AND chu = $1`, để không xóa nhầm khóa của lần chạy sau. Hạn phải dài hơn lần chạy lâu nhất. Khóa hết hạn vẫn có thể để hai lần chạy chồng nhau, nên thao tác ghi vẫn cần khóa chống trùng riêng.

**Giờ:** ghi rõ múi giờ `Asia/Ho_Chi_Minh`. Máy chủ và container thường là UTC: `0 8 * * *` thành 15 giờ ở Việt Nam. Tránh phút 0 vì mọi hệ thống cùng dồn vào. Nơi có đổi giờ mùa hè thì tránh khoảng 1–3 giờ sáng.

**Lỡ giờ:** cron và n8n **không chạy bù** khi máy tắt đúng giờ (hẹn giờ của systemd có `Persistent=true`). Đầu mỗi lần chạy, đọc khoảng đã xong gần nhất rồi chạy tiếp từ đó.

**Canh sự vắng mặt:** xong thì gọi một địa chỉ của dịch vụ canh lịch (Healthchecks và tương tự), quá hạn không thấy thì nó báo. Gửi cả tín hiệu bắt đầu để bắt việc treo. Chỉ gọi khi **đạt điều kiện nghiệp vụ** (số dòng lớn hơn 0, tổng khớp), không phải khi lệnh chạy hết.

**Cron khác dòng lệnh:** không có `PATH`, thư mục và biến môi trường quen thuộc. Thử bằng môi trường trống.

## Đồng bộ hai hệ thống

1. **Bảng nguồn đúng theo từng trường**, không theo hệ thống. Địa chỉ của CRM, công nợ của kế toán. Trường không ai nhận thì chưa đồng bộ.
2. **Bảng nối mã** `(ma_ben_a, ma_ben_b)` có ràng buộc duy nhất ở cả hai cột. Không nối bằng tên hay email.
3. **Một chiều trước.** Hai chiều chỉ khi có trường thật sự được sửa ở cả hai nơi.

**Mốc lấy dữ liệu:**

- Mốc là giá trị sửa cuối **lớn nhất trong dữ liệu vừa nhận**, không phải giờ máy mình lúc xong.
- Lấy lùi lại vài phút mỗi lần, gộp theo mã. Nhiều API lọc theo giờ làm tròn hoặc cập nhật chỉ mục trễ.
- Lưu mốc **sau khi** ghi xong hết. Chỉ ghi được một phần thì mốc dừng ở phần đã xong.
- Phân trang theo số trang trên dữ liệu đang đổi sẽ sót và lặp. Dùng con trỏ, hoặc sắp theo mã cố định.
- Bản ghi **bị xóa** thường không xuất hiện trong "đã sửa từ lúc". Quét so danh sách mã theo ngày, hoặc nghe webhook xóa. Danh sách trả về ít bất thường thì dừng, đừng xóa theo.

**Chống vòng lặp:** so giá trị rồi mới ghi, bằng nhau thì thôi; đánh dấu thay đổi do luồng của mình tạo ra và bỏ qua khi nó quay lại. So sau khi chuẩn hóa: `1500.0` và `1500`, khoảng trắng, dạng Unicode của chữ có dấu.

**Rỗng nghĩa là gì:** nguồn trả rỗng là "đã xóa giá trị" hay "không có quyền xem"? Chọn từng trường. Mặc định không ghi rỗng đè lên giá trị đang có.

**Webhook kèm quét định kỳ.** Webhook cho nhanh, quét hằng ngày cho đủ. Webhook tới trễ và lộn thứ tự: coi nó là tín hiệu "đi đọc lại bản mới nhất", đừng tin nội dung cũ trong đó.

**Đối soát hằng ngày:** số bản ghi, tổng tiền, danh sách mã chỉ có ở một bên. So hai tệp CSV theo khóa đã có script ở kho-data.

**Giới hạn gọi:** đọc `Retry-After`. Thử lại có giãn cách tăng dần và phần ngẫu nhiên. Lỗi 4xx ngoài 408, 425, 429 thì thử lại vô ích: đưa vào hàng chờ người.
