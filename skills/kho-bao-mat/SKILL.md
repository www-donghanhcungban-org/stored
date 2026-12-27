---
name: kho-bao-mat
description: "Phòng thủ cho hệ thống của mình: rà lỗ hổng trong mã và PR, rò dữ liệu giữa người dùng hoặc khách hàng, GitHub Actions, vá thư viện, khóa và mật khẩu, chống tiêm lệnh vào AI, xử lý khi bị lộ hoặc bị xâm nhập. Dùng khi nói 'rà bảo mật giúp', 'user này xem được dữ liệu của user khác', 'npm audit ra 80 lỗi', 'lỡ đẩy API key lên git', 'chatbot bị dụ', 'máy chủ có đăng nhập lạ', cho nhập URL từ ngoài. Dựng mới đăng nhập, RLS, webhook dùng kho-backend; chấm ASVS, viết luật OPA, mổ tệp lạ dùng kho-kiem-soat. Keywords: security review, IDOR, SSRF, XSS, secrets, CVE, KEV, EPSS, supply chain, prompt injection, incident response."
---

# Bảo mật hệ thống của mình

Lỗi nặng nhất thường là **dòng phải có mà không có**, không phải dòng trông nguy hiểm. Trước khi đọc mã của một đường vào, viết ra các lớp kiểm nó phải có, rồi đi tìm từng lớp.

Phạm vi: chỉ hệ thống của người dùng hoặc nơi có phép bằng văn bản. Chứng minh lỗi bằng test ở máy, tài khoản giả, dữ liệu giả; dừng ở tác động nhỏ nhất đủ kết luận.

## Chọn nhánh

| Tình huống | Làm |
|---|---|
| Khóa đã lộ, đăng nhập lạ, dữ liệu bị lấy | Đọc [khi bị lộ](references/bi-lo.md) **ngay**, bỏ qua Quy trình |
| Rà mã, rà PR, phân quyền, nhận URL từ ngoài | Quy trình, kèm [rà mã và phân quyền](references/ra-ma.md) |
| CVE trong thư viện, GitHub Actions, phát hành | [chuỗi cung ứng](references/chuoi-cung-ung.md) |
| Chatbot, RAG, agent, MCP, skill cài từ ngoài | [AI và agent](references/ai-va-agent.md) |
| Hỏi "nên làm gì trước" cho dự án mới | Bước 1, rồi khóa → phân quyền → vá thư viện → CI → nhật ký |

## Quy trình

1. **Vẽ đường ranh.** Mỗi đường vào một dòng: ai gọi, họ điều khiển được gì, lớp nào kiểm, sau đó chạm tài sản nào. Kể cả việc nền, webhook, xuất tệp, trang quản trị, tên miền xem trước, bản API cũ. Repo có tệp threat model thì đọc trước; mã nói khác tệp thì tin mã và báo tệp sai.
   Xong khi: đường vào nào cũng có tên lớp kiểm hoặc chữ "không có".
2. **So anh em.** Xếp các hàm làm cùng loại việc cạnh nhau, so: xác thực, quyền trên **đúng đối tượng**, kiểm đầu vào, giới hạn cỡ, giới hạn số lần. Hàm thiếu so với các hàm còn lại là ứng viên đầu tiên. Rà PR thì đọc **dòng bị xóa trước**: nó từng bảo đảm điều gì, giờ ai bảo đảm.
   Xong khi: có bảng hàm × lớp kiểm, ô trống đã đánh dấu.
3. **Lần cả đường.** Với mỗi ứng viên, ghi đủ năm ý kèm `tệp:dòng`: kẻ gây hại, thứ họ điều khiển, đường đi, lớp kiểm thiếu hoặc sai, tài sản bị ảnh hưởng. Đọc cả lớp cha, middleware, cấu hình khung.
   Xong khi: thiếu ý nào thì ghi rõ "chưa biết: …", không lấp bằng suy đoán.
4. **Tự bác bỏ.** Tìm lý do nó **không** phải lỗi: khung đã chặn, giá trị do người vận hành đặt, chỉ người vốn có quyền đó mới kích được. Còn đứng vững mới giữ.
   Xong khi: mỗi mục nằm ở một trong ba nhóm: xác nhận, cần xác minh (thiếu đúng một dữ kiện có tên), đã loại kèm dòng quyết định.
5. **Sửa ở điểm quyết định cuối cùng**, nhỏ nhất, theo dạng của khung đang dùng. Lời bình "người gọi phải kiểm quyền" không phải là sửa.
   Xong khi: có test đỏ trước, xanh sau, gồm ca **bị từ chối** và ca hợp lệ vẫn chạy.
6. **Tìm anh em của lỗi đã xác nhận** trong cả repo, rồi thêm một hàng rào máy (test, luật lint, luật quét) cho cả loại.
   Xong khi: ghi được đã tìm bằng mẫu nào, ra bao nhiêu chỗ.

## Bẫy

- Đăng nhập rồi không có nghĩa là có quyền trên bản ghi đó. Kiểm truy vấn có mang người dùng hoặc khách hàng không; đừng dừng ở `IsAuthenticated`. Kiểm cả **mã phụ** trong thân yêu cầu (`parent_id`, `attachment_id`).
- Tham số hóa không che được **tên**: cột sắp xếp, tên trường, toán tử, chiều `ASC/DESC` lấy từ yêu cầu phải so với danh sách cho phép.
- Kiểm URL rồi để thư viện phân giải tên lại lần nữa là còn hở. Kết nối tới đúng IP đã kiểm, kiểm **mọi** bản ghi A và AAAA. `is_private` của Python bỏ lọt `100.64.0.0/10`, `is_global` cho qua `fec0::/10`; IPv4 bọc trong IPv6 cũng hay lọt. Dùng `python3 scripts/kiem_dia_chi.py <địa chỉ hoặc URL>`.
- Khóa đã lên remote là đã lộ, kể cả repo riêng, kể cả đã `git rebase`. Thu hồi trước, dọn sau.
- Tắt access key không giết phiên tạm đã cấp từ nó. Thu hồi phiên là bước riêng, chặn ở **cả user có khóa lộ** lẫn vai trò.
- Công cụ quét khóa có thể in nguyên khóa ra log (TruffleHog, trường `Raw`), và trả mã 0 khi quét hỏng. Lọc đầu ra, bật cờ báo lỗi.
- Biến môi trường cứu được `run:` khỏi chèn lệnh shell, nhưng không cứu được bước gọi AI: agent vẫn đọc nội dung đó.
- "Không thấy trong nhật ký" chỉ có nghĩa khi đã xác nhận nhật ký bật, không lấy mẫu, đủ khoảng thời gian.
- Cấu hình thiếu mà mã chọn phía không an toàn (`REQUIRE_AUTH` mặc định `false`, `ORIGINS || '*'`, khóa ký dự phòng) là lỗi, kể cả production hiện đặt đúng.
- `catch` quanh lời gọi kiểm quyền mà trả về "cho qua" sẽ mở toang đúng lúc dịch vụ quyền chết.
- Máy quét ra 0 lỗi không nói gì về phân quyền và nghiệp vụ. Ghi rõ phần chưa kiểm.
- Đánh giá mức nặng quá tay làm người nhận bỏ qua báo cáo. Không nêu được thiệt hại cụ thể thì hạ mức.

## Kiểm trước khi báo xong

- [ ] Mỗi lỗi xác nhận có đủ năm ý ở bước 3, có `tệp:dòng`, có test tái hiện.
- [ ] Phân quyền đã thử bằng **hai tài khoản cùng vai trò** ở hai khách hàng khác nhau, trên cả liệt kê, chi tiết, sửa, xóa, xuất tệp, tìm kiếm.
- [ ] Không giá trị khóa nào in ra trong báo cáo, log, hội thoại; chỉ ghi vị trí và 4 ký tự cuối.
- [ ] Phần "cần xác minh" nêu đúng dữ kiện thiếu và ai trả lời được.
- [ ] Phần "chưa rà" có mặt, kể cả khi trống.
- [ ] Không gửi yêu cầu thử nào vào hệ thống đang chạy thật.

## Cần người quyết

Thu hồi khóa production khi chưa biết ai đang dùng; tắt dịch vụ; chấp nhận rủi ro hoặc hoãn vá; thông báo cơ quan quản lý, khách hàng, công bố; viết lại lịch sử git của repo nhiều người dùng; gửi mã hoặc danh sách gói riêng tư cho dịch vụ ngoài.

## Giao lại

Bảng `mã lỗi · mức · tệp:dòng · ai làm được gì · cách sửa · test`, xếp theo mức; danh sách cần xác minh; danh sách đã loại kèm lý do; phần chưa rà; hàng rào mới thêm. Không tìm thấy gì thì nói thẳng là không tìm thấy, đừng thêm mục cho dày.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
