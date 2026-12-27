# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [phuryn/pm-skills](https://github.com/phuryn/pm-skills) `9af7bfd` | `ab-test-analysis`, `cohort-analysis`, `interview-script`, `summarize-interview`, `prioritize-assumptions`, `prioritization-frameworks`, `analyze-feature-requests`, `opportunity-solution-tree`, `survey-design`, `strategy-red-team` | MIT | Câu "hỏng nếu", luật khảo sát, RICE, đổi yêu cầu thành vấn đề |
| [cookiy-ai/user-research-skill](https://github.com/cookiy-ai/user-research-skill) `2c61cbf` | `qualitative-research-planner`, `cookiy-quant-schema` | MIT | Câu lọc người, hỏi sự kiện cụ thể, khoảng lặng. Bỏ phần mời dùng dịch vụ trả tiền |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) `52e78c7` | `ab-testing` cùng `sample-size-guide`, `analytics`, `customer-research` cùng `interviews-and-surveys` | MIT | Nhóm thật sự thấy thay đổi, cửa sổ đã đóng, mức tin cậy của kết luận |
| [PostHog/skills](https://github.com/PostHog/skills) `217d163` | `impersonation-toolkit` (gỡ lỗi thử nghiệm), `posthog-survey-creator`, `posthog-onboarding/insights-plan` | MIT | Chỗ mất ghi nhận, nối danh tính qua tên miền |
| [retentioneering/retentioneering-tools](https://github.com/retentioneering/retentioneering-tools) `7e4477a` | `retentioneering-product-analytics`: `SKILL.md`, `gotchas-and-validation` | Apache-2.0 | Các lỗi kết luận từ dữ liệu đường đi |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) `e4e38c1` | `statistical-power`, `experimental-design/sequential_and_adaptive` | MIT | Chọn mức nhỏ nhất, không tính sức mạnh sau khi có kết quả, thiết kế tuần tự |
| [cloudflare/skills](https://github.com/cloudflare/skills) `632f781` | `flagship` | Apache-2.0 | Mặc định im lặng, chia ngẫu nhiên khi thiếu khóa, thứ tự luật và thứ tự gỡ |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) `702dac3` | `shipping-and-launch` | MIT | Ngưỡng đi tiếp, dừng, quay lại |
| [mattpocock/skills](https://github.com/mattpocock/skills) `688f28b` | `to-questionnaire`, `prototype`, `grilling` | MIT | Hỏi về quyết định trước, chủ đề sau |

Ngưỡng SRM 0,001 (GrowthBook), 5 người mỗi nhóm (NN/g), quy ước tên sự kiện và cách che của PostHog, hành vi OpenFeature: từ trang [sản phẩm theo 15 loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/15-san-pham-chi-tiet.md) của kho.

## Chỗ các nguồn nói khác nhau

- **Công thức cỡ mẫu.** pm-skills dùng `n = Z² × 2p(1-p) / MDE²`, thiếu số hạng sức mạnh: ra khoảng một nửa số người cần, tức cơ hội phát hiện chỉ còn khoảng 50% dù cùng trang đòi 80%. Chọn công thức đủ hai số hạng như K-Dense và marketingskills; script khớp bảng của marketingskills (3% lên 3,6%: khoảng 14.000 mỗi nhánh).
- **Chưa rõ nhưng nghiêng về B.** pm-skills khuyên chạy thêm; marketingskills cấm. Chọn cấm, vì mô phỏng cho thấy báo thắng sai tăng hơn gấp đôi.
- **Khi nào là lệch tỷ lệ chia.** PostHog xét mắt "quá khoảng 5%"; GrowthBook dùng xác suất. Chọn xác suất: ngưỡng 5% bỏ lọt lệch thật ở mẫu lớn và báo nhầm ở mẫu nhỏ.
- **ICE.** marketingskills lấy trung bình cộng, pm-skills nhân. Chọn nhân.
- **Câu "đũa thần".** cookiy và pm-skills đều có, dù cùng dạy chỉ hỏi quá khứ. Chọn bỏ; hỏi họ đã thử gì thay vào.
- **Phỏng vấn bao nhiêu người.** cookiy 8–12, kho 5–8, marketingskills 5–10. Chọn 5–8 mỗi nhóm rồi dừng theo chủ đề mới.
- **Nấc mở dần.** Addy Osmani từ 5%, kho từ 1%. Chọn 1% khi đủ người để thấy lỗi, không thì 10%.
- **Mời ai.** marketingskills mời khách tốt nhất; `survey-design` cảnh báo bỏ sót người đã đi. Tách theo mục đích.

## Đã tự thử và giới hạn

- `scripts/thi_nghiem.py`: đối chiếu giá trị tra bảng chi bình phương và bảng cỡ mẫu. Bảng nhìn trộm: 40.000 lần mô phỏng mỗi dòng, các lần xem cách đều.
- Chưa cài chạy PostHog, Flagship, Retentioneering. Chưa có phần doanh thu mỗi người và thử nghiệm tuần tự trong script.
- Kinh nghiệm về cách người Việt trả lời phỏng vấn là đề xuất của kho, không lấy từ nguồn nào ở trên.
