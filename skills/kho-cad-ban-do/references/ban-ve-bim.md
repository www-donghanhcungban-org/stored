# Bản vẽ, trao đổi tệp và BIM

## Bản vẽ

- Kích thước trên bản vẽ lấy bằng phép đo mô hình, không gõ tay. Kích thước gõ đè là lỗi chờ ngày nổ.
- Dung sai chỉ đến từ yêu cầu: lắp ghép, hãng, tiêu chuẩn đơn vị. Không có thì ghi "chưa có dung sai, cần người thiết kế", đừng tự điền một cấp chung cho đẹp.
- Hỏi phép chiếu. Skill bản vẽ của text-to-cad mặc định góc thứ ba; nhiều xưởng trong nước đọc góc thứ nhất. Đặt ký hiệu phép chiếu vào khung tên.
- Công cụ đó chưa có hình cắt và hình trích. Chi tiết cần hình cắt thì vẽ ở phần mềm CAD, đừng thay bằng câu chữ.
- Xuất PDF rồi đo lại một kích thước theo tỷ lệ in thật.
- Sửa DWG hoặc DXF cũ: làm trên bản sao, so số đối tượng từng lớp trước và sau. Phần không được yêu cầu sửa phải giống hệt.

## Trao đổi giữa phần mềm

| Cần | Định dạng | Mất gì |
|---|---|---|
| Bên kia sửa khối | STEP | Cây lệnh, dung sai, cơ tính |
| Xem trên web | glTF hoặc GLB | Khối chính xác; đơn vị là mét, trục Y lên |
| In 3D | 3MF | Khối chính xác |
| Cắt phẳng | DXF | Mọi thứ ngoài đường nét |
| Công trình, nhiều bộ môn | IFC | Ràng buộc và họ của phần mềm gốc |

CadQuery có tham số đơn vị ở **cả hai** đầu: `unit` và `outputUnit` khi xuất, `unit` khi nhập STEP. Ghi rõ cả hai. Bằng chứng xuất đúng là nhập lại trong tiến trình sạch rồi so khung bao và thể tích.

So hai lần xuất bằng số khối, khung bao, thể tích, tâm khối. Đừng so mã băm tệp: nhân hình học đổi bản là byte đổi dù hình không đổi.

## IFC và IDS

Bốn cổng tách rời, đạt cổng này không nói gì về cổng kia:

1. **Cú pháp và lược đồ IFC**: `ifcopenshell.validate`, hoặc dịch vụ kiểm của buildingSMART.
2. **Tệp IDS hợp lệ** theo lược đồ của nó. IfcTester mặc định không gọi bước kiểm riêng này khi mở tệp.
3. **Yêu cầu thông tin**: IfcTester chấm mô hình theo IDS.
4. **Nghiệp vụ**: khối lượng, cao độ, tên tầng, phân loại đúng thực tế. Không công cụ nào ở trên làm thay.

Cách làm:

- Viết IDS từ hợp đồng: phần tử nào, thuộc tính nào, ở giai đoạn nào. Tách phần **áp dụng cho** với phần **đòi hỏi**.
- Báo cáo phải có cột "số phần tử được áp dụng". Bằng 0 là chưa kiểm gì, kể cả khi hiện màu xanh.
- Có mô hình mẫu cố ý thiếu thuộc tính, thuộc tính rỗng, sai đơn vị để thử bộ luật.
- Lỗi thì sửa ở mô hình gốc rồi xuất lại. Sửa thẳng IFC là lần xuất sau mất.
- Ghi cấu hình xuất: hai máy cùng mô hình mà khác cấu hình sẽ ra IFC khác nhau.
- Chốt phiên bản IFC với bên nhận (2x3, 4, 4.3). Phần mềm đọc được bản này không suy ra đọc được bản kia.
- Trao đổi va chạm bằng BCF: kiểm phiên bản BCF bên nhận hỗ trợ và mã GUID còn khớp với bản mô hình hiện tại.

## Va chạm và khối lượng

- Trước khi kiểm: các bộ môn trùng gốc và trùng hướng. Lấy một điểm trục chung, so tọa độ ở mọi mô hình.
- Kiểm theo cặp có ưu tiên, có dung sai riêng. Gộp các va chạm cùng nguyên nhân thành một việc, có người và hạn.
- Khối lượng: tính tay 3 hạng mục (một lớn, một có lỗ mở, một lặp nhiều) để đối chiếu (đề xuất). Tìm phần tử hai bộ môn cùng vẽ và phần chưa vẽ.
- Ghi cách tính: thể tích trừ lỗ hay chưa, diện tích mặt trong hay ngoài.

## Tự động hóa Revit, AutoCAD

1. Chạy thử không ghi, hiện danh sách phần tử sẽ đổi kèm số phiên bản mô hình.
2. Người duyệt đúng danh sách đó. Mô hình đã đổi thì danh sách hết hiệu lực.
3. Một giao dịch, hoàn tác được. Làm trên bản sao trước, không chạy thẳng lên mô hình trung tâm.
4. Đọc lại giá trị sau lệnh. Quá thời gian chờ không có nghĩa là chưa chạy: kiểm trước khi chạy lại.
5. "Thành công" mà đổi 0 phần tử là thất bại.
