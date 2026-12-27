# 12 · Tự động hóa quy trình

**Đích:** quy trình chạy đúng khi không ai nhìn, tự nói khi hỏng, và chạy lại không làm trùng việc.

Gồm các hạng mục: `workflow-automation`, `durable-execution`, `low-code`, `scheduling`, `project-management`.

> Làm một việc cụ thể: xem [tự động hóa theo 13 loại việc](12-tu-dong-hoa-chi-tiet.md) (việc theo lịch, n8n, duyệt nhiều cấp, hóa đơn, email); [quản lý dự án và hỗ trợ khách theo 9 loại việc](12-du-an-ho-tro-chi-tiet.md) (chia việc, bảng Kanban, hộp thư chung, SLA).

## Thế nào là đạt

| Kiểm | Ngưỡng | Cách đo | Căn cứ |
|---|---|---|---|
| Chạy lại an toàn | Chạy hai lần cùng đầu vào, tác dụng một lần | Chạy lại từng bước, đếm email và bản ghi | Đề xuất |
| Chết giữa chừng | Tắt ở bất kỳ bước nào, bật lại vẫn ra kết quả đúng | Tắt tiến trình có chủ ý | Đề xuất |
| Im lặng là lỗi | Không chạy đúng giờ thì có người biết | [healthchecks/healthchecks](../33-reliability-observability-operations/README.md#n2-healthchecks): báo khi **không** nhận tín hiệu | Đề xuất |
| Người duyệt | Gửi ra ngoài, chi tiền, xóa: có bước xem trước | Thử bỏ qua bước duyệt, phải bị chặn | [PLAYBOOK §2](../PLAYBOOK.md#2-tài-liệu-dữ-liệu-văn-phòng--tự-động-hóa) |
| Đối soát | Số đầu vào = thành công + lỗi + đang chờ | Báo cáo mỗi lần chạy | Đề xuất |
| Có lãi | Thời gian tiết kiệm lớn hơn công nuôi | Đo trước và sau 4 tuần | Đề xuất |

## Làm theo thứ tự

1. **Làm tay và ghi lại** ít nhất 5 lần, cả ngoại lệ. Bỏ bước thừa trước khi tự động hóa.
2. **Vẽ bước, đầu vào, đầu ra, người chịu trách nhiệm.** Đánh dấu bước không lùi được.
3. **Chọn mức công cụ thấp nhất đủ dùng:** tính năng có sẵn → script theo lịch → low-code → hàng đợi trong ứng dụng → máy chạy bền.
4. **Đặt khóa chống trùng** cho mỗi việc, ví dụ `hoa-don-{số}-{tháng}`, lưu trước khi làm.
5. **Thử lại có trần:** giãn dần, thêm ngẫu nhiên, chỉ với lỗi tạm thời. Hết lượt thì vào hàng chờ xử lý tay, không biến mất.
6. **Chạy bóng:** làm mọi thứ trừ bước gửi thật, so với kết quả làm tay trong 1–2 tuần (đề xuất).
7. **Mở dần** từ một khách hoặc một phòng.
8. **Viết trang vận hành:** dừng thế nào, chạy lại thế nào, ai được gọi, khóa truy cập nằm đâu.

### AI trong quy trình

Để AI đọc, phân loại, soạn nháp. Để mã tính toán, kiểm và thực hiện. Đầu ra của AI phải qua schema và luật nghiệp vụ trước khi đi tiếp. Dưới ngưỡng tin cậy thì chuyển người.

### Quản lý dự án

Một nguồn sự thật cho việc đang làm. Mỗi việc có chủ, tiêu chí xong, và giới hạn số việc làm song song. Công cụ gọn, việc nằm trong repo: [MrLesk/Backlog.md](../21-autonomous-workflows/README.md#n2-backlog-md).

## Công cụ tối thiểu

| Cần | Chọn | Ghi chú |
|---|---|---|
| Nối dịch vụ, ít mã | [n8n-io/n8n](../05-low-code-llm-platforms/README.md#ch-n8n) | License Sustainable Use: kiểm điều kiện nếu bán lại dịch vụ |
| Cho agent dựng n8n | [czlonkowski/n8n-skills](../05-low-code-llm-platforms/README.md#xlsx-2026-11-23-n8n-skills-czlonkowski) | Dựng ở môi trường thử, xuất ra git |
| Giao thức thiết bị, IoT | [node-red/node-red](../05-low-code-llm-platforms/README.md#factory-lowcode-runtime-boundaries-2026-11-04) | |
| Hàng đợi trong Postgres | [timgit/pg-boss](../21-autonomous-workflows/README.md#n2-timgit-pg-boss), [graphile/worker](../21-autonomous-workflows/README.md#n2-graphile-worker) | |
| Chạy bền nhiều ngày | [temporalio/temporal](../21-autonomous-workflows/README.md#ch-temporal) | Mạnh nhưng nặng; đổi mã phải kiểm chạy lại lịch sử |
| Quy trình nghiệp vụ BPMN | [flowable/flowable-engine](../21-autonomous-workflows/README.md#nt-flowable-engine) | Khi nghiệp vụ cần sơ đồ chuẩn và người duyệt |

## Sai hay gặp

- Tự động hóa một quy trình đang sai, nên sai nhanh hơn.
- Thử lại cả lỗi "không đủ quyền" hay "dữ liệu sai", lặp vô hạn.
- Dùng tài khoản cá nhân của nhân viên; nghỉ việc là quy trình chết.
- Luồng low-code 80 nút, không ai dám sửa, không có trong git.
- Báo "thành công" khi xử lý được 0 dòng.

## Câu giao việc

> Quy trình hiện tại: [các bước, tần suất, ngoại lệ]. Chỉ ra bước nên bỏ trước. Đề xuất công cụ nhẹ nhất đủ dùng. Mỗi bước nêu: khóa chống trùng, lỗi nào thử lại, lỗi nào chuyển người. Có chế độ chạy bóng. Test bắt buộc: chạy hai lần, tắt giữa chừng, đầu vào 0 dòng, dịch vụ ngoài trả lỗi 500 trong 10 phút.

## Nguồn và giới hạn

Phần lớn là thực hành tổng hợp từ hồ sơ trong kho, chưa chạy đo. Chuẩn BPMN, DMN, CloudEvents: [STANDARDS](../STANDARDS.md#tự-động-hóa-và-quy-trình). Chi tiết: [mục 21](../21-autonomous-workflows/README.md), [mục 05](../05-low-code-llm-platforms/README.md).
