# 05 · Xây agent theo từng loại việc

Ba hạng mục `agent-framework`, `protocol`, `browser-agent` cùng phần còn lại của nhóm (`personal-agent`, `agent-memory`, `llm-gateway`, `sandbox`) tách thành 16 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung và câu giao việc nằm ở [trang nhóm 05](05-xay-agent.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Công cụ là thứ nên thử trước; kho chưa cài chạy chúng.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Lõi | [1 Chọn mức tự chủ](#1-chọn-mức-tự-chủ) · [2 Vòng lặp và khung](#2-vòng-lặp-và-chọn-khung) · [3 Công cụ](#3-thiết-kế-công-cụ) · [4 Ngữ cảnh](#4-quản-ngữ-cảnh) · [5 Người duyệt](#5-người-duyệt-giữa-chừng) |
| Bền và rộng | [6 Lưu trạng thái, chạy dài](#6-lưu-trạng-thái-và-chạy-dài) · [7 Bộ nhớ](#7-bộ-nhớ-lâu-dài) · [8 Nhiều agent](#8-nhiều-agent) |
| Giao thức | [9 Viết máy chủ MCP](#9-viết-máy-chủ-mcp) · [10 MCP qua mạng](#10-mở-mcp-qua-mạng-và-cổng-chung) · [11 A2A, AG-UI](#11-nối-agent-với-agent-và-giao-diện) |
| Trình duyệt, máy tính | [12 Điều khiển trình duyệt](#12-điều-khiển-trình-duyệt) · [13 Điều khiển máy tính](#13-điều-khiển-máy-tính) |
| Hạ tầng | [14 Cô lập mã](#14-chạy-mã-do-ai-viết) · [15 Cổng model](#15-cổng-nhiều-model) · [16 Trợ lý cá nhân](#16-trợ-lý-cá-nhân-chạy-suốt) |

**Thứ tự cho dự án mới:** 1 → 3 → 2 → 5 → 14 → 4, kèm [bộ ca đánh giá](06-danh-gia-chi-tiet.md#7-đánh-giá-agent) ngay từ đầu. Nhiều agent, bộ nhớ và giao thức để sau.

## Lõi

### 1. Chọn mức tự chủ

1. **Chuẩn bị:** việc làm tay mất bao lâu, sai thì mất gì, có lùi được không.
2. **Bắt đầu từ:** thang bốn nấc: một lần gọi → chuỗi bước cố định → rẽ nhánh do mã quyết → agent tự chọn bước. [Tìm giải pháp đơn giản nhất](https://www.anthropic.com/engineering/building-effective-agents), chỉ lên nấc khi nấc dưới không đạt trên bộ ca.
3. **Làm:** thử nấc thấp nhất với 20 ca → ghi chỗ hỏng → lên một nấc → so chi phí và tỷ lệ xong.
4. **Đạt khi:** chỉ ra được ca cụ thể mà nấc dưới không làm được.
5. **Bàn giao:** bảng so các nấc, nấc được chọn.
6. **Theo dõi:** đường đi lặp lại nhiều thì hạ xuống thành chuỗi cố định.

**Hay hỏng:** dùng agent cho việc `if` là đủ; đo bằng bản demo.

### 2. Vòng lặp và chọn khung

1. **Chuẩn bị:** ngôn ngữ của nhóm; có cần dừng chờ người, chạy dài, nhiều nhà cung cấp không.
2. **Bắt đầu từ:** tự viết vòng lặp khoảng 100 dòng một lần để hiểu. Sau đó: [pydantic/pydantic-ai](../02-agent-frameworks/README.md#core-framework-semantics), [openai/openai-agents-python](../02-agent-frameworks/README.md#factory-framework-guardrail-boundaries-2026-11-04), [anthropics/claude-agent-sdk-python](../02-agent-frameworks/README.md#ch-claude-agent-sdk-python); TypeScript: [mastra-ai/mastra](../02-agent-frameworks/README.md#ch-mastra); luồng có trạng thái: [langchain-ai/langgraph](../02-agent-frameworks/README.md#core-framework-semantics).
3. **Làm:** trần bước, token, thời gian, tiền nằm trong **mã** → lỗi công cụ trả về cho model kèm cách sửa → phát hiện lặp cùng lời gọi → ghi vết mọi bước → bọc khung sau một lớp mỏng của mình.
4. **Đạt khi:** model trả rác, công cụ treo, hết trần: đều dừng sạch, có lý do.
5. **Bàn giao:** sơ đồ vòng lặp, các trần, điều kiện dừng.
6. **Theo dõi:** phân bố số bước, việc chạm trần.

**Hay hỏng:** chọn khung theo số sao; [microsoft/autogen](../02-agent-frameworks/README.md#ch-autogen) đã lưu trữ, không còn vá bảo mật, nên xem trạng thái trước khi chọn; khung che mất prompt thật gửi đi.

### 3. Thiết kế công cụ

1. **Chuẩn bị:** việc người dùng cần, không phải danh sách API.
2. **Bắt đầu từ:** 3–5 công cụ. [Nhiều công cụ hơn không phải lúc nào cũng tốt hơn](https://www.anthropic.com/engineering/writing-tools-for-agents).
3. **Làm:** tên và mô tả nói khi nào dùng, khi nào không → tham số có danh sách đóng, đơn vị rõ → kết quả ngắn, có phân trang, trả tên thay cho mã khó hiểu → lỗi nói cách sửa → công cụ ghi có xem trước và khóa chống trùng → quyền kiểm ở máy chủ theo **người dùng thật**.
4. **Đạt khi:** 20 ca chọn đúng công cụ; gọi hai lần không làm trùng; tham số bịa bị từ chối.
5. **Bàn giao:** bảng công cụ: quyền, hậu quả xấu nhất, có lùi được không.
6. **Theo dõi:** công cụ không ai gọi, lỗi tham số, cặp công cụ hay nhầm.

**Hay hỏng:** bê nguyên 80 điểm cuối; trả 5.000 dòng JSON; một công cụ `chay_sql` làm mọi thứ.

### 4. Quản ngữ cảnh

1. **Chuẩn bị:** xem ngữ cảnh thật ở bước thứ 30: phần nào còn dùng.
2. **Bắt đầu từ:** coi ngữ cảnh là [tài nguyên có hạn, càng thêm càng ít lợi](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).
3. **Làm:** đưa đường dẫn và để agent tự đọc khi cần → cắt kết quả công cụ cũ → tóm khi gần đầy, giữ quyết định, việc dở, tệp vừa dùng → ghi chú ra tệp → việc đọc rộng giao agent phụ, chỉ nhận [bản tóm 1.000–2.000 token](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) → phần đầu giữ nguyên để dùng cache.
4. **Đạt khi:** việc dài 100 bước vẫn nhớ ràng buộc nói ở bước 1.
5. **Bàn giao:** luật cắt, luật tóm, mẫu ghi chú.
6. **Theo dõi:** token mỗi việc, tỷ lệ trúng cache, lỗi sau khi tóm.

**Hay hỏng:** nhét cả tài liệu phòng khi cần; tóm mất điều cấm; đổi danh sách công cụ giữa chừng làm hỏng cache.

### 5. Người duyệt giữa chừng

1. **Chuẩn bị:** chia hành động ba nhóm: tự làm, làm rồi báo, phải hỏi.
2. **Bắt đầu từ:** mọi việc gửi ra ngoài, tiêu tiền, xóa đều phải hỏi. Đặc tả MCP cũng khuyên [luôn có người từ chối được lời gọi công cụ](https://modelcontextprotocol.io/specification/latest/server/tools).
3. **Làm:** màn duyệt hiện **dữ liệu thật sẽ gửi**, không hiện lời tóm của agent → duyệt đúng bản đó, đổi là duyệt lại → có hết hạn, có từ chối kèm lý do → ghi ai duyệt → nới dần theo số liệu.
4. **Đạt khi:** gọi thẳng máy chủ bỏ qua màn duyệt thì bị chặn; tắt máy lúc chờ rồi bật lại vẫn còn yêu cầu.
5. **Bàn giao:** bảng ba nhóm, người duyệt, thời hạn.
6. **Theo dõi:** duyệt trong 1 giây là dấu hiệu bấm cho xong.

**Hay hỏng:** hỏi quá nhiều nên người bấm bừa; nút "luôn cho phép" phủ quá rộng.

## Bền và rộng

### 6. Lưu trạng thái và chạy dài

1. **Chuẩn bị:** việc dài bao lâu, chết giữa chừng thì được làm lại bước nào.
2. **Bắt đầu từ:** lưu điểm dừng trong PostgreSQL. Với LangGraph, bộ lưu trong bộ nhớ [mất hết khi khởi động lại](https://docs.langchain.com/oss/python/langgraph/persistence); chạy nhiều ngày thì cân nhắc [temporalio/temporal](../21-autonomous-workflows/README.md#ch-temporal) hoặc [dbos-inc/dbos-transact-py](../21-autonomous-workflows/README.md#ch-dbos).
3. **Làm:** lưu sau mỗi bước → hành động có khóa chống trùng → việc nhiều phiên thì có danh sách việc, tệp tiến độ, kịch bản dựng môi trường, [mỗi phiên tiến một chút](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) → dọn điểm dừng cũ.
4. **Đạt khi:** giết tiến trình ở từng bước, chạy tiếp không gửi trùng.
5. **Bàn giao:** trạng thái gồm gì, cách chạy lại một việc.
6. **Theo dõi:** việc kẹt, dung lượng điểm dừng, phiên bản cũ còn chạy.

**Hay hỏng:** đổi mã khi còn việc dở của bản cũ; lưu khóa bí mật trong trạng thái; bước nửa chừng gửi email rồi mới lưu.

### 7. Bộ nhớ lâu dài

1. **Chuẩn bị:** ca cụ thể mà thiếu bộ nhớ thì hỏng; dữ liệu nào không được nhớ.
2. **Bắt đầu từ:** tệp Markdown hoặc bảng CSDL, tìm bằng từ khóa. Chưa đủ mới thử [mem0ai/mem0](../10-local-llm-rag-memory/README.md#ch-mem0), [getzep/graphiti](../10-local-llm-rag-memory/README.md#ch-graphiti-zep) hoặc [topoteretes/cognee](../10-local-llm-rag-memory/README.md#ch-cognee). Máy chủ Python của [letta-ai/letta](../10-local-llm-rag-memory/README.md#ch-letta) đã ngừng vá.
3. **Làm:** chỉ ghi điều đã xác nhận, kèm nguồn và ngày → điều mới thay điều cũ → tách theo người dùng ở tầng lưu → cho người xem, sửa, xóa → nội dung ngoài không được tự ghi vào bộ nhớ.
4. **Đạt khi:** bộ ca có bộ nhớ hơn không có; hỏi điều đã sửa thì trả bản mới; người A không thấy điều của B.
5. **Bàn giao:** loại điều được nhớ, thời hạn, cách xóa.
6. **Theo dõi:** ký ức sai, trùng, không bao giờ dùng.

**Hay hỏng:** nhớ hết; lời tiêm lệnh nằm lại trong bộ nhớ qua nhiều phiên; điểm chuẩn của nhà làm công cụ không giống việc của bạn.

### 8. Nhiều agent

1. **Chuẩn bị:** bằng chứng một agent đã tới giới hạn; việc chia được thành phần **độc lập**.
2. **Bắt đầu từ:** một agent chính, vài agent phụ chỉ đọc. Hợp với việc [song song nhiều, vượt một cửa sổ ngữ cảnh](https://www.anthropic.com/engineering/multi-agent-research-system); không hợp khi các phần phụ thuộc nhau.
3. **Làm:** giao mục tiêu, phạm vi, định dạng trả về, giới hạn → một nơi duy nhất ghi kết quả → agent chính kiểm mâu thuẫn → trần chung cho cả nhóm.
4. **Đạt khi:** hơn một agent trên cùng bộ ca, đủ bù chi phí. Theo Anthropic, hệ nhiều agent dùng [khoảng 15 lần token của trò chuyện thường](https://www.anthropic.com/engineering/multi-agent-research-system).
5. **Bàn giao:** vai trò, hợp đồng giữa các vai.
6. **Theo dõi:** việc làm trùng, chi phí theo vai.

**Hay hỏng:** "giám đốc, kế toán, lập trình viên" nói chuyện với nhau; hai agent cùng sửa một tệp; không ai chịu trách nhiệm kết quả cuối.

## Giao thức

### 9. Viết máy chủ MCP

1. **Chuẩn bị:** ai dùng, qua ứng dụng nào; có thật cần giao thức, hay một script là đủ.
2. **Bắt đầu từ:** [modelcontextprotocol/python-sdk](../04-protocols-standards/README.md#core-protocol-boundaries), [modelcontextprotocol/typescript-sdk](../04-protocols-standards/README.md#ch-mcp-typescript-sdk) hoặc [prefecthq/fastmcp](../04-protocols-standards/README.md#ch-fastmcp), chạy cục bộ, chỉ đọc. Bản đặc tả đọc được hôm nay là [2026-07-28](https://modelcontextprotocol.io/specification/latest).
3. **Làm:** 3–7 công cụ theo mục 3 → máy chủ **phải** [kiểm mọi đầu vào, kiểm quyền, giới hạn tần suất, làm sạch đầu ra](https://modelcontextprotocol.io/specification/latest/server/tools) → thử bằng [modelcontextprotocol/inspector](../04-protocols-standards/README.md#ch-mcp-inspector) → chạy [modelcontextprotocol/conformance](../04-protocols-standards/README.md#factory-protocol-conformance-evidence-2026-11-04) → ghim phiên bản đặc tả.
4. **Đạt khi:** chạy với hai ứng dụng khác nhau; đầu vào sai trả lỗi rõ; bộ kiểm hợp chuẩn đạt.
5. **Bàn giao:** cách cài, quyền từng công cụ, nhật ký.
6. **Theo dõi:** bản đặc tả mới, công cụ bị gọi sai.

**Hay hỏng:** ghi nhật ký ra đầu ra chuẩn làm hỏng kênh stdio; mô tả công cụ chứa hướng dẫn cho model như một prompt ẩn; tin chú thích "chỉ đọc" từ máy chủ lạ.

### 10. Mở MCP qua mạng và cổng chung

1. **Chuẩn bị:** ai đăng nhập, bằng gì; mỗi người được công cụ nào.
2. **Bắt đầu từ:** phần [cấp quyền của đặc tả](https://modelcontextprotocol.io/specification/latest/basic/authorization), dựa trên OAuth. Nhiều máy chủ: [agentgateway/agentgateway](../04-protocols-standards/README.md#core-protocol-boundaries), [docker/mcp-gateway](../04-protocols-standards/README.md#n2-docker-mcp-gateway-cli) hoặc [microsoft/mcp-gateway](../04-protocols-standards/README.md#n2-microsoft-mcp-gateway-k8s).
3. **Làm:** [không nhận token không được cấp cho chính máy chủ này](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices), không chuyển tiếp token → token không nằm trên URL → cổng trung gian hỏi đồng ý theo từng ứng dụng → danh sách công cụ được phép theo nhóm → giới hạn và ghi nhật ký.
4. **Đạt khi:** token của dịch vụ khác bị từ chối 401; người nhóm A không thấy công cụ nhóm B; thu quyền có hiệu lực ngay.
5. **Bàn giao:** bảng quyền, cách thu hồi.
6. **Theo dõi:** lời gọi bị từ chối, công cụ đổi mô tả.

**Hay hỏng:** mở cổng nội bộ ra Internet không đăng nhập; một khóa chung cho cả công ty; coi mã trạng thái là bằng chứng đăng nhập.

### 11. Nối agent với agent và giao diện

1. **Chuẩn bị:** hai bên có thật thuộc hai đội hoặc hai hãng không. Cùng một mã thì gọi hàm.
2. **Bắt đầu từ:** phân vai: [MCP nối agent với công cụ, A2A nối agent với agent](https://a2a-protocol.org/latest/), [AG-UI nối agent với người dùng](https://docs.ag-ui.com/introduction).
3. **Làm:** một việc hẹp giữa hai agent → mô tả năng lực, trạng thái việc, hủy, hết hạn → xác thực hai chiều → coi câu trả lời của agent kia là **dữ liệu ngoài** → kiểm bằng [a2aproject/a2a-tck](../04-protocols-standards/README.md#ch-a2a-tck), xem bằng [a2aproject/a2a-inspector](../04-protocols-standards/README.md#ch-a2a-inspector).
4. **Đạt khi:** bên kia chết hoặc trả rác thì bên này vẫn dừng đúng; thay một bên không phải sửa bên còn lại.
5. **Bàn giao:** hợp đồng, phiên bản, người liên hệ.
6. **Theo dõi:** việc treo, chi phí phát sinh từ bên kia.

**Hay hỏng:** thêm giao thức cho hai hàm trong cùng repo; tin lệnh nằm trong kết quả của agent lạ.

## Trình duyệt, máy tính

### 12. Điều khiển trình duyệt

1. **Chuẩn bị:** có API không, điều khoản trang có cho không; hồ sơ trình duyệt và tài khoản riêng.
2. **Bắt đầu từ:** đường đi cố định thì viết script [microsoft/playwright](../11-browser-computer-use-sandbox/README.md#playwright). Trang hay đổi: [browser-use/browser-use](../11-browser-computer-use-sandbox/README.md#ch-browser-use), [browserbase/stagehand](../11-browser-computer-use-sandbox/README.md#ch-stagehand), [microsoft/playwright-mcp](../11-browser-computer-use-sandbox/README.md#ch-playwright-mcp) hoặc [vercel-labs/agent-browser](../11-browser-computer-use-sandbox/README.md#ch-agent-browser).
3. **Làm:** đọc cây tiếp cận trước, ảnh sau → danh sách tên miền được vào → đường ổn định lưu lại thành script, chỉ gọi model khi script gãy → việc gửi đi phải duyệt → tệp phiên đăng nhập [có thể dùng để mạo danh](https://playwright.dev/docs/auth), nên giữ như mật khẩu.
4. **Đạt khi:** 20 lần đạt tỷ lệ đặt trước; trang chứa lệnh giấu không kéo được agent sang việc khác; kiểm kết quả ở **hệ thống đích**, không ở lời agent.
5. **Bàn giao:** luồng, tên miền, tài khoản, cách làm tay khi hỏng.
6. **Theo dõi:** tỷ lệ gãy, giá mỗi việc, dấu hiệu bị chặn.

**Hay hỏng:** dùng trình duyệt cá nhân đang đăng nhập mọi thứ; vượt CAPTCHA của nơi không cho phép; báo xong khi trang chưa lưu.

### 13. Điều khiển máy tính

1. **Chuẩn bị:** ứng dụng không có API, không có bản web, không có dòng lệnh. Còn đường khác thì đi đường khác.
2. **Bắt đầu từ:** [máy ảo hoặc container riêng, quyền tối thiểu](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool), ví dụ [trycua/cua](../11-browser-computer-use-sandbox/README.md#ch-cua). RPA có luật cố định: [robocorp/rpaframework](../21-autonomous-workflows/README.md#nt-rpaframework).
3. **Làm:** mạng theo danh sách cho phép → không đưa thông tin đăng nhập nhạy cảm → độ phân giải cố định → chụp lại sau mỗi hành động để kiểm → người xác nhận việc có hậu quả thật.
4. **Đạt khi:** cửa sổ bất ngờ bật lên thì dừng, không bấm bừa; làm lại được từ trạng thái sạch.
5. **Bàn giao:** ảnh máy, kịch bản, giới hạn.
6. **Theo dõi:** tỷ lệ xong, thời gian so với người.

**Hay hỏng:** chạy trên máy đang làm việc; bản cập nhật ứng dụng đổi vị trí nút; coi ảnh chụp là không chứa lệnh xấu.

## Hạ tầng

### 14. Chạy mã do AI viết

1. **Chuẩn bị:** mã của ai, xấu nhất là gì, cần mạng và tệp nào.
2. **Bắt đầu từ:** ở máy mình: [anthropics/sandbox-runtime](../11-browser-computer-use-sandbox/README.md#ch-sandbox-runtime) hoặc [containers/bubblewrap](../11-browser-computer-use-sandbox/README.md#factory-2026-11-04-bubblewrap). Nhiều người dùng: [gvisor/gvisor](../11-browser-computer-use-sandbox/README.md#anhkysuai-2026-11-23-identity-gvisor) hoặc máy ảo nhỏ [firecracker-microvm/firecracker](../11-browser-computer-use-sandbox/README.md#ch-firecracker) (công bố [khởi động dưới 125 ms](https://firecracker-microvm.github.io/)); dùng sẵn: [e2b-dev/E2B](../11-browser-computer-use-sandbox/README.md#ch-e2b) hoặc [opensandbox-group/OpenSandbox](../11-browser-computer-use-sandbox/README.md#ch-opensandbox). [daytonaio/daytona](../11-browser-computer-use-sandbox/README.md#ch-daytona) đã lưu trữ, đừng bắt đầu mới.
3. **Làm:** mỗi việc một môi trường, xong là hủy → mạng tắt mặc định → trần CPU, bộ nhớ, đĩa, thời gian → khóa bí mật không vào trong, gọi ngoài qua cổng trung gian → không gắn socket Docker.
4. **Đạt khi:** ca thử đọc tệp máy chủ, gọi địa chỉ nội bộ, ngốn bộ nhớ, sinh tiến trình vô hạn đều bị chặn.
5. **Bàn giao:** giới hạn, danh sách mạng, cách vá.
6. **Theo dõi:** môi trường không hủy, lần bị chặn, bản vá nhân.

**Hay hỏng:** container thường cho mã thù địch; gVisor [chậm với việc gọi hệ thống nhiều](https://gvisor.dev/docs/), không đo trước; dùng lại môi trường giữa hai khách.

### 15. Cổng nhiều model

1. **Chuẩn bị:** bao nhiêu ứng dụng, nhà cung cấp, ai trả tiền. Một ứng dụng một nhà thì chưa cần.
2. **Bắt đầu từ:** [BerriAI/litellm](../10-local-llm-rag-memory/README.md#ch-litellm) hoặc [Portkey-AI/gateway](../10-local-llm-rag-memory/README.md#ch-portkey-gateway) tự đặt, [khóa ảo, ngân sách, giới hạn theo nhóm](https://docs.litellm.ai/docs/).
3. **Làm:** khóa thật chỉ nằm ở cổng → mỗi ứng dụng một khóa ảo có trần → dự phòng sang model đã qua **bộ ca**, không phải model bất kỳ → thử lại có trần → che dữ liệu trong nhật ký → ghim phiên bản kèm mã băm, đọc thông báo bảo mật rồi mới nâng.
4. **Đạt khi:** nhà cung cấp chính chết thì vẫn chạy; vượt ngân sách thì dừng; cổng chết thì có đường thoát.
5. **Bàn giao:** bảng khóa, trần, luật chuyển.
6. **Theo dõi:** chi phí theo ứng dụng, độ trễ cổng thêm vào, cảnh báo bảo mật của chính cổng.

**Hay hỏng:** dùng dịch vụ "miễn phí" gom khóa người khác; dự phòng làm chất lượng rơi mà không ai biết; cổng thành điểm hỏng duy nhất; nâng vội trúng bản bị cài mã độc nên lộ mọi khóa: OSV ghi [LiteLLM 1.82.7, 1.82.8 và 1.107.0](https://osv.dev/vulnerability/MAL-2026-2144) trên PyPI, đã cài thì thu hồi và đổi hết khóa.

### 16. Trợ lý cá nhân chạy suốt

1. **Chuẩn bị:** 3 việc muốn nó làm; tài khoản **riêng** cho nó; máy hoặc container riêng.
2. **Bắt đầu từ:** [NousResearch/hermes-agent](../02-agent-frameworks/README.md#ch-hermes-agent), [HKUDS/nanobot](../02-agent-frameworks/README.md#ch-nanobot) hoặc [khoj-ai/khoj](../08-awesome-lists-learning/README.md#6c516-nền-tảng-ai-rag--workflow) ở chế độ chỉ đọc. [openclaw/openclaw](../02-agent-frameworks/README.md#ch-openclaw) mạnh nhưng quyền rộng, đọc phần bảo mật trước.
3. **Làm:** cắt một trong ba: dữ liệu riêng, nội dung lạ, đường gửi ra → chỉ nhận lệnh từ tài khoản của bạn → việc theo lịch có trần tiền → truy cập từ xa qua mạng riêng ảo, không mở cổng.
4. **Đạt khi:** gửi cho nó một email có lệnh giấu mà nó không làm theo; tắt được từ điện thoại trong 1 phút.
5. **Bàn giao:** danh sách quyền, khóa cần thu khi mất máy.
6. **Theo dõi:** nhật ký hằng tuần, chi phí, skill mới tự thêm.

**Hay hỏng:** cho toàn quyền hộp thư chính; cài skill cộng đồng chưa đọc; mở bảng điều khiển ra Internet.

**Cần người quyết:** quyền gửi thư, mua hàng, nói thay bạn.

## Nguồn và giới hạn

MCP, A2A, AG-UI, Anthropic, LangGraph, Playwright, gVisor, Firecracker, LiteLLM và bản ghi OSV đọc ngày 27/12/2026; trang điều khiển máy tính chỉ đọc nguyên văn phần đầu. Con số 15 lần token và 125 ms là công bố của chính nhà làm, chưa kiểm độc lập. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo. An toàn: [bảo mật mục 13–15](09-bao-mat-chi-tiet.md#13-ứng-dụng-llm-và-tiêm-lệnh). Chi tiết công cụ: [mục 02](../02-agent-frameworks/README.md), [mục 04](../04-protocols-standards/README.md), [mục 11](../11-browser-computer-use-sandbox/README.md).
