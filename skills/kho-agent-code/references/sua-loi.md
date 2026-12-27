# Sửa lỗi

## 1. Một lệnh đỏ

Trước khi đọc mã để đoán, phải có **một lệnh** đạt cả bốn: đã chạy thật; đỏ đúng triệu chứng người dùng tả, không phải lỗi khác gần đó; cho cùng kết quả mỗi lần; chạy trong vài giây và không cần người bấm.

Thử theo thứ tự: test sẵn có → `curl` vào máy chủ chạy cục bộ → lệnh CLI rồi so đầu ra → trình duyệt không giao diện → phát lại một yêu cầu đã ghi → khung nhỏ chỉ gọi đúng hàm đó → sinh 1.000 đầu vào ngẫu nhiên → chạy bản cũ và bản mới cùng đầu vào → cuối cùng mới nhờ người thao tác.

Lỗi chập chờn: nâng tần suất trước khi tìm nguyên nhân. Lặp 100 lần, chạy song song, thêm tải, thu hẹp thời gian chờ. Lỗi ra 50% số lần thì gỡ được; 1% thì chưa.

Sau đó thu nhỏ: bỏ từng thứ một, giữ khi vẫn đỏ. Dừng khi bỏ bất cứ thứ gì cũng hết đỏ.

## 2. Khoanh chỗ hỏng

Hệ nhiều chặng (màn hình → API → hàng đợi → DB): ghi vào và ra ở **mọi ranh giới một lần**, chạy một lượt, tìm chặng đầu tiên có đầu vào đúng mà đầu ra sai. Đừng đoán chặng rồi thêm log ở đó.

- Vừa hỏng gần đây: `git bisect start <commit hỏng> <commit tốt>` rồi `git bisect run ./do.sh`, trong đó `do.sh` thoát **125** khi commit không build hay cài được (`make || exit 125`) để bỏ qua. Thiếu nó, commit hỏng vì lý do khác bị tính là thủ phạm. Để `do.sh` ngoài git, vì bisect đổi cây làm việc.
- Log tạm gắn thẻ riêng, ví dụ `[DBG-7f3]`, để cuối cùng `rg "DBG-7f3"` và xóa sạch.
- Log không in bí mật, token, dữ liệu khách.

## 3. Giả thuyết bác bỏ được

Viết 3–5 giả thuyết, xếp theo khả năng. Mỗi cái một dòng: "nếu do A thì đổi X sẽ thấy Y". Thử từng cái, mỗi lần đổi **một** thứ. Không đoán được Y thì chưa phải giả thuyết.

Sửa hỏng 3 lần: dừng. Các lần sửa đó cùng tin một điều; đi kiểm chính điều đó, hoặc xem lại thiết kế, trước lần thứ tư. Báo người biết.

## 4. Sửa và chứng minh

Đủ ba nhánh, **cùng một lệnh**:

| | Phải thấy |
|---|---|
| Mã cũ | Đỏ, đúng thông báo của lỗi |
| Có bản sửa | Xanh |
| Gỡ bản sửa ra, giữ test | Đỏ lại, vẫn thông báo đó |

Nhánh ba bắt được test luôn xanh. Đỏ vì thiếu import hay sai cài đặt không tính: test phải chạy tới đúng dòng khẳng định.

Đặt test hồi quy ở chỗ gọi giống người dùng thật. Không có chỗ nào như vậy thì đó là phát hiện về thiết kế: nói ra, và giữ lệnh đỏ ở dạng script thay vì viết test giả bằng năm lớp giả lập.

## 5. Tìm anh em của lỗi

Cùng lỗi thường nằm ở chỗ khác. Tìm chính xác mẫu vừa sửa trước, rồi nới **từng yếu tố một** (tên biến, tên hàm, kiểu). Dừng nới khi quá nửa kết quả là nhiễu. Tìm cả ngoài thư mục đang sửa. Chỗ tương tự nhưng ngoài phạm vi thì liệt kê, không tự sửa.

## 6. Test tốt và test giả

| Test giả | Vì sao vô ích |
|---|---|
| Giá trị mong đợi tính bằng đúng công thức của mã | Mã sai thì test sai theo. Viết số tính tay |
| Giả lập trả về cái mình muốn rồi khẳng định nó | Chỉ kiểm bản giả lập |
| Bản giả lập khác dịch vụ thật | Xanh ở đây, đỏ khi chạy thật |
| Khẳng định "có gọi hàm X" | Đổi cách viết là đỏ, sai kết quả vẫn xanh |
| Viết hết test rồi mới viết mã | Test theo tưởng tượng; làm từng hành vi một |

Thử nhanh một bộ test: đảo một điều kiện trong mã mới (`<` thành `<=`, bỏ một dấu phủ định), chạy lại, rồi trả về như cũ. Vẫn xanh là thiếu test.

## 7. "Lỗi này có từ trước"

Chỉ được nói sau khi chạy **cùng lệnh** trên mã gốc chưa sửa và thấy đỏ y vậy. Dùng worktree riêng ở commit gốc, đừng `git stash` việc đang dở.
