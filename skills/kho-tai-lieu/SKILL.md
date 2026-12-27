---
name: kho-tai-lieu
description: "Viết, sửa và giữ đúng tài liệu: README, hướng dẫn, tra cứu API, ghi quyết định, nhật ký thay đổi, trang tài liệu, sơ đồ, slide, PDF xuất hàng loạt. Dùng khi muốn viết README, viết hướng dẫn sử dụng, tài liệu đã cũ hay sai lệnh, người đọc vẫn hỏi lại, cần vẽ sơ đồ, soạn đề xuất hoặc đặc tả để người khác duyệt, làm slide. Báo cáo tiến độ tuần, tháng cho sếp dùng kho-du-an-ho-tro; AGENTS.md, CLAUDE.md, SKILL.md dùng kho-agent-code; bài bán hàng dùng kho-marketing-seo. Keywords: documentation, README, Diataxis, ADR, changelog, docs drift, diagram, Mermaid, slides, proposal, technical writing."
---

# Tài liệu

Một trang trả lời **một câu hỏi của một người đọc**, và mỗi sự thật chỉ có **một nhà**; chỗ khác trỏ về đó.

## Chọn nhánh

| Tình huống | Làm |
|---|---|
| Viết mới một trang | Quy trình dưới đây; khuôn từng loại ở [khuôn trang](references/khuon-trang.md) |
| Nhiều tài liệu cũ, không biết trang nào còn đúng | [giữ cho đúng](references/giu-cho-dung.md) trước, viết sau |
| Đề xuất, đặc tả cần người khác duyệt | Bước 1 → hỏi cho đủ bối cảnh → bước 6 (người đọc thử) là bắt buộc |
| Báo cáo tiến độ tuần, tháng cho sếp | Skill `kho-du-an-ho-tro` |
| Sơ đồ, slide | [hình và trình chiếu](references/hinh-va-trinh-chieu.md) |
| Tài liệu cho agent (`AGENTS.md`, skill) | Skill `kho-agent-code`; không có thì [khuôn trang](references/khuon-trang.md#cho-agent-đọc) |

## Quy trình

1. **Chốt người đọc.** Viết một câu: "Sau khi đọc, *ai* làm được *gì*". Đoán ba điều họ đã biết.
   Xong khi: câu đó loại được ít nhất một nội dung bạn định viết.
2. **Chọn đúng một kiểu.** Học (bài học), làm (hướng dẫn), tra (tham chiếu), hiểu (giải thích). Trang đang lẫn hai kiểu thì tách rồi liên kết.
   Xong khi: nói được kiểu của trang bằng một từ.
3. **Đọc nguồn thật.** Mã, test, `--help`, cấu hình; không viết từ tên hàm. Test cho biết ca biên mà mã không nói. Ghi mỗi khẳng định dựa vào tệp nào.
   Xong khi: mọi lệnh, cờ, giá trị mặc định đều có nơi xuất phát.
4. **Viết theo khuôn.** Kết quả trước, điều kiện và giới hạn ngay sau, rồi mới tới bước. Cảnh báo đặt **trước** bước nguy hiểm. Có phần "khi hỏng": báo lỗi nguyên văn, nguyên nhân, làm gì.
   Xong khi: đọc riêng các tiêu đề cũng hiểu được trang.
5. **Chạy mọi lệnh như một người lạ.** Thư mục trống, máy sạch, chép nguyên khối, theo đúng thứ tự.
   Xong khi: kết quả in ra khớp phần "sẽ thấy". Lệnh nào không chạy được ở đây thì ghi rõ "chưa chạy".
6. **Cho người chưa biết gì đọc thử.** Viết 5–10 câu người đọc sẽ hỏi. Mở phiên mới hoặc agent con chỉ có tài liệu, không có cuộc trò chuyện này, bắt trả lời và chỉ ra chỗ mơ hồ.
   Xong khi: trả lời đúng mọi câu; câu sai thì sửa trang, không sửa câu hỏi.
7. **Gắn hàng rào chống cũ.** Theo [giữ cho đúng](references/giu-cho-dung.md): ví dụ được biên dịch hoặc chạy trong CI, liên kết được kiểm, tài liệu đổi cùng PR với mã.
   Xong khi: cố ý làm hỏng một ví dụ và một liên kết thì CI đỏ.

## Bẫy

- AI hay viết "thư viện mạnh mẽ, dễ dùng" ở câu đầu. Câu đầu phải nói nó làm gì cho ai và **không** làm gì.
- Ví dụ `foo`, `test123` không ai chép được. Dùng dữ liệu trông thật và in kèm kết quả.
- "Mới", "gần đây", "hiện tại", "sắp có" thành sai mà không ai biết. Ghi phiên bản hoặc ngày.
- "Đơn giản chỉ cần" làm người đang kẹt thấy mình kém. Bỏ hẳn.
- Hai từ cho một khái niệm ("dự án" rồi "không gian làm việc") khiến người đọc tưởng hai thứ. Dùng đúng chữ trên nút bấm.
- Chi tiết bên trong (tên hàng đợi, CSDL) lọt vào tài liệu người dùng. Giữ lại chỉ khi thiếu nó họ sẽ bất ngờ hoặc chọn sai: giới hạn tần suất, chạy ngoại tuyến, xung đột, cái gì mất khi gỡ.
- Số đếm trong tài liệu ("có 42 lệnh") sai ngay lần thêm kế tiếp. Ghi lệnh sinh ra con số, hoặc bỏ số.
- Đọc `git log` trên bản clone nông để kết luận trang còn mới là sai: ở ranh giới, mọi tệp trông như cùng đổi một lần. Commit chỉ đổi tên hay sửa lỗi gõ cũng không làm trang đúng lại.

## Kiểm trước khi báo xong

- [ ] Một trang một kiểu, một đường đi chính; cách khác để cuối hoặc bỏ.
- [ ] Mọi lệnh đã chạy, hoặc đánh dấu chưa chạy.
- [ ] Có phần khi hỏng và phần giới hạn.
- [ ] Người đọc thử (phiên mới) trả lời đúng bộ câu hỏi.
- [ ] Tệp nguồn của hình nằm cạnh ảnh; hình có mô tả bằng chữ.
- [ ] Trang mới đi tới được từ trang chính trong hai lần bấm.

## Cần người quyết

Công khai tài liệu nội bộ; cam kết ngày ra mắt hay mức hỗ trợ; giá trị pháp lý của chữ ký, điều khoản; xóa trang mà người khác đang trỏ tới.

## Giao lại

Đường dẫn trang, câu "ai làm được gì", kết quả đọc thử (câu nào từng sai), lệnh chưa chạy được, và chỗ nào phải sửa khi mã đổi.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
