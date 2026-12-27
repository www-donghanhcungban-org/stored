# Tệp luật và viết skill

## Tệp luật (`AGENTS.md`, `CLAUDE.md`)

Mỗi dòng ở đây được đọc lại ở mọi phiên. Nhắm dưới 60 dòng; 200 dòng là trần, quá thì tách tệp con hoặc chuyển thành skill.

Phép thử cho từng dòng: **agent mở repo ra có tự thấy điều này không?** Thấy được thì xóa.

| Giữ | Bỏ |
|---|---|
| Lệnh chạy **một** tệp: `pnpm vitest run src/a.test.ts` | Lệnh đã có nguyên trong `package.json` và không có gì lạ |
| Bẫy đã làm hỏng việc thật: "test tích hợp cần `docker compose up db` trước" | Sơ đồ thư mục, mô tả framework |
| Ranh giới: tệp không sửa tay, việc phải hỏi | Luật mà linter đã bắt |
| Quy ước trái với thói quen chung của ngôn ngữ | "Viết mã sạch, có test, xử lý lỗi" |

Thêm luật theo thứ tự này, dừng ở nấc đầu tiên dùng được:

1. Sửa ngay chỗ gây lỗi: thông báo lỗi rõ hơn, tên lệnh đúng hơn, tham số mặc định an toàn.
2. Luật máy: linter, hook, kiểm ở CI.
3. Tệp chuẩn dành cho người review (`CODING_STANDARDS.md`), chỉ mở lúc review.
4. Một dòng trong tệp luật, kèm lệnh thay thế: "dùng X" thay vì "đừng dùng Y".

Nhiều công cụ cùng đọc một repo: để nội dung ở `AGENTS.md`, `CLAUDE.md` chỉ trỏ sang (`@AGENTS.md` hoặc liên kết tượng trưng). Thư mục con chỉ có tệp riêng khi luật ở đó **khác** gốc.

Kiểm: mở phiên mới, giao một việc nhỏ có chạm tới từng bẫy đã ghi. Agent vẫn vấp thì dòng đó viết sai chỗ hoặc sai cách; viết lại hoặc chuyển thành luật máy, đừng in đậm thêm.

## Khi nào đáng viết skill

Chạy việc đó **khi chưa có skill** trước, 2–3 đề thật. Agent làm đúng sẵn thì dừng, không viết. Sai thì chép lại đúng chỗ sai: đó là nội dung skill.

## Mô tả quyết định skill có được mở hay không

- Nói **làm gì** và **khi nào dùng**, kèm lời người dùng hay nói và triệu chứng.
- Đừng tóm quy trình vào mô tả. Agent sẽ làm theo bản tóm đó và không mở thân bài: một skill ghi "review giữa các việc" ở mô tả đã khiến agent review một lần, trong khi thân bài đòi hai (superpowers).
- Skill thường bị bỏ sót hơn là bị gọi thừa, nên nêu hẳn tình huống dùng.
- Skill chỉ người dùng gọi bằng tay: đặt `disable-model-invocation: true` để mô tả không chiếm ngữ cảnh.

## Chọn hình thức theo kiểu sai

| Agent sai kiểu gì | Viết thế nào |
|---|---|
| Biết luật nhưng bỏ qua khi vội | Cấm rõ, kèm bảng "lý do hay viện ra → vì sao không được" |
| Làm ra sai hình dạng | Đưa mẫu đúng. Lời cấm ở đây thường phản tác dụng |
| Quên một phần | Ô bắt buộc trong mẫu để điền |
| Làm đúng lúc này, sai lúc khác | Điều kiện nhìn thấy được: "nếu diff chạm `migrations/`" |

Mỗi bước kết bằng điều kiện xong kiểm được và **quét hết**: "mọi tệp trong danh sách đã có một dòng", không phải "đã xem kỹ". Bỏ câu ngoại lệ mềm kiểu "trừ khi thật cần": agent sẽ dùng nó.

## Đóng gói

- `SKILL.md` ngắn, chi tiết ở `references/`, chỉ rõ **lúc nào** mở tệp nào.
- Nhiều lần chạy thử mà agent đều tự viết cùng một script thì đưa script đó vào skill.
- Gọi script qua trình thông dịch (`python3 scripts/x.py`), vì đóng gói hay làm mất quyền thực thi.
- Sau khi nén ngữ cảnh, công cụ có thể chỉ nạp lại phần đầu của skill. Đặt luật quan trọng lên đầu.

## Thử skill

1. 3 đề kiểu người dùng thật gõ, có đề dễ sai. Mỗi đề vài điều kiện đúng/sai.
2. Chạy cùng lúc hai nhánh: có skill và không có (sửa skill cũ thì so với **bản cũ**). Mỗi nhánh nên chạy ít nhất 5 lần khi đang chỉnh câu chữ.
3. Đọc bản ghi, không chỉ đọc điểm. Điều kiện mà nhánh không có skill cũng luôn đạt thì không đo được gì: bỏ hoặc thay.
4. Kết quả dao động nhiều giữa các lần chạy là lỗi của câu chữ, dù trung bình cao.
5. Thử gọi nhầm: 5 câu nên mở skill, 5 câu gần giống nhưng không nên.
