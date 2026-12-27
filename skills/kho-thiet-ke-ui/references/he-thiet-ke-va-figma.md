# Hệ thiết kế, DESIGN.md, Figma

## Khi nào tách hệ

Tách **sau** khi có 3 màn đạt. Trước đó mọi token đều là đoán. Bắt đầu bằng kiểm kê: đếm màu, cỡ chữ, bo góc, kiểu nút đang có trong mã; gộp về giá trị gần nhất, ghi số lần dùng.

## Token ba tầng

```text
gốc         xanh-600 = #1D4ED8        không component nào dùng trực tiếp
vai trò     nhan, nhan-khi-di-chuot   đổi sáng/tối và thương hiệu ở tầng này
component   nut-chinh-nen = {nhan}    chỉ tạo khi thật sự cần lệch
```

- Chế độ tối và thương hiệu thứ hai chỉ đổi tầng **vai trò**. Phải sửa tầng component để có chế độ tối nghĩa là đặt tên sai tầng.
- Tên theo ý nghĩa, không theo màu: `xanh-nut` thành vô nghĩa khi đổi thương hiệu.
- Tệp CSS của chế độ tối chỉ chứa phần **khác**; chép cả bộ thì hai bản lệch nhau dần.
- Định dạng trao đổi: DTCG (`$value`, `$type`).

## Một chiều đồng bộ

Chọn **một** nguồn thật, mã hoặc Figma, và ghi vào `DESIGN.md`. Bên kia được sinh ra và không sửa tay. Mặc định: mã là nguồn khi đội có người viết mã giữ hệ; Figma là nguồn khi nhà thiết kế đổi token hằng tuần. Đồng bộ hai chiều nghe tiện nhưng khi lệch không ai biết bên nào đúng.

CI: sinh lại tệp token rồi `git diff --exit-code`. Có khác biệt là có người sửa tay bản sinh ra. Bước kiểm bị bỏ qua phải báo là *bỏ qua*, không tính là đạt.

## DESIGN.md

Tệp ngắn mà người và agent cùng đọc. Mục nên có:

1. Hướng 5 dòng và ảnh màn chuẩn.
2. Token vai trò kèm giá trị sáng, tối.
3. Thang chữ, khoảng cách, bo góc.
4. 8–12 component: khi nào dùng, khi nào **không**, trạng thái.
5. **Luật học được**: mỗi dòng một luật, kèm lý do và ngày. Ví dụ: "Số tiền không bao giờ bị cắt bằng dấu ba chấm, vì 1.250.000 thành 1.250… đã gây chuyển nhầm."

Mỗi lần người dùng sửa kết quả của bạn: hỏi luật chung đằng sau là gì, thêm một dòng. Luật bắt được bằng máy (màu lẻ, cỡ lẻ) thì chuyển thành lint và xóa khỏi tệp. `AGENTS.md`/`CLAUDE.md` phải trỏ tới `DESIGN.md`, nếu không agent sẽ không mở.

Lấy hệ từ trang có sẵn: đọc biến CSS, cấu hình Tailwind, giá trị computed của 5–10 phần tử tiêu biểu. Đếm tần suất để phân biệt giá trị thật với giá trị lẻ. Chỉ đo từ ảnh khi không có mã, và ghi "đo từ ảnh, sai số ±1–2 px".

## Từ Figma sang mã

Lỗi phổ biến nhất là "làm cho chạy trước, giống sau": bố cục sai từ đầu thì chỉnh từng px không cứu được.

1. **Đọc đúng node.** Liên kết phải có `node-id`; dạng `1-2` trên URL là `1:2` khi gọi công cụ. Liên kết nhánh dùng mã nhánh làm khóa tệp. Không có `node-id` thì hỏi lại đúng khung nào, đừng đoán từ trang đầu.
2. **Thu trước khi viết mã:** ngữ cảnh thiết kế (`get_design_context`) **và** ảnh chụp (`get_screenshot`) của cùng node. Phản hồi quá lớn thì chia theo node con. Tên công cụ có thể khác theo máy chủ MCP; liệt kê công cụ trước.
3. **Lập hai bảng:**
   - số đo px → token gần nhất của dự án, đánh dấu chỗ lệch;
   - node → component có sẵn trong repo.
4. **Viết bằng component của repo.** Mã React/Tailwind mà MCP trả về là mô tả, không dán vào. Logo, minh họa thì tải tệp gốc, không vẽ lại bằng SVG tự chế.
5. **So cùng điều kiện:** cùng chế độ sáng hoặc tối trước tiên, rồi cùng bề rộng, cùng nội dung. So bản tối với thiết kế sáng sẽ "sửa" sai cả chục chỗ.
6. **Chấm từng hàng**, không chấm "nhìn giống":

| Hàng | Đạt khi |
|---|---|
| Cấu trúc | cùng thứ tự khối, cùng cách co giãn |
| Component | dùng component có sẵn, đúng biến thể |
| Chữ | cỡ, độ đậm, cao dòng lệch ≤ 1 px |
| Khoảng cách | khớp token, chỗ lệch có ghi chú |
| Tài sản | đúng tệp gốc, không méo |
| Điều khiển | có focus, di chuột, tắt dù Figma không vẽ |

Figma thường thiếu: bề rộng trung gian, chữ dài, rỗng, lỗi, focus. Tự bổ sung theo hệ và **liệt kê** cho nhà thiết kế duyệt.

### Từ mã sang Figma

Ba bộ biến: gốc, vai trò, component, nối bằng alias; sáng/tối và thương hiệu là **chế độ** (modes) của bộ vai trò, không phải bộ riêng. Component property trong Figma đặt tên trùng prop trong mã, để ghép được về sau.

## Chọn nền component

- React muốn sở hữu mã: shadcn/ui trên Base UI hoặc Radix. Nội bộ cần đủ sẵn: Ant Design, Mantine.
- Chọn **một** cho mỗi loại hành vi. Hai thư viện hộp thoại trong một app thì focus và lớp phủ đánh nhau.
- Để mặc định của thư viện là quyết định vô hình: đổi ít nhất bo góc, thang chữ, màu trung tính trước khi dựng màn đầu.
