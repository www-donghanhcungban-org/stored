# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Hai script là của kho. `soi_plan.py` mới thử với dữ liệu giả theo định dạng JSON của Terraform, **chưa thử với kế hoạch thật**; lệnh `terraform`, `kubectl`, `gh` lấy từ nguồn, chưa chạy lại.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [antonbabenko/terraform-skill](https://github.com/antonbabenko/terraform-skill) `f5a1959` | `SKILL.md`, references về state, CI/CD, mẫu mã, bảo mật | Apache-2.0 | Phiên bản sàn của từng tính năng, `moved`, bí mật trong state, áp đúng tệp plan |
| [hashicorp/agent-skills](https://github.com/hashicorp/agent-skills) `5e30fa5` | `refactor-module`, `terraform-test` | MPL-2.0 | Kiểm 0 xóa sau khi tách module |
| [culiops/culiops-skills](https://github.com/culiops/culiops-skills) `4a9dc6d` | `iac-change-execution`, `pre-flight`, `sre-investigate`, `cost-optimize-plan`, `cloud-cost-investigate` | MIT | Xác nhận đích, bảng một chiều, nhãn độ chắc, hoạt động khác gắn kết |
| [google/skills](https://github.com/google/skills) `d2539b3` | GKE: độ tin cậy, gỡ lỗi, nâng cấp, backup, HPA; cảnh báo SLO; Cloud Run cơ bản; thiết kế CI/CD | Apache-2.0 | Mã thoát, thứ tự nâng cụm, cờ backup mặc định tắt |
| [grafana/skills](https://github.com/grafana/skills) `dabe5c7` | `alerting-irm`, `promql`, `prometheus-label-strategy` | Apache-2.0 | Cửa sổ `rate`, bẫy bỏ nhãn, không có dữ liệu là trạng thái riêng |
| [dash0hq/agent-skills](https://github.com/dash0hq/agent-skills) `de1f0ab` | `otel-instrumentation`, `otel-collector` (lấy mẫu, bộ xử lý) | Apache-2.0 | Lấy mẫu ở Collector, hàng đợi có lưu đĩa |
| [wshobson/agents](https://github.com/wshobson/agents) `6bd8827` | `slo-implementation`, `deployment-pipeline-design`, `github-actions-templates`, `postmortem-writing`, `incident-runbook-templates` | MIT | Chuỗi rỗng khi không có lỗi, phép đo chưa kết luận, mẫu báo cáo |
| [getsentry/skills](https://github.com/getsentry/skills) `6bc9c0e` | `iterate-pr`, `gha-security-review` | Apache-2.0 | Đọc log thật trước khi sửa CI |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) `702dac3` | `shipping-and-launch` | MIT | Ngưỡng đi tiếp, giữ, lùi so với bản cũ |
| [planetscale/database-skills](https://github.com/planetscale/database-skills) `c8f8149` | PostgreSQL: backup và khôi phục | MIT | `archive_command`, theo dõi lỗi lưu nhật ký ghi |

## Chỗ các nguồn trái nhau, đã chọn

| Điểm | Nguồn nói | Chọn |
|---|---|---|
| Kiểm CSDL ở `readiness` | wshobson: kiểm cả CSDL, bộ nhớ đệm, hàng đợi | Chỉ thứ riêng của pod. Phụ thuộc chung hỏng thì mọi pod cùng rời tải; kiểm sâu để ở đường riêng |
| Ngưỡng canary | wshobson: thành công từ 95%; Addy Osmani: so với bản cũ | So với bản cũ, kèm số yêu cầu tối thiểu |
| Khóa đám mây trong CI | wshobson: khóa tĩnh trong secrets; antonbabenko: OIDC | OIDC, `sub` ghi đúng repo và nhánh |
| Ngưỡng đốt chậm | wshobson: 6 lần trong 6 giờ; Google: 1 lần trong 3 ngày | Cả ba mức; mức 1 chỉ tạo việc, không gọi đêm |
| 14,4 với chu kỳ 28 ngày | Google dùng nguyên 14,4 | Tính lại: 13,44. Lệch nhỏ, nhưng script in số đúng |
| PDB | Google: `minAvailable: 2` cho dịch vụ từ 2 bản | `maxUnavailable: 1`, vì đúng 2 bản thì mẫu kia chặn rút máy |
| Gộp lô ở Collector | Nhiều mẫu cũ: bộ xử lý `batch`; Dash0: `sending_queue` | `sending_queue` có lưu đĩa |
| Lấy mẫu vết | Phổ biến: tỷ lệ ở SDK; Dash0: ở Collector | Collector; hệ thống nhỏ giữ hết |

Không có trong các skill trên, thêm từ hiểu biết chung nên cần kiểm lại: ống lệnh che mã thoát, giới hạn thùng của histogram, thời hạn giữ kết nối so với bộ cân bằng tải, `pg_dumpall` cho vai trò, `replicas` đánh nhau với HPA, thứ tự `SIGTERM` và gỡ khỏi tải.

Hạn chứng chỉ Let's Encrypt và cổng Docker vượt tường lửa lấy từ trang [vận hành theo 17 loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/11-devops-chi-tiet.md) của kho.
