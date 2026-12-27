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

## Cảnh AI làm từ ảnh tĩnh

Chỉ cần ảnh sản phẩm có sức sống thì thử **không dùng AI** trước: phóng chậm, trượt lớp, quét sáng bằng mã. Sản phẩm giữ đúng từng nét, không tốn tiền. Cần nước chảy, vải bay, tay cầm mới dùng model.

1. **Chốt ảnh trước.** Cắt hoặc nới ảnh về đúng tỷ lệ của video ngay từ đầu: nhiều model lấy tỷ lệ theo ảnh vào (Wan2.2 coi `size` là diện tích, không phải khung). Đưa ảnh ngang rồi cắt dọc sau là mất hai bên.
2. **Lời nhắc chỉ tả thứ thay đổi:** một hành động, một chuyển động máy, và nói rõ máy đứng yên nếu muốn đứng yên. Hình dáng đã có trong ảnh, tả lại dễ làm model vẽ khác đi. Mỗi cảnh 3–6 giây.
3. **Nháp ở độ phân giải thấp, 3–4 bản**, chọn một rồi mới làm bản lớn. Bản lớn là một lượt tạo **mới**: đổi độ phân giải thì cùng hạt giống vẫn ra chuyển động khác, nên phải so lại ở bước 4. Dịch vụ hết giờ chờ là chưa biết kết quả: xem lịch sử trước khi gửi lại, kẻo trả tiền hai lần.
4. **So với ảnh gốc** ở khung đầu, giữa, cuối, xem chậm: nhãn, chữ trên bao bì, số nút, tỷ lệ, tay người. Sản phẩm bị vẽ khác thì bỏ bản đó; hàng giao khác hình là lỗi với khách.
5. Chữ, giá, logo đặt sau bằng công cụ dựng. Ép về cùng khung/giây với các đoạn khác rồi mới ghép.

Tự chạy: Wan2.2 (Apache-2.0; bản TI2V-5B ra 720p, 24 khung/giây, cần GPU từ 24 GB). LTX-2 có giấy phép trọng số riêng, đọc trước khi bán hàng. Giao kèm model, hạt giống, lời nhắc, giấy phép đầu ra và nhãn do AI tạo. Tải ảnh người thật hoặc hàng chưa công bố lên dịch vụ, và chi tiền: hỏi trước.
