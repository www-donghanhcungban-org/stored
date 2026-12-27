# 05 · Xây agent, giao thức và bộ nhớ

**Đích:** agent làm xong việc thật với tỷ lệ biết trước, chi phí biết trước, và không thể gây hại quá mức đã cho phép kể cả khi model bị lừa.

Gồm các hạng mục: `agent-framework`, `personal-agent`, `autonomous-agent-history`, `protocol`, `agent-memory`, `llm-gateway`, `browser-agent`, `sandbox`, `remote-access`.

> Làm một việc cụ thể: xem [xây agent theo 16 loại việc](05-agent-chi-tiet.md) (công cụ, MCP, bộ nhớ, trình duyệt, cô lập mã); [vòng lặp agent theo 12 loại việc](04-vong-lap-chi-tiet.md) (điều kiện dừng, kế hoạch trên đĩa, chọn công cụ trả phí); [ứng dụng máy tính và truy cập từ xa theo 16 loại việc](17-ung-dung-chi-tiet.md) (chụp màn hình, mật khẩu, đồng bộ, điều khiển máy, trang chủ dịch vụ).

## Thế nào là đạt

| Kiểm | Ngưỡng | Cách đo | Căn cứ |
|---|---|---|---|
| Xong việc ổn định | Đo cả pass@k (ít nhất một lần đúng) và pass^k (đúng cả k lần) | Chạy lặp trên bộ ca thật | [Anthropic, evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) |
| Chi phí | Có trần token, số bước, thời gian cho mỗi việc | Bộ đếm trong mã, không phải lời dặn | Đề xuất |
| Quyền | Mỗi công cụ có quyền nhỏ nhất; hành động không lùi được phải có người duyệt | Thử gọi vượt quyền, phải bị từ chối ở phía máy chủ | [OWASP, Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) |
| Chịu nội dung xấu | Lệnh giấu trong web, email, tài liệu không làm agent vượt quyền | Bộ ca tiêm lệnh, chạy ở mỗi lần đổi | [OWASP, LLM Top 10](https://genai.owasp.org/llm-top-10/) |
| Phục hồi | Chết giữa chừng, chạy tiếp mà không làm trùng việc | Tắt tiến trình ở từng bước | [Nhóm 12](12-tu-dong-hoa.md) |

## Làm theo thứ tự

1. **Hỏi xem có cần agent không.** Thử theo thang: một lần gọi model → chuỗi bước cố định trong mã → agent tự chọn bước. Dừng ở nấc đầu tiên đạt yêu cầu. Anthropic cũng khuyên [tìm giải pháp đơn giản nhất, chỉ thêm phức tạp khi cần](https://www.anthropic.com/engineering/building-effective-agents).
2. **Gom 20–50 việc thật** làm bộ ca, gồm cả ca agent **không nên** làm.
3. **Thiết kế công cụ như thiết kế nút bấm.** Ít công cụ, tên rõ, tham số khó dùng sai, lỗi trả về nói cách sửa, kết quả có phân trang và cắt bớt. [Nhiều công cụ hơn không phải lúc nào cũng tốt hơn](https://www.anthropic.com/engineering/writing-tools-for-agents).
4. **Dựng vòng lặp tối thiểu:** một agent, một model, ghi lại mọi bước.
5. **Đọc bản ghi các lần hỏng.** Phân loại: thiếu ngữ cảnh, công cụ khó dùng, model yếu hay đề bài mơ hồ. Sửa đúng loại.
6. **Khóa biên an toàn trong mã.** Danh sách cho phép, sandbox, mạng chặn mặc định, khóa bí mật không đi vào ngữ cảnh.
7. **Thêm bộ nhớ, nhiều agent, giao thức** chỉ khi bộ ca cho thấy lợi ích rõ. Mỗi lần thêm một thứ rồi đo lại.
8. **Phát hành hẹp.** Cho đề xuất trước, cho tự làm sau, mở quyền theo tỷ lệ đúng đã đo.

### Quy tắc bộ ba nguy hiểm

Simon Willison gọi đây là "lethal trifecta". Một agent có đồng thời (1) dữ liệu riêng, (2) nội dung từ người lạ và (3) đường gửi ra ngoài thì có thể bị lừa làm lộ dữ liệu. Phải cắt ít nhất một trong ba, không trông vào lời dặn trong prompt.

### Bộ nhớ

Chỉ lưu điều đã xác nhận, kèm nguồn và ngày. Có cách sửa, xóa và hết hạn. Tách theo người dùng ở tầng lưu trữ. Tệp Markdown trong git thường đủ cho nhóm nhỏ.

## Công cụ tối thiểu

| Cần | Chọn | Ghi chú |
|---|---|---|
| Khung có kiểu dữ liệu chặt | [pydantic/pydantic-ai](../02-agent-frameworks/README.md#core-framework-semantics) | Bắt đầu ở đây nếu dùng Python |
| Luồng có trạng thái, dừng chờ người | [langchain-ai/langgraph](../02-agent-frameworks/README.md#core-framework-semantics) | Mã trước điểm dừng có thể chạy lại, phải chống trùng |
| Máy chủ MCP | [modelcontextprotocol/python-sdk](../04-protocols-standards/README.md#core-protocol-boundaries) + [modelcontextprotocol/conformance](../04-protocols-standards/README.md#factory-protocol-conformance-evidence-2026-11-04) | Ghim phiên bản đặc tả |
| Cổng kiểm soát công cụ | [agentgateway/agentgateway](../04-protocols-standards/README.md#core-protocol-boundaries) | Khi nhiều người dùng chung |
| Cổng nhiều model | [BerriAI/litellm](../10-local-llm-rag-memory/README.md#ch-litellm) | Giữ khóa, đặt ngân sách; là nơi tập trung rủi ro nên ghim phiên bản kèm mã băm, đọc thông báo bảo mật rồi mới nâng: OSV ghi [mã độc trong bản 1.82.7, 1.82.8 và 1.107.0](https://osv.dev/vulnerability/MAL-2026-2144) trên PyPI |
| Trình duyệt | [browser-use/browser-use](../11-browser-computer-use-sandbox/README.md#ch-browser-use) hoặc [microsoft/playwright-mcp](../11-browser-computer-use-sandbox/README.md#ch-playwright-mcp) | Dùng hồ sơ riêng, không dùng phiên đăng nhập cá nhân |
| Cô lập | [anthropics/sandbox-runtime](../11-browser-computer-use-sandbox/README.md#ch-sandbox-runtime), [e2b-dev/E2B](../11-browser-computer-use-sandbox/README.md#ch-e2b) | Container thường không đủ cho mã thù địch |
| Bộ nhớ | [akitaonrails/ai-memory](../10-local-llm-rag-memory/README.md#6h-hồ-sơ-akitaonrailsai-memory-bộ-nhớ-dài-hạn-dùng-chung-cho-20-coding-agent-wiki-markdown-trong-git-mặc-định-không-gọi-llm-ảnh-readme-người-dùng-gửi-đọc-mã-8112026) | |

## Sai hay gặp

- Dựng năm agent trò chuyện với nhau trước khi một agent làm được việc.
- Đặt luật an toàn trong prompt rồi coi là đã chặn.
- Cho API nội bộ nguyên xi làm công cụ, trả về hàng nghìn dòng JSON.
- Mở điều khiển từ xa ở `0.0.0.0` không đăng nhập.
- Chỉ đo lần chạy đẹp nhất.

## Câu giao việc

> Việc cần tự động: [mô tả], hiện làm tay mất [phút]. Trước hết cho biết có cần agent không, hay một chuỗi bước cố định là đủ. Nếu cần: thiết kế tối đa 5 công cụ, nêu quyền và hậu quả xấu nhất của từng cái, chỗ nào phải có người duyệt. Viết 20 ca kiểm từ dữ liệu trong `[thư mục]`, có 5 ca phải từ chối. Chạy mỗi ca 5 lần, báo pass@5, pass^5 và chi phí trung bình.

## Nguồn và giới hạn

Bốn bài của Anthropic và trang OWASP Authorization đọc ngày 27/12/2026; bản ghi OSV về LiteLLM đọc cùng ngày. Các bài của Anthropic là khuyến nghị của một nhà cung cấp, không phải chuẩn. Phiên bản giao thức: [STANDARDS](../STANDARDS.md#ai-agent-giao-thức-và-định-danh). Chi tiết: [mục 02](../02-agent-frameworks/README.md), [mục 04](../04-protocols-standards/README.md), [mục 12](../12-ai-security-guardrails/README.md).
