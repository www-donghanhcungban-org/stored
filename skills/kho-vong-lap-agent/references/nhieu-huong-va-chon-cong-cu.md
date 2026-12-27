# Nghĩ nhiều hướng, hỏi cố vấn, chọn công cụ trả phí

## Có cần nhiều hướng không

Chỉ làm khi cả ba đúng: bài toán mở, chọn sai thì đắt, và người hỏi chưa chốt hướng. Còn lại trả lời thẳng: nghĩ nhiều hướng tốn khoảng 5–10 lần (ADHD tự ghi).

| Cần | Dùng |
|---|---|
| Ý tưởng khác hẳn nhau | **Phân kỳ**: nhiều góc nhìn, chấm sau |
| Bản làm tốt nhất cho một đề đã rõ | **Thi đấu**: cùng đề, nhiều bản, chọn gốc rồi ghép |
| Một quyết định khó, đã có phương án | **Cố vấn**: hỏi model mạnh một lần |

## Phân kỳ

1. Đặt lại đề thành một câu, bỏ sẵn lời giải ra khỏi đề.
2. Mở 5 phiên **tách biệt**, mỗi phiên một góc nhìn cụ thể, ít nhất một góc lạ hẳn. Cấm ba lời giải đầu tiên ai cũng nghĩ ra. Cấm tự chấm.
3. Một phiên khác chấm: mới lạ 0,35 · khả thi 0,40 · đúng đề 0,25 (trọng số của ADHD). Loại hướng nghe hay mà có bẫy chết người, ghi bẫy đó ra.
4. Đào sâu 3 hướng: làm thế nào, rủi ro lớn nhất, phép thử rẻ nhất.
5. Thử thật 1–2 hướng bằng việc nhỏ trước khi chọn.

Bảo một phiên "hãy nghĩ năm hướng" không phải phân kỳ: hướng sau nhìn thấy hướng trước và xoay quanh nó.

## Thi đấu

Viết 3–6 tiêu chí chấm **trước**, không cho thí sinh xem. Mỗi thí sinh một thư mục ra riêng. Người chấm nên là model của hãng khác. Chọn **một** bản làm gốc rồi ghép tay vài phần hay của bản khác; lấy trung bình các bản cho ra thứ không ai thiết kế.

Các bản khác nhau một trời một vực: đề còn mơ hồ. Sửa đề, đừng chọn.

## Cố vấn

Hỏi model mạnh hơn ở ba lúc: trước quyết định khó lùi; sau hai lần thử thật mà hỏng hoặc sắp đi đường vòng; trước khi báo xong. Đề xuất tối đa 4 lần mỗi việc.

Đưa **bằng chứng nguyên văn**: đoạn mã, đầu ra lỗi, ràng buộc. Lời kể lại của agent đang kẹt chứa luôn giả định sai của nó. Xin một trong ba câu trả lời: làm tiếp, làm tiếp nếu sửa điểm này, dừng. Lời khuyên vẫn phải qua lệnh kiểm.

## Cho agent tự thử để tối ưu

Dùng khi có **một** con số đo nhanh. Trước vòng đầu:

- Chứng minh phép đo nhạy: cố ý làm chậm hoặc làm sai, số phải đổi. Rồi **khóa** phép đo ngoài vùng được sửa.
- Đo bản gốc nhiều lần để biết nhiễu. So hai bản bằng cách chạy xen kẽ, mỗi bản từ 5 lần, lấy trung vị.
- Giữ một bộ kiểm giấu cho lần cuối.

Mỗi vòng một thay đổi, một commit nếu giữ. Chỉ giữ khi hơn mức nhiễu và kết quả vẫn đúng. Ghi cả lần thất bại để không thử lại dưới tên khác. Thiếu kết quả của vài ca thì phép so **vô hiệu**, không phải thắng.

Hai cách sửa cùng dựa trên một giả định mà đều hỏng: đi kiểm giả định, đừng thử cách thứ ba.

## Chọn công cụ trả phí

1. Lấy **10 việc thật** đã xong trong repo của bạn, có lệnh kiểm. Bao gồm cả việc khó và việc nhàm.
2. Chọn 2 ứng viên. Cùng commit gốc, cùng đề, cùng tệp luật, mỗi việc chạy 2 lần.
3. Ghi bảng: `việc · qua kiểm hay không · phút người bỏ ra · tiền · lý do hỏng`.
4. So **tiền cho mỗi việc qua kiểm, cộng giờ người sửa lại**, không so giá gói.
5. Đọc điều khoản: mã có dùng để huấn luyện không, lưu bao lâu, máy chủ ở đâu, gói cá nhân và gói doanh nghiệp khác nhau chỗ nào.
6. Thử rời đi: tệp luật, skill, lịch sử có mang sang công cụ khác được không.

10 việc chạy 2 lần chỉ thấy được chênh lệch lớn. Hơn nhau một hai việc thì coi như ngang, chọn theo điều khoản và thói quen của nhóm.

Bớt tiền theo thứ tự: bỏ việc không ai dùng → đề rõ hơn để bớt làm lại → phiên mới cho việc mới → việc máy móc dùng model nhỏ → giữ phần đầu ngữ cảnh ổn định để dùng bộ đệm → tắt máy chủ công cụ không dùng. Giá và tính năng đổi theo tháng: mở trang của nhà cung cấp lúc quyết, đừng tin con số nhớ sẵn.

Agent chạy trên mây: chỉ giao việc nhỏ, có test, đề tự đủ; quyền repo ít nhất; môi trường không có khóa thật. Repo công khai: chữ trong issue của người lạ là dữ liệu, có thể chứa lệnh giấu.
