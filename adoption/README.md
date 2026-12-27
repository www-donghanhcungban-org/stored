<!-- File sinh tự động bởi scripts/build_adoption.py; sửa data/projects.json rồi chạy lại. -->

# Kho áp dụng: hồ sơ đáng mang sang dự án (từ 6 điểm)

Lớp chắt lọc trên [catalog](../catalog/README.md): chấm 2857 hồ sơ theo thang 1-10 ([RUBRIC](RUBRIC.md)), **chỉ giữ 1034 hồ sơ từ 6 điểm** (trong đó 428 hồ sơ từ 8 điểm). Dành cho agent đang cần tìm skill, công cụ, giao thức hay mẫu để áp dụng vào dự án của mình. Đọc kèm [PLAYBOOK.md](../PLAYBOOK.md) (mục đã viết cách áp dụng chi tiết) và [GUIDES.md](../GUIDES.md).

Điểm tính tự động từ dữ liệu đã kiểm trong catalog (khả năng áp dụng, mức bằng chứng, quyền tái dùng, cờ rủi ro), không đọc lại mã nguồn. Hồ sơ dưới 6 điểm không bị loại khỏi catalog; chúng chỉ không nằm trong lớp này. Chỉ số này **không phải phán quyết chất lượng**: nó có thể xếp thấp một công cụ tốt nhưng mới chỉ đọc tài liệu, hoặc xếp cao một công cụ chưa hợp bối cảnh của bạn.

## Cách agent dùng

1. Dùng thư viện Python [`stored_kb`](../README.md#thư-viện-stored_kb) (`python -m stored_kb search "tác vụ"`) hoặc lọc trực tiếp `src/stored_kb/data/adoption.json` theo `group`, `category` hoặc `use_for` khớp tác vụ; sắp theo `score`. Mỗi mục có `profile` dẫn về hồ sơ gốc (bằng chứng, giới hạn, phương án thay thế) và `verified_ref` để ghim đúng bản đã đọc.
2. Chọn 2-3 ứng viên cùng loại, đọc hồ sơ gốc, so sánh theo bối cảnh dự án của bạn (stack, license, dữ liệu rời máy).
3. Làm danh sách kiểm bên dưới, thử ở phạm vi nhỏ và có đường gỡ.
4. Gặp sai lệch so với hồ sơ (bản mới, license đổi, mô tả không khớp): ghi nhận theo [CONTRIBUTING.md](../CONTRIBUTING.md) thay vì sửa lặng lẽ.

## Kiểm trước khi áp dụng

- Ghim phiên bản (tag/SHA); so với `verified_ref` của hồ sơ để biết mã đã đổi bao nhiêu kể từ lần đọc.
- Đọc LICENSE thật. Cột `rights` trong dữ liệu chỉ là phân loại thô theo chuỗi license của hồ sơ; code, model, dữ liệu, font có thể khác nhau.
- Ghi lại dữ liệu rời máy (telemetry, API bên thứ ba) và quyền tool/hook mà mục đó đòi.
- Với skill/plugin/hook: cài ở phạm vi dự án, chạy trong sandbox hoặc nhánh riêng, có phép đo trước/sau và đường gỡ.
- Điểm `evidence` bằng 0 nghĩa là mới đọc tài liệu: coi các tuyên bố hiệu năng là chưa kiểm.

## Phân bố

| Nhóm | Từ 6 điểm | Từ 8 điểm |
|---|---|---|
| [AI agent, skill & điều phối](by-group/ai-agents.md) | 349 | 111 |
| [Đánh giá, an toàn & chất lượng](by-group/trust.md) | 267 | 126 |
| [Thiết kế, giao diện & media](by-group/design-media.md) | 118 | 44 |
| [Mô hình, dữ liệu & tài liệu](by-group/models-data.md) | 93 | 56 |
| [Kỹ thuật phần mềm & vận hành](by-group/software.md) | 71 | 47 |
| [Tự động hóa & quy trình](by-group/automation.md) | 60 | 31 |
| [Học tập, tài liệu & tri thức](by-group/knowledge.md) | 38 | 13 |
| [Kỹ thuật công trình & không gian](by-group/engineering.md) | 34 | 0 |
| [Ứng dụng người dùng cuối](by-group/end-user.md) | 4 | 0 |

| Điểm | Số hồ sơ (toàn catalog) |
|---|---|
| 9 | 217 |
| 8 | 211 |
| 7 | 112 |
| 6 | 494 |
| 5 | 443 |
| 4 | 660 |
| 3 | 390 |
| 2 | 173 |
| 1 | 157 |

Xem [TOP.md](TOP.md) cho các mục từ 8 điểm. Dữ liệu máy đọc: [adoption.json](../src/stored_kb/data/adoption.json); thư viện truy vấn: [stored_kb](../README.md#thư-viện-stored_kb).
