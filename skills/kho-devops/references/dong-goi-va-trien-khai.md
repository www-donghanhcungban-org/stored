# CI, image, phát hành, một máy chủ

## CI

- CI gọi **đúng lệnh** đang chạy ở máy dev. Luật chỉ có trong CI thì mỗi lần đỏ phải đoán.
- Dựng gói **một lần**, đẩy lên kho, ghi lại digest; test, thử, thật đều dùng digest đó. Truyền `ten@sha256:…` giữa các bước, không truyền thẻ: thẻ có thể trỏ sang thứ khác giữa hai bước.
- Bước bị bỏ qua vẫn hiện xanh ở luật nhánh. Thêm một bước gộp cuối cùng với `if: always()`, kiểm kết quả từng bước là `success`, và chỉ bắt buộc bước đó.
- `continue-on-error`, `|| true`, chạy lại tới khi xanh đều là tắt cổng. Test chập chờn thì cách ly có tên người và ngày hết hạn.
- Lệnh có ống: `test | tee log` trả mã của `tee`. Trong GitHub Actions khai `shell: bash` để bật `pipefail`.
- Khóa bộ nhớ đệm gồm hệ điều hành, phiên bản ngôn ngữ, mã băm tệp khóa. Bộ nhớ đệm từ nhánh lạ không được dùng cho bản phát hành.
- Đăng nhập nhà cung cấp bằng OIDC. Điều kiện `sub` ghi đúng repo **và** nhánh hoặc môi trường; ký tự đại diện kiểu `repo:<tổ chức>/*` cho mọi repo mượn quyền.
- `sub` của GitHub có **hai dạng**. Repo tạo, đổi tên hoặc chuyển chủ sau 15/7/2026: `repo:<chủ>@<mã chủ>/<repo>@<mã repo>:ref:refs/heads/main`. Repo cũ: không có `@<mã>`, trừ khi tự bật. Job có khai `environment` thì đuôi là `:environment:<tên>`, không phải `:ref:…`. Bị từ chối thì in `sub` thật của lần chạy đó (chỉ trường `sub`, không in cả token), chép nguyên vào điều kiện; đừng nới bằng `*`.
- Triển khai: `concurrency` theo môi trường, không hủy lần đang chạy. Hai lần triển khai chồng nhau có thể để bản cũ thắng.
- Đọc lỗi: `gh run view <mã> --log-failed`, tìm dòng lỗi **đầu tiên**. Nói được "đỏ vì X" rồi mới sửa. Hai lần sửa vẫn cùng lỗi thì dừng lại hỏi.
- Rà bảo mật của workflow (PR lạ, tiêm lệnh, ghim action) là việc của kho-bao-mat.

## Image

- Chép tệp khóa phụ thuộc và cài trước, chép mã sau: đổi mã không phải cài lại.
- `ENV`, `ARG`, tệp xóa ở tầng sau đều còn trong lịch sử image. Khóa lúc dựng thì dùng `RUN --mount=type=secret`.
- `CMD ["node","server.js"]`, không phải `CMD npm start` hay dạng chuỗi: lớp vỏ ở giữa không chuyển tín hiệu tắt, container bị giết sau hạn chờ và yêu cầu đang chạy bị cắt.
- Nghe ở `0.0.0.0`, đọc cổng từ biến môi trường. Nghe `127.0.0.1` là lý do hay gặp nhất khi "chạy được ở máy tôi mà nền tảng báo không khởi động".
- Dựng trên máy ARM rồi chạy trên máy x86 thì lỗi `exec format error`: khai nền tảng khi dựng.
- Ghim digest image nền **và** có bot mở PR khi digest đổi. Chỉ làm vế đầu là đóng băng lỗ hổng.

## Lên bản mới

1. **Lùi được trước đã.** Bấm giờ một lần lùi ở môi trường thử. Mã cũ phải chạy được với schema mới: thêm trước, xóa ở lần phát hành sau (kho-backend).
2. Kiểm nhanh sau khi lên bằng **một hành trình thật** (đăng nhập, tạo đơn thử, đọc lại), không chỉ trang sức khỏe.
3. Mở dần, so bản mới với bản cũ **trong cùng khoảng thời gian**:

   | Chỉ số so với bản cũ | Đi tiếp | Giữ lại xem | Lùi |
   |---|---|---|---|
   | Tỷ lệ lỗi | trong 10% | tới gấp đôi | trên gấp đôi |
   | Độ trễ p95 | trong 20% | 20–50% | trên 50% |

   (Addy Osmani.) Ngưỡng cố định kiểu "thành công trên 95%" bỏ qua bản mới làm lỗi tăng từ 0,1% lên 4%.
4. Lưu lượng nhỏ thì tỷ lệ vô nghĩa: 1% của 200 yêu cầu là 2 yêu cầu. Dưới vài trăm yêu cầu mỗi bậc (đề xuất) thì bật cho nhân viên trước rồi mở theo nhóm khách, đừng giả vờ có canary.
5. Phép đo không có dữ liệu **không phải là đạt**. Tên chỉ số đổi trong bản mới là nguyên nhân thường gặp. Argo Rollouts tách hai ca:
   - **Error**: truy vấn Prometheus rỗng mà điều kiện đọc `result[0]`. Lỗi liền nhau quá `consecutiveErrorLimit` (mặc định 4) thì rollout tự hủy, trở về bản cũ.
   - **Inconclusive**: khai cả điều kiện đạt lẫn hỏng mà số rơi vào khoảng giữa. Rollout **tạm dừng tới khi có người bấm**; `inconclusiveLimit` (mặc định 0) chỉ cho đo lại thêm, không làm nó tự lùi. Cảnh báo khi dừng quá lâu.
   - Muốn rỗng là hỏng ngay: chỉ khai `successCondition: len(result) > 0 && result[0] >= <ngưỡng>`. Mẫu `len(result) == 0 || …` ở `successCondition` làm ngược lại: không có số thì cho đạt.
6. Xong thì theo dõi hết một chu kỳ bận nhất trong ngày rồi mới xóa bản cũ. Cờ tính năng có chủ và ngày gỡ.

**Lùi không hoàn tác được:** thư đã gửi, tiền đã thu, tin đã vào hàng đợi theo dạng mới, dữ liệu bản mới đã ghi, bộ nhớ đệm trình duyệt. Liệt kê trước khi lên. `helm rollback` không trả lại dữ liệu trong ổ, CRD, hay migration do hook chạy.

## Cấu hình và khóa

- Thiếu cấu hình bắt buộc thì ứng dụng dừng ngay lúc khởi động, in **tên** biến thiếu.
- Biến kiểu `NEXT_PUBLIC_`, `VITE_` nằm trong mã gửi tới trình duyệt và được chốt lúc dựng, nên đổi môi trường là phải dựng lại. Giá trị khác nhau theo môi trường thì đọc lúc chạy.
- Đổi khóa không dừng dịch vụ: hệ thống nhận cả hai khóa → chuyển bên gửi → bỏ khóa cũ khi nhật ký cho thấy hết người dùng.

## Một máy chủ

Đủ cho phần lớn dự án nhỏ. Thứ tự: đăng nhập bằng khóa, tắt mật khẩu (giữ một phiên đang mở để thử) → tường lửa → tự vá bảo mật → proxy có HTTPS → dịch vụ → backup ra nơi khác → kiểm từ **bên ngoài**.

- `ports: "5432:5432"` trong Docker mở cổng ra internet **bất kể ufw**. Dịch vụ nội bộ thì bỏ `ports`, hoặc viết `127.0.0.1:5432:5432`. Quét từ máy khác để tin.
- Nhật ký container mặc định không xoay vòng, đầy đĩa sau vài tháng. Đặt `max-size` và `max-file`.
- Đặt trần bộ nhớ từng container, chừa phần cho hệ điều hành; không thì hệ điều hành chọn CSDL để giết.
- `docker compose down -v` xóa luôn ổ dữ liệu. `docker compose up -d` không tự lấy image mới cùng thẻ.
- `depends_on` chỉ chờ container bật; cần sẵn sàng thì thêm `healthcheck` và `condition: service_healthy`.
- Thử thật: khởi động lại máy, xem mọi thứ có tự lên.
- Chứng chỉ: Let's Encrypt rút mặc định còn 64 ngày từ 10/2/2027 và 45 ngày từ 16/2/2028, nên lịch gia hạn cứng 60 ngày sẽ hỏng. Dùng công cụ tự gia hạn theo ARI, và cảnh báo ngày hết hạn từ bên ngoài.
