---
name: kho-devops
description: "Đưa phần mềm lên chạy thật và giữ nó chạy: CI/CD, Docker, Terraform, Kubernetes, Cloud Run, máy chủ VPS, canary, lùi bản, giám sát, SLO, cảnh báo, backup máy chủ, sự cố, cắt hóa đơn đám mây. Dùng khi chạy ở máy mà lên máy chủ thì hỏng, pod khởi động lại liên tục, terraform plan đòi xóa thứ gì đó, triển khai xong lỗi 502, web sập, cảnh báo reo cả đêm hoặc im, chưa từng thử khôi phục, tiền cloud tăng. Đổi schema dùng kho-backend; khóa lộ, xâm nhập dùng kho-bao-mat; test trong CI đỏ hoặc chậm dùng kho-kiem-thu; bật tính năng cho vài % người dùng kho-san-pham; máy cá nhân dùng kho-may-tinh-ca-nhan. Keywords: DevOps, GitHub Actions, Dockerfile, IaC, kubectl, rollback, OpenTofu, postmortem."
---

# Đưa lên chạy thật và giữ nó chạy

Trước mỗi lệnh đổi hệ thống đang chạy, biết ba thứ: **đang trỏ vào đâu, mất gì nếu sai, lùi thế nào**. Thiếu một thứ thì mới chỉ được đọc.

## Chọn nhánh

| Tình huống | Làm |
|---|---|
| CI, image, lên bản mới, canary, cấu hình, một máy chủ | [đóng gói và triển khai](references/dong-goi-va-trien-khai.md) |
| Terraform, OpenTofu: đọc plan, đổi tên, state, xóa | [hạ tầng bằng mã](references/ha-tang-bang-ma.md), `scripts/soi_plan.py` |
| Pod không chạy, probe, rút máy, nâng cụm, co giãn | [Kubernetes](references/kubernetes.md) |
| Chỉ số, nhật ký, vết, SLO, cảnh báo ồn hoặc câm | [quan sát và SLO](references/quan-sat-va-slo.md), `scripts/ngan_sach_loi.py` |
| Đang sập, viết báo cáo sau sự cố, backup, hóa đơn cloud | [sự cố, backup, chi phí](references/su-co-backup-chi-phi.md) |

**Đang cháy thì bỏ quy trình dưới**, mở thẳng trang sự cố: khoanh phạm vi, tìm thay đổi trùng giờ, lùi.

Chọn nền thấp nhất đủ dùng: nền tảng chạy hộ hoặc một máy chủ có backup, rồi mới tới dịch vụ container, cuối cùng là Kubernetes.

## Quy trình

1. **Xác nhận đích.** Chạy lệnh hỏi tài khoản, vùng, context, workspace và dán kết quả. Hỏi hệ thống do ai quản: người, Terraform, hay GitOps.
   Xong khi: có đầu ra của lệnh, không phải suy từ tên thư mục.
2. **Đọc hiện trạng** bằng lệnh chỉ đọc: bản đang chạy, thay đổi gần nhất, sức khỏe, backup mới nhất.
   Xong khi: có số nền (lỗi, độ trễ, số bản) để so sau khi đổi.
3. **Lập bản xem trước**: `plan`, `diff`, hoặc chạy khô. Liệt kê thứ bị xóa, thay, khởi động lại, và thứ **không lùi được**.
   Xong khi: mỗi dòng xóa hoặc thay thế có lý do; `soi_plan.py` không còn dòng CHẶN nào chưa có người trả lời.
4. **Viết đường lùi**: lệnh cụ thể, mất bao lâu, dữ liệu nào không về được, số nào thì lùi.
   Xong khi: đã chạy thử đường lùi ở môi trường thử, hoặc ghi rõ là chưa thử.
5. **Người duyệt đúng bản xem trước đó**, rồi áp đúng bản đó, phạm vi nhỏ nhất trước.
   Xong khi: thứ được áp trùng thứ được duyệt (cùng tệp plan, cùng digest).
6. **Kiểm từ phía người dùng**: một hành trình thật, so số nền, đọc nhật ký bản mới.
   Xong khi: có số trước và sau; hạ tầng lập lại kế hoạch ra "không thay đổi".
7. **Để lại dấu**: ai đổi, đổi gì, lúc nào, lệnh lùi; cảnh báo cho kiểu hỏng vừa nghĩ ra.
   Xong khi: người trực đêm nay làm theo được mà không hỏi lại.

## Bẫy

- Đổi tên tài nguyên Terraform cho gọn: kế hoạch là xóa cái cũ, tạo cái mới. Thêm khối `moved`, và kế hoạch phải ra 0 xóa.
- Thay đổi hiện `~` nên tưởng nhẹ. Đặt số ngày giữ backup về 0 xóa backup ngay, áp lại mã cũ không trả về.
- `plan` cho người duyệt rồi `apply` tự lập kế hoạch mới. Lưu `-out` và áp đúng tệp đó.
- Đăng nhập OIDC từ GitHub bị từ chối nên nới `sub` thành `*`. Repo tạo hoặc đổi tên sau 15/7/2026 phát `sub` kèm mã số: chép đúng `sub` thật vào điều kiện.
- `liveness` gọi CSDL: CSDL chậm một lúc, cả dịch vụ khởi động lại cùng lúc và sập thật.
- `PodDisruptionBudget` `minAvailable: 2` cho dịch vụ 2 bản: không rút được máy nào, nâng cấp cụm treo.
- Chép ngưỡng đốt 14,4 cho mọi SLO. SLO 90% thì nó không bao giờ reo; dịch vụ 60 yêu cầu mỗi giờ thì một lỗi đã reo.
- Cảnh báo tỷ lệ lỗi lúc dịch vụ chết hẳn: không có chỉ số, không có cảnh báo. Kèm cảnh báo vắng mặt và phép kiểm từ ngoài.
- `labeldrop` để giảm chuỗi: hai bộ đếm trộn làm một, đồ thị vẫn vẽ nhưng sai. Sửa ở mã phát ra.
- `pg_dump | gzip` báo thành công với tệp cụt. Backup chỉ tính khi đã khôi phục được.
- `ports: "5432:5432"` của Docker vượt qua ufw, CSDL ra internet.
- Khởi động lại hết lỗi nên ghi "nguyên nhân: rò bộ nhớ". Hồi phục không phải bằng chứng; ghi "chưa xác nhận".
- Không thấy lượt gọi nào trong 14 ngày nên xóa. Việc cuối quý và việc Tết nằm ngoài cửa sổ; biểu đồ rỗng có thể do sai vùng.
- Sửa tay trên cụm do GitOps quản hoặc trên thứ Terraform giữ: lần đồng bộ sau xóa bản vá. Ghi lại vào mã ngay.

## Kiểm trước khi báo xong

- [ ] Đã dán tài khoản, vùng, context hoặc workspace thật.
- [ ] Bản đang chạy đúng digest hoặc commit định lên, xem trên hệ thống chứ không trên CI.
- [ ] Một hành trình thật chạy được từ ngoài mạng; lỗi và độ trễ so với số nền.
- [ ] Lệnh lùi đã viết, thời gian đã đo hoặc ghi "chưa thử".
- [ ] Không có khóa trong nhật ký CI, tầng image, tệp plan đính kèm.
- [ ] Cảnh báo mới đã làm cho reo thật một lần tới đúng người.
- [ ] Có dữ liệu thì có bản backup mới, và ngày khôi phục thử gần nhất.

## Cần người quyết

Áp lên môi trường thật; mọi lệnh xóa, thay thế CSDL, giảm thời gian giữ backup hoặc nhật ký; nâng bản chính; đổi DNS, tường lửa, quyền; gỡ khóa state; mục tiêu SLO, mức mất dữ liệu chấp nhận được; mua cam kết dài hạn; thông báo ra khách hàng.

## Giao lại

Đích và phiên bản; thay đổi thực tế (tạo, sửa, xóa); số trước và sau; lệnh lùi, thứ không lùi được; cảnh báo và hướng dẫn trực; chi phí tăng giảm ước tính; thứ sửa tay còn chưa vào mã; điều chưa kiểm.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
