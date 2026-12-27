# Terraform và OpenTofu

Số phiên bản dưới đây là của Terraform nếu không ghi khác. OpenTofu thêm cùng tính năng ở bản khác: hỏi `tofu version` rồi mới viết.

## Trước khi đụng vào

Xác nhận **đích** và ghi ra: tài khoản cùng vùng (`aws sts get-caller-identity` hoặc lệnh tương đương), workspace, tệp biến, khóa state. Tên thư mục hay tên tài khoản không phải bằng chứng. "No changes" trong khi đang chờ có thay đổi gần như luôn là sai workspace.

## Kế hoạch rồi mới áp

```bash
terraform plan -out=tfplan
terraform show -json tfplan > plan.json
python3 scripts/soi_plan.py plan.json
```

Dừng ở đây cho người duyệt. Duyệt xong mới chạy riêng `terraform apply tfplan`.

- Áp **đúng tệp đã duyệt**. Chạy lại `plan` trong bước áp là áp thứ chưa ai xem. State đổi từ lúc lập thì Terraform từ chối tệp cũ: lập lại và duyệt lại.
- `tfplan`, `plan.json`, `*.tfstate` chứa bí mật dạng chữ thường. Không commit, không dán vào PR; hạn chế người tải artefact.
- Kế hoạch có `-target` hoặc `-refresh=false` không cho thấy hết. Không dùng nó để kết luận an toàn.
- Khối "Objects have changed outside of Terraform": có người sửa tay. Hỏi lý do trước khi ghi đè; có thể đó là bản vá lúc sự cố.
- Đang áp thì để yên. Ngắt giữa chừng để lại nửa thay đổi và khóa treo.
- Khóa state đang bị giữ: tìm lần chạy đang giữ nó. `force-unlock` và `-lock=false` khi người khác đang chạy sẽ hỏng state.

## Đọc kế hoạch

| Thấy | Nghĩa |
|---|---|
| `-/+` | xóa **rồi** tạo: có khoảng trống |
| `+/-` | tạo trước, xóa sau |
| `# forces replacement` | thuộc tính này gây thay thế; xem có đáng không |
| `~` | sửa tại chỗ, nhưng vẫn có thể khởi động lại CSDL |
| `moved`, `removed`, `import` | phẫu thuật state, kiểm lại ý định |

**Sửa tại chỗ nhưng không lùi được** (culiops); áp lại mã cũ không trả lại:

- Lưu giữ backup của RDS về 0: xóa hết backup tự động. Giảm số ngày: mất các bản cũ hơn hạn mới.
- Giảm số ngày giữ nhật ký; thêm hoặc rút ngắn luật hết hạn của S3; tắt versioning; tắt khôi phục theo thời điểm của DynamoDB.
- Nâng bản chính của CSDL. MySQL 8.0 → 8.4 và MariaDB 10.6 → 10.11 **là** nâng bản chính dù số đầu không đổi.
- Nâng bản nhỏ của Kubernetes (EKS và GKE có ngoại lệ hẹp: EKS lùi được một bản nhỏ trong 7 ngày, xem trang Kubernetes). Tăng dung lượng ổ.
- Gỡ `prevent_destroy`, tắt `deletion_protection`, bật `skip_final_snapshot`: tự nó vô hại, nhưng là bước đầu của lần xóa sau.
- Trả lại IP tĩnh: thường không lấy lại được đúng địa chỉ đó. Hỏi đối tác nào đang cho phép IP này. Lỡ trả Elastic IP của AWS thì thử **ngay** `aws ec2 allocate-address --domain vpc --address <IP cũ>`: được khi địa chỉ chưa cấp cho tài khoản khác.

`soi_plan.py` bắt: thay thế, xóa, bỏ khỏi state, luật vào mới mở cho cả internet, giảm ngày giữ backup RDS hoặc nhật ký, nâng bản chính (RDS, Cloud SQL, CSDL Azure, EKS, GKE, AKS), tăng ổ, gỡ khóa chống xóa. **Phải tự đọc**: luật hết hạn S3, versioning, khôi phục theo thời điểm, IP tĩnh bị gỡ, CSDL đặt công khai (`publicly_accessible`, `authorized_networks`), mọi thứ hiện `(known after apply)`, và loại tài nguyên lạ. Script không in giá trị.

## Đổi mã mà không xóa tài nguyên

- Đổi tên tài nguyên, đưa vào module: thêm khối `moved` (1.1 trở lên), rồi kế hoạch phải ra **0 xóa**. Không có `moved` thì đổi tên là xóa và tạo lại.
- `count` theo danh sách: bỏ phần tử giữa làm mọi phần tử sau đổi địa chỉ. Dùng `for_each` với khóa có nghĩa. `count` chỉ cho bật hoặc tắt một thứ.
- Khóa của `for_each` phải biết được lúc lập kế hoạch; không lấy từ mã do nhà cung cấp sinh ra.
- Nhận tài nguyên có sẵn: khối `import` (1.5 trở lên), xem được ở PR, thay cho lệnh `terraform import`.
- Bỏ quản lý mà giữ tài nguyên thật: khối `removed` với `lifecycle { destroy = false }` (Terraform 1.7, OpenTofu 1.10 trở lên). OpenTofu 1.7–1.9: khối này chỉ nhận `from`, và đã có nghĩa là quên mà không xóa.
- Bỏ một provider: xóa tài nguyên trước, giữ provider; xong mới gỡ provider.

## Khóa và bí mật

- `sensitive = true` chỉ che trên màn hình, giá trị **vẫn nằm trong state**. Muốn không vào state: tham số `*_wo` (Terraform 1.11, OpenTofu 1.11 trở lên) hoặc `ephemeral` (Terraform 1.10, OpenTofu 1.11 trở lên).
- Dùng `password_wo` mà đọc mật khẩu bằng data source thì data source vẫn ghi nó vào state.
- OpenTofu có mã hóa state; mất khóa là mất state, nên cất khóa ở nơi khác.
- State trên S3: `use_lockfile = true` (1.10 trở lên), không cần DynamoDB nữa. Bật versioning cho bucket để cứu state hỏng.

## Tổ chức

- Mỗi môi trường một state **và** một tài khoản hoặc vai trò riêng. Workspace không phải ranh giới quyền.
- Tách state khi khác nhịp thay đổi hoặc khác nhóm; dữ liệu tách khỏi phần tính toán, để lần áp hằng ngày không chạm tới CSDL.
- Commit `.terraform.lock.hcl`. Nâng provider ở PR riêng.
- Phát hiện sửa tay: chạy hằng đêm `terraform plan -detailed-exitcode`: 0 là khớp, 1 là lỗi, 2 là lệch. Báo người. **Đừng** tự áp theo lịch: nó âm thầm gỡ bản vá khẩn cấp.
- `check` chỉ cảnh báo. Muốn chặn thì dùng `precondition` hoặc `postcondition`.
- `ignore_changes = all` để hết ồn là che sai lệch; chỉ bỏ qua thuộc tính do hệ thống khác quản, ghi lý do.

## Xóa

`terraform plan -destroy` và đọc **từng** tài nguyên sẽ mất, kể cả khi dùng `-target`: thứ khác tham chiếu qua `locals` bị kéo theo. Người duyệt danh sách. Không `-auto-approve`.

## Lùi

`git revert` → kế hoạch mới → duyệt → áp. Không áp lại tệp state cũ. Lùi mã không trả lại dữ liệu đã xóa: khôi phục bản chụp tạo ra tài nguyên **mới** với địa chỉ mới.
