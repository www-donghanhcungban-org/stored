# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [elevenlabs/skills](https://github.com/elevenlabs/skills) `0b96c47` | `speech-to-text` (cùng `transcription-options`, `realtime-commit-strategies`), `text-to-speech` (cùng `voice-settings`), `voice-changer`, `dubbing`, `speech-engine` | MIT | Từ khóa, tách người, chữ tạm và chữ chốt, tham số theo model, thứ tự lồng tiếng |
| [cursor/plugins](https://github.com/cursor/plugins) `3f7f415` | `grok-voice/skills`: `add-voice`, `add-dictation`, `debug-voice` | MIT (tệp trong `grok-voice`) | Chen ngang, vọng, `AudioContext`, ghép chữ chốt, sửa lỗi bằng nhật ký |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) `90835b2` | `media-use/audio/references`: `tts`, `transcribe`, `transcript-handling`; `remove-background` | Apache-2.0 | Dấu hiệu bản chép hỏng, model chỉ nghe tiếng Anh, tốc độ đọc, lỗ hổng sau khi tách |
| [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) `773a529` | `18-multimodal`: `whisper`, `segment-anything`, `stable-diffusion` cùng `troubleshooting` | MIT | Bộ nhớ theo cỡ model, lời nhắc cho SAM, lỗi diffusers |
| [MieMieeeee/comfyui-agent-skill](https://github.com/MieMieeeee/comfyui-agent-skill) `0aff376` | `SKILL.md`, `prompt_enhancement/text_to_speech`, `image_to_image` | Apache-2.0 | Dạng luồng API, kiểm trước khi chạy, tách chỉ dẫn khỏi lời đọc |
| [huggingface/skills](https://github.com/huggingface/skills) `a369959` | `huggingface-vision-trainer`: `SKILL.md`, `reliability_principles`, `dataset_inspector.py`, phần dọn dữ liệu của `object_detection_training.py` | Apache-2.0 | Khuôn hộp, cờ bắt buộc, model khởi đầu, việc bỏ ảnh trống |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) `e4e38c1` | `generate-image` | MIT | Tham số theo model, gửi lại khi chưa biết kết quả |
| [opengeos/geoai-skills](https://github.com/opengeos/geoai-skills) `1f0727c` | `detect-objects` | MIT | Đối chiếu bước kiểm sau khi phát hiện |

VieNeu-TTS, PhoWhisper, giấy phép FLUX.2 và Ultralytics, mức 2–4 tuần chạy song song: từ trang [giọng nói, ảnh, thị giác theo 13 loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/03-giong-noi-hinh-anh-chi-tiet.md) và mục 14, 18 của kho.

## Chỗ các nguồn nói khác nhau

- **faster-whisper có dùng trực tiếp được không.** Skill Whisper của Orchestra vừa giới thiệu nó cho luồng trực tiếp vừa ghi Whisper không hợp với thời gian thực. Chọn: chỉ chép tệp; chữ hiện lúc đang nói dùng máy khác.
- **Chép lời đã làm sạch hay giữ nguyên.** ElevenLabs và xAI cho bỏ tiếng ậm ừ; làm video thì cần chúng để biết chỗ cắt. Chọn theo đích: đọc thì bỏ, dựng thì giữ.
- **Ảnh đen trong diffusers.** Orchestra nêu cả cách tắt bộ lọc an toàn. Chọn chạy VAE ở fp32 trước, vì cách kia giấu triệu chứng và bỏ một lớp bảo vệ.
- **Cú pháp trọng số `(từ:1.5)`.** Orchestra viết như diffusers hiểu được. Chọn coi là cú pháp của giao diện; cần trọng số thì dùng thư viện riêng.
- **Bộ phát hiện khởi đầu.** Trang của kho nhắc Ultralytics trước; Hugging Face dùng D-FINE. Chọn D-FINE vì giấy phép AGPL của Ultralytics vướng sản phẩm đóng.

## Đính chính so với nguồn

Đối chiếu ngày 27/12/2026 với trang của từng dự án:

- comfyui-agent-skill đưa `qwen3_tts_clone` làm đường nhân bản giọng mà không nhắc ngôn ngữ. README của Qwen3-TTS liệt kê 10 thứ tiếng, không có tiếng Việt; bảng model của F5-TTS cũng không, và bản gốc là CC BY-NC 4.0.
- WhisperX tự tải `nguyenvulebinh/wav2vec2-base-vi-vlsp2020` để căn từ tiếng Việt; trang model ghi CC BY-NC 4.0.
- VieNeu-TTS: README ghi mẫu 3–8 giây, cắt còn tối đa 8 giây; v3 Turbo là bản mở mới nhất, v4 đóng.

## Đã tự thử và giới hạn

- `scripts/doi_chieu_loi.py`: các ca tự kiểm và một tệp mẫu bốn câu.
- Pillow 13: mất hướng EXIF khi lưu lại, màu ẩn hiện ra khi `convert("RGB")`.
- Chưa chạy model nghe, đọc, vẽ, phát hiện nào. Không có so sánh chất lượng tiếng Việt giữa các model: phải tự chấm trên mẫu của bạn.
- Giá, tên model, giới hạn của dịch vụ đổi nhanh; đọc lại trang của nhà cung cấp trước khi dùng.
