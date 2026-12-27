# Bảng kiểm và so mã với đặc tả

## Mục lục

- [Chọn chuẩn](#chọn-chuẩn)
- [Dạng bảng](#dạng-bảng)
- [ASVS](#asvs)
- [So mã với tài liệu](#so-mã-với-tài-liệu)
- [Trước phát hành](#trước-phát-hành)
- [Khi AI là người chấm](#khi-ai-là-người-chấm)

## Chọn chuẩn

Mặc định **một** chuẩn cho một lần chấm.

| Cần | Dùng | Đổi khi |
|---|---|---|
| Bảo mật web, API | OWASP ASVS 5.0.0 | Khách nêu tên chuẩn khác |
| Repo mã mở, quy trình phát hành | OpenSSF OSPS Baseline, bắt đầu từ mức thấp nhất | Cần chứng minh nguồn gốc bản dựng: thêm SLSA |
| Quyết định phát hành tuần này | Danh sách ngắn tự viết từ sự cố của mình | Không thay bằng chuẩn lớn |
| Hệ thống hứa điều gì trong tài liệu | So mã với tài liệu, xem dưới | Không có tài liệu thì đừng suy yêu cầu từ mã: mã sẽ luôn khớp với chính nó |

## Dạng bảng

CSV, một dòng một mục, đủ sáu cột để `scripts/kiem_bang.py` kiểm được:

```text
ma,trang_thai,bang_chung,nguoi,han,ly_do
v5.0.0-8.4.1,dat,tests/test_authz.py::test_khac_khach_hang,lan,,
v5.0.0-8.2.2,truot,src/api/export.py:44 không kiểm chủ sở hữu,minh,2027-01-15,
v5.0.0-10.1.1,khong-ap-dung,,lan,,không dùng OAuth
v5.0.0-11.1.1,chua-kiem,,,,chưa có quyền vào kho khóa
```

`trang_thai` chỉ nhận: `dat`, `truot`, `chua-kiem`, `khong-ap-dung`. Nghi ngờ thì là `chua-kiem`, không phải `dat`. "Không áp dụng" vì không có người biết cũng là `chua-kiem`. Ô có dấu phẩy phải đặt trong ngoặc kép.

```bash
python3 scripts/kiem_bang.py bang.csv
```

Script báo ô trống, dòng lệch cột, đạt mà bằng chứng chỉ là lời ("đã kiểm", "n/a") hoặc không trỏ tới tệp, số liệu hay ngày nào, trượt không chủ hoặc quá hạn, và rút 5 mục đạt để người khác kiểm lại.

## ASVS

1. Ghi cấp đã chọn và lý do **trước** khi lọc mục.
2. Lấy danh sách mục từ tệp của đúng bản phát hành, không gõ lại từ trí nhớ. ASVS 5 đánh số lại toàn bộ: `V4.1.1` của bản 4 không phải `4.1.1` của bản 5. Luôn ghi số kèm phiên bản.
3. Chia ba nhóm: có test tự động, đọc mã hoặc cấu hình, hỏi người. Làm nhóm một trước.
4. Chọn đúng mục cho đúng bằng chứng. Quyền ở bản 5: 8.2.1 theo chức năng, 8.2.2 theo từng bản ghi (IDOR), 8.3.1 thi hành ở máy chủ, 8.4.1 cách ly giữa khách hàng. Test "khách A không xem được của khách B" không chứng minh 8.2.1.
5. Mục phân quyền chỉ đạt khi có ca **bị từ chối**: người khác khách hàng, người vai trò thấp hơn, không đăng nhập.
6. Mục về cấu hình: xem cấu hình đang chạy, không chỉ tệp trong repo.

Viết ra ngoài: "đã tự đánh giá theo ASVS 5.0.0 cấp N, X mục đạt, Y trượt, Z chưa kiểm, tại commit …". Không viết "đạt ASVS".

## So mã với tài liệu

Mỗi yêu cầu trả lời bốn câu: đòi điều gì, đáng lẽ thi hành ở đâu, có thi hành trên **mọi** đường không, không thấy thì đã tìm hết chỗ nó có thể nằm chưa.

| Loại hệ thống | Nơi thi hành hay bị bỏ sót |
|---|---|
| Dịch vụ web | Đăng ký route, middleware, schema kiểm đầu vào, ràng buộc trong cơ sở dữ liệu. Đơn vị kiểm là **bảng route**, không phải từng hàm |
| C, C++ | Macro, hàm gọi, khối `#ifdef`: kiểm nằm trong `#ifdef DEBUG` là không có trong bản phát hành |
| Hợp đồng thông minh | Hợp đồng cha, modifier, hàm quản trị, đường nâng cấp |
| Hạ tầng | Module dùng chung, giá trị mặc định của nhà cung cấp |

Sáu kết luận: `đúng` · `đúng một phần` · `trái` · `chặt hơn tài liệu` · `không có` · `không phán được`.

- `đúng một phần`: nêu đường bị hở. Thường là mục nặng nhất.
- `không có`: kèm danh sách mẫu đã tìm và thư mục đã đọc. Thiếu danh sách thì hạ về "chưa kiểm".
- `không phán được`: là lỗi của **tài liệu**, câu chữ quá mơ hồ để ai chịu trách nhiệm.
- `chặt hơn tài liệu`: ghi vào tài liệu, nếu không người sau sẽ gỡ mất.

Bỏ sót mục SHOULD là độ lệch có ghi nhận, không phải lỗi. Báo nó như lỗi làm mất uy tín các mục MUST.

Đọc thêm chiều ngược: mã làm gì mà tài liệu không nhắc (cờ ẩn, đường quản trị, dữ liệu gửi ra ngoài).

Mức nặng tính theo hậu quả, không theo khoảng cách với câu chữ.

## Trước phát hành

- Mục **chặn phát hành** dưới 10 (đề xuất), mỗi mục từ một sự cố thật hoặc một việc không lùi được: đã thử lùi, sao lưu khôi phục được, migration chạy được khi bản cũ còn sống, cảnh báo tới đúng người, khóa production không dùng chung với thử nghiệm.
- Kiểm trên **đúng bản dựng sẽ phát hành** (mã băm hoặc digest), không phải trên máy mình hay nhánh gần giống.
- Bằng chứng trong ngày. Bằng chứng tuần trước là "chưa kiểm".
- Một người ký "đi" hoặc "không đi". Có mục chặn chưa kiểm thì mặc định là không đi.
- Sau mỗi sự cố thêm một mục; mục cả năm không bắt được gì thì bỏ.

## Khi AI là người chấm

Chấm 30 mục trong một lượt thì vài mục đầu được đọc thật, các mục sau chỉ còn "nghe hợp lý", mà nhìn vào kết quả không phân biệt được. Cách chống:

1. Chia lô nhỏ, 5–8 mục mỗi lượt đọc (đề xuất), mỗi lượt bắt đầu lại từ mã.
2. Bắt ghi dòng đã đọc và lệnh đã tìm **trước** khi ghi trạng thái.
3. Lượt bác bỏ do phiên khác làm, chỉ nhận mục và bằng chứng, không nhận lập luận của lượt trước.
4. Báo cáo ghi rõ mục nào chưa tới lượt.
