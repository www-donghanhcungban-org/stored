# Bản đồ và hệ tọa độ

## Năm điều phải biết trước khi động vào số

1. Hệ và gốc: VN-2000, WGS 84, HN-72 hay tọa độ giả định của công trường.
2. Kinh tuyến trục và múi 3 độ hay 6 độ.
3. Cột nào là Bắc, cột nào là Đông.
4. Độ cao so với gì: mặt nước biển (mốc quốc gia) hay elipxoit (máy định vị, ảnh bay).
5. Đơn vị, và đo năm nào.

Hỏi người giao dữ liệu bằng đúng năm câu này. Không hỏi được thì chạy script ở cuối trang, rồi kiểm bằng điểm mốc.

## VN-2000

| Mã | Là gì |
|---|---|
| EPSG:4756 | VN-2000, kinh vĩ độ |
| EPSG:3405 | VN-2000, múi 6 độ, trục 105°, hệ số 0,9996 |
| EPSG:9210 | VN-2000, múi 3 độ, trục 105°45', hệ số 0,9999 |

- Bản đồ địa chính dùng múi 3 độ, hệ số 0,9999, kinh tuyến trục **theo tỉnh**. Tra Phụ lục số 01 của Thông tư 26/2024/TT-BTNMT, bản đã thay bởi khoản 5 Điều 8 Thông tư 23/2025/TT-BNNMT (hiệu lực 01/07/2025); đừng đọc từ trí nhớ, và hỏi xem đã có văn bản mới hơn chưa.
- Bản đồ lập **trước** sáp nhập giữ nguyên trục cũ, nên một tỉnh mới có nhiều trục: TP. Hồ Chí Minh có cả 105°45' và 107°45'. Bảng chép lại trên mạng hay rơi mất trục thứ hai. Hỏi từng tệp, đừng suy từ tên tỉnh hiện tại.
- Nhầm trục 15 phút đẩy vị trí đi khoảng 27 km, dễ thấy. Nhầm hệ số 0,9996 với 0,9999 chỉ lệch vài trăm mét, nhầm gốc cỡ trăm mét: hai lỗi này mắt thường bỏ qua.
- Hồ sơ đo đạc trong nước ghi X là Bắc, Y là Đông (Thông tư 26/2024: tại xích đạo X = 0, trên kinh tuyến trục Y = 500 km), ngược thói quen của phần mềm bản đồ. Đừng đoán theo tên cột: ở Việt Nam số Bắc từ khoảng 0,9 tới 2,6 triệu, số Đông thường dưới 1 triệu.
- Bộ 7 tham số chuyển sang WGS 84 có hai quy ước dấu góc xoay. Chép đúng số mà sai quy ước vẫn ra kết quả trông hợp lý. Lấy tham số từ văn bản đang hiệu lực, và chỉ tin sau khi khớp điểm mốc.

## Chuyển hệ cho đúng

```python
from pyproj import Transformer
from pyproj.transformer import TransformerGroup

nhom = TransformerGroup(9210, 4326, always_xy=True)
for t in nhom.transformers:
    print(t.description, t.accuracy)      # -1 nghĩa là không biết độ chính xác

doi = Transformer.from_crs(9210, 4326, always_xy=True, allow_ballpark=False)
kinh, vi = doi.transform(dong, bac, errcheck=True)
```

- `always_xy=True` cố định thứ tự (Đông, Bắc) hoặc (kinh, vĩ). Thiếu nó thì thứ tự theo định nghĩa của từng mã.
- `allow_ballpark=False` chặn phép chuyển bỏ qua dời gốc: chính là cách lệch trăm mét mà không báo.
- Đi rồi về khớp chỉ chứng tỏ phép tính ổn, không chứng tỏ đúng hệ.
- Kiểm bằng ít nhất 3 điểm mốc **trải ra các góc** vùng, không dồn một chỗ.

## Phân tích

- Đo diện tích, khoảng cách, vùng đệm trên hệ chiếu hợp vùng. Hai múi thì chọn một hệ chung cho cả bài và ghi sai số.
- Sửa hình hỏng bằng `make_valid()`, rồi so diện tích, kiểu hình, số đối tượng: phép này có thể tách một mảnh thành nhiều. `buffer(0)` không tương đương.
- `within` và `contains` **không** tính điểm nằm đúng trên ranh; `intersects` và `covers` có tính. Ghi luật dùng cho điểm trên ranh.
- `sjoin` nhân dòng khi một điểm khớp nhiều vùng. `sjoin_nearest` trả mọi kết quả hòa và không có tham số `k`. Đếm trước, sau; kiểm khóa trùng.
- Mã cũ hay gặp: `op=` nay là `predicate=`, `unary_union` nay là `union_all()`.
- Hỏi "khoảng cách" là đường chim bay hay đường đi. "Trong 30 phút xe chạy" cần mạng đường, vùng đệm tròn cho đáp án sai.
- Tô màu theo tỷ lệ (trên người, trên diện tích), không theo số tuyệt đối.

## Ảnh và raster

- Dữ liệu phân loại lấy mẫu lại bằng láng giềng gần nhất. Nội suy tạo ra loại đất không tồn tại.
- Kiểu số nguyên không dấu trừ nhau bị tràn vòng: đổi sang số thực trước khi tính chỉ số. Áp hệ số và độ lệch của sản phẩm trước khi lấy tỷ lệ kênh.
- Nén và chia ô chưa phải là COG. Ghi bằng trình điều khiển COG rồi kiểm bằng công cụ kiểm.
- Cắt ảnh trả về phép định vị mới: ghi lại cả chiều rộng, cao và phép đó.

## Ảnh bay

- Từ 5 điểm khống chế, khu lớn 8–10; chồng ảnh 70–80%, nhiều hơn khi có nhà và cây (OpenDroneMap).
- Giữ lại vài điểm **không đưa vào tính** làm điểm kiểm. Báo sai số riêng cho phương ngang và phương đứng ở các điểm này.
- Rải điểm gần các góc, giữa khu và chỗ cao thấp, lùi vào trong ranh 10–30 m để mỗi điểm có trong ít nhất 5 ảnh. Đánh dấu mỗi điểm trên từ 3 ảnh; ít hơn thì ODM chỉ cảnh báo rồi chạy tiếp (OpenDroneMap). Dồn giữa khu thì mép cong lên mà báo cáo vẫn đẹp.
- Mặt nước, kính, cây lay động cho hình rác: khoanh vùng loại ra trước khi tính khối lượng.

## Lưu và phục vụ

- PostGIS: ghi SRID ngay ở kiểu cột. Dùng `geometry` với hệ chiếu cho một vùng, `geography` khi phủ rộng và cần mét. Truy vấn gần nhất, bán kính phải có chỉ mục GiST.
- GeoParquet thiếu khóa `crs` nghĩa là kinh vĩ độ kiểu WGS 84; `crs` ghi `null` nghĩa là không biết. Mặc định ghi bản 1.1; bản 2.0 chỉ khi mọi bên đọc được.
- Bản đồ web: dưới 100 điểm dùng ghim thường, tới 10.000 dùng lớp ký hiệu vẽ bằng GPU, hơn nữa thì gộp cụm; dưới 5 MB dùng GeoJSON, trên 20 MB dùng ô véc tơ (Mapbox).
- Khóa bản đồ phía trình duyệt: chỉ quyền đọc, giới hạn tên miền, mỗi môi trường một khóa. Khóa bí mật không bao giờ ra trình duyệt.
- Ghi nguồn OpenStreetMap khi dùng dữ liệu của họ. Ranh giới và địa danh nhạy cảm cần người duyệt trước khi công bố.

## Script gợi ý kinh tuyến trục

```bash
python3 -I scripts/doan_he_toa_do.py --cap 1192000 603000 --kinh-do 106.70 --vi-do 10.78
```

Đổi dấu phẩy thập phân thành dấu chấm trước khi chạy: `1192480,25` viết là `1192480.25`. Nhận hai số đúng thứ tự trong tệp và vị trí gần đúng của hiện trường, trả về các trục và thứ tự cột khớp. Mã thoát 2 là không có ứng viên, 1 là sai đầu vào. Script bỏ qua phép dời gốc và không thử HN-72: số HN-72 chỉ lệch vài trăm mét nên vẫn lọt vào danh sách dưới tên VN-2000. Kết quả là **câu hỏi để hỏi lại**, không phải kết luận.
