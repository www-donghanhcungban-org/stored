# Đọc tệp lạ mà không chạy nó

Chỉ để trả lời "tệp này làm gì, có nên tin không, dấu hiệu nhận biết là gì" cho tệp của mình, của công ty mình, hoặc có phép bằng văn bản. Trang này không dạy bẻ khóa, vượt bảo vệ hay dựng lại sản phẩm của người khác.

## Mục lục

- [Trước khi chạm vào tệp](#trước-khi-chạm-vào-tệp)
- [Phân loại nhanh](#phân-loại-nhanh)
- [Đọc sâu hơn](#đọc-sâu-hơn)
- [APK](#apk)
- [Viết luật YARA](#viết-luật-yara)
- [Dùng agent để đọc](#dùng-agent-để-đọc)
- [Báo cáo](#báo-cáo)

## Trước khi chạm vào tệp

1. Viết ra: ai cho phép, câu hỏi cần trả lời, tệp lấy từ đâu, lúc nào. Người dùng gửi tệp không tự nó là phép phân tích phần mềm của bên khác.
2. Nếu ai đó **đã mở tệp** trên máy công ty: ngắt máy khỏi mạng, đừng tắt nguồn, chuyển sang quy trình sự cố. Phân tích tệp làm sau.
3. Để trong thư mục riêng, bỏ quyền chạy, đổi đuôi thành `.mau`. Không bấm đúp, không để trình xem trước hay bộ lập chỉ mục mở nó. Tệp nén: xem danh sách, chưa giải nén.
4. Tra **mã băm** trước khi nghĩ tới việc tải tệp lên. Tải lên VirusTotal là chia sẻ tệp với người khác; tài liệu nội bộ và mẫu nhắm riêng vào công ty thì không tải.

## Phân loại nhanh

```bash
python3 -I scripts/xem_tep_la.py duong-dan/mau.bin
```

Script chỉ đọc byte: mã băm, loại tệp theo byte đầu, độ hỗn loạn theo khối, chuỗi ASCII và UTF-16, khóa tự chạy trong PDF (`/JavaScript`, `/Launch`, `/EmbeddedFile`), danh sách trong tệp zip kể cả zip nối sau tệp khác. Không giải nén, không chạy, in chuỗi ở dạng đã thoát ký tự để terminal không bị điều khiển.

| Thấy | Nghĩa có thể | Đừng kết luận |
|---|---|---|
| Đuôi `.pdf` mà byte đầu là `MZ` | Cố ý ngụy trang | |
| Nhiều khối trên 7,2 bit/byte (đề xuất) | Đã nén, mã hóa hoặc đóng gói | Bộ cài hợp lệ và ảnh cũng vậy |
| Rất ít chuỗi đọc được, bảng hàm nhập gần trống | Đóng gói hoặc tự nạp hàm lúc chạy | "Không có gì đáng ngờ" |
| Có chữ ký số | Có người ký | An toàn. Kiểm chữ ký còn hợp lệ, đúng tên nhà phát hành |
| PDF có `/Launch`, `/JavaScript` hoặc tệp nhúng | Có thể tự chạy khi mở. `/OpenAction` một mình thường chỉ để chọn trang mở đầu | |
| PDF không có các khóa đó | Chúng có thể nằm trong phần đã nén | "PDF sạch" |
| Tệp Office không có `vbaProject.bin` | Vẫn có thể kéo mẫu từ xa về khi mở (tệp `.rels` có `TargetMode="External"`); script không giải nén nên không thấy | "Tài liệu sạch" |
| Zip báo có tệp nén bên trong | Script không nhìn vào lớp trong | "Zip không có tệp chạy" |
| Không thấy URL ở chuỗi ASCII | Có thể nằm ở UTF-16 hoặc bị mã hóa | "Không gọi mạng" |

## Đọc sâu hơn

Làm trong máy ảo riêng, không mạng, không thư mục chia sẻ, không khóa thật, có bản chụp để quay lại.

1. **Tĩnh trước:** hàm nhập và hàm xuất (DLL phải xem cả hai), tài nguyên nhúng, chuỗi. Dùng Ghidra, `rabin2 -i`, `rabin2 -E`. Tệp .NET đọc bằng trình dịch ngược .NET vì bảng nhập của nó không nói gì.
2. Từ một chuỗi hoặc một lời gọi hệ thống đáng chú ý, lần ngược tới hàm dùng nó. Không đọc tuần tự từ đầu.
3. Nhóm hàm có nghĩa hơn từng hàm. Một mình `WriteFile` không nói gì; mở tiến trình khác, ghi vào bộ nhớ của nó rồi tạo luồng ở đó thì có.
4. Khoảng 15 phút không tiến thêm (mốc của zhaoxuya520/reverse-skill) thì đổi hướng: tĩnh sang quan sát lúc chạy, hoặc ngược lại.
5. **Quan sát lúc chạy** chỉ khi có môi trường cách ly đúng nghĩa và người có trách nhiệm đồng ý. Ghi tiến trình con, tệp, khóa khởi động cùng máy, tên miền được hỏi.
6. Không có hành vi gì: ghi "không quan sát thấy trong điều kiện …", kèm phiên bản hệ điều hành, thời gian, có mạng hay không.

## APK

App của mình hoặc có phép, lấy **đúng bản người dùng đang cài**.

1. `AndroidManifest.xml`: quyền xin so với chức năng; thành phần `exported="true"`; cờ `debuggable`, `allowBackup`, cho phép HTTP thường.
2. `jadx -d ra/ app.apk`, rồi tìm URL, khóa, tên miền thử nghiệm còn sót, cách lưu mã phiên.
3. Khóa tìm được trong app của mình coi như đã công khai: làm rối mã không giấu được. Chuyển việc cần khóa về máy chủ.
4. Mã jadx dịch ra có thể sai nhánh hoặc thiếu hàm. Kết luận quan trọng phải đối chiếu bằng smali hoặc lưu lượng trên máy thử.
5. Tổ hợp đáng lo: đọc SMS, phủ lên màn hình, dịch vụ trợ năng, cài thêm gói. Từng quyền riêng lẻ vẫn có thể hợp lý.

## Viết luật YARA

Để tìm lại đúng mẫu này ở máy khác, không phải để nhận ra "mã độc nói chung".

- Chọn chuỗi riêng của mẫu (tên mutex, đường dẫn máy chủ, thông báo lỗi lạ). Tên hàm hệ thống và `cmd.exe` có ở khắp nơi.
- Điều kiện xếp từ rẻ đến đắt: cỡ tệp, byte đầu, chuỗi, rồi module.
- `uint32()` đọc ngược thứ tự byte. Tệp zip bắt đầu `50 4B 03 04` phải viết `uint32(0) == 0x04034B50`; viết xuôi thì luật vẫn biên dịch và không bao giờ khớp. Thử với một tệp chắc chắn đúng loại.
- Chạy trên kho tệp sạch của công ty trước khi phát cho mọi máy. Có báo nhầm thì đòi thêm chuỗi, đừng thêm ngoại lệ.

## Dùng agent để đọc

- Chuỗi, tên hàm, chú thích trong tệp là đầu vào của kẻ lạ. Agent đọc chúng không được có quyền ghi, mạng, hay khóa.
- Agent đề giả thuyết, công cụ xác nhận. Kết luận nào không có địa chỉ hàm hoặc vị trí byte thì bỏ.
- Tên hàm do AI đặt lại phải đánh dấu là tên đoán, để người sau không tin như ký hiệu gốc.
- Không gửi tệp hay mã dịch ra lên dịch vụ ngoài khi chưa được phép.

## Báo cáo

Câu trả lời cho câu hỏi ở đầu; mã băm SHA-256; quan sát được gì (kèm vị trí); suy ra gì (kèm độ chắc); chưa biết gì; dấu hiệu để tìm ở máy khác; việc nên làm tiếp. Địa chỉ mạng viết dạng `hxxp://vi-du[.]com` để không ai bấm nhầm.
