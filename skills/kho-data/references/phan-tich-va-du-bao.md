# Phân tích, thống kê, dự báo

## Trước khi mở dữ liệu

Viết ba dòng: câu hỏi; quyết định phụ thuộc vào nó; kết quả nào sẽ làm đổi ý. Đánh dấu cái nào hỏi **trước**, cái nào nảy ra khi nhìn dữ liệu. Phát hiện nảy ra khi nhìn thì gọi là gợi ý, kiểm lại trên dữ liệu khác.

## Đơn vị quan sát

Câu hỏi quan trọng nhất và hay sai nhất: **cái gì là một quan sát độc lập?** Mười nghìn lượt xem của 200 người là 200, không phải 10.000. Thử nghiệm chia theo người thì tính theo người; chia theo cửa hàng thì tính theo cửa hàng. Tính theo dòng làm khoảng tin cậy hẹp giả và mọi thứ đều "có ý nghĩa".

Cách làm đơn giản: gộp mỗi đơn vị thành một số rồi so. Giữ chi tiết thì dùng mô hình có hiệu ứng nhóm hoặc sai số gộp cụm. Sai số HC3 chỉ chữa phương sai không đều, không chữa phụ thuộc trong nhóm.

## So hai nhóm

- Mặc định Welch, chọn từ đầu. Đừng chạy phép thử phương sai rồi mới chọn. Trong Pingouin phải ghi `correction=True`: chế độ `auto` chỉ nhìn cỡ mẫu có lệch không, không nhìn phương sai.
- Không bác bỏ được "phân phối chuẩn" không có nghĩa là chuẩn: mẫu nhỏ thì phép thử yếu, mẫu lớn thì lệch tí cũng đỏ. Nhìn biểu đồ. Không có ngưỡng "n ≥ 30 là ổn".
- Mann–Whitney không phải phép so trung vị; nó so thứ hạng. Quyết định theo tổng tiền thì cần trung bình: dùng bootstrap trên trung bình, đừng đổi câu hỏi sang thứ hạng.
- Báo **chênh lệch kèm khoảng tin cậy bằng đơn vị thật** ("tăng 12.000 đ mỗi đơn, khoảng từ −3.000 tới 27.000"). Không báo riêng p.
- "Không có ý nghĩa thống kê" khác "không có tác dụng". Nhìn khoảng: còn chứa mức đáng quan tâm thì kết luận là **chưa đủ dữ liệu**. Đừng tính "power quan sát được" để giải thích.
- Thử nhiều chỉ số, nhiều nhóm: nêu tổng số đã thử, điều chỉnh bằng Holm (ít phép, cần chắc) hoặc Benjamini–Hochberg (sàng lọc nhiều).
- Nhìn kết quả mỗi ngày rồi dừng khi "đạt" làm tăng dương tính giả. Chốt ngày dừng trước, hoặc dùng phương pháp cho phép nhìn nhiều lần. Cách Bayes không tự miễn chuyện này.
- Tỷ lệ chia nhóm lệch khỏi thiết kế (50/50 mà ra 52/48 trên mẫu lớn) thì dừng: hỏng ở khâu chia hoặc ghi, sửa trước khi đọc kết quả.

## Khi không có thử nghiệm

Nêu ba lời giải thích khác và kiểm từng cái: đổi cơ cấu khách (tổng giảm trong khi từng nhóm tăng), mùa vụ, đổi cách ghi dữ liệu. Chỉ xét người còn lại sẽ quên người đã rời. Viết "đi cùng với", không viết "làm cho", trừ khi có thiết kế nhân quả.

Ngoại lệ là cờ để xem, không phải luật để xóa. Báo kết quả có và không có chúng.

## Dự đoán trên bảng

Mỗi cột trả lời được "lúc phải dự đoán đã biết chưa". Hay rò rỉ: trạng thái cập nhật về sau, tổng cả đời khách, cột do người xử lý điền **sau** sự việc. Bảng khách hàng chỉ giữ trạng thái hiện tại thì đang chứa tương lai; cần bản chụp theo ngày.

Chia tập **trước** khi điền thiếu, chuẩn hóa, chọn cột, giảm chiều. Cùng khách không nằm ở hai bên. Hiệu quả tốt bất ngờ thì nghi rò rỉ trước, mừng sau: bỏ cột mạnh nhất, xem nó là gì.

## Dự báo chuỗi thời gian

1. **Lưới thời gian đều.** Ngày thiếu phải hiện thành dòng. `dropna()` làm ngắn trục thời gian và lệch hết nhịp tuần. Không bán vì đóng cửa, hết hàng và không ai mua là ba thứ khác nhau; hết hàng thì nhu cầu **chưa biết**, không phải 0.
2. **Mốc trước.** "Bằng cùng thứ tuần trước" hoặc "cùng kỳ năm trước". Không hơn mốc thì dùng mốc.
3. **Lùi điểm cắt nhiều lần.** Mỗi điểm cắt chỉ khớp, điền thiếu, chỉnh trên phần trước nó. Giữ một đoạn cuối chưa đụng tới. Biến tương lai chỉ dùng thứ đã biết lúc đó: lịch nghỉ, giá đã lên kế hoạch, **bản dự báo** thời tiết phát ngày đó, không phải thời tiết thật.
4. **Đo.** MAE và WAPE; MAPE vỡ khi có số 0 hoặc gần 0. Tách theo độ xa; xem lệch trung bình (dự báo luôn thấp là hết hàng dài dài).
5. **Khoảng.** 10%–90% là khoảng **80%**, không phải 90%, và chỉ là danh nghĩa tới khi đếm thật: bao nhiêu phần trăm giá trị rơi vào trong. Khoảng 80% đúng thì vẫn có 20% ngày bình thường nằm ngoài, nên không dùng thẳng làm báo động.
6. **Tổng của các khoảng không phải khoảng của tổng.** Cần tồn kho cho 7 ngày thì dự báo thẳng tổng 7 ngày.

### So hai bản dự báo

Bản mới dùng lịch sử dài hơn hoặc ngắn hơn sẽ chấm trên tập điểm khác, và MAE riêng từng bản có thể giảm chỉ vì bỏ mất điểm khó. Chỉ so trên **điểm chung**, và báo số điểm mỗi bên thiếu (wshobson):

```bash
python3 scripts/so_du_bao.py model.csv moc.csv
```

Tệp cần các cột `chuoi,diem_cat,do_xa,thuc_te,du_bao`, thêm `thap,cao` nếu có khoảng. Script từ chối khóa trùng, NaN, dòng có số ô khác tiêu đề (`10,5` không bọc nháy), và hai bên có giá trị thật khác nhau. Nhiều điểm cắt chồng lên nhau thì sai số phụ thuộc nhau: đọc "thắng ở mấy trên mấy điểm cắt", đừng tính p như mẫu độc lập.

### Chọn mô hình

Ít chuỗi, cần giải thích: mô hình mùa vụ đơn giản. Nhiều chuỗi, có khuyến mãi, giá, lịch: cây quyết định với đặc trưng trễ. Nhiều chuỗi ngắn, chưa có thời gian huấn luyện: mô hình nền như TimesFM, vẫn phải hơn mốc trên dữ liệu của bạn. Trọng số TimesFM 2.5 theo Apache-2.0; bản 3.0 tải về **chỉ cho phi thương mại, không chạy thật** (K-Dense, đọc tháng 10/2026), nên bản mới nhất không phải mặc định.

## Báo kết quả

Câu đầu là kết luận kèm độ chắc. Rồi: số chính với khoảng, dữ liệu từ ngày nào tới ngày nào, đã loại gì và bao nhiêu dòng, đã thử bao nhiêu cách cắt, điều chưa trả lời được. Kèm mã chạy lại từ dữ liệu thô.
