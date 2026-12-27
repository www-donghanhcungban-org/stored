# 12 · Quản lý dự án và hỗ trợ khách theo từng loại việc

Hạng mục `project-management` tách thành 9 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung: [trang nhóm 12](12-tu-dong-hoa.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Công cụ không sửa được việc thiếu người quyết hoặc quá nhiều việc cùng lúc. Kho chưa cài các phần mềm này.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Quản việc | [1 Chọn công cụ](#1-chọn-công-cụ-quản-lý) · [2 Bảng Kanban](#2-bảng-công-việc-và-giới-hạn-việc-dở) · [3 Chia việc](#3-chia-việc-và-tiêu-chí-xong) · [4 Việc trong repo](#4-việc-nằm-trong-repo-cho-người-và-agent) · [5 Tiến độ (Gantt)](#5-kế-hoạch-có-hạn-và-phụ-thuộc) · [6 Lộ trình](#6-mục-tiêu-và-lộ-trình) |
| Hỗ trợ | [7 Helpdesk, SLA](#7-hộp-thư-hỗ-trợ-và-cam-kết-phản-hồi) · [8 Tài sản, IT nội bộ](#8-tài-sản-và-yêu-cầu-nội-bộ) · [9 Chuyển công cụ](#9-chuyển-công-cụ) |

**Thứ tự:** [mục 2](#2-bảng-công-việc-và-giới-hạn-việc-dở) trước, chạy 3–4 tuần rồi mới tính công cụ lớn hơn.

## Quản việc

### 1. Chọn công cụ quản lý

1. **Chuẩn bị:** số người, có người ngoài không, 3 câu hỏi sếp hay hỏi mỗi tuần.
2. **Bắt đầu từ:** thứ cả nhóm đã mở hằng ngày: issue của GitHub, bảng tính. Cần riêng: gọn: [usekaneo/kaneo](../21-autonomous-workflows/README.md#anhkysuai-2026-11-23-usekaneo-kaneo) (MIT) hoặc [go-vikunja/vikunja](../21-autonomous-workflows/README.md#anhkysuai-2026-11-23-go-vikunja-vikunja) (AGPL); nhóm phần mềm: [makeplane/plane](../28-product-discovery-experimentation/README.md#anhkysuai-makeplane-plane) (AGPL); nhiều dự án, quy trình: [opf/openproject](../21-autonomous-workflows/README.md#anhkysuai-2026-11-23-opf-openproject) (GPL).
3. **Làm:** 2 ứng viên, một dự án thật, hai tuần → thử phân quyền bằng tài khoản khách → **xuất toàn bộ dữ liệu ra** → tính công nuôi.
4. **Đạt khi:** trả lời được 3 câu hỏi kia không cần họp; xuất ra mở được ở chỗ khác.
5. **Bàn giao:** luật dùng một trang.
6. **Theo dõi:** việc nằm ngoài công cụ.

**Hay hỏng:** chọn [hcengineering/platform](../21-autonomous-workflows/README.md#anhkysuai-2026-11-23-hcengineering-platform) mà không đọc rằng repo đã đóng băng; [kanboard/kanboard](../21-autonomous-workflows/README.md#anhkysuai-2026-11-23-kanboard-kanboard) ở chế độ bảo trì; [plankanban/planka](../21-autonomous-workflows/README.md#anhkysuai-2026-11-23-plankanban-planka) có giấy phép riêng, không cho bán dịch vụ lưu trữ; hai công cụ song song cả năm.

### 2. Bảng công việc và giới hạn việc dở

1. **Chuẩn bị:** vẽ các bước việc **đang** đi qua thật.
2. **Bắt đầu từ:** 4–5 cột trên thứ đang dùng.
3. **Làm:** định nghĩa "bắt đầu" và "xong" → [giới hạn số việc dở một cách tường minh](https://kanbanguides.org/english/) → kéo việc mới chỉ khi có chỗ → mỗi sáng nhìn việc **già nhất** trước → đo [bốn số: việc dở, số xong mỗi tuần, tuổi việc, thời gian từ bắt đầu tới xong](https://kanbanguides.org/english/).
4. **Đạt khi:** đưa ra được dự báo kiểu "85% việc xong trong 8 ngày" từ số thật của nhóm.
5. **Bàn giao:** bảng, luật từng cột.
6. **Theo dõi:** việc quá tuổi, cột nghẽn.

**Hay hỏng:** cột "đang làm" có 30 thẻ; thẻ không có người; đo số thẻ mỗi người để chấm điểm.

### 3. Chia việc và tiêu chí xong

1. **Chuẩn bị:** kết quả người dùng thấy được.
2. **Bắt đầu từ:** việc 1–3 ngày, có người, có tiêu chí xong kiểm được.
3. **Làm:** cắt theo lát dùng được, không cắt theo tầng kỹ thuật → việc chưa rõ thì tạo việc tìm hiểu có hạn giờ → ghi phụ thuộc → bỏ việc không ai cần.
4. **Đạt khi:** người khác đọc thẻ biết khi nào là xong mà không hỏi.
5. **Bàn giao:** thẻ, liên kết tới bản thiết kế, bằng chứng khi đóng.
6. **Theo dõi:** việc phình gấp đôi thì cắt lại.

**Hay hỏng:** "làm phần đăng nhập" kéo dài ba tuần; "xong 90%"; tiêu chí là "chạy tốt".

### 4. Việc nằm trong repo cho người và agent

1. **Chuẩn bị:** nhóm dùng git, có agent viết mã.
2. **Bắt đầu từ:** [MrLesk/Backlog.md](../21-autonomous-workflows/README.md#n2-backlog-md): mỗi việc là một tệp Markdown có trạng thái, phụ thuộc, tiêu chí chấp nhận đánh số.
3. **Làm:** một việc một nhánh → agent đọc việc, ghi kế hoạch, đánh dấu từng tiêu chí kèm bằng chứng → đóng việc trong cùng PR → người xem trên bảng.
4. **Đạt khi:** nhìn lịch sử git biết ai đổi trạng thái, vì sao.
5. **Bàn giao:** thư mục việc, luật đặt tên.
6. **Theo dõi:** việc mở quá lâu, tệp xung đột.

**Hay hỏng:** agent tự đóng việc không có bằng chứng; hai nguồn sự thật: tệp và công cụ web; đưa thông tin khách vào repo công khai.

### 5. Kế hoạch có hạn và phụ thuộc

1. **Chuẩn bị:** mốc thật không dời được, việc chờ bên ngoài, ngày nghỉ.
2. **Bắt đầu từ:** bảng mốc trước. Cần nhúng biểu đồ vào web: [frappe/gantt](../21-autonomous-workflows/README.md#anhkysuai-2026-11-23-frappe-gantt); có công cụ nối AI: [AhmadHassan-BTed/Jantt](../21-autonomous-workflows/README.md#anhkysuai-2026-11-23-ahmadhassan-bted-jantt).
3. **Làm:** liệt kê việc phụ thuộc → tìm chuỗi dài nhất → đệm ở **cuối** chuỗi, không rải vào từng việc → dự báo bằng khoảng → cập nhật mỗi tuần theo việc đã xong.
4. **Đạt khi:** biết việc nào trễ một ngày là cả dự án trễ một ngày.
5. **Bàn giao:** bản kế hoạch, giả định, ngày chốt.
6. **Theo dõi:** đệm còn lại so với việc còn lại.

**Hay hỏng:** vẽ 300 dòng rồi không cập nhật; thư viện vẽ không tự tính lịch; ngày hoàn thành định trước rồi chia ngược.

**Cần người quyết:** đổi mốc đã hứa với khách.

### 6. Mục tiêu và lộ trình

1. **Chuẩn bị:** mục tiêu năm, 3 vấn đề lớn nhất của khách.
2. **Bắt đầu từ:** ba cột: bây giờ, kế tiếp, để sau; không ghi ngày cho cột xa. Gắn mục tiêu với việc: [Leantime/leantime](../21-autonomous-workflows/README.md#anhkysuai-2026-11-23-leantime-leantime) (AGPL, plugin có giấy phép riêng).
3. **Làm:** mỗi mục là vấn đề kèm số đo thành công → nói rõ điều **không** làm → xem lại mỗi tháng → chuyển kết quả ngược về mục tiêu.
4. **Đạt khi:** người mới đọc biết vì sao mục 1 đứng trên mục 2.
5. **Bàn giao:** lộ trình công khai trong nhóm, nhật ký quyết định.
6. **Theo dõi:** mục nằm ở "để sau" quá nửa năm thì xóa.

**Hay hỏng:** lộ trình là danh sách tính năng người bán đã hứa; mục tiêu nào cũng ưu tiên 1.

**Cần người quyết:** thứ tự ưu tiên giữa các nhóm.

## Hỗ trợ

### 7. Hộp thư hỗ trợ và cam kết phản hồi

1. **Chuẩn bị:** kênh khách đang dùng, giờ làm việc, 5 loại yêu cầu nhiều nhất.
2. **Bắt đầu từ:** hộp thư chung có người trực. Nhiều kênh: [zammad/zammad](../34-backend-data-identity-integration/README.md#nt-zammad) (AGPL); gọn, có SLA theo giờ làm việc: [frappe/helpdesk](../34-backend-data-identity-integration/README.md#n2-frappe-helpdesk) (AGPL); chat: [chatwoot/chatwoot](../21-autonomous-workflows/README.md#anhkysuai-chatwoot-chatwoot).
3. **Làm:** phân loại theo ảnh hưởng → cam kết **phản hồi** khác cam kết **xử lý** → đồng hồ dừng khi chờ khách, có luật rõ → trả lời mẫu → câu lặp thành bài hướng dẫn.
4. **Đạt khi:** 95% yêu cầu có phản hồi đầu trong cam kết; không yêu cầu nào vô chủ quá một ngày.
5. **Bàn giao:** bảng cam kết, luật gán, câu mẫu.
6. **Theo dõi:** yêu cầu mở lại, nguyên nhân nhiều nhất chuyển cho sản phẩm.

**Hay hỏng:** tự động trả lời rồi tính là đã phản hồi; đóng phiếu khi khách chưa đồng ý; đo số phiếu mỗi người nên ai cũng chọn việc dễ.

**Cần người quyết:** đền bù, hoàn tiền.

### 8. Tài sản và yêu cầu nội bộ

1. **Chuẩn bị:** đếm máy, phần mềm, giấy phép đang có.
2. **Bắt đầu từ:** [glpi-project/glpi](../34-backend-data-identity-integration/README.md#nt-glpi) (GPL): yêu cầu, thay đổi, tài sản trong một chỗ.
3. **Làm:** dán mã → nhập tài sản kèm người giữ → nối yêu cầu với tài sản → quy trình vào và **nghỉ** việc → kiểm kê ngẫu nhiên 20 món.
4. **Đạt khi:** 20 món kiểm khớp sổ; người nghỉ việc trả đủ và mất quyền trong ngày.
5. **Bàn giao:** sổ, quy trình, mẫu biên bản.
6. **Theo dõi:** máy hết bảo hành, giấy phép không ai dùng.

**Hay hỏng:** sổ đúng ngày đầu rồi bỏ; mua máy không qua sổ; trang quản trị mở ra internet.

### 9. Chuyển công cụ

1. **Chuẩn bị:** lý do chuyển bằng số; dữ liệu nào cần, dữ liệu nào bỏ.
2. **Bắt đầu từ:** xuất thử từ công cụ cũ, xem mất gì: bình luận, tệp, lịch sử, người.
3. **Làm:** ánh xạ trạng thái → chuyển **một nhóm** → sửa → chốt ngày, khóa công cụ cũ chỉ đọc → chuyển hết → kiểm số lượng và 20 việc ngẫu nhiên.
4. **Đạt khi:** số việc mở hai bên bằng nhau; liên kết cũ vẫn tra được.
5. **Bàn giao:** bảng ánh xạ, bản xuất gốc, ngày tắt hẳn.
6. **Theo dõi:** người còn dùng công cụ cũ.

**Hay hỏng:** mang cả 4.000 thẻ chết sang; mất tên người vì email khác; chuyển vào tuần phát hành.

**Cần người quyết:** ngày cắt chuyển.

## Nguồn và giới hạn

Kanban Guide (5/2025) đọc ngày 27/12/2026; câu "85% trong 8 ngày" là ví dụ của tài liệu đó. Mốc 95%, 1–3 ngày, 20 món là đề xuất. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo.

Duyệt nhiều cấp, email, chăm khách tự động: [tự động hóa](12-tu-dong-hoa-chi-tiet.md). Chi tiết: [mục 21](../21-autonomous-workflows/README.md).
