# Họp, báo cáo, thông báo

## Rút việc từ cuộc họp

Có bản chép lời hoặc ghi chú rồi thì làm ở đây. Mới có tệp ghi âm thì chép lời bằng skill `kho-am-thanh-hinh-anh` trước.

1. Đọc **hết** rồi mới ghi. Điều chốt đầu buổi hay bị đổi cuối buổi; chỉ ghi bản cuối, kèm "thay cho ý trước".
2. Xếp mỗi ý vào đúng một ô:

   | Ô | Điều kiện | Ví dụ câu nói |
   |---|---|---|
   | Quyết định | Có người đủ quyền chốt, hoặc hỏi "chốt nhé" và có người đáp | "Ok, mình đi theo phương án B" |
   | Việc | Có người **tự nhận**, hoặc được giao và đáp lại | "Em gửi trước thứ Năm" |
   | Đề xuất | Có người nêu, chưa ai chốt | "Hay mình thử giảm giá?" |
   | Câu hỏi mở | Chưa có trả lời, hoặc hẹn mơ hồ | "Để em xem lại đã" |

3. Mỗi quyết định và mỗi việc kèm chỗ trong bản ghi (phút, hoặc câu trích ngắn). Không trích được thì chưa phải quyết định.
4. Đổi "thứ Sáu", "tuần sau", "cuối tháng" ra ngày theo **ngày họp**, không theo ngày viết. Ghi cả hai: `thứ Sáu → 08/01/2027`.
5. Kiểm lại số tiền, tên riêng, phủ định. Bản chép lời hay sai đúng chỗ này; nghe không chắc thì đánh dấu.

- Không gán việc cho người vắng mặt. Ghi "đề nghị giao cho …, chưa hỏi".
- "Mình sẽ làm" trong bản ghi có thể là cả nhóm hoặc một người. Hỏi, không đoán. Bản tóm tắt ghi tên, tránh chữ "chúng ta".
- Không tìm web để bù phần thiếu trong cuộc họp. Phần thiếu là câu hỏi mở.
- Chuyện lương, nhân sự, nhận xét cá nhân: bỏ khỏi bản gửi rộng, nói với người nhờ là đã bỏ.
- Hai bản: bản gửi mọi người là quyết định, việc, câu hỏi mở. Diễn biến để ở phụ lục.

## Họp nhanh hằng ngày và báo cáo tuần

**Nguồn:** từ lần báo trước, không phải "24 giờ qua". `git log --all --since=…` lọc theo ngày commit được ghi, nên nhánh vừa rebase làm việc cũ hiện thành mới. So với PR và bảng việc.

- Mỗi dòng là một **kết quả kèm trạng thái đúng**: đã viết, đã gộp, đã triển khai, khách dùng được. Không biết đã lên chưa thì viết "đã gộp, chưa xác nhận triển khai".
- Không biến tên commit thành lợi ích: "thêm cache" không cho phép viết "trang nhanh gấp 3". Số cải thiện phải có phép đo.
- Không suy "đang bị chặn" từ việc thẻ đó không có commit. Hỏi người làm.
- Việc bị chặn có bốn phần: cần gì, từ ai, đã thử gì, tới ngày nào thì hỏng gì.

**Mẫu báo cáo tuần** (đọc trong 30 giây):

```text
Trạng thái:  [xanh | vàng | đỏ], tuần trước [..]. Vì: [một câu]
Cần quyết:   [câu hỏi, lựa chọn, hạn trả lời] | không
Hứa tuần trước:  xong [..]; trễ [.. vì ..]; bỏ [..]
Dự báo:      85% trước [ngày], tuần trước là [ngày]
Rủi ro:      [dấu hiệu], [người lo], [ngày xem lại]
Tuần tới:    [2–3 kết quả]
```

- Định nghĩa màu trước. Đề xuất: vàng là dự báo 85% đã vượt ngày hứa mà còn cách sửa; đỏ là cần người trên quyết. Dự án xanh mười tuần rồi đỏ ngay tuần cuối là do không ai định nghĩa màu.
- Ngày dự báo **dời bao nhiêu so với tuần trước** nói nhiều hơn chính ngày đó.
- Báo tin xấu lúc dự báo vượt ngày hứa, không đợi tới ngày hứa.

**Báo trễ:** ngày cũ, ngày mới kèm mức chắc chắn, nguyên nhân một câu, đang làm gì, cần gì từ người đọc. Đừng hứa ngày mới rồi trễ lần hai: lấy mốc 85% hoặc nói ngày sẽ có dự báo.

## Thông báo thay đổi hoặc bảo trì

```text
Sắp thay đổi: [tên] ([môi trường])
Lúc:       [ngày giờ, múi giờ], khoảng [..]
Làm gì:    [một câu]
Ảnh hưởng: [đúng lời người chịu trách nhiệm] | <cần: ảnh hưởng>
Lùi lại:   [cách, thời gian] | không lùi được
Trùng việc của bạn thì trả lời ở đây.
```

- Tối đa khoảng 8 dòng (culiops/culiops-skills). Dài hơn là không ai đọc.
- **Ảnh hưởng do người chịu trách nhiệm nói.** AI không ước thời gian gián đoạn, không thêm "sẽ tự hồi phục".
- Đánh dấu "xong" chỉ khi đã áp dụng **và** đã kiểm. Chưa kiểm: "đã áp dụng, chờ kiểm". Hỏng: nói đã lùi lại hay chưa.
- "Đã kiểm" ghi đúng cái đã kiểm. Cấu hình khớp không có nghĩa là dịch vụ khỏe.
- Không gọi cả nhóm (`@all`, `@channel`) khi người nhờ chưa bảo.
- Không thay người gửi hứa "tôi sẽ cập nhật ở đây".
- Che IP, mã tài khoản, địa chỉ máy chủ. Gặp khóa hay mật khẩu trong tài liệu nguồn: che, báo người dùng loại gì và ở đâu, nhắc đổi khóa, không lặp lại giá trị.

## Họp nhìn lại

- Thu ý bằng chữ trước khi nói. Mở đầu bằng việc đã hứa lần trước: xong chưa.
- Chốt tối đa 2–3 việc, mỗi việc có người, hạn, và dấu hiệu biết là có tác dụng. Đưa vào **cùng bảng việc**, không để trong biên bản.
- "Giao tiếp tốt hơn", "cẩn thận hơn" không phải việc. Đổi thành thứ quan sát được: "thẻ thiếu dòng Không làm thì không kéo vào".
- AI chỉ nhóm ý và đếm. Không chẩn đoán cảm xúc của từng người.
