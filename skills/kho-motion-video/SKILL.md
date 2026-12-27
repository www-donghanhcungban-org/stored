---
name: kho-motion-video
description: "Làm và sửa chuyển động giao diện, trang cuộn kể chuyện, motion graphics, video dựng bằng mã (HTML, React, Manim), cắt dựng cảnh quay hoặc cảnh AI làm từ ảnh tĩnh, gắn phụ đề, trộn tiếng và xuất bản đăng. Dùng khi animation giật, nhảy hoặc kẹt lúc bấm nhanh, ScrollTrigger lệch chỗ, cần clip giới thiệu sản phẩm, video dọc Reels/TikTok/Shorts, cắt câu nói vấp, phụ đề lệch tiếng hoặc bị nút che, tiếng nổ lụp bụp ở chỗ cắt, màu bạc sau khi đăng. Chỉ chép lời, đọc giọng hoặc tạo ảnh thì dùng kho-am-thanh-hinh-anh. Keywords: animation, GSAP, ScrollTrigger, Remotion, HyperFrames, Manim, ffmpeg, captions, SRT, reels, video editing."
---

# Chuyển động và video

Chuyển động phải **nói điều gì đó**; không nói được thì bỏ. Người dựng biết trước chuyện gì sẽ xảy ra, người xem thì không: luôn kiểm trên khung hình thật đã xuất, không kiểm trong mã.

## Chọn nhánh

| Tình huống | Làm |
|---|---|
| Chuyển động trong app, web: nút, menu, ngăn kéo, danh sách | [giao diện](references/giao-dien.md); không cần quy trình dưới |
| Trang cuộn, ghim, thị sai | [giao diện](references/giao-dien.md), phần ScrollTrigger |
| Video từ mã: ra mắt, giải thích, số liệu, chữ động | Quy trình dưới, cùng [video bằng mã](references/video-bang-ma.md) |
| Có cảnh quay, cần cắt, ghép, chỉnh màu, tiếng | Quy trình dưới, cùng [cắt dựng](references/cat-dung.md) |
| Ảnh tĩnh thành cảnh vài giây bằng model AI | [cắt dựng](references/cat-dung.md), phần cảnh AI |
| Chỉ gắn phụ đề, đổi khung dọc, xuất, sửa màu, độ to | [phụ đề và xuất](references/phu-de-va-xuat.md) |

## Quy trình

Cho một video. Dừng để người duyệt ở bước 2: sửa trên khung tĩnh rẻ hơn sửa bản đã dựng nhiều lần.

1. **Chốt đầu bài.** Nơi đăng, tỷ lệ, độ dài là một khoảng, có lời đọc hay không, một câu người xem phải nhớ. Con số xuất hiện trên hình phải có nguồn; chưa có số thật thì ghi "minh họa" ngay trên khung.
   Xong khi: viết được câu cần nhớ bằng lời của người xem, và mọi con số có nguồn.
2. **Bảng cảnh và khung tĩnh.** Mỗi cảnh: lời, hình, chữ, **thứ gì gây ra chuyển động**, số giây. Khung đầu tiên cũng là ảnh thu nhỏ: có mặt người, kết quả hoặc một câu to, không để đen hay chỉ có logo.
   Xong khi: người duyệt đồng ý trên khung tĩnh; mỗi dòng chữ được hiện ít nhất 0,5 giây cộng 0,3 giây mỗi từ (HyperFrames).
3. **Khóa tiếng trước.** Có lời đọc thì mốc từng từ của lời là đồng hồ; chỉ có nhạc thì phách mạnh là đồng hồ. Hình chạy theo tiếng, không ngược lại.
   Xong khi: có tệp mốc giờ từng từ hoặc từng phách, và mỗi cảnh trỏ vào một mốc.
4. **Dựng từng cảnh.** Khung hình là hàm của thời gian: hỏi giây nào ra đúng hình giây đó, theo thứ tự bất kỳ.
   Xong khi: dựng một cảnh hai lần, `ffmpeg -v error -i ra.mp4 -map 0:v -f framemd5 - | md5sum` cho cùng kết quả.
5. **Ghép.** Phủ lớp hình trước, **phụ đề sau cùng**, trộn tiếng ở dạng PCM và mã hóa đúng một lần ở cuối.
   Xong khi: `ffprobe` cho độ dài hình và tiếng lệch nhau dưới một khung.
6. **Xem như người lạ.** Xuất khung ở mỗi điểm cắt (trước và sau 0,2 giây), 2 giây đầu, 2 giây cuối, và cùng bộ khung thu về rộng 360 px. Ghi lỗi dạng `giây · chỗ · vấn đề → sửa gì`, sửa lỗi chặn trước. Tối đa ba vòng tự sửa rồi báo người.
   Xong khi: không còn chữ bị che, cắt, đọc không kịp; một người không xem dự án kể lại đúng ý từ các khung đã che chữ.
7. **Kiểm máy và xuất** theo [phụ đề và xuất](references/phu-de-va-xuat.md).
   Xong khi: `python3 scripts/kiem_phu_de.py phu-de.srt` báo 0 lỗi, và độ to, định dạng đúng nơi đăng.

## Bẫy

- Phủ lớp hình sau khi đã ghi phụ đề thì hình che mất chữ, không có cảnh báo.
- Ghép nối nhiều đoạn AAC bằng `-c copy`: mỗi mối nối thừa khoảng 20 ms. Thử 40 đoạn, tiếng giải mã dài hơn hình 1,3 giây. Cắt đúng bội số của khung và giữ PCM tới bước cuối thì lệch bằng 0.
- `loudnorm` trả tiếng về 192 kHz. Thêm `aresample=48000` ngay sau nó. Lượt hai có `linear=true` vẫn âm thầm về chế độ động khi đỉnh hoặc LRA vượt mức: đọc `Normalization Type`.
- Quay bằng iPhone thường là HDR. Chỉ đổi sang 8 bit mà không ánh xạ sắc độ thì lên mạng màu bệt hoặc cháy, dù mở trên máy vẫn đẹp.
- CSS `transition`, `animation`, `setTimeout`, `Math.random()` chạy theo đồng hồ thật nên vỡ khi máy dựng nhảy khung. Mọi thứ tính từ số khung; ngẫu nhiên phải có hạt giống.
- Phông web chưa tải xong thì khung đầu vẽ bằng phông thay thế, không báo lỗi. Trước khung 0, gọi `await document.fonts.load('700 48px "Be Vietnam Pro"', chu)` hai lần, `chu` là `'Aa'` rồi `'ỡệ'`, và đòi mảng trả về **không rỗng** cả hai lần. Đừng để dấu cách trong chuỗi thử: bộ chỉ có chữ Latin khớp dấu cách nên vẫn qua. `document.fonts.check()` trả `true` cả khi tên phông không tồn tại. Rồi mở một khung, nhìn "ưỡ ệ Đ".
- `@keyframes` luôn chạy lại từ đầu. Thứ có thể bị đổi ý giữa chừng (menu, ngăn kéo, thông báo) phải dùng `transition` hoặc lò xo.
- Lấp chỗ trống bằng vòng lặp phập phồng, trôi, sáng nhấp nháy là dấu hiệu video làm máy móc. Thừa giây thì cắt cảnh hoặc thêm thông tin.
- AI không nghe được. Chỉ báo số đo (LUFS, đỉnh, mốc tiếng) và nói rõ là chưa ai nghe.

## Kiểm trước khi báo xong

- [ ] Đã mở khung hình thật của bản **đã xuất**, không chỉ bản xem trước.
- [ ] Video: độ dài khớp bảng cảnh; không khung đen, không tiếng nổ ở chỗ cắt; tiếng cuối video vẫn khớp hình.
- [ ] Phụ đề qua máy kiểm; tên riêng đúng 100%; không bị giao diện của app che.
- [ ] Giao diện: bấm năm lần trong một giây vẫn dừng ở trạng thái của lần cuối; đã thử `prefers-reduced-motion`.
- [ ] Không có chớp quá ba lần trong một giây (WCAG).
- [ ] Mọi con số, tính năng trên hình có thật và còn đúng với bản sản phẩm hiện tại.

## Cần người quyết

Duyệt khung tĩnh và danh sách cắt; dùng mặt hoặc giọng người thật; cắt câu có thể làm đổi ý người nói; nhạc và giấy phép nhạc; giấy phép Remotion khi công ty trên 3 người; đăng công khai.

## Giao lại

Video hoặc mã, kèm: lệnh dựng lại và phiên bản công cụ, bảng cảnh hoặc danh sách cắt, tệp phụ đề rời, bảng nguồn và giấy phép của hình, phông, nhạc; số đo cuối; cảnh yếu nhất và điều còn chưa kiểm (thường là tai nghe thật, máy thật).

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
