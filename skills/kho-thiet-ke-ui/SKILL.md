---
name: kho-thiet-ke-ui
description: "Định hướng hình thức và rà soát thẩm mỹ cho giao diện: chọn bản sắc, bố cục, thang chữ, màu, mật độ, dựng design system và token, chuyển Figma thành màn hình đúng số đo. Dùng khi giao diện nhìn chung chung, giống AI làm, cần đẹp hơn, có bản sắc, làm lại landing hoặc dashboard cho dễ nhìn, viết DESIGN.md, dark mode bị bệt, màu lệch giữa các màn, nhận link Figma, nhờ chê thẳng một thiết kế. Số trên dashboard sai dùng kho-data; dựng theo ảnh chụp, chọn mẫu dùng kho-mau-ngon-ngu; lời bán hàng dùng kho-marketing-seo; form, tốc độ dùng kho-frontend; app dùng kho-mobile. Keywords: UI design, visual direction, AI slop, redesign, design tokens, DESIGN.md, Figma to code, dark mode, contrast."
---

# Thiết kế giao diện

Giao diện "AI làm" không phải vì xấu mà vì **chưa ai chọn**: mọi thứ đều là mặc định hợp lý. Chọn hướng trước, viết ra được, rồi mới chỉnh; bỏ bớt trang trí không thay được cho hướng.

## Chọn nhánh

| Tình huống | Làm |
|---|---|
| Màn mới, hoặc làm lại hẳn | Quy trình dưới, đọc [chọn hướng](references/chon-huong.md) |
| "Nhìn giống AI làm", "chỉnh cho đẹp hơn" mà vẫn giữ bản sắc | Bước 1, 2 rồi thẳng bước 5 theo thứ tự lượt trong [chọn hướng](references/chon-huong.md) |
| Chốt cỡ chữ, màu, khoảng cách, dark mode, chuyển động | [số đo](references/so-do.md) |
| Token, DESIGN.md, link Figma, đồng bộ Figma và mã | [hệ thiết kế và Figma](references/he-thiet-ke-va-figma.md) |
| Chỉ nhờ xem và chê | [thử và rà soát](references/thu-va-ra-soat.md), không sửa mã |

## Quy trình

1. **Gọi tên bề mặt.** Mỗi màn thuộc một loại: *thuyết phục* (landing), *thao tác* (dashboard, cài đặt), *đọc* (bài, tài liệu), *trải nghiệm* (portfolio, sự kiện). Xét theo màn, không theo ngành: dashboard của hãng thời trang vẫn là thao tác.
   Xong khi: viết được một câu "màn này cho ai, làm việc gì, thuộc loại nào".
2. **Chốt mức thay đổi.** *Tinh chỉnh*: giữ màu, chữ, logo, chỉ sửa chỗ sai. *Làm lại*: thay cả hệ, bản cũ chỉ là bằng chứng về nội dung. Trộn hai mức cho ra màn nửa cũ nửa mới. Màn đang ổn thì nói là ổn và không đổi.
   Xong khi: có danh sách thứ được giữ và thứ được đổi.
3. **Viết hướng rồi tự bác.** Theo khuôn trong [chọn hướng](references/chon-huong.md): sản phẩm, tính cách, thế giới tham chiếu, một điểm nhận ra, 4–6 màu có tên vai trò, kiểu chữ. Hỏi: đề bài khác cùng ngành có ra y hệt không? Có thì đổi và ghi đã đổi gì.
   Xong khi: thay tên sản phẩm khác vào thì hướng này **không** còn đúng.
4. **Dựng 3 phương án khác trục** cho một màn khó nhất, bằng nội dung thật: khác bố cục, mật độ hoặc kiểu chữ, không chỉ khác màu. Đưa từng bản ở cỡ thật cho người chọn, xóa hai bản kia.
   Xong khi: người quyết đã chọn một. Người giao đã nói tự quyết thì ghi lựa chọn kèm lý do loại hai bản kia.
5. **Sửa theo lượt, mỗi lượt một loại:** khoảng cách → màu → biểu tượng → câu chữ → chữ → bố cục → chi tiết → hình ảnh → chuyển động. Câu chữ đi trước cỡ chữ vì độ dài tiêu đề quyết định cỡ và chỗ.
   Xong khi: mỗi lượt có ảnh trước và sau ở 1440 và 390 px.
6. **Đo, đừng ước lượng.** `python3 scripts/tuong_phan.py "#6B7280 on #F9FAFB" "#fff on #16A34A:lon"` cho mọi cặp chữ và nền, gồm di chuột, đang chọn, chế độ tối. Trạng thái tắt được WCAG miễn: đo riêng để biết còn đọc được, không tính là trượt. Cỡ chữ và khoảng cách đọc từ giá trị computed trong trình duyệt.
   Xong khi: script thoát mã 0, hoặc cặp trượt đã đổi màu.
7. **Phá thử** bằng dữ liệu xấu nhất nhưng có thật theo [thử và rà soát](references/thu-va-ra-soat.md).
   Xong khi: bảng dữ liệu xấu chạy hết, không mất nội dung, không cuộn ngang ở 320 px.
8. **Ghi lại.** Luật rút ra sau mỗi lần người dùng sửa vào `DESIGN.md` kèm lý do; `AGENTS.md` hoặc `CLAUDE.md` trỏ tới tệp đó.
   Xong khi: màn kế tiếp dựng được từ `DESIGN.md` mà không hỏi lại.

## Bẫy

- Bỏ gradient tím rồi rơi vào mặc định mới: nền kem, serif tương phản cao, nhấn đất nung; gần đen với một màu neon; kiểu báo in kẻ mảnh; thẻ SaaS bóng xám. Đó cũng là dấu "chưa chọn".
- Thay trang trí này bằng trang trí khác (kính mờ, nhiễu hạt, bento) không phải là sửa.
- Nhãn chữ HOA nhỏ trên mọi tiêu đề, số 01/02/03 khi không có trình tự, thẻ lồng thẻ, vạch màu một cạnh hộp bo góc, chữ mono làm "vẻ kỹ thuật": xóa trước khi thêm bất cứ thứ gì.
- Mượn "thế giới" cho màn thao tác thì chỉ mượn chữ, màu, mật độ, một nét riêng. Dashboard hóa trang thành buồng lái hay terminal làm người dùng mất chỗ bấm.
- Từ trang tham chiếu chỉ lấy màu, chữ, bo góc, bóng. Chép cả mật độ của landing vào dashboard sẽ đẩy bảng xuống dưới nếp gấp.
- Phông hợp gu mà thiếu dấu tiếng Việt thì từng chữ rơi sang phông khác. Instrument Sans, Instrument Serif, DM Sans, Figtree, Poppins, Outfit **không** có bộ `vietnamese` trong danh mục Google Fonts (27/12/2026); Inter, Geist, Be Vietnam Pro, Newsreader, Fraunces, Bricolage Grotesque có.
- Hai dấu chồng ("Ế", "Ậ") bị cắt khi dòng quá chật đi kèm `overflow: hidden`, `line-clamp` hoặc `background-clip: text`. Cỡ dòng 1.02–1.08 mà các skill tiếng Anh khuyên cho tiêu đề lớn không dùng được cho tiếng Việt.
- Số liệu, logo khách, lời khen bịa để lấp chỗ. Để `[số phòng khám]` và báo người giao.
- `.section` và `.cta` cùng độ ưu tiên ghi đè padding của nhau: khoảng cách "đã đặt" nhưng không hiện. Tin giá trị computed.

## Kiểm trước khi báo xong

- [ ] Đã xem ảnh chụp thật ở 1440 và 390 px, sáng và tối, không suy từ mã.
- [ ] Đọc riêng các tiêu đề theo thứ tự vẫn hiểu trang nói gì.
- [ ] Bỏ hết bóng, gradient, hiệu ứng thì thứ bậc vẫn rõ.
- [ ] Mọi nút, ô tìm, tab nhìn thấy đều làm đúng điều nó hứa; không nút trang trí.
- [ ] Mọi cặp màu trừ trạng thái tắt đã qua script; trạng thái không chỉ phân biệt bằng màu.
- [ ] Đoạn thử `Nguyễn Ngọc Ểnh Ưỡng` không cắt dấu, không lẫn phông ở mọi cỡ tiêu đề.

## Cần người quyết

Hướng thị giác cuối cùng; đổi logo hoặc màu thương hiệu; dùng ảnh, logo khách, lời khen; mua phông; mọi con số chứng minh. Đẹp hay không là việc người duyệt, máy chỉ bắt được lỗi.

## Giao lại

Ảnh trước và sau, hướng đã chọn (5 dòng) và hai hướng đã loại, bảng cặp màu kèm tỷ lệ, `DESIGN.md` cập nhật, danh sách chỗ còn để trống chờ nội dung thật, điều chưa kiểm được.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
