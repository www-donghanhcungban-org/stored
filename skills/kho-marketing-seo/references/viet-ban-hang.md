# Trang bán hàng, bài đăng, câu chữ

## Đầu vào thuộc loại nào

| Đầu vào | Làm |
|---|---|
| Đề bài trống, hoặc bản nháp toàn câu sáo | Hỏi dữ kiện, rồi viết mới |
| Có giọng thật: ghi âm, tin nhắn, bài chủ quán tự viết | Giữ lập luận, thứ tự và **từ của họ**; chỉ dọn |
| "Sửa giúp cái tiêu đề" | Sửa đúng chỗ đó, trả phần còn lại nguyên vẹn |

Lỗi hay gặp nhất của AI là đem cách thứ nhất dùng cho loại thứ hai: bài mượt hơn, và mất người viết.

## Hỏi trước khi viết

Năm câu, thiếu câu nào thì để `[CẦN: …]` trong bản nháp:

1. Khách là ai, đang ở tình huống nào thì tìm tới? Xin 3–5 câu **nguyên văn** của khách.
2. Họ đang dùng gì thay thế, và chê điều gì ở nó?
3. Điều gì mình làm được mà bên cạnh không nói được?
4. Bằng chứng: số đo, ảnh trước sau, tên khách cho phép dùng, giấy tờ.
5. Người đọc làm gì tiếp, và bấm xong thì có gì xảy ra?

## Lọc từng câu

Mỗi câu trên trang qua ba câu hỏi: hình dung được không; đúng sai kiểm được không; đối thủ chép y nguyên sang trang họ có hợp không (hợp là hỏng). Đạt cả ba thì giữ; đạt hai thì sửa; còn lại viết lại từ dữ kiện hoặc ghi `[CẦN: …]`.

Tiêu đề và nút: soạn 2–3 bản khác **ý**, chọn một, nói vì sao. Ba bản khác nhau mỗi tính từ là một bản.

## Câu khẳng định và bằng chứng

Không có nguồn thì không viết. Khi từ chối một câu, nói luôn **cần gì để được viết nó**: "Có danh sách đơn từ 2021 tới nay thì ghi được số khách; hiện viết 'nhận sửa trong ngày ở 6 quận nội thành' vì điều này đã xác nhận."

Câu đã bỏ hay lẻn về theo bốn đường:

- Rơi mất điều kiện: "nhanh gấp 3 ở bản doanh nghiệp" thành "nhanh gấp 3".
- Suy ra rồi viết như dữ kiện: "đồng bộ mỗi giờ" thành "luôn cập nhật".
- Bản làm mềm: không chứng minh được "10.000 khách" thì viết "hàng nghìn khách tin dùng". Vẫn là câu đó.
- Mượn uy tín không ghi của ai: "được báo chí nhắc tới".

Đánh giá, lời khen, logo khách, số đếm giả là việc không làm, kể cả "để tạm cho đẹp". Dùng khung trống ghi rõ là chỗ chờ. `python3 scripts/soi_trang.py trang.html` liệt kê các câu cần chứng minh, kể cả trong title và mô tả.

## Luật quảng cáo ở Việt Nam

Theo bộ kiểm vn-law-check (dẫn nguồn thứ cấp cho Thông tư 12/2026); đối chiếu văn bản gốc trước khi chạy, cách tra ở `kho-viet-nam`:

- "Nhất", "duy nhất", "tốt nhất", "số một", "dẫn đầu" và từ tương tự, kể cả chữ nước ngoài như "No.1", "best": cần tài liệu hợp pháp chứng minh, là khảo sát của tổ chức nghiên cứu thị trường, hoặc giải thưởng, cuộc thi quy mô toàn quốc, khu vực, quốc tế, và ghi tên, số, ngày của tài liệu ngay trong quảng cáo. Tài liệu hết hạn thì gỡ câu đó. Tính cả title, banner, thẻ meta.
- Bài tài trợ phải có dấu hiệu nhận biết. Người có ảnh hưởng phải báo là quảng cáo **trước và trong khi** quảng cáo, và không giới thiệu thứ mình chưa dùng hoặc chưa hiểu rõ.
- Thực phẩm bảo vệ sức khỏe có câu khuyến cáo bắt buộc. Thuốc, mỹ phẩm, thiết bị y tế cần giấy tờ lưu hành.
- Đồng ý điều khoản không gộp với đồng ý nhận quảng cáo.

## Trang đích

- Câu đầu trang khớp quảng cáo hay truy vấn đưa người ta tới. Quảng cáo nói giá mà trang không có giá là mất khách ngay.
- Màn hình đầu trên **điện thoại**: lời hứa, một bằng chứng, một nút hoặc số điện thoại. Chụp ở bề ngang 390 px để kiểm (đề xuất).
- Một hành động chính. Nút nói điều nhận được: "Đặt lịch sửa" thay cho "Gửi".
- Trả lời điều khách ngại đúng chỗ họ ngại: phí phát sinh cạnh giá, chính sách đổi trả cạnh nút mua.
- Form chỉ hỏi thứ dùng ngay ở bước kế. Mỗi trường thêm vào phải có người dùng tới nó.
- Trang ít khách thì sửa điều rõ ràng sai rồi hỏi 5 người, chưa chạy A/B; cách tính ở `kho-san-pham`.

## Bài mạng xã hội

- Một ý một bài, rút từ thứ có thật: ca vừa làm, câu khách hỏi, số vừa đo. Từ một bài dài lấy ra 5–10 ý, mỗi bài đọc riêng phải hiểu.
- Ý chính nằm trước chỗ bị gập: khoảng 125 ký tự ở Instagram, 150 ở TikTok, 210 ở LinkedIn (theo marketingskills). Instagram và TikTok giới hạn 5 hashtag. Số này hay đổi; kiểm lại. Zalo chưa có nguồn đọc được.
- Bỏ: mỗi câu một dòng suốt bài, "Bạn nghĩ sao?" cho có, kể khổ không có thật, biểu tượng làm gạch đầu dòng.
- Bài ra mắt viết từ nhật ký mã: số nào không có trong commit hoặc lời người làm thì không ghi; chỉ soạn nháp, người đăng.
- Gắn nhãn chiến dịch theo **một** quy ước (chữ thường, không dấu, không đổi giữa chừng). Không gắn UTM vào liên kết nội bộ: nó xóa nguồn thật của khách. Đừng cộng số từ từng nền tảng quảng cáo; đối chiếu với tổng đơn, phần dư ghi "không rõ".

## Dấu vết máy viết

Hình dạng câu lộ hơn từ ngữ. Một dấu hiệu đơn lẻ không chứng minh gì; lặp lại mới là vấn đề. Phần tiếng Việt là đề xuất của kho, chuyển từ hai nguồn tiếng Anh:

| Dấu hiệu | Sửa |
|---|---|
| "Không chỉ là X, mà còn là Y", "Không phải X. Mà là Y." | Nói thẳng Y kèm dữ kiện |
| "Không A, không B, không C" | Nói điều sẽ xảy ra; giữ tối đa một điều "không" gần nút |
| Tự hỏi tự đáp: "Kết quả? Nhanh gấp 3." | Bỏ câu hỏi |
| Bộ ba theo phản xạ: "nhanh, gọn, hiệu quả" | Một điều cụ thể nhất |
| Đuôi thừa sau dấu phẩy: ", giúp bạn yên tâm hơn" | Dừng ở ý chính |
| Mở đầu "Trong thời đại số", "Bạn có biết", "Hãy cùng khám phá" | Vào thẳng việc |
| "Giải pháp toàn diện", "nâng tầm", "tối ưu hóa trải nghiệm", "đồng hành cùng" | Thay bằng việc thật được làm |

Khi sửa văn người khác: không đụng lời trích, số, tên, điều kiện, và mức chắc chắn ("có liên quan" không thành "gây ra"). So bản cuối với bản gốc từng con số và từng lời trích. Không thêm dữ kiện để câu "cụ thể hơn". Sửa cả bài dịch cứng thì dùng `kho-viet-nam`.
