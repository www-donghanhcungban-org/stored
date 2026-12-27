# Review và PR

## Nhờ review

Người review là phiên **mới, chỉ đọc**, không phải phiên vừa viết mã. Đưa:

- Khoảng commit cụ thể `<sha gốc>..<sha đầu>`. `HEAD~1` bỏ sót khi có nhiều commit.
- Diff ở dạng tệp, spec hoặc phiếu việc, luật của repo.
- Cả tệp mới chưa add: `git ls-files --others --exclude-standard`. `git diff` thường không thấy chúng.

Không đưa: lý lẽ của người viết, kết luận của lượt trước, câu "đừng báo lỗi này". Nói trước ý mình là người review sẽ gật theo. Có bằng chứng ngược thì vẫn phải đưa.

Trước khi giao: ref có thật, diff không rỗng, đầu nhánh đúng commit của PR (`git rev-parse HEAD`).

## Hai câu hỏi tách riêng

1. **Đúng spec không?** Trích từng dòng spec: có, thiếu, làm nửa chừng, làm khác, làm thừa. Spec im lặng không có nghĩa là được phép; ghi ra.
2. **Mã có tốt không?** Đúng, an toàn, đơn giản, đúng luật repo.

Giữ hai danh sách riêng, không trộn rồi xếp hạng chung: lỗi nặng ở mục 1 hay bị vài góp ý phong cách ở mục 2 che mất.

## Thứ tự đọc

1. Test trước: nó khẳng định điều gì, có đỏ khi mã sai không.
2. **Dòng bị xóa**: bỏ bước kiểm đầu vào, bỏ kiểm quyền là rủi ro cao. `git log -S'<đoạn bị xóa>'` xem dòng đó từng sửa lỗi gì.
3. `python3 <thư mục skill>/scripts/soi_diff.py --goc origin/main`: chỗ tắt test, nới hoặc xóa ngưỡng, xóa cổng, bịt cảnh báo. Mã thoát 2 là chưa soi được, không phải sạch.
4. Chỗ `rg` không thấy: tên trường trong JSON, cột DB, cờ tính năng, hàng đợi, bản khách cũ còn đang chạy.
5. Hỏi: "thay đổi này an toàn nhờ **một** sự thật nào?" rồi đi kiểm chính sự thật đó bằng lệnh.

## Một phát hiện hợp lệ

`tệp:dòng · điều kiện xảy ra · hậu quả · bằng chứng`, bằng chứng thuộc một trong ba mức: **đã tái hiện**, **đọc mã thấy**, **suy luận**. Muốn bác một phát hiện phải có bằng chứng ít nhất cùng mức.

Viết lại lời cáo buộc cho thật chính xác trước khi sửa; nhiều báo động giả tự đổ ở bước này. Lỗi có từ trước để mục riêng. Không tìm ra gì là kết quả hợp lệ: ghi "không tìm thấy" kèm đã soi gì và **chưa** soi gì.

## Số vòng

- Sửa xong từng góp ý: chỉ soi lại phần vừa sửa.
- Trước khi merge: một lượt review mới trên toàn bộ diff cuối, bởi phiên chưa từng thấy các vòng trước.
- Tối đa 5 vòng. Quá thì đưa người quyết kèm các điểm còn cãi nhau.
- Hai vòng liền có phát hiện lớn mà không cái nào được sửa: review hình thức, dừng và xem lại cách làm.

Dùng công cụ review thứ hai: mã thoát khác 0 hoặc đầu ra rỗng nghĩa là **chưa review**, không phải sạch.

## Nhận review

1. Đọc hết. Có mục nào chưa hiểu thì hỏi **trước khi sửa bất kỳ mục nào**; các mục hay liên quan nhau.
2. Kiểm từng ý với mã thật. Người review, kể cả bot, có thể sai hoặc thiếu ngữ cảnh.
3. "Nên làm cho đầy đủ": tìm xem có ai gọi không. Không ai gọi thì đề nghị xóa.
4. Sửa: lỗi chặn trước, rồi việc nhỏ, rồi việc lớn. Kiểm sau mỗi cái.
5. Trả lời ngay trong luồng góp ý: `gh api repos/{owner}/{repo}/pulls/{pr}/comments/{id}/replies -f body='…'`. Nói đã sửa gì ở commit nào, hoặc vì sao không sửa.

## PR

- Khoảng 100 dòng là dễ review, 300 còn được, tới 1.000 thì tách (addyosmani). Không tính tệp sinh tự động.
- Mở nháp: `gh pr create --draft --title "…" --body-file mo-ta.md`.
- Mô tả ngắn, theo thứ tự: đổi gì cho ai · trước và sau (lệnh, ảnh, đầu ra) nếu hành vi đổi · chỗ nên soi kỹ · lùi bằng cách nào, nhất là khi có bước không lùi được. Bỏ danh sách tệp đã sửa và câu "đã chạy lint, test": CI nói rồi.
- Mỗi PR nâng một thư viện.

## CI đỏ

```bash
gh pr checks <n> --json name,state,bucket,link
gh run view <run-id> --log-failed
```

Nói nguyên nhân thành một câu rồi mới sửa. Lỗi hạ tầng hoặc chập chờn: chạy lại **một** lần. Cùng một lỗi còn sau 2 lần sửa: dừng, hỏi. Mục đang chờ người duyệt không phải việc để chờ. Xanh rồi đọc lại góp ý một lần nữa, vì bot thường trả lời sau CI.

Xung đột ở tệp khóa thư viện: nhận bản của nhánh đích rồi **sinh lại** bằng trình quản lý gói, đừng ghép tay.
