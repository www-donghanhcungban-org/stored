# 02 · Motion và video

**Đích:** người xem hiểu đúng một ý sau lần xem đầu, đọc kịp chữ, nghe rõ tiếng, và bản dựng làm lại được từ nguồn.

Gồm các hạng mục: `animation-library`, `motion-design`, `video-engine`, `agentic-video`.

> Làm một việc cụ thể: xem [motion và video theo 15 loại việc](02-motion-video-chi-tiet.md) (kịch bản, dựng bằng mã, phụ đề, chuyển động UI).

## Thế nào là đạt

| Kiểm | Ngưỡng | Cách đo | Căn cứ |
|---|---|---|---|
| Đọc kịp phụ đề tiếng Việt | ≤ 42 ký tự mỗi dòng; ≤ 17 ký tự/giây (nội dung trẻ em ≤ 13) | Script tính trên tệp phụ đề | [Netflix, hướng dẫn tiếng Việt](https://partnerhelp.netflixstudios.com/hc/en-us/articles/220447048-Vietnamese-Timed-Text-Style-Guide) |
| Âm lượng phát sóng | −23 LUFS, đỉnh thật ≤ −1 dBTP | [jiixyj/libebur128](../19-agentic-video-media/README.md#nt-libebur128) hoặc bộ lọc `ebur128` của FFmpeg | [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf) |
| Âm lượng mạng xã hội | Theo nền tảng đích; −14 LUFS là điểm xuất phát thường dùng | Như trên | Đề xuất, kiểm lại tài liệu nền tảng |
| Chớp nháy | Không quá 3 lần trong một giây | Xem từng khung ở đoạn nhanh | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) 2.3.1 |
| Motion trong UI | Có bản giảm chuyển động khi hệ điều hành yêu cầu | Bật `prefers-reduced-motion` rồi thử lại | [Media Queries 5](https://www.w3.org/TR/mediaqueries-5/) |
| Nén | Không vỡ khối, không sọc màu ở cảnh tối | [Netflix/vmaf](../19-agentic-video-media/README.md#ch-vmaf) so với bản gốc, rồi xem bằng mắt | Ngưỡng do dự án tự đặt |
| Quyền | 100% nhạc, font, ảnh, giọng có nguồn và license | Bảng kê asset đi cùng dự án | Đề xuất |

## Làm theo thứ tự

1. **Một câu thông điệp.** Người xem nhớ gì, làm gì sau khi xem. Không viết được một câu thì chưa dựng.
2. **Kịch bản có thời lượng.** Đọc to và bấm giờ. Ba giây đầu phải cho thấy chủ đề hoặc kết quả (đề xuất).
3. **Khung tĩnh cho từng cảnh**, đủ chữ, đủ màu. Duyệt ở bước này vì sửa rẻ nhất.
4. **Âm thanh trước, hình sau.** Chốt giọng đọc hoặc nhịp nhạc, lấy mốc thời gian từng từ, rồi đặt chuyển động theo mốc.
5. **Dựng bản thô không hiệu ứng.** Xem không tiếng, rồi nghe không hình. Mỗi lần phải còn hiểu được.
6. **Thêm chuyển động có lý do:** dẫn mắt, nối hai trạng thái, hoặc nhấn một ý. Mỗi thời điểm chỉ một thứ chuyển động chính.
7. **Kiểm máy:** tốc độ đọc, độ to, khung đen, chữ ngoài vùng an toàn, đúng tỷ lệ 16:9, 9:16, 1:1 nếu cần.
8. **Xem bản xuất cuối** trên điện thoại, loa ngoài, từ đầu đến cuối. Lưu nguồn, phiên bản công cụ và lệnh xuất.

### Motion trong giao diện

Ưu tiên `transform` và `opacity`. Phản hồi thao tác nên ngắn, khoảng 100–300 ms (đề xuất). Phải bấm được giữa chừng, đảo chiều được, và không giữ người dùng chờ hoạt ảnh.

## Công cụ tối thiểu

| Cần | Chọn | Ghi chú |
|---|---|---|
| Video bằng HTML | [heygen-com/hyperframes](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026) | Apache-2.0, có skill cho agent |
| Video bằng React | [remotion-dev/remotion](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026) + [remotion-dev/skills](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026) | License riêng, công ty phải kiểm điều kiện trước |
| Cắt, ghép, chuyển mã | [FFmpeg/FFmpeg](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026) qua [kajisho5/ffmpeg-skill](../19-agentic-video-media/README.md#xlsx-2026-11-23-ffmpeg-skill-kajisho5) | License FFmpeg đổi theo cách build |
| Dựng theo lời nói | [browser-use/video-use](../19-agentic-video-media/README.md#ch-video-use) | Agent đọc transcript thay vì xem từng khung |
| Motion web | [motiondivision/motion](../22-motion-design-animation/README.md#ch-motion-ex-framer-motion) hoặc [greensock/GSAP](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026) | GSAP có license riêng |
| 3D | [blender/blender](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026) + [arjun988/blender-skills](../22-motion-design-animation/README.md#astra-blender-skills) | Chạy mã do AI viết trong máy tách biệt |
| Đánh dấu nguồn gốc | [contentauth/c2pa-rs](../19-agentic-video-media/README.md#factory-media-release-2026-11-04) | Nên có khi nội dung do AI tạo |

## Sai hay gặp

- Giao cả video trong một câu lệnh, rồi sửa mãi vì chưa ai duyệt khung tĩnh.
- Chữ nhiều, chạy nhanh, đè lên phụ đề của nền tảng.
- Chuyển cảnh khác kiểu ở mọi chỗ nối.
- Nhân bản giọng hoặc mặt người thật khi chưa có đồng ý bằng văn bản.
- Phim bằng mã là chương trình: chạy dự án lạ nghĩa là chạy mã lạ.

## Câu giao việc

> Video [30 giây, 9:16] cho [ai]. Thông điệp duy nhất: "[câu]". Bước 1: đưa kịch bản có mốc giây và một khung tĩnh cho mỗi cảnh, dừng để tôi duyệt. Bước 2: dựng theo giọng đọc, mỗi cảnh một chuyển động chính. Xong khi phụ đề ≤ 17 ký tự/giây, độ to đạt mức [nền tảng], không khung đen, có bảng nguồn nhạc và font. Gửi kèm ảnh chụp ở 5 mốc thời gian.

## Nguồn và giới hạn

Netflix và EBU đọc ngày 27/12/2026. Ngưỡng phụ đề là chuẩn của một nền tảng, dùng làm mốc tốt chứ không bắt buộc. Kho chưa tự dựng video bằng các công cụ trên. Chi tiết: [mục 19](../19-agentic-video-media/README.md), [mục 22](../22-motion-design-animation/README.md).
