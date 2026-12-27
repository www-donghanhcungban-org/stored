# Cắt dựng cảnh quay và trộn tiếng

Đọc khi có tệp quay cần cắt, ghép, chỉnh màu, thêm nhạc. Bản gốc chỉ đọc; mọi thứ sinh ra nằm trong thư mục `edit/` cạnh nó.

## Trước khi cắt

1. `ffprobe` mọi tệp: khung/giây, cỡ, góc xoay, `color_transfer`, tần số mẫu tiếng.
2. Chép lời **từng từ, giữ nguyên tiếng ậm ừ**. Phụ đề theo câu làm mất khoảng lặng dưới một giây, thứ quyết định chỗ cắt. Whisper hay tự bỏ "ờ, à": đủ dùng cho phụ đề, không đủ để dọn tiếng vấp. Lưu lại, chỉ chép lại khi tệp gốc đổi.
3. Gộp thành bản đọc được: mỗi dòng một cụm, ngắt khi lặng từ 0,5 giây, có `[đầu-cuối]`, tên tệp, người nói.
4. Viết phương án 4–8 câu bằng lời thường: hình dạng, lấy đoạn nào, bỏ gì, độ dài, kiểu phụ đề. **Chờ người đồng ý rồi mới cắt.**

## Danh sách cắt

```json
{"nguon": {"C1": "/duong/dan/C1.MP4"},
 "doan": [{"nguon": "C1", "dau": 2.42, "cuoi": 6.85, "y": "mở đầu", "loi": "...", "ly_do": "bản duy nhất không vấp"}],
 "tong_giay": 87.4}
```

- Mép cắt nằm ở ranh giới từ, chừa 30–200 ms vì mốc chép lời lệch 50–100 ms. Khoảng lặng từ 400 ms là chỗ cắt sạch nhất; 150–400 ms phải xem hình; dưới 150 ms thì đừng cắt.
- Tiếng cười, khoảng ngừng sau câu chốt là một phần của câu: kéo dài qua nó.
- Mọi chỗ cắt phải ổn ở cả hình lẫn tiếng. Hình nhảy thì che bằng cảnh phụ.
- Bỏ câu rào đón ("nếu", "chưa chắc") có thể đổi ý người nói: hỏi người.

## Dựng bằng ffmpeg

Hai lượt: rút từng đoạn đã chỉnh màu, ghép không nén lại, rồi mới phủ lớp và phụ đề. Gộp hết vào một bộ lọc thì mỗi lần sửa một đoạn phải nén lại cả phim.

```bash
# mỗi đoạn: -ss trước -i, độ dài là bội số của khung, tiếng giữ PCM, mờ 30 ms hai đầu
ffmpeg -y -ss 2.400 -i C1.MP4 -t 4.466667 -r 30 \
  -vf "scale=1920:-2" -af "afade=t=in:st=0:d=0.03,afade=t=out:st=4.436667:d=0.03" \
  -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p -c:a pcm_s16le -ar 48000 doan_00.mov
ffmpeg -y -f concat -safe 0 -i danh_sach.txt -c copy nen.mov
```

- Mọi đoạn cùng khung/giây, cỡ, mã hóa, tần số mẫu; khác một thứ là ghép `-c copy` ra tệp hỏng. Điện thoại quay tốc độ khung thay đổi: lấy `avg_frame_rate` rồi ép `-r` như nhau cho mọi đoạn.
- Cảnh dọc được lưu ngang kèm góc xoay: hỏi `stream_side_data=rotation` trước khi chọn chiều thu phóng.
- `color_transfer` là `smpte2084` hoặc `arib-std-b67` (HDR): đặt chuỗi này đầu tiên trong `-vf`:

  ```text
  zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p
  ```

- Lớp hình phủ vào giây T phải dời mốc: `[1:v]setpts=PTS-STARTPTS+T/TB[lop]`. Thiếu nó thì thấy giữa đoạn thay vì đầu đoạn.
- Chỉnh màu theo từng đoạn, mỗi lần một thứ, thử trên màu da trước.

Đã cài [ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) thì việc cắt, đổi khung, bỏ khoảng lặng dùng lệnh gói sẵn của nó nhanh hơn; lệnh ffmpeg tự viết cho qua `ffmpeg-skill prove "..."` để xem trước nó lấy giây nào của tệp nào.

## Trộn tiếng

1. Giọng trước: cắt ù dưới 80 Hz, nghe đục thì giảm 3–4 dB quanh 200–250 Hz, khó nghe chữ thì tăng 2,5 dB quanh 3 kHz.
2. Nhạc hạ 12–15 dB khi có lời, tự động theo giọng. Ngưỡng dưới đây chỉnh theo giọng thật:

   ```bash
   -filter_complex "[0:a]asplit=2[g][k];[1:a]volume=-6dB[n];[n][k]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[nd];[g][nd]amix=inputs=2:duration=first:normalize=0[a]"
   ```

3. Mỗi tiếng động ứng với một việc nhìn thấy, cùng lắm vài tiếng trong 20 giây. Căn **đỉnh đầu tiên** của tiếng vào khung chạm, vì tệp tiếng thường có đoạn đệm ở đầu.
4. Thu lời lệch chỗ thì cắt khoảng lặng hoặc dời hình. Kéo giãn giọng chỉ trong 0,85–1,15 lần.
5. Chuẩn độ to **một lần**, trên bản trộn cuối, hai lượt: xem [phụ đề và xuất](phu-de-va-xuat.md).

## Tự kiểm trên bản đã xuất

Ở mỗi mối cắt, lấy khung và dạng sóng ±1,5 giây: có nháy, nhảy, gai tiếng, phụ đề bị che, lớp phủ sai đoạn không. Đo độ to riêng từng phần: thẻ kết nhỏ hơn lời 15 dB, hay hiệu ứng to hơn giọng, là lỗi.

Cảnh do AI tạo: chốt ảnh tĩnh trước rồi cho chuyển động từ ảnh; mỗi cảnh một hành động, 3–6 giây; chữ và logo thêm sau; ghi model, hạt giống, giấy phép đầu ra.
