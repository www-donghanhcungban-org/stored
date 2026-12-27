# Kubernetes

Chọn khi nêu được điều một máy chủ hoặc dịch vụ container không làm được, và có người trực biết sửa cụm.

## Khai báo cho ứng dụng web

| Khoản | Đặt | Vì |
|---|---|---|
| Bộ nhớ | `requests` bằng `limits` | Vượt trần là bị giết; đặt lệch thì bị giết lúc cụm chật |
| CPU | có `requests`; `limits` chỉ khi cần chặn hàng xóm | Vượt trần CPU không bị giết, chỉ chậm đi khó hiểu |
| `readiness` | kiểm thứ làm **riêng pod này** không phục vụ được | Hỏng thì ngừng nhận yêu cầu |
| `liveness` | chỉ "tiến trình còn đáp" | Hỏng thì bị khởi động lại |
| `startupProbe` | cho ứng dụng bật chậm | Tắt hai loại trên tới khi xong |
| Số bản | 2 trở lên, trải khác máy | |

**CSDL không nằm trong `liveness`:** CSDL chậm 30 giây thì mọi pod bị khởi động lại cùng lúc, rồi cùng dồn kết nối vào CSDL. Đặt vào `readiness` thì nhẹ hơn nhưng vẫn rút **toàn bộ** pod khỏi dịch vụ, kể cả trang không cần CSDL. Phép kiểm sâu nên ở một đường dẫn riêng cho CI và giám sát gọi.

Khai rõ `timeoutSeconds`: mặc định 1 giây.

## Tắt êm

Lúc pod bị tắt, việc gỡ khỏi bộ cân bằng tải và việc gửi `SIGTERM` xảy ra **song song**, nên vài giây đầu vẫn có yêu cầu mới tới. Đủ bốn thứ:

1. `preStop` chờ khoảng 5 giây. Image không có `sh` thì lệnh `sleep` hỏng; để ứng dụng tự chờ trong hàm xử lý tín hiệu.
2. Ứng dụng nhận `SIGTERM` (là tiến trình số 1 trong container), ngừng nhận mới, làm nốt việc dở.
3. `terminationGracePeriodSeconds` lớn hơn thời gian chờ cộng yêu cầu dài nhất.
4. Thời hạn giữ kết nối của ứng dụng dài hơn của bộ cân bằng tải, không thì lỗi 502 rải rác.

## Rút máy và nâng cấp

- `PodDisruptionBudget` với `minAvailable: 2` trên dịch vụ có **đúng 2 bản** chặn mọi lần rút máy: nâng cấp cụm treo. Dùng `maxUnavailable: 1`. Dịch vụ một bản thì ngân sách nào cũng hoặc vô dụng hoặc chặn nâng cấp; thêm bản thứ hai.
- `topologySpreadConstraints` với `DoNotSchedule` làm pod kẹt `Pending` khi một vùng hết chỗ. Chọn khi thà thiếu bản còn hơn dồn một vùng; còn lại `ScheduleAnyway`.
- Cụm nâng từng bản nhỏ một, phần điều khiển trước, máy sau. Tìm API sắp bị bỏ trước. Phần điều khiển xong thì nâng nhóm máy ít quan trọng trước, để thử, rồi mới tới nhóm còn lại.
- Bản nhỏ của phần điều khiển thường **không lùi được**. Ngoại lệ: GKE khi chọn kiểu nâng hai bước và còn ở bước đầu (google/skills); EKS lùi đúng một bản nhỏ, trong **7 ngày** sau khi nâng, chỉ với cụm được nâng tại chỗ. Thứ tự: đọc nhóm kiểm `ROLLBACK_READINESS` (`aws eks list-insights`) → lùi nhóm máy và add-on không tương thích → `aws eks update-cluster-version` về bản N-1. Đang có sự cố sau nâng cấp thì xem còn mấy ngày trước tiên.
- GitOps: cụm do Argo CD hay Flux quản thì **merge chính là áp**. `kubectl edit` sẽ bị ghi đè. Trước khi xóa tệp khỏi git, xem tự dọn có bật không.
- `kubectl delete -f` không phải lùi: nó xóa cả thứ có trước thay đổi. Xóa CRD xóa mọi tài nguyên loại đó; xóa namespace xóa cả ổ dữ liệu bên trong.

## Không chạy: đọc theo thứ tự

```bash
kubectl get pods -n <ns> -l <nhãn>
kubectl describe pod <pod> -n <ns>
kubectl logs <pod> -n <ns> --previous
kubectl get events -n <ns> --sort-by=.metadata.creationTimestamp
```

| Thấy | Nghĩ tới |
|---|---|
| `Pending`, `FailedScheduling` | Thiếu tài nguyên **khai**, không phải thiếu tài nguyên dùng; vết bẩn của máy; ổ ở vùng khác |
| `ImagePullBackOff`, `not found` | Sai thẻ hoặc đường dẫn, thường từ lần triển khai vừa rồi. Đừng lao vào quyền |
| `ImagePullBackOff`, `403` hoặc `denied` | Lúc này mới là quyền của máy hoặc khóa kéo image |
| Thoát 137, `OOMKilled` | Chạm trần bộ nhớ. Máy ảo Java, Node đặt vùng nhớ theo trần container |
| Thoát 137 không có `OOMKilled` | Bị giết sau hạn chờ hoặc do `liveness` |
| Thoát 0 mà lặp | Lệnh chạy xong rồi hết: không có tiến trình sống lâu |
| Thoát 1 | Đọc `--previous`: thiếu biến, không tới được phụ thuộc |
| Chạy bình thường mà bị khởi động lại đều đặn | `liveness` quá gắt |
| Chạy mà không nhận yêu cầu | `readiness` đỏ, hoặc nhãn của `Service` không khớp nhãn pod: xem endpoints có rỗng không |

## Tự co giãn

- HPA theo CPU tính trên phần `requests`. Không khai thì báo `<unknown>` và không co giãn.
- Không vừa ghi `replicas` trong tệp do git quản vừa bật HPA: mỗi lần đồng bộ kéo số bản về.
- Thêm bản ứng dụng là thêm kết nối CSDL. Tính trần: số bản tối đa × cỡ bể kết nối phải dưới giới hạn của CSDL.
- Việc chờ mạng thì CPU thấp dù đã quá tải; co giãn theo độ dài hàng đợi hoặc số yêu cầu đang xử lý.

## Khóa và backup

`Secret` chỉ là mã hóa base64; ai đọc được namespace là đọc được. Backup cụm phải kiểm có **ổ dữ liệu và Secret** không: Backup for GKE mặc định tắt cả `--include-volume-data` lẫn `--include-secrets`, nên lịch chạy xanh mà chỉ lưu khai báo. Khi khôi phục, chế độ `delete-and-restore` xóa cả namespace đang có.
