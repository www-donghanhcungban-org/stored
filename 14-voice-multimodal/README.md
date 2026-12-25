# 14 · Voice Agents, Speech & Multimodal (Vision, Image Generation)

> Agent giọng nói thời gian thực, STT/TTS mã mở, model thị giác-ngôn ngữ và công cụ sinh ảnh. Số sao ước lượng giữa–cuối 2026.

## 1. Framework voice agent realtime

| Dự án | Repo | License | ★ | Định vị | Ghi chú |
|---|---|---|---|---|---|
| **Pipecat** (Daily) | pipecat-ai/pipecat | BSD-2 | ~15–16k | Pipeline Python cho voice/multimodal agent | Mặc định tốt cho backend Python |
| **LiveKit Agents** | livekit/agents | Apache-2.0 (model turn-detection license riêng) | ~11–15k | WebRTC, telephony, nhiều client SDK | Cloud tùy chọn |
| **TEN Framework** | TEN-framework/ten-framework | Apache-2.0 | ~11k | Realtime multimodal agent, Agora | |
| Vocode | vocodedev/vocode-core | MIT | ~4k | Ngừng cập nhật cuối 2024 | Legacy |
| OpenAI Realtime API / Gemini Live / Anthropic voice | (đóng) | – | – | Speech-to-speech end-to-end | |
| Dograh, Vapi, Retell | – | – | – | Nền tảng thương mại | |

## 2. Speech-to-text (STT)

| Dự án | Repo | Ghi chú |
|---|---|---|
| **Whisper** | openai/whisper | Model STT mở phổ biến nhất (MIT) |
| **faster-whisper** | SYSTRAN/faster-whisper | CTranslate2, nhanh 4× |
| **whisper.cpp** | ggml-org/whisper.cpp | C/C++, edge/Apple Silicon |
| WhisperX, Deepgram/AssemblyAI (đóng) | – | Diarization / cloud |

## 3. Text-to-speech (TTS)

| Model | License | Thế mạnh | Hạn chế |
|---|---|---|---|
| **Kokoro (82M)** | Apache-2.0 | Nhẹ, nhanh, Elo ~1060 (8/2026) | Không clone giọng, voicepack cố định |
| **Chatterbox** (Resemble) | MIT | Zero-shot clone ~5s audio, 23 ngôn ngữ, Elo ~1020 | Watermark output |
| **F5-TTS** | Code MIT / weights CC-BY-NC | Clone chất lượng cao | Không thương mại hóa weights |
| **Audio8 TTS** 0.6B / 0.1B (Edge0) | 0.6B: Apache-2.0 · 0.1B: **Audio8 Community License** (trần doanh thu US$2M) | Clone zero-shot, 11 ngôn ngữ, ONNX INT4 chạy CPU ~1 GiB, adapter SGLang Omni; xem §3b | Preview, không watermark, chưa có đánh giá độc lập |
| **Fish Audio S2 Pro** | Fish Audio Research License (cấm thương mại nếu không có hợp đồng) | DualAR 4,6B, kiến trúc gốc mà Audio8 dựa theo | "Open weights, not open source" (chính Fish Audio nói) |
| CosyVoice3 (Alibaba), VoxCPM2 (OpenBMB), Higgs Audio v2 (Boson AI) | xem model card từng bản | Mốc so sánh trong bảng benchmark của Audio8 (1,5B / 2,3B / 4,7B) | License VoxCPM2/Higgs **chưa xác minh** trong kho |
| Fish Speech (bản cũ), Orpheus, Coqui XTTS (ngừng) | – | | |

### 3b. Case study: Audio8 TTS (Edge0-AI) – TTS clone giọng cỡ nhỏ (link từ người dùng, 2026-10-12)

> Nguồn: https://github.com/edge0-ai/audio8_tts. Đã clone đầy đủ lịch sử (73 commit): README, NOTICE, LICENSE, `audio8_tts_*.py`, `onnx_runtime*/`, `sglang_omni/`. Cùng với đó là model card Hugging Face (0.6B, 0.1B), các bản port của bên thứ ba và các bài viết bên ngoài.

| Thuộc tính | Giá trị (đọc 2026-10-12) |
|---|---|
| Repo / tên | `Edge0-AI/Audio8_TTS` (1,6k★, 161 fork, 8 issue + 1 PR mở). README vẫn trỏ badge và star-history về `Audio8-AI/Audio8_TTS`; trên Hugging Face, model nằm ở `Edge0/…`, `Audio8/…`, lệnh cài lại ghi `AutoArk-AI/…` → **3 tên tổ chức** cho cùng một dự án. Email commit thuộc domain `autoark.ai` |
| Tuổi | Commit đầu 27/7/2026, cuối 1/9/2026; 0.1B ra 19/8/2026 |
| Lịch sử commit | Một phần commit có tác giả `Your Name <you@example.com>`, `root@pytorch-training-…svc.cluster.local` và `Codex <codex@localhost>`; một PR huấn luyện 0.1B bị revert ngay trong ngày → quy trình phát hành còn non |
| Mã nguồn | ~2,6k dòng Python: infer, chuẩn bị codec, SFT (`torchrun`), runtime ONNX (CLI + web/HTTP + giọng đăng ký sẵn), adapter SGLang Omni (API `/v1/audio/speech` kiểu OpenAI, SSE streaming) |
| Kiến trúc | **DualAR** theo Fish Audio S2 Pro: slow AR 24 lớp (1 token ngữ nghĩa mỗi frame) + fast AR 4 lớp (10 codebook × 4.096); codec 44,1 kHz (~21,5 frame/s) đóng gói trong checkpoint; 601M tham số không kể codec. Bản 0.1B thay slow AR bằng **Falcon-H1** (lai Mamba2 + attention): main ~170M + codec decoder ~120M (HF ghi 0.2B) |
| Triển khai | GPU: SGLang Omni, RTF 0,116, p50 0,691 s trên 1×H20 (tác giả tự đo). CPU: ONNX INT4 ~1 GiB trên Apple M2. Cộng đồng đã port sang audio.cpp, Core AI (coreai-model-zoo #47) và có API trên DeepInfra |
| Benchmark (tự công bố) | Seed-TTS EN WER **1,506** (tốt nhất bảng), ZH CER 0,950; nhưng **SIM** (độ giống giọng) thấp nhất bảng (63,2 so với 72–75 của CosyVoice3/VoxCPM2), hard-ZH CER 11,5 kém hẳn CosyVoice3 (5,83). Tác giả tự ghi: normalizer khác nhau nên chỉ là "reference comparisons" |

**Mâu thuẫn và rủi ro**

- **License:** README và NOTICE ghi "Code and model weights in this repository are released under Apache 2.0", nhưng weights **0.1B** trên Hugging Face dùng *Audio8 Community License v1.0*: miễn phí cho phi thương mại và cho đơn vị doanh thu dưới **US$2M/năm** (tính cả công ty mẹ/con), trên mức đó phải mua license. Kiến trúc lấy cảm hứng từ Fish S2 Pro, mà weights Fish dùng Research License cấm thương mại. Audio8 chỉ ghi "inspired by"; kho chưa kiểm được codec bundled có nguồn gốc từ đâu **(chưa xác minh)**.
- **Lạm dụng:** clone giọng zero-shot nhưng **không có watermark**, chỉ khuyến nghị xin đồng ý và công bố là audio tổng hợp. Chatterbox (§3) watermark output; nên tự thêm watermark hoặc log nguồn khi đưa vào sản phẩm.
- **Chất lượng:** câu vào nên ≤150 ký tự; transcript tham chiếu phải khớp audio; Transformers 5.x sinh code toàn 0; một bài nghe thử không chính thức chê "okay, robotic"; bản port audio.cpp ghi đường clone 0.6B chưa được đánh giá bằng ASR.
- **Tiếng Việt: không hỗ trợ** (11 ngôn ngữ khuyến nghị không có vi). Cho tiếng Việt xem mục 18 (ViGen…).

**Bài học:** (1) tách **slow AR ngữ nghĩa / fast AR codebook** giúp model nhỏ vẫn đạt WER thấp, nhưng độ giống giọng (SIM) là thứ mất đi khi thu nhỏ → luôn đọc cả WER **lẫn** SIM; (2) gói kèm runtime ONNX INT4 + giọng đăng ký sẵn là mẫu tốt để chạy TTS offline trên CPU cho voice agent (Pipecat/LiveKit §1, Personal Jarvis mục 01 §3c); (3) kiểm tra license **theo từng checkpoint**, không theo README.

## 4. Vision-language model (VLM) mã mở

| Model | Repo | ★ | Ghi chú |
|---|---|---|---|
| **Qwen3-VL** (Alibaba) | QwenLM/Qwen3-VL | ~20k | Apache-2.0; 2B/7B, 72B sắp mở |
| LLaVA-NeXT / LLaVA-OneVision-2 | LLaVA-VL/LLaVA-NeXT · EvolvingLMMs-Lab/LLaVA-OneVision-2 | ~4.7k / ~1.2k | Framework huấn luyện mở (4/2026) |
| InternVL | OpenGVLab/InternVL | – | |
| Gemma 3 / Llama 4 / Pixtral | – | – | Open-weight đa phương thức |

## 5. Sinh ảnh / video

| Công cụ | Repo | ★ | Trạng thái |
|---|---|---|---|
| **ComfyUI** | comfyanonymous/ComfyUI | ~122–136k | Node-based, hỗ trợ model mới nhanh nhất (Flux, video); **đã thắng** |
| AUTOMATIC1111 WebUI | AUTOMATIC1111/stable-diffusion-webui | ~164k | Release cuối v1.10.1 (7/2024), dừng phát triển |
| Forge / Forge Neo | lllyasviel/stable-diffusion-webui-forge | – | Khuyến nghị thay A1111 |
| Fooocus | lllyasviel/Fooocus | ~53k | LTS, chỉ sửa lỗi |
| Flux (Black Forest Labs), SDXL, Wan/HunyuanVideo | – | – | Model |
| **Wan 2.2 / LTX-2** | Wan-Video/Wan2.2 · Lightricks/LTX-2 | – | Model video mở X-Studio chọn cho xưởng video (mục 23 §3.2); OpenMontage bundle Wan (mục 19) |

### 5b. 3D & tài liệu (từ repo của chủ kho, mục 23)

- **Ảnh/văn bản → 3D** (research `design-os-3d-blender`, 28/7/2026, gắn `[UNVERIFIED]`): Microsoft **TRELLIS.2** (MIT, PBR native), TripoSG/SR/SF, Direct3D-S2, Step1X-3D, **Hunyuan3D 2.1** (license hạn chế lãnh thổ EU/UK/KR, kể cả output), PartCrafter, HoloPart, **UniRig**/MagicArticulate (rigging); marketplace in 3D.
- **Agent điều khiển Blender**: `ahujasid/blender-mcp` (~24,6k★ theo docs nội bộ) hoặc headless `blender -b -P`; mẫu sentinel `AGENT_OK/AGENT_FAIL` + verify ladder rẻ→đắt (assert số → preview 0,2s → render) vì exit code của Blender sai cả hai chiều.
- **Scan tài liệu di động** (X-Scanner, Flutter): OpenCV edge detection + perspective warp, OCR on-device (ML Kit) — `docs/research/2026-10-11-scanner-product-suggestions.md`.

## 5c. Nâng cấp 31/10/2026: rà repo lớn

> Cách làm: đọc lại sao, license, trạng thái của 17 repo GitHub đã có trong mục 14 (GitHub API, 31/10/2026). Tìm repo còn thiếu bằng 12 truy vấn GitHub search (`text to speech`, `tts`, `speech recognition`, `voice agent`, topic `text-to-speech`/`speech-recognition`/`multimodal`, `vision language model`, `image generation`, `ocr`, và `created:>2025-10-01` cho repo mới). Lọc bỏ repo đã có trong `data/projects.json`, chọn **6 repo**, clone `--filter=blob:none` rồi đọc LICENSE, README, manifest, CI, file telemetry và host mạng trong mã. **Không cài, không chạy script của repo.** Số liệu đọc 31/10/2026.

### 5c.1 Trạng thái repo cũ

| Repo | Thay đổi | Hệ quả |
|---|---|---|
| `hexgrad/kokoro` | Push cuối **6/8/2025** (9,8k★) | Repo code đứng yên hơn 1 năm; model Kokoro-82M vẫn được dùng qua wrapper như `remsky/Kokoro-FastAPI` (5,6k★, push 31/10/2026) và backend của LocalAI |
| `QwenLM/Qwen3-VL` | Push cuối **30/1/2026** | Dòng "72B sắp mở" ở §4 không còn cập nhật; theo dõi model card Hugging Face thay vì repo |
| `AUTOMATIC1111/stable-diffusion-webui` | Push cuối 2/3/2026, 165,2k★ | Đúng như §5 ghi "dừng phát triển" |
| `lllyasviel/Fooocus` | Push cuối 1/12/2025 | Hết giai đoạn LTS trên thực tế |
| `black-forest-labs/flux2` | Push cuối 12/3/2026 (2,8k★) | Repo tham chiếu, ít cập nhật |
| `Comfy-Org/ComfyUI` | **144,4k★** (bảng §5 ghi ~122–136k, repo cũ `comfyanonymous/ComfyUI`) | Đã chuyển sang tổ chức Comfy-Org; cập nhật tên repo |
| `Edge0-AI/Audio8_TTS` | 1,6k → **2,1k** | Hồ sơ §3b vẫn đúng |
| `openai/whisper` · `ggml-org/whisper.cpp` · `SYSTRAN/faster-whisper` | 111,7k · 54,8k · 26,4k | Catalog bổ sung sao còn thiếu |
| `resemble-ai/chatterbox` | 27,5k, push cuối 21/7/2026 | Hơn 3 tháng không push |
| `TEN-framework/ten-framework` · `fishaudio/fish-speech` | GitHub báo `NOASSERTION` | Không đổi license: TEN có điều khoản bổ sung trên Apache-2.0 **(chưa xác minh)**, Fish dùng Research License (đã ghi §3) |
| VoxCPM2 (§3) | License "chưa xác minh" | Nay đã đọc: **Apache-2.0 cho cả code và weights** theo README và LICENSE của `OpenBMB/VoxCPM` (xem dưới) |

### 5c.2 Bảng nhanh 6 repo mới

| Repo | Nhóm | ★ · license | Commit cuối | Một dòng | Cờ |
|---|---|---|---|---|---|
| `debpalash/VoiceStudio` | App giọng nói | 96,8k · **AGPL-3.0 + CLA** | 1/11/2026 | Clone, thiết kế giọng, lồng tiếng video, đọc chính tả; desktop + mobile | Sao tăng bất thường; bán license thương mại |
| `jamiepine/voicebox` | App giọng nói | 59,1k · MIT | 7/10/2026 | "ElevenLabs + WisprFlow" chạy local, 8 engine TTS, MCP `voicebox_speak` | Bảo trì bằng agent Capy; không có bản Linux dựng sẵn |
| `microsoft/VibeVoice` | ASR + TTS | 55,1k · MIT | 8/10/2026 | ASR 60 phút một lượt (ai nói, lúc nào), streaming ASR, TTS realtime 0,5B | Code TTS dài từng bị gỡ vì lạm dụng; không CI |
| `RVC-Boss/GPT-SoVITS` | Clone giọng | 64,4k · MIT | 31/10/2026 | Huấn luyện TTS từ ~1 phút giọng, WebUI | Tag cuối 6/6/2025; nhịp chậm |
| `OpenBMB/VoxCPM` | TTS | 40,9k · Apache-2.0 | 8/10/2026 | VoxCPM2 2B, 30 ngôn ngữ **có tiếng Việt**, 48 kHz, thiết kế giọng | Benchmark tự công bố |
| `cjpais/Handy` | STT desktop | 35,9k · MIT | 27/10/2026 | Giữ phím, nói, chữ dán vào app đang mở; Whisper/Parakeet offline | Tải model từ `blob.handy.computer` |

### 5c.3 Hồ sơ ngắn

- **VoiceStudio.** Repo tạo 10/4/2026; trong ~7 tháng có 6.378 commit, 155 tác giả, **40% commit có trailer Claude**, 96,8k★: tốc độ tăng sao này cao bất thường so với mọi repo TTS khác trong đợt **(chưa xác minh nguồn sao)**. Biến môi trường còn tên cũ `OMNIVOICE_*`, submodule `omnivoice-gallery`. `LICENSE-NOTICE.md`: AGPL-3.0, người đóng góp ký CLA trao quyền cho Yupcha Softwares Private Limited, công ty bán license thương mại và bản Pro. Telemetry PostHog có trong mã (`backend/core/analytics.py`), **tắt mặc định**, chỉ gửi trường trong allowlist, không gửi traceback ✅; tắt cứng bằng `OMNIVOICE_ANALYTICS_DISABLED=1`. Có workflow `scam-guard` tự xoá các bình luận dụ dán lệnh `irm … | iex` trong issue. Cài theo README là `curl -fsSL https://voicestudio.sh/install | sh` (chạy script từ xa).
- **Voicebox.** Tauri + Python backend, 813 commit từ 25/1/2026, tag cuối v0.5.0 (25/4/2026). README ghi dự án được "Capy Captain" (agent của capy.ai, nhà tài trợ) điều phối hằng ngày: một repo lớn bảo trì chủ yếu bằng agent. 8 engine TTS (Qwen3-TTS, LuxTTS, Chatterbox, HumeAI TADA, Kokoro…), Whisper cho đọc chính tả, MCP server cho agent nói bằng giọng đã clone. Có `RESPONSIBLE_USE.md` nhưng không có watermark trong mã **(chưa xác minh hết engine)**. Cài: tải DMG/MSI hoặc `docker compose up`.
- **VibeVoice (Microsoft).** 161 commit, không có workflow CI. Ghi chú 5/9/2025 trong README: code TTS dài (1,5B) bị **gỡ vì bị dùng sai mục đích**, Playground để "Disabled". Từ 2026 dự án chuyển sang ASR: VibeVoice-ASR 7B (60 phút một lượt, hơn 50 ngôn ngữ, hotword), bản streaming (9/2026), bản BitNet chạy CPU qua `microsoft/VibeASR.cpp`. Commit 7/10/2026 "Remove remote audio URL fetching from streaming ASR" bỏ khả năng tải URL từ xa. Cài: `pip install -e .` từ clone hoặc qua Transformers (`microsoft/VibeVoice-ASR-HF`).
- **GPT-SoVITS.** 1.066 commit, MIT, chủ yếu một tác giả (621 commit). Bản mới nhất v2Pro (6/6/2025); chỉ 20 commit từ 1/7/2026. `install.sh` tải model từ Hugging Face hoặc ModelScope; README hỗ trợ zh/en/ja/ko/yue, **không có tiếng Việt**. Không có CI kiểm thử, chỉ build Windows và Docker. Cài: `bash install.sh --device CU128 --source HF`.
- **VoxCPM (OpenBMB).** 182 commit, Apache-2.0; README nói rõ **weights và code đều Apache-2.0, dùng thương mại được** ✅ (khác Fish S2 Pro, F5-TTS weights ở §3). VoxCPM2: 2B, 30 ngôn ngữ trong đó có tiếng Việt, 48 kHz, voice design. Bảng benchmark là tự đo. Phục vụ nhanh qua `nano-vllm-voxcpm`. Đây là ứng viên TTS clone giọng tiếng Việt có license thoáng nhất trong kho, nên đánh giá cùng mục 18 (VieNeu-TTS). Cài: `pip install voxcpm`.
- **Handy.** Tauri (Rust + React), 902 commit, 178 tác giả, 9 workflow (có Playwright). STT hoàn toàn offline sau khi tải model (Whisper, Parakeet V3), VAD Silero. Mạng: model tải từ `blob.handy.computer`, cập nhật từ GitHub Releases; xử lý hậu kỳ bằng LLM là tuỳ chọn và gọi OpenAI/OpenRouter. Không thấy telemetry. Cài: `brew install --cask handy` (cask cộng đồng) hoặc tải từ Releases.

Đã cân nhắc nhưng chưa thêm: `k2-fsa/OmniVoice` (16,1k, TTS 600+ ngôn ngữ, tạo 3/2026), `index-tts/index-tts` (24,8k, `NOASSERTION`), `m-bain/whisperX` (25,0k), `modelscope/FunASR` (20,9k), `k2-fsa/sherpa-onnx` (15,6k), `KittenML/KittenTTS` (16,7k), `kyutai-labs/pocket-tts` (10,2k), `QwenLM/Qwen3-TTS` (14,1k, push cuối 17/3/2026), `livekit/livekit` (22,0k), `supertone-oss-archive/supertonic` (13,8k, **đã archive**).

### 5c.4 Mẫu chung rút ra

1. **Weights mới là chỗ quyết định license.** VoxCPM ghi rõ weights Apache-2.0; ngược lại F5-TTS, Fish, Audio8 0.1B (§3, §3b) tách license weights. Luôn kiểm model card từng checkpoint.
2. **Clone giọng kéo theo trách nhiệm**: Microsoft gỡ hẳn code TTS; Voicebox, VoiceStudio chỉ có văn bản "responsible use". Sản phẩm dùng clone giọng nên tự thêm watermark hoặc nhật ký nguồn.
3. **App voice local vẫn có đường mạng**: tải model từ CDN riêng (Handy), PostHog tuỳ chọn (VoiceStudio), LLM cloud cho hậu kỳ (Handy, Voicebox). Telemetry tắt mặc định kèm allowlist trường như VoiceStudio là mẫu tốt.
4. **Repo lớn được bảo trì bằng agent** đã thành phổ biến (VoiceStudio 40% commit có Claude, Voicebox do Capy điều phối). Số commit cao không còn là thước đo công sức con người.
5. **Cài bằng `curl … | sh`** vẫn là đường chính ở app desktop (VoiceStudio); scam-guard của VoiceStudio cho thấy lệnh dán vào shell cũng là kênh phát tán malware.

**Nguồn §5c:** GitHub search API 31/10/2026 (12 truy vấn + `repo:` cho 17 repo cũ và 6 repo mới) · clone `--filter=blob:none`, đọc: VoiceStudio (LICENSE, LICENSE-NOTICE.md, README.md, backend/core/analytics.py, .gitmodules, .github/workflows/scam-guard.yml), voicebox (LICENSE, README.md, RESPONSIBLE_USE.md, backend/, app/src/), VibeVoice (LICENSE, README.md, lịch sử commit), GPT-SoVITS (LICENSE, README.md, install.sh), VoxCPM (LICENSE, README.md, pyproject.toml), Handy (LICENSE, README.md, src-tauri/src/, src-tauri/tauri.conf.json) · https://github.com/debpalash/VoiceStudio · https://github.com/jamiepine/voicebox · https://github.com/microsoft/VibeVoice · https://github.com/RVC-Boss/GPT-SoVITS · https://github.com/OpenBMB/VoxCPM · https://github.com/cjpais/Handy · https://huggingface.co/openbmb/VoxCPM2

## 5d. Nâng trần 2/11/2026: đo chất lượng giọng nói (WER, MOS, eval voice agent) và watermark (yêu cầu người dùng)

> Mục 14 đã có framework, model STT/TTS và app giọng nói, nhưng chưa có công cụ nào để **đo** chúng. Đợt này thêm lớp đo và lớp gắn nhãn đầu ra. Số liệu đọc bằng GitHub search API ngày 2/11/2026. Clone `--depth 1 --filter=blob:none` 7 repo, đọc LICENSE, README, `pyproject.toml`, `.env.example` và file chính. **Không cài, không chạy.**

### 5d.1 Trần hiện tại

- Chọn model theo **benchmark tự công bố**: Elo của Kokoro/Chatterbox (§3), bảng của Audio8 (§3b), VoxCPM (§5c). Kho chưa có công cụ nào để dự án tự đo lại trên dữ liệu của mình, nhất là tiếng Việt.
- STT chưa có cổng **WER/CER**, TTS chưa có điểm **MOS** tự động, voice agent (Pipecat, LiveKit §1) chưa có eval hội thoại nhiều lượt.
- §5c.4 khuyên "tự thêm watermark" cho clone giọng nhưng chưa chỉ công cụ nào. Chỉ Chatterbox có watermark sẵn (§3).

### 5d.2 Bảng repo mới

| Repo | Lớp | ★ · license (2/11/2026) | Commit cuối | Vì sao nâng trần | Rủi ro |
|---|---|---|---|---|---|
| `jitsi/jiwer` | Cổng máy (STT) | 942 · Apache-2.0 | 16/4/2026 | Thư viện Python chuẩn để tính WER, MER, WIL, WIP, CER bằng RapidFuzz; v4.0.0. Đủ nhỏ để chạy trong CI trên bộ audio mẫu của dự án | Kết quả phụ thuộc bước chuẩn hoá văn bản (dấu, số, viết hoa). Với tiếng Việt phải tự định nghĩa và ghi rõ chuẩn hoá thanh điệu và số |
| `huggingface/open_asr_leaderboard` | Chuẩn đo (ASR) | 278 · Apache-2.0 | 30/10/2026 | Mã của Open ASR Leaderboard: bộ test công khai (short-form, long-form, multilingual FLEURS/MCV/MLS), chạy trên Hugging Face Jobs cùng phần cứng để tái lập, có cả tập riêng tư. Là thước đo trung lập để so Whisper, Parakeet, VibeVoice-ASR | Normalizer chủ yếu cho tiếng Anh (`EnglishTextNormalizer`); với nhánh multilingual dùng `BasicMultilingualTextNormalizer`. Kết quả tiếng Việt **(chưa xác minh có công bố)** |
| `Picovoice/speech-to-text-benchmark` | Cổng máy (STT) | 698 · Apache-2.0 | 7/10/2026 | Khung nhỏ đo WER và độ trễ trên LibriSpeech, TED-LIUM, Common Voice, MLS, VoxPopuli, FLEURS…; có engine Whisper, whisper.cpp streaming, Moonshine, Vosk, Nemotron cùng các API cloud | **Benchmark của nhà bán**: có engine Cheetah/Leopard của chính Picovoice. Dùng khung đo, đừng dùng bảng kết quả |
| `sarulab-speech/UTMOSv2` | Cổng máy (TTS) | 377 · MIT | 2/4/2026 | Dự đoán MOS độ tự nhiên, hạng 1 ở 7/16 chỉ số của VoiceMOS Challenge 2024 Track 1 (SLT 2024). Dùng để chặn hồi quy chất lượng TTS khi đổi model hay voicepack | Huấn luyện cho giọng tổng hợp chất lượng cao, phần lớn tiếng Anh/Nhật. Với tiếng Việt chỉ nên so tương đối giữa hai phiên bản, không coi là điểm tuyệt đối **(chưa xác minh)** |
| `ServiceNow/eva` | Cổng máy (voice agent) | 235 · MIT | 29/10/2026 | Eval hội thoại nói nhiều lượt theo kiểu bot đối thoại với bot: **EVA-A** (làm đúng việc) và **EVA-X** (tự nhiên, ngắn, hợp hội thoại nói). 213 kịch bản doanh nghiệp, bộ nhiễu (tiếng ồn, giọng vùng miền, mạng chập chờn), kết quả cho 12 hệ thống | Cần key ElevenLabs/OpenAI/Google/AWS cho người dùng giả và giám khảo LLM, nên tốn phí. Kịch bản tiếng Anh |
| `OpenBMB/UltraEval-Audio` | Cổng máy (tổng hợp) | 328 · Apache-2.0 | 28/10/2026 | Gom 34 benchmark (giọng nói, âm thanh, y tế, âm nhạc; 10 ngôn ngữ) cho cả hiểu và sinh giọng, kèm lệnh tái lập kết quả của các model phổ biến (ACL 2026 demo) | Khung lớn, tự cài phụ thuộc riêng cho từng model. README đủ tiếng Anh, có bản tiếng Trung |
| `facebookresearch/audioseal` | Đầu bảng (watermark) | 802 · MIT (cả weights từ 4/2024) | 2/11/2026 | Watermark âm thanh theo từng đoạn: dò được vị trí đoạn bị chèn, chạy streaming từ v0.2. Đã nằm trong **danh sách soft-binding của C2PA** (`com.aiwatermark.audioseal.1`, xem mục 19 §3d) | Watermark có thể bị tấn công gỡ. Chỉ là một lớp, phải đi kèm manifest C2PA |

**Đã xem nhưng không thêm:** `SpeechColab/Leaderboard` (558★, không có LICENSE, push cuối 3/2025) · `tarepan/SpeechMOS` (368★, MIT, đứng yên từ 10/2023) · `boson-ai/EmergentTTS-Eval-public` (237★, Apache-2.0, push cuối 12/2025).

### 5d.3 Stack nâng trần

1. **Cổng WER/CER cho STT (nửa ngày).** Chuẩn bị 50–200 câu audio tiếng Việt thật của sản phẩm kèm transcript chuẩn. Tính bằng `jiwer` sau một bước chuẩn hoá cố định, chặn PR khi WER tăng quá ngưỡng. Áp cho Whisper, faster-whisper (§2), PhoWhisper (mục 18) và VibeVoice-ASR (§5c).
2. **So model bằng khung trung lập (1 ngày).** Dùng harness của Open ASR Leaderboard hoặc Picovoice với dữ liệu của mình. Không tin bảng số của nhà bán, kể cả bảng của Picovoice.
3. **MOS tự động cho TTS (1 ngày).** Chấm UTMOSv2 trên bộ câu cố định mỗi khi đổi model hay giọng (Kokoro, VoxCPM2, VieNeu…). Chỉ so tương đối, và định kỳ cho người nghe thật duyệt lại.
4. **Eval voice agent (2–3 ngày).** Chạy EVA (EVA-A/EVA-X và bộ nhiễu) cho agent dựng bằng Pipecat hoặc LiveKit (§1) trước khi lên production. Tự viết kịch bản tiếng Việt theo cùng khung.
5. **Gắn nhãn giọng clone.** Chèn AudioSeal vào đầu ra TTS clone giọng (VoxCPM, GPT-SoVITS, Voicebox ở §5c), ký manifest C2PA (mục 19 §3d), lưu nhật ký người đồng ý cho giọng.

**Nguồn §5d:** GitHub search API 2/11/2026 (`repo:` cho 7 repo; 6 truy vấn `word error rate`, `MOS prediction`, `TTS evaluation`, `ASR benchmark leaderboard`, `voice agent evaluation`, `audioseal OR videoseal`) · clone `--depth 1 --filter=blob:none` 2/11/2026: jitsi/jiwer (HEAD 2227002, 16/4/2026; README.md, LICENSE, pyproject.toml), huggingface/open_asr_leaderboard (edd6842, 30/10/2026; README.md, LICENSE, normalizer/normalizer.py), Picovoice/speech-to-text-benchmark (aea7914, 7/10/2026; README.md, LICENSE, engine.py), sarulab-speech/UTMOSv2 (cc2700d, 2/4/2026; README.md, LICENSE), ServiceNow/eva (236f4ea, 29/10/2026; README.md, LICENSE, .env.example), OpenBMB/UltraEval-Audio (c0be484, 28/10/2026; README.md, LICENSE), facebookresearch/audioseal (98f56cd, 2/11/2026; README.md, LICENSE) · danh sách soft-binding C2PA: github.com/c2pa-org/specifications `softbinding-alg-list/softbinding-algorithm-list.json` (HEAD 66ee450)

## 5e. Voice reliability

> Mở rộng khảo sát ngày 2/11/2026. §5d đã đo WER/MOS và tác vụ hội thoại; phần này đánh giá **đường truyền, lượt nói và quyền thu âm**. Đọc LICENSE, CI và mã nguồn tại commit ghim dưới đây; không cài hay chạy mã ngoài. Các ngưỡng vận hành phải lấy từ yêu cầu của sản phẩm, chưa có kết quả chạy tiếng Việt trong khảo sát này.

### 5e.1 Hai thành phần dưới framework

| Repo | ★ · license (2/11/2026) | Commit đọc | Cơ chế đáng học | Giới hạn / điều kiện |
|---|---|---|---|---|
| [snakers4/silero-vad](https://github.com/snakers4/silero-vad/tree/066409f3d9db45a30d21dfcbf9147826ffdd7052) | 10,581 · MIT | 2026-10-22 · `066409f` | VAD để tách đoạn tiếng nói trước STT, có ONNX/TorchScript và trạng thái streaming | VAD không xác định người nói, không đo hiểu đúng ý hay sự đồng ý; cần kiểm tiếng ồn/giọng vùng miền trên dữ liệu đích |
| [aiortc/aiortc](https://github.com/aiortc/aiortc/tree/d6a003fcb6511675318b4494e5b225b78abd2af2) | 5,124 · BSD-3-Clause | 2026-11-01 · `d6a003f` | WebRTC/ORTC Python asyncio, media track, RTP/RTCP và data channel | Là transport thấp tầng; không cung cấp sẵn signaling production, quản lý lượt nói hay chính sách lưu âm thanh |

**Silero VAD (Silero Team).** [Mã wrapper ONNX](https://github.com/snakers4/silero-vad/blob/066409f3d9db45a30d21dfcbf9147826ffdd7052/src/silero_vad/utils_vad.py) quy định khung 512 mẫu ở 16 kHz và 256 mẫu ở 8 kHz, có `reset_states()` khi cấu hình stream đổi. Vì vậy không dùng chung trạng thái model giữa các phiên độc lập nếu wrapper đang giữ state. README có đường cài qua Torch Hub; triển khai cần ghim revision và checksum model. So với WebRTC VAD hoặc VAD sẵn trong Pipecat/LiveKit (§1), Silero là lựa chọn model có thể tách riêng để thử cùng một audio corpus; chưa có phép đo chung trong khảo sát này.

**aiortc (Jeremy Lainé và cộng đồng).** [RTCPeerConnection](https://github.com/aiortc/aiortc/blob/d6a003fcb6511675318b4494e5b225b78abd2af2/src/aiortc/rtcpeerconnection.py) cung cấp trạng thái kết nối và `close()` để dọn sender/receiver/transport. [CI upstream](https://github.com/aiortc/aiortc/blob/d6a003fcb6511675318b4494e5b225b78abd2af2/.github/workflows/tests.yml) có test nhưng khảo sát này không chạy và không suy ra chất lượng mạng production. Chọn aiortc khi cần kiểm soát transport Python; chọn Pipecat khi muốn pipeline processor, LiveKit khi cần room/participant và hạ tầng realtime đã đóng gói. Không tự thay framework hoàn chỉnh bằng một thư viện transport chỉ vì API nhỏ hơn.

### 5e.2 Ma trận lỗi cần đo riêng

| Ranh giới | Tình huống kiểm | Bằng chứng phải lưu |
|---|---|---|
| Thu âm → VAD | Im lặng, nhạc/ồn, nói nhỏ, giọng Bắc/Trung/Nam, ngắt giữa câu | False start, bỏ mất tiếng đầu/cuối, thời gian chốt lượt; phiên bản VAD và normalizer |
| STT → LLM → TTS | Cùng câu hỏi bằng transcript chuẩn và bằng audio | Chênh lệch hoàn thành tác vụ; WER thấp vẫn có thể sai số tiền/tên riêng |
| Lượt nói | Người dùng chen ngang khi TTS phát và khi tool đang chạy | Thời gian tới lúc ngừng audio, không phát tiếp đoạn TTS cũ; hủy audio không mặc nhiên hủy tác vụ ghi |
| Transport | Mất mạng, reconnect, gói tới chậm/lặp, đóng tab | Session/turn ID, thứ tự sự kiện, dọn tài nguyên; tool có side effect dùng khóa chống chạy trùng |
| Quyền và dữ liệu | Từ chối/rút quyền microphone, bật/tắt ghi âm, xoá phiên | Trạng thái UI khớp capture thật; thời hạn lưu, nơi gửi audio, quyền tái dùng giọng tách khỏi quyền microphone |

**Chuẩn gốc:** [Media Capture and Streams của W3C](https://www.w3.org/TR/2025/CRD-mediacapture-streams-20251009/) yêu cầu xin quyền và chỉ báo capture; đây không phải bằng chứng người dùng đã đồng ý lưu lâu dài hay clone giọng. [SEA-HELM Audio](https://arxiv.org/abs/2610.19869) (preprint, 10/2026) minh họa phép đo chênh lệch text→speech, nhưng năm ngôn ngữ trong abstract **không có tiếng Việt**; không chuyển số điểm của paper thành kết quả tiếng Việt.

### 5e.3 Stack và cổng phát hành

1. Chốt policy microphone/recording/clone giọng; đưa lý do và khả năng rút quyền vào giao diện, giữ audio thô tách khỏi trace ứng dụng.
2. Ghim transport + VAD + STT/TTS/model revision; đo từng đoạn `end_of_user_speech → transcript_final → first_llm_token → first_audio` và toàn tuyến bằng p50/p95, không cộng trung bình để suy ra p95.
3. Kết hợp WER/CER (§5d) với độ đúng các trường quan trọng, lượt nói và kết quả tool; tách phiên bị lỗi mạng khỏi câu trả lời sai.
4. Thử interruption/reconnect bằng dữ liệu có đồng ý; tác vụ ghi chỉ xác nhận một lần qua executor (mục 03/21), không replay tool chỉ vì phải phát lại audio.
5. Gắn metadata nguồn giọng/watermark khi phù hợp (§5d và mục 19); watermark không thay hồ sơ quyền sử dụng giọng.

**Nguồn §5e:** GitHub metadata/HEAD 2/11/2026 và các permalink trên; clone chỉ đọc LICENSE, README, CI, `utils_vad.py`, `rtcpeerconnection.py`; W3C Media Capture and Streams; SEA-HELM Audio (preprint). Không có benchmark chạy mới.

## 5f. Hồ sơ kornia/kornia: thư viện thị giác máy tính khả vi trên PyTorch, đang chuyển sang làm đặc tả thực thi được (ảnh README người dùng gửi, đọc mã 3/11/2026)

> Ảnh là phần đầu README: logo Kornia "Open Source and Computer Vision, Powered by PyTorch"; badge pypi 0.9.0, downloads 120M, G-Star 98, license Apache 2.0; khối "Direction" (reference implementation và executable specification); mục "When to use Kornia" (1.200+ operator, tham số theo lô, minimal solver và RANSAC theo lô). Đã clone `--filter=blob:none` đủ lịch sử, HEAD `a733fe3b6248652b0a509d002cf452b2167965f0` (2/11/2026). **Không cài, không chạy test.**

### 5f.1 Kiểm ảnh

| Ô trong ảnh | Kết quả | Đối chiếu (3/11/2026) |
|---|---|---|
| "pypi package 0.9.0" | ✅ | PyPI `kornia` 0.9.0, Python ≥ 3.11; phụ thuộc `torch>=2.5.1`, `numpy`, `kornia_rs` (phần Rust). `main` đang là `0.9.1.dev` |
| "license Apache 2.0" | ✅ | `LICENSE` Apache-2.0, cộng thêm file `COPYRIGHT` |
| "downloads 120M" | ⚠️ khó kiểm | Có vẻ là tổng tích lũy. pypistats (không tính mirror) cho **2,18 triệu/tháng**; `ROADMAP.md` tự ghi "~3M downloads/month" |
| "1,200+ public operators" | ⚠️ chưa xác minh | Đếm `__all__` trong các `__init__.py` được **712 tên**. Đây là cận dưới, vì không phải module con nào cũng khai `__all__`. Con số 1.200 có thể tính cả lớp augmentation, model và alias |
| "From Kornia 0.9.1, a `sigma` tensor … validated on the device" | ⚠️ chưa phát hành | README trên `main` đang mô tả bản 0.9.1 chưa ra. Người dùng 0.9.0 chưa có hành vi này |
| ★ | ✅ | 12.188★, 1.494 fork, 144 issue+PR mở (GitHub search API) |

### 5f.2 Điều đáng học (đọc mã)

- **"Đặc tả thực thi được" thay vì thêm API.** `ROADMAP.md` (23/10/2026) nói rõ lỗi nguy hiểm nhất của mã hình học là sai **quy ước**: `align_corners`, tâm hay góc pixel, (x,y) hay (row,col), tọa độ chuẩn hóa hay pixel, chiều quay, chuẩn hóa homography. Code vẫn chạy nhưng sai về toán, và "this is exactly the error class LLMs reproduce". Lộ trình ba bước: **ghi rõ** (mỗi op có khối Convention trong docs và test `test_convention_*`; hiện có **1.413 test** như vậy) → **sửa và deprecate trong một cửa sổ chung** → **đóng băng** một tập "Tier A" có bảo đảm autograd, gradcheck, compile, dtype/device. Tier A **mới là đề xuất**, chưa áp dụng.
- **Conformance corpus** (dự kiến): bộ vector vàng trung lập với framework, kèm tolerance và metadata quy ước, để các port sang JAX, Rust/Triton, bản vendor **và mã do LLM sinh ra** có thể tự kiểm. Đây là mẫu tốt cho mọi thư viện có lỗi khó thấy.
- **Chính sách AI rõ ràng**: `AI_POLICY.md` và `CONTRIBUTING.md` không phân loại đóng góp theo mức dùng AI, chỉ yêu cầu nói rõ AI đã giúp gì và "care". Từ 1/8/2026 có 1.456 commit, trong đó **999 có trailer Co-Authored-By Claude**. Maintainer chính Dmytro Mishkin có 431 commit trong kỳ. Repo có `AGENTS.md` và `CLAUDE.md`. PR im lặng 15 ngày bị gắn nhãn stale nhưng **không bị đóng**.
- **Phát hành**: `pypi-release.yml` dùng trusted publishing (`id-token: write`, `pypa/gh-action-pypi-publish@release/v1`). ROADMAP ghi đã đối chiếu wheel PyPI với bản build trong CI. Tuy vậy PyPI **không có provenance** cho `kornia-0.9.0-py3-none-any.whl`. CI có workflow riêng cho typecheck, import-surface, test gói PyPI định kỳ, upstream probe và tutorial. Action **ghim theo tag** (`actions/checkout@v7`, `setup-pixi@v0.11.2`), không theo SHA.
- Không thấy telemetry (grep `telemetry|posthog|sentry_sdk` trong `kornia/`).

### 5f.3 Rủi ro và cách dùng

- Phiên bản 0.x, và lộ trình đã báo trước một **cửa sổ sửa quy ước** (box, camera, augmentation) có cảnh báo deprecation ít nhất một bản minor. Ghim phiên bản; đọc trang "Conventions & Pitfalls" và "stability policy" trước khi nâng.
- Ảnh và tham số phải là float trong `[0, 1]`. Đầu vào số nguyên không được hỗ trợ theo `CONTRIBUTING.md`.
- **Với agent viết mã thị giác**: bắt agent trích dẫn khối Convention của op đang dùng, và tái dùng test `test_convention_*` của Kornia làm cổng kiểm trước khi tin hàm hình học tự viết.

| Thư viện | ★ (3/11) | License | Khác Kornia |
|---|---|---|---|
| **kornia/kornia** | 12k | Apache-2.0 | Khả vi, chạy theo lô trên GPU; hình học epipolar, camera, RANSAC; đang xây đặc tả |
| `pytorch/vision` (torchvision) | – | BSD-3-Clause | Transform cơ bản (resize, crop, flip, jitter); mỗi lần gọi một tham số **(theo README Kornia)** |
| OpenCV | – | Apache-2.0 | Rộng nhất nhưng chạy trên CPU hoặc CUDA riêng, không khả vi |
| `albumentations` | – | MIT (bản gốc) | Augmentation trên CPU bằng numpy **(không đọc mã)** |

**Nguồn §5f:** ảnh README người dùng gửi 3/11/2026 · clone https://github.com/kornia/kornia HEAD `a733fe3b6248652b0a509d002cf452b2167965f0` (README.md, ROADMAP.md, AI_POLICY.md, CONTRIBUTING.md, LICENSE, pyproject.toml, `.github/workflows/{pypi-release,tests}.yml`; đếm `def test_convention_`, `gradcheck`, `__all__`; `git shortlog --since=2026-08-01`) · https://pypi.org/pypi/kornia/json · PyPI integrity API (0.9.0: không có provenance) · https://pypistats.org/api/packages/kornia/recent (2.176.424/tháng) · GitHub search API `repo:kornia/kornia` 3/11/2026.

## 5g. Nâng sâu 4/11/2026: từ ghi âm yêu cầu đến transcript kiểm chứng được

**Trần hiện tại:** mục này đã có ASR/TTS, đo WER và voice reliability. Với xưởng phần mềm, ghi âm phỏng vấn khách hàng, dựng phụ đề demo và voice UI cần thêm provenance của transcript, timestamp, speaker và quyền dữ liệu. Transcript do ASR không tự thành yêu cầu đã được khách hàng xác nhận; tóm tắt phải dẫn về đoạn ghi âm và giữ phần không nghe rõ.

<a id="factory-2026-11-04-whisperx"></a>

### WhisperX: forced alignment và diarization là các bước có lỗi riêng

| Thuộc tính | Kết quả đọc |
|---|---|
| Repo · SHA | `m-bain/whisperX` · `5d3678b8535698a2826a5db9eb3e4105aef85dd9` |
| License | Code BSD-2-Clause; weights ASR, alignment và diarization có license/điều kiện riêng. Không suy BSD của wrapper sang tất cả model |
| Đường xử lý | `whisperx/transcribe.py`: ASR → alignment nếu không tắt → diarization nếu bật → gán speaker theo word → writer. `alignment.py` có model mặc định theo ngôn ngữ, gồm tiếng Việt |
| Phụ thuộc | `DiarizationPipeline` tải `pyannote/speaker-diarization-community-1` qua `Pipeline.from_pretrained`, có tham số token/cache; README yêu cầu chấp nhận điều khoản model. Tải model/cache không chứng minh audio đã rời máy; cũng không được suy toàn bộ pipeline offline khi chưa kiểm egress |
| Giới hạn | README tự nêu speech chồng lấn xử lý kém, diarization không hoàn hảo, từ ngoài dictionary alignment có thể thiếu timing. Nhãn SPEAKER không xác thực danh tính con người |
| CI | `.github/workflows/tests.yml` dùng uv chạy pytest theo ma trận Python; chưa chạy inference, đo WER hay GPU trong đợt này |

**Phạm vi kiểm (2026-11-04):** đọc tài liệu, LICENSE, mã đường gọi và workflow tại SHA dưới đây; không cài/chạy upstream. Các cổng nghiệm thu là đề xuất cho repo tích hợp, chưa phải kết quả chạy của kho. Số sao không thu thập trong đợt này.

| Lựa chọn | Vai trò | Điều kiện lựa chọn |
|---|---|---|
| Whisper / faster-whisper | ASR văn bản/segment; faster-whisper dùng CTranslate2 | Baseline cho chất lượng, latency và bộ nhớ cùng model/corpus |
| whisper.cpp | ASR tối ưu triển khai cục bộ theo nền tảng | Kiểm feature/model format/hardware trên thiết bị đích |
| WhisperX | Ghép ASR với alignment và speaker diarization | Cần phụ đề có word timing hoặc phân đoạn hội thoại; chấp nhận thêm model và lỗi ghép |
| LiveKit / Pipecat | Pipeline voice tương tác theo thời gian thực | Đo barge-in, timeout, mất gói, khôi phục kết nối; không thay bộ chép lời batch |

**Stack cho xưởng:** ghi nhận quyền thu âm và mục đích → mã hóa/giới hạn lưu giữ → chốt audio hash và model revisions → ASR/align/diarize → người nghe kiểm lại đoạn có giá trị pháp lý/nghiệp vụ → liên kết yêu cầu/ADR tới timestamp → xóa dữ liệu theo policy. Nếu cần bí mật, prefetch model qua đường được phép rồi kiểm pipeline trong môi trường egress bị chặn; đo thay vì tin nhãn local.

**Cổng nghiệm thu:** corpus tách tiếng Việt vùng miền, code-switching, số tiền/tên riêng, nhiễu và nhiều người nói; đo WER/CER cùng lỗi entity quan trọng, sai số timestamp và speaker attribution. Fixture audio im lặng, quá ngắn, không có speech, chồng lấn phải có trạng thái rõ, không sinh transcript bịa thành yêu cầu. Chỉ xuất artifact đã lọc PII theo scope; review thủ công các quyết định quan trọng. Benchmark tốc độ quảng cáo upstream chưa được tái lập tại kho.

**Nguồn §5g:** [LICENSE](https://github.com/m-bain/whisperX/blob/5d3678b8535698a2826a5db9eb3e4105aef85dd9/LICENSE) · [README/limits](https://github.com/m-bain/whisperX/blob/5d3678b8535698a2826a5db9eb3e4105aef85dd9/README.md) · [pipeline callsite](https://github.com/m-bain/whisperX/blob/5d3678b8535698a2826a5db9eb3e4105aef85dd9/whisperx/transcribe.py) · [language alignment](https://github.com/m-bain/whisperX/blob/5d3678b8535698a2826a5db9eb3e4105aef85dd9/whisperx/alignment.py) · [diarization load](https://github.com/m-bain/whisperX/blob/5d3678b8535698a2826a5db9eb3e4105aef85dd9/whisperx/diarize.py) · [CI](https://github.com/m-bain/whisperX/blob/5d3678b8535698a2826a5db9eb3e4105aef85dd9/.github/workflows/tests.yml).

<a id="anhkysuai-2026-11-23"></a>

## Đánh giá từ kho Anh Kỹ Sư AI — 23/11/2026

Phần này có **19 hồ sơ hoặc phạm vi đối chiếu** từ [nguồn tuyển chọn](https://anhkysuai.com/kho/). [Bảng đủ 1.295 repo](../data/collections/anhkysuai-kho.json) ghi trạng thái đối chiếu từng link; [danh sách URL](../data/collections/anhkysuai-kho-links.txt) phục vụ tra cứu. Nguồn tuyển chọn giúp phát hiện repo; đánh giá bên dưới dựa trên clone và permalink upstream cùng metadata GitHub ngày 2026-11-23.

Mức `docs-read`/`code-read` chỉ áp dụng phạm vi ghi tại mỗi hồ sơ. Chưa cài, build, chạy test hay benchmark mã upstream. Giấy phép có thể tách theo code, model, nội dung, asset hoặc bản enterprise; con số/tuyên bố của tác giả chưa được tái lập nếu không có ghi chú khác.

<a id="anhkysuai-2026-11-23-upscayl"></a>

### Upscayl

**Repo:** [upscayl/upscayl](https://github.com/upscayl/upscayl) · **License:** AGPL-3.0 · **★ 53,098 (GitHub API, 2026-11-23)**

**Mục đích:** Ứng dụng tăng độ phân giải ảnh bằng mô hình AI trên desktop.

**Giá trị và cơ chế:** README xác định backend Real-ESRGAN/Vulkan và gói cho nhiều hệ điều hành; hữu ích cho luồng xử lý ảnh cần giao diện thay vì viết pipeline từ đầu.

**Giới hạn:** Cần GPU tương thích Vulkan; nhiều GPU tích hợp không được bảo đảm. Chi tiết do mô hình suy diễn không phải thông tin phục hồi được chứng minh; commit HEAD đã đọc là 27/3/2026.

**Cách tham khảo/tích hợp:** Thử ảnh đại diện và quyền weights/backend riêng; lưu ảnh gốc cùng tham số để kiểm lại kết quả.

**Thay thế:** real-esrgan, chaiNNer, [ImageMagick](../06-ui-ux-design/README.md#anhkysuai-2026-11-23-imagemagick).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`a00d55fee90e`](https://github.com/upscayl/upscayl/commit/a00d55fee90e0f9435d5eaa86e76700df8199af8). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/upscayl/upscayl/blob/a00d55fee90e0f9435d5eaa86e76700df8199af8/README.md) · [LICENSE](https://github.com/upscayl/upscayl/blob/a00d55fee90e0f9435d5eaa86e76700df8199af8/LICENSE) · [metadata GitHub](https://api.github.com/repos/upscayl/upscayl).

<a id="anhkysuai-2026-11-23-rembg"></a>

### rembg

**Repo:** [danielgatis/rembg](https://github.com/danielgatis/rembg) · **License:** MIT cho mã; BRIA RMBG 2.0 và weights khác có license riêng · **★ 25,642 (GitHub API, 2026-11-23)**

**Mục đích:** Tách nền ảnh bằng Python, CLI hoặc HTTP với các model phân đoạn.

**Giá trị và cơ chế:** README chia chế độ ảnh, thư mục, server và byte stream; ONNX Runtime có lựa chọn CPU/CUDA/ROCm, thuận tiện ghép vào pipeline xử lý ảnh.

**Giới hạn:** Model mặc định BRIA RMBG 2.0 yêu cầu thỏa thuận trả phí khi thương mại; MIT chỉ áp dụng mã. Một số backend cloud tùy chọn gửi ảnh ra ngoài. Chưa đánh giá tóc, cạnh mờ hay throughput.

**Cách tham khảo/tích hợp:** Chọn model có quyền phù hợp, kiểm chất lượng alpha trên corpus của mình và ghim weights riêng.

**Thay thế:** [HivisionIDPhotos](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-hivision-id-photos), backgroundremover, sam2.

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`991927b77667`](https://github.com/danielgatis/rembg/commit/991927b77667946dab59c50df31f7d4640e80457). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/danielgatis/rembg/blob/991927b77667946dab59c50df31f7d4640e80457/README.md) · [LICENSE.txt](https://github.com/danielgatis/rembg/blob/991927b77667946dab59c50df31f7d4640e80457/LICENSE.txt) · [metadata GitHub](https://api.github.com/repos/danielgatis/rembg).

<a id="anhkysuai-2026-11-23-hivision-id-photos"></a>

### HivisionIDPhotos

**Repo:** [Zeyi-Lin/HivisionIDPhotos](https://github.com/Zeyi-Lin/HivisionIDPhotos) · **License:** Apache-2.0 cho mã; weights tải riêng cần đối chiếu · **★ 21,758 (GitHub API, 2026-11-23)**

**Mục đích:** Tạo ảnh thẻ bằng tách nền, căn chỉnh khuôn mặt và bố trí theo kích thước yêu cầu.

**Giá trị và cơ chế:** README trình bày đường dùng Gradio, Python và API, nhiều kiểu nền và layout in; có thể chọn suy luận CPU offline hoặc thành phần đám mây.

**Giới hạn:** Mã Apache không tự xác nhận quyền tất cả weights tải về. Chưa thử ảnh hoặc đo nhận diện; tính năng đổi trang phục còn ghi chờ, không coi đã hoàn thành.

**Cách tham khảo/tích hợp:** Chọn bộ model có giấy phép rõ, kiểm tỷ lệ khuôn mặt và DPI theo yêu cầu nơi tiếp nhận ảnh.

**Thay thế:** [rembg](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-rembg), [opencv](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính), [ImageMagick](../06-ui-ux-design/README.md#anhkysuai-2026-11-23-imagemagick).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`5c191e2577f1`](https://github.com/Zeyi-Lin/HivisionIDPhotos/commit/5c191e2577f14755a69d9df6db415fab23aca484). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/Zeyi-Lin/HivisionIDPhotos/blob/5c191e2577f14755a69d9df6db415fab23aca484/README.md) · [LICENSE](https://github.com/Zeyi-Lin/HivisionIDPhotos/blob/5c191e2577f14755a69d9df6db415fab23aca484/LICENSE) · [metadata GitHub](https://api.github.com/repos/Zeyi-Lin/HivisionIDPhotos).

<a id="anhkysuai-2026-11-23-videocaptioner"></a>

### VideoCaptioner

**Repo:** [WEIFENG2333/VideoCaptioner](https://github.com/WEIFENG2333/VideoCaptioner) · **License:** GPL-3.0 · **★ 16,612 (GitHub API, 2026-11-23)**

**Mục đích:** CLI và ứng dụng desktop tạo, tối ưu, dịch và ghép phụ đề video.

**Giá trị và cơ chế:** README tách transcribe, subtitle, dub, synthesize và process; hỗ trợ nhiều backend ASR cùng dịch truyền thống/LLM, thuận tiện ghép chuỗi xử lý media.

**Giới hạn:** Manifest ghi beta; dịch vụ miễn phí/phụ thuộc bên ngoài có thể thay đổi. Chưa kiểm độ đúng bản dịch, timestamp hay chất lượng lồng tiếng; một số chế độ cần API key và gửi nội dung ra ngoài.

**Cách tham khảo/tích hợp:** Chọn backend theo ngôn ngữ, duyệt SRT trước burn-in và giữ file gốc để sửa.

**Thay thế:** subtitle-edit, [WhisperX](../14-voice-multimodal/README.md#factory-2026-11-04-whisperx), [buzz](../08-awesome-lists-learning/README.md#6c51-ai-ảnh-giọng-nói--deepfake).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`95842ecb5618`](https://github.com/WEIFENG2333/VideoCaptioner/commit/95842ecb5618c0b6a548a336bdfb0eb859bdb501). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/WEIFENG2333/VideoCaptioner/blob/95842ecb5618c0b6a548a336bdfb0eb859bdb501/README.md) · [LICENSE](https://github.com/WEIFENG2333/VideoCaptioner/blob/95842ecb5618c0b6a548a336bdfb0eb859bdb501/LICENSE) · [metadata GitHub](https://api.github.com/repos/WEIFENG2333/VideoCaptioner).

<a id="anhkysuai-2026-11-23-paddledetection"></a>

### PaddleDetection

**Repo:** [PaddlePaddle/PaddleDetection](https://github.com/PaddlePaddle/PaddleDetection) · **License:** Apache-2.0 cho mã; dataset/weights cần đối chiếu · **★ 14,487 (GitHub API, 2026-11-23)**

**Mục đích:** Bộ công cụ detection, segmentation, keypoint và tracking trên PaddlePaddle.

**Giá trị và cơ chế:** README tiếng Anh cùng cấu trúc cấu hình trình bày nhiều họ model, data augmentation và đường triển khai server/edge; hữu ích tham khảo pipeline vision có cấu hình rõ.

**Giới hạn:** README gốc chỉ trỏ README_cn; bản tiếng Anh chứa nhiều thông tin lịch sử, chưa xác minh toàn model zoo tại HEAD. Chưa chạy huấn luyện hoặc tái hiện mAP/FPS; quyền từng dữ liệu và weight tách riêng.

**Cách tham khảo/tích hợp:** Chọn một cấu hình hỗ trợ phần cứng mục tiêu, kiểm tập ảnh thực và export runtime trước mở rộng.

**Thay thế:** mmdetection, [ultralytics](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính), [detectron2](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`b25522a0f4bd`](https://github.com/PaddlePaddle/PaddleDetection/commit/b25522a0f4bde8c80603f3ba5e3472059972e3b5). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/PaddlePaddle/PaddleDetection/blob/b25522a0f4bde8c80603f3ba5e3472059972e3b5/README.md) · [LICENSE](https://github.com/PaddlePaddle/PaddleDetection/blob/b25522a0f4bde8c80603f3ba5e3472059972e3b5/LICENSE) · [README_en.md](https://github.com/PaddlePaddle/PaddleDetection/blob/b25522a0f4bde8c80603f3ba5e3472059972e3b5/README_en.md) · [metadata GitHub](https://api.github.com/repos/PaddlePaddle/PaddleDetection).

<a id="anhkysuai-2026-11-23-fluidvoice"></a>

### FluidVoice

**Repo:** [altic-dev/FluidVoice](https://github.com/altic-dev/FluidVoice) · **License:** GPL-3.0 cho app macOS; runtime Fluid Intelligence nguồn đóng · **★ 13,212 (GitHub API, 2026-11-23)**

**Mục đích:** Ứng dụng macOS nhập văn bản bằng giọng nói và lưu nội dung cuộc họp.

**Giá trị và cơ chế:** README mô tả speech model chạy trên thiết bị, cleanup tùy chọn và tích hợp vào ứng dụng đang dùng; đáng tham khảo luồng dictation desktop.

**Giới hạn:** Repo chỉ là macOS app; iOS/Windows/Linux có trạng thái beta riêng. Fluid Intelligence đi kèm binary chính thức không có mã trong source build. Chưa đo WER, độ trễ hay xác minh toàn luồng dữ liệu.

**Cách tham khảo/tích hợp:** Thử microphone, tiếng Việt và quyền Accessibility với model phù hợp; phân biệt app GPL với runtime/weights đi kèm.

**Thay thế:** [Whisper](https://github.com/openai/whisper), [buzz](../08-awesome-lists-learning/README.md#6c51-ai-ảnh-giọng-nói--deepfake), whisper-typing.

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`80ba776b8b07`](https://github.com/altic-dev/FluidVoice/commit/80ba776b8b07f052e8279a4f57161696112d32e5). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/altic-dev/FluidVoice/blob/80ba776b8b07f052e8279a4f57161696112d32e5/README.md) · [LICENSE](https://github.com/altic-dev/FluidVoice/blob/80ba776b8b07f052e8279a4f57161696112d32e5/LICENSE) · [metadata GitHub](https://api.github.com/repos/altic-dev/FluidVoice).

<a id="anhkysuai-2026-11-23-deep-live-cam"></a>

### Deep-Live-Cam

**Repo:** [hacksider/Deep-Live-Cam](https://github.com/hacksider/Deep-Live-Cam) · **License:** AGPL-3.0 cho mã; InsightFace models phi thương mại/nghiên cứu · **★ 98,767 (GitHub API, 2026-11-23)**

**Mục đích:** Ứng dụng thay khuôn mặt trong ảnh, video và camera thời gian thực.

**Giá trị và cơ chế:** README trình bày đầu vào một ảnh và pipeline sử dụng model InsightFace/ONNX; phù hợp tham khảo ghép luồng camera với inference media.

**Giới hạn:** License model được README giới hạn nghiên cứu phi thương mại, tách khỏi AGPL của mã. Chưa đo latency, độ ổn định hay kiểm bộ lọc nội dung; CLI được ghi không duy trì. Không suy quyền dùng khuôn mặt từ license phần mềm.

**Cách tham khảo/tích hợp:** Chỉ thử bằng người/tài sản đã cho phép, giữ dấu nguồn ảnh và kiểm quyền weights cùng khả năng GPU.

**Thay thế:** [FaceSwap](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-faceswap), facefusion, [InsightFace](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-insightface).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`08896a51c9a6`](https://github.com/hacksider/Deep-Live-Cam/commit/08896a51c9a6198f50dc9f7508acf39fc460c8f1). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/hacksider/Deep-Live-Cam/blob/08896a51c9a6198f50dc9f7508acf39fc460c8f1/README.md) · [LICENSE](https://github.com/hacksider/Deep-Live-Cam/blob/08896a51c9a6198f50dc9f7508acf39fc460c8f1/LICENSE) · [metadata GitHub](https://api.github.com/repos/hacksider/Deep-Live-Cam).

<a id="anhkysuai-2026-11-23-stable-diffusion-v1-compvis"></a>

### Stable Diffusion v1 — CompVis

**Repo:** [CompVis/stable-diffusion](https://github.com/CompVis/stable-diffusion) · **License:** CreativeML Open RAIL-M · **★ 73,598 (GitHub API, 2026-11-23)**

**Mục đích:** Triển khai và tài liệu tham chiếu cho Stable Diffusion v1 tạo ảnh từ văn bản trong latent space.

**Giá trị và cơ chế:** README giải thích UNet kết hợp text encoder CLIP đóng băng, ảnh huấn luyện 512×512 và cơ chế điều kiện prompt; hữu ích học kiến trúc diffusion gốc.

**Giới hạn:** Đây là repo v1 lịch sử, HEAD 2022; không đại diện mọi biến thể Stable Diffusion mới. License có hạn chế cách dùng, weights được mô tả là nghiên cứu; chưa tải/chạy model hay tái hiện kết quả.

**Cách tham khảo/tích hợp:** Dùng làm nguồn học, đối chiếu checkpoint/model card và thử với tài sản có quyền trong môi trường ghim.

**Thay thế:** [diffusers](../08-awesome-lists-learning/README.md#6c51-ai-ảnh-giọng-nói--deepfake), [ComfyUI](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026), [InvokeAI](../08-awesome-lists-learning/README.md#6c51-ai-ảnh-giọng-nói--deepfake).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`21f890f9da3c`](https://github.com/CompVis/stable-diffusion/commit/21f890f9da3cfbeaba8e2ac3c425ee9e998d5229). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/CompVis/stable-diffusion/blob/21f890f9da3cfbeaba8e2ac3c425ee9e998d5229/README.md) · [LICENSE](https://github.com/CompVis/stable-diffusion/blob/21f890f9da3cfbeaba8e2ac3c425ee9e998d5229/LICENSE) · [metadata GitHub](https://api.github.com/repos/CompVis/stable-diffusion).

<a id="anhkysuai-2026-11-23-real-time-voice-cloning"></a>

### Real-Time Voice Cloning

**Repo:** [CorentinJ/Real-Time-Voice-Cloning](https://github.com/CorentinJ/Real-Time-Voice-Cloning) · **License:** MIT cho mã; dữ liệu/weights cần đối chiếu · **★ 60,247 (GitHub API, 2026-11-23)**

**Mục đích:** Triển khai SV2TTS để tổng hợp giọng từ mẫu âm thanh tham chiếu.

**Giá trị và cơ chế:** README chia ba tầng speaker encoder, synthesizer và vocoder, chỉ rõ nguồn Tacotron/WaveRNN kế thừa; phù hợp học cách tách biểu diễn người nói khỏi sinh âm thanh.

**Giới hạn:** Chưa nghe hoặc đo đầu ra; real-time trong tên không bảo đảm toàn pipeline nhanh trên mọi máy. Manifest giới hạn Python 3.9 và nhiều phụ thuộc cũ, cần môi trường riêng. Quyền giọng/weights tách khỏi MIT.

**Cách tham khảo/tích hợp:** Dùng giọng được cho phép, kiểm pronunciation và độ giống trước tích hợp; giữ baseline audio để so sánh.

**Thay thế:** [OpenVoice](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-openvoice), [Coqui TTS](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-coqui-tts), [MockingBird](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-mockingbird).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`890f3a031871`](https://github.com/CorentinJ/Real-Time-Voice-Cloning/commit/890f3a03187195b9829db2079b75c2ba2ab0405c). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/CorentinJ/Real-Time-Voice-Cloning/blob/890f3a03187195b9829db2079b75c2ba2ab0405c/README.md) · [LICENSE](https://github.com/CorentinJ/Real-Time-Voice-Cloning/blob/890f3a03187195b9829db2079b75c2ba2ab0405c/LICENSE) · [metadata GitHub](https://api.github.com/repos/CorentinJ/Real-Time-Voice-Cloning).

<a id="anhkysuai-2026-11-23-yolov5"></a>

### YOLOv5

**Repo:** [ultralytics/yolov5](https://github.com/ultralytics/yolov5) · **License:** AGPL-3.0; Enterprise License tùy chọn · **★ 58,302 (GitHub API, 2026-11-23)**

**Mục đích:** Họ model và công cụ PyTorch cho detection, segmentation và classification.

**Giá trị và cơ chế:** README cùng train/detect/export entrypoints cho thấy pipeline từ huấn luyện đến triển khai; phù hợp baseline vision và hệ thống cần mô hình đã có nhiều cấu hình.

**Giới hạn:** Chưa huấn luyện hoặc tái hiện mAP/FPS; README phân biệt YOLOv5 với package ultralytics mới hơn. AGPL và lựa chọn thương mại là hai chế độ khác nhau, không suy quyền weights/dataset từ nhãn repo.

**Cách tham khảo/tích hợp:** Chốt dataset, metric và format export; kiểm false positives/negatives trên dữ liệu đích trước đưa vào sản phẩm.

**Thay thế:** [MMDetection](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-mmdetection), paddledetection, [detectron2](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`1e7cf74cb64d`](https://github.com/ultralytics/yolov5/commit/1e7cf74cb64d719b34f7315aa13eab9e32cde672). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/ultralytics/yolov5/blob/1e7cf74cb64d719b34f7315aa13eab9e32cde672/README.md) · [LICENSE](https://github.com/ultralytics/yolov5/blob/1e7cf74cb64d719b34f7315aa13eab9e32cde672/LICENSE) · [metadata GitHub](https://api.github.com/repos/ultralytics/yolov5).

<a id="anhkysuai-2026-11-23-faceswap"></a>

### FaceSwap

**Repo:** [deepfakes/faceswap](https://github.com/deepfakes/faceswap) · **License:** GPL-3.0 · **★ 57,629 (GitHub API, 2026-11-23)**

**Mục đích:** Pipeline xử lý khuôn mặt với các giai đoạn trích xuất, huấn luyện và chuyển đổi media.

**Giá trị và cơ chế:** README nêu rõ entrypoint Extract–Train–Convert cùng GUI; phù hợp học cách tổ chức dữ liệu huấn luyện và tách thao tác xử lý ảnh/video.

**Giới hạn:** Chưa tải weights, huấn luyện hoặc kiểm chất lượng ghép. Bộ dữ liệu, góc mặt và ánh sáng ảnh hưởng mạnh kết quả; GPL chỉ cấp quyền phần mềm, không thay quyền sử dụng hình ảnh con người.

**Cách tham khảo/tích hợp:** Thử bằng dữ liệu có sự cho phép, lưu nguyên bản và xem từng đoạn video trước công bố kết quả.

**Thay thế:** facefusion, [Deep-Live-Cam](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-deep-live-cam), [InsightFace](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-insightface).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`f530cb7508ae`](https://github.com/deepfakes/faceswap/commit/f530cb7508ae670f6474f8a7d9c4df94705cf96b). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/deepfakes/faceswap/blob/f530cb7508ae670f6474f8a7d9c4df94705cf96b/README.md) · [LICENSE](https://github.com/deepfakes/faceswap/blob/f530cb7508ae670f6474f8a7d9c4df94705cf96b/LICENSE) · [metadata GitHub](https://api.github.com/repos/deepfakes/faceswap).

<a id="anhkysuai-2026-11-23-coqui-tts"></a>

### Coqui TTS

**Repo:** [coqui-ai/TTS](https://github.com/coqui-ai/TTS) · **License:** MPL-2.0 cho mã; XTTS dùng CPML, model khác theo manifest · **★ 46,270 (GitHub API, 2026-11-23)**

**Mục đích:** Thư viện tổng hợp giọng nói với recipe huấn luyện, fine-tune và model có sẵn.

**Giá trị và cơ chế:** README trình bày Trainer API, phân tích dataset và nhiều họ TTS/vocoder; manifest model ghi riêng license và yêu cầu chấp nhận điều khoản, hữu ích quản lý vòng đời speech model.

**Giới hạn:** HEAD lấy được ở 2024, chưa kiểm hoạt động release/hosting hiện nay. XTTS trong .models.json ghi CPML/tos_required, không dùng MPL để suy quyền weights. Chưa đo WER, chất lượng hay streaming latency.

**Cách tham khảo/tích hợp:** Chọn model có điều khoản phù hợp, dùng giọng được cho phép và kiểm phát âm/ngôn ngữ trên audio thật.

**Thay thế:** [OpenVoice](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-openvoice), piper, [Kokoro TTS](https://github.com/hexgrad/kokoro).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`dbf1a08a0d4e`](https://github.com/coqui-ai/TTS/commit/dbf1a08a0d4e47fdad6172e433eeb34bc6b13b4e). Đọc README, MPL-2.0, manifest model và tài liệu XTTS; ghi rõ nhãn CPML nhưng chưa đọc toàn bộ điều khoản CPML bên ngoài. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/coqui-ai/TTS/blob/dbf1a08a0d4e47fdad6172e433eeb34bc6b13b4e/README.md) · [LICENSE.txt](https://github.com/coqui-ai/TTS/blob/dbf1a08a0d4e47fdad6172e433eeb34bc6b13b4e/LICENSE.txt) · [TTS/.models.json](https://github.com/coqui-ai/TTS/blob/dbf1a08a0d4e47fdad6172e433eeb34bc6b13b4e/TTS/.models.json) · [docs/source/models/xtts.md](https://github.com/coqui-ai/TTS/blob/dbf1a08a0d4e47fdad6172e433eeb34bc6b13b4e/docs/source/models/xtts.md) · [metadata GitHub](https://api.github.com/repos/coqui-ai/TTS).

<a id="anhkysuai-2026-11-23-chattts"></a>

### ChatTTS

**Repo:** [2noise/ChatTTS](https://github.com/2noise/ChatTTS) · **License:** AGPL-3.0-or-later cho mã; CC-BY-NC-4.0 cho model · **★ 40,036 (GitHub API, 2026-11-23)**

**Mục đích:** Model tổng hợp giọng đối thoại với điều khiển nhịp, khoảng ngừng và biểu cảm.

**Giá trị và cơ chế:** README phân biệt hạ tầng thuật toán với sản phẩm cộng đồng, mô tả multi-speaker và prosody cho tiếng Anh/Trung; hữu ích thử giọng hội thoại cho trợ lý.

**Giới hạn:** Weights được công bố cho học thuật/nghiên cứu và phi thương mại; không thể coi toàn pipeline AGPL mở cho mọi mục đích. Tiếng Việt chưa nằm trong danh sách hỗ trợ đã đọc. Chưa nghe/đo chất lượng.

**Cách tham khảo/tích hợp:** Thử corpus đối thoại được phép sử dụng, kiểm phát âm/pauses và quyền model trước ghép thành sản phẩm.

**Thay thế:** [Kokoro TTS](https://github.com/hexgrad/kokoro), [OpenVoice](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-openvoice), [Coqui TTS](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-coqui-tts).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`77b89ee281cd`](https://github.com/2noise/ChatTTS/commit/77b89ee281cd479f5b1a787ada330dc975ca1f2a). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/2noise/ChatTTS/blob/77b89ee281cd479f5b1a787ada330dc975ca1f2a/README.md) · [LICENSE](https://github.com/2noise/ChatTTS/blob/77b89ee281cd479f5b1a787ada330dc975ca1f2a/LICENSE) · [metadata GitHub](https://api.github.com/repos/2noise/ChatTTS).

<a id="anhkysuai-2026-11-23-openvoice"></a>

### OpenVoice

**Repo:** [myshell-ai/OpenVoice](https://github.com/myshell-ai/OpenVoice) · **License:** MIT cho V1/V2 theo LICENSE và README · **★ 38,308 (GitHub API, 2026-11-23)**

**Mục đích:** Tạo giọng theo mẫu tham chiếu với điều khiển phong cách và chuyển ngôn ngữ.

**Giá trị và cơ chế:** README phân tách màu giọng, biểu cảm/nhịp và zero-shot cross-lingual; V2 liệt kê sáu ngôn ngữ gốc, phù hợp học cách kết hợp TTS với tone-color conversion.

**Giới hạn:** Chưa chạy notebook hoặc nghe kết quả. Tuyên bố chất lượng/clone chính xác là từ tác giả; tiếng Việt không nằm trong danh sách native đã đọc. License phần mềm không thay sự cho phép dùng giọng của người khác.

**Cách tham khảo/tích hợp:** Dùng mẫu có quyền, kiểm pronunciation và chất lượng qua từng ngôn ngữ trước tích hợp dịch vụ.

**Thay thế:** [Coqui TTS](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-coqui-tts), [Real-Time Voice Cloning](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-real-time-voice-cloning), [Kokoro TTS](https://github.com/hexgrad/kokoro).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`74a1d147b17a`](https://github.com/myshell-ai/OpenVoice/commit/74a1d147b17a8c3092dd5430504bd83ef6c7eb23). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/myshell-ai/OpenVoice/blob/74a1d147b17a8c3092dd5430504bd83ef6c7eb23/README.md) · [LICENSE](https://github.com/myshell-ai/OpenVoice/blob/74a1d147b17a8c3092dd5430504bd83ef6c7eb23/LICENSE) · [metadata GitHub](https://api.github.com/repos/myshell-ai/OpenVoice).

<a id="anhkysuai-2026-11-23-real-esrgan"></a>

### Real-ESRGAN

**Repo:** [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) · **License:** BSD-3-Clause (mã); kiểm riêng điều khoản weights · **★ 37,617 (GitHub API, 2026-11-23)**

**Mục đích:** Khôi phục và tăng độ phân giải ảnh, với các model dành cho ảnh thực và anime.

**Giá trị và cơ chế:** README phân biệt model theo nội dung, cung cấp luồng suy luận Python và bản NCNN/Vulkan; hữu ích để khảo sát pipeline phục hồi ảnh/video.

**Giới hạn:** Chưa chạy suy luận hoặc đo chất lượng. Kết quả phụ thuộc loại suy giảm ảnh và weights; chi tiết được tái tạo có thể không phản ánh ảnh gốc.

**Cách tham khảo/tích hợp:** Thử một tập ảnh có bản đối chiếu, chọn model phù hợp và kiểm quyền phân phối weights trước khi đóng gói.

**Thay thế:** Upscayl, waifu2x, [Anime4K](../19-agentic-video-media/README.md#anhkysuai-2026-11-23-anime4k).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`a4abfb2979a7`](https://github.com/xinntao/Real-ESRGAN/commit/a4abfb2979a7bbff3f69f58f58ae324608821e27). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/xinntao/Real-ESRGAN/blob/a4abfb2979a7bbff3f69f58f58ae324608821e27/README.md) · [LICENSE](https://github.com/xinntao/Real-ESRGAN/blob/a4abfb2979a7bbff3f69f58f58ae324608821e27/LICENSE) · [metadata GitHub](https://api.github.com/repos/xinntao/Real-ESRGAN).

<a id="anhkysuai-2026-11-23-mockingbird"></a>

### MockingBird

**Repo:** [babysor/MockingBird](https://github.com/babysor/MockingBird) · **License:** MIT · **★ 36,856 (GitHub API, 2026-11-23)**

**Mục đích:** Tham khảo tổng hợp giọng nói tiếng Quan thoại từ mẫu giọng ngắn.

**Giá trị và cơ chế:** Dự án kế thừa hướng SV2TTS, tách encoder, synthesizer và vocoder, kèm giao diện web và cấu hình huấn luyện/suy luận.

**Giới hạn:** README thông báo không còn cập nhật tích cực; sản phẩm Noiz được giới thiệu riêng. Chưa tạo audio, kiểm chất lượng hay khả năng tiếng Việt; dependency cũ cần đánh giá lại.

**Cách tham khảo/tích hợp:** Dùng để học cấu trúc pipeline và thử với giọng đã có quyền sử dụng, đồng thời kiểm điều khoản từng bộ weights.

**Thay thế:** [OpenVoice](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-openvoice), [Real-Time Voice Cloning](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-real-time-voice-cloning), [Coqui TTS](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-coqui-tts).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`28dc5e14f12d`](https://github.com/babysor/MockingBird/commit/28dc5e14f12d7c754612af2fde8e78a4b03f8616). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/babysor/MockingBird/blob/28dc5e14f12d7c754612af2fde8e78a4b03f8616/README.md) · [LICENSE.txt](https://github.com/babysor/MockingBird/blob/28dc5e14f12d7c754612af2fde8e78a4b03f8616/LICENSE.txt) · [metadata GitHub](https://api.github.com/repos/babysor/MockingBird).

<a id="anhkysuai-2026-11-23-openpose"></a>

### OpenPose

**Repo:** [CMU-Perceptual-Computing-Lab/openpose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) · **License:** Giấy phép OpenPose tùy chỉnh, nghiên cứu phi thương mại; thương mại cần thỏa thuận · **★ 34,610 (GitHub API, 2026-11-23)**

**Mục đích:** Ước lượng keypoint cơ thể, bàn tay, khuôn mặt và bàn chân cho nhiều người trong ảnh hoặc video.

**Giá trị và cơ chế:** README mô tả pipeline hợp nhất các vùng cơ thể, cung cấp ví dụ và cấu hình build để nghiên cứu pose estimation.

**Giới hạn:** LICENSE cấp quyền nghiên cứu phi thương mại với điều kiện cụ thể; không thể suy từ mã công khai rằng được dùng thương mại. Chưa build hoặc kiểm độ chính xác và tốc độ.

**Cách tham khảo/tích hợp:** Đối chiếu giấy phép với mục đích sử dụng, kiểm toolchain và dữ liệu thử nghiệm trước khi chọn làm thành phần sản phẩm.

**Thay thế:** [mediapipe](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính), MMPose, Ultralytics YOLO.

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`5c5d96523ef9`](https://github.com/CMU-Perceptual-Computing-Lab/openpose/commit/5c5d96523ef917bd30301245fdc8343937cae48d). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/CMU-Perceptual-Computing-Lab/openpose/blob/5c5d96523ef917bd30301245fdc8343937cae48d/README.md) · [LICENSE](https://github.com/CMU-Perceptual-Computing-Lab/openpose/blob/5c5d96523ef917bd30301245fdc8343937cae48d/LICENSE) · [metadata GitHub](https://api.github.com/repos/CMU-Perceptual-Computing-Lab/openpose).

<a id="anhkysuai-2026-11-23-mmdetection"></a>

### MMDetection

**Repo:** [open-mmlab/mmdetection](https://github.com/open-mmlab/mmdetection) · **License:** Apache-2.0 · **★ 33,052 (GitHub API, 2026-11-23)**

**Mục đích:** Huấn luyện và đánh giá các mô hình phát hiện vật thể, phân đoạn instance và các bài toán liên quan.

**Giá trị và cơ chế:** README trình bày thư viện PyTorch theo module, cấu hình và model zoo; phù hợp so sánh nhiều kiến trúc trong cùng hệ sinh thái OpenMMLab.

**Giới hạn:** Chưa chạy model hoặc kiểm tổ hợp phiên bản CUDA, PyTorch và các operator. License mã không tự xác nhận quyền của mọi dataset/weights trong model zoo.

**Cách tham khảo/tích hợp:** Ghim cấu hình và checkpoint, dựng môi trường tương thích rồi kiểm metric trên dữ liệu đại diện của dự án.

**Thay thế:** PaddleDetection, [YOLOv5](../14-voice-multimodal/README.md#anhkysuai-2026-11-23-yolov5), [detectron2](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`cfd5d3a985b0`](https://github.com/open-mmlab/mmdetection/commit/cfd5d3a985b0249de009b67d04f37263e11cdf3d). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/open-mmlab/mmdetection/blob/cfd5d3a985b0249de009b67d04f37263e11cdf3d/README.md) · [LICENSE](https://github.com/open-mmlab/mmdetection/blob/cfd5d3a985b0249de009b67d04f37263e11cdf3d/LICENSE) · [metadata GitHub](https://api.github.com/repos/open-mmlab/mmdetection).

<a id="anhkysuai-2026-11-23-insightface"></a>

### InsightFace

**Repo:** [deepinsight/insightface](https://github.com/deepinsight/insightface) · **License:** MIT theo README cho SDK; SCRFD Apache-2.0; pretrained models phi thương mại · **★ 30,285 (GitHub API, 2026-11-23)**

**Mục đích:** Bộ công cụ phân tích khuôn mặt với detection, alignment, recognition và các thành phần liên quan.

**Giá trị và cơ chế:** README SDK tách rõ license mã và model tải sẵn; MODEL.LICENSE của buffalo_l ghi grant non-commercial. Bản nguồn còn mô tả dịch vụ và công cụ xử lý riêng tư.

**Giới hạn:** Không lấy LICENSE Apache của thư mục SCRFD làm license toàn repo. Chưa chạy nhận diện hoặc đánh giá sai lệch; quyền dùng weights và dữ liệu khuôn mặt cần kiểm riêng.

**Cách tham khảo/tích hợp:** Chọn module và model theo đúng phạm vi giấy phép, xác định mục đích cùng quyền xử lý dữ liệu trước khi thử nghiệm.

**Thay thế:** [deepface](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính), [opencv](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính), face_recognition.

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`c6c3af7bd2d0`](https://github.com/deepinsight/insightface/commit/c6c3af7bd2d0a0bf4b78c78437357f3521aa5d52). Đọc README gốc và SDK, license nested SCRFD và MODEL.LICENSE buffalo_l; chưa kiểm implementation hay độ chính xác model. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/deepinsight/insightface/blob/c6c3af7bd2d0a0bf4b78c78437357f3521aa5d52/README.md) · [detection/scrfd/LICENSE](https://github.com/deepinsight/insightface/blob/c6c3af7bd2d0a0bf4b78c78437357f3521aa5d52/detection/scrfd/LICENSE) · [python-package/README.md](https://github.com/deepinsight/insightface/blob/c6c3af7bd2d0a0bf4b78c78437357f3521aa5d52/python-package/README.md) · [server/backend/insightface_server/licensing/defaults/buffalo_l/MODEL.LICENSE](https://github.com/deepinsight/insightface/blob/c6c3af7bd2d0a0bf4b78c78437357f3521aa5d52/server/backend/insightface_server/licensing/defaults/buffalo_l/MODEL.LICENSE) · [metadata GitHub](https://api.github.com/repos/deepinsight/insightface).

## 6. Nguồn

- https://micdrop.dev/blog/open-source-voice-agent-frameworks · https://livekit.com/blog/best-open-source-voice-and-video-ai-agent-frameworks · https://www.forasoft.com/blog/article/pipecat-vs-livekit-agents · https://github.com/pipecat-ai/pipecat · https://techsy.io/en/blog/best-open-source-voice-agent-frameworks · https://grokipedia.com/page/List_of_open-source_voice_AI_frameworks
- https://ocdevel.com/blog/20250720-tts · https://pinggy.io/blog/best_open_source_self_hosted_text_to_speech_models/ · https://www.tryspeakeasy.io/blog/open-source-text-to-speech-2026 · https://localaimaster.com/blog/best-local-tts-models · https://www.spheron.network/blog/deploy-open-source-tts-gpu-cloud-2026/
- https://github.com/QwenLM/Qwen3-VL · https://github.com/LLaVA-VL/LLaVA-NeXT · https://github.com/EvolvingLMMs-Lab/LLaVA-OneVision-2
- https://en.wikipedia.org/wiki/ComfyUI · https://en.wikipedia.org/wiki/Automatic1111 · https://github.com/lllyasviel/Fooocus · https://insiderllm.com/guides/comfyui-vs-automatic1111-vs-fooocus/ · https://meetrix.io/blogs/fooocus-vs-automatic1111-vs-comfyui/
- Audio8 TTS (2026-10-12): https://github.com/edge0-ai/audio8_tts (clone đầy đủ) · https://huggingface.co/Audio8/Audio8-TTS-Preview-0.6b · https://huggingface.co/Audio8/Audio8-TTS-Preview-0.1b · https://audio8-ai.github.io/Audio8_TTS/ · https://deepinfra.com/Audio8/Audio8-TTS-Preview-0.6b · https://github.com/john-rocky/coreai-model-zoo/pull/47 · https://github.com/0xShug0/audio.cpp/blob/main/docs/community_models/audio8_tts.md · https://hackernoon.com/audio8-tts-preview-06b-compact-multilingual-voice-cloning · https://creativeaishow.com/audio8-tts-preview-the-free-0-6b-ai-voice-cloning-model-that-runs-on-your-cpu/ · https://huggingface.co/fishaudio/s2-pro/blob/main/LICENSE.md · https://fish.audio/fr/blog/what-we-mean-by-open-source-for-s2/

<a id="xlsx-2026-11-23"></a>

## Đánh giá bổ sung từ bảng "Top 100 GitHub AI Skills" — 23/11/2026

Phần này có **1 hồ sơ** từ bảng xlsx người dùng gửi ngày 2026-11-23; đọc bằng `git clone --depth 1`, không cài hay chạy mã upstream. Lúc đọc, REST API của GitHub bị chặn nên trong hồ sơ ★ và `pushed_at` ghi **(chưa xác minh)**; số sao lấy lại cùng ngày qua GitHub search API nằm trong `data/projects.json` và [catalog/](../catalog/README.md), `pushed_at` vẫn chưa xác minh.

<a id="xlsx-2026-11-23-liveavatar-agent-skills"></a>

### heygen-com/liveavatar-agent-skills

**Repo:** [heygen-com/liveavatar-agent-skills](https://github.com/heygen-com/liveavatar-agent-skills) · **License:** MIT (LICENSE, © 2026 HeyGen; chỉ áp cho 4 file skill, dịch vụ LiveAvatar là sản phẩm thương mại cần API key) · **★ (chưa xác minh; GitHub API bị chặn ngày 2026-11-23)**

**Mục đích:** 4 skill cho agent lập trình tích hợp avatar hội thoại thời gian thực của LiveAvatar (HeyGen): `liveavatar-demo` (dựng demo từ danh mục 4 repo mẫu), `liveavatar-integrate` (chọn lối Embed / FULL / LITE rồi hướng dẫn từng bước), `liveavatar-debug` (triệu chứng: avatar câm, âm thanh vỡ, lỗi auth), `liveavatar-feedback` (gửi góp ý cho đội LiveAvatar).

**Giá trị và cơ chế:** repo chỉ là tri thức dạng văn bản (không có mã chạy, `package.json` không có dependency). Điểm đáng học: `liveavatar-integrate` ép tách backend/frontend (`X-API-KEY` chỉ ở backend, frontend chỉ nhận `livekit_client_token`) và khuyến nghị bắt đầu bằng sandbox (`is_sandbox: true`, phiên khoảng 1 phút). `liveavatar-demo` ghi thẳng điều agent **không** làm được (không nghe được avatar nói, không tự nhập key). `liveavatar-feedback` có cổng đồng ý đúng nghĩa: SKILL.md bắt buộc trình bản tóm tắt cho người dùng, "Nothing is sent until you say yes", từ chối thì bỏ.

**Giới hạn:** phụ thuộc dịch vụ trả phí và API `api.liveavatar.com`; `liveavatar-demo` clone và cài repo bên thứ ba (4 demo, trong đó có demo dùng GPT-Live) rồi chạy `npm install`/`uv` trên máy bạn, tức là thực thi mã ngoài repo này. Không có CI, không có test, không có kiểm schema skill. Dữ liệu rời máy: lưu lượng hội thoại qua LiveAvatar/LiveKit; feedback chỉ gửi sau khi người dùng đồng ý (theo văn bản SKILL.md, chưa kiểm hành vi thực).

**Cách tham khảo/tích hợp:** dùng làm mẫu cho skill tích hợp API thương mại: lead bằng "gotcha", nhãn rõ chỗ chạy (backend/frontend) và loại auth, cổng đồng ý trước khi gửi dữ liệu. Nếu dùng thật, giữ key trong biến môi trường backend và dùng sandbox trước; kiểm từng repo demo trước khi để agent chạy `npm install`.

**Thay thế:** [LiveKit Agents](../14-voice-multimodal/README.md) (id `livekit-agents`, tự dựng pipeline STT-LLM-TTS), [Pipecat](../14-voice-multimodal/README.md) (id `pipecat`), skill video không thời gian thực của cùng hãng ở [heygen-com/skills](../19-agentic-video-media/README.md#xlsx-2026-11-23-heygen-skills).

**Bằng chứng:** `code-read`, ngày 2026-11-23, commit [`88960dc00ebb`](https://github.com/heygen-com/liveavatar-agent-skills/commit/88960dc00ebb35c128b15345a97c5aebcd89a676) (2026-09-10). Đọc README, LICENSE, package.json, `liveavatar-feedback/SKILL.md` toàn bộ, đầu `liveavatar-demo/SKILL.md` và `liveavatar-integrate/SKILL.md`; không có `.github/` nên không có CI để đọc. Chưa cài, chưa gọi API, chưa kiểm 4 repo demo.

**Nguồn:** [README.md](https://github.com/heygen-com/liveavatar-agent-skills/blob/88960dc00ebb35c128b15345a97c5aebcd89a676/README.md) · [LICENSE](https://github.com/heygen-com/liveavatar-agent-skills/blob/88960dc00ebb35c128b15345a97c5aebcd89a676/LICENSE) · [package.json](https://github.com/heygen-com/liveavatar-agent-skills/blob/88960dc00ebb35c128b15345a97c5aebcd89a676/package.json) · [skills/liveavatar-feedback/SKILL.md](https://github.com/heygen-com/liveavatar-agent-skills/blob/88960dc00ebb35c128b15345a97c5aebcd89a676/skills/liveavatar-feedback/SKILL.md) · [skills/liveavatar-demo/SKILL.md](https://github.com/heygen-com/liveavatar-agent-skills/blob/88960dc00ebb35c128b15345a97c5aebcd89a676/skills/liveavatar-demo/SKILL.md) · [skills/liveavatar-integrate/SKILL.md](https://github.com/heygen-com/liveavatar-agent-skills/blob/88960dc00ebb35c128b15345a97c5aebcd89a676/skills/liveavatar-integrate/SKILL.md) · [metadata GitHub](https://api.github.com/repos/heygen-com/liveavatar-agent-skills) (không đọc được, 403).

<a id="chuan-hoa-2026-11-23"></a>

## Chuẩn hóa bằng chứng hồ sơ cũ — 23/11/2026

Các hồ sơ dưới đây có từ trước khi kho ghi mức kiểm. Ngày 2026-11-23 mỗi repo được clone nông tại commit ghi trong bảng, đọc LICENSE, README, manifest và CI (nếu có); không cài, build hay chạy mã upstream. Nhận định cũ ở phần trên giữ nguyên; chỗ nào khác với lần đọc này được ghi trong cột Nhận định. Số sao lấy qua GitHub search API cùng ngày.

<a id="ch-ace-step-1-5"></a>

### ACE-Step 1.5

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/ace-step/ACE-Step-1.5 |
| License | MIT (mã); trọng số chưa kiểm |
| Phiên bản đã đọc | `ca1e85fe9430179831e6bc6be790c332190a3866` (commit 2026-08-29) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml; chưa chạy upstream |
| Bảo trì | Đang hoạt động (commit 2026-08-29) |
| Nhận định | Mô hình sinh nhạc mã nguồn mở có CLI, API server, Gradio UI và Docker (kể cả Jetson, XPU, ROCm). Giấy phép trọng số trên Hugging Face **(chưa xác minh)** vì chưa đọc model card. |
| Nguồn | [README.md](https://github.com/ace-step/ACE-Step-1.5/blob/ca1e85fe9430179831e6bc6be790c332190a3866/README.md) · [LICENSE](https://github.com/ace-step/ACE-Step-1.5/blob/ca1e85fe9430179831e6bc6be790c332190a3866/LICENSE) · [pyproject.toml](https://github.com/ace-step/ACE-Step-1.5/blob/ca1e85fe9430179831e6bc6be790c332190a3866/pyproject.toml) |

<a id="ch-audio8-tts"></a>

### Audio8 TTS

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/Edge0-AI/Audio8_TTS |
| License | Apache-2.0 (mã và hai bản 0.6B); 0.1B dùng Audio8 Community License v1.0 |
| Phiên bản đã đọc | `aef426db7229b93c8cb9a00c7c054b2b234e2979` (commit 2026-11-16) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, NOTICE, pyproject.toml; chưa chạy upstream |
| Bảo trì | Đang hoạt động (commit 2026-11-16) |
| Nhận định | TTS gọn cho voice cloning zero-shot, kèm ONNX INT8 cho CPU và llama.cpp/GGUF. Chất lượng từng ngôn ngữ khác nhau theo chính README; không có ONNX cho Realistic Air; số liệu chất lượng là của tác giả **(chưa xác minh)**. |
| Nguồn | [README.md](https://github.com/Edge0-AI/Audio8_TTS/blob/aef426db7229b93c8cb9a00c7c054b2b234e2979/README.md) · [LICENSE](https://github.com/Edge0-AI/Audio8_TTS/blob/aef426db7229b93c8cb9a00c7c054b2b234e2979/LICENSE) · [NOTICE](https://github.com/Edge0-AI/Audio8_TTS/blob/aef426db7229b93c8cb9a00c7c054b2b234e2979/NOTICE) · [pyproject.toml](https://github.com/Edge0-AI/Audio8_TTS/blob/aef426db7229b93c8cb9a00c7c054b2b234e2979/pyproject.toml) |

<a id="ch-audioseal"></a>

### AudioSeal

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/facebookresearch/audioseal |
| License | MIT |
| Phiên bản đã đọc | `1496f7662d6aa625602bb0dcd1b4997b63b47609` (commit 2026-11-03) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml; chưa chạy upstream |
| Bảo trì | Đang hoạt động (commit 2026-11-03) |
| Nhận định | Watermark âm thanh định vị theo đoạn gồm generator và detector, có mã huấn luyện. Khả năng chống tấn công gỡ watermark là tuyên bố của tác giả **(chưa xác minh)**. |
| Nguồn | [README.md](https://github.com/facebookresearch/audioseal/blob/1496f7662d6aa625602bb0dcd1b4997b63b47609/README.md) · [LICENSE](https://github.com/facebookresearch/audioseal/blob/1496f7662d6aa625602bb0dcd1b4997b63b47609/LICENSE) · [pyproject.toml](https://github.com/facebookresearch/audioseal/blob/1496f7662d6aa625602bb0dcd1b4997b63b47609/pyproject.toml) |

<a id="ch-eva-servicenow"></a>

### EVA (ServiceNow)

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/ServiceNow/eva |
| License | MIT |
| Phiên bản đã đọc | `5a79590f3fc68f5c27a844729ca5160c54e3526b` (commit 2026-11-18) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml, THIRD_PARTY_NOTICES; chưa chạy upstream |
| Bảo trì | Đang hoạt động (commit 2026-11-18) |
| Nhận định | Khung đánh giá voice agent hội thoại nhiều lượt theo hai trục Accuracy và Experience, kiến trúc bot-to-bot, kèm bộ nhiễu/accent/kết nối kém (accent cần ElevenLabs caller). Kết quả 12 hệ thống là số của tác giả **(chưa xác minh)**. |
| Nguồn | [README.md](https://github.com/ServiceNow/eva/blob/5a79590f3fc68f5c27a844729ca5160c54e3526b/README.md) · [LICENSE](https://github.com/ServiceNow/eva/blob/5a79590f3fc68f5c27a844729ca5160c54e3526b/LICENSE) · [pyproject.toml](https://github.com/ServiceNow/eva/blob/5a79590f3fc68f5c27a844729ca5160c54e3526b/pyproject.toml) · [THIRD_PARTY_NOTICES](https://github.com/ServiceNow/eva/blob/5a79590f3fc68f5c27a844729ca5160c54e3526b/THIRD_PARTY_NOTICES) |

<a id="ch-fish-audio-s2-pro"></a>

### Fish Audio S2 Pro

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/fishaudio/fish-speech |
| License | Fish Audio Community License v1.0 (mã và Drama 3; trọng số S2-Pro vẫn Research License) — khác catalog cũ "Fish Audio Research License" |
| Phiên bản đã đọc | `0f8a12e8a651062fdee9c33a894bdccd3a8513f1` (commit 2026-10-30) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml; chưa chạy upstream |
| Bảo trì | Đang hoạt động (commit 2026-10-30) |
| Nhận định | Mã và model TTS Fish Audio; README khuyên dùng SGLang-Omni/vLLM-Omni để suy luận hiệu quả. Không phải mã nguồn mở theo OSI; mọi dùng thương mại phải đọc điều kiện doanh thu và cấm dịch vụ hosted. Hồ sơ cũ ghi S2 Pro là trọng tâm, nay đã lỗi thời. |
| Nguồn | [README.md](https://github.com/fishaudio/fish-speech/blob/0f8a12e8a651062fdee9c33a894bdccd3a8513f1/README.md) · [LICENSE](https://github.com/fishaudio/fish-speech/blob/0f8a12e8a651062fdee9c33a894bdccd3a8513f1/LICENSE) · [pyproject.toml](https://github.com/fishaudio/fish-speech/blob/0f8a12e8a651062fdee9c33a894bdccd3a8513f1/pyproject.toml) |

<a id="ch-flux-2"></a>

### FLUX.2

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/black-forest-labs/flux2 |
| License | Apache-2.0 (mã); trọng số tùy bản (4B Apache-2.0; 9B/dev FLUX Non-Commercial) |
| Phiên bản đã đọc | `50fe5162777813d869182b139e83b10743caef15` (commit 2026-03-12) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE.md, pyproject.toml, model_licenses/LICENSE-FLUX-NON-COMMERICAL; chưa chạy upstream |
| Bảo trì | Ít hoạt động (commit cuối 2026-03-12) |
| Nhận định | Mã suy luận tối thiểu cho tạo/sửa ảnh của FLUX.2 (family klein và dev). Chỉ bản 4B dùng thương mại được theo README; 9B/dev cấm thương mại và sản xuất. Commit cuối 2026-03-12 nên coi là ít hoạt động. |
| Nguồn | [README.md](https://github.com/black-forest-labs/flux2/blob/50fe5162777813d869182b139e83b10743caef15/README.md) · [LICENSE.md](https://github.com/black-forest-labs/flux2/blob/50fe5162777813d869182b139e83b10743caef15/LICENSE.md) · [pyproject.toml](https://github.com/black-forest-labs/flux2/blob/50fe5162777813d869182b139e83b10743caef15/pyproject.toml) · [LICENSE-FLUX-NON-COMMERICAL](https://github.com/black-forest-labs/flux2/blob/50fe5162777813d869182b139e83b10743caef15/model_licenses/LICENSE-FLUX-NON-COMMERICAL) |

<a id="ch-fooocus"></a>

### Fooocus

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/lllyasviel/Fooocus |
| License | GPL-3.0 |
| Phiên bản đã đọc | `ae05379cc97bc4361ec8b4ec90193dab21be763f` (commit 2025-09-02) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc readme.md, LICENSE, fooocus_version.py; chưa chạy upstream |
| Bảo trì | Ít hoạt động (commit cuối 2025-09-02) |
| Nhận định | Phần mềm tạo ảnh offline dựa trên SDXL với Gradio UI. GPL-3.0 là copyleft nên cần cân nhắc khi nhúng; chỉ sửa lỗi nên không phù hợp để theo kịp model mới (README tự giới thiệu WebUI Forge, ComfyUI). |
| Nguồn | [readme.md](https://github.com/lllyasviel/Fooocus/blob/ae05379cc97bc4361ec8b4ec90193dab21be763f/readme.md) · [LICENSE](https://github.com/lllyasviel/Fooocus/blob/ae05379cc97bc4361ec8b4ec90193dab21be763f/LICENSE) · [fooocus_version.py](https://github.com/lllyasviel/Fooocus/blob/ae05379cc97bc4361ec8b4ec90193dab21be763f/fooocus_version.py) |

<a id="ch-gpt-sovits"></a>

### GPT-SoVITS

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/RVC-Boss/GPT-SoVITS |
| License | MIT |
| Phiên bản đã đọc | `6d51ffceafbf240145619af4c92408a6e54b7924` (commit 2026-11-12) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE; chưa chạy upstream |
| Bảo trì | Đang hoạt động (commit 2026-11-12) |
| Nhận định | WebUI TTS/voice conversion few-shot (1 phút dữ liệu) kèm công cụ tách giọng, cắt dữ liệu, ASR tiếng Trung. Chưa kiểm giấy phép các model tiền huấn luyện đi kèm **(chưa xác minh)**; công nghệ nhân bản giọng cần cơ chế đồng ý và gắn nhãn. |
| Nguồn | [README.md](https://github.com/RVC-Boss/GPT-SoVITS/blob/6d51ffceafbf240145619af4c92408a6e54b7924/README.md) · [LICENSE](https://github.com/RVC-Boss/GPT-SoVITS/blob/6d51ffceafbf240145619af4c92408a6e54b7924/LICENSE) |

<a id="ch-handy"></a>

### Handy

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/cjpais/Handy |
| License | MIT |
| Phiên bản đã đọc | `939c9573a346859016de1f9d87369a9765af1671` (commit 2026-11-21) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, package.json; chưa chạy upstream |
| Bảo trì | Đang hoạt động (commit 2026-11-21) |
| Nhận định | Ứng dụng desktop Tauri chuyển giọng thành văn bản hoàn toàn offline (Whisper) và dán vào ô đang chọn. Tuyên bố riêng tư/không gửi dữ liệu là của tác giả **(chưa xác minh)**; chưa đọc mã mạng. |
| Nguồn | [README.md](https://github.com/cjpais/Handy/blob/939c9573a346859016de1f9d87369a9765af1671/README.md) · [LICENSE](https://github.com/cjpais/Handy/blob/939c9573a346859016de1f9d87369a9765af1671/LICENSE) · [package.json](https://github.com/cjpais/Handy/blob/939c9573a346859016de1f9d87369a9765af1671/package.json) |

<a id="ch-jiwer"></a>

### JiWER

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/jitsi/jiwer |
| License | Apache-2.0 |
| Phiên bản đã đọc | `2227002889f20f3fb19d523eeb322732cb67b431` (commit 2026-04-16) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml; chưa chạy upstream |
| Bảo trì | Ít hoạt động (commit cuối 2026-04-16) |
| Nhận định | Thư viện Python nhỏ tính WER, MER, WIL, WIP, CER qua RapidFuzz. Kết quả phụ thuộc bước chuẩn hóa văn bản do người dùng định nghĩa; phù hợp cổng CI vì nhẹ. |
| Nguồn | [README.md](https://github.com/jitsi/jiwer/blob/2227002889f20f3fb19d523eeb322732cb67b431/README.md) · [LICENSE](https://github.com/jitsi/jiwer/blob/2227002889f20f3fb19d523eeb322732cb67b431/LICENSE) · [pyproject.toml](https://github.com/jitsi/jiwer/blob/2227002889f20f3fb19d523eeb322732cb67b431/pyproject.toml) |

<a id="ch-kokoro-tts"></a>

### Kokoro TTS

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/hexgrad/kokoro |
| License | Apache-2.0 |
| Phiên bản đã đọc | `dfb907a02bba8152ca444717ca5d78747ccb4bec` (commit 2025-08-06) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml; chưa chạy upstream |
| Bảo trì | Ít hoạt động (commit cuối 2025-08-06) |
| Nhận định | Thư viện suy luận cho model TTS Kokoro-82M (open-weight, README nói trọng số Apache). Giấy phép trọng số trên Hugging Face **(chưa xác minh)**; repo đứng yên, không có CI. |
| Nguồn | [README.md](https://github.com/hexgrad/kokoro/blob/dfb907a02bba8152ca444717ca5d78747ccb4bec/README.md) · [LICENSE](https://github.com/hexgrad/kokoro/blob/dfb907a02bba8152ca444717ca5d78747ccb4bec/LICENSE) · [pyproject.toml](https://github.com/hexgrad/kokoro/blob/dfb907a02bba8152ca444717ca5d78747ccb4bec/pyproject.toml) |

<a id="ch-livekit-agents"></a>

### LiveKit Agents

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/livekit/agents |
| License | Apache-2.0 (mã); model turn detection: LiveKit Model License |
| Phiên bản đã đọc | `8b202a2abc49db9339b2e4ae3639293e58aeabfc` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, MODEL_LICENSE, NOTICE; chưa chạy upstream |
| Bảo trì | Đang hoạt động (commit 2026-11-23) |
| Nhận định | Framework Python dựng agent thời gian thực (STT-LLM-TTS/Realtime API, WebRTC, telephony, MCP, test framework). Model turn detection bị ràng buộc dùng với framework này; nhiều workflow (tests, evals, release-gate) chỉ biết tên. |
| Nguồn | [README.md](https://github.com/livekit/agents/blob/8b202a2abc49db9339b2e4ae3639293e58aeabfc/README.md) · [LICENSE](https://github.com/livekit/agents/blob/8b202a2abc49db9339b2e4ae3639293e58aeabfc/LICENSE) · [MODEL_LICENSE](https://github.com/livekit/agents/blob/8b202a2abc49db9339b2e4ae3639293e58aeabfc/MODEL_LICENSE) · [NOTICE](https://github.com/livekit/agents/blob/8b202a2abc49db9339b2e4ae3639293e58aeabfc/NOTICE) |

<a id="ch-llava-next"></a>

### LLaVA-NeXT

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/LLaVA-VL/LLaVA-NeXT |
| License | Apache-2.0 |
| Phiên bản đã đọc | `bce12e479bc4dfee2b9c50c88137b01ff51bd483` (commit 2026-06-15) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml; chưa chạy upstream |
| Bảo trì | Ít hoạt động (commit cuối 2026-06-15) |
| Nhận định | Mã LLaVA-NeXT/Video/Critic cho mô hình đa phương thức. Pipeline huấn luyện đã chuyển sang repo khác; dữ liệu và checkpoint chịu license gốc riêng theo README nên phải kiểm từng checkpoint. |
| Nguồn | [README.md](https://github.com/LLaVA-VL/LLaVA-NeXT/blob/bce12e479bc4dfee2b9c50c88137b01ff51bd483/README.md) · [LICENSE](https://github.com/LLaVA-VL/LLaVA-NeXT/blob/bce12e479bc4dfee2b9c50c88137b01ff51bd483/LICENSE) · [pyproject.toml](https://github.com/LLaVA-VL/LLaVA-NeXT/blob/bce12e479bc4dfee2b9c50c88137b01ff51bd483/pyproject.toml) |

<a id="ch-open-asr-leaderboard"></a>

### Open ASR Leaderboard

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/huggingface/open_asr_leaderboard |
| License | Apache-2.0 |
| Phiên bản đã đọc | `c4696193a333f7948cb113dc93bb54f661bd9a0b` (commit 2026-11-20) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE; chưa chạy upstream |
| Bảo trì | Đang hoạt động (commit 2026-11-20) |
| Nhận định | Khung đo ASR trung lập (short-form, long-form, multilingual) với bộ dữ liệu công khai trên Hugging Face. Tập riêng tư không công khai nên không tự tái lập được phần đó; kết quả bảng xếp hạng **(chưa xác minh)** ở đây. |
| Nguồn | [README.md](https://github.com/huggingface/open_asr_leaderboard/blob/c4696193a333f7948cb113dc93bb54f661bd9a0b/README.md) · [LICENSE](https://github.com/huggingface/open_asr_leaderboard/blob/c4696193a333f7948cb113dc93bb54f661bd9a0b/LICENSE) |

<a id="ch-picovoice-speech-to-text-benchmark"></a>

### Picovoice Speech-to-Text Benchmark

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/Picovoice/speech-to-text-benchmark |
| License | Apache-2.0 |
| Phiên bản đã đọc | `272be8f2244c10dfb2994f192bd6390982b17a5d` (commit 2026-11-16) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE; chưa chạy upstream |
| Bảo trì | Đang hoạt động (commit 2026-11-16) |
| Nhận định | Khung nhỏ đo WER, độ trễ, bộ nhớ trên LibriSpeech, TED-LIUM, Common Voice, MLS... Dùng khung đo được, nhưng bảng kết quả trong repo là số của nhà bán **(chưa xác minh)**. |
| Nguồn | [README.md](https://github.com/Picovoice/speech-to-text-benchmark/blob/272be8f2244c10dfb2994f192bd6390982b17a5d/README.md) · [LICENSE](https://github.com/Picovoice/speech-to-text-benchmark/blob/272be8f2244c10dfb2994f192bd6390982b17a5d/LICENSE) |

<a id="ch-pipecat"></a>

### Pipecat

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/pipecat-ai/pipecat |
| License | BSD-2-Clause |
| Phiên bản đã đọc | `218a7f83635639c6a36ed45747a6644fdc1eeeff` (commit 2026-11-22) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml; chưa chạy upstream |
| Bảo trì | Đang hoạt động (commit 2026-11-22) |
| Nhận định | Framework Python dựng agent thoại và đa phương thức với pipeline plugin (hơn 70 mục trong services), có thư mục evals. Rủi ro ở cấp tích hợp: mỗi provider có license/điều khoản riêng. |
| Nguồn | [README.md](https://github.com/pipecat-ai/pipecat/blob/218a7f83635639c6a36ed45747a6644fdc1eeeff/README.md) · [LICENSE](https://github.com/pipecat-ai/pipecat/blob/218a7f83635639c6a36ed45747a6644fdc1eeeff/LICENSE) · [pyproject.toml](https://github.com/pipecat-ai/pipecat/blob/218a7f83635639c6a36ed45747a6644fdc1eeeff/pyproject.toml) |

<a id="ch-qwen3-vl"></a>

### Qwen3-VL

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/QwenLM/Qwen3-VL |
| License | Apache-2.0 |
| Phiên bản đã đọc | `96588727e44c78b25ba03ea03b8e12f7e64fd0da` (commit 2026-01-30) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE; chưa chạy upstream |
| Bảo trì | Ít hoạt động (commit cuối 2026-01-30) |
| Nhận định | Repo mã, cookbook, evaluation, finetune cho Qwen3-VL (agent GUI, 2D/3D grounding, video dài). License từng checkpoint trên Hugging Face chưa đọc **(chưa xác minh)**; theo dõi model card thay vì repo. |
| Nguồn | [README.md](https://github.com/QwenLM/Qwen3-VL/blob/96588727e44c78b25ba03ea03b8e12f7e64fd0da/README.md) · [LICENSE](https://github.com/QwenLM/Qwen3-VL/blob/96588727e44c78b25ba03ea03b8e12f7e64fd0da/LICENSE) |

<a id="ch-stable-diffusion-webui"></a>

### Stable Diffusion WebUI

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/AUTOMATIC1111/stable-diffusion-webui |
| License | AGPL-3.0 (khớp catalog) |
| Phiên bản đã đọc | `82a973c04367123ae98bd9abdf80d9eda9b910e2` (commit 2024-07-27) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE.txt, package.json (manifest chỉ trích dòng name/version/license); chưa chạy upstream |
| Bảo trì | Commit cuối trên nhánh mặc định 2024-07-27; README không tự tuyên bố ngừng. Chỉ kiểm nhánh mặc định. |
| Nhận định | Giao diện web Gradio cho Stable Diffusion (txt2img, img2img, inpaint, textual inversion, extras). Nhánh mặc định không có commit nào từ 2024-07-27, khớp nhận định "dừng phát triển" của catalog; hệ sinh thái extension vẫn là lý do tham khảo. |
| Nguồn | [README](https://github.com/AUTOMATIC1111/stable-diffusion-webui/blob/82a973c04367123ae98bd9abdf80d9eda9b910e2/README.md) · [LICENSE](https://github.com/AUTOMATIC1111/stable-diffusion-webui/blob/82a973c04367123ae98bd9abdf80d9eda9b910e2/LICENSE.txt) · [package.json](https://github.com/AUTOMATIC1111/stable-diffusion-webui/blob/82a973c04367123ae98bd9abdf80d9eda9b910e2/package.json) |

<a id="ch-ten-framework"></a>

### TEN Framework

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/TEN-framework/ten-framework |
| License | Apache-2.0 kèm điều kiện bổ sung của Agora (KHÁC catalog ghi Apache-2.0 thuần) |
| Phiên bản đã đọc | `60020b9d97940fbdb137635cc81c946ae910d127` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, package.json (manifest chỉ trích dòng name/version/license); chưa chạy upstream |
| Bảo trì | Commit cuối 2026-11-23; có nhiều workflow CI (chỉ xem tên file). |
| Nhận định | Framework dựng agent hội thoại giọng nói thời gian thực nhiều module, có nhiều ví dụ trong ai_agents. Giấy phép là Apache-2.0 kèm điều kiện: cấm host trên thiết bị đầu cuối người dùng và cấm triển khai cạnh tranh với dịch vụ của Agora; không nên coi là Apache thuần. |
| Nguồn | [README](https://github.com/TEN-framework/ten-framework/blob/60020b9d97940fbdb137635cc81c946ae910d127/README.md) · [LICENSE](https://github.com/TEN-framework/ten-framework/blob/60020b9d97940fbdb137635cc81c946ae910d127/LICENSE) · [package.json](https://github.com/TEN-framework/ten-framework/blob/60020b9d97940fbdb137635cc81c946ae910d127/package.json) |

<a id="ch-ultraeval-audio"></a>

### UltraEval-Audio

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/OpenBMB/UltraEval-Audio |
| License | Apache-2.0 (khớp catalog) |
| Phiên bản đã đọc | `6e842c974ffc4d154eb910435872577735726320` (commit 2026-11-19) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml (manifest chỉ trích dòng name/version/license); chưa chạy upstream |
| Bảo trì | Commit cuối 2026-11-19, mới hơn mốc 28/10/2026 trong catalog. |
| Nhận định | Khung đánh giá audio foundation model: README nêu 34 benchmark, 10 ngôn ngữ, 12 nhóm tác vụ, có thư mục replication với lệnh tái lập (các con số là tuyên bố của tác giả, chưa xác minh). Runtime cô lập qua IPC để tránh xung đột phụ thuộc. |
| Nguồn | [README](https://github.com/OpenBMB/UltraEval-Audio/blob/6e842c974ffc4d154eb910435872577735726320/README.md) · [LICENSE](https://github.com/OpenBMB/UltraEval-Audio/blob/6e842c974ffc4d154eb910435872577735726320/LICENSE) · [pyproject.toml](https://github.com/OpenBMB/UltraEval-Audio/blob/6e842c974ffc4d154eb910435872577735726320/pyproject.toml) |

<a id="ch-utmosv2"></a>

### UTMOSv2

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/sarulab-speech/UTMOSv2 |
| License | MIT (khớp catalog) |
| Phiên bản đã đọc | `cc2700db57bb83ee13dc31ebe1b868c254e15d09` (commit 2026-04-02) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml (manifest chỉ trích dòng name/version/license); chưa chạy upstream |
| Bảo trì | Commit cuối 2026-04-02 (khoảng 7,5 tháng trước thời điểm kiểm). |
| Nhận định | Triển khai chính thức hệ T05 dự đoán MOS độ tự nhiên giọng tổng hợp (VoiceMOS 2024 Track 1, SLT 2024); thành tích hạng 1/2 là tuyên bố của tác giả **(chưa xác minh)**. Có test, CI lint/mypy; độ chính xác với tiếng Việt chưa được nêu trong README. |
| Nguồn | [README](https://github.com/sarulab-speech/UTMOSv2/blob/cc2700db57bb83ee13dc31ebe1b868c254e15d09/README.md) · [LICENSE](https://github.com/sarulab-speech/UTMOSv2/blob/cc2700db57bb83ee13dc31ebe1b868c254e15d09/LICENSE) · [pyproject.toml](https://github.com/sarulab-speech/UTMOSv2/blob/cc2700db57bb83ee13dc31ebe1b868c254e15d09/pyproject.toml) |

<a id="ch-vibevoice"></a>

### VibeVoice

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/microsoft/VibeVoice |
| License | MIT (khớp catalog) |
| Phiên bản đã đọc | `16fb2cb1217c9934a886e1948ffb06120caa2df5` (commit 2026-10-08) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml (manifest chỉ trích dòng name/version/license); chưa chạy upstream |
| Bảo trì | Commit cuối 2026-10-08; không có thư mục .github. |
| Nhận định | Họ mô hình giọng của Microsoft: ASR 7B, ASR streaming (tin tức 2026-09-03), có thư mục finetuning-asr và vllm_plugin. README ghi 2025-09-05 đã gỡ mã VibeVoice-TTS vì bị dùng sai mục đích; không có .github nên không có CI, khớp catalog. |
| Nguồn | [README](https://github.com/microsoft/VibeVoice/blob/16fb2cb1217c9934a886e1948ffb06120caa2df5/README.md) · [LICENSE](https://github.com/microsoft/VibeVoice/blob/16fb2cb1217c9934a886e1948ffb06120caa2df5/LICENSE) · [pyproject.toml](https://github.com/microsoft/VibeVoice/blob/16fb2cb1217c9934a886e1948ffb06120caa2df5/pyproject.toml) |

<a id="ch-voicebox"></a>

### Voicebox

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/jamiepine/voicebox |
| License | MIT (khớp catalog) |
| Phiên bản đã đọc | `8af7efe62fab8d33e2a5dfbedabaa45f68a5184f` (commit 2026-10-07) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, package.json (manifest chỉ trích dòng name/version/license); chưa chạy upstream |
| Bảo trì | Commit cuối 2026-10-07; package.json 0.6.0 (catalog nhắc tag v0.5.0, chưa kiểm tag). Có CI (ci.yml, release.yml; chỉ xem tên). |
| Nhận định | Voice studio chạy cục bộ: nhân bản giọng, TTS nhiều engine, dictation, tích hợp agent; README nói do luồng Capy điều phối bảo trì. README xác nhận chưa có binary dựng sẵn cho Linux (build từ nguồn). Có RESPONSIBLE_USE.md. |
| Nguồn | [README](https://github.com/jamiepine/voicebox/blob/8af7efe62fab8d33e2a5dfbedabaa45f68a5184f/README.md) · [LICENSE](https://github.com/jamiepine/voicebox/blob/8af7efe62fab8d33e2a5dfbedabaa45f68a5184f/LICENSE) · [package.json](https://github.com/jamiepine/voicebox/blob/8af7efe62fab8d33e2a5dfbedabaa45f68a5184f/package.json) |

<a id="ch-voicestudio"></a>

### VoiceStudio

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/debpalash/VoiceStudio |
| License | AGPL-3.0-only, có bản license thương mại và CLA (khớp catalog) |
| Phiên bản đã đọc | `1214e264d9e4facef560e1583370edbc7a6beff7` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, package.json, pyproject.toml, LICENSE-NOTICE.md (manifest chỉ trích dòng name/version/license); chưa chạy upstream |
| Bảo trì | Commit cuối 2026-11-23; có nhiều workflow CI (chỉ xem tên). |
| Nhận định | Studio giọng chạy cục bộ (nhân bản, dubbing, dictation, transcribe). AGPL cho mã ứng dụng, cho phép dùng thương mại theo AGPL; bản license thương mại và tính năng Pro bán riêng. Trọng số mặc định OmniVoice là CC-BY-NC (không thương mại) theo README: phải kiểm license từng model. |
| Nguồn | [README](https://github.com/debpalash/VoiceStudio/blob/1214e264d9e4facef560e1583370edbc7a6beff7/README.md) · [LICENSE](https://github.com/debpalash/VoiceStudio/blob/1214e264d9e4facef560e1583370edbc7a6beff7/LICENSE) · [package.json](https://github.com/debpalash/VoiceStudio/blob/1214e264d9e4facef560e1583370edbc7a6beff7/package.json) · [pyproject.toml](https://github.com/debpalash/VoiceStudio/blob/1214e264d9e4facef560e1583370edbc7a6beff7/pyproject.toml) · [LICENSE-NOTICE.md](https://github.com/debpalash/VoiceStudio/blob/1214e264d9e4facef560e1583370edbc7a6beff7/LICENSE-NOTICE.md) |

<a id="ch-voxcpm"></a>

### VoxCPM

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/OpenBMB/VoxCPM |
| License | Apache-2.0 (khớp catalog; README nói cả weights) |
| Phiên bản đã đọc | `300e4260b509066151d623dc9c0aa922cf82232b` (commit 2026-11-09) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml (manifest chỉ trích dòng name/version/license); chưa chạy upstream |
| Bảo trì | Commit cuối 2026-11-09. |
| Nhận định | TTS không tokenizer (VoxCPM2): đa ngôn ngữ, thiết kế giọng, nhân bản giọng, có WebUI và LoRA fine-tune. README khẳng định weights và code đều Apache-2.0 (phần weights chỉ là tuyên bố trong README, chưa đối chiếu trang model). |
| Nguồn | [README](https://github.com/OpenBMB/VoxCPM/blob/300e4260b509066151d623dc9c0aa922cf82232b/README.md) · [LICENSE](https://github.com/OpenBMB/VoxCPM/blob/300e4260b509066151d623dc9c0aa922cf82232b/LICENSE) · [pyproject.toml](https://github.com/OpenBMB/VoxCPM/blob/300e4260b509066151d623dc9c0aa922cf82232b/pyproject.toml) |

<a id="ch-whisper"></a>

### Whisper

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/openai/whisper |
| License | MIT (khớp catalog) |
| Phiên bản đã đọc | `86098128c0b4f24f0e2aa2994de830614b474227` (commit 2026-08-31) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml (manifest chỉ trích dòng name/version/license); chưa chạy upstream |
| Bảo trì | Commit cuối 2026-08-31. |
| Nhận định | Mô hình nhận dạng giọng nói đa tác vụ của OpenAI (ASR, dịch, nhận diện ngôn ngữ), gói PyPI openai-whisper. Mã và weights phát hành MIT theo README/LICENSE; nhịp commit thưa, repo chủ yếu ổn định. |
| Nguồn | [README](https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/README.md) · [LICENSE](https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/LICENSE) · [pyproject.toml](https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/pyproject.toml) |

<a id="ch-whisper-cpp"></a>

### whisper.cpp

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/ggml-org/whisper.cpp |
| License | MIT (khớp catalog) |
| Phiên bản đã đọc | `96ec4d9823e9d0211944172da35f9f29134af990` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE (manifest chỉ trích dòng name/version/license); chưa chạy upstream |
| Bảo trì | Commit cuối 2026-11-23; nhiều workflow CI (chỉ xem tên file). |
| Nhận định | Suy luận Whisper bằng C/C++ thuần, không phụ thuộc, tối ưu Apple Silicon, có binding nhiều ngôn ngữ và nhiều backend phần cứng (xem thư mục ggml, bindings). |
| Nguồn | [README](https://github.com/ggml-org/whisper.cpp/blob/96ec4d9823e9d0211944172da35f9f29134af990/README.md) · [LICENSE](https://github.com/ggml-org/whisper.cpp/blob/96ec4d9823e9d0211944172da35f9f29134af990/LICENSE) |

<a id="nt-2026-11-23"></a>

## Nâng trần theo khoảng trống — 23/11/2026

Phần này có các hồ sơ mới của đợt nâng trần: mười trinh sát tìm trên internet và GitHub những mảng mà chuyên mục còn thiếu hoặc chỉ có hồ sơ cũ, rồi mỗi repo được clone nông tại một commit cố định, đọc LICENSE, README, ít nhất một file triển khai thật và CI nếu có; không cài hay chạy mã upstream. Mô tả của trinh sát nhiều chỗ sai so với mã thật, và các chỗ đó được sửa ngay trong từng hồ sơ. Số sao lấy sau bằng GitHub search API nên có thể để trống.

<a id="nt-speechbrain-toolkit"></a>

### SpeechBrain

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/speechbrain/speechbrain |
| License | Apache-2.0 (mã); license từng model pretrained trên Hugging Face khác nhau (chưa xác minh) |
| Phiên bản đã đọc | `c0241278f93ef02cd5191f03caf4e5f8e1292bf6` (commit 2026-10-14) |
| Kiểm chứng | 2026-11-23; code-read; đã đọc README.md, LICENSE, speechbrain/inference/interfaces.py, recipes/CommonVoice/common_voice_prepare.py; chưa chạy upstream |
| Khoảng trống lấp | ASR/TTS tiếng Việt (chỉ là nền huấn luyện, không có recipe tiếng Việt sẵn) |
| Cơ chế đáng học | - Tách dữ liệu, mô hình, siêu tham số: mỗi recipe là `train.py` cộng `hparams/train.yaml` (HyperPyYAML), lớp `Brain` trong `speechbrain/core.py` có `compute_objectives`, `fit`, `evaluate` làm khung huấn luyện chung.<br>- `recipes/CommonVoice/common_voice_prepare.py`: `prepare_common_voice(language=...)` và `language_specific_preprocess` chuẩn hóa văn bản riêng cho en, fr, it, rw, de, ar; ja và zh-CN đếm theo ký tự khi lọc câu quá ngắn; không có nhánh riêng cho `vi` (tiếng Việt chỉ đi qua phần lọc chung, cần tự thêm chuẩn hóa dấu).<br>- `recipes/CommonVoice/ASR/transformer/hparams/train_hf_whisper.yaml`: tinh chỉnh Whisper (`openai/whisper-medium`) với `language` chọn theo mã CommonVoice, cho thấy đường fine-tune Whisper ngôn ngữ mới.<br>- `PERFORMANCE.md` và `.github/workflows/pythonapp.yml`: bảng kết quả theo recipe kèm link checkpoint; CI chạy `tests/consistency`, `tests/unittests`, doctest và `tests/integration`. |
| Tiêu chí và cách kiểm | CI (`pythonapp.yml`, đã mở) chạy Python 3.11 và 3.14 trên CPU: consistency, unit, doctest, integration; không huấn luyện đủ recipe nên số trong `PERFORMANCE.md` là kết quả do tác giả báo (chưa xác minh). `tests/consistency` kiểm tính nhất quán yaml/recipe/docstring bằng máy. |
| Giới hạn và rủi ro | `speechbrain/inference/interfaces.py` `foreign_class` tải `custom.py` từ nguồn model rồi import: docstring tự cảnh báo có thể chạy mã tùy ý, chỉ dùng với nguồn tin cậy. Không có recipe hay hparams tiếng Việt; ASR tiếng Việt còn phải kiểm dữ liệu và license (license dữ liệu CommonVoice và các tập khác phải kiểm riêng, repo không cấp). License model pretrained tách khỏi mã Apache-2.0. Dự án lớn, nhiều phụ thuộc và nặng cho việc chỉ cần suy luận. |
| So với | `whisper`, `faster-whisper`, `funasr`, `sherpa-onnx`, `speech` (NVIDIA-NeMo/Speech): SpeechBrain mạnh ở huấn luyện từ đầu và nghiên cứu; Whisper và FunASR mạnh hơn khi cần dùng ngay. Tiếng Việt đã có `phowhisper`, `gipformer`. |
| Nguồn | [README.md](https://github.com/speechbrain/speechbrain/blob/c0241278f93ef02cd5191f03caf4e5f8e1292bf6/README.md) · [LICENSE](https://github.com/speechbrain/speechbrain/blob/c0241278f93ef02cd5191f03caf4e5f8e1292bf6/LICENSE) · [interfaces.py](https://github.com/speechbrain/speechbrain/blob/c0241278f93ef02cd5191f03caf4e5f8e1292bf6/speechbrain/inference/interfaces.py) · [common_voice_prepare.py](https://github.com/speechbrain/speechbrain/blob/c0241278f93ef02cd5191f03caf4e5f8e1292bf6/recipes/CommonVoice/common_voice_prepare.py) · [train_hf_whisper.yaml](https://github.com/speechbrain/speechbrain/blob/c0241278f93ef02cd5191f03caf4e5f8e1292bf6/recipes/CommonVoice/ASR/transformer/hparams/train_hf_whisper.yaml) · [pythonapp.yml](https://github.com/speechbrain/speechbrain/blob/c0241278f93ef02cd5191f03caf4e5f8e1292bf6/.github/workflows/pythonapp.yml) · [README.md](https://github.com/speechbrain/speechbrain/blob/c0241278f93ef02cd5191f03caf4e5f8e1292bf6/tests/README.md) · [PERFORMANCE.md](https://github.com/speechbrain/speechbrain/blob/c0241278f93ef02cd5191f03caf4e5f8e1292bf6/PERFORMANCE.md) |

<a id="nt-kyutai-delayed-streams"></a>

### Kyutai Delayed Streams Modeling (STT/TTS)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/kyutai-labs/delayed-streams-modeling |
| License | Mã MIT (Python, web client) và Apache-2.0 (Rust); trọng số STT CC-BY 4.0; trọng số TTS không nêu trong repo |
| Phiên bản đã đọc | `4c4f65e147df056adf3346290d64c7b9649b18c9` (commit 2026-01-26) |
| Kiểm chứng | 2026-11-23; code-read; đã đọc README.md, LICENSE-MIT, LICENSE-APACHE, FAQ.md; chưa chạy upstream |
| Khoảng trống lấp | ASR/TTS tiếng Việt (kết quả: không hỗ trợ tiếng Việt) |
| Cơ chế đáng học | - `configs/config-stt-en_fr-hf.toml`: khai báo mô-đun `BatchedAsr` với `batch_size = 64`, `asr_delay_in_tokens = 6`, transformer causal 16 lớp `d_model 2048`, tải trọng số `hf://kyutai/stt-1b-en_fr-candle/...safetensors`; độ trễ cố định theo token là cốt lõi của DSM.<br>- `configs/config-tts.toml`: `batch_size = 8`, `cfg_coef = 2.0` vì model `tts-1.6b-en_fr` được chưng cất CFG (chỉ dùng hệ số đã huấn luyện), giọng lấy từ `hf-snapshot://kyutai/tts-voices/**/*.safetensors`.<br>- `scripts/`: `stt_from_file_pytorch.py` (mốc thời gian từng từ), `stt_evaluate_on_dataset.py` (đo trên dataset HF), `stt_from_mic_rust_server.py`, `tts_mlx_streaming.py`.<br>- README nêu số: H100 xử lý 400 luồng thời gian thực, L40S phục vụ 64 kết nối ở RTF 3x (chưa xác minh). |
| Tiêu chí và cách kiểm | CI duy nhất là `precommit.yml` (đã mở): chạy pre-commit, không chạy suy luận hay test. Có script đánh giá trên dataset nhưng chạy bằng tay. Số liệu thông lượng chỉ là tuyên bố của tác giả. |
| Giới hạn và rủi ro | Cả hai file config đặt `authorized_ids = ["public_token"]`, một token công khai ví dụ: triển khai thật phải đổi. Trọng số STT theo CC-BY 4.0 (cần ghi công); README không nêu license trọng số TTS và voice embedding, cần đọc model card (chưa xác minh). Ngôn ngữ chỉ en và fr. Phần lõi nằm ở repo khác (`moshi`, `moshi-server`) nên không kiểm được ở đây. Commit cuối 2026-01-26, nhịp cập nhật chậm. |
| So với | `whisper`, `faster-whisper`, `whisper-cpp`, `pipecat`, `livekit-agents`; tiếng Việt dùng `phowhisper`, `gipformer`. |
| Nguồn | [README.md](https://github.com/kyutai-labs/delayed-streams-modeling/blob/4c4f65e147df056adf3346290d64c7b9649b18c9/README.md) · [LICENSE-MIT](https://github.com/kyutai-labs/delayed-streams-modeling/blob/4c4f65e147df056adf3346290d64c7b9649b18c9/LICENSE-MIT) · [LICENSE-APACHE](https://github.com/kyutai-labs/delayed-streams-modeling/blob/4c4f65e147df056adf3346290d64c7b9649b18c9/LICENSE-APACHE) · [FAQ.md](https://github.com/kyutai-labs/delayed-streams-modeling/blob/4c4f65e147df056adf3346290d64c7b9649b18c9/FAQ.md) · [config-tts.toml](https://github.com/kyutai-labs/delayed-streams-modeling/blob/4c4f65e147df056adf3346290d64c7b9649b18c9/configs/config-tts.toml) · [config-stt-en_fr-hf.toml](https://github.com/kyutai-labs/delayed-streams-modeling/blob/4c4f65e147df056adf3346290d64c7b9649b18c9/configs/config-stt-en_fr-hf.toml) · [Cargo.toml](https://github.com/kyutai-labs/delayed-streams-modeling/blob/4c4f65e147df056adf3346290d64c7b9649b18c9/stt-rs/Cargo.toml) · [precommit.yml](https://github.com/kyutai-labs/delayed-streams-modeling/blob/4c4f65e147df056adf3346290d64c7b9649b18c9/.github/workflows/precommit.yml) |

<a id="n2-2026-11-24"></a>

## Nâng trần đợt hai — 23/11/2026

Hồ sơ lập trong đợt nâng trần thứ hai: đọc mã hoặc tài liệu tại commit cố định, chưa chạy upstream; mô tả của trinh sát sai ở nhiều repo nên điều ghi ở đây là điều đã đọc.

<a id="n2-viet-asr"></a>

### VietASR (dangvansam)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/dangvansam/viet-asr |
| License | Apache-2.0 (file LICENSE chỉ là phần đầu giấy phép kèm ghi chú, văn bản đầy đủ chưa chèn) |
| Phiên bản đã đọc | `e580088c8bfd68dcbc321467489c125e8e3dabf3` (commit 2026-11-05) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, LICENSE, core/presets/transcribe.cc, core/src/modules/vietasr/README.md, core/tests/test_pipeline.cc, .github/workflows/release.yml; chưa chạy upstream |
| Khoảng trống lấp | Tài nguyên tiếng Việt: ASR chạy cục bộ, đa nền tảng, ra thẳng văn bản đã viết hoa, chấm câu |
| Cơ chế đáng học | • Một lõi C++ (`core/`) dạng pipeline gồm các mô-đun đăng ký tên (`vad`, `vietasr`, `punctuation`, `diarization`) ghép qua preset (`core/presets/transcribe.cc`: transcribe, transcribe-rich, stream, batch, meeting).<br>• Mô hình transducer 86M tham số int8 (78 MB), tải từ Hugging Face theo revision ghim; `models.json` ghim kích thước, SHA-256 và MD5 từng file, `model_fetcher.cc` kiểm MD5 khi tải (`core/src/modules/vietasr/README.md`).<br>• Nhiều binding (Python, Go, Rust, Node, Java, C#, Swift, WASM) bọc cùng lõi và tuyên bố cho ra bản chép giống hệt nhau (chưa xác minh); chạy ngoại tuyến được với `VIETASR_OFFLINE=1`. |
| Tiêu chí và cách kiểm | README có bảng WER trên VIVOS, Bud500, VLSP 2018 đến 2023, chấm trên đầu ra thô so với tham chiếu viết đúng chính tả (viet-asr 15,97 đến 27,90 tuỳ bộ); số liệu do tác giả tự công bố, chưa xác minh. Kho có test gtest (`core/tests/`) nhưng `release.yml` (đã mở) chỉ build native và phát hành, còn `docker-publish.yml` và `pypi-publish.yml` mới chỉ grep, không thấy bước chạy test nào. Kiểm toàn vẹn mô hình bằng băm; kết quả WER không kiểm lại bằng máy trong kho. |
| Giới hạn và rủi ro | File LICENSE chỉ có phần đầu Apache-2.0 kèm dòng 'Full Apache 2.0 license text to be inserted at release time', nên văn bản giấy phép chưa đầy đủ. Backend VAD `tenvad` mang Apache-2.0 kèm điều kiện thêm có điều khoản cấm cạnh tranh với Agora; README hướng dẫn tắt bằng `-DVIETASR_VAD_TENVAD=OFF`, trong khi preset `vad` và `batch` dùng đúng backend này. Bản 'Pro' có WER tốt nhất không công khai. Tải native lib và mô hình lần đầu khi cài (rời máy một lần). Phát hành v0.1.0, kho còn mới. |
| So với | phowhisper, gipformer, sherpa-onnx (ASR cục bộ đã có trong kho) |
| Nguồn | [README.md](https://github.com/dangvansam/viet-asr/blob/e580088c8bfd68dcbc321467489c125e8e3dabf3/README.md) · [LICENSE](https://github.com/dangvansam/viet-asr/blob/e580088c8bfd68dcbc321467489c125e8e3dabf3/LICENSE) · [transcribe.cc](https://github.com/dangvansam/viet-asr/blob/e580088c8bfd68dcbc321467489c125e8e3dabf3/core/presets/transcribe.cc) · [README.md](https://github.com/dangvansam/viet-asr/blob/e580088c8bfd68dcbc321467489c125e8e3dabf3/core/src/modules/vietasr/README.md) · [test_pipeline.cc](https://github.com/dangvansam/viet-asr/blob/e580088c8bfd68dcbc321467489c125e8e3dabf3/core/tests/test_pipeline.cc) · [release.yml](https://github.com/dangvansam/viet-asr/blob/e580088c8bfd68dcbc321467489c125e8e3dabf3/.github/workflows/release.yml) |

<a id="n2-lemas-tts"></a>

### LEMAS-TTS

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/LEMAS-Project/LEMAS-TTS |
| License | không có file LICENSE |
| Phiên bản đã đọc | `305f7e31a874140d141987909a062e57f2807321` (commit 2026-03-31) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, requirements.txt, lemas_tts/infer/frontend.py, api.py, infer/utils_infer.py, scripts/tts_multilingual.sh; chưa chạy upstream |
| Khoảng trống lấp | Tài nguyên tiếng Việt: TTS đa ngôn ngữ zero-shot, tiếng Việt chỉ là một trong 10 ngôn ngữ |
| Cơ chế đáng học | • TTS zero-shot dạng flow-matching theo F5-TTS (`lemas_tts/model/cfm.py`, backbone DiT/UNetT/MMDiT) hỗ trợ 10 ngôn ngữ, có nhánh mã hoá ngữ điệu (`prosody_encoder.py`) và sửa giọng theo căn chỉnh từ (`speech_edit_multilingual.py`).<br>• Tiền xử lý văn bản đi qua `lemas_tts/infer/frontend.py`: nhận ngôn ngữ bằng `langid`, chuẩn hoá riêng cho Trung, Anh, Indonesia, rồi chuyển âm vị bằng backend espeak; tiếng Việt dùng cấu hình espeak `vi` chung, không có chuẩn hoá số hay viết tắt riêng cho tiếng Việt (đọc theo mã).<br>• Có bước tuỳ chọn lọc giọng tham chiếu bằng UVR5 (`uvr5/`). |
| Tiêu chí và cách kiểm | Không có test, CI hay số đo chất lượng tiếng Việt trong kho; chỉ có trích dẫn bài báo arXiv 2601.04233 (chưa xác minh). Không có bộ kiểm cường độ hay độ dễ nghe nào kiểm bằng máy trong kho. |
| Giới hạn và rủi ro | Kho không có file LICENSE (null); README ghi CC-BY-4.0 cho cả kho, loại giấy phép ít hợp với mã nguồn và khó khớp với phần mã gốc từ F5-TTS và UVR5; trọng số tải riêng từ Hugging Face nên license trọng số phải đọc ở đó (chưa xác minh). Trọng số và dữ liệu không nằm trong kho. `requirements.txt` ghim phiên bản nhiều gói và dùng chỉ mục PyTorch CUDA 12.1. `utils_infer.py` nạp checkpoint với `weights_only=True`, nhưng `cfm.py` và `prosody_encoder.py` gọi `torch.load` không đặt cờ này. Zero-shot nhân bản giọng nên có rủi ro mạo danh giọng, README không nêu biện pháp. Commit cuối 2026-03. |
| So với | f5-tts-vietnamese, vieneu-tts, vixtts (TTS tiếng Việt đã có trong kho; LEMAS là mô hình đa ngôn ngữ, không chuyên tiếng Việt) |
| Nguồn | [README.md](https://github.com/LEMAS-Project/LEMAS-TTS/blob/305f7e31a874140d141987909a062e57f2807321/README.md) · [requirements.txt](https://github.com/LEMAS-Project/LEMAS-TTS/blob/305f7e31a874140d141987909a062e57f2807321/requirements.txt) · [frontend.py](https://github.com/LEMAS-Project/LEMAS-TTS/blob/305f7e31a874140d141987909a062e57f2807321/lemas_tts/infer/frontend.py) · [api.py](https://github.com/LEMAS-Project/LEMAS-TTS/blob/305f7e31a874140d141987909a062e57f2807321/lemas_tts/api.py) · [utils_infer.py](https://github.com/LEMAS-Project/LEMAS-TTS/blob/305f7e31a874140d141987909a062e57f2807321/lemas_tts/infer/utils_infer.py) · [tts_multilingual.sh](https://github.com/LEMAS-Project/LEMAS-TTS/blob/305f7e31a874140d141987909a062e57f2807321/lemas_tts/scripts/tts_multilingual.sh) |

<a id="n2-pyannote-metrics"></a>

### pyannote.metrics

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/pyannote/pyannote-metrics |
| License | MIT |
| Phiên bản đã đọc | `2b02d04586bad4dedb7ad05ea01a987c7021bf12` (commit 2026-10-16) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, LICENSE, CHANGELOG.md, pyproject.toml, base.py; chưa chạy upstream |
| Khoảng trống lấp | Đo chất lượng ASR đa người nói: DER và các độ đo phân tách người nói. Không phủ MOS hay chống giả mạo như trinh sát ghi |
| Cơ chế đáng học | • `diarization.py::DiarizationErrorRate.compute_components`: cắt theo UEM, bỏ collar quanh biên tham chiếu và (tùy chọn) vùng chồng lấn, đổi nhãn tham chiếu thành chuỗi, nhãn giả thuyết thành số, tìm ánh xạ tối ưu rồi gọi lớp cha tính lỗi (nhầm, bỏ sót, báo động giả).<br>• `base.py::BaseMetric`: cộng dồn thành phần qua từng file, `report()` ra bảng pandas, `confidence_interval(alpha=0.9)` dùng `scipy.stats.bayes_mvs` (cảnh báo khi chỉ có một file).<br>• `cli.py` đọc giao thức `pyannote.database` và xuất báo cáo theo tập con; có đường DET/EER cho speaker spotting.<br>• Bản 4.2.0 thêm độ đo đếm số người nói và sửa hành vi với tham chiếu rỗng (CHANGELOG đã đọc). |
| Tiêu chí và cách kiểm | Ngưỡng do người dùng đặt (`collar`, `skip_overlap`, `tolerance`); thư viện không có cổng đạt/trượt. CI (`test.yml` đã đọc) cài wheel đã build rồi pytest trên Python 3.11 đến 3.15 và `3.x`, thêm job tính năng tùy chọn; có `tests/test_diarization.py` kiểm ánh xạ tối ưu, purity, coverage, số người nói. Kiểm bằng máy, nhưng chưa chạy lại. Kết quả khớp với công cụ NIST md-eval (collar 0.25 s): (chưa xác minh), cần tự đối chiếu. |
| Giới hạn và rủi ro | MIT (Hervé Bredin, CNRS). Bảo trì tốt: 4.2.0 phát hành 2026-10-16, yêu cầu Python >= 3.11. Chạy hoàn toàn cục bộ, không thấy telemetry trong phần đã đọc. Giới hạn: chỉ đo phân tách/phát hiện/phiên âm, không đo chất lượng tổng hợp (MOS) hay giả mạo; DER phụ thuộc lựa chọn collar và xử lý chồng lấn nên số liệu chỉ so được khi cùng thiết lập; ít sao (~260) nhưng là tham chiếu học thuật quen thuộc (Interspeech 2017, theo README). |
| So với | whisperx (sinh diarization và phiên âm, đầu vào của độ đo); speechbrain-toolkit (bộ công cụ huấn luyện có độ đo riêng); lm-evaluation-harness (khác miền, cùng ý tưởng cổng đo) |
| Nguồn | [README.md](https://github.com/pyannote/pyannote-metrics/blob/2b02d04586bad4dedb7ad05ea01a987c7021bf12/README.md) · [LICENSE](https://github.com/pyannote/pyannote-metrics/blob/2b02d04586bad4dedb7ad05ea01a987c7021bf12/LICENSE) · [CHANGELOG.md](https://github.com/pyannote/pyannote-metrics/blob/2b02d04586bad4dedb7ad05ea01a987c7021bf12/CHANGELOG.md) · [pyproject.toml](https://github.com/pyannote/pyannote-metrics/blob/2b02d04586bad4dedb7ad05ea01a987c7021bf12/pyproject.toml) · [base.py](https://github.com/pyannote/pyannote-metrics/blob/2b02d04586bad4dedb7ad05ea01a987c7021bf12/src/pyannote/metrics/base.py) · [diarization.py](https://github.com/pyannote/pyannote-metrics/blob/2b02d04586bad4dedb7ad05ea01a987c7021bf12/src/pyannote/metrics/diarization.py) · [cli.py](https://github.com/pyannote/pyannote-metrics/blob/2b02d04586bad4dedb7ad05ea01a987c7021bf12/src/pyannote/metrics/cli.py) · [test_diarization.py](https://github.com/pyannote/pyannote-metrics/blob/2b02d04586bad4dedb7ad05ea01a987c7021bf12/tests/test_diarization.py) · [test.yml](https://github.com/pyannote/pyannote-metrics/blob/2b02d04586bad4dedb7ad05ea01a987c7021bf12/.github/workflows/test.yml) |

## Bổ sung 21/12/2026 (link người dùng gửi: nasa8x/voice-studio)

<a id="ch-nasa8x-voice-studio"></a>

### nasa8x/voice-studio ("Voice Studio Pro Max")

Link gửi lên có một khoảng trắng chen vào tên miền (`github. com`); tôi đã sửa thành `github.com/nasa8x/voice-studio` trước khi đọc.

**Đọc lại 25/12/2026** (chưa cài, chưa chạy): từ bản 1.0.6 lên 1.1.1 có 45 commit. Theo tiêu đề commit (chưa đọc mã từng thay đổi), bản mới thêm nhiều driver TTS, chế độ chạy nền trên thanh menu kèm tự khởi động, nút báo lỗi mở issue GitHub, và nhiều bản sửa lỗi cho Windows, macOS. `services/engine/drivers` nay có 33 mục, cây có 391 tệp. `security.py`, công cụ MCP, `hf/inspector.py`, LICENSE, NOTICE, SECURITY.md và AGENTS.md **không đổi**, nên điểm yếu kiểm tra Origin bằng `startswith` ghi bên dưới **vẫn còn**. Các dòng khác trong bảng là kết quả đọc ngày 21/12.

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/nasa8x/voice-studio |
| Mô tả 1 dòng | Xưởng giọng nói chạy cục bộ "thay thế ElevenLabs": TTS dài, nhân bản giọng, thiết kế giọng từ mô tả, lồng tiếng video theo SRT, sách nói M4B, đối thoại nhiều người, chép lời 2 giờ+, đọc chính tả toàn cục, timeline nhiều track; chạy được bất kỳ mô hình TTS/STT nào trên Hugging Face; có API tương thích OpenAI (`/v1/audio/speech`, `/v1/audio/transcriptions`) và MCP (Streamable HTTP và stdio) |
| Loại | speech (xưởng giọng nói desktop + engine + MCP); mục 14 |
| License | Apache-2.0 (LICENSE là văn bản Apache 2.0; NOTICE: "Copyright 2026 NASA NGUYEN" kèm điều khoản nhãn hiệu: bản fork phải đổi tên và biểu tượng). **Không đóng gói trọng số mô hình**; mô hình tải từ Hugging Face theo giấy phép riêng, README tự ghi viXTTS/Coqui XTTS-v2 theo CPML phi thương mại |
| Phiên bản đã đọc | `ef2d04e5565d4da974dc16c7ef97f623aec2739a` (24/12/2026, tag v1.1.1; 148 commit, tất cả từ một tài khoản). Lần đầu đọc ở `cf44ae02702021203dad138d390934871c1ddcbb` (21/12/2026) |
| Kiểm chứng | 2026-12-21; code-read một phần; clone `--depth 1 --filter=blob:none` rồi `git fetch --depth=1000`; đã đọc README (phần đầu, bảng mô hình, tích hợp OpenAI/MCP), LICENSE (đầu), NOTICE, SECURITY.md, AGENTS.md (đầu, coi là dữ liệu), `.gitignore`, `ci.yml` (tên bước), toàn bộ `services/engine/app/security.py`, `main.py` (cấu hình middleware và CORS), danh sách công cụ MCP, phần kiểm mô hình của `hf/inspector.py` (dòng khai báo huy hiệu), một dòng xác nhận quyền ở `locales/en.ts`; **chưa cài, chưa build, chưa chạy, chưa chạy test, chưa tải bộ cài từ Releases (API Releases bị chặn)** |
| ★ (ngày) | 108★, 53 fork (GitHub search API, 25/12/2026); ngày 21/12 là 12★, 3 fork |
| Tác giả | Tài khoản `nasa8x` (NASA NGUYEN trong NOTICE): nhiều thư viện JS cũ (`rss-to-json` 184★, `v-markdown-editor` 101★, `genesis-block` 47★, `printify-api`…) và một số repo mã hoá; chưa đọc. Không tìm thấy bài viết độc lập về repo (WebSearch 21/12/2026: chỉ ra các dự án khác cùng tên gọi) |
| Cấu trúc thật | 357 tệp. `apps/desktop` (127 tệp: Tauri v2 + Rust, React 19 + HeroUI, giao diện Anh và Việt), `services/engine` (111 tệp: FastAPI, hàng đợi ưu tiên, hồ bơi mô hình hai ô LRU, **20 driver** mỗi driver một môi trường `uv` riêng: ace_step, amphion_vevo, audio_separator, chatterbox, coqui_tts, cosyvoice, f5_tts, faster_whisper, fish_speech, heartmula, kokoro, luxtts, mlx_audio, omnivoice, onnx_gguf, qwen3_tts, transformers, vieneu_tts, voxcpm, zerotts), `packages/studio-engine` (44), `packages/native-worker` (28), `packages/adapter-sdk` (8), `packages/mcp-bridge` (4, cầu stdio sang MCP cục bộ), 3 workflow (`ci.yml`, `driver-matrix.yml`, `release.yml`), 24 tệp test (đếm thô theo tên). `AGENTS.md` nhắc thư mục `.agents/skills/` nhưng thư mục này nằm trong `.gitignore` và **không có trong cây** |
| Cơ chế đáng học | - **Một worker, một môi trường:** mỗi driver chạy trong tiến trình con `uv` riêng, tiến trình điều phối FastAPI không bao giờ import `torch`, `mlx`, `onnxruntime`, `llama_cpp`, `transformers`; tránh xung đột phụ thuộc giữa các mô hình.<br>- **Cổng cho mô hình lạ:** bộ kiểm Hugging Face gắn huy hiệu `verified_safe`, `requires_remote_code`, `pickle_warning` (kiểm có `.safetensors` hay chỉ trọng số pickle như `.bin`/`.pt`/`.ckpt`), và SECURITY.md nói `trust_remote_code`, trọng số không phải safetensors hoặc `adapter.py` tuỳ chỉnh phải hiện cảnh báo và được người dùng đồng ý trước khi tải hay chạy.<br>- **Hợp đồng mở rộng bằng `manifest.yaml` + `adapter.py`** (`packages/adapter-sdk`) để thêm kiến trúc mô hình mới vào môi trường cô lập.<br>- **API OpenAI và MCP trên cùng cổng cục bộ `127.0.0.1:6868`:** MCP có 14 công cụ (liệt kê mô hình/giọng, `clone_voice`, `speak_text`, `transcribe_audio`, `render_dialogue`, `dub_srt`, `export_audiobook`, `inspect_hf_model`, `install_hf_model`, trạng thái job); `mcp-bridge` đánh thức engine nền khi cần.<br>- **Biểu tượng cảm xúc chuẩn hoá:** thẻ `[pause 0.5s]`, `[laugh]`, `[sigh]`… được dịch sang cú pháp từng mô hình.<br>- **Xác nhận quyền khi nhân bản giọng:** giao diện bắt tick "tôi có quyền với bản ghi (giọng của mình hoặc có sự đồng ý rõ ràng) và không dùng để mạo danh, lừa đảo" trước khi lưu (chuỗi trong `locales/en.ts`; chưa kiểm cơ chế bắt buộc ở phía engine) |
| Tiêu chí và cách kiểm | `ci.yml`: đồng bộ và chạy test engine Python, typecheck và build giao diện, test và kiểm Rust, cài phụ thuộc Tauri trên Linux; `driver-matrix.yml` kiểm các driver. Chưa chạy nên số test qua/trượt chưa biết; các tuyên bố về bộ nhớ ("~1,6 đến 6,5 GB") và tốc độ là của tác giả |
| Hạn chế / rủi ro | - **Rất mới và một người:** 7 ngày, 103 commit, 12★, chưa có issue; phiên bản engine ghi 1.0.6 sau một tuần cho thấy đánh số phiên bản nhanh, không phải độ chín.<br>- **Điểm yếu tiềm tàng ở kiểm tra Origin (đọc mã, chưa dựng thử):** `security.py` dùng `origin.startswith(("http://127.0.0.1", "http://localhost", …))` nên một Origin như `http://localhost.evil.example` cũng qua kiểm tra tiền tố. CORS chỉ cho một danh sách nguồn chính xác nên trang lạ không đọc được phản hồi, nhưng yêu cầu "đơn giản" vẫn có thể được gửi đi; khả năng khai thác phụ thuộc từng route có nhận thân yêu cầu không phải JSON hay không, **chưa kiểm**. Chế độ không LAN đã chặn giả Host (DNS rebinding). Đáng báo cho tác giả qua kênh bảo mật riêng của repo nếu dùng nghiêm túc.<br>- **Không xác thực ở loopback:** mọi tiến trình cục bộ gọi được API và MCP mà không cần khoá (`api_key` chỉ là giá trị giữ chỗ); ở chế độ LAN, máy khách loopback vẫn được miễn khoá, và `/health` luôn mở. Công cụ MCP `install_hf_model` và `clone_voice` cho phép một agent có quyền gọi MCP tải mô hình và lưu giọng; cổng đồng ý "remote code" nằm ở giao diện, chưa kiểm xem MCP có đi qua cùng cổng không.<br>- **Giấy phép mô hình:** Apache-2.0 chỉ phủ mã; nhiều mô hình mặc định có điều khoản riêng (viXTTS và XTTS-v2 phi thương mại, Fish Speech theo giấy phép cộng đồng, theo hồ sơ cũ trong kho); dùng thương mại phải tự kiểm từng mô hình.<br>- **Nhân bản giọng và lồng tiếng:** nguy cơ giả mạo giọng; hộp tick đồng ý là tự khai, không xác minh, README không nêu watermark hay nhãn nội dung AI **(chưa thấy, chưa tìm kỹ)**.<br>- **"100% cục bộ" chỉ đúng khi mô hình đã tải:** tải mô hình từ Hugging Face và bộ cài từ Releases cần mạng; README ghi build từ nguồn cần FFmpeg và `uv`.<br>- **Quản trị:** `AGENTS.md` mô tả bộ skill `.agents/skills/` không có trong repo; các con số trong README (600+ ngôn ngữ, yêu cầu RAM, tốc độ) là tuyên bố của từng mô hình hay của tác giả, chưa kiểm |
| So với | [`debpalash/VoiceStudio`](#ch-voicestudio) (cùng ý tưởng "thay thế ElevenLabs cục bộ", AGPL-3.0, 132.079★ theo GitHub search API 21/12/2026, hồ sơ cũ 23/11/2026: 116.996★; một bài giới thiệu nêu "16.000+★" nên số liệu các trang lệch nhau, lấy số API) · [`jamiepine/voicebox`](#ch-voicebox) (61.197★ MIT theo hồ sơ 23/11/2026, Tauri) · [`pnnbao97/VieNeu-TTS`](../18-vietnam-community/README.md) (3.550★ Apache-2.0 theo hồ sơ 23/11/2026, mô hình tiếng Việt mà repo này đóng gói thành driver) · [`vuisme/VieNeu-TTS-Rust`](../18-vietnam-community/README.md) (hồ sơ 19/12/2026) · `fishaudio/fish-speech`, `resemble-ai/chatterbox`, `OpenBMB/VoxCPM` (các driver; hồ sơ mục 14). Khác biệt: engine cô lập từng mô hình, MCP và API OpenAI tích hợp, ưu tiên tiếng Việt; đổi lại độ chín và kiểm chứng kém hẳn |
| Tích hợp | Để học: đọc `security.py`, `hf/inspector.py`, `packages/adapter-sdk`, danh sách công cụ MCP. Nếu thử: giữ cổng ở `127.0.0.1`, không bật LAN, không mở trình duyệt vào trang lạ khi đang chạy engine cho tới khi vấn đề Origin được xác nhận đã vá, ghim commit đã đọc, chỉ tải mô hình định dạng `safetensors` và đọc giấy phép từng mô hình; không nhân bản giọng người khác nếu chưa có đồng ý. Giữ Apache-2.0 và NOTICE, đổi tên sản phẩm nếu fork (điều khoản nhãn hiệu trong NOTICE) |
| Nguồn | [README.md](https://github.com/nasa8x/voice-studio/blob/cf44ae02702021203dad138d390934871c1ddcbb/README.md) · [LICENSE](https://github.com/nasa8x/voice-studio/blob/ef2d04e5565d4da974dc16c7ef97f623aec2739a/LICENSE) · [NOTICE](https://github.com/nasa8x/voice-studio/blob/ef2d04e5565d4da974dc16c7ef97f623aec2739a/NOTICE) · [SECURITY.md](https://github.com/nasa8x/voice-studio/blob/ef2d04e5565d4da974dc16c7ef97f623aec2739a/SECURITY.md) · [AGENTS.md](https://github.com/nasa8x/voice-studio/blob/ef2d04e5565d4da974dc16c7ef97f623aec2739a/AGENTS.md) · [.gitignore](https://github.com/nasa8x/voice-studio/blob/cf44ae02702021203dad138d390934871c1ddcbb/.gitignore) · [ci.yml](https://github.com/nasa8x/voice-studio/blob/cf44ae02702021203dad138d390934871c1ddcbb/.github/workflows/ci.yml) · [security.py](https://github.com/nasa8x/voice-studio/blob/ef2d04e5565d4da974dc16c7ef97f623aec2739a/services/engine/app/security.py) · [main.py](https://github.com/nasa8x/voice-studio/blob/ef2d04e5565d4da974dc16c7ef97f623aec2739a/services/engine/app/main.py) · [server.py](https://github.com/nasa8x/voice-studio/blob/ef2d04e5565d4da974dc16c7ef97f623aec2739a/services/engine/app/mcp/server.py) · [inspector.py](https://github.com/nasa8x/voice-studio/blob/ef2d04e5565d4da974dc16c7ef97f623aec2739a/services/engine/app/hf/inspector.py) · [en.ts](https://github.com/nasa8x/voice-studio/blob/cf44ae02702021203dad138d390934871c1ddcbb/apps/desktop/src/app/locales/en.ts) |

## Cập nhật 21/12/2026: đọc lại debpalash/VoiceStudio và jamiepine/voicebox (từ so sánh trong hồ sơ nasa8x/voice-studio)

<a id="update-2026-12-21-voice"></a>

Hai hồ sơ gốc ([VoiceStudio](#ch-voicestudio), [Voicebox](#ch-voicebox)) đọc ngày 23/11/2026 ở mức docs-read. Lần này clone `--depth 1 --filter=blob:none` rồi lấy lịch sử, đọc lại các tệp chính và đối chiếu số liệu. **Chưa cài, chưa chạy mã, chưa chạy test.** Số sao đọc 21/12/2026 qua GitHub search API.

### debpalash/VoiceStudio tại `9a4bdeb85c02bdc60c7f1378c03da728a2177d3e` (commit 2026-12-20)

| Hạng mục | 23/11/2026 | 21/12/2026 |
|---|---|---|
| ★ · fork · issue mở | 116.996 ★ | **132.085 ★**, 14.857 fork, 71 issue và PR mở; AGPL-3.0; kích thước 240 MB; tạo 9/4/2026 |
| Lịch sử | 6.378 commit | **9.094 commit**, 5.285 tệp; tên tác giả chính `debpalash` (3.337) và `Palash Debnath` (3.323), thêm `velixio` (825) và `Shimul Debnath` (400); 2.576 dòng trailer `Co-Authored-By: Claude` trong lịch sử (khoảng 28% tổng commit; hồ sơ cũ ghi 40%, hai lần đếm bằng cách khác nhau nên không so trực tiếp được) |
| Mô hình kinh doanh | AGPL + CLA + giấy phép thương mại | Không đổi, rõ hơn: `LICENSE-NOTICE.md` ghi AGPL-3.0-only cho ứng dụng (kể cả dùng thương mại theo điều khoản AGPL), **giấy phép thương mại trả phí** cho ai muốn nhúng vào sản phẩm đóng; **VoiceStudio Pro** là bản đóng mã nguồn, cần tài khoản; **VoiceStudio Cloud** "sắp ra mắt" (đăng ký sớm); người đóng góp cấp quyền cho Yupcha Softwares Private Limited theo CLA |
| Giấy phép mô hình | trọng số OmniVoice mặc định CC-BY-NC | `LICENSE-NOTICE.md` nói rõ: mã OmniVoice Apache-2.0, **trọng số CC-BY-NC**, bộ mã hoá âm thanh kèm điều khoản Boson Higgs Audio 2 và Meta Llama community; giấy phép thương mại của VoiceStudio **không thay** các điều khoản này; có kê khai `backend/config/model_licenses.json` và nhắc "chưa có mô hình sản xuất nào đủ bằng chứng cho quy trình rà soát" |
| Dữ liệu rời máy | PostHog tắt mặc định | **Đã đổi:** CLAUDE.md ghi PostHog từng được đề xuất và bị từ chối (PR #1110); thay bằng thống kê cục bộ chỉ đọc (`local_stats.py`, không mạng). Ngoại lệ chủ repo duyệt 14/11/2026: báo lỗi tự động qua endpoint công khai của Supermetry, **phải bật riêng, tắt mặc định**, chính sách chẩn đoán đóng và không chứa nội dung; `config/analytics.json` chỉ chứa id site công khai và có test chặn commit khoá phân tích. Tôi chưa đọc mã gửi để xác minh đúng như mô tả |
| Cài đặt và an toàn chuỗi cung ứng | `curl \| sh` | Vẫn có `curl -fsSL https://voicestudio.sh/install \| sh` và `irm … \| iex` (Windows); điểm mới: **37 workflow**, trong đó `scam-guard` (xoá lệnh tải-và-chạy do kẻ lừa đảo đăng vào issue/bình luận, kể cả issue "[GUIDE] backend fix" giả), `action-pin-verify`, `virustotal`, `security`, `commit-identity`, `docs-drift`; tức dự án đang bị nhắm làm mồi cho mã độc kiểu "dán lệnh vào PowerShell" |

**Nhận xét:**

- Mô hình mở lõi + bản Pro đóng + Cloud trả phí là mô hình thương mại có điều kiện; phần AGPL vẫn nhúng được theo AGPL.
- Số sao tăng khoảng 15.000 trong 28 ngày và README đặt huy hiệu Trendshift; nhận định "tăng bất thường" của hồ sơ cũ **vẫn chưa xác minh** (không có dữ liệu sao theo ngày để kiểm); số "16.000+" ở một bài viết ngoài lệch rất xa số API.
- Khoảng 28% commit (2.576 trên 9.094) có trailer `Co-Authored-By: Claude` và quy mô 9.000 commit sau 8 tháng cho thấy dự án vận hành nhiều bằng agent; nên ghim SHA khi dùng, không dùng nhánh `main` hay `--main`.
- Rủi ro cũ còn nguyên: cài bằng `curl | sh`, dùng thương mại phải kiểm từng mô hình, nhân bản giọng.

### jamiepine/voicebox tại `3448b18eb769349bf64a1e54737aa368a1446678` (commit 2026-12-16)

| Hạng mục | 23/11/2026 | 21/12/2026 |
|---|---|---|
| ★ · fork · issue mở | 61.197 ★ | **63.358 ★**, 8.061 fork, **528 issue và PR mở**; MIT; kích thước 107 MB; tạo 25/1/2026 |
| Phiên bản và lịch sử | `package.json` 0.6.0, tag v0.5.0 | **0.7.1** (`package.json`, `app/` và `tauri/` cùng số); 1.212 commit (ba tên của cùng tài khoản chủ repo chiếm phần lớn: 432 + 393 + 134; thêm 9 commit của một người khác) |
| Linux | chưa có binary dựng sẵn | **Đã có** AppImage (glibc 2.35 trở lên) và `.deb` ở Releases, tự cập nhật trong ứng dụng; bản deb cập nhật hỏi mật khẩu để chạy `dpkg`; còn Docker `docker compose up` |
| Số engine TTS | 8 | **9** (Qwen3-TTS, Qwen CustomVoice, Qwen VoiceDesign, LuxTTS, Chatterbox Multilingual, Chatterbox Turbo, HumeAI TADA, Kokoro, **OmniVoice** tuỳ chọn; trọng số OmniVoice phi thương mại); thêm thiết kế giọng bằng mô tả, dùng LLM tuỳ chọn (OpenAI-compatible) để tinh chỉnh chính tả |
| MCP và agent | `voicebox_speak` | `.mcp.json` mẫu trỏ tới `http://127.0.0.1:17493/mcp` với tiêu đề `X-Voicebox-Client-Id`; chưa đọc mã `backend/mcp_server` nên chưa biết cơ chế xác thực |
| Sử dụng có trách nhiệm | không đọc | `RESPONSIBLE_USE.md`: không tự xác minh chủ giọng, cấm mạo danh, lừa đảo, vượt xác thực giọng, nội dung khiêu dâm không đồng thuận; yêu cầu công bố nội dung AI nơi pháp luật hay nền tảng đòi; cấm gỡ hộp xác nhận để lạm dụng |
| CI | không đọc | 2 workflow (`ci.yml`, `release.yml`) |
| Bảo mật | không đọc | `SECURITY.md` báo qua email riêng, nhưng bảng "phiên bản được hỗ trợ" chỉ ghi **0.3.x**, không khớp bản 0.7.1 hiện tại: tài liệu chính sách lỗi thời |

**Nhận xét:**

- Voicebox vẫn là hồ sơ mở lõi thuần MIT, đơn giản hơn về giấy phép ứng dụng so với VoiceStudio, nhưng 528 mục mở trên 63k sao cho thấy hàng đợi bảo trì lớn.
- Badge "built with Capy" và việc commit chủ yếu từ một tài khoản (ba biến thể tên) cho thấy bảo trì do cá nhân cộng agent; không có CODEOWNERS đã kiểm.
- Cả hai đều chỉ trả lời "mã nguồn mở" cho ứng dụng; trọng số mô hình, giọng và đầu ra có điều khoản riêng.

**Nguồn cập nhật 21/12:** VoiceStudio: [README.md](https://github.com/debpalash/VoiceStudio/blob/9a4bdeb85c02bdc60c7f1378c03da728a2177d3e/README.md) · [LICENSE-NOTICE.md](https://github.com/debpalash/VoiceStudio/blob/9a4bdeb85c02bdc60c7f1378c03da728a2177d3e/LICENSE-NOTICE.md) · [CHANGELOG.md](https://github.com/debpalash/VoiceStudio/blob/9a4bdeb85c02bdc60c7f1378c03da728a2177d3e/CHANGELOG.md) · [CLAUDE.md](https://github.com/debpalash/VoiceStudio/blob/9a4bdeb85c02bdc60c7f1378c03da728a2177d3e/CLAUDE.md) · [analytics.json](https://github.com/debpalash/VoiceStudio/blob/9a4bdeb85c02bdc60c7f1378c03da728a2177d3e/config/analytics.json) · [local_stats.py](https://github.com/debpalash/VoiceStudio/blob/9a4bdeb85c02bdc60c7f1378c03da728a2177d3e/backend/services/local_stats.py) · [scam-guard.yml](https://github.com/debpalash/VoiceStudio/blob/9a4bdeb85c02bdc60c7f1378c03da728a2177d3e/.github/workflows/scam-guard.yml) · [test_no_committed_analytics_token.py](https://github.com/debpalash/VoiceStudio/blob/9a4bdeb85c02bdc60c7f1378c03da728a2177d3e/tests/test_no_committed_analytics_token.py). Voicebox: [README.md](https://github.com/jamiepine/voicebox/blob/3448b18eb769349bf64a1e54737aa368a1446678/README.md) · [RESPONSIBLE_USE.md](https://github.com/jamiepine/voicebox/blob/3448b18eb769349bf64a1e54737aa368a1446678/RESPONSIBLE_USE.md) · [SECURITY.md](https://github.com/jamiepine/voicebox/blob/3448b18eb769349bf64a1e54737aa368a1446678/SECURITY.md) · [LICENSE](https://github.com/jamiepine/voicebox/blob/3448b18eb769349bf64a1e54737aa368a1446678/LICENSE) · [.mcp.json](https://github.com/jamiepine/voicebox/blob/3448b18eb769349bf64a1e54737aa368a1446678/.mcp.json) · [package.json](https://github.com/jamiepine/voicebox/blob/3448b18eb769349bf64a1e54737aa368a1446678/package.json).

<a id="ub-chotu-tts"></a>

## KingNish/Chotu-TTS-v0.3: TTS tiếng Anh dưới 1 MB chạy CPU (ảnh người dùng gửi, đọc mã 23/12/2026)

| Thuộc tính | Giá trị |
|---|---|
| Model | https://huggingface.co/KingNish/Chotu-TTS-v0.3 · mã https://github.com/KingNish24/chotu-tts · gói PyPI `chotu-tts` 0.3.1 (22/12/2026) · demo trình duyệt `spaces/KingNish/Chotu-TTS` (chưa mở) |
| Mô tả 1 dòng | Text-to-speech tiếng Anh (Mỹ, Anh) rất nhỏ, chạy streaming trên một nhân CPU bằng ONNX, có 8 giọng trộn được, mỗi vector giọng 896 byte |
| Loại | speech (model và thư viện suy luận); mục 14 |
| License | Apache-2.0 cho mã (tệp LICENSE có trong repo, PyPI khai Apache-2.0) và cho trọng số (metadata model card). Dữ liệu huấn luyện sinh bằng Kokoro-82M |
| Phiên bản đã đọc | mã `44be71cb40c54d71a6cb71a5ca68ff11bf03f092` (22/12/2026), model `cb381cebf3b28d32156789dd3f43fe87f6c2c764` (sửa lần cuối 20/12/2026) |
| Kiểm chứng | 2026-12-23; code-read một phần. Đã đọc model card, `config.json`, danh sách tệp và kích thước qua HF API, `onnx.py`, `torch.py` (đầu), `hub.py`, `textnorm.py`, `_cli.py` (đoạn chọn backend), `pyproject.toml`, hai workflow. **Không tải trọng số, không cài, không chạy, không nghe mẫu**, nên mọi số chất lượng và tốc độ là số tác giả công bố |
| Số liệu (ngày) | HF: 348 like, 2.167 lượt tải; GitHub: 40★, 11 fork, 1 issue mở (hỏi số giờ dữ liệu và số bước huấn luyện). Repo tạo 29/11/2026, model tạo 26/11/2026 (23/12/2026) |
| Kích thước thật (HF API) | INT8 toàn phần 991.390 byte; INT8 MatMul 1.246.743 byte; FP32 3.687.316 byte; checkpoint PyTorch 4.403.449 byte |
| Công bố | 792 nghìn tham số; TTFA 5 ms; tối đa 125× thời gian thực; UTMOS trung bình 4,35; không nêu CPU nào đã đo |
| Số không khớp nhau | - Tham số: card 792.489, `config.json` ghi 806.015.<br>- FP32: card ghi 3,223 MB, tệp thật 3,69 triệu byte; INT8 MatMul ghi 1,282 MB, tệp thật 1,247 triệu byte.<br>- Tốc độ bản INT8 toàn phần: card khoảng 96×, `config.json` 110,5×.<br>- MCD: card 3,28 dB, `config.json` 4,06 dB |
| Cơ chế đáng học | - **Graph ONNX tự mang trạng thái:** KV cache của encoder và decoder, bộ đệm tích chập, pha và đuôi overlap-add đều là đầu vào và đầu ra, nên phát được từng đoạn mà không cần mã trạng thái riêng.<br>- **Chunk thích ứng:** bắt đầu nhỏ (2 âm vị, nhìn trước 2) để ra âm sớm rồi tăng dần để đỡ tốn lượt chạy (`onnx.py`).<br>- **Chưng cất từ TTS lớn:** dữ liệu và độ dài âm vị lấy thẳng từ Kokoro-82M, kèm toàn bộ script dữ liệu và huấn luyện 3 giai đoạn |
| Hạn chế / rủi ro | - **Chỉ tiếng Anh**, không dùng được cho tiếng Việt.<br>- **Backend PyTorch nạp checkpoint tải từ mạng bằng `torch.load(..., weights_only=False)`** và không ghim revision: ai chiếm được repo HF là chạy được mã trên máy người dùng. CLI `--backend auto` chọn PyTorch khi máy có CUDA hoặc MPS. Nên dùng `--backend onnx` và ghim revision.<br>- **Đổi bộ chuyển âm sau khi công bố số:** 22/12 chuyển từ `misaki` sang `uccharan` (gói mới, repo tạo 13/11/2026, 5★); tôi không thấy số chất lượng được đo lại.<br>- **"Duplex token vào, âm ra" không nằm trong gói:** README của gói nói phải dùng graph ONNX thô; ví dụ kèm theo chỉ phát theo từng câu. TTFA 5 ms là thời gian model, chưa gồm chuyển âm vị.<br>- UTMOS là điểm do mô hình tự động chấm, không phải người nghe.<br>- **Phát hành tự động không có bước test:** mỗi lần đẩy vào `src/` trên `main` tự tăng phiên bản và đưa lên PyPI; action ghim theo thẻ, không theo SHA.<br>- Dự án mới vài tuần, một tác giả |
| So với | [`Kokoro-82M`](#ch-kokoro-tts) (model thầy: lớn hơn khoảng 100 lần, giọng nhiều hơn) · Piper (nhiều ngôn ngữ, có giọng tiếng Việt; chưa kiểm lại hôm nay) · KittenTTS nano (chưa có hồ sơ). Bảng so sánh trên model card là của tác giả, tôi chưa kiểm |
| Tích hợp | Hợp cho đọc thông báo hoặc voice agent tiếng Anh trên thiết bị yếu hay trong trình duyệt. Trước khi dùng: tự nghe với văn bản của mình (số, viết tắt, tên riêng), tự đo TTFA gồm cả chuyển âm vị, dùng ONNX, ghim phiên bản gói và revision model |
| Nguồn | [model card](https://huggingface.co/KingNish/Chotu-TTS-v0.3/blob/cb381cebf3b28d32156789dd3f43fe87f6c2c764/README.md) · [config.json](https://huggingface.co/KingNish/Chotu-TTS-v0.3/blob/cb381cebf3b28d32156789dd3f43fe87f6c2c764/config.json) · [pyproject.toml](https://github.com/KingNish24/chotu-tts/blob/44be71cb40c54d71a6cb71a5ca68ff11bf03f092/pyproject.toml) · [onnx.py](https://github.com/KingNish24/chotu-tts/blob/44be71cb40c54d71a6cb71a5ca68ff11bf03f092/src/chotu_tts/inference/onnx.py) · [torch.py](https://github.com/KingNish24/chotu-tts/blob/44be71cb40c54d71a6cb71a5ca68ff11bf03f092/src/chotu_tts/inference/torch.py) · [hub.py](https://github.com/KingNish24/chotu-tts/blob/44be71cb40c54d71a6cb71a5ca68ff11bf03f092/src/chotu_tts/cli/hub.py) · [textnorm.py](https://github.com/KingNish24/chotu-tts/blob/44be71cb40c54d71a6cb71a5ca68ff11bf03f092/src/chotu_tts/cli/textnorm.py) · [_cli.py](https://github.com/KingNish24/chotu-tts/blob/44be71cb40c54d71a6cb71a5ca68ff11bf03f092/src/chotu_tts/cli/_cli.py) · [auto-release.yml](https://github.com/KingNish24/chotu-tts/blob/44be71cb40c54d71a6cb71a5ca68ff11bf03f092/.github/workflows/auto-release.yml) · [publish.yml](https://github.com/KingNish24/chotu-tts/blob/44be71cb40c54d71a6cb71a5ca68ff11bf03f092/.github/workflows/publish.yml) · https://pypi.org/project/chotu-tts/ |

<a id="ch-openwhispr"></a>

## OpenWhispr/openwhispr (ảnh người dùng gửi, hồ sơ đọc tài liệu, 24/12/2026)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/OpenWhispr/openwhispr |
| Mô tả | App desktop đọc chính tả bằng giọng nói (macOS, Windows, Linux), chạy model STT cục bộ hoặc cloud; `package.json` 1.12.7, Node ≥ 24 |
| License | MIT (đọc ở `LICENSE`) |
| Số liệu | 14.050★ (GitHub search API, 24/12/2026) |
| Phiên bản đã đọc | `b8c547fe72304e5b38e9046efe59fd20326bb0b3` |
| Kiểm chứng | docs-read: README, LICENSE, `package.json` và tài liệu dẫn dưới đây, có chỗ chỉ đọc phần liên quan. Chưa đọc mã, không cài, không chạy |
| Lưu ý | README tuyên bố không thu thập dữ liệu, không telemetry; tôi chưa kiểm bằng mã. Chế độ cloud gửi âm thanh ra ngoài máy |
| Nguồn | [README.md](https://github.com/OpenWhispr/openwhispr/blob/b8c547fe72304e5b38e9046efe59fd20326bb0b3/README.md) · [LICENSE](https://github.com/OpenWhispr/openwhispr/blob/b8c547fe72304e5b38e9046efe59fd20326bb0b3/LICENSE) · [package.json](https://github.com/OpenWhispr/openwhispr/blob/b8c547fe72304e5b38e9046efe59fd20326bb0b3/package.json) |
