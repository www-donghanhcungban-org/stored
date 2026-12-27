# 03 · Giọng nói, ảnh và thị giác máy theo từng loại việc

Hạng mục `speech` cùng `image-gen`, `computer-vision` tách thành 13 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung và câu giao việc nằm ở [trang nhóm 03](03-giong-noi-hinh-anh.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Kho chưa so sánh các model này với nhau. Giấy phép của **trọng số** thường khác giấy phép của mã, kiểm cả hai.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Nghe | [1 Chép lời từ tệp](#1-chép-lời-từ-tệp-ghi-âm) · [2 Tách người nói, biên bản](#2-tách-người-nói-và-làm-biên-bản) · [3 Gõ bằng giọng](#3-gõ-bằng-giọng-và-chép-trực-tiếp) |
| Nói | [4 Đọc văn bản](#4-đọc-văn-bản-thành-tiếng) · [5 Nhân bản giọng](#5-nhân-bản-giọng) · [6 Trợ lý thoại](#6-trợ-lý-thoại-trực-tiếp) · [7 Xử lý âm thanh](#7-tách-lọc-và-tạo-âm-thanh) |
| Ảnh | [8 Tạo ảnh](#8-tạo-ảnh) · [9 Sửa, phóng to, tách nền](#9-sửa-phóng-to-và-tách-nền) |
| Nhìn | [10 Phát hiện vật thể](#10-phát-hiện-và-đếm-vật-thể) · [11 Kiểm lỗi sản phẩm](#11-kiểm-lỗi-sản-phẩm-bằng-ảnh) · [12 Hỏi đáp trên ảnh](#12-hỏi-đáp-trên-ảnh-bằng-model-đa-phương-thức) · [13 Camera, khuôn mặt](#13-camera-và-khuôn-mặt) |

**Việc đầu tiên của mọi mục:** 50–100 mẫu thật của bạn kèm đáp án. Không có bộ này thì không chọn được model.

## Nghe

### 1. Chép lời từ tệp ghi âm

1. **Chuẩn bị:** 1 giờ ghi âm thật đã chép tay, đủ vùng giọng và mức ồn; danh sách tên riêng.
2. **Bắt đầu từ:** [SYSTRAN/faster-whisper](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026); riêng tiếng Việt thử thêm [VinAIResearch/PhoWhisper](../18-vietnam-community/README.md#ch-phowhisper) và [dangvansam/viet-asr](../14-voice-multimodal/README.md#n2-viet-asr). Cần ứng dụng có giao diện, không viết mã: [chidiwilliams/buzz](../08-awesome-lists-learning/README.md#6c51-ai-ảnh-giọng-nói--deepfake) (bản Windows không ký số nên máy sẽ cảnh báo khi cài).
3. **Làm:** đưa về 16 kHz một kênh → lọc đoạn im lặng bằng [snakers4/silero-vad](../14-voice-multimodal/README.md#5e-voice-reliability), vì Whisper [có thể viết ra chữ không ai nói và lặp câu](https://huggingface.co/openai/whisper-large-v3) → chép → sửa theo bảng tên riêng → chuẩn hóa số, ngày, NFC → đánh dấu chỗ kém tin cậy.
4. **Đạt khi:** tỷ lệ lỗi từ đạt mức đặt trước ở **từng** vùng giọng; số tiền và tên riêng đếm riêng.
5. **Bàn giao:** chữ kèm mốc thời gian, phiên bản model, bộ kiểm.
6. **Theo dõi:** tỷ lệ người phải sửa; từ mới.

**Hay hỏng:** đo bằng giọng phòng thu; đoạn nhạc chờ thành câu bịa; ghi âm khi chưa có đồng ý.

### 2. Tách người nói và làm biên bản

1. **Chuẩn bị:** đồng ý ghi âm; danh sách người dự; mẫu biên bản.
2. **Bắt đầu từ:** micro riêng cho từng người nếu được, tốt hơn mọi model tách. Không được thì [m-bain/whisperX](../14-voice-multimodal/README.md#factory-2026-11-04-whisperx); họp cục bộ trọn gói: [Zackriya-Solutions/meetily](../08-awesome-lists-learning/README.md#6c515-năng-suất-ghi-chú--việc-làm).
3. **Làm:** chép → tách người → gán tên bằng tay → tóm: quyết định, việc cần làm, người, hạn → mỗi ý dẫn về **mốc thời gian** → người chủ trì duyệt.
4. **Đạt khi:** mỗi quyết định bấm về đúng câu đã nói; không việc nào có người hoặc hạn bịa.
5. **Bàn giao:** biên bản đã duyệt, thời hạn xóa ghi âm.
6. **Theo dõi:** việc quá hạn; góp ý sai người nói.

**Hay hỏng:** hai người nói chồng nhau; "sẽ xem xét" thành "đã đồng ý"; ghi âm giữ mãi không xóa.

### 3. Gõ bằng giọng và chép trực tiếp

1. **Chuẩn bị:** chịu trễ bao lâu; chạy tại máy hay gửi đi.
2. **Bắt đầu từ:** gõ bằng giọng: [cjpais/Handy](../14-voice-multimodal/README.md#ch-handy) hoặc [OpenWhispr/openwhispr](../14-voice-multimodal/README.md#ch-openwhispr). Luồng trực tiếp: [k2-fsa/sherpa-onnx](../08-awesome-lists-learning/README.md#6c51-ai-ảnh-giọng-nói--deepfake) hoặc [alphacep/vosk-api](../08-awesome-lists-learning/README.md#6c51-ai-ảnh-giọng-nói--deepfake). Whisper [không sẵn dùng cho chép trực tiếp](https://huggingface.co/openai/whisper-large-v3).
3. **Làm:** hiện chữ tạm rồi chốt → chữ đã chốt không đổi nữa → từ điển riêng → phím bật và dấu hiệu đang nghe → mất mạng vẫn dùng được.
4. **Đạt khi:** p95 từ lúc nói tới lúc hiện dưới mức đặt trước; 8 giờ không tăng bộ nhớ.
5. **Bàn giao:** cấu hình, máy tối thiểu.
6. **Theo dõi:** tỷ lệ phải gõ lại.

**Hay hỏng:** chữ nhảy liên tục; nghe cả khi người dùng tưởng đã tắt; quạt máy kêu vì model quá lớn.

## Nói

### 4. Đọc văn bản thành tiếng

1. **Chuẩn bị:** 30 câu khó: số tiền, ngày, viết tắt, tên nước ngoài, câu hỏi; giọng vùng nào.
2. **Bắt đầu từ:** tiếng Việt: [pnnbao97/VieNeu-TTS](../18-vietnam-community/README.md#ch-vieneu-tts), [nguyenthienhy/F5-TTS-Vietnamese](../18-vietnam-community/README.md#ch-f5-tts-vietnamese) (mã MIT, nhưng trọng số trên Hugging Face là [CC-BY-NC-SA-4.0, cấm dùng thương mại](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice); repo ngừng từ 4/2025). Tiếng Anh nhẹ máy: [hexgrad/kokoro](../14-voice-multimodal/README.md#ch-kokoro-tts). Sách nói: [DrewThomasson/ebook2audiobook](../08-awesome-lists-learning/README.md#6c51-ai-ảnh-giọng-nói--deepfake).
3. **Làm:** **chuẩn hóa văn bản trước**: "1.500.000đ" thành chữ, "TP.HCM", "3/4" → cắt câu theo dấu → tạo → nghe lại bằng cách chép lời ngược rồi so với chữ gốc → chuẩn độ to.
4. **Đạt khi:** 30 câu khó đọc đúng 100% số và tên; nghe mù 20 câu đạt mức đặt trước.
5. **Bàn giao:** luật chuẩn hóa, giọng, giấy phép trọng số.
6. **Theo dõi:** từ đọc sai được báo, thêm vào luật.

**Hay hỏng:** model đẹp ở câu mẫu, nuốt chữ ở câu dài; đọc "2/9" thành "hai phần chín"; giọng nền không cho dùng thương mại.

### 5. Nhân bản giọng

1. **Chuẩn bị:** **đồng ý bằng văn bản** của chủ giọng: dùng vào việc gì, bao lâu, thu hồi thế nào. Không có thì dừng.
2. **Bắt đầu từ:** 10–30 giây thu sạch, thử [OpenBMB/VoxCPM](../14-voice-multimodal/README.md#ch-voxcpm) (có tiếng Việt). Hai công cụ sau không có tiếng Việt, chỉ dùng khi làm tiếng Trung, Anh, Nhật: [index-tts/index-tts](../08-awesome-lists-learning/README.md#6c51-ai-ảnh-giọng-nói--deepfake) (giấy phép riêng của bilibili, đọc trước khi bán), cần giọng tốt hơn thì tinh chỉnh với [RVC-Boss/GPT-SoVITS](../14-voice-multimodal/README.md#ch-gpt-sovits). [fishaudio/fish-speech](../14-voice-multimodal/README.md#ch-fish-audio-s2-pro) giới hạn dùng thương mại.
3. **Làm:** thu nhiều sắc thái → tạo → chủ giọng nghe duyệt → đánh dấu là giọng tổng hợp → giới hạn ai tạo được.
4. **Đạt khi:** chủ giọng đồng ý với bản cụ thể; có nhật ký ai tạo câu gì.
5. **Bàn giao:** thư đồng ý, mẫu giọng cất có khóa, cách xóa.
6. **Theo dõi:** yêu cầu thu hồi, dấu hiệu bị lạm dụng.

**Hay hỏng:** lấy giọng người nổi tiếng trên mạng; mẫu giọng nằm công khai trong repo.

**Cần người quyết:** mọi lần dùng giọng người thật.

### 6. Trợ lý thoại trực tiếp

1. **Chuẩn bị:** việc hẹp (đặt lịch, tra đơn), câu phải chuyển người; đồng ý ghi âm.
2. **Bắt đầu từ:** [livekit/agents](../14-voice-multimodal/README.md#ch-livekit-agents) hoặc [pipecat-ai/pipecat](../14-voice-multimodal/README.md#ch-pipecat) với 3 khâu tách rời: nghe, nghĩ, nói.
3. **Làm:** đo từng khâu → nói dần khi câu đầu có → [phát hiện hết lượt bằng model, dừng nói khi người dùng xen vào](https://docs.livekit.io/agents/build/turns/) → đọc lại số quan trọng để xác nhận → câu chờ khi tra lâu → chuyển người kèm tóm tắt.
4. **Đạt khi:** 50 cuộc thử qua **điện thoại thật** đạt tỷ lệ xong việc; p95 trả lời dưới mức đặt trước; xen ngang được.
5. **Bàn giao:** kịch bản, luật chuyển người, chi phí mỗi phút.
6. **Theo dõi:** cuộc bị cúp, chuyển người, câu hiểu sai.

**Hay hỏng:** thử bằng tai nghe trong phòng yên; cắt lời người già nói chậm; tiếng của chính nó lọt lại vào micro; không nói mình là máy.

### 7. Tách, lọc và tạo âm thanh

1. **Chuẩn bị:** quyền với bản gốc; mục đích.
2. **Bắt đầu từ:** tách giọng và nhạc: [deezer/spleeter](../08-awesome-lists-learning/README.md#6c51-ai-ảnh-giọng-nói--deepfake); phân tích: [librosa/librosa](../22-motion-design-animation/README.md#9m-kiểm-ảnh-20-repo--một-motion-studio-skill-3d-hiệu-ứng-chuyển-động-âm-thanh-xuất-video-ảnh-người-dùng-gửi-đọc-mã-19112026); tạo nhạc: [ACE-Music/ACE-Step-1.5](../14-voice-multimodal/README.md#ch-ace-step-1-5); tạo tiếng theo hình: [hkchengrex/MMAudio](../22-motion-design-animation/README.md#ch-mmaudio) (trọng số cấm dùng thương mại).
3. **Làm:** làm trên bản chép, giữ gốc → lọc từng bước, nghe so A và B cùng độ to → nhạc AI kiểm có giống bài sẵn có không.
4. **Đạt khi:** người nghe không biết trước chọn bản đã xử lý; không có tiếng kim loại.
5. **Bàn giao:** tham số, giấy phép.
6. **Theo dõi:** khiếu nại bản quyền.

**Hay hỏng:** to hơn nên tưởng hay hơn; tách nhạc của người khác để dùng lại.

## Ảnh

### 8. Tạo ảnh

1. **Chuẩn bị:** dùng ở đâu, tỷ lệ, 3 ảnh tham chiếu, điều cấm; giấy phép đầu ra.
2. **Bắt đầu từ:** [Comfy-Org/ComfyUI](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026) khi cần làm lại và kiểm soát; [invoke-ai/InvokeAI](../08-awesome-lists-learning/README.md#6c51-ai-ảnh-giọng-nói--deepfake) dễ dùng hơn; trong mã: [huggingface/diffusers](../08-awesome-lists-learning/README.md#6c51-ai-ảnh-giọng-nói--deepfake). Model: [black-forest-labs/flux2](../14-voice-multimodal/README.md#ch-flux-2), có bản cấm dùng thương mại, đọc giấy phép từng bản.
3. **Làm:** chủ thể, bối cảnh, ánh sáng, góc máy → 8 bản nhỏ → chọn → sửa cục bộ → phóng to → **chữ thêm bằng công cụ thiết kế** → lưu luồng, hạt giống, tham số.
4. **Đạt khi:** đúng đề bài; phóng 200% không thấy tay, chữ, vật lỗi; không giống người thật hay tác phẩm ngoài ý muốn.
5. **Bàn giao:** ảnh, luồng làm lại, ghi chú do AI tạo.
6. **Theo dõi:** tỷ lệ ảnh dùng được, chi phí.

**Hay hỏng:** node ComfyUI lạ là mã chạy trên máy bạn; ảnh sản phẩm khác hàng thật; bộ ảnh mỗi tấm một phong cách.

### 9. Sửa, phóng to và tách nền

1. **Chuẩn bị:** bản gốc, việc cần đổi và việc **không** được đổi.
2. **Bắt đầu từ:** tách nền [danielgatis/rembg](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-rembg) (model mặc định của BRIA [phải mua giấy phép khi dùng thương mại](https://github.com/danielgatis/rembg#readme); chọn model khác bằng `-m` và kiểm giấy phép trọng số của nó); phóng to [upscayl/upscayl](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-upscayl) hoặc [xinntao/Real-ESRGAN](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-real-esrgan); hàng loạt [lovell/sharp](../06-ui-ux-design/README.md#anhkysuai-2026-11-23-sharp), [ImageMagick/ImageMagick](../06-ui-ux-design/README.md#anhkysuai-2026-11-23-imagemagick).
3. **Làm:** thử 20 ảnh khó: tóc, kính, vật trong suốt → chạy lô → máy kiểm cỡ, nền, tệp rỗng → người xem mẫu.
4. **Đạt khi:** mẫu ngẫu nhiên đạt tỷ lệ đặt trước; số tệp vào bằng số tệp ra cộng số lỗi.
5. **Bàn giao:** lệnh, tham số, danh sách lỗi.
6. **Theo dõi:** loại ảnh hay hỏng.

**Hay hỏng:** phóng to **bịa** chi tiết, không dùng cho giấy tờ, y tế, bằng chứng; ghi đè bản gốc; mất hướng xoay.

## Nhìn

### 10. Phát hiện và đếm vật thể

1. **Chuẩn bị:** quy ước gắn nhãn có hình minh họa; giá của bỏ sót và báo nhầm; ảnh từ **đúng** camera sẽ dùng.
2. **Bắt đầu từ:** thử model có sẵn trước khi huấn luyện. [ultralytics/ultralytics](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính) (AGPL-3.0, sản phẩm đóng cần mua giấy phép) hoặc [open-mmlab/mmdetection](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-mmdetection); đếm, theo dõi: [roboflow/supervision](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính).
3. **Làm:** gắn nhãn 200–500 ảnh bằng [cvat-ai/cvat](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính) → chia theo ngày hoặc camera, không chia theo khung → huấn luyện → xem ca sai bằng [voxel51/fiftyone](../24-ai-data-engineering/README.md#n2-fiftyone) → thêm ảnh đúng loại đang sai → chọn ngưỡng theo giá lỗi.
4. **Đạt khi:** bắt đúng và bỏ sót **từng lớp** đạt trên ngày chưa từng thấy; đủ nhanh trên thiết bị thật.
5. **Bàn giao:** model, ngưỡng, quy ước nhãn, giới hạn.
6. **Theo dõi:** ánh sáng, góc máy, mẫu mới; lấy mẫu người kiểm hằng tuần.

**Hay hỏng:** khung kề nhau nằm ở cả hai tập nên điểm ảo; một con số trung bình che lớp hiếm; camera bị xê dịch.

### 11. Kiểm lỗi sản phẩm bằng ảnh

1. **Chuẩn bị:** tiêu chuẩn lỗi có ảnh giới hạn; hệ thống đo hiện tại của người.
2. **Bắt đầu từ:** **ánh sáng và gá đặt**; lỗi phải nhìn thấy được trên ảnh. Nhiều việc chỉ cần [opencv/opencv](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính) với luật.
3. **Làm:** đo kích thước thì hiệu chuẩn → ít ảnh lỗi thì học từ hàng tốt và báo khác thường → chạy song song với người 2–4 tuần → vùng nghi ngờ đẩy cho người → ghi mọi ảnh.
4. **Đạt khi:** số lỗi lọt không cao hơn người trên cùng lô đã kiểm kỹ; tỷ lệ loại nhầm chấp nhận được; kịp nhịp chuyền.
5. **Bàn giao:** mẫu chuẩn kiểm đầu ca, cách dừng, cách về kiểm tay.
6. **Theo dõi:** mẫu chuẩn mỗi ca, xu hướng loại nhầm, bẩn ống kính.

**Hay hỏng:** mua model trước khi chỉnh đèn; chỉ có 5 ảnh lỗi thật; đổi nguyên liệu mà không kiểm lại. Đo lường và năng lực hệ thống đo: [nhóm 14](14-ky-thuat-cong-nghiep.md).

**Cần người quyết:** bỏ kiểm tay ở đặc tính an toàn.

### 12. Hỏi đáp trên ảnh bằng model đa phương thức

1. **Chuẩn bị:** 50 ảnh kèm câu hỏi và đáp án; dữ liệu có được gửi ra ngoài không.
2. **Bắt đầu từ:** tự chạy: [QwenLM/Qwen3-VL](../14-voice-multimodal/README.md#ch-qwen3-vl).
3. **Làm:** hỏi hẹp, đầu ra đúng khuôn → cho phép "không thấy rõ" → số đo, đếm nhiều thì dùng công cụ khác → cắt vùng quan trọng thay vì gửi cả ảnh lớn → số quan trọng thì đối chiếu cách thứ hai.
4. **Đạt khi:** đúng trên 50 ảnh ở mức cần; ảnh mờ thì nói không rõ.
5. **Bàn giao:** lời nhắc, bộ ảnh, phiên bản.
6. **Theo dõi:** câu bị người sửa; chi phí mỗi ảnh.

**Hay hỏng:** đếm 40 vật và tin kết quả; đọc đồng hồ, bản vẽ sai mà rất tự tin; chữ trong ảnh có thể là lệnh tiêm.

### 13. Camera và khuôn mặt

1. **Chuẩn bị:** mục đích, căn cứ pháp lý, biển báo, ai xem, giữ bao lâu.
2. **Bắt đầu từ:** hỏi có cách không nhận diện người không: thẻ, đếm ẩn danh. Camera an ninh tự đặt: [blakeblackshear/frigate](../08-awesome-lists-learning/README.md#6c526-tự-host--nhà-thông-minh).
3. **Làm:** xử lý tại chỗ → chỉ lưu sự kiện → che vùng không liên quan → khuôn mặt thì có đường thay thế cho người không đồng ý, đo sai số theo nhóm người, có kiểm người sống thật.
4. **Đạt khi:** xóa đúng hạn đã kiểm; người bị nhận nhầm có đường khiếu nại; không ai ngoài danh sách xem được.
5. **Bàn giao:** bảng dữ liệu, thời hạn, nhật ký truy cập.
6. **Theo dõi:** lượt xem bất thường, sai số theo nhóm.

**Hay hỏng:** camera mở ra Internet với mật khẩu mặc định; dùng dữ liệu cho mục đích khác lúc xin phép.

**Cần người quyết:** mọi việc nhận diện người; hỏi luật sư, vì dữ liệu sinh trắc thường được bảo vệ chặt hơn.

## Nguồn và giới hạn

Trang model Whisper, F5-TTS-Vietnamese-ViVoice, README của rembg và tài liệu LiveKit đọc ngày 27/12/2026. Phần lớn ngưỡng phải tự đặt theo giá của lỗi trong việc của bạn. Các mốc 30 câu, 200–500 ảnh, 2–4 tuần là đề xuất. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo. Chi tiết công cụ: [mục 14](../14-voice-multimodal/README.md).
