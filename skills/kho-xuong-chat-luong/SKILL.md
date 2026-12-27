---
name: kho-xuong-chat-luong
description: "Làm chất lượng ở xưởng: kế hoạch kiểm soát, hiệu chuẩn, kiểm hệ đo MSA, biểu đồ kiểm soát SPC, Cp và Cpk, lấy mẫu nhận hàng, hàng không phù hợp, 8D, truy xuất, OEE, bảo trì, hồ sơ ISO 9001. Dùng khi cần biết quá trình có ổn định hay đạt năng lực không, Cpk đẹp mà khách vẫn trả hàng, số đo hai người khác nhau, lỗi trên hàng lặp lại sau khi đã khắc phục, chia lô nhận hay trả, tính OEE, chuẩn bị đánh giá. Dựng camera hoặc model nhận ra hàng lỗi dùng kho-am-thanh-hinh-anh; bản vẽ, đồ gá dùng kho-cad-ban-do. Keywords: SPC, control chart, I-MR, Western Electric, Cpk, Ppk, Gage R&R, MSA, AQL, 8D, CAPA, traceability, OEE, ISO 9001."
---

# Chất lượng và vận hành xưởng

Con số sau chỉ đúng khi con số trước đúng: **đặc tính tới hạn → dụng cụ còn hạn → hệ đo tin được → quá trình ổn định → năng lực**. Ai hỏi Cpk thì đi ngược chuỗi này trước khi tính.

## Chọn nhánh

| Tình huống | Làm |
|---|---|
| Hai người đo ra khác nhau, dụng cụ nghi sai, so với chuẩn | [đo lường](references/do-luong.md) |
| Vẽ biểu đồ, chọn luật báo, tính Cp, Cpk, lấy mẫu lô | [SPC và năng lực](references/spc-nang-luc.md) |
| Hàng lỗi, 8D, thu hồi, truy xuất, hồ sơ ISO, hồ sơ hàn | [khắc phục và truy xuất](references/khac-phuc-truy-xuat.md) |
| Dừng máy, OEE, bảo trì, thử đổi thông số máy | [thiết bị và thử nghiệm](references/thiet-bi-thu-nghiem.md) |
| Đã có cột số theo thời gian, cần giới hạn và chỉ số | `python3 -I scripts/spc.py --help` |

## Quy trình

1. **Chốt câu hỏi và đặc tính.** Đặc tính nào, dung sai lấy từ bản vẽ hay hợp đồng nào, quyết định gì đổi theo kết quả. Có người bị thương nếu sai thì xem mục *Cần người quyết* ngay.
   Xong khi: một dòng `công đoạn · đặc tính · dung sai · dụng cụ · tần suất · làm gì khi lệch`.
2. **Tin được phép đo.** Dụng cụ còn hạn, đọc giấy hiệu chuẩn, chạy kiểm hệ đo theo [đo lường](references/do-luong.md).
   Xong khi: có %GRR trên dao động quá trình **và** trên dung sai, kèm số bậc phân biệt. Không đạt thì sửa cách đo, chưa đi tiếp.
3. **Lấy số theo thứ tự thời gian**, giữ riêng từng máy, khuôn, lòng khuôn, ca. Ghi sự kiện: đổi dao, đổi lô, đổi người.
   Xong khi: mỗi số có thời điểm và nguồn, không số nào bị bỏ mà thiếu lý do ghi lại.
4. **Dựng biểu đồ.** Chọn loại theo [SPC và năng lực](references/spc-nang-luc.md); 20–25 nhóm đầu. Đọc biểu đồ dao động trước biểu đồ trung bình.
   Xong khi: mỗi điểm báo có nguyên nhân đã xác nhận hoặc ghi "chưa rõ".
5. **Khóa giới hạn**, ghi ngày, số liệu gốc, luật đang dùng. Số mới, dù chỉ một điểm, chấm theo giới hạn đã khóa: `scripts/spc.py --tam … --sigma …`.
   Xong khi: người đứng máy tự vẽ được điểm mới và biết phải làm gì khi có báo.
6. **Tính năng lực**, chỉ sau bước 5. Báo cả Cpk và Ppk, cận dưới, số mẫu, hình phân bố cạnh dung sai.
   Xong khi: **cận dưới** được đem so với yêu cầu hợp đồng, không phải giá trị giữa.
7. **Hành động và kiểm hiệu lực.** Lệch tâm thì chỉnh tâm, rộng thì giảm dao động. Đặt trước tiêu chí hiệu lực và số mẫu phải theo dõi.
   Xong khi: đủ số mẫu đã đặt mà lỗi không quay lại, và kế hoạch kiểm soát có dòng mới.

## Bẫy

- Dung sai bản vẽ **không phải** giới hạn kiểm soát. Dung sai áp cho từng sản phẩm; vẽ nó lên biểu đồ trung bình nhóm làm quá trình xấu trông như ổn.
- Giới hạn của biểu đồ giá trị đơn tính bằng khoảng di động trung bình chia 1,128. Dùng độ lệch chuẩn của cả dãy thì chính các điểm lạ làm giới hạn nở ra và tự giấu mình.
- Luật đếm hay bị lệch một. "2 trong 3" phải báo khi có 2, không đợi đủ 3; "8 điểm một phía" phải báo ở điểm thứ 8. Hồ sơ pyshewhart trong kho đọc mã thấy đúng lỗi này, luật 8 điểm không bao giờ kích hoạt. Thử công cụ bằng dãy có đáp án trước khi tin.
- Bật đủ bộ luật thì trung bình 92 điểm báo nhầm một lần, chỉ luật 3 sigma thì 371 (NIST), chưa tính biểu đồ dao động. `scripts/spc.py` xét thêm biểu đồ khoảng di động nên mặc định (luật 1, 4) khoảng 75 điểm đã báo nhầm một lần, chỉ luật 1 thì khoảng 105 (kho mô phỏng). Vì vậy một điểm báo là việc phải tìm hiểu, chưa phải bằng chứng quá trình hỏng. Chọn ít luật, mỗi luật có người xử lý.
- Phần mềm ghi "Cpk" nhưng dùng độ lệch chuẩn toàn bộ, tức là Ppk. Hỏi công thức sigma trước khi so hai báo cáo.
- Cpk 1,67 từ 10 chi tiết: cận dưới 95% chỉ khoảng 1,00.
- Gộp nhiều lòng khuôn hoặc nhiều máy thành một dãy: phân bố nhiều đỉnh, mọi chỉ số vô nghĩa.
- "Đã kiểm 10 cái, không lỗi" vẫn tương thích với tỷ lệ lỗi tới 26%.
- Khắc phục xong, một tuần không lỗi chưa nói gì nếu lỗi vốn 0,5%: cần khoảng 600 sản phẩm sạch liên tiếp.
- "Công nhân bất cẩn" không phải nguyên nhân gốc. Hỏi tiếp vì sao quy trình cho phép sai.
- Phòng thử nghiệm được **công nhận** theo ISO/IEC 17025, không phải "chứng nhận". Viết nhầm trong hồ sơ thầu là lỗi nội dung.

## Kiểm trước khi báo xong

- [ ] Nói rõ sigma nào được dùng, bao nhiêu điểm, từ ngày nào.
- [ ] Biểu đồ được vẽ trước chỉ số; còn điểm báo chưa tìm hiểu thì không kết luận năng lực; điểm ghi "chưa rõ" phải nêu số lượng cạnh Cpk.
- [ ] Không điểm nào bị loại chỉ vì xấu; điểm bị loại có nguyên nhân đã xác nhận.
- [ ] Công cụ tính đã qua một ca có đáp án (`scripts/spc.py --tu-kiem` hoặc ví dụ NIST).
- [ ] Hàng cùng lô đã đi tiếp cũng được tìm và khoanh lại.
- [ ] Không trích số điều khoản hoặc nội dung chuẩn từ trí nhớ.

## Cần người quyết

Nhận nhượng bộ, sửa lại hay hủy hàng; dừng chuyền, thu hồi, báo khách; đặc tính an toàn dùng lấy mẫu hay kiểm 100%; duyệt quy trình hàn, kết luận thử áp và kiểm tra không phá hủy; ký hồ sơ chế tạo; mọi lệnh ghi xuống máy. Khóa nguồn, treo biển trước khi sửa máy là bắt buộc. AI chuẩn bị số liệu và bản nháp, người có thẩm quyền ký.

## Giao lại

Số liệu gốc, biểu đồ, giới hạn kèm ngày khóa, bảng `đặc tính · Cpk · Ppk · cận dưới · n · yêu cầu`, điểm báo và cách xử lý, kế hoạch kiểm soát bản mới, việc còn mở kèm người và hạn.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
