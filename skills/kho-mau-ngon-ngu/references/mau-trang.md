# Chọn và dọn mẫu trang

Mẫu đáng dùng khi nó giải **phần khó** của bạn (bảng, quyền, đăng nhập), không phải vì trang chủ demo đẹp.

## Loại mẫu trong 15 phút

Chạy lần lượt, dừng ở câu đầu tiên trượt:

1. **Giấy phép.** Mở tệp LICENSE thật, không tin huy hiệu. Đọc thêm README và trang giá: có mẫu ghi MIT ở phần lõi nhưng khối đẹp nằm ở bản trả phí.
2. **Buộc vào ai.** Tìm trong `package.json` và `.env.example`: đăng nhập, cơ sở dữ liệu, thanh toán, gửi email. Mỗi dịch vụ bắt buộc là một chi phí và một chỗ khóa.
3. **Còn sống không.** Ngày commit gần nhất, bản khung đang dùng cách bản hiện hành mấy bản lớn.
4. **Chạy với dữ liệu xấu.** Xóa dữ liệu giả: trang rỗng có hiểu được không? Thay tên bằng "Công ty TNHH Một thành viên Thương mại Dịch vụ Nguyễn Hoàng Phương Nam": bảng có vỡ không?
5. **Lọc và phân trang ở đâu.** Bảng demo thường lọc trên 25 dòng đã tải. Với dữ liệu thật, đó là làm lại từ đầu.
6. **Quyền ở đâu.** Ẩn trang theo vai trò trong trình duyệt không phải phân quyền.

## Điều khoản đã thấy

Ghi theo trang nền của kho, mở lại trước khi dùng:

| Mẫu | Cần biết |
|---|---|
| refine, react-admin, shadcn-admin, Tabler, AdminLTE | Bắt đầu cho trang quản trị; react-admin có bản doanh nghiệp trả phí |
| next-shadcn-dashboard-starter | Buộc dùng Clerk |
| Flowbite | Nhiều khối nằm ở bản trả phí |
| Preline | Cấm làm sản phẩm cạnh tranh |
| once-ui (mẫu portfolio) | Cấm dùng thương mại |
| tremor-blocks | Dừng từ 1/2025; chép về thì tự nuôi |
| bolt.diy | Phần chạy mã trong trình duyệt (WebContainer) có giấy phép thương mại riêng |

Mã mở **không** kéo theo ảnh demo, phông hay biểu tượng mở. Ba thứ này hay bị kiện hơn mã.

## Dọn theo thứ tự

Mỗi dòng một commit, chạy lại app sau mỗi dòng:

1. Commit nguyên trạng, ghi tên mẫu và phiên bản. Lệnh "rút gọn" có sẵn của mẫu có thể xóa vĩnh viễn nhiều trang, nên phải có mốc này trước.
2. Xóa trang không dùng, rồi menu, rồi route, rồi gói phụ thuộc chỉ trang đó dùng.
3. Tìm và gỡ: khóa, địa chỉ mạng lạ, mã đo lường của tác giả, tài khoản `admin/admin`, dữ liệu mẫu trong script tạo cơ sở dữ liệu.
4. Thay ảnh, phông, biểu tượng không rõ quyền.
5. Đưa màu, cỡ chữ, bo góc về **một** bộ token. Mẫu ghép từ ba bộ khối thì ba kiểu bo góc lộ ngay.
6. Bỏ khu chưa có thật: "được tin dùng bởi", số khách hàng, lời khen, trang cài đặt không lưu gì.
7. Giữ tệp ghi công theo giấy phép.
8. Mở tab Network, đi hết luồng: chỉ còn gọi tới nơi bạn biết.

Trang giới thiệu: **viết chữ trước, chọn khối sau**. Chọn khối trước thì phải bịa chữ cho đủ ba cột, bốn con số.

## Khi nào không dùng mẫu

- Chỉ cần một trang: HTML và CSS nhanh hơn dọn một starter 200 gói.
- Đã có hệ thiết kế: chỉ mượn cách sắp xếp, dựng bằng component của mình.
- Mẫu dùng khung nhóm chưa biết: thời gian học lớn hơn thời gian tiết kiệm.

Mẫu tải từ nơi bán lậu có thể kèm mã độc; không mở, không chạy thử.
