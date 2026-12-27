# Nguồn

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Các bước chưa được chạy lại trên dự án thật.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [robustagile/six-sigma-in-r-skill](https://github.com/robustagile/six-sigma-in-r-skill) `2343167` | SKILL.md, control_charts, capability_sigma_level, method_by_problem, method_by_data_shape | Apache-2.0 | Chọn biểu đồ, hằng số, Cpk và Ppk, bốn luật Western Electric |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) `e4e38c1` | iso-standards-readiness (kèm iso-17025, assurance-lanes, evidence-architecture, mẫu CAPA), uncertainty-and-units (gum, reporting), experimental-design, analytical-method-validation (statistics) | MIT | Chứng nhận và công nhận, trường của phiếu khắc phục, độ không đảm bảo, bố trí thử nghiệm |
| [timescale/pg-aiguide](https://github.com/timescale/pg-aiguide) `973ba41` | timescaledb-hyperfunctions | Apache-2.0 | Bộ đếm về 0, trung bình theo thời gian, thời lượng trạng thái qua ranh giới ca |
| [wshobson/agents](https://github.com/wshobson/agents) `6bd8827` | postmortem-writing (kèm acceptance-examples) | MIT | Khi nào được gọi là nguyên nhân gốc, dừng hỏi ở nấc còn bằng chứng |
| [M1ndSmith/ASPC](https://github.com/M1ndSmith/ASPC), hồ sơ trong kho | không mở repo, chỉ đọc hồ sơ mục 38 | MIT theo hồ sơ | Thứ tự cổng trước khi khóa giới hạn, số bậc từ 5, độ phân giải một phần mười dung sai |
| [huft-jonathan/pyshewhart](https://github.com/huft-jonathan/pyshewhart), hồ sơ trong kho | không mở repo, chỉ đọc hồ sơ mục 38 | MIT theo hồ sơ | Lỗi lệch một ở luật đếm, làm ca thử cho script |
| [Trang nền](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/14-xuong-chat-luong-chi-tiet.md) và [hồ sơ mục 38](https://github.com/www-donghanhcungban-org/stored/blob/main/38-industrial-quality-manufacturing/README.md) | các phần liên quan | kho này | Số của NIST và oee.com, thứ tự MSA rồi SPC, trạng thái ISO 9001 |

Mở thêm cùng ngày: [NIST/SEMATECH, mục 5.3.3.7](https://www.itl.nist.gov/div898/handbook/pri/section3/pri337.htm) về số lần chạy và cách rải điểm giữa.

## Mâu thuẫn và cách chọn

| Điểm | Khác nhau | Kho chọn |
|---|---|---|
| Bật luật phụ | six-sigma-r: chỉ khi được yêu cầu; vài công cụ bật cả bộ | Luật 1 và 4, thêm khi có người xử lý |
| Chuỗi một phía | 8 điểm; PowerBI-SPC mặc định 7 và điểm đúng tâm không cắt chuỗi | 8 điểm, điểm đúng tâm cắt chuỗi, và phải ghi ra |
| Thiếu sigma ngắn hạn | six-sigma-r lùi về độ lệch chuẩn toàn bộ mà vẫn gọi Cpk; OpenQMS tính tương tự | Không lùi: tính từ khoảng di động, còn lại gọi là Ppk |
| %GRR 10–30% và số bậc từ 5 | Hai mốc lệch nhau ở vùng 27–30% | Báo cả hai, theo hợp đồng |
| Hỏi "vì sao" | Thói quen làm đủ năm nấc; wshobson: dừng khi hết bằng chứng | Dừng khi hết bằng chứng |
| Kiểm chuẩn | six-sigma-r gợi ý trị số p trên 0,05 | Nhìn hình trước, trị số p chỉ phụ |

## Chưa chắc

- Mốc %GRR lấy từ nguồn thứ cấp; kho không đọc sổ tay AIAG và không đọc nội dung điều khoản ISO.
- Cận dưới của chỉ số năng lực là xấp xỉ, chưa hiệu chỉnh cho sigma từ khoảng di động.
- Script chưa so với phần mềm thương mại; chỉ có ca tính tay và mô phỏng ngẫu nhiên.
- Mặc định "luật 1 và 4" là đề xuất, chưa đo ở xưởng.
- Số báo nhầm có tính biểu đồ khoảng di động (75 và 105 điểm) là mô phỏng của kho: số liệu chuẩn, độc lập, giới hạn biết đúng, 20.000 lượt. Cùng cách chạy cho 370 với riêng luật 1, khớp 371 của NIST.
