# Thư viện, CI và phát hành

Đọc khi có danh sách CVE, khi sửa `.github/workflows`, hoặc trước khi mở mã nguồn.

## Xếp thứ tự vá

Điểm CVSS nói lỗi nặng tới đâu, không nói có ai dùng nó hay không. Lấy đủ bốn dữ kiện cho mỗi CVE **đúng phiên bản trong tệp khóa**:

1. Có trong danh sách đã bị khai thác (CISA KEV) không.
2. EPSS: xác suất bị khai thác trong 30 ngày, 0 đến 1. `https://api.first.org/data/v1/epss?cve=CVE-A,CVE-B`, tối đa 100 mã mỗi lần.
3. Mã của mình có gọi tới hàm lỗi không, với dữ liệu từ ngoài không.
4. Thành phần đó có phơi ra ngoài không: chạy thật, chỉ lúc dựng, hay chỉ trong test.

| Nhóm | Điều kiện | Hạn (đề xuất) |
|---|---|---|
| Làm ngay | Trong KEV và không chứng minh được là không chạm tới | 48 giờ |
| Tuần này | Chạm tới được từ ngoài, và EPSS từ 0,1 trở lên hoặc hậu quả là chạy mã, vượt đăng nhập | 7 ngày |
| Nhịp thường | Chạm tới được nhưng khó, hoặc chưa rõ có chạm tới không | 30 ngày |
| Ghi rồi hoãn | Có bằng chứng không chạm tới | Lý do, người ký, ngày xem lại |

- **Thiếu điểm EPSS là chưa biết, không phải 0.** CVE mới công bố thường chưa có điểm. Mẫu mã trên mạng hay gán 0 cho chỗ thiếu, đẩy đúng mục mới nhất xuống cuối.
- KEV chỉ thêm khi đã thấy khai thác. Không có trong KEV không có nghĩa là an toàn.
- "Không chạm tới" phải kèm cách kiểm: tìm chỗ gọi, biểu đồ gọi, hoặc thử. "Chỉ ở chế độ gỡ lỗi", "không ai dùng API đó" là lời đoán tới khi có số.
- Quét image **đang chạy**, không chỉ repo: vá trong mã mà chưa dựng lại image thì chưa vá.
- Mục nằm ngoài tệp khóa cũng tính: mã chép tay, thư viện đóng gói sẵn, gói của image nền.

Vá từng nhóm nhỏ, đọc changelog, chạy test. Không chạy `npm audit fix --force`: nó vượt khoảng phiên bản đã khai. Chỉ vá được bằng bản chính mới thì xét ghi đè phiên bản gói con trước.

## Thêm gói mới

- Máy quét chỉ biết lỗ hổng **đã công bố**. Gói vừa bị chiếm không có CVE nào. Đặt thời gian chờ cho bản mới (trailofbits gợi ý 7 ngày), trừ bản vá bảo mật.
- So tên từng ký tự với tên trong tài liệu chính thức; AI hay bịa tên gói nghe hợp lý.
- Cài theo tệp khóa và chế độ khóa cứng (`npm ci`, `pip install --require-hashes`, tương đương). Chặn kịch bản cài, chỉ mở cho gói đã đọc: `npm ci --ignore-scripts`.
- Số người giữ quyền phát hành lấy từ kho gói, không lấy từ số người đóng góp trên GitHub: hai nhóm khác nhau. Không đo được thì ghi "không đo được", đừng coi là sạch hay là xấu.

## GitHub Actions

Kẻ gây hại ở đây là người **không** có quyền ghi: mở PR từ fork, tạo issue, viết bình luận, đặt tên nhánh.

| Dấu hiệu | Vì sao hở | Sửa |
|---|---|---|
| `pull_request_target`, `workflow_run` và lấy mã của PR | Mã lạ chạy với bí mật của repo gốc. `npm install`, `make`, action cục bộ `./.github/actions/*` đều là chạy mã lạ | Dựng ở `pull_request` không bí mật; việc cần quyền làm ở workflow khác, chỉ dùng mã nhánh chính |
| `${{ github.event.*.title/body }}`, `github.head_ref` trong `run:` | Thay chuỗi trước khi shell đọc | Đưa qua `env:`, trong shell dùng `"$TEN"` |
| `issue_comment` chạy lệnh theo chữ trong bình luận | Ai cũng bình luận được | Hỏi quyền thật (lệnh dưới bảng), phải là `admin` hoặc `write`; so tham số với danh sách |
| Artifact hoặc cache từ job PR, job có quyền lấy ra **chạy** | Tách hai workflow mà vẫn thực thi đồ của PR thì chưa tách gì | Coi artifact là dữ liệu; job phát hành tự dựng lại, không dùng chung cache |
| Runner tự quản nhận PR từ fork | Máy còn lại sau job, job sau thừa hưởng | Runner dùng một lần, hoặc không nhận fork |
| OIDC đám mây với `repo:to-chuc/repo:*` | Mọi nhánh, mọi PR lấy được vai trò | So bằng nhau với đúng `sub` của repo kèm `environment:production` (hai dạng, xem dưới bảng) |
| Thiếu `permissions:` | Theo mặc định của repo, có thể là ghi | `permissions: contents: read` ở đầu tệp, nới từng job |
| Ghi giá trị ngoài vào `$GITHUB_ENV`, `$GITHUB_OUTPUT` | Xuống dòng là đặt thêm được biến khác | Kiểm một dòng, hoặc dùng dấu phân cách ngẫu nhiên |

**Quyền của người bình luận:** `gh api "repos/$REPO/collaborators/$NGUOI/permission" --jq .permission`. `author_association` chỉ lọc được người ngoài: MEMBER là thành viên tổ chức, COLLABORATOR là người được mời, cả hai có thể chỉ có quyền đọc.

**`sub` của OIDC có hai dạng.** Repo tạo trước 15/07/2026: `repo:TO-CHUC/REPO:environment:production`. Repo tạo, đổi tên hoặc chuyển chủ sau ngày đó, hay tự bật: `repo:TO-CHUC@ID/REPO@ID:environment:production`. Lấy hai mã số bằng `gh api repos/TO-CHUC/REPO --jq '.owner.id, .id'`. Vẫn bị từ chối thì xem `sub` thật trong token: chỉ in riêng trường đó, vì cả token in ra log là dùng được ngay. Sửa cho khớp, đừng nới thành `*`. GitHub Enterprise Server chỉ có dạng đầu.

**GitHub đã đổi mặc định trong năm 2026.** Từ 20/07, `actions/checkout` (v7 và các nhãn chính được vá, trừ v1) từ chối mã PR từ fork trong `pull_request_target` và `workflow_run`. Từ 02/12, repo công khai chặn luôn `pull_request_target` nếu không có chính sách sự kiện cho phép. Workflow bỗng hỏng vì hai việc này thì tách như dòng đầu bảng, **không** thêm `allow-unsafe-pr-checkout: true` hay mở chính sách cho xong. Riêng workflow không lấy mã PR (như chỉ gắn nhãn) thì mở chính sách cho **đúng tệp đó**, có người giữ repo duyệt. Khi rà vẫn phải tìm bốn chỗ `actions/checkout` không chặn: chính cờ đó, `git fetch` hoặc `gh pr checkout` trong `run:`, `issue_comment` kéo mã PR, và checkout ghim SHA hay bản lẻ cũ (kiểu `@v4.2.2`, chỉ nhãn chính `@v4` tự nhận bản vá).

**Đừng báo là lỗi:** số PR, `github.repository`, biểu thức trong `if:` hay `with:` của action thường, `workflow_dispatch` (cần quyền ghi mới gọi được), `pull_request_target` chỉ gắn nhãn không checkout. Báo nhầm nhiều thì người ta tắt luôn việc rà.

Ghim action: bên thứ ba ở job có bí mật hoặc quyền ghi thì **bắt buộc** SHA đủ 40 ký tự kèm chú thích phiên bản; nhãn sửa được, và đã từng bị sửa để lấy bí mật (`tj-actions/changed-files`, CVE-2025-30066). Action của chính GitHub thì các nguồn khác nhau: getsentry coi nhãn là chấp nhận được, tài liệu GitHub khuyên ghim mọi thứ. Chọn: ghim hết nếu có bot cập nhật SHA; không có bot thì ghim bên thứ ba trước. Action đã ghim mà bên trong `curl … | bash` thì vẫn chưa ghim gì.

GitHub chỉ che đúng nguyên giá trị bí mật trong log. Bản base64, bản cắt đôi không được che.

## Phát hành

- Test, ký, đẩy phải nói về **cùng một mã băm**, không cùng một nhãn. Bước sau phân giải lại theo nhãn là có thể ra tệp khác.
- Nơi triển khai kiểm: chữ ký đúng, **và** ký bởi đúng workflow, đúng nhánh, đúng repo. Chỉ kiểm "có chữ ký hợp lệ" thì ai ký cũng qua.
- Bí mật lúc dựng image đi qua `--mount=type=secret`; `ARG` hay chép vào rồi xóa ở lớp sau vẫn còn trong image.
- So gói phát hành với mã của nhãn: tệp lạ, source map, `.env`.

## Mở một repo đang riêng tư

Repo **từng** chứa khóa hoặc dữ liệu khách: đừng bật công khai, kể cả khóa đã thu hồi. Tạo repo mới từ cây hiện tại, giữ repo cũ riêng tư. Viết lại lịch sử không chạm tới fork, bản clone, bộ nhớ đệm, tệp CI. Công khai repo là công khai luôn log Actions, artifact, issue, PR, wiki: rà cả những thứ đó.
