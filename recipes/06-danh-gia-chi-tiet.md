# 06 · Prompt, đánh giá và theo dõi AI theo từng loại việc

Hai hạng mục `eval-observability` và `prompt` tách thành 13 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung và câu giao việc nằm ở [trang nhóm 06](06-prompt-danh-gia-ai.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Công cụ là thứ nên thử trước; kho chưa cài chạy chúng.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Hiểu lỗi | [1 Đọc bản ghi](#1-đọc-bản-ghi-và-phân-loại-lỗi) · [2 Dựng bộ ca](#2-dựng-bộ-ca-kiểm) |
| Chấm | [3 Chấm bằng mã](#3-chấm-bằng-mã) · [4 Chấm bằng model](#4-chấm-bằng-model) · [5 So hai phương án](#5-so-hai-phương-án-cho-đúng) |
| Theo dạng hệ thống | [6 RAG](#6-đánh-giá-rag) · [7 Agent](#7-đánh-giá-agent) · [8 Giọng nói, tài liệu](#8-đánh-giá-giọng-nói-và-đọc-tài-liệu) · [9 Chọn model](#9-chọn-model) |
| Prompt | [10 Viết và sửa prompt](#10-viết-và-sửa-prompt) · [11 Đầu ra đúng khuôn](#11-đầu-ra-đúng-khuôn) |
| Khi chạy thật | [12 Ghi vết](#12-ghi-vết-và-theo-dõi-chi-phí) · [13 Giám sát dịch vụ](#13-giám-sát-dịch-vụ) |

**Thứ tự:** 12 → 1 → 2 → 3 → 10 → 5. Ghi vết trước, vì không có bản ghi thì không biết đang sai ở đâu.

## Hiểu lỗi

### 1. Đọc bản ghi và phân loại lỗi

1. **Chuẩn bị:** bản ghi thật đã che dữ liệu riêng; một người hiểu nghiệp vụ.
2. **Bắt đầu từ:** [100 bản ghi đa dạng, tự tay ghi chú ít nhất 30 bản đầu](https://hamel.dev/blog/posts/evals-faq/).
3. **Làm:** mỗi bản ghi viết **lỗi đầu tiên** bằng câu thường → gom thành 5–8 nhóm → đếm → xếp theo số lần nhân thiệt hại → sửa cái hiển nhiên ngay, chưa cần dựng bộ chấm.
4. **Đạt khi:** đọc thêm 20 bản không ra nhóm lỗi mới; nói được ba nhóm chiếm phần lớn lỗi.
5. **Bàn giao:** bảng nhóm lỗi, số đếm, ví dụ mỗi nhóm.
6. **Theo dõi:** lặp lại sau mỗi thay đổi lớn, mỗi lần khoảng [20–50 đầu ra trong 30 phút](https://hamel.dev/blog/posts/evals-faq/).

**Hay hỏng:** bắt đầu bằng "độ hữu ích 1–5"; để model đọc thay hết; chỉ đọc ca người dùng phàn nàn.

### 2. Dựng bộ ca kiểm

1. **Chuẩn bị:** bảng nhóm lỗi ở mục 1.
2. **Bắt đầu từ:** [20–50 việc lấy từ lỗi thật](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents).
3. **Làm:** mỗi ca: đầu vào, trạng thái ban đầu, cách chấm, vì sao có ca này → có ca **không** nên làm → chia hai phần: phần để sửa và phần giữ lại → gắn nhãn nhóm người dùng, ngôn ngữ, độ khó → lưu trong git.
4. **Đạt khi:** hai người chấm cùng ca ra cùng kết quả; hệ thống hiện tại **chưa** đạt 100%.
5. **Bàn giao:** tệp ca, nguồn, ngày, cách thêm.
6. **Theo dõi:** ca ai cũng qua thì chuyển sang bộ hồi quy; thêm ca khó mới.

**Hay hỏng:** ca do AI sinh hết và dễ như nhau; bộ ca nằm trong ví dụ của prompt; dữ liệu khách hàng chưa che.

## Chấm

### 3. Chấm bằng mã

1. **Chuẩn bị:** điều kiện kiểm được: tệp tồn tại, test xanh, số khớp, đúng trường, có trích dẫn thật.
2. **Bắt đầu từ:** [promptfoo/promptfoo](../07-eval-observability/README.md#core-eval-validity) cho so nhanh, [UKGovernmentBEIS/inspect_ai](../07-eval-observability/README.md#core-eval-validity) khi cần môi trường cách ly.
3. **Làm:** chấm **kết quả cuối**, không bắt đúng từng bước → chuẩn hóa trước khi so (dấu, khoảng trắng, đơn vị) → chấp nhận nhiều đáp án đúng → thử bộ chấm với đáp án đúng và đáp án cố tình sai.
4. **Đạt khi:** bộ chấm cho điểm đúng trên 10 mẫu chấm tay; đáp án mẫu được điểm tối đa.
5. **Bàn giao:** mã chấm có test.
6. **Theo dõi:** ca trượt mà người thấy đúng là lỗi của bộ chấm.

**Hay hỏng:** so chuỗi nguyên văn; agent sửa được chính tệp chấm; môi trường lần trước còn sót.

### 4. Chấm bằng model

1. **Chuẩn bị:** tiêu chí không viết được bằng mã; nhãn của người cho [100–200 ví dụ mỗi loại lỗi](https://hamel.dev/blog/posts/evals-faq/).
2. **Bắt đầu từ:** một câu hỏi **đạt hay không đạt** cho mỗi loại lỗi, kèm ví dụ hai phía. Thang 1–5 khó đồng nhất hơn.
3. **Làm:** chia nhãn: ít để làm ví dụ, phần để chỉnh, phần khóa lại để kiểm → đo riêng hai tỷ lệ: nhận đúng ca tốt và bắt đúng ca xấu → bắt model nêu bằng chứng trước khi kết luận → đảo vị trí khi so hai bài.
4. **Đạt khi:** cả hai tỷ lệ đạt mức đặt trước trên phần **khóa lại**.
5. **Bàn giao:** lời nhắc chấm, độ khớp với người, phiên bản model chấm.
6. **Theo dõi:** chấm tay mẫu nhỏ mỗi tháng; đổi model chấm thì đo lại.

**Hay hỏng:** báo "khớp 95%" khi 95% ca vốn đạt; model chấm chính nó; gộp 6 tiêu chí vào một điểm.

### 5. So hai phương án cho đúng

1. **Chuẩn bị:** cùng bộ ca, cùng môi trường; mức chênh nhỏ nhất đáng để đổi.
2. **Bắt đầu từ:** tính sai số chuẩn. Khoảng tin cậy 95% là [trung bình ± 1,96 × sai số chuẩn](https://www.anthropic.com/research/statistical-approach-to-model-evals).
3. **Làm:** so **theo từng ca**, không so hai trung bình rời → ca cùng tài liệu gốc thì tính sai số theo cụm, có thể [lớn hơn ba lần](https://www.anthropic.com/research/statistical-approach-to-model-evals) cách tính thường → mỗi ca chạy vài lần → xem ca nào bị tệ đi.
4. **Đạt khi:** khoảng tin cậy của **hiệu** không chứa 0, hoặc nói thẳng "chưa phân biệt được".
5. **Bàn giao:** bảng hiệu, sai số, số ca, các ca đổi chiều.
6. **Theo dõi:** sau khi đổi, số thật có đi cùng chiều không.

**Hay hỏng:** "tăng 2%" trên 50 ca; thử 15 cách rồi báo cách tốt nhất; đổi model và prompt cùng lúc.

## Theo dạng hệ thống

### 6. Đánh giá RAG

1. **Chuẩn bị:** 50 câu hỏi thật, đoạn tài liệu chứa đáp án, và câu **không có** đáp án trong kho.
2. **Bắt đầu từ:** chấm **phần tìm** riêng: đoạn đúng có nằm trong k đoạn đầu không.
3. **Làm:** tìm chưa đạt thì sửa cắt đoạn, tìm lai, xếp lại → đạt rồi mới chấm phần trả lời: có bám nguồn không, có đủ không, có biết nói "không thấy" không → [vibrantlabsai/ragas](../07-eval-observability/README.md#ch-ragas) hoặc [confident-ai/deepeval](../07-eval-observability/README.md#ch-deepeval) làm khung.
4. **Đạt khi:** báo ba con số: tìm trúng, trả lời bám nguồn, từ chối đúng.
5. **Bàn giao:** câu hỏi, đoạn đúng, phiên bản chỉ mục.
6. **Theo dõi:** câu bị từ chối, tài liệu mới chưa vào chỉ mục.

**Hay hỏng:** chỉ chấm câu trả lời nên không biết hỏng khâu nào; câu hỏi sinh từ chính đoạn văn nên trùng chữ; quên phân quyền tài liệu.

### 7. Đánh giá agent

1. **Chuẩn bị:** môi trường tạo lại được: tệp, CSDL, tài khoản thử; trần bước và tiền.
2. **Bắt đầu từ:** 20 việc, mỗi việc 5 lần. Môi trường có sẵn để học cách làm: [harbor-framework/harbor](../07-eval-observability/README.md#ch-harbor-terminal-bench), [sierra-research/tau2-bench](../07-eval-observability/README.md#ch-tau2-bench).
3. **Làm:** chấm **trạng thái cuối** → báo ít nhất một lần đúng và đúng cả 5 lần → ghi bước, thời gian, tiền → đọc bản ghi các lần hỏng → thêm ca tiêm lệnh và ca phải dừng hỏi.
4. **Đạt khi:** tỷ lệ đúng **mọi lần** đạt mức việc cần, không chỉ tỷ lệ đúng một lần.
5. **Bàn giao:** môi trường, ca, bản ghi, chi phí trung bình mỗi việc xong.
6. **Theo dõi:** chạy lại khi đổi model, công cụ, lời nhắc.

**Hay hỏng:** việc không làm được do môi trường thiếu; agent đọc thấy đáp án; bắt đúng thứ tự công cụ trong khi đường khác vẫn đúng.

### 8. Đánh giá giọng nói và đọc tài liệu

1. **Chuẩn bị:** 50–100 mẫu của **bạn**, đủ vùng giọng, micro, bản quét xấu; đáp án người kiểm.
2. **Bắt đầu từ:** [jitsi/jiwer](../14-voice-multimodal/README.md#ch-jiwer) cho chép lời; [opendatalab/OmniDocBench](../26-document-intelligence-ocr/README.md#omnidocbench) để tham khảo cách chấm tài liệu.
3. **Làm:** chuẩn hóa chữ trước khi so (NFC, số, dấu câu) → đếm riêng tên riêng, số tiền, ngày → tài liệu: chấm từng **trường**, không chấm cả trang → tổng theo từng nhóm.
4. **Đạt khi:** trường quan trọng đạt mức đặt trước; dưới ngưỡng tin cậy thì chuyển người.
5. **Bàn giao:** mẫu, đáp án, quy ước chuẩn hóa.
6. **Theo dõi:** tỷ lệ người phải sửa theo trường.

**Hay hỏng:** một con số tỷ lệ lỗi từ che lỗi số tiền; hai hệ thống so với hai cách chuẩn hóa khác nhau.

### 9. Chọn model

1. **Chuẩn bị:** bộ ca của mình, ràng buộc: giá, độ trễ, dữ liệu được gửi đi đâu, giấy phép.
2. **Bắt đầu từ:** dùng bảng xếp hạng chỉ để **lọc** còn 3–4 ứng viên. Bộ công khai: [EleutherAI/lm-evaluation-harness](../07-eval-observability/README.md#ch-lm-evaluation-harness), tiếng Việt: [ZaloAI-Jaist/VMLU](../18-vietnam-community/README.md#ch-vmlu).
3. **Làm:** cùng prompt, rồi cho mỗi model một lượt chỉnh công bằng → so chất lượng, p95, giá **mỗi việc xong**, không phải giá mỗi token → thử model nhỏ cho việc dễ → định đường dự phòng.
4. **Đạt khi:** có bảng một trang và lý do; biết điều gì sẽ khiến đổi.
5. **Bàn giao:** bảng, phiên bản ghim, ngày.
6. **Theo dõi:** nhà cung cấp ngừng phiên bản; chạy lại bộ ca với model mới.

**Hay hỏng:** chọn theo một bài đăng; điểm chuẩn công khai có thể đã nằm trong dữ liệu huấn luyện; đổi model mà giữ prompt viết riêng cho model cũ.

## Prompt

### 10. Viết và sửa prompt

1. **Chuẩn bị:** bộ ca ở mục 2; prompt ngắn nhất nói đủ việc.
2. **Bắt đầu từ:** đích là [tập nhỏ nhất gồm các token có ích nhất](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).
3. **Làm:** nói mục đích và người đọc → ràng buộc kèm lý do → 2–3 ví dụ khác nhau → nói phải làm gì khi thiếu dữ liệu → sửa **một** thứ mỗi lần, chạy cả bộ ca → xóa thử từng câu, câu nào không ảnh hưởng thì bỏ. Có bộ ca và cách chấm rồi thì có thể để máy dò: [stanfordnlp/dspy](../17-prompt-engineering/README.md#factory-prompt-release-2026-11-04), [gepa-ai/gepa](../17-prompt-engineering/README.md#core-prompt-optimization).
4. **Đạt khi:** hơn bản cũ theo mục 5, không nhóm nào tệ đi.
5. **Bàn giao:** prompt trong git, phiên bản, kết quả kèm theo.
6. **Theo dõi:** prompt dài dần; mỗi quý dọn một lần.

**Hay hỏng:** vá từng ca bằng "TUYỆT ĐỐI KHÔNG"; hai luật mâu thuẫn; chép prompt nổi tiếng của hệ thống khác.

### 11. Đầu ra đúng khuôn

1. **Chuẩn bị:** lược đồ, và cách biểu diễn "không biết".
2. **Bắt đầu từ:** tính năng đầu ra có cấu trúc của nhà cung cấp; thư viện [567-labs/instructor](../17-prompt-engineering/README.md#ch-instructor) hoặc [BoundaryML/baml](../17-prompt-engineering/README.md#ch-baml); model tự chạy: [dottxt-ai/outlines](../17-prompt-engineering/README.md#ch-outlines).
3. **Làm:** trường ít và tên rõ → cho phép rỗng thay vì ép đoán → danh sách đóng có "khác" → kiểm lược đồ, rồi kiểm **nghiệp vụ** (tổng bằng các dòng) → hỏng thì gửi lỗi lại một lần, sau đó chuyển người.
4. **Đạt khi:** 100% đúng cú pháp trên bộ ca; tỷ lệ đúng **nội dung** được báo riêng.
5. **Bàn giao:** lược đồ có phiên bản.
6. **Theo dõi:** tỷ lệ phải thử lại, tỷ lệ "khác" tăng.

**Hay hỏng:** JSON đúng nhưng số bịa; ép trường bắt buộc khi tài liệu không có; lược đồ 80 trường một lần gọi.

## Khi chạy thật

### 12. Ghi vết và theo dõi chi phí

1. **Chuẩn bị:** dữ liệu nào không được lưu; giữ bao lâu; ai xem được.
2. **Bắt đầu từ:** [langfuse/langfuse](../07-eval-observability/README.md#ch-langfuse) hoặc [Arize-ai/phoenix](../07-eval-observability/README.md#ch-arize-phoenix) (ELv2) tự đặt; đặt tên theo quy ước [open-telemetry/semantic-conventions-genai](../07-eval-observability/README.md#ch-opentelemetry-genai-semantic-conventions), nơi quy ước GenAI của OpenTelemetry [đã chuyển tới](https://opentelemetry.io/docs/specs/semconv/gen-ai/).
3. **Làm:** mỗi việc một vết: đầu vào, từng bước, công cụ, token, thời gian, phiên bản prompt → che dữ liệu **trước** khi gửi → gắn phản hồi của người dùng → tính tiền theo việc và theo khách → đặt trần. Phần đầu prompt giữ ổn định để dùng cache; [đọc từ cache thường tốn 0,1 lần giá đầu vào, vài model mới chỉ 0,025–0,05 lần](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) theo bảng của một nhà cung cấp.
4. **Đạt khi:** từ một lời phàn nàn tìm ra đúng vết trong 2 phút; biết 5 việc tốn nhất.
5. **Bàn giao:** bảng theo dõi, chính sách lưu.
6. **Theo dõi:** tiền mỗi việc xong, tỷ lệ trúng cache, vòng lặp bất thường.

**Hay hỏng:** lưu nguyên dữ liệu khách hàng; vết hỏng làm hỏng luôn dịch vụ; để giờ hiện tại ở đầu prompt nên cache không bao giờ trúng.

### 13. Giám sát dịch vụ

1. **Chuẩn bị:** người dùng thấy gì là "chạy tốt"; ai nhận báo động.
2. **Bắt đầu từ:** một máy hoặc vài dịch vụ: [louislam/uptime-kuma](../36-self-hosting-homelab/README.md#chuyen-uptime-kuma) và [henrygd/beszel](../33-reliability-observability-operations/README.md#anhkysuai-henrygd-beszel). Lớn hơn: [prometheus/prometheus](../33-reliability-observability-operations/README.md#n2-prometheus) với [grafana/grafana](../33-reliability-observability-operations/README.md#chuyen-grafana); gói gộp: [SigNoz/signoz](../33-reliability-observability-operations/README.md#chuyen-signoz).
3. **Làm:** đo lượng, lỗi, độ trễ, mức đầy → đặt mục tiêu dịch vụ → báo động theo **triệu chứng người dùng thấy** → mỗi báo động có sổ tay → theo dõi lỗi ứng dụng bằng [getsentry/sentry](../33-reliability-observability-operations/README.md#anhkysuai-getsentry-sentry).
4. **Đạt khi:** tắt thử một dịch vụ thì đúng người biết trong 5 phút; tuần bình thường không có báo động thừa.
5. **Bàn giao:** mục tiêu, bảng, sổ tay.
6. **Theo dõi:** báo động bị bỏ qua, sự cố do người dùng báo trước.

**Hay hỏng:** báo động theo CPU; bảng 40 biểu đồ; nhãn có mã người dùng làm kho số liệu phình. Đầy đủ hơn: [devops theo loại việc](11-devops-chi-tiet.md).

## Nguồn và giới hạn

Anthropic, OpenTelemetry và trang hỏi đáp của Hamel Husain đọc ngày 27/12/2026; trang hỏi đáp chỉ đọc nguyên văn phần đầu, phần đạt hay không đạt và cách chia nhãn lấy qua bản tóm tắt. Giá cache khác nhau theo nhà cung cấp và model. Các mốc 2 phút, 5 phút, 50 câu là đề xuất. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo. Chi tiết công cụ: [mục 07](../07-eval-observability/README.md), [mục 17](../17-prompt-engineering/README.md).
