# 02 · Motion và video theo từng loại việc

Bốn hạng mục `agentic-video`, `animation-library`, `video-engine`, `motion-design` tách thành 15 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung và câu giao việc nằm ở [trang nhóm 02](02-motion-video.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Công cụ là thứ nên thử trước; kho chưa tự dựng video bằng chúng.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Trước khi dựng | [1 Kịch bản](#1-kịch-bản-và-khung-tĩnh) |
| Dựng video | [2 Video bằng mã](#2-video-dựng-bằng-mã) · [3 Cắt dựng cảnh quay](#3-cắt-dựng-cảnh-quay-thật) · [4 Cắt video ngắn](#4-cắt-video-dài-thành-video-ngắn) · [5 Demo sản phẩm](#5-demo-sản-phẩm-phần-mềm) · [6 Video giải thích](#6-video-giải-thích-và-toán) · [7 Cảnh do AI tạo](#7-cảnh-do-ai-tạo) |
| Tiếng và chữ | [8 Phụ đề](#8-phụ-đề) · [9 Âm thanh](#9-âm-thanh) · [10 Dịch, lồng tiếng](#10-dịch-và-lồng-tiếng) |
| Motion trong giao diện | [11 Chuyển động UI](#11-chuyển-động-trong-giao-diện) · [12 Cuộn kể chuyện](#12-trang-cuộn-kể-chuyện) · [13 3D trên web](#13-3d-trên-web) |
| Ra lò | [14 Xuất và kiểm](#14-xuất-và-kiểm-bản-cuối) · [15 Sản xuất hàng loạt](#15-sản-xuất-hàng-loạt) |

**Thứ tự cho một video:** 1 → 9 (giọng đọc) → 2, 3, 5, 6 hoặc 7 → 8 → 14. Chỉ làm 15 sau khi có 3 video làm tay đạt.

## Trước khi dựng

### 1. Kịch bản và khung tĩnh

1. **Chuẩn bị:** người xem, nơi đăng, tỷ lệ, một câu thông điệp.
2. **Bắt đầu từ:** viết lời đọc, đọc to và bấm giờ.
3. **Làm:** chia cảnh theo **ý**, mỗi cảnh ghi: lời, hình, chữ trên màn, thứ chuyển động, số giây → ba giây đầu cho thấy kết quả → vẽ một khung tĩnh cho mỗi cảnh → **dừng để duyệt**.
4. **Đạt khi:** người lạ xem khung tĩnh kể lại đúng ý; tổng giờ khớp.
5. **Bàn giao:** bảng cảnh, khung tĩnh đã duyệt.
6. **Theo dõi:** sau khi đăng, giây nào người xem rời đi.

**Hay hỏng:** mở đầu bằng logo 5 giây; lời đọc và chữ trên màn nói hai thứ khác nhau; duyệt khi đã dựng xong.

## Dựng video

### 2. Video dựng bằng mã

1. **Chuẩn bị:** khung tĩnh đã duyệt, phông, ảnh, giọng đọc có mốc từng từ.
2. **Bắt đầu từ:** [heygen-com/hyperframes](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026) (HTML) hoặc [remotion-dev/remotion](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026) với [remotion-dev/skills](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026) (React). Remotion [miễn phí cho cá nhân và công ty tới 3 người](https://www.remotion.dev/docs/license/pricing.md); lớn hơn phải mua giấy phép.
3. **Làm:** mọi chuyển động tính theo **số khung hình**, không theo đồng hồ hay CSS tự chạy → cùng khung luôn ra cùng hình, vì [dựng song song không theo thứ tự](https://www.remotion.dev/docs/flickering) → chờ phông và ảnh tải xong → mỗi cảnh một tệp → dữ liệu tách khỏi hình.
4. **Đạt khi:** dựng hai lần ra cùng hình; đổi lời thì cảnh tự dài ra; không nhấp nháy.
5. **Bàn giao:** repo, phiên bản công cụ, lệnh dựng, bảng nguồn asset.
6. **Theo dõi:** thời gian dựng mỗi phút video.

**Hay hỏng:** số ngẫu nhiên không cố định hạt giống; thiết kế như slide rồi cho trượt; chữ nhỏ vì xem trên màn hình lớn.

### 3. Cắt dựng cảnh quay thật

1. **Chuẩn bị:** bản gốc giữ nguyên, sao lưu; bản chép lời có mốc thời gian.
2. **Bắt đầu từ:** [browser-use/video-use](../19-agentic-video-media/README.md#ch-video-use) để agent dựng theo lời, [mifi/lossless-cut](../19-agentic-video-media/README.md#anhkysuai-2026-11-23-losslesscut) cắt không nén lại, [WyattBlue/auto-editor](../19-agentic-video-media/README.md#n2-auto-editor) bỏ khoảng lặng.
3. **Làm:** chọn câu trên bản chép lời → danh sách cắt → cắt ở chỗ ngắt hơi, chừa vài khung → che chỗ nhảy bằng cảnh phụ → cân màu → tiếng → chữ. Trao đổi với phần mềm dựng qua [AcademySoftwareFoundation/OpenTimelineIO](../19-agentic-video-media/README.md#3e-reproducible-media-pipelines).
4. **Đạt khi:** nghe không hình vẫn trọn câu; không khung đen, không lệch tiếng ở cuối video.
5. **Bàn giao:** danh sách cắt, dự án, bản gốc.
6. **Theo dõi:** đoạn bị tua.

**Hay hỏng:** cắt câu làm đổi ý người nói; tốc độ khung thay đổi (quay điện thoại) gây lệch tiếng; nén nhiều lần.

### 4. Cắt video dài thành video ngắn

1. **Chuẩn bị:** quyền dùng video nguồn; đoạn nào **tự đứng được** mà không cần xem cả bài.
2. **Bắt đầu từ:** [mutonby/openshorts](../19-agentic-video-media/README.md#n2-openshorts) hoặc [modelscope/FunClip](../19-agentic-video-media/README.md#n2-funclip) để tìm đoạn; người chọn.
3. **Làm:** lấy đủ câu mở và câu kết → đổi khung 9:16 theo mặt người nói → phụ đề trong vùng không bị nút của nền tảng che → tiêu đề nói thật → mỗi đoạn một ý.
4. **Đạt khi:** người chưa xem bài gốc hiểu ngay; không cắt mất ngữ cảnh làm sai ý.
5. **Bàn giao:** mốc gốc, bản quyền, tệp phụ đề.
6. **Theo dõi:** tỷ lệ xem hết theo kiểu mở đầu.

**Hay hỏng:** lấy video người khác; điểm "lan truyền" do AI đoán được coi là thật; mặt lệch khỏi khung.

### 5. Demo sản phẩm phần mềm

1. **Chuẩn bị:** một việc hoàn chỉnh, dữ liệu mẫu đẹp mà thật, không lộ thông tin khách.
2. **Bắt đầu từ:** kịch bản Playwright điều khiển trình duyệt để quay lại được; quay tay: [CapSoftware/Cap](../19-agentic-video-media/README.md#anhkysuai-2026-11-23-cap) hoặc [obsproject/obs-studio](../19-agentic-video-media/README.md#anhkysuai-2026-11-23-obs-studio). Dòng lệnh: [charmbracelet/vhs](../16-docs-tools/README.md#anhkysuai-charmbracelet-vhs).
3. **Làm:** cho thấy kết quả trước → phóng vào chỗ đang bấm → cắt thời gian chờ và **nói là đã cắt** → con trỏ đi chậm, dừng trước khi bấm → chữ ngắn nêu lợi ích.
4. **Đạt khi:** xem không tiếng vẫn hiểu; thao tác khớp bản sản phẩm hiện tại.
5. **Bàn giao:** kịch bản quay lại, dữ liệu mẫu.
6. **Theo dõi:** giao diện đổi thì quay lại; ghi phiên bản.

**Hay hỏng:** dựng tính năng chưa có; quay cả màn hình 4K rồi chữ bé tí; để lộ email, khóa.

### 6. Video giải thích và toán

1. **Chuẩn bị:** người xem đang hiểu sai điều gì.
2. **Bắt đầu từ:** [ManimCommunity/manim](../22-motion-design-animation/README.md#ch-manim-community) với [adithya-s-k/manim_skill](../22-motion-design-animation/README.md#ch-manim-skill) cho toán; [motion-canvas/motion-canvas](../22-motion-design-animation/README.md#ch-motion-canvas) cho sơ đồ có lời.
3. **Làm:** nêu câu hỏi → ví dụ cụ thể → hình biến đổi từ cái cũ sang cái mới, không thay cảnh → công thức hiện từng phần đúng lúc đọc → nhắc lại bằng ví dụ khác.
4. **Đạt khi:** người xem giải được một bài tương tự; người giỏi môn đó xác nhận không sai.
5. **Bàn giao:** mã, kịch bản, tài liệu tham khảo.
6. **Theo dõi:** câu hỏi bình luận.

**Hay hỏng:** đẹp nhưng sai; ba thứ chuyển động cùng lúc; AI viết mã dựng được nhưng công thức nhầm.

### 7. Cảnh do AI tạo

1. **Chuẩn bị:** quyền dùng của model và đầu ra; ngân sách; nhân vật, trang phục, ánh sáng cố định.
2. **Bắt đầu từ:** tạo **ảnh tĩnh** đạt trước, rồi cho chuyển động từ ảnh. Tự chạy: [Wan-Video/Wan2.2](../19-agentic-video-media/README.md#ch-wan2-2), [Lightricks/LTX-2](../19-agentic-video-media/README.md#n2-ltx-2), [Tencent-Hunyuan/HunyuanVideo](../19-agentic-video-media/README.md#ch-hunyuanvideo) (trọng số LTX-2 và Hunyuan có giấy phép riêng, Hunyuan loại trừ một số vùng); dây chuyền nhiều cảnh: [OpenMontageInc/OpenMontage](../19-agentic-video-media/README.md#anhkysuai-2026-11-23-identity-openmontage).
3. **Làm:** mỗi cảnh một hành động, một chuyển động máy → cảnh ngắn 3–6 giây → nhiều bản, chọn một → giữ ảnh tham chiếu nhân vật → chữ và logo thêm sau → ghi model, hạt giống, lời nhắc.
4. **Đạt khi:** xem chậm không thấy tay, mặt, vật biến dạng; nhân vật giống nhau qua các cảnh; có nhãn do AI tạo.
5. **Bàn giao:** bảng cảnh, tham số, giấy phép, thông tin nguồn gốc bằng [contentauth/c2pa-rs](../19-agentic-video-media/README.md#factory-media-release-2026-11-04). Dấu này chứng minh dữ liệu chưa bị sửa, [không chứng minh nội dung là thật](https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html).
6. **Theo dõi:** chi phí mỗi giây dùng được, tính cả bản bỏ.

**Hay hỏng:** một lời nhắc cho cả phim; mặt người thật không có đồng ý; tính giá theo bản đạt mà quên mười bản hỏng.

**Cần người quyết:** dùng hình ảnh hoặc giọng người thật.

## Tiếng và chữ

### 8. Phụ đề

1. **Chuẩn bị:** lời đọc chính thức, danh sách tên riêng; phụ đề rời hay ghi vào hình.
2. **Bắt đầu từ:** [m-bain/whisperX](../14-voice-multimodal/README.md#factory-2026-11-04-whisperx) lấy mốc từng từ, rồi **thay chữ** bằng lời đúng. Sửa nhanh: [buxuku/SmartSub](../19-agentic-video-media/README.md#nt-smartsub).
3. **Làm:** tối đa 2 dòng, mỗi lần hiện [từ 5/6 giây tới 7 giây](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements) → tiếng Việt [≤ 42 ký tự mỗi dòng, ≤ 17 ký tự/giây](https://partnerhelp.netflixstudios.com/hc/en-us/articles/220447048-Vietnamese-Timed-Text-Style-Guide) → ngắt dòng theo cụm nghĩa → có nền hoặc viền → ghi tiếng động quan trọng cho người khiếm thính.
4. **Đạt khi:** script kiểm 0 dòng vượt; tắt tiếng vẫn hiểu; 100% tên riêng đúng.
5. **Bàn giao:** tệp SRT hoặc VTT, bảng tên.
6. **Theo dõi:** góp ý sai chính tả.

**Hay hỏng:** kiểu nhảy từng chữ làm khó đọc; tách "Hà" và "Nội" ở hai dòng; phông thiếu dấu.

### 9. Âm thanh

1. **Chuẩn bị:** giọng thu trong phòng ít vang, hoặc giọng tổng hợp có quyền dùng; nhạc có giấy phép.
2. **Bắt đầu từ:** cân giọng trước, nhạc sau. Đo bằng [jiixyj/libebur128](../19-agentic-video-media/README.md#nt-libebur128).
3. **Làm:** lọc ồn vừa phải → nhạc hạ xuống khi có lời → hiệu ứng chỉ ở chỗ có hành động → chuẩn hóa độ to theo nơi đăng: phát sóng [−23 LUFS](https://tech.ebu.ch/publications/r128), mạng xã hội lấy −14 LUFS làm điểm xuất phát rồi kiểm lại.
4. **Đạt khi:** nghe rõ lời bằng loa điện thoại giữa chỗ ồn; không vỡ tiếng; độ to đều giữa các cảnh.
5. **Bàn giao:** các lớp tiếng rời, giấy phép nhạc.
6. **Theo dõi:** khiếu nại bản quyền.

**Hay hỏng:** nhạc át lời; "nhạc miễn phí" nhưng không cho thương mại; lọc ồn mạnh làm giọng méo.

### 10. Dịch và lồng tiếng

1. **Chuẩn bị:** quyền dịch; bảng thuật ngữ; đồng ý của người nói nếu nhân bản giọng.
2. **Bắt đầu từ:** [Huanshere/VideoLingo](../08-awesome-lists-learning/README.md#6c57-dựng-video--slide-tự-động), [jianchang512/pyvideotrans](../08-awesome-lists-learning/README.md#6c57-dựng-video--slide-tự-động) hoặc [qvinh8726/VietSub-Studio](../19-agentic-video-media/README.md#n2-vietsub-studio).
3. **Làm:** sửa bản chép gốc **trước** khi dịch → dịch theo ý, ngắn hơn cho vừa giờ → người bản ngữ sửa → tạo tiếng → căn theo cảnh, không tăng tốc quá 1,15 lần → giữ nhạc nền.
4. **Đạt khi:** người bản ngữ nghe 5 phút không thấy khó chịu; số, tên, đơn vị đúng.
5. **Bàn giao:** bản chép, bản dịch, thuật ngữ, thư đồng ý.
6. **Theo dõi:** lỗi thuật ngữ lặp lại.

**Hay hỏng:** lỗi chép lời kéo theo lỗi dịch; giọng đều đều ở đoạn vui; không ghi là lồng tiếng AI.

## Motion trong giao diện

### 11. Chuyển động trong giao diện

1. **Chuẩn bị:** chuyển động này nói điều gì: từ đâu tới, đã nhận lệnh, đang xử lý. Không trả lời được thì bỏ.
2. **Bắt đầu từ:** CSS. Cần ngắt giữa chừng, vật lý, bố cục đổi chỗ: [motiondivision/motion](../22-motion-design-animation/README.md#ch-motion-ex-framer-motion); dòng thời gian phức tạp: [greensock/GSAP](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026) (đọc giấy phép riêng). Mẫu nhỏ: [Jakubantalik/transitions.dev](../06-ui-ux-design/README.md#ch-transitions-dev).
3. **Làm:** chỉ đổi [`transform` và `opacity`](https://web.dev/articles/animations-guide) → 100–300 ms → vào chậm dần, ra nhanh hơn → bấm liên tục vẫn đúng trạng thái → `will-change` chỉ khi có vấn đề, xong thì gỡ → [bản giảm chuyển động](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html).
4. **Đạt khi:** mượt trên điện thoại tầm thấp; bấm nhanh 10 lần không kẹt; bật giảm chuyển động vẫn hiểu.
5. **Bàn giao:** token thời lượng và nhịp.
6. **Theo dõi:** INP của thao tác có chuyển động.

**Hay hỏng:** mọi thứ hiện dần khi cuộn; chờ chuyển động xong mới bấm được; đổi `height`, `top`.

### 12. Trang cuộn kể chuyện

1. **Chuẩn bị:** câu chuyện đọc được khi tắt hết chuyển động.
2. **Bắt đầu từ:** nội dung HTML thường, thêm chuyển động theo cuộn bằng GSAP với [greensock/gsap-skills](../22-motion-design-animation/README.md#9l-kiểm-ảnh-4-skill-claude-code-làm-animation-threejs-gsap-design-dna-motion-design-ảnh-người-dùng-gửi-đọc-mã-16112026), hoặc CSS theo cuộn ở trình duyệt có hỗ trợ.
3. **Làm:** một ý mỗi đoạn → không cướp cuộn → ghim ngắn → ảnh chuỗi tải theo đoạn → điện thoại dùng bản đơn giản hơn → giữ nút Quay lại và tìm trong trang hoạt động.
4. **Đạt khi:** cuộn nhanh, cuộn ngược, phím mũi tên đều đúng; nội dung chính hiện dưới 2,5 giây.
5. **Bàn giao:** bản tĩnh dự phòng, ngân sách tải.
6. **Theo dõi:** độ sâu cuộn, thoát trên điện thoại.

**Hay hỏng:** 200 MB chuỗi ảnh; làm mượt cuộn gây chóng mặt; nút mua nằm sau 12 màn.

### 13. 3D trên web

1. **Chuẩn bị:** 3D giúp hiểu gì mà ảnh không làm được; giới hạn dung lượng.
2. **Bắt đầu từ:** [mrdoob/three.js](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026), trong React: [pmndrs/react-three-fiber](../22-motion-design-animation/README.md#ch-react-three-fiber); mô hình dựng bằng [blender/blender](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026).
3. **Làm:** nén mô hình và vân → ít lệnh vẽ → giới hạn mật độ điểm ảnh ở 2 → dừng vẽ khi khuất màn → ảnh tĩnh hiện trước → giải phóng bộ nhớ khi rời trang.
4. **Đạt khi:** ≥ 30 khung/giây trên điện thoại tầm trung; máy không nóng sau 5 phút; tắt WebGL vẫn có ảnh.
5. **Bàn giao:** tệp nguồn, giấy phép mô hình, cách nén.
6. **Theo dõi:** lỗi mất ngữ cảnh đồ họa, thiết bị yếu.

**Hay hỏng:** mô hình 80 MB; bóng đổ thời gian thực khi nướng sẵn được; không có lối đi bằng bàn phím.

## Ra lò

### 14. Xuất và kiểm bản cuối

1. **Chuẩn bị:** yêu cầu của nơi đăng.
2. **Bắt đầu từ:** [FFmpeg/FFmpeg](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026) qua [kajisho5/ffmpeg-skill](../19-agentic-video-media/README.md#xlsx-2026-11-23-ffmpeg-skill-kajisho5). Khuyến nghị của YouTube: [MP4, H.264, AAC hoặc Opus 48 kHz, giữ đúng tốc độ khung đã quay; 1080p khoảng 8 Mbps ở 24–30 khung/giây, 12 Mbps ở 48–60](https://support.google.com/youtube/answer/1722171).
3. **Làm:** xuất một bản gốc chất lượng cao → từ đó ra từng tỷ lệ → kiểm máy: thời lượng, khung đen, độ to, tốc độ phụ đề, chớp [không quá 3 lần một giây](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) → xem hết trên điện thoại.
4. **Đạt khi:** mọi kiểm máy xanh **và** một người chưa xem dự án xem hết không thấy lỗi.
5. **Bàn giao:** tệp, ảnh bìa, mô tả, bảng nguồn, lệnh xuất.
6. **Theo dõi:** xem lại sau khi nền tảng nén xong.

**Hay hỏng:** chỉ xem 10 giây đầu; màu bạc vì sai không gian màu; đăng rồi mới thấy lỗi chính tả.

### 15. Sản xuất hàng loạt

1. **Chuẩn bị:** 3 video làm tay đã đạt; phần nào cố định, phần nào đổi.
2. **Bắt đầu từ:** mẫu bằng mã ở mục 2 với bảng dữ liệu; tham khảo [harry0703/MoneyPrinterTurbo](../19-agentic-video-media/README.md#ch-moneyprinterturbo) và [OpenMontageInc/OpenMontage](../19-agentic-video-media/README.md#anhkysuai-2026-11-23-identity-openmontage).
3. **Làm:** dữ liệu qua kiểm → dựng thử với chữ ngắn nhất, dài nhất → hàng đợi có thử lại → kiểm máy từng tệp → người xem mẫu ngẫu nhiên → chỉ đăng bản đã duyệt.
4. **Đạt khi:** 50 video không lỗi kiểm máy; mẫu 10% người duyệt đạt; chạy lại không đăng trùng.
5. **Bàn giao:** mẫu, lược đồ dữ liệu, bảng chi phí.
6. **Theo dõi:** tỷ lệ hỏng, hiệu quả từng mẫu, cảnh báo nội dung lặp của nền tảng.

**Hay hỏng:** 100 video giống nhau không ai xem; tự đăng không duyệt; chi phí giấy phép dựng tự động bị quên (Remotion [tính riêng cho dây chuyền tự động](https://www.remotion.dev/docs/license/pricing.md)).

**Cần người quyết:** đăng công khai, tuân thủ quy định nền tảng.

## Nguồn và giới hạn

YouTube, Netflix, W3C, web.dev, Remotion, C2PA và EBU đọc ngày 27/12/2026. Trang giấy phép của GSAP không mở được, nên phải tự đọc trước khi dùng thương mại. Mức −14 LUFS và 1,15 lần là đề xuất. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo. Chi tiết công cụ: [mục 19](../19-agentic-video-media/README.md), [mục 22](../22-motion-design-animation/README.md).
