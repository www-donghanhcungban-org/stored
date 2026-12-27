# 16 · Học tập theo từng mục tiêu

Hai hạng mục `learning` và `awesome-list` tách thành 11 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → giữ lại → theo dõi, kèm lỗi hay gặp. Bức tranh chung nằm ở [trang nhóm 16](16-tai-lieu-hoc-tap.md). Viết ngày 27/12/2026.

Mốc thời gian và số lượng ở đây là đề xuất, chưa đo. Kho đã đọc tài liệu của các khóa, chưa học thử trọn khóa nào. Nhiều khóa cho học miễn phí nhưng **cấm dùng lại thương mại**, nên đọc giấy phép trước khi lấy nội dung để dạy hoặc đăng.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Nền | [1 Ngôn ngữ đầu tiên](#1-ngôn-ngữ-lập-trình-đầu-tiên) · [2 Thêm một ngôn ngữ](#2-thêm-một-ngôn-ngữ-khi-đã-biết-lập-trình) · [3 Nền khoa học máy tính](#3-nền-khoa-học-máy-tính) |
| Theo nghề | [4 Web](#4-web) · [5 DevOps](#5-devops) · [6 Dữ liệu, học máy](#6-dữ-liệu-và-học-máy) · [7 LLM và agent](#7-llm-và-agent) · [8 Bảo mật](#8-bảo-mật-thực-hành) |
| Mục tiêu gần | [9 Phỏng vấn thuật toán](#9-phỏng-vấn-thuật-toán) · [10 Thiết kế hệ thống](#10-thiết-kế-hệ-thống) |
| Tìm tài nguyên | [11 Dùng và lập danh sách chọn lọc](#11-dùng-và-lập-danh-sách-chọn-lọc) |

**Luật chung cho mọi mục:** một khóa chính, một dự án của mình, và mỗi tuần tự làm lại một thứ từ trang trắng. Đang học thì để AI hỏi ngược và chấm, không để AI viết thay phần đang luyện.

## Nền

### 1. Ngôn ngữ lập trình đầu tiên

1. **Chuẩn bị:** một thứ muốn làm được sau 8 tuần; 5 buổi mỗi tuần, mỗi buổi 45 phút.
2. **Bắt đầu từ:** [freeCodeCamp/freeCodeCamp](../08-awesome-lists-learning/README.md#ch-freecodecamp) nếu muốn làm web, [Asabeneh/30-Days-Of-Python](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-asabeneh-30-days-of-python) nếu muốn tự động hóa hoặc dữ liệu. Chọn **một**.
3. **Làm:** gõ tay từng ví dụ → đổi nó đi và đoán kết quả trước khi chạy → bài tập có chấm ở [exercism/python](../08-awesome-lists-learning/README.md#exercism-python-factory) → từ tuần 3 làm dự án nhỏ của mình → đọc lỗi trước khi hỏi.
4. **Đạt khi:** viết từ trang trắng một chương trình đọc tệp, xử lý, ghi tệp, có 3 test; giải thích được từng dòng.
5. **Giữ lại:** repo có README, nhật ký lỗi đã gặp và cách sửa.
6. **Theo dõi:** sau 2 tuần làm lại bài cũ mà không xem.

**Hay hỏng:** đổi khóa mỗi tuần; xem video mà không gõ; dán mã AI chạy được nhưng không hiểu.

### 2. Thêm một ngôn ngữ khi đã biết lập trình

1. **Chuẩn bị:** việc thật cần ngôn ngữ đó; chương trình nhỏ đã viết ở ngôn ngữ cũ.
2. **Bắt đầu từ:** tài liệu chính thức, rồi bài sửa lỗi hoặc test: [rust-lang/rustlings](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-rust-lang-rustlings), [google/comprehensive-rust](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-google-comprehensive-rust), [quii/learn-go-with-tests](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-quii-learn-go-with-tests), [type-challenges/type-challenges](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-type-challenges-type-challenges), [getify/You-Dont-Know-JS](../08-awesome-lists-learning/README.md#6c519-sách-khóa-học--lộ-trình).
3. **Làm:** viết lại chương trình cũ → nhờ người giỏi ngôn ngữ đó góp ý cho "đúng chất" → học bộ công cụ: định dạng, kiểm, test, gỡ lỗi → đọc mã một thư viện nhỏ nổi tiếng.
4. **Đạt khi:** một PR vào dự án thật qua review mà không bị nhắc về cách viết.
5. **Giữ lại:** trang "khác gì ngôn ngữ cũ" của riêng bạn.
6. **Theo dõi:** nếu 3 tháng không dùng thì chấp nhận quên.

**Hay hỏng:** viết Java bằng cú pháp Python; học cú pháp mà bỏ qua xử lý lỗi và đồng thời.

### 3. Nền khoa học máy tính

1. **Chuẩn bị:** lỗ hổng cụ thể: vì sao chương trình chậm, mạng chạy thế nào, CSDL khóa ra sao.
2. **Bắt đầu từ:** [ossu/computer-science](../08-awesome-lists-learning/README.md#6c519-sách-khóa-học--lộ-trình) làm bản đồ, [missing-semester/missing-semester](../08-awesome-lists-learning/README.md#learning-prerequisites-evidence) cho dòng lệnh, git, gỡ lỗi. Học theo lỗ hổng, không từ đầu tới cuối.
3. **Làm:** mỗi chủ đề tự dựng một bản thu nhỏ theo [codecrafters-io/build-your-own-x](../08-awesome-lists-learning/README.md#5b-kiểm-ảnh-codecrafters-iobuild-your-own-x-license-thật-nhịp-bảo-trì-và-link-chết-ảnh-trang-repo-người-dùng-gửi-3112026) → đo và giải thích → so với bản thật.
4. **Đạt khi:** giải thích được một sự cố thật bằng kiến thức vừa học.
5. **Giữ lại:** bản thu nhỏ và bài viết ngắn.
6. **Theo dõi:** mỗi quý chọn một lỗ hổng mới.

**Hay hỏng:** theo đủ 40 môn rồi bỏ ở môn thứ 3; đọc sách mà không dựng gì.

## Theo nghề

### 4. Web

1. **Chuẩn bị:** một trang bạn thật sự cần, có người dùng thật dù chỉ một.
2. **Bắt đầu từ:** [microsoft/Web-Dev-For-Beginners](../08-awesome-lists-learning/README.md#6c519-sách-khóa-học--lộ-trình), rồi [fullstack-hy2020/fullstack-hy2020.github.io](../08-awesome-lists-learning/README.md#full-stack-open-factory) cho toàn tuyến; JavaScript sâu: [javascript-tutorial/en.javascript.info](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-javascript-tutorial-en.javascript.info).
3. **Làm:** HTML và CSS không khung trước → JavaScript → một khung → máy chủ và CSDL → đăng nhập → đưa lên mạng ngay từ tuần đầu có trang.
4. **Đạt khi:** trang chạy công khai, có test cho luồng chính, dùng được bằng bàn phím và điện thoại.
5. **Giữ lại:** trang sống, repo, bài kể 3 lỗi khó nhất.
6. **Theo dõi:** tự soát theo [frontend theo từng loại việc](01-frontend-chi-tiet.md).

**Hay hỏng:** học khung khi chưa hiểu trang web hoạt động; làm 10 bản sao ứng dụng nổi tiếng, không bản nào có người dùng.

### 5. DevOps

1. **Chuẩn bị:** một dịch vụ nhỏ của mình và một máy chủ rẻ.
2. **Bắt đầu từ:** Linux và mạng trước, theo [MichaelCade/90DaysOfDevOps](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-michaelcade-90daysofdevops); [nilbuild/developer-roadmap](../08-awesome-lists-learning/README.md#ch-developer-roadmap) để biết còn thiếu gì.
3. **Làm:** triển khai bằng tay → đóng container → CI → giám sát → backup và khôi phục → **cố ý làm hỏng** rồi cứu → sau đó mới tới Kubernetes nếu việc cần; dịch vụ mẫu để luyện: [GoogleCloudPlatform/microservices-demo](../29-software-architecture-api-contracts/README.md#anhkysuai-2026-11-23-googlecloudplatform-microservices-demo).
4. **Đạt khi:** xóa máy chủ và dựng lại từ git trong 1 giờ.
5. **Giữ lại:** sổ tay vận hành, một bản phân tích sự cố tự gây.
6. **Theo dõi:** hóa đơn đám mây, đặt cảnh báo chi phí từ ngày đầu.

**Hay hỏng:** học Kubernetes trước Linux; sưu tầm chứng chỉ thay cho vận hành một thứ thật; quên tắt máy đám mây.

### 6. Dữ liệu và học máy

1. **Chuẩn bị:** một câu hỏi có dữ liệu thật; toán nền: xác suất, đạo hàm, ma trận ở mức dùng được.
2. **Bắt đầu từ:** [microsoft/ML-For-Beginners](../08-awesome-lists-learning/README.md#6c512-học-ai--machine-learning) cho nền, [fastai/fastbook](../08-awesome-lists-learning/README.md#6c519-sách-khóa-học--lộ-trình) để làm sớm, [d2l-ai/d2l-en](../08-awesome-lists-learning/README.md#learning-prerequisites-evidence) để hiểu sâu; đường ống dữ liệu: [DataTalksClub/data-engineering-zoomcamp](../24-ai-data-engineering/README.md#anhkysuai-2026-11-23-datatalksclub-data-engineering-zoomcamp).
3. **Làm:** mốc đơn giản trước → chia tập đúng → đọc các ca sai → viết lại một thuật toán từ đầu → đưa một model nhỏ vào dùng.
4. **Đạt khi:** nói được model hơn mốc bao nhiêu, sai ở nhóm nào, và khi nào không nên dùng.
5. **Giữ lại:** sổ chạy lại được từ đầu, thẻ model.
6. **Theo dõi:** đọc kỹ một bài báo mỗi tháng, có mã thì chạy.

**Hay hỏng:** đuổi điểm Kaggle rồi rò rỉ dữ liệu; học sâu cho 500 dòng; bỏ qua SQL.

### 7. LLM và agent

1. **Chuẩn bị:** một việc của mình mà AI có thể đỡ; 20 ca kiểm.
2. **Bắt đầu từ:** muốn **dùng**: [microsoft/generative-ai-for-beginners](../08-awesome-lists-learning/README.md#ch-generative-ai-for-beginners) hoặc [anthropics/claude-cookbooks](../17-prompt-engineering/README.md#ch-claude-cookbooks). Muốn **hiểu bên trong**: [rasbt/LLMs-from-scratch](../08-awesome-lists-learning/README.md#ch-llms-from-scratch) và [karpathy/nn-zero-to-hero](../08-awesome-lists-learning/README.md#ch-nn-zero-to-hero). Muốn **làm agent**: [huggingface/agents-course](../08-awesome-lists-learning/README.md#ch-agents-course), [humanlayer/12-factor-agents](../03-agentic-patterns-loops/README.md#beyond-the-agent-5-lop-2026-11-11).
3. **Làm:** một lần gọi có đầu ra đúng khuôn → bộ chấm → thêm công cụ → tự viết vòng lặp agent một lần không dùng khung → so với khung.
4. **Đạt khi:** có con số trước và sau trên 20 ca, và biết giá mỗi việc.
5. **Giữ lại:** bộ ca, bản ghi lỗi, nhận xét.
6. **Theo dõi:** chạy lại bộ ca khi có model mới thay vì đọc bảng xếp hạng.

**Hay hỏng:** học khung cũ một năm trước; gom 300 câu lệnh mẫu; làm năm agent khi chưa có bộ chấm.

### 8. Bảo mật thực hành

1. **Chuẩn bị:** máy ảo cách mạng; đọc luật nơi bạn ở. Chỉ tấn công thứ của mình.
2. **Bắt đầu từ:** [juice-shop/juice-shop](../08-awesome-lists-learning/README.md#nt-juice-shop) hoặc [WebGoat/WebGoat](../08-awesome-lists-learning/README.md#nt-webgoat); API: [OWASP/crAPI](../12-ai-security-guardrails/README.md#n2-crapi); Kubernetes: [madhuakula/kubernetes-goat](../12-ai-security-guardrails/README.md#n2-kubernetes-goat).
3. **Làm:** khai thác → viết lại vì sao được → **tự vá** → viết test chặn → đọc lại mã của mình tìm cùng loại lỗi.
4. **Đạt khi:** với mỗi loại lỗi, chỉ ra được cách khai thác, cách vá và cách phát hiện.
5. **Giữ lại:** báo cáo mẫu đủ bước tái hiện.
6. **Theo dõi:** theo danh sách [OWASP Top 10](https://top10.owasp.org/2025), loại nào chưa luyện.

**Hay hỏng:** chạy công cụ mà không hiểu gói tin; mở ứng dụng cố tình có lỗi ra Internet; thử "chơi" trên trang người khác.

## Mục tiêu gần

### 9. Phỏng vấn thuật toán

1. **Chuẩn bị:** ngày phỏng vấn, dạng bài của công ty, một ngôn ngữ duy nhất.
2. **Bắt đầu từ:** [yangshun/tech-interview-handbook](../08-awesome-lists-learning/README.md#6c521-thuật-toán--phỏng-vấn) cho lộ trình; hiểu bằng hình với [krahets/hello-algo](../08-awesome-lists-learning/README.md#6c521-thuật-toán--phỏng-vấn); đọc mã mẫu ở [TheAlgorithms/Python](../08-awesome-lists-learning/README.md#6c521-thuật-toán--phỏng-vấn) hoặc [trekhleb/javascript-algorithms](../08-awesome-lists-learning/README.md#6c521-thuật-toán--phỏng-vấn).
3. **Làm:** học theo **dạng** (hai con trỏ, cửa sổ trượt, tìm nhị phân, duyệt đồ thị, quy hoạch động) → 25 phút tự làm rồi mới xem → nói to khi giải → làm lại sau 1, 3, 7 ngày → phỏng vấn thử với người thật.
4. **Đạt khi:** 8 trên 10 bài mức trung bình **chưa gặp** xong trong 30 phút, có nêu độ phức tạp và ca biên.
5. **Giữ lại:** sổ lỗi: nhầm dạng nào, vì sao.
6. **Theo dõi:** tỷ lệ tự giải theo dạng, không phải số bài đã làm.

**Hay hỏng:** thuộc 500 lời giải; bỏ phần kể kinh nghiệm; im lặng lúc giải.

### 10. Thiết kế hệ thống

1. **Chuẩn bị:** làm quen vài con số: độ trễ bộ nhớ, ổ đĩa, mạng; lượng truy cập của hệ thống bạn đang làm.
2. **Bắt đầu từ:** [donnemartin/system-design-primer](../08-awesome-lists-learning/README.md#ch-system-design-primer); chiều sâu về dữ liệu: bản dịch và ghi chú [Vonng/ddia](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-vonng-ddia) cạnh sách gốc.
3. **Làm:** hỏi yêu cầu và ước lượng trước → API và dữ liệu → luồng chính → tìm chỗ nghẽn → chỗ hỏng thì sao → đánh đổi. Chọn 10 bài, mỗi bài viết một trang.
4. **Đạt khi:** với mỗi lựa chọn nói được phương án khác và khi nào nó thắng.
5. **Giữ lại:** 10 trang thiết kế có sơ đồ.
6. **Theo dõi:** so thiết kế của mình với bài viết kỹ thuật của công ty đã làm thật.

**Hay hỏng:** đưa Kafka và microservice vào mọi bài; không ước lượng; học thuộc hình vẽ.

## Tìm tài nguyên

### 11. Dùng và lập danh sách chọn lọc

1. **Chuẩn bị:** câu hỏi và tiêu chí loại trước khi mở danh sách.
2. **Bắt đầu từ:** [sindresorhus/awesome](../08-awesome-lists-learning/README.md#6c56-danh-sách-awesome--tổng-hợp) làm cửa vào; [public-apis/public-apis](../08-awesome-lists-learning/README.md#6c52-api--dịch-vụ-dữ-liệu) tìm API; [ripienaar/free-for-dev](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-ripienaar-free-for-dev) tìm dịch vụ có gói miễn phí; đồ tự host: [awesome-foss/awesome-sysadmin](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-awesome-foss-awesome-sysadmin).
3. **Làm khi dùng:** lọc còn 3 → kiểm giấy phép, commit gần nhất, số người bảo trì, issue bảo mật → thử việc thật 30 phút → chọn một. **Khi lập:** mỗi mục ghi dùng khi nào, không dùng khi nào, giấy phép, ngày kiểm; kiểm liên kết bằng [lycheeverse/lychee](../16-docs-tools/README.md#ch-lychee) và [sindresorhus/awesome-lint](../08-awesome-lists-learning/README.md#nt-awesome-lint).
4. **Đạt khi:** nói được vì sao hai mục kia bị loại; danh sách tự lập không có liên kết chết và mục nào cũng có nhận xét.
5. **Giữ lại:** bảng so sánh ngắn, ngày.
6. **Theo dõi:** 6 tháng rà một lần, mục không ai giữ thì bỏ.

**Hay hỏng:** chọn theo số sao; sưu tầm danh sách của danh sách; dùng khóa API công khai lấy trên mạng.

## Nguồn và giới hạn

Lộ trình là đề xuất tổng hợp từ hồ sơ trong kho. Lời khuyên tự nhớ lại và giãn cách dựa trên hiểu biết chung: bài tổng quan khoa học định trích không mở được ngày 27/12/2026, nên phần này **chưa có nguồn đối chiếu**. Chi tiết: [mục 08](../08-awesome-lists-learning/README.md).
