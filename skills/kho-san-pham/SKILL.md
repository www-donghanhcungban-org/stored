---
name: kho-san-pham
description: "Quyết định làm gì cho sản phẩm và biết nó có tác dụng không: chọn giả định, phỏng vấn người dùng, khảo sát, xếp thứ tự tính năng, đặt sự kiện đo, phễu, giữ chân, A/B, cờ tính năng, mở dần. Dùng khi chưa rõ khách có cần không, quá nhiều yêu cầu tính năng, viết câu hỏi phỏng vấn, người dùng bỏ giữa chừng, số sự kiện lệch với đơn thật, hỏi A/B chạy bao lâu hoặc bản B có thắng thật không, bật tính năng cho vài phần trăm người, dọn cờ cũ. Hai báo cáo doanh thu lệch dùng kho-data; canary bản triển khai dùng kho-devops; bài bán hàng, SEO dùng kho-marketing-seo. Keywords: user interview, prioritization, analytics, funnel, retention, A/B test, sample size, SRM, feature flag."
---

# Sản phẩm: tìm nhu cầu, đo, thử nghiệm

Mỗi việc ở đây phục vụ **một quyết định sắp phải ra**. Viết trước điều gì sẽ làm bạn đổi ý; không viết được thì chưa cần nghiên cứu, đo hay thử nghiệm.

## Chọn nhánh

| Tình huống | Đọc |
|---|---|
| Chưa có người dùng, chưa rõ nhu cầu, nhiều yêu cầu chồng nhau | [hiểu người dùng](references/hieu-nguoi-dung.md) |
| Đặt sự kiện, phễu, giữ chân, số sự kiện lệch với đơn thật | [đo lường](references/do-luong.md) |
| A/B: có nên chạy, bao lâu, đọc kết quả | [thử nghiệm](references/thi-nghiem.md) |
| Bật dần, nút tắt khẩn, cờ cũ | [cờ tính năng](references/co-tinh-nang.md) |

Dưới vài trăm người dùng mỗi tuần thì gần như mọi câu hỏi trả lời bằng nói chuyện và xem họ dùng, không bằng biểu đồ và A/B.

## Quy trình

1. **Viết quyết định.** Ai quyết, trước ngày nào, các lựa chọn là gì, kết quả nào dẫn tới lựa chọn nào.
   Xong khi: có câu "nếu thấy X thì làm A, không thì làm B", và X có con số hoặc hành vi cụ thể.
2. **Tìm giả định nguy hiểm nhất.** Viết các câu "hỏng nếu …", lấy câu vừa hại vừa chưa chắc.
   Xong khi: có một giả định và một ngưỡng bỏ, ghi ngày **trước** khi thu dữ liệu.
3. **Lấy bằng chứng rẻ nhất đủ quyết.** Dữ liệu đang có, rồi nói chuyện, rồi nguyên mẫu, rồi mới viết mã; A/B đứng cuối.
   Xong khi: kết luận nào cũng có nguồn: câu nguyên văn kèm mã người, hoặc truy vấn kèm mẫu số.
4. **Chọn việc.** Xếp vấn đề, không xếp tính năng; một việc chính, và danh sách không làm.
   Xong khi: việc được chọn có mức thay đổi tối thiểu đáng làm và chỉ số chặn hại.
5. **Đặt đo trước khi phát hành.** Sự kiện, mẫu số, mốc nền của 2–4 tuần trước.
   Xong khi: đi một lần luồng thật ra đúng một dòng dữ liệu, và số khớp CSDL.
6. **Mở dần.** Sau cờ; nếu thử A/B thì `python3 scripts/thi_nghiem.py co-mau` quyết có chạy hay không.
   Xong khi: nút tắt đã thử được thật, hoặc cỡ mẫu và ngày đọc đã ghi.
7. **Đọc, quyết, dọn.** Đúng ngày đã ghi, theo đúng câu ở bước 1.
   Xong khi: có một dòng quyết định, kể cả "không rõ, dừng"; cờ có ngày gỡ.

## Bẫy

- Công thức cỡ mẫu chỉ có mức ý nghĩa (`Z² × 2p(1-p) / d²`) xuất hiện ở nhiều nơi; thiếu phần sức mạnh nên ra **một nửa** số người cần. Dùng script.
- "Tăng 10%" là tương đối hay điểm phần trăm? 3% lên 3,3% và 3% lên 13% khác nhau hàng trăm lần về cỡ mẫu. Hỏi lại.
- B đang thắng rõ nhưng tỷ lệ chia lệch: kết quả bỏ đi, không cứu được bằng cách lọc lại.
- "Không có ý nghĩa thống kê" bị viết thành "không có tác động". Đọc khoảng tin cậy.
- Xem mỗi ngày rồi dừng khi thắng: trong 28 lần xem, 28% phép thử giữa hai bản giống hệt nhau báo có khác biệt (mô phỏng của kho).
- "Người dùng tính năng X ở lại nhiều hơn" không có nghĩa X giữ chân. Người ở lại lâu chạm mọi thứ.
- Thử nhiều nhánh mà vẫn đọc từng cặp ở mức 95%: ba bản mới giống hệt bản gốc, 12–13% lần thử có ít nhất một bản "khác biệt" (mô phỏng của kho). Thêm `--nhanh` cả lúc tính mẫu lẫn lúc đọc.
- Nhóm mới đăng ký tuần này chưa đủ ngày mà đã đem so giữ chân.
- "Anh có dùng không" luôn được trả lời "có". Hỏi lần gần nhất và số tiền đã bỏ ra.
- AI tóm phỏng vấn hay sửa câu nói cho mượt mà vẫn để trong ngoặc kép. Tìm lại nguyên văn từng câu.
- Xóa cờ ở máy chủ trước khi gỡ mã: mọi người lặng lẽ quay về bản cũ.

## Kiểm trước khi báo xong

- [ ] Quyết định và ngưỡng được ghi **trước** khi có dữ liệu, có ngày.
- [ ] Mỗi phần trăm có mẫu số, kỳ, và số người.
- [ ] A/B: SRM đạt, đủ mẫu, chạy trọn tuần, báo khoảng tin cậy chứ không chỉ p.
- [ ] Trích lời đúng nguyên văn; có mục điều trái với mong đợi.
- [ ] Không có số từ người dùng giả lập trong phần bằng chứng.
- [ ] Không email, số điện thoại, token trong sự kiện và bản ghi phiên.
- [ ] Cờ có chủ, mặc định an toàn, ngày gỡ.

## Cần người quyết

Mức thay đổi tối thiểu đáng làm; thu và giữ dữ liệu người dùng, ghi phiên; quà và ghi âm phỏng vấn; thử nghiệm về giá, y tế, tài chính, trẻ em; bật cho 100%; bỏ một tính năng người đang dùng.

## Giao lại

Một trang: quyết định, bằng chứng kèm nguồn, điều trái mong đợi, mức chắc chắn, việc kế tiếp. Kèm theo khi có: kịch bản và bảng trích lời đã ẩn danh; từ điển sự kiện; kế hoạch thử nghiệm và lệnh tính; danh sách cờ với ngày gỡ.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
