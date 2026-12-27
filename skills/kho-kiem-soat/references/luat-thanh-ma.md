# Luật thành mã

## Mục lục

- [Chọn công cụ](#chọn-công-cụ)
- [Phân quyền trong ứng dụng](#phân-quyền-trong-ứng-dụng)
- [Rego và conftest](#rego-và-conftest)
- [Kubernetes](#kubernetes)
- [Terraform](#terraform)
- [Semgrep](#semgrep)
- [Chặn hành động của agent](#chặn-hành-động-của-agent)
- [Đưa vào chặn thật](#đưa-vào-chặn-thật)

## Chọn công cụ

| Việc | Mặc định | Đổi khi |
|---|---|---|
| Ai làm gì trong app, dưới khoảng 5 vai trò (đề xuất) | Một hàm trong mã, gom một chỗ, có bảng test | Nhiều dịch vụ cùng cần, hoặc người ngoài đội mã sửa luật |
| Nhiều luật, muốn nhúng vào app | Cedar | Cần dịch vụ riêng và viết YAML: Cerbos |
| YAML, JSON, Terraform, Dockerfile trong CI | conftest (Rego) | Đã dùng tầng quản lý của HashiCorp: Terraform Policy |
| Chặn khi tạo tài nguyên trong cụm | Pod Security Standards trước, rồi Kyverno | Đã có Rego và người biết Rego: Gatekeeper |
| Mẫu mã nguy hiểm trong repo | Semgrep | Luật lint có sẵn của ngôn ngữ đã làm được |

## Phân quyền trong ứng dụng

1. Vẽ bảng: vai trò × hành động × quan hệ với đối tượng (của mình, cùng khách hàng, khác khách hàng). Mỗi ô là một ca test, kể cả ô từ chối.
2. Mặc định từ chối. Máy chủ luật chết hoặc quá thời gian chờ thì từ chối.
3. Quyền lấy từ phiên phía máy chủ và bản ghi trong cơ sở dữ liệu, không từ thân yêu cầu.
4. Chạy bóng: luật mới tính song song, chỉ ghi chỗ lệch với luật cũ. Hết lệch mới đổi.

Cedar: không có luật cho thì từ chối, luật cấm luôn thắng, luật bị lỗi thì **bỏ qua**. Vì vậy:

- Luật cho phải tự đòi đủ dữ liệu: `context has mfa && context.mfa`. Thiếu dữ liệu thì không cho.
- Luật cấm đọc trường có thể vắng: viết sao cho vắng cũng cấm, ví dụ `forbid(...) unless { context has mfa && context.mfa };`. Viết `when { context.mfa == false }` thì lúc vắng luật bị lỗi và mất tác dụng.
- Danh sách lỗi trong kết quả khác rỗng thì ghi cảnh báo, và từ chối với hành động nhạy cảm.

## Rego và conftest

```rego
package main

import rego.v1

pod_spec := input.spec if input.kind == "Pod"
pod_spec := input.spec.template.spec if input.kind in {"Deployment", "ReplicaSet", "StatefulSet", "DaemonSet", "Job"}
pod_spec := input.spec.jobTemplate.spec.template.spec if input.kind == "CronJob"

containers contains c if some c in pod_spec.containers
containers contains c if some c in pod_spec.initContainers

deny contains msg if {
  some c in containers
  not c.securityContext.allowPrivilegeEscalation == false
  msg := sprintf("%s/%s: đặt securityContext.allowPrivilegeEscalation: false", [input.kind, c.name])
}
```

- `not x == false` bắt cả khi trường **vắng**. Viết `x == true` thì vắng sẽ lọt, trong khi mặc định của Kubernetes có thể chính là giá trị xấu.
- Loại không có trong `pod_spec` (`kind: List`, tài nguyên riêng có mẫu pod) thì luật im và **vẫn xanh**. Tách `List` trước khi kiểm, và so số tệp có `containers` với số tệp luật nhận ra.
- conftest chỉ chạy `package main` nếu không nói khác. Luật ở `package kubernetes` cần `--namespace kubernetes` hoặc `--all-namespaces`; quên thì kết quả là 0 test và **xanh**. Xem số test trong đầu ra.
- OPA 1.x đòi `if` và `contains`; mẫu cũ `deny[msg] { … }` báo lỗi cú pháp. Kiểm phiên bản đang chạy rồi mới chép mẫu.
- So tên ảnh: `not contains(image, ":")` sai với `registry:5000/app`. Tách phần sau dấu `/` cuối, hoặc đòi `@sha256:`. Tiền tố kho ảnh phải kết bằng `/`, nếu không `ghcr.io/my-org` khớp luôn `ghcr.io/my-org-gia`.
- Mỗi luật ba tệp mẫu: xấu, thiếu trường, tốt. Chạy `opa test policy/ --coverage` hoặc `conftest verify --policy policy/`.
- Đếm tệp đầu vào: `k8s/**/*.yaml` trong `sh` có thể không đi sâu vào thư mục con.

## Kubernetes

1. Bật nhãn `pod-security.kubernetes.io/warn` và `audit` ở mức `restricted`; **chưa** đặt `enforce`. Có sẵn, không cần cài gì. Thử mức chặn mà chưa đổi gì: `kubectl label --dry-run=server --overwrite ns --all pod-security.kubernetes.io/enforce=baseline`, đọc cảnh báo về từng pod đang chạy. Sửa hết và được người phụ trách cụm đồng ý mới đặt `enforce: baseline` cho từng không gian tên. `enforce` chỉ chặn Pod: Deployment vẫn được nhận mà pod không lên. Lùi: gỡ nhãn `enforce`.
2. Luật riêng: Gatekeeper có `enforcementAction: dryrun`, `warn`, `deny`; **không ghi gì là `deny`**. Bắt đầu bằng `dryrun` hoặc `warn`.
3. Luật áp cho Deployment phải đọc đường của Deployment. Mẫu hay chép trên mạng khai `kinds: Deployment` nhưng đọc `spec.containers`. Áp cho Pod là chắc nhất; áp cho cả hai thì tách đường đọc.
4. Kể cả `initContainers` và `ephemeralContainers`.
5. Chừa `kube-system` và không gian tên của chính bộ luật, nhưng khóa quyền tạo tài nguyên trong các không gian đó, nếu không chúng thành cửa sau.
6. Xem `failurePolicy` của webhook. `Ignore`: bộ luật chết thì cho qua. `Fail`: bộ luật chết thì cụm không tạo được gì. Chọn có ý thức và ghi lại.
7. NetworkPolicy chỉ có tác dụng khi CNI hỗ trợ. Thử bằng một pod gọi tới chỗ bị cấm. Chặn hết chiều ra thì mở DNS cả UDP và TCP cổng 53.

## Terraform

Đọc từ kế hoạch (`terraform show -json`), không chỉ từ tệp `.tf`: giá trị qua biến và module chỉ hiện ở đó.

- Phân biệt **vắng** và `null`. Trong Terraform Policy, `core::try(attrs.x, [])` chỉ thay khi vắng; `null` đi qua nguyên vẹn rồi làm hỏng phép tính sau. Lấy thô trước, kiểm `null`, rồi mới gán mặc định.
- "Mỗi cha phải có con": đặt luật ở cha (`aws_s3_bucket`), tra con. "Mọi con phải đúng": đặt ở con.
- Quyền IAM nằm ở bốn loại tài nguyên: policy rời, và policy gắn thẳng vào role, user, group. Kiểm một loại là hở ba.
- Terraform Policy 0.4 trở đi kiểm cả tài nguyên **không đổi**; nâng từ 0.3 có thể chặn hàng loạt vì nợ cũ. Đặt `operations` rõ ràng.
- `tfpolicy test` không tính chuỗi `error_message`. Chạy thêm trên một kế hoạch thật.
- Đặt `targets` trong tệp test; thiếu thì mẫu test chạy qua mọi luật trong thư mục và có thể trượt vì luật khác.

## Semgrep

1. Viết tệp test trước: dòng ngay trên mã là `# ruleid: <id>` cho ca phải bắt, `# ok: <id>` cho ca phải bỏ qua. Có ca đã làm sạch, ca hằng số, ca lồng trong `if` và callback.
2. Dữ liệu từ người dùng chảy tới chỗ nguy hiểm: `mode: taint`. Chỉ cấm một lời gọi: mẫu thường.
3. `semgrep --dump-ast --lang <ngôn ngữ> tệp` khi mẫu không khớp mà không hiểu vì sao; `--dataflow-traces` khi taint không chảy tới.
4. `semgrep --validate --config luat.yaml`, rồi `semgrep --test --config luat.yaml tep.py`.
5. Chạy trên cả repo trước khi bật. Trên 20 chỗ báo (đề xuất) thì đọc từng chỗ: luật rộng quá hay nợ thật.
6. Chuyển luật sang ngôn ngữ khác: hỏi lớp lỗi đó có tồn tại ở ngôn ngữ kia không, đừng dịch từng chữ.

## Chặn hành động của agent

Luật nằm ngoài model và ngoài nơi agent sửa được.

- So chuỗi lệnh chỉ là lớp mỏng. Cho `npm *` là cho chạy mã bất kỳ trong `package.json`. Ưu tiên giới hạn quyền tài khoản, thư mục, mạng; so chuỗi đứng sau.
- Cho phép theo danh sách; cấm nối lệnh (`;`, `&`, `|`, `$`, `` ` ``, `>`, xuống dòng) và `..` trong đường dẫn.
- Tệp luật, khóa ký, cấu hình hook: agent không được sửa. Để ngoài thư mục dự án.
- Thử bốn ca hỏng: thiếu tệp luật, hook quá giờ, hook văng lỗi, đầu vào lạ. Ca nào cho qua thì sửa.
- Nhật ký nằm cùng chỗ agent ghi được thì không dùng làm bằng chứng. Chuỗi ký nối nhau phát hiện sửa ở giữa, không phát hiện cắt đuôi; gửi mốc ra nơi khác.

## Đưa vào chặn thật

1. Một luật cho một lỗi đã từng xảy ra. Không bật cả bộ tải về.
2. Chỉ báo 1–2 tuần (đề xuất), đếm chặn nhầm. Còn chặn nhầm thì chưa chặn.
3. Thông báo nói cách sửa, không chỉ nói sai.
4. Ngoại lệ là tệp trong git: luật nào, đối tượng nào, ai ký, hết hạn ngày nào. Hết hạn thì CI đỏ.
5. Đường tắt khẩn cấp có ghi nhật ký, thử một lần trước khi cần.
