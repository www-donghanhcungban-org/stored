# 14 · CAD, BIM, bản đồ và mô phỏng theo từng loại việc

Ba hạng mục `cad-bim`, `geospatial`, `simulation` tách thành 17 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung: [trang nhóm 14](14-ky-thuat-cong-nghiep.md); chất lượng và sản xuất: [trang xưởng](14-xuong-chat-luong-chi-tiet.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. AI chỉ soạn, tính lại và kiểm chéo. Bản vẽ, tính bền, mô hình bàn giao phải do người đủ thẩm quyền duyệt.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| CAD | [1 Chi tiết cơ khí](#1-chi-tiết-cơ-khí-bằng-mã) · [2 In 3D](#2-chuẩn-bị-in-3d) · [3 Bản vẽ 2D](#3-bản-vẽ-2d-và-dxf) · [4 Trao đổi tệp](#4-lắp-ghép-và-trao-đổi-giữa-phần-mềm) · [5 CAD bằng AI](#5-dựng-mô-hình-bằng-lời-với-ai) |
| BIM | [6 Kiểm IFC](#6-yêu-cầu-thông-tin-và-kiểm-ifc) · [7 Va chạm, khối lượng](#7-va-chạm-và-bóc-khối-lượng) · [8 Tự động hóa Revit](#8-tự-động-hóa-revit-và-autocad) · [9 3D trên web](#9-đưa-mô-hình-3d-lên-web) |
| Bản đồ | [10 Hệ tọa độ](#10-hệ-tọa-độ-và-vn-2000) · [11 Phân tích](#11-phân-tích-không-gian) · [12 Bản đồ web](#12-bản-đồ-trên-web) · [13 Ảnh drone](#13-ảnh-drone-thành-bản-đồ-và-mô-hình) · [14 Dữ liệu lớn](#14-kho-dữ-liệu-không-gian-lớn) |
| Mô phỏng | [15 Dòng chảy, độ bền](#15-mô-phỏng-dòng-chảy-độ-bền) · [16 Ghép mô hình FMI](#16-ghép-nhiều-mô-hình-với-fmi) · [17 Robot, game](#17-vật-lý-thời-gian-thực-robot) |

**Thứ tự:** ghi đơn vị và hệ tọa độ → dựng → **mở lại tệp đã xuất và đo** → người ký. Việc nào cũng có bước đo lại, vì phần lớn lỗi nằm ở khâu xuất.

## CAD

### 1. Chi tiết cơ khí bằng mã

1. **Chuẩn bị:** đơn vị, gốc tọa độ, vật liệu, cách chế tạo, kích thước tới hạn kèm dung sai.
2. **Bắt đầu từ:** [CadQuery/cadquery](../27-3d-cad-bim-engineering/README.md#cadquery) (Python, xuất STEP); quen kiểu ghép khối: [openscad/openscad](../27-3d-cad-bim-engineering/README.md#openscad); cần giao diện: [FreeCAD/FreeCAD](../27-3d-cad-bim-engineering/README.md#freecad).
3. **Làm:** đặt tên mọi tham số → khối chính → lỗ, rãnh → bo, vát sau cùng → mã kiểm: khối hợp lệ, kích thước bao, thể tích → xuất STEP → nhập lại, đo lại.
4. **Đạt khi:** kích thước tới hạn của tệp **nhập lại** nằm trong dung sai; đổi một tham số mô hình không vỡ.
5. **Bàn giao:** mã, STEP, bản vẽ 2D có dung sai, bảng tham số.
6. **Theo dõi:** sai lệch khi gia công quay lại thành tham số.

**Hay hỏng:** nhầm mm với inch; STEP không mang dung sai nên xưởng tự đoán; bo cạnh trước làm hỏng cả cây lệnh.

**Cần người quyết:** người có thẩm quyền ký bản vẽ chế tạo.

### 2. Chuẩn bị in 3D

1. **Chuẩn bị:** máy, vật liệu, bề dày thành nhỏ nhất máy làm được, hướng chịu lực.
2. **Bắt đầu từ:** xuất 3MF (mang được đơn vị) hoặc STL; kiểm lưới bằng [mikedh/trimesh](../27-3d-cad-bim-engineering/README.md#trimesh).
3. **Làm:** kiểm lưới kín **và** hướng mặt, thể tích dương, vì kín chưa chắc là khối đúng → chỉnh hướng đặt → in mẫu nhỏ phần lắp ghép → đo, bù → in cả chi tiết.
4. **Đạt khi:** mẫu thử lắp vừa; kích thước đo nằm trong dung sai đã đặt.
5. **Bàn giao:** tệp in, thông số in, bảng bù theo máy và vật liệu.
6. **Theo dõi:** co ngót theo lô vật liệu.

**Hay hỏng:** STL không có đơn vị nên to gấp 25,4 lần; lỗ in ra luôn nhỏ hơn thiết kế; in 14 giờ rồi mới biết không lắp được.

### 3. Bản vẽ 2D và DXF

1. **Chuẩn bị:** khung tên, lớp, nét, tỷ lệ theo quy định đơn vị.
2. **Bắt đầu từ:** [LibreCAD/LibreCAD](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-librecad-librecad); sửa DXF hàng loạt hoặc cho agent làm: [puran-water/autocad-mcp](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-puran-water-autocad-mcp) ở chế độ không cần AutoCAD.
3. **Làm:** làm trên bản sao → sửa theo lớp và tên khối → so trước sau: số đối tượng từng lớp, kích thước → xuất PDF đúng tỷ lệ → đo lại một kích thước trên PDF.
4. **Đạt khi:** phần không yêu cầu sửa giống hệt bản cũ; mở được ở phần mềm người nhận.
5. **Bàn giao:** DWG hoặc DXF, PDF, danh sách thay đổi, số lần sửa.
6. **Theo dõi:** phiên bản đang dùng ở xưởng có đúng bản mới nhất không.

**Hay hỏng:** chữ tiếng Việt thành ô vuông vì thiếu phông; kích thước bị gõ đè số tay; lệnh chạy xong được hiểu là thiết kế đúng.

### 4. Lắp ghép và trao đổi giữa phần mềm

1. **Chuẩn bị:** bên nhận dùng gì, cần sửa hay chỉ xem.
2. **Bắt đầu từ:** STEP cho khối, glTF để xem, 3MF để in. Đổi lưới nhiều định dạng: [assimp/assimp](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-assimp-assimp); làm sâu với STEP: [tpaviot/pythonocc-core](../27-3d-cad-bim-engineering/README.md#nt-pythonocc-core).
3. **Làm:** xuất → nhập ở phần mềm kia → so thể tích, kích thước bao, số chi tiết, đơn vị → kiểm giao nhau và khe hở của cụm → ghi điều bị mất: màu, dung sai, ràng buộc.
4. **Đạt khi:** thể tích từng chi tiết lệch dưới mức đặt trước; cụm không cắn nhau.
5. **Bàn giao:** tệp, bảng đối chiếu, danh sách thông tin bị mất.
6. **Theo dõi:** phiên bản phần mềm hai bên.

**Hay hỏng:** gửi lưới tam giác cho người cần sửa khối; mất tên chi tiết; đơn vị mặc định khác nhau.

### 5. Dựng mô hình bằng lời với AI

1. **Chuẩn bị:** phác tay có kích thước; danh sách kích thước bắt buộc.
2. **Bắt đầu từ:** để AI viết **mã** [CadQuery/cadquery](../27-3d-cad-bim-engineering/README.md#cadquery) hoặc OpenSCAD, đừng xin tệp lưới. Có sẵn giao diện: [Adam-CAD/CADAM](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-adam-cad-cadam) (GPL). Cho agent: [tangency-labs/solidcraft](../08-awesome-lists-learning/README.md#6c527-đồ-họa-3d--sơ-đồ) (tác giả ghi còn sớm, hợp chi tiết đơn giản).
3. **Làm:** tả bằng số và quan hệ, không bằng tính từ → dựng → mã đo từng kích thước → ảnh 4 hướng → sửa một chỗ mỗi lượt.
4. **Đạt khi:** mọi kích thước bắt buộc đo ra đúng bằng mã, không phải nhìn ảnh.
5. **Bàn giao:** mã có tham số, bảng đo.
6. **Theo dõi:** loại hình nào AI hay sai thì viết thành mẫu.

**Hay hỏng:** ảnh đẹp nhưng lỗ lệch 3 mm; AI bịa kích thước còn thiếu thay vì hỏi; tin điểm so sánh do tác giả công cụ tự công bố.

## BIM

### 6. Yêu cầu thông tin và kiểm IFC

1. **Chuẩn bị:** hợp đồng đòi thông tin gì, giai đoạn nào, phiên bản IFC nào.
2. **Bắt đầu từ:** viết yêu cầu bằng IDS, kiểm bằng IfcTester trong [IfcOpenShell/IfcOpenShell](../27-3d-cad-bim-engineering/README.md#ifcopenshell); kiểm cú pháp và lược đồ: [buildingSMART/validate](../27-3d-cad-bim-engineering/README.md#nt-buildingsmart-validate).
3. **Làm:** xuất IFC → kiểm lược đồ → kiểm IDS → báo lỗi theo mã phần tử → sửa ở mô hình gốc, không sửa ở IFC → xuất lại.
4. **Đạt khi:** đạt mọi yêu cầu bắt buộc; có ca cố ý thiếu để chắc bộ kiểm bắt được. IDS chỉ kiểm phần đã viết ra.
5. **Bàn giao:** IFC, tệp IDS, báo cáo, bảng ánh xạ thuộc tính.
6. **Theo dõi:** tỷ lệ phần tử thiếu thông tin qua từng lần nộp.

**Hay hỏng:** thuộc tính có tên nhưng rỗng; cấu hình xuất khác nhau giữa các máy; "đạt" vì luật không khớp phần tử nào.

### 7. Va chạm và bóc khối lượng

1. **Chuẩn bị:** các bộ môn dùng chung gốc tọa độ; bảng cặp nào kiểm với dung sai bao nhiêu.
2. **Bắt đầu từ:** IfcClash và IfcOpenShell cho kiểm tự động.
3. **Làm:** ghép mô hình → kiểm theo cặp ưu tiên → gộp va chạm cùng nguyên nhân → giao người, có hạn → khối lượng: lấy từ mô hình rồi **đếm tay 3 hạng mục** để đối chiếu.
4. **Đạt khi:** không còn va chạm mức nặng chưa có người nhận; khối lượng đối chiếu lệch dưới mức đặt trước.
5. **Bàn giao:** danh sách va chạm có ảnh và mã phần tử, bảng khối lượng ghi cách tính.
6. **Theo dõi:** va chạm mới sau mỗi lần cập nhật.

**Hay hỏng:** 4.000 va chạm không ai đọc; tính hai lần vì hai bộ môn cùng vẽ; khối lượng "từ BIM" nhưng mô hình chưa vẽ hết.

**Cần người quyết:** ai nhường ai khi hai bộ môn cắt nhau.

### 8. Tự động hóa Revit và AutoCAD

1. **Chuẩn bị:** phiên bản phần mềm thật ở máy người dùng; việc lặp đi lặp lại nhất.
2. **Bắt đầu từ:** việc nhỏ: công cụ có sẵn trong phần mềm. Cho agent: [mcp-servers-for-revit/mcp-servers-for-revit](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-mcp-servers-for-revit-mcp-servers-for-revit); bộ công cụ của chính chủ kho: [www-donghanhcungban-org/Dhcb-Tools](../23-own-repos-lessons/README.md#ch-dhcb-tools) (từ 11/2026 chỉ còn .NET 10, nên kiểm phiên bản Revit hỗ trợ).
3. **Làm:** chạy thử không ghi → hiện danh sách sẽ đổi → người duyệt → một giao dịch hoàn tác được → so trước sau.
4. **Đạt khi:** hoàn tác một lần là về như cũ; chạy trên bản sao dự án thật không hỏng gì ngoài phạm vi.
5. **Bàn giao:** lệnh, hướng dẫn, phiên bản hỗ trợ.
6. **Theo dõi:** lỗi sau mỗi lần nâng phiên bản phần mềm.

**Hay hỏng:** chạy thẳng trên mô hình trung tâm; cổng điều khiển nghe ra cả mạng; lệnh báo thành công nhưng đổi 0 phần tử.

### 9. Đưa mô hình 3D lên web

1. **Chuẩn bị:** thiết bị yếu nhất phải chạy được; có cần đo, chọn phần tử không.
2. **Bắt đầu từ:** [BabylonJS/Babylon.js](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-babylonjs-babylon.js); công trình: [pascalorg/editor](../08-awesome-lists-learning/README.md#6c527-đồ-họa-3d--sơ-đồ); địa cầu, khu đất: [CesiumGS/cesium](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-cesiumgs-cesium).
3. **Làm:** giảm lưới, gộp vật liệu → glTF, nén bằng [google/draco](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-google-draco) → tải dần → tách thông tin phần tử ra JSON → có ảnh thay thế khi không chạy được 3D.
4. **Đạt khi:** điện thoại tầm trung xoay mượt; tệp dưới ngân sách đã đặt; bấm vào đúng phần tử ra đúng thông tin.
5. **Bàn giao:** quy trình đổi tệp, ngân sách, danh sách trình duyệt.
6. **Theo dõi:** thời gian tải thật, lỗi hết bộ nhớ.

**Hay hỏng:** đẩy thẳng mô hình 800 MB; lộ thông tin mật nằm trong thuộc tính; lấy bộ giải nén từ địa chỉ không ghim phiên bản.

## Bản đồ

### 10. Hệ tọa độ và VN-2000

1. **Chuẩn bị:** hỏi người giao dữ liệu: hệ nào, kinh tuyến trục, múi mấy độ, thứ tự cột.
2. **Bắt đầu từ:** [OSGeo/gdal](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-osgeo-gdal) hoặc [geopandas/geopandas](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-geopandas-geopandas). Mã hay gặp: [EPSG:4756 VN-2000 địa lý](https://epsg.io/4756), [EPSG:3405 VN-2000 / UTM 48N](https://epsg.io/3405), và mã múi 3 độ theo địa phương như [EPSG:9210, kinh tuyến trục 105°45'](https://epsg.io/9210).
3. **Làm:** [khai báo hệ của dữ liệu khác với chuyển sang hệ khác](https://geopandas.org/en/stable/docs/user_guide/projections.html): `set_crs` chỉ gắn nhãn, `to_crs` mới đổi số → chuyển → kiểm bằng 3 điểm đã biết ngoài thực địa → tính diện tích trên hệ chiếu, không trên độ.
4. **Đạt khi:** 3 điểm kiểm lệch dưới dung sai công việc; hệ tọa độ ghi trong tệp và trong tài liệu.
5. **Bàn giao:** mã hệ, tham số chuyển đổi, bảng điểm kiểm.
6. **Theo dõi:** nguồn dữ liệu mới, tỉnh mới.

**Hay hỏng:** gắn nhầm nhãn WGS 84 cho số VN-2000, lệch cả trăm mét mà bản đồ vẫn hiện; đảo kinh độ và vĩ độ; dùng kinh tuyến trục của tỉnh cũ sau sáp nhập mà không hỏi.

**Cần người quyết:** dữ liệu dùng cho địa chính, pháp lý phải do đơn vị đo đạc có thẩm quyền xác nhận.

### 11. Phân tích không gian

1. **Chuẩn bị:** câu hỏi cụ thể; ranh giới và năm của dữ liệu.
2. **Bắt đầu từ:** [geopandas/geopandas](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-geopandas-geopandas); mạng đường: [gboeing/osmnx](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-gboeing-osmnx); trong trình duyệt: [Turfjs/turf](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-turfjs-turf); khám phá nhanh: [keplergl/kepler.gl](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-keplergl-kepler.gl).
3. **Làm:** sửa hình hỏng → cùng một hệ chiếu → chỉ mục không gian → nối, đệm, cắt → đếm trước và sau để biết mất bao nhiêu → kiểm tay 10 đối tượng trên ảnh vệ tinh.
4. **Đạt khi:** tổng khớp với số gốc; điểm nằm trên ranh giới được xử lý theo luật đã ghi.
5. **Bàn giao:** sổ tay chạy lại được, dữ liệu, bản đồ có nguồn và ngày.
6. **Theo dõi:** dữ liệu nền cập nhật.

**Hay hỏng:** khoảng cách đường chim bay cho bài toán đi lại; tô màu theo số tuyệt đối thay vì theo đầu người; điểm địa chỉ rơi hết về tâm thành phố.

### 12. Bản đồ trên web

1. **Chuẩn bị:** số điểm, có cần tìm địa chỉ, ngân sách bản đồ nền.
2. **Bắt đầu từ:** tìm MapLibre và nền có điều khoản rõ; ảnh lớn dạng COG: [developmentseed/titiler](../27-3d-cad-bim-engineering/README.md#n2-titiler); ứng dụng GIS dùng ngay: [opengeos/GeoLibre](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-opengeos-geolibre).
3. **Làm:** gom điểm khi thu nhỏ → tải theo vùng nhìn → chú giải và đơn vị → [ghi nguồn OpenStreetMap khi dùng dữ liệu của họ](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) → danh sách thay thế cho người không dùng được bản đồ.
4. **Đạt khi:** kéo mượt trên điện thoại với số điểm thật; ghi nguồn hiện rõ.
5. **Bàn giao:** khóa bản đồ giới hạn theo tên miền, cách cập nhật lớp.
6. **Theo dõi:** số lượt gọi nền bản đồ và tiền, lỗi định vị.

**Hay hỏng:** đẩy 50 nghìn điểm GeoJSON một lần; khóa API không giới hạn; ranh giới, tên địa danh nhạy cảm không ai kiểm.

### 13. Ảnh drone thành bản đồ và mô hình

1. **Chuẩn bị:** phép bay, vùng, độ chi tiết cần; điểm khống chế mặt đất.
2. **Bắt đầu từ:** [OpenDroneMap/ODM](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-opendronemap-odm) (AGPL); tái dựng vật thể: [alicevision/Meshroom](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-alicevision-meshroom); dọn lưới: [cnr-isti-vclab/meshlab](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-cnr-isti-vclab-meshlab).
3. **Làm:** [ít nhất 5 điểm khống chế, dự án lớn 8–10](https://docs.opendronemap.org/gcp/) → [chồng ảnh 70–80% cho bản đồ 2D, cao hơn khi có nhà cửa, cây cối](https://docs.opendronemap.org/flying/) → chạy thử ảnh thu nhỏ → chạy đủ → **giữ lại vài điểm không đưa vào tính** để kiểm sai số.
4. **Đạt khi:** sai số ở các điểm giữ lại nằm trong mức cần; không vùng nào thủng hoặc nhòe.
5. **Bàn giao:** ảnh trực giao, mô hình độ cao, báo cáo sai số, hệ tọa độ.
6. **Theo dõi:** sai số theo loại địa hình.

**Hay hỏng:** báo sai số của chính điểm đã dùng để tính; mặt nước và kính tạo hình rác; độ cao so với elip bị hiểu là độ cao mặt đất.

**Cần người quyết:** quy định bay và dùng ảnh ở khu vực đó.

### 14. Kho dữ liệu không gian lớn

1. **Chuẩn bị:** dung lượng, ai đọc, đọc theo vùng hay theo thời gian.
2. **Bắt đầu từ:** véc tơ: GeoParquet với [geoparquet/geoparquet-io](../27-3d-cad-bim-engineering/README.md#nt-geoparquet-io); ảnh: COG; danh mục: STAC với [stac-utils/pystac](../27-3d-cad-bim-engineering/README.md#n2-pystac).
3. **Làm:** chọn phiên bản đặc tả mà công cụ đọc của bạn **hỗ trợ** (đặc tả [opengeospatial/geoparquet](../27-3d-cad-bim-engineering/README.md#nt-opengeospatial-geoparquet) đã có bản 2.0) → sắp theo vị trí → thêm khung bao → kiểm bằng `gpio check` trong CI → ghi danh mục.
4. **Đạt khi:** truy vấn một huyện chỉ đọc phần nhỏ của tệp; hai công cụ khác nhau đọc ra cùng số.
5. **Bàn giao:** lược đồ, hệ tọa độ, phiên bản, giấy phép dữ liệu.
6. **Theo dõi:** tệp vụn, truy vấn quét hết.

**Hay hỏng:** hàng nghìn shapefile trùng tên; công cụ kiểm cũ hơn bản đặc tả nên báo sai; thiếu giấy phép nguồn.

## Mô phỏng

### 15. Mô phỏng dòng chảy, độ bền

1. **Chuẩn bị:** câu hỏi quyết định gì; điều kiện biên có nguồn; một ca đã biết đáp số.
2. **Bắt đầu từ:** phần mềm kỹ sư đang được phép dùng; tính tay để biết cỡ con số trước.
3. **Làm:** chạy ca đã biết → chạy bài thật với lưới thô, vừa, mịn: [nên có ba mức lưới, tỷ lệ mịn dần từ 1,1 trở lên, và hệ số an toàn 1,25 khi so ba lưới, 3,0 khi chỉ có hai](https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html) → đổi từng giả định xem kết quả nhạy với gì → so với số đo thật.
4. **Đạt khi:** kết quả kèm khoảng sai số do lưới; ca đã biết khớp; kết luận không đổi khi giả định xê dịch hợp lý.
5. **Bàn giao:** tệp vào, phiên bản phần mềm, bảng lưới, giả định.
6. **Theo dõi:** đối chiếu khi có số đo mới.

**Hay hỏng:** hình màu đẹp nhưng biên sai; đỉnh ứng suất ở góc nhọn tăng mãi khi mịn lưới; dùng [ProjectPhysX/FluidX3D](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-projectphysx-fluidx3d) cho việc thương mại dù giấy phép chỉ cho phi thương mại.

**Cần người quyết:** kết luận an toàn do kỹ sư có thẩm quyền ký.

### 16. Ghép nhiều mô hình với FMI

1. **Chuẩn bị:** ai cấp khối nào, đơn vị từng tín hiệu, phiên bản FMI.
2. **Bắt đầu từ:** [CATIA-Systems/FMPy](../27-3d-cad-bim-engineering/README.md#n2-fmpy) kiểm và chạy từng khối; ghép cả hệ: [OpenModelica/OMSimulator](../27-3d-cad-bim-engineering/README.md#nt-openmodelica-omsimulator) (AGPL cho người ngoài hiệp hội) hoặc [modelon-community/PyFMI](../27-3d-cad-bim-engineering/README.md#nt-modelon-pyfmi).
3. **Làm:** kiểm từng khối riêng → so với kết quả tham chiếu của người cấp → ghép dần hai khối một → giảm nửa bước thời gian, xem kết quả có đổi không.
4. **Đạt khi:** giảm bước mà kết quả gần như không đổi; năng lượng, khối lượng không tự sinh ra.
5. **Bàn giao:** sơ đồ nối, đơn vị, bước, kết quả tham chiếu.
6. **Theo dõi:** khối được nhà cung cấp thay bản mới.

**Hay hỏng:** khối FMU là **mã máy**, tệp lạ chạy được bất cứ gì; radian nối vào độ; kiểm lược đồ đạt rồi tưởng mô hình đúng.

### 17. Vật lý thời gian thực, robot

1. **Chuẩn bị:** cần giống thật tới đâu; cần chạy lại ra y hệt không.
2. **Bắt đầu từ:** game, VR: [jrouwe/JoltPhysics](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-jrouwe-joltphysics); học tăng cường, robot bằng Python: [bulletphysics/bullet3](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-bulletphysics-bullet3).
3. **Làm:** bước thời gian cố định → đơn vị mét, kilôgam, giây → khối lượng và ma sát đo từ vật thật → thử rơi, trượt, va có đáp số → ngẫu nhiên hóa tham số trước khi mang ra robot thật.
4. **Đạt khi:** thử cơ bản khớp công thức; ra robot thật tỷ lệ thành công báo riêng.
5. **Bàn giao:** tham số, hạt giống ngẫu nhiên, phiên bản.
6. **Theo dõi:** lệch giữa mô phỏng và thật.

**Hay hỏng:** vật xuyên nhau vì bước quá lớn; khối lượng mặc định bằng 1; coi thắng trong mô phỏng là xong.

**Cần người quyết:** chạy trên máy móc thật có người giữ nút dừng.

## Nguồn và giới hạn

NASA, OpenDroneMap, GeoPandas, epsg.io và OSM Foundation đọc ngày 27/12/2026. epsg.io là bản sao của CSDL EPSG, không phải văn bản pháp quy Việt Nam. Trang IDS của buildingSMART từ chối truy cập; phần IDS dựa trên [mục 27](../27-3d-cad-bim-engineering/README.md). Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo.

[ruvnet/RuView](../27-3d-cad-bim-engineering/README.md#anhkysuai-2026-11-23-ruvnet-ruview) nằm trong hạng mục `simulation` nhưng là thử nghiệm cảm nhận bằng WiFi; tuyên bố đo nhịp tim chưa được tái lập nên không đưa vào bước nào. Chi tiết công cụ: [mục 27](../27-3d-cad-bim-engineering/README.md).
