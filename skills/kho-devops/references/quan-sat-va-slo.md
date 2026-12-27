# Quan sát, SLO, cảnh báo

## SLO

- Chọn một hành trình của người dùng, đo ở nơi gần họ nhất. Bắt đầu với hai số: tỷ lệ thành công, và tỷ lệ yêu cầu nhanh hơn một mốc.
- Mục tiêu là **quyết định của người**. Đo hiện trạng, đề xuất, chờ duyệt; đừng chép 99,9% từ ví dụ. Lỗi 4xx thường không tính, nhưng 429 do mình chặn nhầm thì có.
- Hết ngân sách thì làm gì phải viết trước: dừng thay đổi rủi ro, dồn sức sửa độ ổn định.

## Ngưỡng cảnh báo

```bash
python3 scripts/ngan_sach_loi.py --slo 99.9 --ngay 30 --yeu-cau-gio 500
```

Tốc độ đốt = tỷ lệ lỗi ÷ (1 − SLO). Cảnh báo khi **cả hai** cửa sổ vượt ngưỡng: cửa sổ dài chống nhiễu, cửa sổ ngắn để tự tắt khi đã hết.

| Cửa sổ dài và ngắn | Ngưỡng với chu kỳ 30 ngày | Việc |
|---|---|---|
| 1 giờ và 5 phút | 14,4 | gọi ngay |
| 6 giờ và 30 phút | 6 | gọi ngay |
| 3 ngày và 6 giờ | 1 | tạo việc trong giờ làm |

Bốn chỗ hay chép sai:

- Ngưỡng phụ thuộc chu kỳ. Chu kỳ 28 ngày thì 14,4 thành 13,44.
- Chu kỳ ngắn: 7 ngày thì ngưỡng của cửa sổ 3 ngày còn 0,23, tức reo cả khi đang tiêu trong mức cho phép. Đặt ngưỡng 1, hoặc rút cửa sổ dài (script in số giờ tối đa).
- SLO thấp: tốc độ đốt tối đa là 1 ÷ (1 − SLO). SLO 90% tối đa 10 lần, nên ngưỡng 14,4 **không bao giờ reo** kể cả khi sập hẳn.
- Ít lưu lượng: 60 yêu cầu mỗi giờ với SLO 99,9% thì một lỗi đã gọi người dậy. Thêm điều kiện số lỗi tối thiểu, gộp dịch vụ, hoặc dùng phép thử giả lập đều đặn.

## PromQL

- `rate()` trước, `sum()` sau. Cộng bộ đếm rồi mới tính tốc độ thì mỗi lần khởi động lại thành một cú nhảy.
- Cửa sổ của `rate` ít nhất gấp 4 lần chu kỳ lấy mẫu (Grafana).
- Phân vị giữ nhãn `le`: `histogram_quantile(0.95, sum by (le, service) (rate(x_bucket[5m])))`. Không lấy trung bình các p95. Kết quả bị giới hạn bởi mốc của các thùng: mốc cao nhất 10 giây thì p99 không bao giờ hơn 10.
- **Không có lỗi nào thì tử số rỗng, cả phép chia rỗng**, không phải 0: `(sum(rate(loi[5m])) or vector(0)) / sum(rate(tong[5m]))`.
- **Dịch vụ chết hẳn thì không còn chỉ số**, cảnh báo tỷ lệ lỗi im lặng. Luôn kèm một cảnh báo vắng mặt (`absent(…)`, `up == 0`) và một phép kiểm từ bên ngoài.
- `for:` dài cộng cửa sổ dài thành trễ. Tính tổng thời gian từ lúc hỏng tới lúc chuông reo.

## Nhãn

- Số chuỗi là **tích** số giá trị của các nhãn. Không dùng làm nhãn: mã người dùng, mã yêu cầu, đường dẫn thô, câu lỗi. Đường dẫn dùng dạng khuôn `/don/:id`.
- Muốn tra theo người dùng thì để trong nhật ký hoặc vết, nối bằng mã vết.
- Đã lỡ nhiều nhãn: sửa ở **mã phát ra**. Bỏ nhãn lúc thu (`labeldrop`) nhãn đang phân biệt các chuỗi thì hai bộ đếm trộn vào nhau, `rate()` ra số vô nghĩa mà không báo lỗi gì (Grafana). Bỏ nguyên một chỉ số không dùng thì được.

## Nhật ký và vết

- Mỗi dòng: giờ UTC, mức, dịch vụ, phiên bản triển khai, mã vết, tên sự kiện cố định, các trường. Không nối chuỗi vào tên sự kiện, vì khi đó không đếm được.
- Che ở nơi **phát ra**, theo danh sách trường được phép. Che ở nơi lưu là đã gửi đi rồi.
- Nối vết qua hàng đợi: nhét ngữ cảnh vào thông điệp, đọc lại ở bên nhận.
- Lấy mẫu vết: để ứng dụng gửi đủ, quyết định ở Collector, vì tỷ lệ cố định ở SDK bỏ mất đúng những lần lỗi. Đặt rõ `OTEL_TRACES_SAMPLER=always_on`: mặc định của SDK nghe theo tiêu đề của bên gọi, nên khách ngoài có thể tắt vết của bạn (Dash0). Hệ thống nhỏ thì giữ 100%, khỏi lấy mẫu.
- Lấy mẫu theo kết quả cần **mọi đoạn của một vết về cùng một Collector**: tầng trước chia theo mã vết. Hai Collector sau bộ cân bằng tải thường sẽ quyết định trên vết cụt. Giữ: mọi lỗi, mọi yêu cầu chậm, một tỷ lệ nhỏ yêu cầu thường.
- Đếm lượng gọi, lỗi, độ trễ **trước** khi lấy mẫu.
- Collector: `memory_limiter` đứng đầu mỗi đường, đặt 80% trần container. Gộp lô ở `sending_queue` của exporter có lưu đĩa, vì bộ xử lý `batch` mất dữ liệu khi khởi động lại (cần bản 0.138.0 trở lên). Khai một thành phần mà quên đưa vào đường dẫn thì nó bị bỏ qua, không báo lỗi.

## Cảnh báo tốt

- Mỗi cuộc gọi đêm phải trả lời được: ai bị ảnh hưởng, làm gì ngay, trang hướng dẫn nào. Không thì hạ thành việc ban ngày. CPU cao tự nó không gọi ai.
- Báo ổ đĩa theo **thời gian còn lại**, không theo phần trăm.
- Việc theo lịch báo tin **khi xong**; bên ngoài báo động khi không nhận được tin. Cách "báo khi lỗi" im lặng đúng lúc máy chết.
- Hệ thống cảnh báo không nằm cùng máy với thứ nó canh.
- Thử cả đường: làm hỏng thật ở môi trường thử, xem điện thoại có reo không. Kiểm người nhận và nhãn định tuyến, vì cảnh báo đúng mà gửi vào kênh không ai đọc là lỗi thường gặp nhất.
- Tắt tạm phải có hạn và lý do.
