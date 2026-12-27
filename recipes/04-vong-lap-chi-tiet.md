# 04 · Vòng lặp agent, cách suy nghĩ và công cụ trả phí theo từng loại việc

Bốn hạng mục `pattern-loop`, `reasoning-skill`, `coding-tool-commercial`, `autonomous-agent-history` tách thành 12 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung: [trang nhóm 04](04-agent-viet-code.md); việc viết mã hằng ngày: [dùng AI viết phần mềm](04-agent-code-chi-tiet.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Giá và tính năng của công cụ trả phí đổi theo tháng, nên trang này không ghi giá. Điểm số trong README là tác giả tự báo.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Chọn công cụ | [1 Chọn công cụ](#1-chọn-công-cụ-viết-mã-trả-phí) · [2 Chi phí](#2-kiểm-soát-chi-phí) · [3 Agent trên mây](#3-giao-việc-cho-agent-trên-mây) |
| Vòng lặp | [4 Vòng lặp có kế hoạch](#4-vòng-lặp-có-kế-hoạch-trên-đĩa) · [5 Cổng dừng](#5-cổng-dừng) · [6 Làm và soi](#6-nhiều-agent-làm-và-soi-nhau) · [7 Cố vấn](#7-hỏi-model-mạnh-hơn-ở-điểm-khó) · [8 Tự tối ưu](#8-cho-agent-tự-thử-nghiệm-để-tối-ưu) |
| Cách suy nghĩ | [9 Kiểu suy luận](#9-chọn-kiểu-suy-luận) · [10 Nhiều hướng](#10-nghĩ-nhiều-hướng-trước-khi-chọn) · [11 Tìm cái đã có](#11-tìm-xem-đã-ai-làm-chưa) · [12 Bài học cũ](#12-học-từ-các-agent-đời-đầu) |

**Thứ tự:** [bắt đầu bằng cách đơn giản nhất, chỉ thêm phức tạp khi cần](https://www.anthropic.com/engineering/building-effective-agents): một agent, một việc, một lệnh kiểm. Vòng lặp chỉ đáng dựng khi lệnh kiểm đã tin được.

## Chọn công cụ

### 1. Chọn công cụ viết mã trả phí

1. **Chuẩn bị:** 10 việc thật trong repo của bạn, mức dữ liệu được gửi đi, ngân sách tháng.
2. **Bắt đầu từ:** 2 ứng viên trong [các công cụ ở mục 01](../01-ai-coding-agents/README.md): [anthropics/claude-code](../01-ai-coding-agents/README.md#ch-claude-code), Cursor, GitHub Copilot, Devin, Jules.
3. **Làm:** cùng 10 việc, cùng lệnh kiểm, mỗi việc chạy 2 lần → ghi: qua kiểm hay không, phút **người** bỏ ra, tiền → đọc điều khoản dữ liệu và huấn luyện → thử xuất cấu hình ra.
4. **Đạt khi:** chọn bằng bảng số của mình; biết khi nào sẽ đổi.
5. **Bàn giao:** bảng so sánh có ngày, tệp luật dùng được ở nhiều công cụ ([agentsmd/agents.md](../04-protocols-standards/README.md#ch-agents-md)).
6. **Theo dõi:** đo lại mỗi quý hoặc khi đổi model.

**Hay hỏng:** chọn theo video trình diễn; trả bốn gói cùng lúc; so công cụ A model mới với công cụ B model cũ.

**Cần người quyết:** gửi mã của khách hàng ra dịch vụ ngoài.

### 2. Kiểm soát chi phí

1. **Chuẩn bị:** hóa đơn tháng, việc nào tốn nhất.
2. **Bắt đầu từ:** trần tiền ở trang nhà cung cấp và trần cho mỗi lần chạy tự động.
3. **Làm:** đo tiền cho mỗi việc **qua kiểm** → việc cơ học dùng model nhỏ → giữ phần đầu ngữ cảnh ổn định để tận dụng bộ nhớ đệm → việc sai hai lần thì dừng, viết lại yêu cầu thay vì thử lần ba → tắt máy chủ công cụ không dùng.
4. **Đạt khi:** tiền mỗi việc xong giảm mà tỷ lệ làm lại không tăng.
5. **Bàn giao:** bảng loại việc và model.
6. **Theo dõi:** ngày tốn bất thường.

**Hay hỏng:** tiết kiệm token bằng model yếu rồi người sửa cả buổi; vòng lặp quên tắt cuối tuần; không ai nhìn chi phí của agent phụ.

### 3. Giao việc cho agent trên mây

1. **Chuẩn bị:** repo dựng được bằng một lệnh, issue tự đủ nghĩa.
2. **Bắt đầu từ:** việc nhỏ, có test, không cần hỏi lại. Jules và Copilot nhận việc từ issue ([hồ sơ](../01-ai-coding-agents/README.md)).
3. **Làm:** quyền repo nhỏ nhất → môi trường không có khóa thật → một issue một PR → CI như người → người đọc diff.
4. **Đạt khi:** tỷ lệ PR gộp được không cần sửa nhiều đáng với thời gian đọc.
5. **Bàn giao:** mẫu issue, luật nhận việc nào.
6. **Theo dõi:** PR mở quá lâu, PR bị bỏ.

**Hay hỏng:** 20 PR một đêm không ai đọc nổi; issue mơ hồ; người lạ mở issue chứa lệnh cho agent ở repo công khai.

**Cần người quyết:** gộp vào nhánh chính.

## Vòng lặp

### 4. Vòng lặp có kế hoạch trên đĩa

1. **Chuẩn bị:** tiêu chí xong **máy** kiểm được, danh sách việc, nhánh riêng, trần lượt và tiền.
2. **Bắt đầu từ:** [OthmanAdi/planning-with-files](../03-agentic-patterns-loops/README.md#core-context-contracts) (ba tệp kế hoạch, có trần và điều kiện tiến triển). Đọc để hiểu bản tối giản: [snarktank/ralph](../03-agentic-patterns-loops/README.md#ch-ralph-snarktank) (đứng yên từ 2/2026, bỏ qua mọi quyền nên chỉ chạy trong máy cách ly).
3. **Làm:** theo kinh nghiệm của [Anthropic với agent chạy dài](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents): danh sách tính năng trong tệp, agent chỉ được đổi cờ đạt → mỗi vòng **một** tính năng → tệp tiến độ và commit có mô tả → kiểm từ đầu tới cuối như người dùng.
4. **Đạt khi:** ngắt bất kỳ lúc nào, phiên mới đọc tệp là làm tiếp; mỗi việc xong có bằng chứng.
5. **Bàn giao:** kế hoạch, nhật ký, commit nhỏ.
6. **Theo dõi:** số vòng cho mỗi việc, vòng không tạo ra thay đổi.

**Hay hỏng:** agent xóa bớt việc trong danh sách; kế hoạch 200 dòng không ai đọc; dừng vì agent **nói** xong.

### 5. Cổng dừng

1. **Chuẩn bị:** lệnh kiểm chạy nhanh, ổn định; biết nó đỏ được.
2. **Bắt đầu từ:** hook dừng của công cụ. [anthropics/claude-plugins-official](../03-agentic-patterns-loops/README.md#ch-ralph-wiggum-loop-plugin) có plugin vòng lặp chính chủ. Nhiều mẫu vận hành, mức tự chủ, nút tắt: [cobusgreyling/loop-engineering](../03-agentic-patterns-loops/README.md#ch-loop-engineering).
3. **Làm:** chỉ cho dừng khi lệnh kiểm đạt → luôn có [trần số vòng](https://www.anthropic.com/engineering/building-effective-agents) → đọc cờ `stop_hook_active` trong [tài liệu hook](https://code.claude.com/docs/en/hooks) để không tự chặn mãi → hết trần thì dừng và báo chưa xong → kết quả kiểm do máy ghi, không do agent khai.
4. **Đạt khi:** thử ba ca: xong thật, không thể xong, và lệnh kiểm bị hỏng; ca nào cũng dừng đúng cách.
5. **Bàn giao:** hook, lệnh kiểm, trần.
6. **Theo dõi:** số lần chạm trần.

**Hay hỏng:** agent sửa chính bài kiểm; chờ một câu "HOÀN THÀNH" trong lời nói; lệnh kiểm chập chờn làm vòng quay vô ích.

### 6. Nhiều agent làm và soi nhau

1. **Chuẩn bị:** việc tách được thành phần không đụng tệp nhau; tiêu chí soi viết sẵn.
2. **Bắt đầu từ:** một người làm, một người soi ngữ cảnh mới. [Vòng làm và chấm chỉ đáng khi tiêu chí rõ và sửa lại đo được là tốt hơn](https://www.anthropic.com/engineering/building-effective-agents). Nhóm agent của Claude Code [còn thử nghiệm, tốn token hơn đáng kể, nên bắt đầu 3–5 thành viên](https://code.claude.com/docs/en/agent-teams).
3. **Làm:** người soi phải đưa cách tái hiện → giới hạn số vòng → người làm không tự chấm → khác ý quá hai vòng thì người quyết. Hợp đồng việc, phạm vi tệp và kiểm trên bản sạch: đọc [starci183/starci-harness](../03-agentic-patterns-loops/README.md#8n-hồ-sơ-starci183starci-harness-hợp-đồng-kiểm-máy-verify-trên-checkout-sạch-agent-làm-không-tự-chấm-link-người-dùng-gửi-đọc-mã-18112026) (bản alpha).
4. **Đạt khi:** lỗi do soi tìm ra tái hiện được; tổng tiền còn thấp hơn giá trị.
5. **Bàn giao:** phát hiện, cách xử lý từng cái.
6. **Theo dõi:** tỷ lệ phát hiện đúng.

**Hay hỏng:** hai agent cùng model khen nhau; soi mãi ra chuyện dấu cách; năm agent sửa cùng một tệp.

### 7. Hỏi model mạnh hơn ở điểm khó

1. **Chuẩn bị:** chỗ nào agent hay chọn sai hướng.
2. **Bắt đầu từ:** model vừa làm, model mạnh chỉ góp ý ở điểm quyết định: tính năng cố vấn của Claude ([hồ sơ ở mục 03](../03-agentic-patterns-loops/README.md)), còn thử nghiệm.
3. **Làm:** hỏi ở ba lúc: trước khi chọn cách làm, khi kẹt hai lần, trước khi báo xong → giới hạn số lần hỏi → kiểm bằng lệnh, không tin lời khuyên suông.
4. **Đạt khi:** trên bộ việc của mình, tỷ lệ đúng tăng hơn phần tiền tăng.
5. **Bàn giao:** luật khi nào hỏi.
6. **Theo dõi:** lời khuyên không được dùng.

**Hay hỏng:** hỏi mỗi bước; cố vấn không thấy tệp nên đoán; số cải thiện của nhà cung cấp là họ tự đo.

### 8. Cho agent tự thử nghiệm để tối ưu

1. **Chuẩn bị:** **một** con số, đo nhanh, khó gian; bộ kiểm cuối giấu riêng.
2. **Bắt đầu từ:** ý tưởng của [karpathy/autoresearch](../08-awesome-lists-learning/README.md#6c-kho-repo-của-phan-đông-giang-phandonggiangcomkho-repo-694-repo-32-nhóm-và-24-repo-aiagent-đọc-mã-bảng-người-dùng-dán-kiểm-18112026): một tệp được sửa, ngân sách cố định cho mỗi lần thử, tốt hơn thì giữ. Nghiên cứu có soi chéo: [wanshuiyin/Auto-claude-code-research-in-sleep](../21-autonomous-workflows/README.md#ch-aris-auto-research-in-sleep).
3. **Làm:** khóa phần đo → đo lặp để biết độ nhiễu → mỗi lần đổi một thứ → chỉ giữ khi hơn mức nhiễu → ghi cả lần thất bại → cuối cùng đo trên bộ giấu.
4. **Đạt khi:** cải thiện còn nguyên trên bộ giấu; người đọc diff hiểu vì sao.
5. **Bàn giao:** nhật ký thử, bản tốt nhất, điều không hiệu quả.
6. **Theo dõi:** lợi ích sau một tháng dùng thật.

**Hay hỏng:** agent nhớ sẵn đáp án bộ đo; thắng 0,3% trong khi nhiễu 1%; tối ưu tốc độ làm sai kết quả.

## Cách suy nghĩ

### 9. Chọn kiểu suy luận

1. **Chuẩn bị:** việc cần tra cứu, cần thử sai, hay cần chọn trong nhiều hướng.
2. **Bắt đầu từ:** gọi thẳng model có chế độ suy nghĩ. Bài gốc để hiểu, không phải để chạy: [ysymyth/ReAct](../03-agentic-patterns-loops/README.md#ch-react-ma-goc) (nghĩ rồi dùng công cụ), [noahshinn/reflexion](../03-agentic-patterns-loops/README.md#ch-reflexion-ma-goc) (rút kinh nghiệm từ lần sai), [princeton-nlp/tree-of-thought-llm](../03-agentic-patterns-loops/README.md#ch-tree-of-thoughts-ma-goc) (thử nhiều nhánh), [andyz245/LanguageAgentTreeSearch](../03-agentic-patterns-loops/README.md#ch-lats-ma-goc).
3. **Làm:** có công cụ và phản hồi thật thì vòng nghĩ, làm, xem là đủ → có test thì cho thử lại kèm lỗi thật → chỉ mở nhiều nhánh khi chấm được từng nhánh bằng máy.
4. **Đạt khi:** hơn cách gọi thẳng trên bộ của mình, tính cả tiền và thời gian.
5. **Bàn giao:** cấu hình, số so sánh.
6. **Theo dõi:** model mới có thể làm kỹ thuật này thành thừa.

**Hay hỏng:** bắt model tự phê bình mà không có tín hiệu ngoài; chép prompt thời model cũ; nhiều nhánh nhưng chọn bằng cảm tính.

### 10. Nghĩ nhiều hướng trước khi chọn

1. **Chuẩn bị:** bài toán mở, chi phí chọn sai lớn.
2. **Bắt đầu từ:** [UditAkhourii/adhd](../03-agentic-patterns-loops/README.md#ch-adhd-adhd-agent): năm góc nhìn tách biệt, phản biện, rồi đào sâu ba hướng; tác giả ghi tốn gấp 5–10 lần.
3. **Làm:** mỗi hướng làm trong ngữ cảnh **riêng** để không lây nhau → tiêu chí chọn viết trước → loại hướng trùng → thử nhỏ 1–2 hướng bằng việc thật.
4. **Đạt khi:** có ít nhất một hướng khác hẳn hướng đầu tiên; quyết định dẫn được về tiêu chí.
5. **Bàn giao:** bảng hướng, lý do bỏ, ghi thành quyết định.
6. **Theo dõi:** hướng đã bỏ có nên xem lại không.

**Hay hỏng:** dùng cho việc sửa chữ; năm hướng thực ra là một; chọn hướng viết hay nhất.

**Cần người quyết:** quyết định khó lùi.

### 11. Tìm xem đã ai làm chưa

1. **Chuẩn bị:** ý tưởng một câu, từ khóa đồng nghĩa, cả tiếng Anh.
2. **Bắt đầu từ:** tìm trong [catalog](../catalog/README.md) và GitHub trước; bài báo: [UditAkhourii/neuroarxiv](../03-agentic-patterns-loops/README.md#ch-neuroarxiv).
3. **Làm:** tìm theo **cơ chế**, không theo tên mình đặt → đọc 3 cái gần nhất → ghi giống, khác, vì sao họ dừng → quyết: dùng luôn, góp vào, hay làm mới.
4. **Đạt khi:** nêu được công trình gần nhất và khác biệt trong một câu.
5. **Bàn giao:** danh sách có liên kết và ngày.
6. **Theo dõi:** tìm lại trước khi công bố.

**Hay hỏng:** AI bịa tên bài báo, phải mở từng liên kết; không thấy rồi kết luận chưa ai làm; bỏ qua vì họ dùng từ khác.

### 12. Học từ các agent đời đầu

1. **Chuẩn bị:** định làm agent tự chạy hoàn toàn.
2. **Bắt đầu từ:** đọc [yoheinakajima/babyagi](../21-autonomous-workflows/README.md#ch-babyagi) và phần cũ của [Significant-Gravitas/AutoGPT](../21-autonomous-workflows/README.md#ch-autogpt) trong một giờ; [reworkd/AgentGPT](../21-autonomous-workflows/README.md#ch-agentgpt) đã lưu trữ.
3. **Làm:** với mỗi dự án ghi: vòng lặp gì, dừng thế nào, ai kiểm → so với thiết kế của mình → bổ sung chỗ thiếu: tiêu chí xong, công cụ hẹp, trần, người duyệt.
4. **Đạt khi:** chỉ ra được vì sao thiết kế của mình không lặp vô hạn.
5. **Bàn giao:** nửa trang so sánh.
6. **Theo dõi:** không cần.

**Hay hỏng:** chạy mã cũ với khóa thật; coi số sao là bằng chứng còn dùng tốt; phần nền tảng mới của AutoGPT có giấy phép hạn chế, và babyagi không có tệp giấy phép.

## Nguồn và giới hạn

Hai bài của Anthropic và trang nhóm agent đọc ngày 27/12/2026. Phần hook dừng chỉ đọc được qua bản tóm tắt, nên mở tài liệu gốc trước khi viết hook. Mức tốn 5–10 lần là lời tác giả ADHD.

Chạy qua đêm: [mục 12 trang viết phần mềm](04-agent-code-chi-tiet.md#12-chạy-dài-không-có-người-nhìn). Xây agent cho sản phẩm: [trang 05](05-agent-chi-tiet.md). Chi tiết: [mục 03](../03-agentic-patterns-loops/README.md), [mục 01](../01-ai-coding-agents/README.md).
