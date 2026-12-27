# 11 · Phát hành và vận hành

**Đích:** phát hành là việc nhàm chán, lùi lại trong vài phút, biết hỏng trước khi khách báo, và khôi phục được dữ liệu thật.

Gồm các hạng mục: `devops`, `feature-management`, `eval-observability` (phần giám sát hệ thống).

> Làm một việc cụ thể (CI, image, máy chủ, backup, sự cố…): xem [devops theo 17 loại việc](11-devops-chi-tiet.md); [sản phẩm, đo lường, cờ tính năng theo 15 loại việc](15-san-pham-chi-tiet.md) (phỏng vấn, phễu, thử nghiệm A/B, bật dần).

## Thế nào là đạt

| Kiểm | Ngưỡng | Cách đo | Căn cứ |
|---|---|---|---|
| Năng lực giao hàng | Theo dõi 5 chỉ số: thời gian đưa thay đổi lên, tần suất triển khai, thời gian phục hồi khi triển khai hỏng, tỷ lệ triển khai hỏng, tỷ lệ phải làm lại | Từ lịch sử CI và sự cố, theo từng ứng dụng | [DORA](https://dora.dev/guides/dora-metrics/); đừng biến chỉ số thành mục tiêu |
| Lùi lại | Đã diễn tập, có thời gian đo được | Bấm giờ một lần mỗi quý (đề xuất) | Đề xuất |
| Khôi phục | Dựng lại từ backup vào môi trường trống, đối chiếu số liệu | Diễn tập, ghi mất bao nhiêu dữ liệu và bao lâu | [Google SRE](https://sre.google/sre-book/data-integrity/): điều quan trọng là phục hồi, không phải bản sao |
| Cảnh báo | Gọi người khi đốt 2% ngân sách lỗi trong 1 giờ (tốc độ 14,4) hoặc 5% trong 6 giờ (tốc độ 6); mở phiếu khi 10% trong 3 ngày | Cửa sổ ngắn đi kèm bằng 1/12 cửa sổ dài | [Google SRE](https://sre.google/workbook/alerting-on-slos/), cho SLO 99,9% |
| Hạ tầng | Dựng lại được từ mã, không có bước bấm tay chưa ghi | Dựng môi trường mới từ số không | Đề xuất |

Bản sao dữ liệu trực tiếp (replica, RAID) **không** thay backup: lệnh xóa nhầm được sao chép ngay lập tức.

## Làm theo thứ tự

1. **Một lệnh dựng môi trường dev**, phiên bản công cụ được khóa.
2. **Dựng gói một lần**, cùng một gói đi qua thử nghiệm rồi lên thật. Cấu hình nằm ngoài gói.
3. **Triển khai tự động sau khi cổng xanh.** Bắt đầu với một máy chủ hoặc nền tảng quản lý sẵn. Chỉ dùng Kubernetes khi có người vận hành nó.
4. **Tách triển khai khỏi bật tính năng.** Cờ tính năng có chủ, có ngày gỡ.
5. **Mở dần:** nội bộ → phần nhỏ → tất cả, tự dừng khi chỉ số xấu.
6. **Đặt một SLO** cho hành trình chính, đo từ phía người dùng. Chỉ gọi người khi người dùng bị ảnh hưởng.
7. **Ba tín hiệu nối nhau** bằng một mã yêu cầu: nhật ký, chỉ số, vết. Che dữ liệu riêng trước khi gửi đi.
8. **Backup theo mức mất mát chấp nhận được**, một bản ở nơi khác mà tài khoản sản xuất không xóa được. Diễn tập khôi phục.
9. **Sau sự cố:** dòng thời gian, nguyên nhân, một hàng rào mới có người nhận và có hạn. Không đổ lỗi cá nhân.

## Công cụ tối thiểu

| Cần | Chọn | Ghi chú |
|---|---|---|
| Khóa công cụ | [jdx/mise](../13-dev-stack-devops/README.md#factory-2026-11-04-mise) | |
| Tự host đơn giản | [coollabsio/coolify](../36-self-hosting-homelab/README.md#anhkysuai-coollabsio-coolify) sau [caddyserver/caddy](../32-platform-delivery-engineering/README.md#chuyen-caddy) | Không mở bảng điều khiển ra internet |
| Hạ tầng bằng mã | [opentofu/opentofu](../32-platform-delivery-engineering/README.md#factory-opentofu-2026-11-04) | Bản kế hoạch được duyệt phải là bản được áp |
| GitOps | [argoproj/argo-cd](../32-platform-delivery-engineering/README.md#factory-argocd-2026-11-04) | Khi đã có Kubernetes |
| Phiên bản và nhật ký thay đổi | [googleapis/release-please](../13-dev-stack-devops/README.md#ch-release-please) | |
| Chỉ số và bảng | [prometheus/prometheus](../33-reliability-observability-operations/README.md#n2-prometheus) + [grafana/grafana](../33-reliability-observability-operations/README.md#chuyen-grafana) | |
| SLO thành mã | [slok/sloth](../33-reliability-observability-operations/README.md#sloth-slo-generator) | |
| Theo dõi từ ngoài | [louislam/uptime-kuma](../36-self-hosting-homelab/README.md#chuyen-uptime-kuma) | Đặt ở nơi khác với hệ thống bị theo dõi |
| Việc định kỳ có chạy không | [healthchecks/healthchecks](../33-reliability-observability-operations/README.md#n2-healthchecks) | |
| Backup | [restic/restic](../09-engineering-checklists/README.md#operations-recovery-cost-evidence) | |
| Cờ tính năng | [open-feature/flagd](../28-product-discovery-experimentation/README.md#flagd) | |

## Sai hay gặp

- Có backup mười năm nhưng chưa khôi phục lần nào.
- Cảnh báo CPU 80% lúc nửa đêm trong khi người dùng không thấy gì.
- Sửa tay trên máy chủ, lần triển khai sau bị ghi đè.
- Dựng Kubernetes cho một trang web nhỏ.
- Migration phá dữ liệu đi cùng lần phát hành, không thể lùi. Xem [nhóm 08](08-backend-du-lieu.md).

## Câu giao việc

> Ứng dụng [mô tả], [số] người dùng, ngân sách [tiền]/tháng, nhóm [số] người. Đề xuất cách triển khai đơn giản nhất đủ dùng, nêu điều kiện nào thì phải đổi. Viết CI: kiểm → dựng gói → thử nghiệm → lên thật có nút lùi. Viết kịch bản diễn tập khôi phục từ backup và chạy thử ở môi trường trống, ghi thời gian thật.

## Nguồn và giới hạn

DORA và chương cảnh báo SLO đọc ngày 27/12/2026; chương dữ liệu của Google đọc được nửa đầu. Tốc độ đốt 14,4 và 6 tính cho cửa sổ 30 ngày; dịch vụ ít lượt truy cập cần cách khác. Chi tiết: [mục 32](../32-platform-delivery-engineering/README.md), [mục 33](../33-reliability-observability-operations/README.md), [mục 36](../36-self-hosting-homelab/README.md).
