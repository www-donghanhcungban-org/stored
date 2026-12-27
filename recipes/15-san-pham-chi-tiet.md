# 15 · Tìm nhu cầu, đo và thử nghiệm sản phẩm theo từng loại việc

Ba hạng mục `product-research`, `product-analytics`, `feature-management` tách thành 15 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung: [trang nhóm 15](15-san-pham-tang-truong.md) và [trang nhóm 11](11-phat-hanh-van-hanh.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Kho chưa cài chạy các công cụ này. Số liệu của AI giả lập người dùng không được tính là bằng chứng nhu cầu.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Hiểu người dùng | [1 Chọn giả định](#1-chọn-giả-định-để-kiểm) · [2 Phỏng vấn](#2-phỏng-vấn-người-dùng) · [3 Khảo sát](#3-khảo-sát) · [4 Thị trường](#4-nghiên-cứu-thị-trường-và-đối-thủ) · [5 Thử khả dụng](#5-thử-khả-dụng) · [6 Người giả lập](#6-người-dùng-do-ai-giả-lập) |
| Đo | [7 Chỉ số, sự kiện](#7-chọn-chỉ-số-và-đặt-sự-kiện) · [8 Truy cập web](#8-đếm-truy-cập-website) · [9 Phễu, giữ chân](#9-phễu-giữ-chân-và-đường-đi) · [10 Xem lại phiên](#10-xem-lại-phiên-dùng) · [11 Nguồn khách](#11-liên-kết-ngắn-và-nguồn-khách) |
| Thử và mở dần | [12 Cờ tính năng](#12-cờ-tính-năng) · [13 Dọn cờ](#13-dọn-cờ-cũ) · [14 A/B](#14-thử-nghiệm-ab) · [15 Hiện diện AI](#15-hiện-diện-trong-câu-trả-lời-ai) |

**Thứ tự:** chưa có người dùng: [mục 1](#1-chọn-giả-định-để-kiểm) → [mục 2](#2-phỏng-vấn-người-dùng) → [mục 5](#5-thử-khả-dụng). Đã có người dùng: [mục 7](#7-chọn-chỉ-số-và-đặt-sự-kiện) → [mục 9](#9-phễu-giữ-chân-và-đường-đi) → [mục 12](#12-cờ-tính-năng). Đủ lượng truy cập mới tới [mục 14](#14-thử-nghiệm-ab). Mỗi việc phải gắn với **một quyết định** sắp phải ra.

## Hiểu người dùng

### 1. Chọn giả định để kiểm

1. **Chuẩn bị:** ý tưởng, ai trả tiền, điều gì sai thì cả ý tưởng vô nghĩa.
2. **Bắt đầu từ:** viết 5 giả định, xếp theo mức nguy hiểm nhân mức chưa chắc.
3. **Làm:** lấy giả định đầu → chọn cách kiểm rẻ nhất trong 1 tuần → ghi **trước** kết quả nào thì bỏ → làm → quyết định.
4. **Đạt khi:** có ngưỡng bỏ viết trước ngày chạy; kết thúc bằng một quyết định, không phải "cần nghiên cứu thêm".
5. **Bàn giao:** một trang: giả định, cách kiểm, kết quả, quyết định.
6. **Theo dõi:** giả định kế tiếp.

**Hay hỏng:** kiểm điều dễ thay vì điều nguy hiểm; dời ngưỡng sau khi thấy số; hỏi bạn bè.

### 2. Phỏng vấn người dùng

1. **Chuẩn bị:** tiêu chí người cần gặp, 5–8 người, đồng ý ghi âm.
2. **Bắt đầu từ:** 6–8 câu mở. Soạn kế hoạch và tổng hợp: [cookiy-ai/user-research-skill](../06-ui-ux-design/README.md#ux-cookiy-user-research-skill) (bỏ qua phần mời dùng dịch vụ trả tiền).
3. **Làm:** hỏi việc đã xảy ra: ["kể tôi nghe lần gần nhất bạn…", hỏi sự kiện cụ thể thay vì quy trình chung](https://www.nngroup.com/articles/user-interviews/) → im lặng chờ → hỏi họ đã xoay xở thế nào, tốn bao nhiêu → ghi nguyên văn → gom theo việc cần làm.
4. **Đạt khi:** mỗi kết luận có ít nhất hai người và câu nói gốc; có ghi điều trái với mong đợi.
5. **Bàn giao:** bản ghi đã ẩn danh, bảng kết luận kèm trích lời.
6. **Theo dõi:** điều nào hành vi thật sau này bác bỏ.

**Hay hỏng:** câu hỏi gợi ý đáp án; giới thiệu giải pháp ngay phút thứ ba; coi "nghe hay đấy" là nhu cầu.

**Cần người quyết:** thưởng cho người tham gia, cách giữ bản ghi âm.

### 3. Khảo sát

1. **Chuẩn bị:** quyết định cần ra; đã phỏng vấn để biết các đáp án có thật.
2. **Bắt đầu từ:** [formbricks/formbricks](../28-product-discovery-experimentation/README.md#formbricks) (AGPL, có phần thương mại), hỏi ngay trong sản phẩm lúc việc vừa xảy ra.
3. **Làm:** dưới 7 câu → mỗi câu một ý → có "không biết", "khác" → thử với 5 người đọc to → gửi mẫu nhỏ → gửi hết → tách trả lời dở khỏi trả lời đủ.
4. **Đạt khi:** báo số gửi, số trả lời, ai **không** trả lời; kết luận không vượt quá nhóm đã hỏi.
5. **Bàn giao:** bảng câu hỏi, dữ liệu, cách lọc.
6. **Theo dõi:** lặp cùng câu chữ thì mới so được theo thời gian.

**Hay hỏng:** "bạn sẽ trả bao nhiêu"; chỉ người yêu thích mới trả lời; vẽ biểu đồ phần trăm cho 9 người.

### 4. Nghiên cứu thị trường và đối thủ

1. **Chuẩn bị:** 5 câu hỏi cụ thể; 3–5 lựa chọn khách đang dùng, kể cả bảng tính và "không làm gì".
2. **Bắt đầu từ:** tự dùng thử sản phẩm đối thủ. Tìm bàn luận gần đây: [mvanhorn/last30days-skill](../08-awesome-lists-learning/README.md#6c-kho-repo-của-phan-đông-giang-phandonggiangcomkho-repo-694-repo-32-nhóm-và-24-repo-aiagent-đọc-mã-bảng-người-dùng-dán-kiểm-18112026); báo cáo nhiều nguồn: [assafelovic/gpt-researcher](../08-awesome-lists-learning/README.md#6c4-nhóm-ai-agent--mcp-so-sánh-chọn-16-repo-đọc-mã-18112026).
3. **Làm:** đọc đánh giá 2 và 3 sao, nơi lời chê cụ thể nhất → ghi giá thật kèm ngày → số thị trường phải mở được nguồn gốc → tính từ dưới lên: bao nhiêu khách × giá.
4. **Đạt khi:** mọi con số có liên kết và ngày; nêu được vì sao khách **không** đổi sang mình.
5. **Bàn giao:** bảng so sánh theo việc cần làm, không theo tính năng.
6. **Theo dõi:** giá và tính năng đối thủ mỗi quý.

**Hay hỏng:** "thị trường 10 tỷ đô, chỉ cần 1%"; bảng so sánh mình được tick hết; số của AI không có nguồn.

### 5. Thử khả dụng

1. **Chuẩn bị:** 3–5 việc thật, viết theo mục tiêu, không nhắc tên nút; bản chạy được hoặc nguyên mẫu.
2. **Bắt đầu từ:** [5 người cho mỗi nhóm](https://www.nngroup.com/articles/how-many-test-users/), nghiên cứu định tính.
3. **Làm:** nói rõ đang thử sản phẩm, không thử họ → im, không chỉ → ghi chỗ dừng, chỗ quay lại → sửa lỗi nặng → thử lại với người mới.
4. **Đạt khi:** việc chính làm xong không cần trợ giúp; lỗi đã sửa không gặp lại ở vòng sau.
5. **Bàn giao:** đoạn phim ngắn các chỗ kẹt, danh sách lỗi xếp theo mức nặng.
6. **Theo dõi:** chỗ kẹt có hiện trong số liệu thật không.

**Hay hỏng:** người thử là đồng nghiệp; giúp ngay khi họ lúng túng; hỏi "bạn thấy đẹp không".

### 6. Người dùng do AI giả lập

1. **Chuẩn bị:** câu hỏi hẹp; dữ liệu người thật để đối chiếu.
2. **Bắt đầu từ:** [microsoft/TinyTroupe](../06-ui-ux-design/README.md#ux-tinytroupe), có công cụ so với dữ liệu thật; tác giả ghi rõ **chưa chứng minh** khớp hành vi người thật.
3. **Làm:** dùng để dò câu hỏi khó hiểu, luồng gãy, ca bỏ sót trước khi gặp người → so một phần với người thật → ghi nhãn "giả lập" ở mọi kết quả.
4. **Đạt khi:** tìm được lỗi mà người thật sau đó xác nhận; không kết luận nhu cầu hay giá từ đây.
5. **Bàn giao:** cấu hình, kết quả, phần đã đối chiếu.
6. **Theo dõi:** tỷ lệ phát hiện được người thật xác nhận.

**Hay hỏng:** AI lịch sự nên khen mọi thứ; đưa "1.000 người dùng giả lập thích" vào hồ sơ gọi vốn; [neuhai/UXAgent](../06-ui-ux-design/README.md#ux-uxagent) không có giấy phép rõ mà vẫn lấy mã.

## Đo

### 7. Chọn chỉ số và đặt sự kiện

1. **Chuẩn bị:** quyết định nào sẽ dùng số này; đồng ý của người dùng.
2. **Bắt đầu từ:** một chỉ số chính gắn với giá trị họ nhận được, 2–3 chỉ số chặn hại, dưới 15 sự kiện.
3. **Làm:** từ điển: tên, lúc nào bắn, thuộc tính, chủ → [chữ thường, gạch dưới, khuôn nhóm:đối tượng_hành động](https://posthog.com/docs/product-analytics/best-practices) → việc quan trọng [ghi từ máy chủ, vì tin hơn trình duyệt](https://posthog.com/docs/product-analytics/best-practices) → kiểm: thiếu, trùng, lẫn dữ liệu riêng.
4. **Đạt khi:** số đơn trong công cụ khớp CSDL trong mức lệch đã đặt; bấm hai lần không thành hai đơn.
5. **Bàn giao:** từ điển trong git, sửa sự kiện thì sửa cùng PR.
6. **Theo dõi:** sự kiện về 0, sự kiện không ai xem 90 ngày thì bỏ.

**Hay hỏng:** 200 sự kiện tên `click_1`; đổi nghĩa mà giữ tên; đưa email vào thuộc tính.

**Cần người quyết:** thu dữ liệu nào, giữ bao lâu.

### 8. Đếm truy cập website

1. **Chuẩn bị:** 3 câu hỏi về trang; quy định cookie áp dụng.
2. **Bắt đầu từ:** [umami-software/umami](../28-product-discovery-experimentation/README.md#anhkysuai-2026-11-23-umami) (MIT) hoặc [plausible/analytics](../28-product-discovery-experimentation/README.md#anhkysuai-2026-11-23-plausible-analytics) (AGPL); đủ cho đa số trang nội dung.
3. **Làm:** gắn → loại lượt của mình và máy quét → mục tiêu: đăng ký, liên hệ → nhãn chiến dịch thống nhất → so với nhật ký máy chủ một ngày.
4. **Đạt khi:** hiểu và giải thích được độ lệch so với nhật ký; bảng một trang ai cũng đọc được.
5. **Bàn giao:** quyền xem, quy ước nhãn, cách sao lưu.
6. **Theo dõi:** nguồn truy cập đổi đột ngột, trang rơi.

**Hay hỏng:** tin câu "không cần xin phép" của nhà cung cấp mà không hỏi luật; bot chiếm nửa lượt xem; báo cáo lượt xem thay cho kết quả.

### 9. Phễu, giữ chân và đường đi

1. **Chuẩn bị:** định nghĩa "dùng thật" là hành vi, không phải đăng nhập.
2. **Bắt đầu từ:** [PostHog/posthog](../28-product-discovery-experimentation/README.md#posthog) (phần `ee` giấy phép riêng) hoặc [openpanel-dev/openpanel](../28-product-discovery-experimentation/README.md#n2-openpanel) (AGPL); phân tích nhật ký bằng Python: [retentioneering/retentioneering-tools](../06-ui-ux-design/README.md#ux-retentioneering).
3. **Làm:** phễu có cửa sổ thời gian → giữ chân theo nhóm tuần đăng ký → tách theo nguồn, thiết bị → chỗ rơi lớn nhất → xem phiên và gọi 5 người ở đúng chỗ đó.
4. **Đạt khi:** biết rơi ở đâu **và** vì sao; mẫu số ghi rõ.
5. **Bàn giao:** định nghĩa, truy vấn, hành động đề xuất.
6. **Theo dõi:** đường giữ chân của các nhóm mới có cao hơn nhóm cũ không.

**Hay hỏng:** tỷ lệ chuyển đổi 120% vì đếm sự kiện thay vì đếm người; trung bình che nhóm đang chết; nhóm tuần này chưa đủ ngày đã so.

### 10. Xem lại phiên dùng

1. **Chuẩn bị:** thông báo cho người dùng; danh sách màn không được ghi: thanh toán, sức khỏe, trẻ em.
2. **Bắt đầu từ:** [PostHog/posthog](../28-product-discovery-experimentation/README.md#posthog), [openreplay/openreplay](../28-product-discovery-experimentation/README.md#openreplay), hoặc tự làm với [rrweb-io/rrweb](../06-ui-ux-design/README.md#ux-rrweb).
3. **Làm:** che trước, ghi sau: PostHog trên web [che ô nhập theo mặc định nhưng **không** che chữ thường](https://posthog.com/docs/session-replay/privacy) → ghi mẫu nhỏ → dùng dữ liệu giả kiểm từng loại ô → giới hạn người xem, hạn xóa → mỗi tuần xem 10 phiên ở chỗ rơi.
4. **Đạt khi:** tìm chuỗi giả đã nhập trong dữ liệu ghi không ra; người xem có nhật ký.
5. **Bàn giao:** danh sách che, hạn giữ, ai được xem.
6. **Theo dõi:** màn mới có được che chưa.

**Hay hỏng:** tên và số dư hiện trong chữ thường của trang; token nằm trong đường dẫn; xem 100 phiên cho vui.

**Cần người quyết:** có bật tính năng này hay không, cùng người phụ trách dữ liệu cá nhân.

### 11. Liên kết ngắn và nguồn khách

1. **Chuẩn bị:** các kênh, chi phí từng kênh, thời gian từ xem tới mua.
2. **Bắt đầu từ:** nhãn chiến dịch trong liên kết và câu hỏi "bạn biết chúng tôi từ đâu". Cần liên kết riêng và ghi chuyển đổi: [dubinc/dub.link](../28-product-discovery-experimentation/README.md#anhkysuai-dubinc-dub.link) (AGPL, có phần riêng).
3. **Làm:** quy ước nhãn → lưu nguồn đầu và nguồn cuối → ghi chuyển đổi ở máy chủ → chống lạm dụng chuyển hướng → so tổng với doanh thu thật.
4. **Đạt khi:** tổng theo kênh bằng tổng đơn, phần không rõ ghi là không rõ.
5. **Bàn giao:** quy ước, bảng kênh.
6. **Theo dõi:** kênh báo tốt mà tắt đi doanh thu không giảm.

**Hay hỏng:** mỗi người đặt nhãn một kiểu; cộng số của từng nền tảng quảng cáo ra 180%; liên kết ngắn thành cửa cho lừa đảo.

## Thử và mở dần

### 12. Cờ tính năng

1. **Chuẩn bị:** loại cờ: phát hành, thử nghiệm, ngắt khẩn, quyền theo gói; hành vi khi máy chủ cờ chết.
2. **Bắt đầu từ:** một biến cấu hình nếu chỉ có vài cờ. Nhiều hơn: [thomaspoignant/go-feature-flag](../28-product-discovery-experimentation/README.md#nt-go-feature-flag) (tệp, MIT), [open-feature/flagd](../28-product-discovery-experimentation/README.md#flagd), hoặc [Unleash/unleash](../28-product-discovery-experimentation/README.md#unleash) (AGPL, có giao diện). Gọi qua chuẩn [open-feature/spec](../28-product-discovery-experimentation/README.md#nt-openfeature-spec) để đổi nhà cung cấp được.
3. **Làm:** mặc định an toàn trong mã: theo chuẩn OpenFeature, [đánh giá cờ không được ném lỗi và luôn trả giá trị mặc định khi có sự cố](https://openfeature.dev/specification/sections/flag-evaluation) → chia theo mã người dùng cố định → mở nội bộ → 1% → 10% → tất cả → thử [cấu hình sẽ chạy thật và cấu hình lùi](https://martinfowler.com/articles/feature-toggles.html).
4. **Đạt khi:** tắt máy chủ cờ ứng dụng vẫn chạy đúng mặc định; ngắt khẩn có tác dụng trong thời gian đã đo.
5. **Bàn giao:** cờ có chủ, mục đích, ngày gỡ.
6. **Theo dõi:** chỉ số lỗi theo từng nhánh cờ.

**Hay hỏng:** dùng cờ thay cho phân quyền; người dùng nhảy qua lại giữa hai giao diện; cờ trong trình duyệt lộ tính năng chưa công bố.

**Cần người quyết:** mở cho toàn bộ khi có tác động tới tiền hoặc dữ liệu.

### 13. Dọn cờ cũ

1. **Chuẩn bị:** danh sách cờ, tuổi, lần đổi cuối, nhánh nào đang chạy 100%.
2. **Bắt đầu từ:** tìm trong mã các cờ đã bật hết quá 30 ngày.
3. **Làm:** coi cờ là [hàng tồn có chi phí giữ: đặt ngày hết hạn, thậm chí cho test đỏ khi quá hạn](https://martinfowler.com/articles/feature-toggles.html) → xóa nhánh chết trong mã → phát hành → rồi mới xóa ở máy chủ cờ.
4. **Đạt khi:** không còn cờ quá hạn không lý do; mã nhánh cũ biến mất.
5. **Bàn giao:** PR xóa cờ, danh sách cờ sống lâu có chủ đích.
6. **Theo dõi:** số cờ mỗi tháng.

**Hay hỏng:** xóa ở máy chủ trước nên ứng dụng rơi về mặc định cũ; dùng lại tên cờ cũ cho việc mới; 300 cờ không ai dám đụng.

### 14. Thử nghiệm A/B

1. **Chuẩn bị:** giả thuyết, một chỉ số chính, mức thay đổi nhỏ nhất đáng quan tâm, cỡ mẫu, ngày dừng, tất cả chốt **trước**.
2. **Bắt đầu từ:** [growthbook/growthbook](../28-product-discovery-experimentation/README.md#growthbook) (có phần thương mại). Muốn xem kết quả liên tục mà không tăng báo nhầm: phương pháp tuần tự như [gostevehoward/confseq](../28-product-discovery-experimentation/README.md#n2-confseq).
3. **Làm:** chạy A/A trước → ghi nhận lúc người dùng **thật sự thấy** biến thể → kiểm lệch tỷ lệ chia: [GrowthBook cảnh báo khi p dưới 0,001](https://docs.growthbook.io/app/experiment-results) → đủ mẫu mới đọc → nhìn khoảng tin cậy và chỉ số chặn hại.
4. **Đạt khi:** chia nhóm đúng tỷ lệ; kết luận viết theo kế hoạch cũ; kết quả "không khác" cũng được ghi.
5. **Bàn giao:** kế hoạch, số liệu, quyết định.
6. **Theo dõi:** lợi ích còn giữ sau khi mở hết không.

**Hay hỏng:** dừng ngay ngày đầu có ý nghĩa; thử với 200 lượt mỗi tuần; soi 20 nhóm nhỏ tới khi thấy một nhóm thắng.

### 15. Hiện diện trong câu trả lời AI

1. **Chuẩn bị:** 30 câu khách thật hay hỏi; trang nào của mình trả lời được.
2. **Bắt đầu từ:** trang trả lời rõ, có số liệu gốc và ngày ([mục 39](../39-web-seo-geo/README.md)). Đo: [elmohq/elmo](../28-product-discovery-experimentation/README.md#seo-elmo) (tắt gửi số liệu khi tự host); xem bot AI ghé: [yaojingang/GEOInflow](../28-product-discovery-experimentation/README.md#seo-geoinflow).
3. **Làm:** hỏi mỗi câu nhiều lần trên từng công cụ, vì câu trả lời đổi → ghi có được nhắc, được trích trang nào → sửa một nhóm trang → so với nhóm không sửa.
4. **Đạt khi:** khác biệt lớn hơn mức dao động tự nhiên; khách thật từ nguồn AI tăng.
5. **Bàn giao:** bộ câu, cách đo, ngày.
6. **Theo dõi:** mỗi tháng cùng bộ câu.

**Hay hỏng:** hỏi một lần rồi kết luận; chép mẹo từ [GEO-optim/GEO](../28-product-discovery-experimentation/README.md#seo-geo-paper) mà quên đó là thử nghiệm trên benchmark; bịa số liệu để được trích.

## Nguồn và giới hạn

NN/g, PostHog, GrowthBook, OpenFeature đọc ngày 27/12/2026. Bài của Martin Fowler đọc được khoảng hai phần ba; ý về hạn dùng cờ và thử cấu hình lấy từ phần tóm tắt của công cụ đọc. Các mốc 7 câu, 15 sự kiện, 30 ngày là đề xuất.

[makeplane/plane](../28-product-discovery-experimentation/README.md#anhkysuai-makeplane-plane) nằm trong hạng mục `product-research` nhưng là công cụ quản lý việc, xem [quản lý dự án](12-du-an-ho-tro-chi-tiet.md). Chi tiết: [mục 28](../28-product-discovery-experimentation/README.md), [mục 39](../39-web-seo-geo/README.md). SEO kỹ thuật: [frontend mục 15](01-frontend-chi-tiet.md#15-seo-kỹ-thuật-của-trang).
