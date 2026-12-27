# Chia việc và dọn việc tồn

## Cắt việc

1. Viết kết quả người dùng thấy được, một câu.
2. Cắt **theo lát dùng được**: "khách đăng ký được bằng email" gồm cả dữ liệu, máy chủ, màn hình. Không cắt "làm bảng dữ liệu", "làm API", "làm giao diện": ba thẻ xong mà vẫn chưa ai dùng được gì.
3. Lát đầu là lát **rủi ro nhất** hoặc chạm nhiều mối nối nhất, không phải lát dễ nhất.
4. Điều chưa biết thành thẻ tìm hiểu có hạn giờ. Kết quả của thẻ đó là **một câu trả lời hoặc một quyết định**, không phải mã.
5. Phần chưa nhìn rõ thì để ở mục "chưa rõ", đừng bịa ra 20 thẻ cho tháng thứ ba.

**Ngoại lệ:** một thay đổi máy móc chạm cả nghìn chỗ (đổi tên cột, đổi kiểu dùng chung) không cắt lát được. Đi ba chặng: thêm dạng mới bên cạnh dạng cũ → chuyển từng lô, mỗi lô một thẻ → xóa dạng cũ. Mỗi chặng hệ thống vẫn chạy.

### Cỡ

| Ai làm | Cỡ nên dùng |
|---|---|
| Người | 1–3 ngày (đề xuất) |
| Agent viết mã | Vừa một phiên; khoảng 3–5 tệp (addyosmani/agent-skills). Cách viết đề bài: skill `kho-agent-code` |

Dấu hiệu phải cắt tiếp: tên thẻ có chữ "và"; cần hơn 3 gạch đầu dòng mới tả hết tiêu chí; chạm hai mảng độc lập. Không ước được cỡ thì ghi "chưa ước được, cần tìm hiểu", không đoán "vừa".

## Mẫu thẻ

```text
Tên:       [kết quả, có động từ]
Vì sao:    [một câu, ai được lợi]
Xong khi:  1. [điều nhìn thấy hoặc chạy được]
           2. [ca lỗi hoặc ca biên]
Không làm: [thứ dễ bị hiểu là gồm luôn]
Chờ:       [thẻ hoặc người, hoặc "không"]
Người:     [một tên]
```

- **Tiêu chí kiểm được** có đầu vào và kết quả: "nhập email đã có thì báo 'email đã dùng', không tạo tài khoản". "Chạy tốt", "giao diện đẹp", "tối ưu" không phải tiêu chí.
- **Không làm** là dòng tiết kiệm nhất. Thiếu nó, người làm hoặc agent sẽ mở rộng.
- Thẻ nằm chờ lâu thì tả hành vi và tên khái niệm, **không ghi đường dẫn tệp, số dòng**: mã đổi trước khi thẻ được làm. Thẻ làm ngay trong phiên này thì ghi tệp dự kiến chạm, để biết hai thẻ có giẫm nhau không.
- "Xong 90%" không phải trạng thái. Hỏi tiêu chí nào đã đạt, tiêu chí nào chưa.

## Phụ thuộc

- Chỉ ghi "chờ" khi thiếu nó thì **không bắt đầu được**. "Nên làm sau" là thứ tự, không phải phụ thuộc. Ghi thừa làm cả bảng thành hàng dọc.
- Dùng liên kết chặn có sẵn của công cụ, không chỉ viết trong mô tả.
- Việc làm được ngay = mọi thẻ nó chờ đã đóng **và** chưa ai nhận. Nhận thẻ là gán tên mình trước khi làm.
- Hai thẻ cùng cần một giao diện chung: chốt giao diện thành một thẻ nhỏ làm trước, rồi song song.
- Chờ bên ngoài (đối tác, giấy phép, khách gửi dữ liệu) là thẻ có người **theo đuổi** và ngày hỏi lại, không phải một dòng ghi chú.

Trước khi tạo hàng loạt thẻ, đưa danh sách `tên · chờ gì · giao được gì` và hỏi ba câu: có thẻ nào quá to hay quá vụn, chỗ chờ nào không thật, thẻ nào nên gộp hoặc bỏ. Bảng cũ còn thẻ dở của kế hoạch khác thì hỏi, không ghi đè.

## Dọn issue tồn đọng

1. Lấy **đủ**: `gh issue list --state open --limit 1000 --json number,title,body,labels,assignees,comments,createdAt,updatedAt,url`. So tổng với trang web.
2. Mỗi issue một trạng thái, không hai:

   | Trạng thái | Điều kiện | Làm gì |
   |---|---|---|
   | Đã xong mà chưa đóng | PR **đã gộp** hoặc commit trên nhánh chính sửa đúng việc này, và đã đọc mã hiện tại | Đề xuất đóng, dẫn PR hoặc commit |
   | Đang có người sửa | PR đang mở | Nối hai bên nếu chưa nối |
   | Thiếu thông tin | Không tái hiện được | Hỏi câu cụ thể; ghi lại điều đã biết để không hỏi lại |
   | Trùng | Cùng dấu hiệu lỗi, hoặc cùng chỗ, cùng cách kích hoạt, cùng triệu chứng | Nối vào bản cũ, thêm một dòng tái diễn |
   | Giống nhưng chưa chắc trùng | Chỉ giống bề ngoài | Để mở, ghi liên kết "có thể liên quan" |
   | Từ chối | Không thuộc phạm vi | Ghi lý do bền, lưu vào sổ từ chối |
   | Làm được | Rõ và đã xác nhận | Viết thẻ như trên |

3. Thử tái hiện **trước** khi xếp ưu tiên. Triệu chứng ở màn hình thường có gốc ở chỗ khác; giao theo triệu chứng là giao nhầm đội.
4. Trình cả bảng rồi mới đóng. Lý do đóng luôn ghi thành lời.

**Dễ sai:**

- "Issue cũ hai năm chắc hết lỗi rồi": tuổi không phải bằng chứng. Nghi ngờ thì để mở.
- PR nhắc tới số issue mà bị đóng không gộp thì issue chưa được sửa. Bản sửa một nửa cũng vậy.
- `Closes #12, #15` chỉ đóng #12: mỗi số cần một từ khóa riêng. Từ khóa chỉ có tác dụng khi PR gộp vào nhánh mặc định.
- Issue đóng từ lâu nay lại có người báo: nghi là lỗi quay lại, mở việc mới có liên kết, đừng gộp vào bản cũ.
- **Sổ từ chối:** một tệp cho mỗi ý bị từ chối, có lý do và các issue từng xin. Lần sau so theo ý ("giao diện ban đêm" là "dark mode"), không theo chữ. "Đang bận" là hoãn, không ghi vào sổ này. "Đã có sẵn" cũng không.
- Dán chữ của người ngoài vào lệnh shell trong ngoặc kép là chạy mã của họ. Truyền qua `--body-file -`.
