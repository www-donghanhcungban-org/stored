---
name: kho-agent-code
description: "Dùng AI viết phần mềm trong repo thật mà không vỡ: viết AGENTS.md, CLAUDE.md, SKILL.md, chẻ việc, viết spec và kế hoạch, sửa lỗi tận gốc, review, mở PR nhỏ. Dùng khi AI viết mã sửa chỗ này hỏng chỗ kia, sửa mãi không hết lỗi, báo xong mà chưa chạy, tắt test cho CI xanh, diff quá to không review nổi, AI không theo quy ước repo, cần tách tính năng lớn, trả lời góp ý review. Chạy qua đêm hoặc nhiều agent dùng kho-vong-lap-agent; prompt của tính năng AI dùng kho-prompt-danh-gia. Keywords: coding agent, AGENTS.md, spec, implementation plan, debugging, regression test, code review, pull request, skill authoring."
---

# Viết phần mềm cùng AI trong repo thật

Mỗi việc cần một lệnh **đỏ trước, xanh sau** do máy chấm. Lời "đã xong" của agent, kể cả của chính bạn, chỉ là lời khai.

## Chọn nhánh

| Tình huống | Làm |
|---|---|
| Thêm tính năng, đổi hành vi | Quy trình dưới đây; việc từ 3 tệp trở lên đọc [chẻ việc và spec](references/chia-viec-va-spec.md) |
| Có lỗi, test đỏ, hỏng chập chờn | [sửa lỗi](references/sua-loi.md), rồi vào từ bước 5 |
| Soi diff, trả lời góp ý, CI đỏ, mở PR | [review và PR](references/review-va-pr.md) |
| AI hay làm sai quy ước; viết tệp luật hoặc skill | [tệp luật và skill](references/tep-luat-va-skill.md) |
| Repo lạ, chưa có test ở chỗ cần sửa | Bước 1, rồi viết test ghi lại hành vi **đang có** trước khi sửa |

Cho agent chạy nhiều giờ không người trông hoặc nhiều agent song song: skill `kho-vong-lap-agent`.

## Quy trình

1. **Đo nền.** Đọc tệp luật, tìm lệnh kiểm, chạy trên mã chưa sửa. Đỏ sẵn thì ghi lại những gì đỏ.
   Xong khi: có lệnh kiểm chạy được và danh sách lỗi có từ trước.
2. **Chốt việc.** Điều có trong mã thì tự tra; gom điều người phải quyết thành một lượt hỏi, mỗi câu kèm đề xuất. Ghi rõ **không làm gì**.
   Xong khi: mô tả được đầu vào, đầu ra, và lệnh sẽ chứng minh.
3. **Chẻ dọc.** Mỗi lát chạy được một mình từ đầu vào tới chỗ người dùng thấy. Lát khó đoán nhất làm trước.
   Xong khi: mỗi lát có lệnh kiểm riêng và ước dưới khoảng 300 dòng.
4. **Tìm bán kính ảnh hưởng.** Ai gọi, ai đọc cột này, trường này ra JSON nào, bản khách cũ nào còn chạy.
   Xong khi: nêu được một sự thật khiến thay đổi này an toàn, và đã kiểm nó bằng lệnh.
5. **Đỏ rồi xanh.** Viết một phép kiểm, thấy nó đỏ **vì đúng lý do**, viết mã ít nhất cho xanh, sang hành vi kế. Không có chỗ đặt test tử tế thì dùng script kiểm, đừng dựng test giả.
   Xong khi: gỡ bản sửa ra thì đỏ lại, gắn vào thì xanh, cùng một lệnh.
6. **Soi diff của mình.** Đứng trong repo cần soi, chạy `python3 <thư mục skill>/scripts/soi_diff.py --goc origin/main` tìm chỗ tắt test, nới hoặc xóa ngưỡng, xóa cổng, bịt cảnh báo, nuốt lỗi. Rồi đọc hết diff.
   Xong khi: mỗi chỗ script nêu đã được trả lại như cũ hoặc có lý do trong mô tả PR.
7. **Review bằng phiên mới.** Đưa diff, spec, khoảng commit; không đưa lý lẽ của mình. Theo [review và PR](references/review-va-pr.md).
   Xong khi: mỗi phát hiện đã sửa hoặc bị bác bằng bằng chứng.
8. **Mở PR nháp.** Đổi gì, trước và sau, chỗ nên soi, cách lùi.
   Xong khi: CI xanh đúng commit cuối và góp ý đã đọc lại sau khi CI xong.

## Bẫy

- Sửa mà chưa thấy đỏ thì không biết đã sửa đúng lỗi chưa. Lệnh đỏ vì thiếu import cũng không tính.
- Sửa hỏng 3 lần: các lần đó thường dựa chung một giả định sai. Dừng, kiểm chính giả định đó, đừng thử lần 4 cùng kiểu.
- "Lỗi này có từ trước" chỉ được nói sau khi chạy cùng lệnh trên mã gốc và thấy đỏ y vậy.
- `git diff` không hiện tệp mới chưa add; `HEAD~1` bỏ sót commit. Review nhầm phạm vi trông y như review sạch.
- Công cụ kiểm thoát khác 0, đầu ra rỗng, hoặc không quét tệp nào là **chưa kiểm**. Vài công cụ có phát hiện vẫn thoát 0; thử nó với một lỗi cố ý trước khi tin.
- Test do chính agent viết từ mã của nó thường tính giá trị mong đợi bằng đúng công thức sai đó. Giá trị mong đợi phải đến từ spec hoặc tính tay.
- Góp ý review không phải mệnh lệnh. Kiểm với mã trước, nhất là góp ý của bot và câu "nên làm cho đầy đủ".
- Thêm một dòng vào tệp luật sau mỗi lỗi làm tệp phình và không ai theo. Sửa thông báo lỗi hoặc thêm luật máy trước.
- Mô tả skill mà tóm cả quy trình thì agent làm theo bản tóm và không mở thân bài.

## Kiểm trước khi báo xong

- [ ] Đã chạy lại lệnh kiểm **sau lần sửa cuối**, dán được đầu ra.
- [ ] Mọi yêu cầu trong spec đã đối chiếu từng dòng: có, thiếu, làm khác.
- [ ] `git status --short` không còn tệp lạ, log tạm, mã thử.
- [ ] Không có test nào bị tắt, xóa hay bớt khẳng định mà không nêu lý do.
- [ ] Diff không chứa thay đổi ngoài việc được giao; việc thấy thêm đã liệt kê riêng.
- [ ] Không có bí mật trong mã, log, ảnh chụp, mô tả PR.

## Cần người quyết

Merge; thêm thư viện; hạ ngưỡng hoặc bỏ một cổng kiểm; đổi API hay dữ liệu đang có người dùng; migration không lùi được; xóa tệp chưa từng commit; mã chạm tiền, quyền, dữ liệu cá nhân.

## Giao lại

Đổi gì cho ai · lệnh kiểm và đầu ra trước, sau · phần của spec chưa làm · giả định đã tự đặt · lỗi có từ trước · cách lùi.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
