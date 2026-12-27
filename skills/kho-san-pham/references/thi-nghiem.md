# Thử nghiệm A/B

## Có nên thử không

Tính trước khi viết mã:

```bash
python3 scripts/thi_nghiem.py co-mau --goc 3% --tang 10% --moi-ngay 800
python3 scripts/thi_nghiem.py co-mau --goc 3% --moi-ngay 800 --tuan 4
```

Tỷ lệ gốc 3%, muốn thấy mức tăng tương đối 10%: hơn 53.000 người **mỗi nhánh**. Trang có 800 người mới mỗi ngày cần 20 tuần; sau 4 tuần chỉ thấy được mức tăng từ 22% trở lên. Kết quả này phổ biến ở sản phẩm nhỏ, và câu trả lời đúng thường là **không chạy A/B**:

- Thay đổi rõ là tốt hơn, dễ quay lại: phát hành dần bằng cờ, nhìn chỉ số chặn hại.
- Chưa biết vì sao người ta rơi: 5 buổi thử khả dụng cho nhiều hơn một phép thử thiếu người.
- Vẫn muốn thử: đổi thứ gì đó **mạnh**, hoặc đo bước gần hơn (bấm "đặt hàng" thay vì đơn thành công), và ghi rõ đó là chỉ số thay thế.

Đủ người trong vài ngày vẫn chạy 2 tuần; script đã tính mức sàn này. `--moi-ngay` là **người mới vào thử nghiệm**, không phải lượt xem. Người ghé lại ngày hôm sau không tính thêm.

## Viết trước ngày chạy

```text
Vì (điều đã quan sát), đổi (một thứ) sẽ làm (chỉ số chính) tăng ít nhất (mức) với (ai).
Đơn vị chia: người | tài khoản | cửa hàng        Tỷ lệ: 50/50
Ghi nhận lúc: thời điểm người đó THẤY chỗ khác nhau, ở cả hai nhánh
Cỡ mẫu mỗi nhánh: …    Ngày đọc: …    Chạy trọn tuần, ít nhất 2 tuần
Chỉ số chặn hại và ngưỡng dừng khẩn: …
Quyết định nếu tốt / không rõ / xấu: …
```

- **Mức nhỏ nhất** là mức đủ đáng để làm, không phải mức mong có. Lấy 20% cho đẹp cỡ mẫu nghĩa là chấp nhận bỏ lỡ mọi thay đổi nhỏ hơn.
- **Đơn vị chia** phải trùng đơn vị tính. Chia theo tài khoản công ty mà tính từng nhân viên thì cỡ mẫu ảo, khoảng tin cậy hẹp giả.
- **Ghi nhận lúc thấy.** Ghi cả người chưa cuộn tới chỗ đổi là pha loãng tác động. Lọc theo hành vi mà bản B có thể làm thay đổi (người đã bấm) thì phá mất việc chia ngẫu nhiên.
- Nhiều nhánh: mỗi nhánh thêm vào cần thêm người ở **mọi** nhánh, vì phải chia ngưỡng (`--nhanh 4`).

Chạy A với A vài ngày trước lần đầu dùng hệ thống: phải ra không khác nhau và tỷ lệ chia đúng.

## Trong lúc chạy

Được xem: lỗi, tỷ lệ chia, chỉ số chặn hại vượt ngưỡng đã ghi. Không được: dừng sớm vì B đang thắng.

Mô phỏng của kho với hai bản **giống hệt nhau**, dừng ngay khi p dưới 0,05:

| Số lần xem | Báo có khác biệt sai |
|---|---|
| 1 | 5% |
| 7 | 17% |
| 14 | 22% |
| 28 | 28% |

Cần xem mỗi ngày thì chọn phương pháp tuần tự **từ trước** (công cụ có mục sequential, hoặc ranh giới O'Brien–Fleming), chấp nhận cỡ mẫu tối đa lớn hơn. Bayes không tự miễn nhiễm với chuyện này.

## Đọc kết quả

Theo đúng thứ tự, trượt bước nào dừng ở bước đó:

1. **Tỷ lệ chia:** `python3 scripts/thi_nghiem.py srm 50210 48790`. Dưới 0,001 thì **không đọc kết quả**, dù B thắng đậm. Đừng xét bằng mắt theo phần trăm: 50,5/49,5 trên 200.000 người là lệch thật; 55/45 trên 200 người là bình thường.
   Chỗ hay hỏng: chuyển hướng chỉ ở một nhánh, nhánh tải chậm mất người trước khi ghi nhận, lọc bot khác nhau, cờ đổi tỷ lệ giữa chừng.
2. **Đủ mẫu, đủ tuần.** Chưa đủ thì chờ, không kết luận.
3. **Chênh lệch và khoảng tin cậy:** `python3 scripts/thi_nghiem.py doc --a 300 10000 --b 330 10050`. Đọc hai đầu khoảng, không đọc mỗi dấu sao. Từ ba nhánh trở lên: kiểm `srm` với số người của mọi nhánh trước, rồi thêm `--nhanh` đúng như lúc tính cỡ mẫu. Ví dụ 300 và 355 đơn trên 10.000 người mỗi nhánh: hai nhánh thì B cao hơn A, bốn nhánh thì chưa phân biệt được.
4. **Chỉ số chặn hại**, rồi mới tới quyết định đã ghi trước.

| Khoảng tin cậy | Kết luận |
|---|---|
| Nằm trọn trên mức đáng làm | Phát hành |
| Trên 0 nhưng vắt qua mức đáng làm | Có tác động, chưa chắc đáng; cân chi phí giữ |
| Vắt qua 0, còn rộng | **Không rõ.** Không viết "không có tác động" |
| Vắt qua 0, hẹp, không chạm mức đáng làm | Không đáng làm; bỏ |
| Nằm trọn dưới 0 | Bỏ, ghi lại vì sao |

"Chưa có ý nghĩa nhưng đang nghiêng về B, chạy thêm một tuần" là nhìn trộm trá hình: kéo dài tối đa ba lần, mỗi lần nửa cỡ mẫu, làm số lần báo B thắng sai tăng hơn gấp đôi (mô phỏng của kho). Hết hạn thì đóng; muốn nữa thì lập phép thử mới với dữ liệu mới.

- p = 0,03 không có nghĩa là 97% khả năng B tốt hơn.
- Cắt theo 20 nhóm thì gần như chắc có nhóm "thắng". Nhóm không ghi trước chỉ là ý cho lần thử sau.
- Mức tăng đo được của bản thắng thường **cao hơn thật**. Dự báo doanh thu bằng đầu thấp của khoảng.
- Doanh thu mỗi người, số lần mua: vài khách lớn kéo cả nhánh; script này không dùng được, cần bootstrap theo người.

## Bản ghi giữ lại

Giả thuyết, ảnh hai bản, ngày, số người, kết quả SRM, chênh lệch kèm khoảng, quyết định. Ghi cả lần thua và lần không rõ; chỉ ghi lần thắng thì sáu tháng sau cả nhóm tin vào những điều không có.
