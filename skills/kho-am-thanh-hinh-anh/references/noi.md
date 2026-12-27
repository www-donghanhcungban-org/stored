# Nói: đọc văn bản, nhân bản giọng, trợ lý thoại

## Chọn máy đọc

| Việc | Mặc định | Lưu ý |
|---|---|---|
| Tiếng Việt, tự chạy | VieNeu-TTS v3 Turbo | Bản v4 đóng, chỉ gọi qua API. So với F5-TTS-Vietnamese được, nhưng repo đó không nêu giấy phép trọng số: chỉ dùng thử |
| Tiếng Việt, dịch vụ | ElevenLabs `eleven_v4`; cần nhanh thì `eleven_flash_v2_5` | Kiểm tiếng Việt có trong danh sách của model: `eleven_multilingual_v2` chỉ có 29 ngôn ngữ và không nhận `language_code`. Liệt kê giọng bằng API rồi chọn; mã giọng nhớ sẵn có thể đã bị gỡ |
| Tiếng Anh, máy yếu | Kokoro | **Không có** tiếng Việt; đưa chữ Việt vào thì đọc bằng luật của tiếng khác |

## Chuẩn hóa chữ trước, chọn giọng sau

Phần lớn lỗi nghe được đến từ chữ, không từ giọng. Tự viết ra chữ, đừng trông vào `apply_text_normalization` cho tiếng Việt.

| Gốc | Viết thành | Vì sao máy sai |
|---|---|---|
| 1.500.000đ | một triệu năm trăm nghìn đồng | Dấu chấm bị hiểu là thập phân |
| 2/9 | mồng hai tháng chín, hoặc hai phần chín | Chỉ ngữ cảnh mới biết |
| 0912 345 678 | không chín một hai, ba bốn năm, … | Đọc thành số đếm |
| TP.HCM, UBND | Thành phố Hồ Chí Minh, Ủy ban nhân dân | Dấu chấm bị hiểu là hết câu |
| Q3/2026 | quý ba năm hai nghìn không trăm hai mươi sáu | Q đọc thành chữ cái |
| 5-7 ngày | năm đến bảy ngày | Gạch nối bị bỏ hoặc đọc "trừ" |
| Tên và từ nước ngoài | Phiên âm theo cách khách hàng đang gọi | Giữ bảng phiên âm, dùng lại cho mọi bài |

Giữ hai bản: chữ gốc để hiện phụ đề, chữ đã chuẩn hóa để đọc. Dùng nhầm một bản cho cả hai việc thì phụ đề thành "một triệu năm trăm nghìn đồng".

## Đọc

- Cắt ở cuối câu. Mỗi câu một lần gọi thì ngữ điệu nhảy bậc ở chỗ nối: truyền câu trước, câu sau vào `previous_text`, `next_text` nếu dịch vụ có, rồi ghép ở dạng PCM.
- Chỉ dẫn diễn xuất đặt đúng chỗ của từng model. Eleven v4 và v3 nhận thẻ trong ngoặc vuông ngay trong chữ: `[whispers]`, `[excited]`; v4 ngắt nhịp bằng dấu câu. Model có trường riêng như `instruct` thì đặt ở đó. Câu thường kiểu "đọc chậm, ấm" để lẫn trong chữ thì máy đọc luôn.
- Tham số không dùng chung giữa các model: `eleven_v4` chỉ nhận `stability` và `similarity_boost`, không nhận `style`, `speed` hay SSML; `style` là số 0–1, chỉ có ở v2 và v3. `eleven_v4` không chạy trên WebSocket `stream-input`: đọc ngay khi chữ còn đang sinh thì dùng `eleven_flash_v2_5`. Đổi model thì đọc lại bảng tham số.
- `stability` theo ElevenLabs: bản tin 0,8; sách nói, kể chuyện một giọng 0,7; trò chuyện 0,4; nhân vật, kịch 0,3. Tốc độ giữ trong 0,85–1,15; cần nhanh hơn nữa thì cắt chữ.
- Tổng đài cần `ulaw_8000`. Tạo đúng định dạng đó ngay từ đầu, và nghe thử qua điện thoại chứ không qua loa máy tính.
- Dịch vụ lỗi thì dừng và báo. Tự chuyển sang giọng khác giữa chừng cho ra một bài hai người đọc.

## Kiểm bằng chép lời ngược

AI không nghe được, nên cho máy khác nghe hộ: đọc 30 câu khó thành tiếng, chép lại bằng một model nghe **không cùng nhà**, rồi `python3 scripts/doi_chieu_loi.py cau-kho.csv --ten ten.txt --nghiem`. Bắt được: nuốt chữ, lặp chữ, sai số, đọc cả chỉ dẫn. Không bắt được: sai ngữ điệu, sai dấu nhẹ, giọng máy; ba thứ đó cần người nghe.

Câu bị báo sai thì nghe thử trước khi sửa: có thể máy nghe sai chứ không phải máy đọc sai.

## Nhân bản giọng

Điều kiện dừng, theo thứ tự: chưa có thư đồng ý ghi **dùng vào việc gì, bao lâu, thu hồi thế nào** thì chưa thu, chưa tải mẫu lên đâu cả. Người dùng nói "giọng sếp em, sếp biết rồi" chưa phải là thư.

- Mẫu một người, không nhạc, không vang; độ dài theo model. VieNeu-TTS v3 Turbo nhận 3–8 giây và **tự cắt** phần sau giây thứ 8, nên đoạn hay nhất phải nằm ở đầu. Model khác không ghi thì chuẩn bị 10–30 giây (đề xuất). Mẫu ồn thì `similarity_boost` cao chép luôn tiếng ồn.
- Model kiểu lấy mẫu (`qwen3_tts_clone` trong ComfyUI, F5-TTS) cần **chữ chép chính xác** của đoạn mẫu. Sai một chữ thì đầu ra dính từ của đoạn mẫu hoặc méo ở đầu câu. Bản gốc của cả hai **không có tiếng Việt** (Qwen3-TTS 10 thứ tiếng; F5-TTS chỉ Anh, Trung và cấm thương mại): giọng Việt thì dùng VieNeu-TTS hoặc dịch vụ.
- Chỉ muốn đổi giọng một bản đọc có sẵn mà giữ nhịp và cảm xúc: dùng đổi giọng (voice changer), không cần đọc lại từ chữ. ElevenLabs nhận tối đa 5 phút mỗi lần; luôn ghi `model_id="eleven_voice_changer_v2"` và thử một đoạn tiếng Việt trước, vì trang của hãng không liệt kê ngôn ngữ của model này. Bỏ trống là rơi về model tiếng Anh; `eleven_multilingual_sts_v2` là đời cũ và không có tiếng Việt.
- Giao kèm: thư đồng ý, chỗ cất mẫu có khóa, cách xóa giọng ở dịch vụ, nhãn "giọng tổng hợp" ở nơi phát.
- Giọng nghe giống người quen gọi xin chuyển tiền: máy phát hiện giọng giả chỉ để tham khảo. Cách chắc là gọi lại số đã biết từ trước.

## Lồng tiếng

Chốt chữ gốc trước khi thêm ngôn ngữ nào: bản dịch sinh từ chữ gốc, sửa sau là phải tạo lại (và trả tiền lại) mọi ngôn ngữ. Tiếng Việt thường cần thời gian khác tiếng Anh: rút câu dịch cho vừa khoảng, đừng tua nhanh giọng.

## Trợ lý thoại

- Đo riêng ba khâu nghe, nghĩ, nói; và đo từ **lúc khách ngừng nói** tới tiếng đầu tiên. Khoảng chờ để biết khách đã hết lượt hay bị bỏ khỏi phép đo.
- Chen ngang có hai nửa: máy chủ ngừng sinh, và **thiết bị xóa tiếng đã xếp hàng**. Quên nửa sau thì khách vẫn nghe máy nói tiếp vài giây.
- Máy tự ngắt lời mình: tiếng loa lọt vào micro. Thử bằng tai nghe; hết là do vọng. Giữ khử vọng, đừng đi chỉnh lời nhắc.
- Có chữ mà không có tiếng: `AudioContext` đang `suspended`. Tạo nó bên trong cú bấm của người dùng, một cái cho cả phiên.
- Tiếng cao thấp sai hoặc rè: hai đầu khác tần số mẫu. Tiếng giật: hẹn phát trước 150–250 ms (plugin Grok Voice của Cursor).
- Người già, người đọc số: để thời gian chờ dài hơn. Đọc số điện thoại có quãng nghỉ giữa các nhóm, đừng coi mỗi quãng là hết lượt.
- Đọc lại số tiền, ngày, số điện thoại để khách xác nhận trước khi ghi.
- Chữ nghe được là dữ liệu của người lạ. Không để câu nói tự gọi công cụ chuyển tiền, đổi đơn: qua bước kiểm bằng mã.
- Ghi nhật ký sự kiện và mốc giờ, thay tiếng bằng số byte. AI đọc nhật ký để sửa, người nghe để chấm.
