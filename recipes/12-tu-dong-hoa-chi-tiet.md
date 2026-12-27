# 12 · Tự động hóa theo từng loại việc

Hạng mục `workflow-automation` cùng `durable-execution`, `low-code`, `scheduling` tách thành 13 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung và câu giao việc nằm ở [trang nhóm 12](12-tu-dong-hoa.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Công cụ là thứ nên thử trước; kho chưa cài chạy chúng.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Chọn | [1 Có nên tự động không](#1-chọn-việc-và-chọn-công-cụ) |
| Nền | [2 Việc theo lịch](#2-việc-theo-lịch) · [3 Nối dịch vụ bằng low-code](#3-nối-dịch-vụ-bằng-low-code) · [4 Đồng bộ hai hệ thống](#4-đồng-bộ-hai-hệ-thống) · [5 Quy trình dài ngày](#5-quy-trình-dài-ngày) |
| Có người | [6 Duyệt nhiều cấp](#6-quy-trình-duyệt-nhiều-cấp) · [7 Email, thông báo](#7-email-và-thông-báo) · [8 Chăm khách](#8-tin-nhắn-khách-hàng) |
| Giấy tờ, nội dung | [9 Hóa đơn, biểu mẫu](#9-xử-lý-hóa-đơn-và-biểu-mẫu) · [10 Đăng nội dung](#10-lên-lịch-và-đăng-nội-dung) · [11 Theo dõi thay đổi](#11-theo-dõi-thay-đổi-và-tổng-hợp-tin) |
| Khác | [12 Điều khiển ứng dụng cũ](#12-điều-khiển-ứng-dụng-không-có-api) · [13 App nội bộ](#13-app-nội-bộ-dựng-nhanh) |

**Thứ tự:** luôn 1 trước. Ba luật chung cho mọi mục: chạy lại không làm trùng, im lặng là lỗi, việc không lùi được phải có người duyệt.

## Chọn

### 1. Chọn việc và chọn công cụ

1. **Chuẩn bị:** ghi 2 tuần: việc gì, bao nhiêu lần, bao lâu, sai thì sao.
2. **Bắt đầu từ:** xóa bước thừa. Việc còn lại lặp nhiều, luật rõ, sai sửa được thì làm trước.
3. **Làm:** chọn nấc thấp nhất đủ dùng: tính năng có sẵn → script theo lịch → low-code → hàng đợi trong ứng dụng → máy chạy bền. Tính công nuôi: khoảng vài giờ mỗi tháng cho mỗi quy trình.
4. **Đạt khi:** có số trước để so sau 4 tuần.
5. **Bàn giao:** một trang: việc, chủ, công cụ, cách làm tay khi hỏng.
6. **Theo dõi:** giờ tiết kiệm trừ giờ sửa.

**Hay hỏng:** tự động hóa việc mỗi năm hai lần; giữ nguyên quy trình rối rồi cho máy chạy nhanh hơn.

## Nền

### 2. Việc theo lịch

1. **Chuẩn bị:** múi giờ, chạy bao lâu, chạy trùng thì sao, lỡ một lần thì bù không.
2. **Bắt đầu từ:** cron hoặc bộ lịch của hệ điều hành; nhiều việc phụ thuộc nhau: [dagucloud/dagu](../21-autonomous-workflows/README.md#n2-dagu) hoặc [kestra-io/kestra](../21-autonomous-workflows/README.md#ch-kestra).
3. **Làm:** khóa để không chạy chồng → trần thời gian → tham số là **khoảng ngày**, không phải "hôm nay" → báo tín hiệu tới [healthchecks/healthchecks](../33-reliability-observability-operations/README.md#n2-healthchecks): [quá hạn cộng thời gian ân hạn mà chưa có tín hiệu thì báo động](https://healthchecks.io/docs/), gửi cả tín hiệu bắt đầu để bắt việc treo.
4. **Đạt khi:** tắt lịch thì có người biết; chạy lại hôm qua ra đúng kết quả hôm qua.
5. **Bàn giao:** bảng lịch, chủ, lệnh chạy tay.
6. **Theo dõi:** thời gian chạy tăng dần, số dòng xử lý.

**Hay hỏng:** thành công với 0 dòng; tất cả đặt lúc 0 giờ; đường dẫn chỉ tín hiệu bị lộ công khai.

### 3. Nối dịch vụ bằng low-code

1. **Chuẩn bị:** tài khoản **dịch vụ**, không phải tài khoản cá nhân; giới hạn gọi của từng API.
2. **Bắt đầu từ:** [n8n-io/n8n](../05-low-code-llm-platforms/README.md#ch-n8n) (xem điều kiện giấy phép nếu bán lại), [activepieces/activepieces](../21-autonomous-workflows/README.md#ch-activepieces) hoặc [windmill-labs/windmill](../21-autonomous-workflows/README.md#ch-windmill) khi nhóm viết mã. Cho agent dựng: [czlonkowski/n8n-skills](../05-low-code-llm-platforms/README.md#xlsx-2026-11-23-n8n-skills-czlonkowski).
3. **Làm:** mỗi luồng một việc, dưới 20 nút → lọc đầu vào → khóa chống trùng → [luồng xử lý lỗi riêng](https://docs.n8n.io/flow-logic/error-handling/), chủ động dừng và báo lỗi khi dữ liệu sai → xuất ra git → môi trường thử tách riêng.
4. **Đạt khi:** gửi cùng sự kiện hai lần chỉ có một kết quả; API ngoài chết 10 phút thì không mất việc nào.
5. **Bàn giao:** sơ đồ, khóa nằm đâu, cách chạy lại một mục.
6. **Theo dõi:** lần chạy lỗi, việc chờ, hạn token.

**Hay hỏng:** luồng 80 nút; webhook công khai không kiểm chữ ký; bản cộng đồng của người khác chứa nút chạy mã.

### 4. Đồng bộ hai hệ thống

1. **Chuẩn bị:** với **từng trường**, bên nào là nguồn thật; khóa nối; xóa thì sao.
2. **Bắt đầu từ:** một chiều. Hai chiều chỉ khi không tránh được.
3. **Làm:** bảng ánh xạ mã hai bên → chỉ ghi khi giá trị khác, để không vòng lặp → mốc sửa cuối của nguồn → hàng chờ cho bản ghi lỗi → đối soát tổng hằng ngày. Quản kết nối tới nhiều API: [NangoHQ/nango](../34-backend-data-identity-integration/README.md#n2-nango) (giấy phép ELv2).
4. **Đạt khi:** hai bên khớp sau 1 tuần chạy bóng; tắt một bên 1 giờ rồi bật lại vẫn khớp.
5. **Bàn giao:** bảng nguồn thật, bảng ánh xạ, cách nạp lại.
6. **Theo dõi:** số lệch, tuổi mục trong hàng chờ.

**Hay hỏng:** nối bằng tên khách hàng; hai bên ghi đè nhau vô tận; trường bắt buộc mới ở một bên làm dừng cả luồng.

### 5. Quy trình dài ngày

1. **Chuẩn bị:** các bước, chờ gì, hoàn tác từng bước thế nào.
2. **Bắt đầu từ:** bảng trạng thái cộng hàng đợi trong PostgreSQL ([timgit/pg-boss](../21-autonomous-workflows/README.md#n2-timgit-pg-boss), [graphile/worker](../21-autonomous-workflows/README.md#n2-graphile-worker)). Nhiều bước, chờ nhiều ngày: [temporalio/temporal](../21-autonomous-workflows/README.md#ch-temporal), [dbos-inc/dbos-transact-py](../21-autonomous-workflows/README.md#ch-dbos) hoặc [restatedev/restate](../21-autonomous-workflows/README.md#ch-restate) (BUSL-1.1).
3. **Làm với Temporal:** mã luồng [phải cho cùng chuỗi lệnh với cùng đầu vào](https://docs.temporal.io/workflow-definition), nên gọi mạng, LLM, CSDL nằm trong activity → [activity phải chạy lại được](https://docs.temporal.io/activity-definition), vì có thể chạy nhiều lần → đặt ít nhất một giới hạn thời gian → thêm, bớt, đảo bước thì phải đánh phiên bản.
4. **Đạt khi:** giết máy ở từng bước vẫn xong đúng; phát lại lịch sử cũ với mã mới không lỗi.
5. **Bàn giao:** sơ đồ trạng thái, bước bù, cách xử lý việc kẹt.
6. **Theo dõi:** việc quá hạn từng bước, phiên bản cũ còn chạy.

**Hay hỏng:** dùng giờ máy hoặc số ngẫu nhiên trong mã luồng; tự viết vòng thử lại trong activity; dựng Temporal cho 3 bước.

## Có người

### 6. Quy trình duyệt nhiều cấp

1. **Chuẩn bị:** bảng ai duyệt gì, hạn mức, người thay khi vắng; quy trình trên giấy đang chạy thật.
2. **Bắt đầu từ:** tính năng duyệt của phần mềm đang có. Cần sơ đồ BPMN chuẩn: [flowable/flowable-engine](../21-autonomous-workflows/README.md#nt-flowable-engine) hoặc [camunda/camunda](../21-autonomous-workflows/README.md#n2-camunda-8-monorepo) (đọc giấy phép bản mới). Bảng quyết định: [gorules/zen](../21-autonomous-workflows/README.md#nt-gorules-zen).
3. **Làm:** trạng thái rõ → mỗi bước có hạn, nhắc, chuyển cấp → người gửi không tự duyệt → sửa sau khi duyệt thì duyệt lại → nhật ký không sửa được.
4. **Đạt khi:** chạy thử 10 hồ sơ, gồm trả lại, vắng mặt, quá hạn, hủy; hỏi "đang ở đâu" trả lời được ngay.
5. **Bàn giao:** ma trận duyệt, sơ đồ, hướng dẫn một trang.
6. **Theo dõi:** thời gian từng bước, bước nào luôn duyệt 100% thì xem có cần không.

**Hay hỏng:** số hóa 7 chữ ký mà không hỏi vì sao cần 7; duyệt qua tin nhắn nên mất dấu; người nghỉ việc còn là người duyệt.

### 7. Email và thông báo

1. **Chuẩn bị:** tên miền gửi có SPF, DKIM, DMARC; danh sách có đồng ý; loại giao dịch tách khỏi quảng cáo.
2. **Bắt đầu từ:** [knadh/listmonk](../21-autonomous-workflows/README.md#anhkysuai-knadh-listmonk) cho bản tin, [novuhq/novu](../21-autonomous-workflows/README.md#anhkysuai-novuhq-novu) cho thông báo nhiều kênh, [binwiederhier/ntfy](../21-autonomous-workflows/README.md#anhkysuai-binwiederhier-ntfy) cho cảnh báo nội bộ.
3. **Làm:** mẫu có bản chữ thường → khóa chống gửi trùng → hủy đăng ký một chạm → gửi thử cho mình → gửi lô nhỏ trước → xử lý thư trả lại.
4. **Đạt khi:** kiểm ở ba hộp thư phổ biến không vào thư rác; chạy lại lô không ai nhận hai lần.
5. **Bàn giao:** mẫu, danh sách loại trừ, lịch.
6. **Theo dõi:** thư trả lại, bị báo rác, hủy đăng ký.

**Hay hỏng:** `Xin chào {ten}`; gửi nhầm cả danh sách từ môi trường thử; mua danh sách email.

**Cần người quyết:** mỗi đợt gửi hàng loạt.

### 8. Tin nhắn khách hàng

1. **Chuẩn bị:** 200 hội thoại cũ, phân loại; câu nào AI **không** được trả lời.
2. **Bắt đầu từ:** hộp thư chung [chatwoot/chatwoot](../21-autonomous-workflows/README.md#anhkysuai-chatwoot-chatwoot); AI chỉ **gợi ý** cho nhân viên.
3. **Làm:** nối tài liệu thật và trạng thái đơn thật → gợi ý kèm nguồn → đo tỷ lệ nhân viên dùng nguyên → mở tự trả lời cho nhóm câu đã đạt → luôn có đường gặp người.
4. **Đạt khi:** nhóm câu mở tự động đúng ở mức đặt trước trên bộ kiểm; không ca nào tự hứa hoàn tiền.
5. **Bàn giao:** danh sách câu được tự trả lời, luật chuyển người.
6. **Theo dõi:** khách hỏi lại, đánh giá xấu, câu mới.

**Hay hỏng:** bot vòng vo không cho gặp người; trả lời theo chính sách cũ; lộ đơn hàng người khác vì chỉ hỏi số điện thoại.

## Giấy tờ, nội dung

### 9. Xử lý hóa đơn và biểu mẫu

1. **Chuẩn bị:** 100 tệp thật đủ kiểu, đáp án; luật kiểm của kế toán.
2. **Bắt đầu từ:** nguồn có cấu trúc trước: hóa đơn điện tử XML thì đọc XML, không OCR ảnh. Còn lại theo [nhóm 07](07-rag-tai-lieu.md).
3. **Làm:** phân loại → rút trường → **mã kiểm**: tổng bằng các dòng, thuế đúng, mã số thuế hợp lệ, không trùng số → khớp thì tạo **nháp**, lệch thì người xem → lưu tệp gốc cạnh kết quả.
4. **Đạt khi:** trường tiền đúng ở mức đặt trước; mọi sai lệch rơi vào hàng người xem, không lọt thẳng.
5. **Bàn giao:** luật, hàng chờ, cách sửa.
6. **Theo dõi:** tỷ lệ qua thẳng, nhà cung cấp có mẫu mới.

**Hay hỏng:** để AI cộng tiền; hai lần tải lên tạo hai khoản phải trả; dấu phẩy và dấu chấm trong số.

**Cần người quyết:** hạch toán và thanh toán.

### 10. Lên lịch và đăng nội dung

1. **Chuẩn bị:** lịch nội dung, quyền tài khoản, quy định nền tảng về đăng tự động.
2. **Bắt đầu từ:** [gitroomhq/postiz-app](../21-autonomous-workflows/README.md#anhkysuai-gitroomhq-postiz-app), đăng nhập bằng cách chính thức của nền tảng.
3. **Làm:** nháp → kiểm máy: độ dài, liên kết, ảnh đúng cỡ, có mô tả ảnh → **người duyệt** → đăng → kiểm bài đã lên thật → nút dừng tất cả khi có sự cố.
4. **Đạt khi:** không bài nào lên mà thiếu dấu duyệt; đăng lỗi thì biết ngay, không đăng lại thành hai.
5. **Bàn giao:** lịch, mẫu, người duyệt.
6. **Theo dõi:** kết quả theo dạng bài; token sắp hết hạn.

**Hay hỏng:** AI viết 30 bài giống nhau; bài vui đã hẹn giờ lên đúng ngày có tin buồn; dùng mật khẩu cá nhân thay cho cấp quyền.

### 11. Theo dõi thay đổi và tổng hợp tin

1. **Chuẩn bị:** theo dõi gì, thay đổi nào **đáng báo**, báo cho ai.
2. **Bắt đầu từ:** RSS hoặc API nếu có; trang web: [dgtlmoon/changedetection.io](../21-autonomous-workflows/README.md#anhkysuai-2026-11-23-changedetection-io); tin tức: [sansan0/TrendRadar](../36-self-hosting-homelab/README.md#chuyen-trendradar).
3. **Làm:** chọn vùng cần xem, bỏ phần động → lọc trùng → chấm mức quan trọng → gộp một bản mỗi ngày, chỉ việc khẩn mới báo ngay → mỗi ý có liên kết và ngày gốc.
4. **Đạt khi:** sau 2 tuần người nhận vẫn đọc; mở ngẫu nhiên 10 mục đều đúng nguồn.
5. **Bàn giao:** danh sách nguồn, luật lọc.
6. **Theo dõi:** nguồn chết (0 thay đổi quá lâu), tỷ lệ báo thừa.

**Hay hỏng:** báo 60 lần mỗi ngày; AI tóm sai ý bài gốc; trang đổi giao diện nên im lặng mãi.

## Khác

### 12. Điều khiển ứng dụng không có API

1. **Chuẩn bị:** hỏi nhà cung cấp về API, xuất tệp, truy cập CSDL chỉ đọc. Bấm màn hình là lựa chọn **cuối**.
2. **Bắt đầu từ:** web: [microsoft/playwright](../11-browser-computer-use-sandbox/README.md#playwright); Windows: [robocorp/rpaframework](../21-autonomous-workflows/README.md#nt-rpaframework) hoặc [open-rpa/openrpa](../21-autonomous-workflows/README.md#nt-openrpa).
3. **Làm:** máy và tài khoản riêng → tìm theo tên phần tử, không theo tọa độ → đọc lại màn sau khi nhập → chụp ảnh khi lỗi → dừng khi gặp cửa sổ lạ → ghi mục nào đã xong để chạy tiếp.
4. **Đạt khi:** 100 mục thật khớp với nhập tay; ngắt giữa chừng rồi chạy tiếp không trùng.
5. **Bàn giao:** kịch bản, cách làm tay, phiên bản ứng dụng.
6. **Theo dõi:** tỷ lệ hỏng sau mỗi lần ứng dụng cập nhật.

**Hay hỏng:** chạy trên máy có người đang dùng; bấm Lưu mà không kiểm đã lưu; điều khoản phần mềm cấm.

### 13. App nội bộ dựng nhanh

1. **Chuẩn bị:** bảng tính đang dùng, ai sửa cột nào; bao nhiêu người.
2. **Bắt đầu từ:** dạng bảng tính có quyền: [teableio/teable](../08-awesome-lists-learning/README.md#6c515-năng-suất-ghi-chú--việc-làm) hoặc [nocodb/nocodb](../08-awesome-lists-learning/README.md#6c515-năng-suất-ghi-chú--việc-làm) (chỉ cho dùng nội bộ, không bán lại); màn hình trên CSDL sẵn có: [appsmithorg/appsmith](../08-awesome-lists-learning/README.md#6c59-framework-backend), [ToolJet/ToolJet](../05-low-code-llm-platforms/README.md#ch-tooljet), [Budibase/budibase](../05-low-code-llm-platforms/README.md#ch-budibase); quy trình và dữ liệu: [nocobase/nocobase](../08-awesome-lists-learning/README.md#6c59-framework-backend).
3. **Làm:** làm sạch bảng tính thành bảng có khóa → CSDL của **mình**, công cụ chỉ là lớp trên → quyền theo vai trò → nhật ký sửa → nhập dữ liệu cũ, đối soát → khóa bảng tính cũ thành chỉ đọc.
4. **Đạt khi:** người dùng bỏ hẳn bảng tính sau 2 tuần; khôi phục được bản sao lưu.
5. **Bàn giao:** sơ đồ bảng, vai trò, cách xuất dữ liệu.
6. **Theo dõi:** ai còn dùng tệp cũ, truy vấn chậm, phần đã vượt sức công cụ.

**Hay hỏng:** 40 cột không ai biết nghĩa; quyền chỉ ẩn nút; nhét phần mềm lõi của công ty vào low-code.

## Nguồn và giới hạn

Temporal, n8n và Healthchecks đọc ngày 27/12/2026. Các mốc 20 nút, 2 tuần, 100 mục là đề xuất. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo. Luồng dữ liệu phân tích: [dữ liệu mục 9](08-data-chi-tiet.md#9-điều-phối-và-chạy-lại). Chi tiết công cụ: [mục 21](../21-autonomous-workflows/README.md), [mục 05](../05-low-code-llm-platforms/README.md).
