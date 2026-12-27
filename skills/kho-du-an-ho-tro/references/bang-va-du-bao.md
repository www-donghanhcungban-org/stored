# Bảng việc, dự báo, kế hoạch, công cụ

## Bảng

- Cột là bước việc **đang** đi qua thật, gồm cả cột chờ (chờ rà, chờ khách). Giấu lúc chờ vào "đang làm" là giấu chỗ nghẽn.
- Viết ra thời điểm "bắt đầu" và "xong". Không có hai mốc này thì mọi số đo đều vô nghĩa.
- Giới hạn việc dở ghi trên đầu cột. Bắt đầu bằng số người trong cột cộng 1 (đề xuất), rồi chỉnh. Đầy thì giúp đẩy việc cũ, không kéo việc mới.
- Họp ngắn đi từ cột bên **phải** về trái, việc già nhất trước. Không đi vòng quanh từng người.
- Bảng đang có 30 thẻ dở: đừng áp giới hạn 5 ngay. Hỏi từng thẻ "tuần này có ai chạm không"; không thì trả về hàng chờ kèm lý do.

Bốn số cần đo, theo Kanban Guide: việc dở, số xong mỗi tuần, tuổi việc đang dở, thời gian từ bắt đầu tới xong. Không đo số thẻ theo người: ai cũng sẽ chọn thẻ dễ và cắt vụn thẻ.

## Bao giờ xong

Mặc định đếm **số việc xong mỗi tuần**, không cần điểm. Đội đang dùng điểm và nhịp ổn định thì giữ, nhưng đừng đổi điểm ra giờ và đừng so hai đội.

```bash
python3 scripts/du_bao.py viec.csv --den-ngay 2026-12-27                       # nhịp, tuổi việc
python3 scripts/du_bao.py viec.csv --den-ngay 2026-12-27 --con-lai 30 --phat-sinh 0.2
```

CSV có cột `ma,bat_dau,xong`. Script lấy lại ngẫu nhiên các tuần đã qua và trả ngày cho 50%, 85%, 95%. Mẫu tính từ ngày bắt đầu sớm nhất, bỏ tuần đầu và tuần đang dở vì hai tuần này thường thiếu ngày: đọc dòng "Số xong mỗi tuần" để biết mẫu thật sự dùng. Script báo nhiều tuần đầu bằng 0 thì hỏi: đội làm lâu mới xong việc đầu (giữ), hay do một thẻ bỏ quên (đặt `--tu-ngay` và nói rõ đã bỏ gì). Mỗi mã một dòng; mã trùng bị bỏ qua và nêu tên.

Chỉ có số xong theo tuần thì đưa thẳng, đừng tự dựng CSV: `python3 scripts/du_bao.py --tuan 5,0,4,1,6,0,5,3 --con-lai 24 --den-ngay 2026-12-27`.

**Cách đọc và cách nói:**

- Nói "85% khả năng xong trước 25/04", kèm mốc 50%. Chỉ nói một ngày là tự biến dự báo thành cam kết.
- Mốc 50% dùng nội bộ. Ngày hứa ra ngoài lấy từ 85% trở lên.
- `--phat-sinh`: lấy từ lịch sử, số việc sinh thêm chia số việc xong. Bỏ qua nó là lý do thường gặp khiến dự báo đẹp hơn thật.
- Tuần không xong việc nào **phải nằm trong mẫu**. Bảng tính hay bỏ hàng trống nên nhịp bị thổi lên.
- Dưới 6 tuần số liệu, script không dự báo. Lúc đó nói khoảng rộng kèm ngày sẽ dự báo lại.
- Đội vừa đổi người, sắp nghỉ Tết, việc còn lại khác hẳn việc cũ: mẫu cũ không đại diện. Nói ra, và cộng tuần nghỉ bằng tay.
- "30 việc còn lại" chỉ đúng khi chúng đã được cắt cùng cỡ với việc cũ.
- Việc dở đã già hơn mốc 85% thì mốc đó không còn nói gì về nó. Hỏi nó kẹt ở đâu, đừng hứa "còn 2 ngày".

**Ngày đã bị ấn định trước:** không chia ngược ngày ra từng việc rồi gọi là kế hoạch. Chạy dự báo, đưa khả năng kịp, rồi đưa ba lựa chọn: bớt phạm vi (nêu bớt gì), dời ngày, giao từng phần. Thêm người vào việc đang trễ thường làm chậm thêm lúc đầu.

## Kế hoạch có mốc

1. Ghi mốc thật sự không dời được và vì sao. Phần lớn "hạn cứng" không có lý do.
2. Tìm chuỗi việc chờ nhau dài nhất, tính cả việc cùng chờ **một người**. Hai việc không phụ thuộc nhau mà chỉ một người làm được thì vẫn nối tiếp.
3. Ước từng việc ở mức có thể xảy ra, không cộng dự phòng vào từng việc. Dồn phần dự phòng thành một đệm ở **cuối** chuỗi. Đệm rải ra từng việc sẽ bị dùng hết ở từng việc.
4. Mỗi tuần so hai số: phần đệm đã dùng và phần chuỗi đã xong. Dùng 60% đệm khi mới xong 30% là báo động, dù chưa mốc nào trễ.
5. Trừ ngày nghỉ, lịch trực, phép. Lịch lễ hỏi người dùng, không nhớ.

Sprint: mục tiêu là một câu; chừa 15–20% sức cho việc chen ngang (phuryn/pm-skills), có số thật của đội thì dùng số thật; việc chưa đủ tiêu chí thì không đưa vào.

## Tìm rủi ro trước

Giả định dự án **đã** hỏng, rồi hỏi vì sao. Thu ý viết riêng, không ghi tên, trước khi nói chung; người có chức nói trước thì cả phòng nói theo.

| Loại | Làm gì |
|---|---|
| Rủi ro thật, có dữ kiện | Chặn phát hành, sửa trong 30 ngày, hay chỉ theo dõi. Loại chặn có người và ngày |
| Lo hão | Ghi vì sao không đáng lo, để khỏi bàn lại |
| Ai cũng tránh nói | Cử người tìm hiểu, có hạn |

AI liệt kê 20 rủi ro chung ("thiếu nhân sự", "trễ tiến độ") là vô ích. Mỗi rủi ro phải chỉ vào một chi tiết của dự án này và có **dấu hiệu sớm** nhìn thấy được.

## Lộ trình

Ba cột: bây giờ, kế tiếp, để sau. Không ghi ngày cho cột xa. Mỗi mục là vấn đề và số đo, không phải tên tính năng. Đừng tự điền "giảm 50%": đích do chủ sản phẩm đặt, chưa có thì ghi `<cần: đích>`. Chọn cái gì đứng trước là việc của `kho-san-pham`.

## Chọn hoặc đổi công cụ

- Mặc định: ở lại thứ cả nhóm mở hằng ngày (issue của GitHub, bảng tính). Công cụ mới không chữa được thiếu người quyết và quá nhiều việc dở.
- Trước khi chọn: thử **xuất toàn bộ** dữ liệu (bình luận, tệp, lịch sử, người), thử tài khoản khách, đọc giấy phép và ngày phát hành gần nhất.
- Tự dựng: danh sách kèm giấy phép ở [trang nhóm 12](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/12-du-an-ho-tro-chi-tiet.md).
- Chuyển: lập bảng khớp trạng thái và **khớp email người** → chuyển một nhóm → sửa → khóa bên cũ chỉ đọc → chuyển hết → đếm lại và mở 20 việc ngẫu nhiên. Tắt thông báo khi nạp, nếu không cả công ty nhận nghìn thư. Thẻ không ai chạm nửa năm thì lưu trữ, đừng mang sang.
