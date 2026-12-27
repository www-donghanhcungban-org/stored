# SPC, năng lực và lấy mẫu

## Chọn biểu đồ

| Dữ liệu | Mỗi thời điểm | Biểu đồ |
|---|---|---|
| Đo được | 1 số | I-MR |
| Đo được | nhóm 2–10 | trung bình và khoảng (X̄-R) |
| Đo được | nhóm trên 10 | trung bình và độ lệch chuẩn (X̄-S) |
| Số sản phẩm hỏng, cỡ mẫu đều | | NP |
| Số sản phẩm hỏng, cỡ mẫu đổi | | P, giới hạn tính riêng từng điểm |
| Số vết lỗi, diện tích hoặc số lượng xem đều | | C |
| Số vết lỗi, lượng xem đổi | | U |

- "Sản phẩm hỏng" và "vết lỗi" khác nhau: một sản phẩm có thể có nhiều vết. Dùng P cho số vết là sai.
- Biểu đồ đếm và khoảng: giới hạn dưới âm thì đặt bằng 0.
- Cỡ mẫu mỗi kỳ hàng nghìn mà P báo liên tục: thường do dao động giữa các ngày, không phải do ngày nào cũng có sự cố. Thử biểu đồ P có hiệu chỉnh (Laney) hoặc coi tỷ lệ mỗi ngày là một số và dùng I-MR.

## Chia nhóm hợp lý

Trong một nhóm chỉ nên có dao động ngẫu nhiên của cùng điều kiện: lấy liên tiếp, cùng máy, cùng lòng khuôn. Khác biệt cần phát hiện (ca, lô, dao) phải nằm **giữa** các nhóm.

Nhóm gồm 4 sản phẩm từ 4 lòng khuôn: khác biệt giữa lòng khuôn lọt vào trong nhóm, giới hạn nở rộng, mọi điểm nằm sát đường tâm và chẳng bao giờ báo. Điểm bám đường tâm quá sát là dấu hiệu lỗi chia nhóm, không phải quá trình tuyệt vời.

## Dựng rồi khóa

1. 20–25 nhóm (I-MR: 20–25 điểm, nhiều hơn thì chắc hơn).
2. Đọc biểu đồ dao động trước. Dao động chưa ổn thì giới hạn của trung bình chưa dùng được.
3. Loại điểm khỏi phép tính chỉ khi **đã tìm ra và đã khử** nguyên nhân. Ghi lại.
4. Khóa: tâm, sigma, ngày, tệp số liệu, luật.
5. Tính lại chỉ khi quá trình đổi có chủ ý và số mới xác nhận. Tính lại hằng tuần là xóa cảnh báo.

Lấy số quá dày (mỗi giây từ cảm biến) thì số sau phụ thuộc số trước: khoảng di động nhỏ giả, giới hạn hẹp giả, báo liên tục. Thưa bớt mẫu hoặc dùng phương pháp cho chuỗi có tương quan.

## Luật báo

| Luật | Báo khi | Hay gặp ở |
|---|---|---|
| 1 | Một điểm vượt 3 sigma | Sự cố, đo sai, nhập sai |
| 2 | 2 trong 3 điểm vượt 2 sigma, cùng phía | Dịch chuyển vừa |
| 3 | 4 trong 5 điểm vượt 1 sigma, cùng phía | Dịch chuyển nhỏ |
| 4 | 8 điểm liên tiếp một phía | Đổi lô, đổi chỉnh máy |

- Mặc định: luật 1 và 4 (đề xuất). Thêm 2 và 3 khi giá của việc bỏ sót cao và có người xử lý.
- Phần mềm khác nhau ở chuỗi một phía: 7, 8 hoặc 9 điểm; có nơi điểm đúng đường tâm không cắt chuỗi. Ghi số đang dùng.
- `scripts/spc.py` bật sẵn luật 1 và 4; đủ bốn luật thì truyền `--luat 1,2,3,4`. Script chỉ báo khi điểm hiện tại tự nằm ngoài vùng, và điểm đúng tâm cắt chuỗi.
- Mã thoát 2 tính cả biểu đồ khoảng di động. Biểu đồ này lệch hẳn khỏi phân bố chuẩn nên riêng nó báo nhầm khoảng 1% số điểm: dãy 100 điểm hoàn toàn ổn định vẫn hay có một, hai điểm báo. Tìm nguyên nhân; không thấy thì ghi "chưa rõ" rồi đi tiếp, đừng xóa điểm. Báo năng lực thì ghi kèm số điểm "chưa rõ". Số đó nhiều hơn hẳn mức báo nhầm, hoặc có điểm vượt rất xa 3 sigma, thì coi là chưa ổn định và chưa kết luận Cpk.

Ca thử cho mọi công cụ, tính theo số sigma cách tâm:

```text
2.1, 0, 2.1        phải báo luật 2 ở điểm 3
2.1, 0, -2.1       không báo
0.5 lặp 7 lần      không báo;  lặp 8 lần: báo luật 4 ở điểm 8
```

## Năng lực

| Chỉ số | Sigma | Nói gì |
|---|---|---|
| Cp, Cpk | Ngắn hạn: MR trung bình / 1,128, hoặc R trung bình / d2 | Tiềm năng nếu giữ ổn định |
| Pp, Ppk | Độ lệch chuẩn của toàn bộ số | Thứ khách thật sự nhận |

- Cpk cao hơn hẳn Ppk: quá trình trôi giữa các nhóm. Sửa ổn định trước.
- Cp cao mà Cpk thấp: lệch tâm, thường chỉnh máy là xong.
- Quy cách một phía thì không có Cp, đừng tự đặt giới hạn còn lại. Độ phẳng, độ nhám, độ đảo có chặn ở 0 và hay lệch chuẩn.
- Lệch chuẩn rõ thì dùng cách theo phân vị (0,135% và 99,865%) hoặc biến đổi. Phân vị đuôi cần rất nhiều số; dưới vài trăm điểm chỉ là ngoại suy từ mô hình.
- Kiểm chuẩn bằng trị số p một mình là chưa đủ: ít số thì gì cũng "chuẩn", nhiều số thì gì cũng "không chuẩn". Nhìn hình.
- "Mức sigma" cộng 1,5 là quy ước, không phải toán. Ghi rõ có cộng hay không.

Muốn cận dưới 95% (một phía) đạt 1,33 thì giá trị giữa phải là:

| Số điểm | Cpk hoặc Ppk đo được |
|---|---|
| 30 | 1,71 |
| 50 | 1,61 |
| 100 | 1,52 |
| 200 | 1,46 |

Tính theo xấp xỉ chuẩn, cho số liệu gần chuẩn và độc lập. Với Cpk tính từ khoảng di động, khoảng thật còn rộng hơn.

## Lấy mẫu nhận hàng

- AQL là mức để vẽ kế hoạch, không phải lời hứa lô nhận có tỷ lệ lỗi dưới mức đó. Muốn biết rủi ro thì xem **đường đặc tính** của kế hoạch: lô lỗi 5% có bao nhiêu phần trăm cơ hội được nhận.
- Kiểm n cái không lỗi, tin cậy 95%: tỷ lệ lỗi dưới khoảng `3 / n`. Muốn nói dưới 1% cần 299 cái sạch, dưới 5% cần 59 cái.
- Lấy ngẫu nhiên thật: đánh số thùng, bốc số. Lấy ở mặt trên thùng là mẫu tiện tay.
- Trượt rồi lấy mẫu lại cho tới khi đạt là phá kế hoạch.
- Đặc tính an toàn: không dựa vào lấy mẫu, dùng chặn lỗi ở công đoạn hoặc kiểm 100% bằng máy. Người quyết.
- Bảng số của chuẩn có bản quyền: tra từ bản được phép dùng, không gõ lại từ trí nhớ.
