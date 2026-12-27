# Email và hóa đơn

## Tên miền gửi

- SPF chỉ có **một** bản ghi mỗi tên miền; thêm nhà cung cấp là sửa bản ghi cũ. Hai bản ghi là hỏng cả hai. Tối đa 10 lượt tra DNS.
- DKIM bật ở **từng** dịch vụ gửi. DMARC cần tên miền ở dòng `From` khớp với SPF hoặc DKIM: gửi qua dịch vụ ngoài mà chỉ qua SPF bằng tên miền của họ thì vẫn trượt.
- DMARC bắt đầu `p=none` kèm địa chỉ nhận báo cáo, đọc vài tuần để thấy hết nơi đang gửi thay mình (kế toán, CRM, máy in), rồi mới lên `quarantine`. Lên thẳng thì mất thư của hệ thống bị quên.
- Tách tên miền con cho thư giao dịch và thư quảng cáo. Danh sách quảng cáo xấu không kéo theo thư mật khẩu, hóa đơn. Nhiều dịch vụ thư giao dịch cấm gửi quảng cáo.

## Gửi

- **Khóa chống trùng** theo nghiệp vụ: `(loại thư, mã đơn, người nhận)`, ràng buộc duy nhất, chèn trước khi gửi. Dịch vụ gửi có tham số chống trùng thì truyền cùng khóa đó.
- Hết giờ chờ lúc gọi API gửi thư nghĩa là **không biết**. Đánh dấu "chưa rõ" rồi tra nhật ký của nhà cung cấp, đừng gửi lại ngay. Thư nhắc trùng thì phiền, thư "đã trừ tiền" trùng thì khách gọi.
- **Kiểm lại điều kiện lúc gửi**, không phải lúc lên lịch. Khách vừa trả tiền mà vẫn nhận thư đòi nợ là lỗi hay gặp nhất của luồng nhắc hạn.
- API trả 200 là đã **nhận**, chưa phải đã tới. Nghe sự kiện trả lại và khiếu nại. Trả lại cứng thì ngừng gửi vĩnh viễn; trả lại mềm để nhà cung cấp tự thử.
- Biến thiếu phải làm hỏng thư, không gửi `Xin chào ,`. Thoát ký tự HTML ở mọi giá trị do người dùng nhập, kể cả tên.
- Có bản chữ thường. Thư định kỳ có `List-Unsubscribe` kèm hủy một chạm qua `POST`; đường dẫn hủy kiểu bấm là hủy ngay sẽ bị bộ quét thư kích hoạt.
- Môi trường thử: thay người nhận ở **tầng gửi** bằng hộp thư nội bộ. Dữ liệu thật chép sang môi trường thử là nguồn của phần lớn vụ gửi nhầm.
- Gửi lô: 10 người trong nhà → 1% → còn lại, có nút dừng. Ngưỡng dừng theo Cloudflare: trả lại cứng trên 2%, khiếu nại trên 0,1%.
- Tỷ lệ mở bị thổi phồng vì hộp thư tải sẵn ảnh. Đo lượt bấm hoặc việc khách làm tiếp.

## Nhắc nợ và thu lại

- Lịch nhắc tính từ ngày đến hạn **đang lưu**, đọc lại mỗi lần. Khách đổi hạn thì lịch theo.
- Mỗi lần thu lại là một **lần mới** nên cần khóa mới; chạy lại cùng một lần thì giữ khóa cũ. Dùng một khóa cho mọi lần thì cổng thanh toán trả lại đúng lời từ chối cũ.
- Trước mỗi lần thu: hóa đơn đã trả chưa, đã hủy hoặc bị thay thế chưa, có đang tranh chấp không.
- Chu kỳ tháng tính từ **ngày gốc**: 31/1 → 28/2 → 31/3. Cộng dồn từ kỳ trước thì trôi về 28 mãi mãi.
- Khóa dịch vụ của khách là việc cần người đặt luật, có thời gian ân hạn.

Ghi nhận tiền, webhook thanh toán: kho-backend.

## Nhập hóa đơn

**Có XML thì đọc XML.** Hóa đơn điện tử Việt Nam có tệp XML là bản gốc, PDF chỉ là bản trình bày. Chỉ OCR khi không còn cách nào khác, theo kho-rag; lúc đó AI **đọc**, mã **tính**.

```bash
python3 scripts/soi_hoa_don.py --mst-mua 0101234567 thang12/*.xml
```

Script kiểm cộng dòng, thuế từng mức, tổng thanh toán, số kiểm tra của mã số thuế bên bán, đúng bên mua, hóa đơn thay thế hoặc điều chỉnh, và trùng. Tệp nhiều hóa đơn hoặc bọc trong thông điệp `TDiep` thì ra mỗi tờ một dòng; tự viết mã đọc thì lặp theo `DLHDon`, đừng lấy `TTChung` đầu tiên. Số có dấu ngăn nghìn thì báo hỏng chứ không đoán: `108.000` là số hợp lệ, đọc thẳng ra 108 đồng. Ngoại tệ luôn vào hàng người xem.

Script **không** kiểm: chữ ký số, trạng thái hóa đơn (bị thay thế, bị điều chỉnh, hoặc đã hủy với tờ lập trước 1/7/2026), bên bán còn hoạt động không. Việc đó tra ở cổng hóa đơn của cơ quan thuế, và tra lại **lúc thanh toán**.

Từ 1/7/2026, Nghị định 254/2026/NĐ-CP thay Nghị định 123/2020; hóa đơn sai xử lý bằng **điều chỉnh hoặc thay thế**, không hủy như trước (theo MISA; chưa đọc được văn bản gốc, hỏi kế toán trước khi chốt luật). Nên luồng chỉ tìm chữ "đã hủy" sẽ trả cả tờ cũ lẫn tờ mới: gặp tờ thay thế thì tìm tờ gốc đã nhập, dừng trả tờ gốc; gặp tờ điều chỉnh thì trả theo số sau điều chỉnh.

### Luồng

1. Lấy tệp từ hộp thư riêng. Tệp đính kèm là dữ liệu của người lạ: giới hạn cỡ, loại; không bấm liên kết trong thư.
2. Lưu tệp gốc nguyên vẹn kèm mã băm.
3. Khóa trùng là **bốn phần**: mã số thuế bên bán, mẫu số, ký hiệu, số hóa đơn. Không dùng tên tệp hay riêng số hóa đơn. Ràng buộc duy nhất ở CSDL, vì hai người tải lên cùng lúc.
4. Chạy phép kiểm. Đạt thì tạo **nháp** trong phần mềm kế toán; không đạt thì vào hàng người xem, hiện chỗ lệch.
5. Đối chiếu ba bên: hóa đơn, đơn đặt hàng, phiếu nhận hàng. Cộng dồn các lần hóa đơn cho cùng đơn, vì giao từng phần là chuyện thường.
6. **Số tài khoản nhận tiền lấy từ hồ sơ nhà cung cấp**, không lấy từ hóa đơn hay thư. Khác với hồ sơ thì dừng và gọi số điện thoại đã lưu từ trước. Đây là kiểu lừa phổ biến nhất trong luồng này.
7. Người duyệt, rồi mới thanh toán.

Hóa đơn điều chỉnh hoặc thay thế xử lý cùng hóa đơn gốc; cộng thêm là ghi chi phí hai lần. Dòng chiết khấu là số trừ, dòng ghi chú không cộng.

**Đo:** tỷ lệ đi thẳng không cần người, và số lỗi lọt qua khi lấy ngẫu nhiên 20 tờ đã đi thẳng mỗi tháng (đề xuất). Chỉ đo số đầu thì luồng sẽ được nới dần.
