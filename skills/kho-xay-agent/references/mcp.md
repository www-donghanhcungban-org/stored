# Máy chủ MCP

## Có cần không

Cần khi **ứng dụng khác** (của người khác, hoặc nhiều ứng dụng) phải dùng công cụ của bạn. Agent và công cụ cùng một mã thì gọi hàm. Chỉ mình bạn dùng trên máy: một script dòng lệnh thường đủ.

## Chọn bản SDK trước khi viết

Phần lớn ví dụ trên mạng và trí nhớ của model là **bản 1**. Bản TypeScript ổn định hiện nay là bản 2 (theo mcp-builder, đọc 27/12/2026):

| Bản 1, chỉ còn vá lỗi | Bản 2 |
|---|---|
| gói `@modelcontextprotocol/sdk` | `@modelcontextprotocol/server`, thêm `/express`, `/node` khi chạy HTTP |
| `server.tool(...)` | `server.registerTool(tên, {title, description, inputSchema, annotations}, hàm)` |
| `inputSchema: { q: z.string() }` | `z.object({...})`, hoặc `z.strictObject({...})` để từ chối tham số lạ |
| `zod` 3 | `zod` từ 4.2, `import * as z from "zod/v4"` |
| `new StdioServerTransport()` rồi `connect` | `serveStdio(createServer)` |
| `StreamableHTTPServerTransport` cho từng yêu cầu | `createMcpHandler(createServer)` |

Dự án đang ở bản 1 thì giữ, báo người dùng, chỉ chuyển khi họ đồng ý: `npx @modelcontextprotocol/codemod@latest v1-to-v2 .` rồi `grep -rn '@mcp-codemod-error' .`. Không trộn hai bản. Python: mở README của `python-sdk` đúng phiên bản đã cài, vì tên lớp cũng đổi theo bản.

## Khung tối thiểu (TypeScript, bản 2)

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import * as z from "zod/v4";

function createServer(): McpServer {
  const server = new McpServer({ name: "kho-hang-mcp-server", version: "1.0.0" });
  server.registerTool("khohang_tim_don", {
    title: "Tìm đơn",
    description: "Tìm đơn theo mã hoặc tên khách. Trả một trang; còn nữa thì có next_offset. Đã có mã đơn thì dùng khohang_xem_don.",
    inputSchema: z.strictObject({
      tu_khoa: z.string().min(2).max(200).describe("Mã đơn hoặc tên khách"),
      limit: z.number().int().min(1).max(100).default(20).describe("Số đơn tối đa"),
      offset: z.number().int().min(0).default(0).describe("Bỏ qua bao nhiêu đơn"),
    }),
    annotations: { readOnlyHint: true, openWorldHint: true },
  }, async (vao, ctx) => ({ content: [{ type: "text", text: await timDon(vao, ctx.mcpReq.signal) }] }));
  return server;
}
serveStdio(createServer);
```

- `createServer` trả **máy chủ mới** mỗi lần. Dùng chung một bản thì thử tay vẫn chạy, tới lúc hai yêu cầu đến cùng lúc mới lỗi `-32603`. Kết nối DB, bộ gọi API để ở ngoài hàm.
- stdio: `stdout` là kênh giao thức. Một `console.log` hay `print` là hỏng. Ghi log ra `stderr`.
- Truyền `ctx.mcpReq.signal` xuống lời gọi API và đặt hạn 30 giây, để hủy là hủy thật.

## Hai loại lỗi

Lỗi **công cụ** (`isError: true`) thì model đọc được và sửa. Lỗi **giao thức** chỉ ứng dụng thấy. Lỗi người dùng sửa được phải đi đường thứ nhất, kèm cách sửa: "Không thấy đơn O9. Dùng khohang_tim_don để lấy mã đúng".

`outputSchema`: chỉ khai khi công cụ **luôn** trả JSON; khai rồi mà thiếu `structuredContent` khớp thì SDK thay kết quả bằng lỗi. Có `structuredContent` thì cũng nên để cùng dữ liệu đó dạng JSON trong phần chữ, cho ứng dụng cũ.

Chú thích như `readOnlyHint` là gợi ý, không phải bảo đảm. Bên gọi không được dựa vào chú thích của máy chủ lạ để bỏ bước hỏi. Mặc định của đặc tả là coi như có thể phá hủy.

## Mở ra mạng

- Bộ xử lý HTTP **không tự kiểm token**. Mọi máy chủ ra ngoài localhost phải có lớp xác thực phía trước (`requireBearerAuth` của `@modelcontextprotocol/express` **từ 2.0.2**, nâng cùng lúc với `/server`, với `expectedResource` là địa chỉ của chính máy chủ này). Bản 2.0.1 bỏ qua tùy chọn đó: TypeScript báo lỗi kiểu, còn chạy bỏ kiểm kiểu thì token của dịch vụ khác vẫn lọt. Bộ xác minh phải điền `AuthInfo.resource` từ claim `aud`.
- Từ chối token cấp cho dịch vụ khác. Không chuyển tiếp token của người dùng sang API phía sau; dùng thông tin riêng cho chặng đó.
- Quyền kiểm ở từng công cụ theo người dùng thật, không chỉ ở cửa.
- Chạy cục bộ qua HTTP: gắn `127.0.0.1`, kiểm `Host` và `Origin`. Trang web lạ có thể gọi vào localhost của bạn. `createMcpExpressApp()` làm việc này; khi mở mọi địa chỉ phải tự khai `allowedHosts`.
- Dùng Streamable HTTP. SSE đã cũ.

## Dùng máy chủ của người khác

Mô tả công cụ là chữ do họ viết và đi thẳng vào ngữ cảnh. Ghim phiên bản, lưu bản danh sách công cụ đã duyệt, báo khi mô tả đổi. Hai máy chủ cùng có `search`: xem tên thật mà ứng dụng đưa cho model, và thử xem lời gọi tới đâu.

## Thử

1. Script tự kiểm mở máy chủ **đã build** như một khách: liệt kê công cụ, gọi thật vài cái chỉ đọc, gửi một đầu vào sai và mong nhận `isError`. Tiến trình con không thừa hưởng biến môi trường, phải truyền rõ.
2. Xem tay: `npx @modelcontextprotocol/inspector node dist/index.js`.
3. Hai yêu cầu cùng lúc; hủy giữa chừng; token của dịch vụ khác phải nhận 401.
4. Bộ 10 câu hỏi thật, chỉ đọc, cần nhiều lần gọi, có một đáp án so chữ được và **không đổi theo thời gian** (hỏi về việc đã đóng). Chạy bằng model chỉ có máy chủ này, không thấy mã nguồn.
