# 14 · CAD/BIM, không gian, mô phỏng, sản xuất và chất lượng

**Đích:** số liệu truy được về nguồn đo, mô hình làm lại được, và quyết định kỹ thuật do người có thẩm quyền ký.

Gồm các hạng mục: `cad-bim`, `geospatial`, `simulation`, `quality-mgmt`, `manufacturing`.

> AI ở nhóm này chỉ soạn, kiểm chéo và tính lại. Bản vẽ, quy trình hàn, tính bền, kết quả thử áp và phát hành sản phẩm phải do người đủ năng lực duyệt theo tiêu chuẩn và quy chuẩn áp dụng.
>
> Làm một việc cụ thể: xem [CAD, bản đồ, mô phỏng theo 17 loại việc](14-cad-ban-do-chi-tiet.md) (mô hình tham số, IFC, VN-2000, ảnh bay, kiểm lưới); [chất lượng và nhà xưởng theo 14 loại việc](14-xuong-chat-luong-chi-tiet.md) (MSA, biểu đồ kiểm soát, OEE, truy xuất, bảo trì).

## Thế nào là đạt

| Kiểm | Ngưỡng | Cách đo | Căn cứ |
|---|---|---|---|
| Phép đo tin được | %GRR dưới 10% thường coi là tốt; 10–30% tùy ứng dụng; trên 30% không chấp nhận; số bậc phân biệt (ndc) ≥ 5 | Nghiên cứu MSA | Hướng dẫn AIAG, theo [nguồn thứ cấp](https://www.spcforexcel.com/knowledge/measurement-systems-analysis/acceptance-criteria-for-MSA); có tranh luận về mốc này |
| Năng lực quá trình | Chỉ tính Cp, Cpk khi quá trình **đã ổn định** và dữ liệu gần chuẩn; ngưỡng (thường gặp 1,33) theo hợp đồng khách | Biểu đồ kiểm soát trước, chỉ số sau; NIST nêu cỡ mẫu 50–100 trở lên | [NIST](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm) |
| Hình học CAD | Khối kín, không tự cắt, kích thước tới hạn đúng bản vẽ | Script đo lại sau khi xuất | Đề xuất |
| BIM | Đạt yêu cầu thông tin viết bằng IDS; không va chạm chưa xử lý | [IfcOpenShell/IfcOpenShell](../27-3d-cad-bim-engineering/README.md#ifcopenshell) | [buildingSMART IDS](https://github.com/buildingSMART/IDS) |
| Bản đồ | Đúng hệ tọa độ, sai số vị trí đã kiểm bằng điểm khống chế | Đối chiếu điểm đo thực địa | Đề xuất |
| Mô phỏng | Kết quả không đổi đáng kể khi lưới mịn hơn; khớp một ca đã biết đáp số hoặc số đo thật | Chạy lặp với lưới khác | Đề xuất |
| Truy xuất | Từ số sê-ri tìm ra vật liệu, thợ, máy, phép đo, hiệu chuẩn, và ngược lại | Diễn tập truy xuất có bấm giờ | Đề xuất |

## Làm theo thứ tự

### Mô hình CAD bằng mã

1. Ghi đơn vị, gốc tọa độ, dung sai, vật liệu, cách chế tạo.
2. Đặt tên mọi tham số; không có số rời trong mã.
3. Dựng khối chính trước, bo và vát sau cùng.
4. Tự kiểm bằng mã: kích thước bao, thể tích, độ kín, khe hở lắp ghép.
5. Xuất STEP cho gia công, STL hoặc 3MF cho in; mở lại tệp đã xuất và đo.
6. In hoặc gia công thử phần có dung sai chặt trước khi làm cả chi tiết.

### Hệ thống chất lượng

1. **Vẽ quá trình thật** ở xưởng, không chép mẫu.
2. **Chọn đặc tính tới hạn** từ yêu cầu khách, quy chuẩn và phân tích rủi ro.
3. **Kiểm hệ đo trước** khi thu dữ liệu quá trình. Thước không tin được thì mọi biểu đồ đều vô nghĩa.
4. **Vẽ biểu đồ kiểm soát** theo thời gian, tách nguyên nhân đặc biệt khỏi dao động thường.
5. **Khắc phục có bằng chứng hiệu lực:** đo lại sau một thời gian, không đóng phiếu chỉ vì "đã đào tạo lại".
6. **Hồ sơ không sửa lặng lẽ:** ai, lúc nào, đổi gì, vì sao, phiên bản nào có hiệu lực.

ISO 9001 đã có bản 2026, xuất bản ngày 16/9/2026 theo [STANDARDS](../STANDARDS.md#kỹ-thuật-công-trình-và-chất-lượng-công-nghiệp). Kiểm lộ trình chuyển đổi với tổ chức chứng nhận. Bình chịu áp lực và chai LPG phải theo quy chuẩn Việt Nam hiện hành và tiêu chuẩn thiết kế đã chọn; xem trạng thái từng tiêu chuẩn ở cùng trang.

### Dữ liệu không gian

Kho Việt Nam thường gặp VN-2000 và WGS 84. Ghi rõ mã hệ tọa độ, kinh tuyến trục và tham số chuyển đổi. Tính diện tích trên hệ chiếu phù hợp, không trên kinh độ và vĩ độ.

## Công cụ tối thiểu

| Cần | Chọn | Ghi chú |
|---|---|---|
| CAD bằng Python | [CadQuery/cadquery](../27-3d-cad-bim-engineering/README.md#cadquery) | |
| CAD có giao diện | [FreeCAD/FreeCAD](../27-3d-cad-bim-engineering/README.md#freecad) | |
| Kiểm lưới | [mikedh/trimesh](../27-3d-cad-bim-engineering/README.md#trimesh) | |
| IFC | [IfcOpenShell/IfcOpenShell](../27-3d-cad-bim-engineering/README.md#ifcopenshell) | LGPL; phần Blender là GPL |
| Bản đồ bằng Python | [geopandas/geopandas](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-geopandas-geopandas) | |
| Mô phỏng ghép nối FMI | [CATIA-Systems/FMPy](../27-3d-cad-bim-engineering/README.md#n2-fmpy) | |
| SPC | Bảng tính đã thẩm định; [huft-jonathan/pyshewhart](../38-industrial-quality-manufacturing/README.md#nt-huft-jonathan-pyshewhart) để tham khảo | Đọc mã thấy điều kiện đếm luật bị lệch một và luật 8 điểm không thể báo: đừng tin cảnh báo của nó khi chưa tự thử |
| Bảo trì thiết bị | [Grashjs/cmms](../38-industrial-quality-manufacturing/README.md#n2-atlas-cmms) | AGPL, có bản thương mại |

Kho chưa tìm được công cụ mã mở đủ chất lượng cho WPS/PQR, chứng chỉ thợ hàn, hiệu chuẩn và NDT. Nên mua hoặc xây với quy tắc do kỹ sư hàn duyệt.

## Sai hay gặp

- Tính Cpk trên quá trình đang trôi.
- AI bịa số điều khoản tiêu chuẩn. Mỗi trích dẫn phải mở bản tiêu chuẩn đang có quyền dùng để đối chiếu.
- Nhầm mm với inch, độ với radian, áp suất dư với áp suất tuyệt đối.
- Hình mô phỏng đẹp nhưng điều kiện biên sai.
- Nhập tay hai nơi, hai nơi khác nhau.

## Câu giao việc

> Từ bản vẽ đính kèm, lập bảng đặc tính tới hạn: kích thước, dung sai, dụng cụ đo, tần suất, phản ứng khi lệch. Chỗ nào bản vẽ không nêu thì ghi "thiếu", không tự điền. Không trích số điều khoản nếu tôi chưa đưa văn bản. Tính lại độc lập các phép tính và nêu đơn vị ở từng bước. Kết quả là bản nháp để kỹ sư ký.

## Nguồn và giới hạn

NIST đọc ngày 27/12/2026; trang này không nêu 1,33 như một khuyến nghị. Kho không đọc nội dung điều khoản của các tiêu chuẩn bán có phí. Chi tiết: [mục 27](../27-3d-cad-bim-engineering/README.md), [mục 38](../38-industrial-quality-manufacturing/README.md).
