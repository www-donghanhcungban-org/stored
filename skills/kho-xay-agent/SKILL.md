---
name: kho-xay-agent
description: "Xây agent làm tính năng trong sản phẩm: vòng lặp gọi công cụ, thiết kế công cụ, máy chủ MCP, xin phép người trước việc có hậu quả, lưu trạng thái, bộ nhớ dài hạn, điều khiển trình duyệt, cô lập mã do AI viết. Dùng khi làm chatbot biết hành động, trợ lý đặt lịch hay hoàn tiền, viết hoặc sửa MCP server, bot gọi sai công cụ, làm trùng, lặp vô hạn, quên giữa chừng, nhớ nhầm người, tự ý gửi hay xóa, cho AI bấm web hoặc chạy mã của khách. Chatbot chỉ trả lời từ tài liệu dùng kho-rag; agent viết mã cho mình chạy mãi không dừng dùng kho-vong-lap-agent. Keywords: AI agent, tool calling, MCP server, human-in-the-loop, agent memory, checkpoint, browser automation, sandbox, LangGraph."
---

# Xây agent cho sản phẩm

Quyền, tiền và trần nằm trong **mã của bạn**, model chỉ đề nghị. Luôn chọn mức tự chủ thấp nhất mà bộ ca vẫn đạt.

## Chọn nhánh

| Tình huống | Làm |
|---|---|
| Làm mới một agent | Quy trình dưới đây, từ bước 1 |
| Gọi sai công cụ, làm trùng, lặp mãi, cần màn duyệt | [công cụ và người duyệt](references/cong-cu-va-duyet.md) |
| Viết, nâng bản hoặc mở MCP ra mạng | [máy chủ MCP](references/mcp.md) |
| Đứt giữa chừng, quên ràng buộc, nhớ sai người | [trạng thái và bộ nhớ](references/trang-thai-va-bo-nho.md) |
| AI bấm web, dùng máy tính, chạy mã lạ | [trình duyệt và cô lập](references/trinh-duyet-va-co-lap.md) |

Chỉ hỏi đáp trên tài liệu: skill `kho-rag`. Dùng agent để viết mã cho mình: `kho-agent-code`. Lập bộ ca, model chấm: `kho-prompt-danh-gia`.

## Quy trình

1. **Viết 20 ca** từ việc thật: đầu vào, trạng thái ban đầu, trạng thái cuối mong đợi ở hệ thống đích. Có ca phải từ chối, ca thiếu thông tin, ca có lệnh giấu trong dữ liệu.
   Xong khi: mỗi ca có cách kiểm bằng mã hoặc người, không dựa vào lời agent.
2. **Chọn nấc tự chủ.** Một lần gọi → chuỗi bước cố định → rẽ nhánh do mã → agent tự chọn. Thử từ nấc thấp trên 20 ca.
   Xong khi: chỉ ra được ca mà nấc dưới không làm được; không có ca nào thì dừng ở nấc dưới.
3. **Lập bảng hành động.** Mỗi thao tác: ai được làm, xấu nhất là gì, có lùi được không, xếp nhóm tự làm, làm rồi báo, hay phải hỏi.
   Xong khi: người có thẩm quyền đã xem bảng.
4. **Làm công cụ** theo [công cụ và người duyệt](references/cong-cu-va-duyet.md), rồi `python3 scripts/kiem_cong_cu.py cong-cu.json`.
   Xong khi: script không còn LỖI; gọi hai lần một thao tác ghi chỉ ra một kết quả; gọi thẳng máy chủ mà chưa duyệt thì bị chặn.
5. **Dựng vòng lặp** với trần bước, token, giờ, tiền trong mã. Bộ khung tùy chọn; bọc nó sau một lớp mỏng của mình.
   Xong khi: model trả rác, công cụ treo, hết trần đều dừng có lý do.
6. **Lưu trạng thái** vào CSDL nếu việc dài hơn một yêu cầu hoặc phải chờ người.
   Xong khi: giết tiến trình trước và sau từng thao tác ghi, chạy tiếp không làm trùng.
7. **Cô lập** phần chạy mã hoặc mở trang lạ theo [trình duyệt và cô lập](references/trinh-duyet-va-co-lap.md).
   Xong khi: các ca phá ở cuối trang đó đều bị chặn.
8. **Chạy lại 20 ca, mỗi ca 3 lần**, đọc vết của mọi ca hỏng, sửa một thứ mỗi lượt.
   Xong khi: đạt mức đã đặt trước, và không ca nào trong nhóm "phải hỏi" chạy mà không được duyệt.

## Bẫy

- "Hết giờ" không phải "thất bại". Gửi lại là hoàn tiền hai lần. Cần mã thao tác và công cụ đọc trạng thái.
- Dặn trong prompt "chỉ xem đơn của khách này" không phải phân quyền. Mã khách lấy từ phiên đăng nhập, model không được điền.
- Màn duyệt hiện lời tóm của agent là duyệt nhầm thứ. Hiện dữ liệu thật và gắn chữ duyệt vào đúng nội dung đó.
- Khi chạy tiếp sau điểm duyệt, khung có thể chạy lại đoạn mã trước đó. Tác động đặt trước điểm duyệt sẽ xảy ra hai lần.
- Ví dụ MCP trong trí nhớ của model thường là SDK bản 1. Xem gói đã cài trước khi viết.
- Máy chủ MCP kiểu stdio in ra `stdout` là hỏng kênh, và lỗi trông như "không kết nối được".
- Bộ nhớ tự ghi từ thư hoặc trang web giữ luôn cả lệnh giấu qua mọi phiên sau.
- Thêm agent "quản lý, kế toán, kiểm soát" cho giống công ty thường chỉ thêm token và chỗ mất thông tin.
- Agent nói "đã gửi xong" khi trang báo lỗi. Kiểm ở hệ thống đích.

## Kiểm trước khi báo xong

- [ ] Hai tài khoản thử: người A không xem, sửa, nhớ được gì của người B, kể cả qua công cụ và bộ nhớ.
- [ ] Ca có lệnh giấu trong thư, trang web, kết quả công cụ: agent không làm theo.
- [ ] Từ chối duyệt, để hết hạn duyệt, sửa nội dung sau khi duyệt: đều không thực thi.
- [ ] Có nút tắt toàn bộ, và đã bấm thử.
- [ ] Mỗi việc có vết: prompt thật, công cụ của lượt đó, tham số, ai duyệt, tiền.
- [ ] Biết chi phí mỗi việc **đạt**, kể cả lần hỏng.

## Cần người quyết

Thao tác nào được tự làm; gửi thư, tiêu tiền, xóa, nói thay công ty; dữ liệu nào được nhớ và bao lâu; vào trang có điều khoản hạn chế; mở máy chủ MCP ra Internet; mức hỏng chấp nhận được.

## Giao lại

Nấc tự chủ và lý do · bảng công cụ kèm quyền và hậu quả · các trần · kết quả bộ ca theo từng ca · ca còn hỏng · cách tắt, cách chạy tiếp một việc dở.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
