# 14 · Chất lượng và sản xuất ở xưởng theo từng loại việc

Hai hạng mục `quality-mgmt`, `manufacturing` tách thành 14 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung: [trang nhóm 14](14-ky-thuat-cong-nghiep.md); bản vẽ và mô phỏng: [trang CAD, bản đồ](14-cad-ban-do-chi-tiet.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Công cụ mã mở ở mảng này còn mỏng và ít người dùng, nên nhiều mục khuyên bảng tính có kiểm trước. Kho không đọc nội dung điều khoản của tiêu chuẩn bán có phí.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Hệ thống | [1 Hồ sơ hệ thống](#1-hồ-sơ-hệ-thống-chất-lượng) · [2 Kế hoạch kiểm soát](#2-đặc-tính-tới-hạn-và-kế-hoạch-kiểm-soát) |
| Đo cho tin được | [3 Hiệu chuẩn](#3-hiệu-chuẩn-dụng-cụ-đo) · [4 Kiểm hệ đo (MSA)](#4-kiểm-hệ-đo) |
| Kiểm soát quá trình | [5 Biểu đồ (SPC)](#5-biểu-đồ-kiểm-soát) · [6 Năng lực (Cp, Cpk)](#6-năng-lực-quá-trình) · [7 Lấy mẫu nhận hàng](#7-kiểm-nhận-theo-mẫu) · [8 Không phù hợp, 8D](#8-hàng-không-phù-hợp-và-khắc-phục) · [9 Hàn, thử áp](#9-hồ-sơ-hàn-và-thử-áp) |
| Chạy xưởng | [10 Truy xuất](#10-truy-xuất-nguồn-gốc) · [11 Lệnh sản xuất](#11-lệnh-sản-xuất-và-theo-dõi-tiến-độ) · [12 Nối máy](#12-lấy-số-liệu-từ-máy) · [13 OEE](#13-hiệu-suất-thiết-bị-oee) · [14 Bảo trì](#14-bảo-trì-thiết-bị) |

**Thứ tự:** [mục 2](#2-đặc-tính-tới-hạn-và-kế-hoạch-kiểm-soát) → [mục 3](#3-hiệu-chuẩn-dụng-cụ-đo) → [mục 4](#4-kiểm-hệ-đo) → [mục 5](#5-biểu-đồ-kiểm-soát) → [mục 6](#6-năng-lực-quá-trình). Đảo thứ tự này thì con số sau vô nghĩa.

## Hệ thống

### 1. Hồ sơ hệ thống chất lượng

1. **Chuẩn bị:** đi một vòng xưởng, ghi việc **đang làm thật**; yêu cầu khách và chuẩn áp dụng.
2. **Bắt đầu từ:** ISO 9001 bản 2026 ([trạng thái ở STANDARDS](../STANDARDS.md#kỹ-thuật-công-trình-và-chất-lượng-công-nghiệp)); hồ sơ để trong một thư mục có phiên bản, chưa cần phần mềm.
3. **Làm:** một trang cho mỗi quá trình: đầu vào, đầu ra, người, rủi ro, cách đo → văn bản ngắn, người đứng máy đọc được → phát hành có số, có ngày, thu bản cũ → đánh giá nội bộ theo quá trình → lãnh đạo xem xét bằng số liệu.
4. **Đạt khi:** hỏi ngẫu nhiên 5 người ở xưởng, việc họ làm khớp văn bản; không bản cũ nào còn ở máy.
5. **Bàn giao:** danh mục tài liệu, ma trận trách nhiệm, lịch đánh giá.
6. **Theo dõi:** phát hiện lặp lại, hành động quá hạn.

**Hay hỏng:** mua bộ mẫu 40 quy trình; đánh giá nội bộ do chính người làm; phần mềm quảng cáo "tương thích ISO" được hiểu là chứng nhận.

**Cần người quyết:** phạm vi chứng nhận, chính sách, tổ chức chứng nhận.

### 2. Đặc tính tới hạn và kế hoạch kiểm soát

1. **Chuẩn bị:** bản vẽ, yêu cầu khách, quy chuẩn, lỗi từng xảy ra.
2. **Bắt đầu từ:** một bảng cho mỗi chi tiết: công đoạn, đặc tính, dung sai, dụng cụ, tần suất, phản ứng khi lệch.
3. **Làm:** phân tích sai hỏng theo công đoạn cùng người đứng máy → chọn ít đặc tính thật sự tới hạn → ưu tiên **chặn** lỗi bằng đồ gá hơn là kiểm → tần suất theo lịch sử → ghi rõ lệch thì dừng gì, cô lập từ đâu.
4. **Đạt khi:** người đứng máy làm theo được không cần hỏi; mỗi khiếu nại cũ đều có dòng chặn tương ứng.
5. **Bàn giao:** kế hoạch kiểm soát có phiên bản, treo tại máy.
6. **Theo dõi:** lỗi lọt qua được dòng nào thì sửa dòng đó.

**Hay hỏng:** đặc tính nào cũng "tới hạn"; "kiểm bằng mắt" không có mẫu đạt và không đạt; phản ứng ghi "báo quản lý".

## Đo cho tin được

### 3. Hiệu chuẩn dụng cụ đo

1. **Chuẩn bị:** danh sách mọi dụng cụ dùng để **quyết định** đạt hay không, số hiệu, vị trí, dung sai cần đo.
2. **Bắt đầu từ:** sổ đơn giản có hạn và nhãn trên dụng cụ. Có sẵn sổ thiết bị và chặn thiết bị quá hạn: [Open-Industry-System/OpenQMS](../38-industrial-quality-manufacturing/README.md#nt-openqms).
3. **Làm:** gửi nơi có năng lực, giấy ghi độ không đảm bảo → [liên kết chuẩn là một chuỗi hiệu chuẩn không đứt đoạn, có tài liệu, mỗi mắt xích góp vào độ không đảm bảo](https://www.nist.gov/metrology/metrological-traceability) → so độ không đảm bảo với dung sai sản phẩm → ghi giá trị **trước khi chỉnh** → đặt chu kỳ theo lịch sử trôi.
4. **Đạt khi:** không dụng cụ quá hạn nào đang dùng; giấy hiệu chuẩn có người đọc và kết luận dùng được hay không.
5. **Bàn giao:** sổ, giấy, nhãn, danh sách chuẩn.
6. **Theo dõi:** dụng cụ trôi quá mức thì **rà lại sản phẩm** đã đo từ lần tốt gần nhất.

**Hay hỏng:** có giấy là coi như tốt mà không đọc số; thước cá nhân không có trong sổ; dụng cụ rơi vẫn dùng tiếp.

**Cần người quyết:** xử lý sản phẩm đã giao khi phát hiện dụng cụ sai.

### 4. Kiểm hệ đo

1. **Chuẩn bị:** 10 chi tiết trải hết dải sản xuất, 3 người đo, đo lặp 2–3 lần, trộn thứ tự.
2. **Bắt đầu từ:** bảng tính đã được thẩm định, hoặc [M1ndSmith/ASPC](../38-industrial-quality-manufacturing/README.md#n2-aspc) (ít người dùng, tự đối chiếu một ví dụ có đáp số).
3. **Làm:** người đo không biết mã chi tiết → tính phần sai do dụng cụ và do người → nhìn biểu đồ trước khi nhìn phần trăm → sai lớn thì sửa cách gá, cách đọc rồi làm lại.
4. **Đạt khi:** %GRR và số bậc phân biệt đạt mức khách yêu cầu; mốc thường dùng ở [trang nhóm](14-ky-thuat-cong-nghiep.md#thế-nào-là-đạt).
5. **Bàn giao:** số liệu gốc, kết quả, ảnh cách gá.
6. **Theo dõi:** làm lại khi đổi người, dụng cụ, cách gá.

**Hay hỏng:** chọn 10 chi tiết giống nhau làm phần trăm xấu giả; người đo nhìn kết quả lần trước; đo kiểu đạt hay không đạt mà không kiểm người có thống nhất không.

## Kiểm soát quá trình

### 5. Biểu đồ kiểm soát

1. **Chuẩn bị:** hệ đo đã đạt; số liệu theo **thứ tự thời gian**, kèm sự kiện đổi dao, đổi ca, đổi lô.
2. **Bắt đầu từ:** đo từng cái một: [biểu đồ giá trị đơn, giới hạn bằng trung bình cộng trừ 3 lần khoảng di động trung bình chia 1,128](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm). Trong Power BI: [AUS-DOH-Safety-and-Quality/PowerBI-SPC](../38-industrial-quality-manufacturing/README.md#nt-aus-doh-powerbi-spc) (GPL).
3. **Làm:** 20–25 nhóm đầu để dựng giới hạn → tìm nguyên nhân từng điểm lạ → khóa giới hạn → theo dõi tiếp bằng giới hạn đã khóa → chọn **ít** luật báo: chỉ dùng giới hạn 3 sigma thì [báo nhầm trung bình một lần mỗi 371 điểm, thêm cả bộ luật Western Electric thì khoảng một lần mỗi 92 điểm](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm).
4. **Đạt khi:** người đứng máy tự vẽ, tự biết làm gì khi có điểm ngoài; mỗi điểm lạ có ghi chú.
5. **Bàn giao:** giới hạn, ngày khóa, luật báo, bảng phản ứng.
6. **Theo dõi:** tính lại giới hạn chỉ khi quá trình đã đổi có chủ ý.

**Hay hỏng:** lấy dung sai bản vẽ làm giới hạn kiểm soát; tính lại giới hạn hằng tuần nên không bao giờ báo; tin luật của [huft-jonathan/pyshewhart](../38-industrial-quality-manufacturing/README.md#nt-huft-jonathan-pyshewhart) mà không thử, vì đọc mã thấy điều kiện đếm bị lệch một và luật 8 điểm không thể kích hoạt.

### 6. Năng lực quá trình

1. **Chuẩn bị:** quá trình **đã ổn định** trên biểu đồ; ngưỡng ghi trong hợp đồng.
2. **Bắt đầu từ:** vẽ phân bố cạnh dung sai trước, rồi mới tính.
3. **Làm:** kiểm dạng phân bố, lệch chuẩn thì đổi cách tính → tính Cp, Cpk kèm **khoảng tin cậy** và số mẫu → lệch tâm thì chỉnh tâm, rộng quá thì giảm dao động.
4. **Đạt khi:** cận dưới của khoảng tin cậy đạt yêu cầu, không chỉ giá trị giữa; [NIST nêu cỡ mẫu từ 50–100](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm).
5. **Bàn giao:** số liệu, cách tính, điều kiện lúc lấy.
6. **Theo dõi:** tính lại sau khi đổi máy, vật liệu, khuôn.

**Hay hỏng:** Cpk 1,67 từ 10 chi tiết; bỏ điểm xấu cho đẹp; nhầm Cpk với Ppk.

### 7. Kiểm nhận theo mẫu

1. **Chuẩn bị:** hợp đồng ghi mức chất lượng và chuẩn lấy mẫu; lịch sử nhà cung cấp.
2. **Bắt đầu từ:** bảng lấy mẫu của chuẩn đang có quyền dùng. [crbnos/carbon](../38-industrial-quality-manufacturing/README.md#nt-crbnos-carbon) có sẵn bảng AQL trong mã (AGPL, có phần thương mại).
3. **Làm:** xác định lô → lấy **ngẫu nhiên thật** trong lô → đo theo kế hoạch → quyết định nhận hoặc trả theo số cho phép, không thương lượng → chuyển mức chặt, nới theo luật.
4. **Đạt khi:** người khác lấy lại hồ sơ ra cùng quyết định. Nhớ rằng [kế hoạch lấy mẫu chỉ là luật quyết định về lô](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc22.htm), không phải bảo đảm lô sạch lỗi.
5. **Bàn giao:** biên bản, số liệu, ảnh lỗi.
6. **Theo dõi:** tỷ lệ trả theo nhà cung cấp.

**Hay hỏng:** lấy 10 cái ở trên cùng thùng; dùng lấy mẫu cho đặc tính an toàn; "nhận có điều kiện" thành thói quen.

**Cần người quyết:** nhận nhượng bộ hàng không phù hợp.

### 8. Hàng không phù hợp và khắc phục

1. **Chuẩn bị:** chỗ cách ly có khóa hoặc vạch rõ; mẫu phiếu một trang.
2. **Bắt đầu từ:** phiếu giấy hoặc bảng dùng chung; cần luồng trạng thái: [Open-Industry-System/OpenQMS](../38-industrial-quality-manufacturing/README.md#nt-openqms).
3. **Làm:** cô lập ngay, **tìm cả hàng cùng lô đã đi tiếp** → mô tả bằng số, không bằng ý kiến → nguyên nhân có bằng chứng: tái hiện được lỗi → sửa → chờ đủ thời gian, đo hiệu lực → cập nhật kế hoạch kiểm soát.
4. **Đạt khi:** tắt bật nguyên nhân thì lỗi hiện mất theo; sau thời gian theo dõi lỗi không quay lại.
5. **Bàn giao:** phiếu, ảnh, số liệu trước và sau, dòng mới trong kế hoạch.
6. **Theo dõi:** lỗi lặp, phiếu mở quá hạn.

**Hay hỏng:** nguyên nhân luôn là "công nhân bất cẩn"; đóng phiếu ngay khi vừa sửa; hàng cách ly bị lấy ra dùng vì gấp.

**Cần người quyết:** sửa lại, loại bỏ, hay xin khách nhượng bộ.

### 9. Hồ sơ hàn và thử áp

1. **Chuẩn bị:** tiêu chuẩn thiết kế và quy chuẩn áp dụng, đang có bản hợp pháp trong tay; [trạng thái văn bản](../STANDARDS.md#kỹ-thuật-công-trình-và-chất-lượng-công-nghiệp).
2. **Bắt đầu từ:** kho **chưa tìm được** công cụ mã mở đủ tốt cho quy trình hàn, chứng chỉ thợ, kiểm tra không phá hủy. Bắt đầu bằng bảng có khóa và mẫu do kỹ sư hàn duyệt; [BAMWelDX/weldx](../38-industrial-quality-manufacturing/README.md#n2-weldx) chỉ giúp định dạng dữ liệu.
3. **Làm:** mỗi mối hàn một mã → nối với quy trình hàn, thợ, vật liệu, que, máy, kết quả kiểm → máy chặn: thợ hết hạn, quy trình ngoài phạm vi, đồng hồ quá hạn hiệu chuẩn → thử áp: áp, thời gian, nhiệt độ, người chứng kiến.
4. **Đạt khi:** rút một số chế tạo bất kỳ, dựng đủ hồ sơ trong thời gian đặt trước; không ô trống không lý do.
5. **Bàn giao:** hồ sơ theo số chế tạo, chữ ký người có thẩm quyền.
6. **Theo dõi:** hạn chứng chỉ, tỷ lệ sửa mối hàn theo thợ và vị trí.

**Hay hỏng:** để AI trích số điều khoản; điền hồ sơ cuối tháng theo trí nhớ; sửa số mà không để dấu.

**Cần người quyết:** phê duyệt quy trình hàn, kết luận kiểm tra và thử áp, đóng dấu.

## Chạy xưởng

### 10. Truy xuất nguồn gốc

1. **Chuẩn bị:** câu hỏi phải trả lời được: lô thép này đi vào sản phẩm nào, ai mua.
2. **Bắt đầu từ:** mã cho lô vật liệu và số sê-ri sản phẩm, ghi tại **điểm biến đổi**. Trao đổi với đối tác theo [GS1 EPCIS 2.0](https://ref.gs1.org/standards/epcis/); [FasTnT/epcis](../38-industrial-quality-manufacturing/README.md#n2-fastnt-epcis) chỉ hỗ trợ 1.2 và đã ngừng.
3. **Làm:** quét, không gõ → ghi cái gì, khi nào, ở đâu, vì sao → gộp và tách lô có luật → diễn tập xuôi và ngược.
4. **Đạt khi:** từ một sê-ri ra đủ vật liệu, thợ, máy, phép đo; từ một lô ra đủ sản phẩm; có bấm giờ.
5. **Bàn giao:** quy ước mã, bản in thử tem chịu được môi trường xưởng.
6. **Theo dõi:** diễn tập mỗi quý (đề xuất), tỷ lệ quét thiếu.

**Hay hỏng:** tem bong khi sơn hoặc thử nước; đổ chung hai lô vào một thùng; chỉ truy được một chiều.

### 11. Lệnh sản xuất và theo dõi tiến độ

1. **Chuẩn bị:** đi theo 5 đơn hàng thật từ nhận tới giao, ghi chỗ chờ.
2. **Bắt đầu từ:** bảng trắng hoặc bảng tính một nguồn sự thật. Phần mềm cho xưởng nhỏ: [Mes-Open/OpenMes](../38-industrial-quality-manufacturing/README.md#nt-mes-open-openmes); đã dùng Odoo: [OCA/manufacture](../38-industrial-quality-manufacturing/README.md#nt-oca-manufacture); gộp cả ERP: [crbnos/carbon](../38-industrial-quality-manufacturing/README.md#nt-crbnos-carbon).
3. **Làm:** thử một chuyền → nhập tối đa 3 lần chạm mỗi công đoạn → báo dở dang theo công đoạn → chạy song song bản cũ 2–4 tuần → đối chiếu số lượng, tồn kho → mới mở rộng.
4. **Đạt khi:** số trên máy khớp đếm tay ở cuối ca; người đứng máy tự muốn dùng.
5. **Bàn giao:** hướng dẫn tại máy, cách làm khi mất mạng, bản xuất dữ liệu.
6. **Theo dõi:** thời gian từ nhận tới giao, dở dang, lệnh kẹt.

**Hay hỏng:** chọn phần mềm to rồi bẻ xưởng theo; nhập liệu cuối ngày; phần mềm nhỏ, chỉ một người giữ mã, mà không có đường xuất dữ liệu.

### 12. Lấy số liệu từ máy

1. **Chuẩn bị:** danh sách máy, bộ điều khiển, máy nào **chỉ được đọc**.
2. **Bắt đầu từ:** cảm biến đếm và một nút dừng có lý do, trước khi nối bộ điều khiển. OPC UA: [node-opcua/node-opcua](../38-industrial-quality-manufacturing/README.md#n2-node-opcua) (MIT); nối nhiều giao thức: [node-red/node-red](../05-low-code-llm-platforms/README.md#factory-lowcode-runtime-boundaries-2026-11-04).
3. **Làm:** mạng máy tách khỏi mạng văn phòng → chỉ đọc → đồng bộ giờ → lưu tạm khi mất mạng → đối chiếu với đếm tay một ca.
4. **Đạt khi:** số đếm khớp đếm tay trong một ca; rút dây mạng 10 phút không mất số.
5. **Bàn giao:** sơ đồ mạng, danh sách điểm đo có đơn vị.
6. **Theo dõi:** điểm đo im lặng, đồng hồ máy lệch.

**Hay hỏng:** mở bộ điều khiển ra internet; chứng chỉ để chế độ chấp nhận tất cả; ghi vào máy để "tối ưu".

**Cần người quyết:** mọi lệnh **ghi** xuống máy, vì liên quan an toàn người vận hành.

### 13. Hiệu suất thiết bị (OEE)

1. **Chuẩn bị:** thời gian kế hoạch, chu kỳ chuẩn đo thật, định nghĩa lỗi thống nhất.
2. **Bắt đầu từ:** tính tay một máy trong hai tuần.
3. **Làm:** [OEE = mức sẵn sàng × hiệu suất × chất lượng](https://www.oee.com/calculating-oee/) → ghi lý do dừng, tối đa 8 lý do → xử lý lý do lớn nhất → đo lại.
4. **Đạt khi:** ba thành phần tính lại từ số thô ra cùng kết quả; mức dừng giảm ở lý do đã xử lý.
5. **Bàn giao:** định nghĩa, bảng lý do dừng, xu hướng.
6. **Theo dõi:** so máy với chính nó theo thời gian.

**Hay hỏng:** đuổi theo 85%, con số hay được gọi là đẳng cấp thế giới, trong khi [không có mốc chung cho mọi ngành](https://www.oee.com/world-class-oee/); chỉnh chu kỳ chuẩn cho đẹp; chạy nhanh để có OEE rồi đầy kho.

### 14. Bảo trì thiết bị

1. **Chuẩn bị:** danh sách máy, máy nào dừng là cả xưởng dừng, khuyến cáo nhà chế tạo.
2. **Bắt đầu từ:** lịch và phiếu giấy cho 10 máy quan trọng. Phần mềm: [Grashjs/cmms](../38-industrial-quality-manufacturing/README.md#n2-atlas-cmms) (bản AGPL giới hạn số tài sản và lịch); trong Odoo: [OCA/maintenance](../38-industrial-quality-manufacturing/README.md#nt-oca-maintenance).
3. **Làm:** việc hằng ngày cho người đứng máy: lau, nghe, siết → việc định kỳ cho thợ → ghi hỏng: triệu chứng, nguyên nhân, thời gian, phụ tùng → chỉnh chu kỳ theo lịch sử.
4. **Đạt khi:** việc định kỳ làm đúng hạn ở mức đặt trước; hỏng bất ngờ giảm sau 3 tháng.
5. **Bàn giao:** hồ sơ máy, danh sách phụ tùng tối thiểu.
6. **Theo dõi:** thời gian giữa hai lần hỏng, thời gian sửa, chi phí theo máy.

**Hay hỏng:** phiếu bảo trì ký đủ mà máy vẫn bẩn; đo đếm mọi máy như nhau; thiếu vòng bi 50 nghìn đồng dừng cả tuần.

**Cần người quyết:** khóa nguồn và treo biển trước khi sửa là bắt buộc, không ai được bỏ qua.

## Nguồn và giới hạn

NIST và OEE.com đọc ngày 27/12/2026; phần định nghĩa liên kết chuẩn đọc nguyên văn, phần chu kỳ hiệu chuẩn thì NIST không nêu con số trong đoạn đã đọc. EPCIS chỉ xác nhận trạng thái bản 2.0 (6/2022) trên trang đầu tài liệu. Các mốc 5 đơn hàng, 8 lý do, 2–4 tuần là đề xuất.

Nhận xét về pyshewhart đến từ đọc mã trong hồ sơ, chưa chạy lại. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo. Chi tiết: [mục 38](../38-industrial-quality-manufacturing/README.md).
