# Phụ đề, khung dọc, xuất và kiểm

Đọc khi gắn phụ đề, đổi tỷ lệ, chuẩn độ to, xuất bản đăng.

## Lấy chữ và mốc giờ

- Có lời chính thức: dùng nhận dạng chỉ để lấy **mốc từng từ**, rồi thay chữ bằng lời đúng. Khớp theo thứ tự từ, không theo mặt chữ, vì từ lặp lại sẽ lấy nhầm mốc.
- Whisper bản `.en` nhận tiếng Việt vào sẽ **dịch** hoặc bịa ra tiếng Anh. Dùng bản đa ngữ và khai ngôn ngữ `vi`.
- Whisper hay thêm câu cảm ơn, nhắc đăng ký kênh ở đoạn lặng cuối. Bỏ từ bắt đầu trong khoảng lặng (`silencedetect=noise=-35dB:d=0.6`).
- Sau khi cắt ghép, tính lại mốc theo bản đã dựng: `giờ ra = mốc của từ − đầu đoạn + tổng độ dài các đoạn trước`. Lấy mốc của tệp gốc là lỗi lệch phụ đề hay gặp nhất.
- Người ta nói "ờ" đã cắt bỏ thì phụ đề cũng bỏ.

## Chia câu

| Kiểu | Mỗi lần hiện | Dùng cho |
|---|---|---|
| Đọc trọn câu | ≤ 2 dòng, ≤ 42 ký tự mỗi dòng, ≤ 17 ký tự/giây, 5/6–7 giây (Netflix, tiếng Việt) | Bài giảng, phỏng vấn, phim |
| Cụm ngắn | 2–5 từ, nghỉ từ 150–300 ms thì ngắt | Video dọc, nhịp nhanh |

Ngắt theo cụm nghĩa. Từ ghép và tên riêng ở cùng một dòng: không để "Hà" cuối dòng trên và "Nội" đầu dòng dưới. Ghi tiếng động quan trọng trong ngoặc cho người khiếm thính.

```bash
python3 scripts/kiem_phu_de.py phu-de.srt --dai-video 87.4
python3 scripts/kiem_phu_de.py doc.srt --ky-tu-dong 20 --ngan-nhat 0.35   # video dọc, cụm ngắn
```

## Vùng an toàn của khung dọc 1080×1920

Chữ, logo, sản phẩm nằm trong **y 288–1248, x 120–888**; dưới y 840 thì thu về x ≤ 780 vì cột nút của TikTok (HyperFrames, phần chung của TikTok, Reels, Shorts). Các nguồn khác cho rộng hơn, tới y 1420; chỉ dùng khi biết chắc đăng đúng một nơi và đã xem thử trên app. Phụ đề đặt sát đáy vùng này, không đè mặt người.

Video ngang không ép vào khung dọc: xếp lại thành cột, chữ to hơn khoảng 1,35 lần, không chữ nào cần đọc mà dưới 28 px.

## Ghi phụ đề vào hình

```bash
ffmpeg -i nen.mov -vf "subtitles=phu-de.srt:force_style='FontName=Be Vietnam Pro,FontSize=10,Outline=2,Shadow=0,Alignment=2,MarginV=104'" ...
```

- Lệnh trên là cho khung dọc 1080×1920. Video ngang 1920×1080 dùng `FontSize=14,MarginV=26`: đáy chữ cách mép dưới khoảng 95 px (đã thử; HyperFrames cho 80–120 px). Giữ nguyên `MarginV=104` ở khung ngang thì chữ nằm giữa màn, quanh 60–65% chiều cao.
- Với SRT, `FontSize` và `MarginV` tính trên khung cao **288**, không phải pixel. Trên video cao 1920, `MarginV=104` đặt mép dưới, tính cả dấu nặng và viền, ở y ≈ 1238; `101` đã xuống 1258, `90` hay thấy trong ví dụ xuống 1331 (đo với DejaVu Sans; phông khác lệch vài pixel). `FontSize=12` là khoảng 80 px và một dòng 26 ký tự đã vượt lề an toàn.
- Tên phông sai hoặc chưa cài thì libass âm thầm dùng phông khác. Mở một khung, nhìn "ướ", "ệ", "Đ".
- Chữ trên nền sáng tối lẫn lộn: viền 2 hoặc nền mờ ôm sát chữ, không kẻ thanh ngang hết màn.
- Bộ lọc `subtitles` đứng **cuối** chuỗi. Giữ tệp SRT rời để sửa chính tả và cho người dùng bật tắt.

## Độ to

| Nơi | Mức |
|---|---|
| Mạng xã hội | −14 LUFS, đỉnh thật ≤ −1 dBTP (video-use; HyperFrames cho khoảng −16 tới −14) |
| Phát sóng | −23 LUFS (EBU R128) |

Hai lượt: lượt đầu đo, lượt sau dùng số đo để chỉnh đều cả bài. Một lượt là chế độ động, tự kéo to nhỏ theo đoạn. Lượt hai cũng âm thầm rơi về chế độ động khi nâng tới −14 làm đỉnh vượt −1 dBTP (`input_tp − input_i` lớn hơn 13), hoặc `input_lra` lớn hơn 11.

```bash
ffmpeg -i tron.wav -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null -
ffmpeg -i tron.wav -af "loudnorm=I=-14:TP=-1:LRA=11:measured_I=<input_i>:measured_TP=<input_tp>:measured_LRA=<input_lra>:measured_thresh=<input_thresh>:offset=<target_offset>:linear=true:print_format=summary,aresample=48000" chuan.wav
ffmpeg -i ra.mp4 -af ebur128=peak=true -f null -    # đo lại trên bản cuối
```

Lượt hai phải in `Normalization Type: Linear`. Ra `Dynamic` thì sửa đúng nguyên nhân rồi đo lại từ lượt đầu:

- Đỉnh quá cao: hãm trước bằng `-af "volume=<−14 − input_i>dB,alimiter=limit=-4dB:level=false"`; `input_tp − input_i` còn trên 13 thì hạ `limit` tiếp và nghe lại. Thiếu `level=false` thì `alimiter` tự đẩy đỉnh về 0 dB, hãm như không (đã thử).
- `input_lra` quá lớn: đặt `LRA` cao hơn nó ở **cả hai** lượt.

## Xuất bản đăng

```bash
ffmpeg -i nen.mov -i chuan.wav -map 0:v -map 1:a \
  -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" \
  -c:v libx264 -profile:v high -crf 18 -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -c:a aac -b:a 192k -movflags +faststart ra.mp4
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt,color_range,color_space,duration -of compact ra.mp4
```

Đạt khi: `h264`, `yuv420p`, `color_range=tv`, `bt709`, một luồng `aac` 48 kHz, giữ tốc độ khung đã quay. Tệp quay thẳng từ điện thoại hay là HEVC và dải đầy đủ (`pc`), đăng lên dễ bạc màu. Video không tiếng: thêm luồng im lặng `-f lavfi -i anullsrc=r=48000:cl=stereo -shortest`, vì có nơi từ chối tệp thiếu tiếng.

Kiểm máy:

```bash
ffmpeg -i ra.mp4 -vf "blackdetect=d=0.1,freezedetect=n=-60dB:d=2" -af "silencedetect=noise=-35dB:d=2" -f null -
```

Đen, đứng hình, im lặng ngoài ý muốn thì sửa. Cuối cùng xem hết một lần trên điện thoại, và xem lại sau khi nền tảng nén xong.
