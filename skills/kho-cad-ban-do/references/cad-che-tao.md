# CAD bằng mã và chế tạo

Mặc định: build123d hoặc CadQuery, xuất STEP. Đừng xin AI tệp lưới khi còn phải sửa. Tệp mô hình là mã Python chạy được: tệp lạ thì đọc trước khi chạy.

## Dựng cho khỏi vỡ

1. Đặt tên mọi kích thước. Kích thước suy ra thì viết bằng công thức, không gõ số.
2. Khối chính, phần gắn kết, lỗ và rãnh, cuối cùng bo và vát.
3. Dao cắt nhô ra khỏi mặt khoảng 1 mm, khối ghép lún vào thân khoảng 1 mm (solidcraft). Mặt trùng khít mặt là nguồn lỗi phép hợp.
4. Khoang chứa thiết bị: lấy kích thước **lớn nhất** theo dung sai của thiết bị, cộng khe hở, cộng chỗ cho dây và đầu cắm.
5. Mặt, cạnh chọn theo vị trí hoặc tính chất, không theo số thứ tự; số thứ tự đổi khi sửa hình.

Chỗ im lặng của build123d (text-to-cad):

- `khoi.fillet(r, canh)` bỏ qua cạnh không thuộc `khoi`; `bd.fillet` với cạnh giữ từ trước phép cắt trả về khối chưa cắt. Luôn chọn lại cạnh.
- `a + b` làm mất nhãn, màu, vật liệu của từng phần. Cần giữ thì ghép cụm.
- `.located()` **thay** vị trí, `.moved()` **cộng dồn**.
- Khung bao có thể lỏng hơn vật thật: `bounding_box(optimal=False)` nhanh nhưng rộng. Đo kích thước tới hạn bằng khoảng cách giữa hai mặt.

## Phép kiểm tối thiểu

| Kiểm | Bắt được | Không bắt được |
|---|---|---|
| Khối hợp lệ, đúng số khối | Phép hợp hỏng, mảnh rời | Sai kích thước |
| Khung bao | Sai cỡ, sai đơn vị | Lỗ lệch |
| Thể tích so với tính tay | Mất lỗ, bo không chạy | Lỗ đúng cỡ nhưng sai chỗ |
| Vị trí, đường kính từng lỗ | Lỗ lệch, lỗ thiếu | Độ bền |
| Giao nhau và khe hở của cụm | Cắn nhau | Trình tự lắp |

Thể tích một mình không đủ: dời lỗ đi 3 mm thì thể tích không đổi. Tiêm một lỗi (dời lỗ, bỏ bo) để chắc bộ kiểm báo trượt.

## In 3D

Mốc cho máy sợi nhựa phổ thông (text-to-cad); máy của bạn khác thì in mẫu thử:

| Đặc điểm | Mốc |
|---|---|
| Góc nghiêng so với bàn in | từ 45° trở lên thì khỏi đỡ |
| Bắc cầu | tới 5 mm |
| Lỗ nằm ngang để tròn | tới 10 mm, lớn hơn đổi sang hình giọt nước |
| Thành mỏng nhất | 0,8 mm (hai đường in của vòi 0,4) |
| Khe hở lắp sau khi in | khoảng 0,3 mm |
| Khe hở khớp in liền | khoảng 0,76 mm |
| Vật rỗng (không áp cho máy sợi) | máy bột: lỗ thoát từ 3,5 mm mỗi khoang; máy nhựa lỏng: có lỗ thoát, thành từ 2 mm |

- Hướng đặt quyết định độ bền: tách lớp là chỗ yếu. Đặt lực kéo **dọc** lớp.
- Kiểm lưới: kín, mặt quay đúng chiều, thể tích dương. Kín chưa chắc là khối đúng.
- Xuất 3MF khi được vì mang đơn vị. STL thì ghi đơn vị vào tên tệp và phiếu giao.
- Đọc lại thông số từ G-code trước khi in dài. In mẫu nhỏ phần lắp ghép trước.

## Phay, khoan

Mốc của Hubs qua text-to-cad:

- Góc trong đứng không thể vuông: bán kính ít nhất bằng nửa dao, nên từ một phần ba chiều sâu.
- Hốc sâu tới 4 lần bề rộng; lỗ sâu tới 4 lần đường kính, lỗ từ 1 mm.
- Thành từ 0,8 mm với kim loại, 1,5 mm với nhựa.
- Ren: mô hình để lỗ khoan mồi, ren ghi ở bản vẽ. Vẽ xoắn thật chỉ làm nặng tệp.

## Tôn chấn

- Bán kính trong từ bằng bề dày; bán kính ngoài bằng trong cộng bề dày, đồng tâm.
- Mép chấn: cao từ `2 × bề dày + bán kính trong`, đo từ mặt **ngoài** của góc chấn, tức là còn ít nhất một bề dày đoạn thẳng sau chỗ uốn.
- Lỗ: đường kính từ bằng bề dày; mép lỗ cách **chỗ bắt đầu bán kính chấn** (đường tiếp tuyến, không phải đường tâm chấn) từ 2 lần bề dày; cách mép phôi từ 1 lần; cách nhau từ 2 lần. Xưởng đo theo mốc khác thì quy đổi trước khi so.
- Phôi trải: `chiều dài cung = góc (radian) × (bán kính trong + K × bề dày)`. K lấy từ **bảng của xưởng** theo vật liệu và dao; đừng dùng số trên mạng cho hàng thật.
- Chiếu bóng chi tiết đã chấn xuống mặt phẳng không ra phôi trải.

## DXF để cắt

- Ghi đơn vị. Bản R12 không có ô khai đơn vị, nên viết đơn vị vào tên tệp và phiếu.
- Đường cắt là vòng kín, một lớp riêng, không có nét chồng nhau; nét chồng bị cắt hai lần.
- Chữ đổi thành đường nét, nếu không máy bên kia thay phông, mất dấu tiếng Việt.
- Bù bề rộng vết cắt **một lần**: xưởng bù hay bạn bù, hỏi trước.
- Cắt thử một hình vuông có kích thước biết trước.
