# Nhiều agent song song

## Có đáng không

Mặc định một agent. Chạy song song khi đủ cả ba: các phần **độc lập** (không ai cần kết quả của ai), không đụng tệp nhau, và có người hoặc cổng máy nhận kịp đầu ra. So với phương án một agent làm tuần tự trong ngữ cảnh sạch, cùng tổng tiền; nhiều khi phương án đó thắng.

Không chia khi thay đổi ở phần này làm đổi giả định của phần kia. Khi đó một agent giữ toàn bộ phần sửa, agent phụ chỉ đọc và tra cứu.

Chia bằng cách đi **ngược từ phép kiểm cuối**: để kiểm được cần gì, cái đó cần gì. Phần dùng chung (kiểu dữ liệu, fixture, API) làm xong và đóng băng trước khi tách.

## Worktree

Mỗi agent ghi mã một worktree. Dặn "đừng đụng tệp của nhau" không phải là cách ly.

```bash
git rev-parse --path-format=absolute --git-dir --git-common-dir   # khác nhau: đã ở trong worktree, đừng tạo lồng
git check-ignore -q .worktrees/ && echo ok    # giữ dấu / cuối: thư mục chưa có vẫn kiểm đúng
git worktree add .worktrees/t2 -b viec/t2 <sha đã chốt>
git -C .worktrees/t2 rev-parse HEAD           # đúng sha đó
```

- Trong submodule, hai đường dẫn đầu cũng khác nhau; kiểm bằng `git rev-parse --show-superproject-working-tree`.
- Công cụ có sẵn chức năng worktree thì dùng, nhưng vài công cụ rẽ từ nhánh mặc định trên remote: commit chưa đẩy sẽ **không có** ở đó. Luôn so sha.
- Chạy test nền trong worktree mới trước khi giao việc.
- Cổng mạng, CSDL thử, thư mục tạm cũng phải tách, không chỉ mã.
- Dọn: `git status --porcelain -uall` trước. Còn tệp chưa commit thì giữ worktree và hỏi, vì những tệp đó không nằm ở đâu khác.

## Đề giao cho agent phụ

Agent phụ không thấy hội thoại. Đề phải tự đủ:

```text
Mục tiêu và lý do (1–2 câu)
Đọc: <đường dẫn>          Được sửa: <đường dẫn>          Cấm: <ngoài phạm vi, git push…>
Gốc: <sha>                 Lần thử: 1
Xong khi: <lệnh> cho <kết quả>
Trả về: tệp đã đổi, commit, lệnh đã chạy và đầu ra, điều chưa chắc
```

- Đưa hiện vật bằng **đường dẫn tệp**, không dán lại lịch sử. superpowers gặp đề dài 42.000 ký tự mà 99% là lịch sử.
- Ghi rõ model. Model rẻ nhất hay mất gấp 2–3 lượt với việc phải hiểu văn xuôi (superpowers), nên chỉ giao việc máy móc.
- Việc nhỏ giống hệt nhau thì gộp cho một agent, đừng mỗi tệp một agent.
- Agent phụ không đẻ thêm agent phụ. Một người điều phối, người đó không viết mã.
- Phát tất cả trong **một** lượt thì mới thật sự song song.

## Nhận kết quả

1. Kết quả không kèm commit hoặc lệnh kiểm thì chưa nhận.
2. Tự chạy lại lệnh kiểm. Đọc diff, không chỉ đọc lời tóm.
3. Người điều phối gộp lần lượt, chạy **bộ kiểm đầy đủ sau mỗi lần gộp**. Từng phần xanh không có nghĩa ghép lại xanh.
4. Agent im lặng, hết giờ, trả rỗng: ghi là **thiếu**, không tính là đạt. Đếm đủ số đã giao và số đã nhận.
5. Hai kết quả trái nhau: đi kiểm sự thật, không bỏ phiếu.

## Vòng sửa

| Lần | Làm |
|---|---|
| 1–3 | Trả lại đúng agent đó, kèm đầu ra lỗi nguyên văn |
| 4–5 | Agent mới, model mạnh hơn, đề viết lại |
| Sau đó | Tách nhỏ, để lại, hoặc đưa người |

Không chạy lại cùng model với cùng đề. Góp ý nhỏ gom vào danh sách cuối, không đưa vào vòng sửa. Sau lượt review cuối, **một** agent sửa hết các phát hiện, đừng mỗi phát hiện một agent.

## Chờ và gộp

- Chờ CI: `gh pr checks <n> --watch --fail-fast`. `gh run list` chỉ thấy GitHub Actions, sót kiểm của bên khác. Sau mỗi lần đẩy, danh sách kiểm đổi: đọc lại.
- Chờ bằng sự kiện hoặc tác vụ nền có hạn; hạn mỗi lần chờ 5–10 phút rồi xem lại tình hình.
- Gộp đúng bản đã kiểm: `gh pr merge <n> --squash --match-head-commit <sha>`. Gộp là quyết định của người trừ khi đã được ủy quyền rõ.
- Số agent = số người đọc kịp, không phải số máy chịu nổi. Đề xuất: bắt đầu 2–3.
