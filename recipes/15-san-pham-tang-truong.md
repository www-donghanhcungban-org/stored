# 15 · Sản phẩm, đo lường và SEO

**Đích:** làm đúng thứ người ta cần, biết nó có tác dụng không, và được tìm thấy một cách trung thực.

Gồm các hạng mục: `product-research`, `product-analytics`, cùng phần SEO, GEO của [mục 39](../39-web-seo-geo/README.md).

> Làm một việc cụ thể: xem [sản phẩm, đo lường, cờ tính năng theo 15 loại việc](15-san-pham-chi-tiet.md) (phỏng vấn, phễu, thử nghiệm A/B, bật dần).

## Thế nào là đạt

| Kiểm | Ngưỡng | Cách đo | Căn cứ |
|---|---|---|---|
| Vấn đề có thật | Người dùng kể được lần gần nhất gặp phải và đã xoay xở ra sao | Phỏng vấn về việc đã xảy ra, không hỏi "bạn có dùng không" | Đề xuất |
| Dùng được | 5 người mỗi nhóm, sửa, thử lại | Quan sát | [NN/g](https://www.nngroup.com/articles/how-many-test-users/), chỉ cho nghiên cứu định tính |
| Chỉ số | Một chỉ số chính gắn với giá trị người dùng nhận được, vài chỉ số chặn hại | Định nghĩa viết ra: tử số, mẫu số, cửa sổ thời gian | Đề xuất |
| Thử nghiệm A/B | Chốt cỡ mẫu, thời gian, chỉ số **trước** khi chạy; không dừng sớm vì thấy đẹp | Kế hoạch có ngày tháng | [GrowthBook](https://docs.growthbook.io/using/experimentation-problems): càng xem nhiều lần, báo nhầm càng tăng |
| Nhiều chỉ số | Hiệu chỉnh khi thử nhiều chỉ số | Thử 20 chỉ số ở mức 5% thì khoảng 64% có ít nhất một kết quả "đẹp" do may rủi | Như trên |
| Trang tìm thấy được | Trang chính trả 200, có trong chỉ mục, nội dung đọc được khi tắt JS | Danh sách kiểm ở [mục 39](../39-web-seo-geo/README.md) | Google, dẫn trong mục 39 |

## Làm theo thứ tự

1. **Viết giả định nguy hiểm nhất.** Điều gì sai thì cả sản phẩm vô nghĩa? Kiểm điều đó trước.
2. **Nói chuyện với 5–8 người** (đề xuất) đúng đối tượng. Ghi nguyên văn. Mỗi kết luận trỏ về câu nói cụ thể.
3. **Thử bằng thứ rẻ nhất:** trang giới thiệu, bản làm tay phía sau, nguyên mẫu bấm được.
4. **Chốt phạm vi nhỏ** phục vụ trọn một việc cho một nhóm người.
5. **Gắn đo lường ít sự kiện** có tên và thuộc tính rõ. Kiểm sự kiện như kiểm mã: đủ, không trùng, không chứa dữ liệu riêng.
6. **Phát hành dần**, xem phiên dùng thật đã che dữ liệu, gọi điện cho người bỏ đi.
7. **Thử nghiệm** khi đủ lượt truy cập. Không đủ thì dựa vào phỏng vấn và thay đổi lớn, đừng chạy A/B cho có.
8. **Quyết định và ghi lại:** giữ, sửa, bỏ, cùng điều học được.

### SEO và xuất hiện trong câu trả lời AI

Trả lời đúng câu hỏi thật ngay đầu trang, có số liệu gốc, ngày, tác giả, điều kiện áp dụng. Một nhu cầu một trang chính. Không sinh hàng loạt trang mỏng, không bịa đánh giá hay trích dẫn. Quy trình đủ: [mục 39](../39-web-seo-geo/README.md).

## Công cụ tối thiểu

| Cần | Chọn | Ghi chú |
|---|---|---|
| Đếm lượt xem gọn, ít dữ liệu riêng | [umami-software/umami](../28-product-discovery-experimentation/README.md#anhkysuai-2026-11-23-umami) | |
| Phễu, giữ chân, xem lại phiên | [PostHog/posthog](../28-product-discovery-experimentation/README.md#posthog) | Phần ee có license riêng; cấu hình che dữ liệu trước |
| Thử nghiệm | [growthbook/growthbook](../28-product-discovery-experimentation/README.md#growthbook) | |
| Rà SEO | [AgriciDaniel/claude-seo](../20-claude-plugins-ecosystem/README.md#3z-hồ-sơ-agricidanielclaude-seo-claude-seo-plugin-audit-seo-và-geo-cho-claude-code-26-skill--19-agent--1077-test-ảnh-readme-người-dùng-gửi-đọc-mã-5112026) | Audit có gọi mạng, tránh dùng cho trang chưa công khai |
| Tốc độ trong CI | [GoogleChrome/lighthouse-ci](../13-dev-stack-devops/README.md#ch-lighthouse-ci) | Số phòng thử, không thay số người dùng thật |

## Sai hay gặp

- Hỏi "bạn có thích không" rồi nghe toàn lời lịch sự.
- Theo dõi 200 sự kiện, không ai xem.
- Dùng người dùng do AI giả lập làm bằng chứng nhu cầu.
- Kết luận từ thử nghiệm có hai nhánh lệch số người mà không kiểm vì sao lệch.
- Tối ưu lượt nhấp trong khi tỷ lệ quay lại giảm.

## Câu giao việc

> Sản phẩm [mô tả] cho [ai]. Liệt kê 5 giả định, xếp theo mức nguy hiểm và mức chưa chắc. Với giả định số 1, thiết kế cách kiểm trong 1 tuần dưới [số tiền], nêu trước kết quả nào thì bỏ. Soạn 8 câu phỏng vấn về việc đã xảy ra, không câu nào gợi ý đáp án. Không dùng số liệu thị trường nếu không có nguồn mở được.

## Nguồn và giới hạn

NN/g và GrowthBook đọc ngày 27/12/2026. Chi tiết: [mục 28](../28-product-discovery-experimentation/README.md), [mục 39](../39-web-seo-geo/README.md).
