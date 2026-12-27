---
name: kho-cad-ban-do
description: "Dựng mô hình CAD tham số bằng mã, chuẩn bị in 3D và gia công, bản vẽ, trao đổi STEP và DXF, kiểm IFC và BIM, xử lý bản đồ, hệ tọa độ VN-2000, ảnh bay, tính bền và mô phỏng. Dùng khi cần chi tiết cơ khí hoặc đồ gá, tệp xuất ra sai kích thước, bản đồ lệch vài trăm mét, tọa độ không rõ kinh tuyến trục, tính diện tích hoặc vùng đệm, IFC thiếu thông tin, kết quả mô phỏng chưa biết có tin được. Keywords: CAD, build123d, CadQuery, STEP, DXF, IFC, IDS, BIM, GIS, VN-2000, EPSG, drone, FEA, simulation."
---

# CAD, BIM, bản đồ và mô phỏng

Hình nhìn đúng không phải bằng chứng. Viết **con số phải đạt** trước khi dựng, rồi đo trên tệp đã xuất và mở lại, không đo trên biến trong mã. Mọi con số mang theo đơn vị, gốc và hệ của nó.

## Chọn nhánh

| Tình huống | Làm |
|---|---|
| Dựng hoặc sửa chi tiết, in 3D, phay, chấn tôn, cắt DXF | [CAD và chế tạo](references/cad-che-tao.md) |
| Bản vẽ, trao đổi STEP, IFC, IDS, va chạm, khối lượng | [bản vẽ và BIM](references/ban-ve-bim.md) |
| Tọa độ, VN-2000, phân tích, ảnh bay, bản đồ web | [bản đồ và tọa độ](references/ban-do-toa-do.md) |
| Tính bền, dòng chảy, mô phỏng hàng đợi, robot | [mô phỏng](references/mo-phong.md) |
| Chỉ có hai con số tọa độ, không biết hệ nào | `python3 -I scripts/doan_he_toa_do.py --help` |

## Quy trình

1. **Chốt hợp đồng số.** Đơn vị, gốc, hướng trục hoặc hệ tọa độ, cách chế tạo, vật liệu, dung sai, người nhận dùng phần mềm gì. Thiếu hoặc mâu thuẫn thì hỏi; phải đi tiếp thì ghi thành giả định có đánh dấu.
   Xong khi: có bảng `đại lượng · giá trị · đơn vị · nguồn`, không dòng nào có nguồn là "đoán" mà chưa đánh dấu.
2. **Viết phép kiểm trước.** Mỗi yêu cầu một phép đo có số mong đợi và sai lệch cho phép.
   Xong khi: phép kiểm báo trượt khi cố ý làm sai một kích thước hoặc một điểm.
3. **Dựng từ thô tới tinh.** Khối chính, lỗ và rãnh, sau cùng mới bo, vát. Bản đồ: khai báo hệ, chuyển hệ, sửa hình hỏng, rồi mới phân tích.
   Xong khi: mọi phép kiểm ở bước 2 đạt trên mô hình trong bộ nhớ.
4. **Thử hai đầu dải tham số** rồi quay về giá trị ban đầu. Mô phỏng: đổi lưới hoặc bước thời gian.
   Xong khi: hai đầu dải không vỡ hình, và kết quả quay về trùng lúc đầu.
5. **Xuất, mở lại bằng tiến trình khác, đo lại.** Tốt nhất là một phần mềm khác.
   Xong khi: kích thước bao, số khối, thể tích hoặc số đối tượng và tọa độ điểm mốc khớp trong sai lệch đã đặt.
6. **Nhìn ảnh để tìm cái phép đo không thấy.** Bốn hướng cho chi tiết, chồng ảnh nền cho bản đồ.
   Xong khi: từng điểm bất thường đã thành một phép đo hoặc được giải thích.
7. **Giao kèm danh sách chưa kiểm** và người phải ký.
   Xong khi: người nhận biết rõ phần nào đã đo, phần nào mới là giả định.

## Bẫy

- Bỏ hoặc thu nhỏ một chi tiết đã yêu cầu để mô hình hết báo lỗi là làm ra **thiết kế khác**. Phải nói ra, không được im lặng.
- build123d: gọi bo cạnh với cạnh lấy từ khối **trước** khi cắt có thể bỏ qua cạnh đó, hoặc trả về khối chưa cắt, không báo lỗi. Chọn lại cạnh từ khối cuối và kiểm thể tích đổi.
- Kích thước bộ phận mua sẵn (động cơ, ổ bi, đầu nối) không được viết từ trí nhớ. Lấy từ bản vẽ của hãng hoặc đo vật thật.
- STL không mang đơn vị; STEP thường không mang dung sai, cơ tính. glTF tính bằng mét, trục Y hướng lên. Lưới tam giác không biến lại thành khối STEP thật.
- `set_crs` chỉ dán nhãn, `to_crs` mới đổi số. Tọa độ nằm trong khoảng "trông giống" kinh vĩ độ không chứng minh được hệ.
- Dán nhãn WGS 84 cho số VN-2000: bản đồ vẫn hiện, lệch cỡ trăm mét. Trong tệp đo đạc trong nước, cột X thường là hướng **Bắc**.
- Không tính diện tích, khoảng cách, vùng đệm trên độ, cũng không trên Web Mercator.
- Báo sai số ảnh bay bằng chính các điểm khống chế đã dùng để tính là tự chấm bài mình.
- IFC đạt lược đồ, IDS đạt hết có thể vì luật **không khớp phần tử nào**. Xem số phần tử được áp dụng.
- Đỉnh ứng suất ở góc nhọn hoặc mép ngàm tăng mãi khi mịn lưới: không phải số để đọc.
- Đổi tên hình, bản ghi "chạy xong" của phần mềm hay mã thoát 0 không cho biết có bao nhiêu phần tử đã đổi. Đọc lại giá trị.

## Kiểm trước khi báo xong

- [ ] Đo trên tệp đã xuất và mở lại, có số mong đợi bên cạnh.
- [ ] Phép kiểm đã từng báo trượt với lỗi cố ý.
- [ ] Bản đồ: ít nhất 3 điểm đã biết, trải khắp vùng, lệch dưới dung sai công việc.
- [ ] Đếm đối tượng trước và sau mỗi phép nối, cắt, lọc.
- [ ] Mô phỏng: có tính tay cỡ con số, có nghiên cứu lưới hoặc bước.
- [ ] Không có dung sai, cấp bền, hệ số nào do AI tự nghĩ ra.
- [ ] Ghi rõ phần chưa kiểm được.

## Cần người quyết

Kỹ sư có thẩm quyền ký bản vẽ chế tạo, tính bền, kết cấu, thiết bị nâng, thiết bị chịu áp, mọi thứ mà hỏng thì có người bị thương. Đơn vị đo đạc có thẩm quyền xác nhận dữ liệu địa chính, mốc giới. Người chịu trách nhiệm quyết định phép bay, điều khiển máy thật, bộ môn nào nhường khi va chạm. AI soạn, tính lại và kiểm chéo.

## Giao lại

Mã nguồn có tham số, tệp trung gian (STEP, IFC, GeoPackage), bảng `yêu cầu · mong đợi · đo được · cách đo`, đơn vị và mã hệ tọa độ, phiên bản phần mềm, giả định, phần chưa kiểm, người cần ký.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
