# Đo lường

## Hiệu chuẩn

Có tem chưa phải là đo đúng. Với mỗi dụng cụ dùng để **quyết định** đạt hay không:

1. Đọc giấy hiệu chuẩn: sai số tại từng điểm, độ không đảm bảo, điểm hiệu chuẩn có phủ dải đang đo không.
2. So độ không đảm bảo với dung sai sản phẩm. Lớn quá thì đổi dụng cụ, không đổi tem.
3. Ghi giá trị **trước khi chỉnh**. Thiếu số này thì không biết sản phẩm đã đo có ảnh hưởng không.
4. Phát hiện dụng cụ sai: rà lại sản phẩm đã đo từ lần kiểm tốt **gần nhất**. Vì vậy cần kiểm giữa kỳ bằng một mẫu chuẩn để khoảng phải rà ngắn lại.
5. Chỉnh chu kỳ theo lịch sử trôi của chính dụng cụ đó.

Liên kết chuẩn là một chuỗi hiệu chuẩn không đứt đoạn, có tài liệu, mỗi mắt xích góp vào độ không đảm bảo (NIST). Nơi hiệu chuẩn được công nhận thì xem **phạm vi**: đại lượng, dải đo, địa điểm. Ngoài phạm vi thì dấu công nhận không có giá trị cho phép đo đó.

## Kiểm hệ đo (Gage R&R)

Bố trí khởi đầu: 10 chi tiết, 3 người, đo lặp 2–3 lần, thứ tự trộn, người đo không biết mã và không thấy số cũ.

- 10 chi tiết phải **trải hết dải sản xuất**. Lấy 10 cái giống nhau, phần trăm sai của phép đo phình lên giả.
- Đo đúng kiểu đang làm ở máy: cùng đồ gá, cùng ánh sáng, cùng người.
- Đọc biểu đồ trước khi đọc phần trăm: biểu đồ khoảng của từng người để thấy ai đo không đều, biểu đồ theo chi tiết để thấy tương tác người với chi tiết.

Hai mẫu số cho hai câu hỏi:

| Chia cho | Trả lời |
|---|---|
| Dao động quá trình | Có dùng để vẽ biểu đồ, cải tiến được không |
| Dung sai | Có dùng để phân loại đạt hay không đạt được không |

Báo cả hai. Quá trình rất đều thì con số thứ nhất xấu mà con số thứ hai vẫn tốt.

Mốc hay gặp, theo hướng dẫn AIAG qua nguồn thứ cấp: dưới 10% tốt, 10–30% tùy ứng dụng, trên 30% không nhận; số bậc phân biệt từ 5; độ phân giải dụng cụ không quá một phần mười dung sai (cổng của ASPC). Hai mốc đầu **không khớp nhau**: số bậc bằng `1,41 × sigma chi tiết / sigma phép đo`, nên muốn đủ 5 bậc thì %GRR phải dưới khoảng 27%. Ghi rõ hợp đồng dùng mốc nào.

### Đọc kết quả

| Thấy | Sửa |
|---|---|
| Sai do lặp lại lớn | Dụng cụ, đồ gá, vị trí đặt, độ phân giải |
| Sai do người lớn | Cách đọc, huấn luyện, chỉ rõ điểm đo |
| Một người lệch đều | Lực kẹp hoặc góc nhìn; đo cùng nhau một chi tiết |
| Chi tiết nào cũng khó như nhau | Bề mặt hoặc hình dạng chi tiết, định nghĩa điểm đo |
| Khoảng của nhiều nhóm bằng 0 | Dụng cụ quá thô, không phải đo quá tốt |

Đo kiểu đạt hay không đạt: cho cùng bộ mẫu gồm rõ đạt, rõ hỏng và **sát ranh** qua từng người hai lần; so người với chính họ, người với người, người với đáp án. Tách tỷ lệ bỏ lọt khỏi tỷ lệ báo nhầm vì giá của hai loại khác nhau.

Thử phá hủy không đo lặp được trên cùng một vật: cần thiết kế lồng, nhờ người biết thống kê.

## Độ không đảm bảo

- Số trên giấy hiệu chuẩn thường là giá trị **mở rộng** với hệ số k. Chia cho k trước khi đưa vào bảng tính. Quên chia là phóng đại gấp đôi.
- Chỉ có giới hạn ± a, không biết phân bố: chia cho căn 3. Độ phân giải d: `d / (2 × căn 3)`.
- Trung bình của n lần đo dùng `s / căn n`. Đo lặp nhiều không xóa được sai lệch hệ thống của dụng cụ.
- Hai đại lượng đo bằng cùng một dụng cụ có tương quan. Lấy hiệu thì phần chung triệt tiêu; cộng thì dồn lại.
- k = 2 ứng với khoảng 95% khi có đủ số bậc tự do. Phần lớn đến từ 5 lần đo thì k cần khoảng 2,8 (4 bậc tự do).
- Làm tròn độ không đảm bảo còn 1–2 chữ số có nghĩa, rồi làm tròn kết quả theo cùng hàng.
- Ghi kèm: chuẩn hay mở rộng, k, mức tin cậy.

## Kết quả nằm sát giới hạn

Đo 10,098 với giới hạn 10,100 và độ không đảm bảo 0,005 thì chưa biết đạt hay không. **Luật quyết định phải chốt trước khi đo** và ghi trong hợp đồng: nhận theo số đọc, hay thu hẹp vùng nhận vào phía trong một khoảng an toàn. Không có thỏa thuận thì báo số kèm độ không đảm bảo và để người có thẩm quyền quyết.
