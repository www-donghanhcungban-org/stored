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
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) `52e78c7` | `video` cùng `ai-video-prompting` | MIT | Lời nhắc cho cảnh AI: một chuyển động máy, vài bản nháp, chữ thêm sau |
| [MieMieeeee/comfyui-agent-skill](https://github.com/MieMieeeee/comfyui-agent-skill) `0aff376` | `references/workflows.md` | Apache-2.0 | Cỡ video theo ảnh vào |

Wan2.2, LTX-2: giấy phép và tham số lấy từ README của hai dự án, ngày 27/12/2026.

Đọc thêm, không lấy nội dung: [remotion-dev/skills](https://github.com/remotion-dev/skills) (`2d81424`, không có tệp giấy phép).

## Chỗ các nguồn nói khác nhau

- **Nhịp lúc rời đi.** LottieFiles: tăng tốc; Emil Kowalski: trong giao diện không bao giờ `ease-in`. Chọn theo nơi dùng: giao diện `ease-out`, video tăng tốc.
- **Chuyển động nền.** LottieFiles đòi luôn có lớp nền sống động; HyperFrames cấm vòng lặp phập phồng. Chọn HyperFrames.
- **`will-change`.** GSAP khuyên đặt sẵn; Emil Kowalski chỉ thêm khi đã thấy lệch. Chọn cách sau.
- **Vùng an toàn dọc.** Ba nguồn cho đáy 1248, 1320 và 1420. Chọn mức chặt nhất.
- **Nhận dạng tiếng.** video-use không cho chạy Whisper tại máy; HyperFrames dùng nó làm mặc định. Tách theo việc: phụ đề thì được, dọn tiếng vấp thì cần bản giữ nguyên tiếng ậm ừ.

## Đính chính so với nguồn

- **Manim `VGroup`.** video-use ghi `Text` không phải VMobject nên phải dùng `Group`. Tài liệu Manim Community 0.22.1 ghi `Text` kế thừa `SVGMobject`, và mã `Create`, `Write` ném `TypeError` với `Group`. Theo tài liệu và mã.
- **`refreshPriority`.** gsap-skills ghi số thấp được tính trước; trang ScrollTrigger của GSAP ghi số cao được tính trước. Theo trang tài liệu.
- **Remotion.** Trang hỏi đáp giấy phép cho nhóm tới 3 người dựng tự động không giới hạn; phí theo lượt chỉ áp cho bên phải mua giấy phép.

## Đã tự thử

FFmpeg 6.1.1, ngày 27/12/2026, trên tín hiệu tạo sẵn: độ lệch khi ghép 40 đoạn AAC và PCM, tần số mẫu sau `loudnorm`, hai lượt `loudnorm` (gồm lúc rơi về `Dynamic` do đỉnh và do LRA, và `alimiter` có, không có `level=false`), vị trí phụ đề theo `MarginV` ở khung dọc và ngang, hạ nhạc theo giọng. Chrome không giao diện: `document.fonts.check` với tên phông không có trả `true`, `load` trả mảng rỗng; phông chỉ khai khoảng Latin vẫn trả 1 phần tử khi chuỗi thử có dấu cách. Chưa chạy model tạo video nào. Các phần còn lại chưa chạy lại trên dự án thật. Mức phụ đề Netflix, YouTube, EBU, giấy phép Remotion: từ trang [motion và video theo 15 loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/02-motion-video-chi-tiet.md) của kho.
