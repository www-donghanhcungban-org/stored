# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho. Chuỗi ánh xạ HDR và lệnh gắn thẻ màu lấy tham số từ nguồn MIT nêu dưới.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [browser-use/video-use](https://github.com/browser-use/video-use) `43cfc56` | `SKILL.md`, `helpers/render.py`, `skills/manim-video/references/troubleshooting.md`, `rendering.md` | MIT | Thứ tự ghép, mép cắt, mờ 30 ms, dời mốc lớp phủ, HDR, danh sách cắt, tự kiểm |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) `90835b2` | `skills/hyperframes/references/` (motion, story, format, review, captions, sound, vertical), `motion-doctrine`, `seam-craft`, `media-use` (mixing, transcribe) | Apache-2.0 | Nối cảnh, thời gian đọc chữ, vùng an toàn, xem lại, lỗi Whisper, mức tiếng |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) `3ee2f06` | `improve-animations` (RULES, INTERRUPT, PERFORMANCE, REMOVE), `choreograph` | MIT | Tần suất, thời lượng, ngắt giữa chừng, tìm nguyên nhân giật |
| [greensock/gsap-skills](https://github.com/greensock/gsap-skills) `aed9cfd` | `gsap-core`, `gsap-react`, `gsap-scrolltrigger`, `gsap-performance` | MIT | Dọn dẹp trong React, bẫy ScrollTrigger |
| [LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill) `d77a9fc` | `SKILL.md`, `reference/troubleshooting.md` | MIT | Đối chiếu nhịp vào ra và lớp chuyển động nền |
| [charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) `229022e` | `reel-export`, `motion-effects`, `motion-brief-writer` | MIT | Xuất khung dọc, thẻ màu, `window.seek`, số minh họa |
| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) `026e682` | `skills/ffmpeg-skill/SKILL.md` | MIT | Lệnh gói sẵn, `prove` |

Đọc thêm, không lấy nội dung: [remotion-dev/skills](https://github.com/remotion-dev/skills) (`2d81424`, không có tệp giấy phép).

## Chỗ các nguồn nói khác nhau

- **Nhịp lúc rời đi.** LottieFiles: tăng tốc; Emil Kowalski: trong giao diện không bao giờ `ease-in`. Chọn theo nơi dùng: giao diện `ease-out`, video tăng tốc.
- **Chuyển động nền.** LottieFiles đòi luôn có lớp nền sống động; HyperFrames cấm vòng lặp phập phồng. Chọn HyperFrames.
- **`will-change`.** GSAP khuyên đặt sẵn; Emil Kowalski chỉ thêm khi đã thấy lệch. Chọn cách sau.
- **Vùng an toàn dọc.** Ba nguồn cho đáy 1248, 1320 và 1420. Chọn mức chặt nhất.
- **Nhận dạng tiếng.** video-use không cho chạy Whisper tại máy; HyperFrames dùng nó làm mặc định. Tách theo việc: phụ đề thì được, dọn tiếng vấp thì cần bản giữ nguyên tiếng ậm ừ.

## Đã tự thử

FFmpeg 6.1.1, ngày 27/12/2026, trên tín hiệu tạo sẵn: độ lệch khi ghép 40 đoạn AAC và PCM, tần số mẫu sau `loudnorm`, hai lượt `loudnorm`, vị trí phụ đề theo `MarginV`, hạ nhạc theo giọng. Các phần còn lại chưa chạy lại trên dự án thật. Mức phụ đề Netflix, YouTube, EBU, giấy phép Remotion: từ trang [motion và video theo 15 loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/02-motion-video-chi-tiet.md) của kho.
