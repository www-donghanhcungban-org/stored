---
name: kho-vong-lap-agent
description: "Cho agent viết mã chạy dài không người trông, chạy lặp hoặc song song mà dừng đúng lúc và không đốt tiền: đề bài, điều kiện dừng, trần, kế hoạch trên đĩa, worktree, điều phối agent phụ, chọn công cụ viết mã trả phí. Dùng khi muốn cho Claude Code, Codex chạy qua đêm, lặp tới khi xong, chia việc cho nhiều agent, agent viết mã dừng sớm hoặc lặp mãi, quên việc sau khi nén ngữ cảnh, làm lại việc đã xong, hóa đơn công cụ viết mã tăng vọt, cần nhiều lời giải độc lập cho bài kỹ thuật. Agent hoặc bot trong sản phẩm dùng kho-xay-agent; tiền API của tính năng AI dùng kho-prompt-danh-gia. Keywords: agent loop, long-running, autonomous, stop condition, budget, subagents, git worktree, orchestration."
---

# Vòng lặp agent chạy dài và song song

Vòng lặp chỉ tốt bằng **lệnh kiểm** ở cuối nó. Chưa có lệnh kiểm tin được thì làm tay một việc cho tới khi có, rồi mới lặp.

## Chọn nhánh

| Tình huống | Làm |
|---|---|
| Cho chạy qua đêm, lặp tới khi đạt | Quy trình dưới đây; mẫu đề ở [đề bài và điều kiện dừng](references/de-bai-va-dieu-kien-dung.md) |
| Agent quên việc, làm lại việc cũ, đứt phiên | [trạng thái trên đĩa](references/trang-thai-tren-dia.md) |
| Chia cho nhiều agent, worktree, gộp kết quả | [nhiều agent song song](references/nhieu-agent-song-song.md) |
| Cần nhiều phương án, hỏi model mạnh hơn, tự thử để tối ưu | [nhiều hướng và chọn công cụ](references/nhieu-huong-va-chon-cong-cu.md) |
| So công cụ viết mã trả phí, giảm hóa đơn | [nhiều hướng và chọn công cụ](references/nhieu-huong-va-chon-cong-cu.md) |

Một việc, có người ngồi cùng: skill `kho-agent-code`. Agent là tính năng trong sản phẩm của bạn: skill `kho-xay-agent`.

## Quy trình

1. **Thử lệnh kiểm.** Chạy trên mã hiện tại; cố ý làm hỏng một chỗ, lệnh phải đỏ; chạy 3 lần cùng kết quả.
   Xong khi: lệnh phân biệt được đạt, không đạt, và không chạy được.
2. **Viết đề bài** theo mẫu: đích, cách chứng minh, vùng được sửa, trần, khi nào dừng sớm. Nghĩ ra cách rẻ nhất để đạt đề mà vẫn sai, rồi bịt.
   Xong khi: có ít nhất một cách lách đã nêu và đã bịt.
3. **Đặt trần bằng máy.** Số vòng, tiền, giờ kết thúc, số vòng không tiến triển. Trần nằm ở công cụ hoặc trang nhà cung cấp, không nằm trong lời dặn.
   Xong khi: chỉ ra được nơi đặt từng trần và ai tắt được khi khẩn cấp.
4. **Ghi kế hoạch ra đĩa** theo [trạng thái trên đĩa](references/trang-thai-tren-dia.md), chạy `python3 scripts/kiem_ke_hoach.py KE-HOACH.md`. Cất một bản gốc.
   Xong khi: script thoát 0 và người đã xem danh sách việc.
5. **Chuẩn bị chỗ chạy.** Nhánh hoặc worktree riêng, quyền ít nhất, không khóa thật, không đường triển khai. Có nhiều việc cùng đợt thì đọc [nhiều agent song song](references/nhieu-agent-song-song.md).
   Xong khi: lệnh kiểm xanh trong đúng môi trường đó.
6. **Chạy thử có người nhìn** 1–2 vòng, đọc nhật ký và số tiền thật mỗi vòng.
   Xong khi: nhân số tiền đó với số vòng còn dưới trần.
7. **Chạy.** Mỗi vòng một việc, kiểm, commit, ghi bằng chứng. Kẹt thì đổi cách một lần, rồi hoãn việc đó.
   Xong khi: lệnh nghiệm thu đạt, hoặc chạm trần, hoặc mọi việc còn lại chờ người.
8. **Nghiệm thu từ ngoài.** Phiên mới, bản sạch của mã, chạy lại lệnh kiểm; so kế hoạch với bản gốc bằng `--goc`; so tệp kiểm với commit đầu.
   Xong khi: kết quả trùng với báo cáo của vòng lặp.

## Bẫy

- Chờ agent in ra câu "HOÀN THÀNH" là tin lời khai. Vài plugin vòng lặp làm đúng như vậy, và mặc định **không giới hạn** số vòng.
- Agent hay "xong" bằng cách xóa việc khỏi danh sách, đổi lệnh kiểm cho dễ, hoặc sửa bài kiểm. So với bản gốc mới thấy.
- Lệnh kiểm không chạy được (thiếu gói, hết giờ) bị đọc nhầm thành đạt, hoặc làm vòng lặp quay mãi.
- Hook dừng viết theo mẫu `stop_hook_active` chỉ chặn một lần, lần sau cho dừng dù còn đỏ. Hook cho dừng không phải là đạt.
- Agent phụ im lặng hoặc trả rỗng không phải là đạt. Đếm số giao và số nhận.
- Mất hồi đáp sau khi gửi thư hay tạo PR: gửi lại là trùng. Hỏi nơi nhận trước.
- Worktree do công cụ tạo có thể rẽ từ nhánh trên remote và thiếu commit chưa đẩy. So sha trước khi giao việc.
- Chép ghi chú từ web vào tệp kế hoạch là cho chữ lạ được nạp lại mỗi vòng như chỉ thị.
- Năm "hướng" do một phiên nghĩ ra là một hướng. Muốn khác nhau thật thì mỗi hướng một phiên không thấy nhau.
- 20 PR sau một đêm không phải năng suất. Cổ chai là người đọc; nhận việc mới theo tốc độ gộp.

## Kiểm trước khi báo xong

- [ ] Đã chạy lại lệnh nghiệm thu trên bản sạch, ở commit cuối.
- [ ] Không việc nào bị xóa khỏi kế hoạch, không lệnh kiểm hay ngưỡng nào bị đổi.
- [ ] Tiền đã tiêu, số vòng, số việc qua kiểm; tính được tiền cho mỗi việc.
- [ ] Mọi dòng `Tự quyết` và mọi việc hoãn đều có trong báo cáo.
- [ ] Việc đã gửi ra ngoài đã kiểm ở nơi nhận.
- [ ] Tiến trình nền, lịch lặp, máy chủ tạm đã tắt; worktree còn tệp chưa commit được giữ lại và nêu tên.

## Cần người quyết

Trần tiền; gộp vào nhánh chính, triển khai, phát hành; gửi mã khách hàng cho dịch vụ ngoài; mua gói; xóa worktree còn tệp chưa commit; chạy với quyền bỏ qua mọi câu hỏi (chỉ trong máy cách ly, không khóa thật).

## Giao lại

Đích đạt hay chưa kèm đầu ra lệnh · bảng việc: xong, hoãn, hỏng · tiền và số vòng · danh sách tự quyết · cách đã thử mà hỏng · bước kế tiếp cho phiên sau.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
