# 18 · Hệ sinh thái AI & lập trình Việt Nam

> Model tiếng Việt mã mở, toolkit NLP, dữ liệu, cộng đồng và sự kiện. Nhiều mục chỉ có 1 nguồn, cần bổ sung khi có link cụ thể (theo WORKFLOW.md).

## 1. Model ngôn ngữ tiếng Việt mã mở

| Model | Tổ chức | Ghi chú |
|---|---|---|
| **PhoGPT** (PhoGPT-4B, 4B-Chat, 7B5) | VinAI Research | Chuỗi LLM tiếng Việt mở 2023; vẫn được dùng làm baseline nghiên cứu 2026 (VietBinoculars, VietAIDetector) |
| **Vistral / Vistral-V** | Viet-Mistral · Vi-VLM | Mistral-7B tinh chỉnh tiếng Việt; Vistral-V là VLM tiếng Việt (cập nhật giữa 2024) |
| **ViGPT** | DopikAI-Labs | LLM đơn ngữ, instruction-tuned, mã + trọng số công khai |
| **URA-LLaMA / GemSUra / MixSUra** | URA, ĐH Bách Khoa TP.HCM | Tinh chỉnh từ LLaMA-2, Gemma, Mixtral; benchmark tiếng Việt |
| **Ghost-7b** | cộng đồng | zephyr-7b-beta tinh chỉnh 50% EN / 50% VI |
| **14B-R1** | GreenNode (VNG) | "LLM suy luận mở tiếng Việt đầu tiên" (9/2025) **(chưa xác minh)** |
| PhoBERT, ViT5, BARTpho, XPhoneBERT | VinAI, VietAI | Encoder/seq2seq nền tảng |
| Qwen/Gemma/Llama bản đa ngôn ngữ | – | Thường tốt hơn model VN chuyên biệt ở quy mô lớn |

## 2. Toolkit NLP tiếng Việt

| Toolkit | Repo | Ghi chú |
|---|---|---|
| **underthesea** | undertheseanlp/underthesea | v9.5.0 (5/2026); từ v9.3 định vị là "Agentic AI Toolkit" có NLP tiếng Việt: tách từ, POS, NER, phân loại, sentiment |
| **VnCoreNLP** | vncorenlp/VnCoreNLP | Java, 1 jar, GPL-3; tách từ, POS, NER, dependency parsing (NAACL 2018) |
| pyvi, PhoNLP, VnCoreNLP-python | – | |
| **awsome-vietnamese-nlp** | vndee/awsome-vietnamese-nlp | Danh sách tổng hợp tài nguyên NLP tiếng Việt – điểm khởi đầu |

## 3. Dữ liệu & benchmark

- **ViGen** (10/2025): bộ dữ liệu tiếng Việt mã mở "đầu tiên" gắn với Chiến lược AI quốc gia đến 2030, lộ trình 2026–2027; SotaTek và nhiều doanh nghiệp đóng góp.
- Stanford CRFM *Crossing Linguistic Horizons*: đánh giá toàn diện LLM tiếng Việt.
- VietBinoculars / VietAIDetector (2025–2026): phát hiện văn bản AI tiếng Việt.

## 4. Tổ chức, cộng đồng, sự kiện

| Tên | Loại | Ghi chú |
|---|---|---|
| VinAI Research (Hùng Bùi) | Lab | NeurIPS/ICML, mở PhoGPT, PhoBERT |
| VietAI | Cộng đồng/giáo dục | ViT5, khóa học |
| Zalo AI, FPT AI, Viettel AI, GreenNode (VNG) | Doanh nghiệp | Zalo AI Challenge, FPT AI Factory (NVIDIA), Viettel–NVIDIA Vietnam AI Open Hackathon 2026 (GenAI, Agentic, Physical AI) |
| VFOSSA | Hiệp hội mã nguồn mở | Software Freedom Day 2026: AI mở, blockchain, PQC, phần cứng mở |
| Codex Community Hackathon Hanoi (27/6/2026) | Sự kiện | 271 đơn, 150 builder; Lotus Hacks >1.000 dev, >200 dự án |
| Viblo, TopDev, ITviec, Dạy Nhau Học, Tôi đi code dạo | Cộng đồng/nội dung | Chia sẻ kỹ thuật, tuyển dụng |
| Xu hướng 2026 | – | Dev VN chuyển từ outsourcing sang "AI building"; dự án hướng ngành: sản xuất, logistics, TMĐT, nông nghiệp |

## 4b. Kỹ thuật agentic & pháp lý số tại VN (từ repo của chủ kho, mục 23, 2026-10-12)

- **Engineering agentic viết bằng tiếng Việt**: 19 repo của `seeker19110`/`donghanhcungban` (xboss, projects-template, X-Agents, dhcb, Dhcb-Tools, Sales-Hunter…) có CLAUDE.md, ADR, TRAPS.md, hook, skill, commit toàn tiếng Việt — bằng chứng rằng harness tiếng Việt chạy được với Claude Code/Codex/Hermes; 7 skill tiếng Việt cho kỹ sư Revit/AutoCAD (`Dhcb-Tools/skills`), 112 SKILL.md trong Hermes-Agents (vendor + tự viết).
- **AI cho AEC/BIM**: Dhcb-Tools (Revit/AutoCAD MCP + IDS/BCF), xboss (quản lý tiến độ MEP/ACMV) — nhánh ứng dụng theo ngành ít thấy trong các awesome list.
- **Pháp lý (theo docs nội bộ của các repo, chưa xác minh văn bản gốc):** Luật 91/2025/QH15 và NĐ 356/2025/NĐ-CP về bảo vệ dữ liệu cá nhân (hiệu lực 1/1/2026, thay NĐ 13/2023 mà docs nội bộ còn dẫn cùng DPIA, dhcb `security-audit-20260927.md`; xem [STANDARDS.md](../STANDARDS.md)); **NĐ 217/2026** BIM bắt buộc công trình cấp II từ 1/7/2026; **NĐ 207/2026** nhật ký thi công điện tử, dấu hoàn công; TT 09/2024; NĐ 70/2025 hoá đơn điện tử; NĐ 06/2021 → 35/2023 quản lý chất lượng công trình. Thanh toán: **SePay** (webhook chuyển khoản VietQR) dùng trong dhcb.
- Model VN nên theo dõi thêm: nhóm Hermes/Antigravity dùng Gemini 3.x làm model chính cho tiếng Việt (quan sát trong config, chưa có benchmark).
- **Repo VN về video-as-code và đội agent (tìm thấy khi kiểm bài đăng "điền form nhận 4 thứ", mục 22 §9i, 2/11/2026):** `HaiTLU/video-studio` (kho sản xuất video của Trung tâm Đào tạo ngắn hạn ĐH Thăng Long: 52 skill tiếng Việt, bảng đối chiếu nguồn/giấy phép từng skill, **không có LICENSE**), `hdduytran/one-studio-skill` (plugin video trọn gói, TTS tiếng Việt ZeroTTS, không LICENSE), `Freedombuiders/AIOS-Lite` (MIT, "hệ điều hành cho đội agent" có 8 bài học tiếng Việt), `lelongc/tools` (kho cá nhân giữ nguyên văn danh sách 20 repo video). Mẫu chung: viết tiếng Việt toàn bộ, vendor skill mở rồi ghi nguồn, nhưng hai trong bốn kho chưa khai license của chính mình.
- **`blogminhquy/javis-os` (mục 02 §4f, đọc mã 2/11/2026):** trợ lý tự host tiếng Việt nhiều sao nhất của VN mà kho đọc được (537★, 205 fork, MIT), 1.531 commit trong 4 tháng gần như toàn bộ do agent viết (4.116 trailer Co-Authored-By), nối Zalo/Pancake POS/Meta Ads qua MCP cho chủ shop; mã và comment tiếng Việt không dấu kèm GLOSSARY cho người đọc nước ngoài; README 12 ngôn ngữ có workflow kiểm dịch. Điểm cần đọc trước khi dùng: nhánh `bypassPermissions` khi không có allowlist, plugin Python chạy trong process, cập nhật bằng `git pull` không tag.
- **`duongbirken2510/AI-Money` (mục 21 §10g, đọc mã 3/11/2026):** thực nghiệm "AI tự kiếm tiền nuôi server" trong 20 ngày bằng Python thuần + SQLite + VietQR/SePay/Casso. Webhook ngân hàng làm đúng (HMAC, fail-closed). Nhưng có bot Facebook điều khiển Chrome qua CDP để đăng nhóm và trả lời bình luận, kèm skill viết rõ mục đích lách Admin Assist; thu số điện thoại và ngày sinh mà không thấy chính sách bảo mật; không có LICENSE.

## 4c. Repo & model tiếng Việt đã xác minh (2026-10-12)

> Số sao/lượt tải/tháng đọc trực tiếp trên GitHub và Hugging Face ngày 12/10/2026. Với model, **lượt tải trên HF** phản ánh mức dùng thật tốt hơn số sao GitHub.

| Repo / model | ★ · HF tải/tháng | License | Hoạt động gần nhất | Vì sao đáng dùng | Lưu ý |
|---|---|---|---|---|---|
| **VinAIResearch/PhoBERT** | 809★ · phobert-base ~66k + base-v2 ~65k | base/large MIT; **base-v2 AGPL-3.0** | 8/2026 (chỉ sửa README) | Encoder RoBERTa tiếng Việt chuẩn (EMNLP 2020 Findings); là nền của bi-encoder BKAI | Bản v2 AGPL; input cần tách từ trước (theo README, chưa tự kiểm) |
| **bkai-foundation-models/vietnamese-bi-encoder** (HF) | **~485k tải/tháng** | Apache-2.0 | 2024 (arXiv 2403.01616) | Model tiếng Việt được tải nhiều nhất trong đợt kiểm; embedding cho RAG, MRR@10 80,73 trên Zalo Legal 2021 | Huấn luyện phần lớn trên MS MARCO/SQuAD dịch máy; chỉ test trên dữ liệu pháp luật |
| **AITeamVN/Vietnamese_Embedding** (HF) | ~21,7k tải/tháng | Apache-2.0 | 5/2025 | BGE-M3 tinh chỉnh 300k bộ ba tiếng Việt, ngữ cảnh 2.048 token; MRR@10 0,818 so với BKAI 0,795 | Điểm tự báo cáo, một benchmark pháp luật duy nhất |
| **VinAIResearch/PhoWhisper** | 259★ · large ~8,2k | BSD-3-Clause | 11/2024 | Whisper tinh chỉnh 844 giờ đa giọng vùng miền; WER 4,67 trên VIVOS (ICLR 2024 Tiny Papers) | Repo chỉ trỏ tới model, không cập nhật từ 11/2024 |
| **pnnbao97/VieNeu-TTS** | 2,8k★ | Apache-2.0 | 12/10/2026 | TTS tiếng Việt hoạt động mạnh nhất (737 commit); v3 Turbo 48 kHz, 25 giọng, chạy CPU qua GGUF/ONNX, clone giọng tức thì | Một người phát triển; **v4 đóng, chỉ có API** |
| **nguyenthienhy/F5-TTS-Vietnamese** | 174★ · ~5,4k | Code MIT; **weights CC-BY-NC-SA-4.0** | 4/2025 | Pipeline fine-tune F5-TTS + weights ~1.000 giờ (ViVoice, VLSP 2021–23) | Weights cấm thương mại; repo ngừng từ 4/2025 |
| **thinhlpg/vixtts-demo** (viXTTS) | 518★ · ~0,8k | Code MPL-2.0; weights Coqui Public Model License | 4/2025 | XTTS-v2 tinh chỉnh tiếng Việt; 202 fork | README tự ghi "not actively maintained"; CPML **không thương mại** (chưa xác minh điều khoản) |
| **DAMO-NLP-SG/SeaLLMs** | 176★ · v3-7B-Chat ~1k | "SeaLLMs Terms of Use" (riêng) | 7/2024 | LLM Đông Nam Á của Alibaba DAMO; tiếng Việt được đánh giá trên M3Exam, Flores, Sea-bench (arXiv 2407.19672) | Ngừng từ giữa 2024; điều khoản riêng |
| **ZaloAI-Jaist/VMLU** | 83★ | MIT (README ghi "TBU") | 5/2024 | Benchmark kiểu MMLU cho LLM tiếng Việt (Zalo AI × JAIST): 10.880 câu, 58 môn | Leaderboard đóng băng từ 5/2024 |

**Nhận xét:** nhiều repo nền tảng đã **đóng băng** nhưng vẫn được dùng rất nhiều: VietAI/ViT5 (78★, commit cuối 2/2023), BARTpho (105★, 7/2024), pyvi (279★, 9/2024), trong khi PhoBERT + bi-encoder BKAI có hơn 600k lượt tải mỗi tháng. Với RAG tiếng Việt, cặp **bi-encoder BKAI / Vietnamese_Embedding + Qwen/Gemma đa ngôn ngữ** là lựa chọn thực dụng. Với TTS thương mại, cần chọn **VieNeu-TTS v3** (Apache-2.0), vì F5-TTS-Vietnamese và viXTTS đều có weights cấm thương mại, còn Audio8 (mục 14) không hỗ trợ tiếng Việt.

**Công cụ dev-agent do người Việt làm (17/10/2026):** `Manto-X/Agent_Board` (MIT, Python stdlib, mới tinh 17/10) — blackboard file + "gậy tiếp sức" `BATON.json` điều phối Claude/Codex/Antigravity desktop, zero-install, cầu chì 2 hiệp chống ping-pong. Hồ sơ đầy đủ + đọc cổng thật (baton là *quy ước* không phải lock, installer `curl | python3`) ở [mục 01](../01-ai-coding-agents/README.md) §3h.

**Bộ làm video AI cho kênh cá nhân của CuongIT (21/10/2026):** `Cuongyd196/auto-compare-video` (220★, HyperFrames), `Cuongyd196/remotion-cuongit-template` (208★, Remotion), `Cuongyd196/auto-video-gen` (184★, bản sao có ghi credit của `hoquanghai/Auto-Create-Video`, 322★) và app TTS `Cuongyd196/cit-voice-studio` (119★, đóng mã, chạy VieNeu-TTS v3 Turbo). Mỗi repo video kèm một skill cho Claude Code/Antigravity; agent tự viết kịch bản. Lưu ý trước khi dùng: repo Remotion không có LICENSE và commit font Segoe UI của Microsoft, LICENSE của auto-video-gen thay tên tác giả gốc, bộ cài CIT Voice Studio không ký số. Hồ sơ ở [mục 19](../19-agentic-video-media/README.md) §1f.

**Nội dung SEO/GEO tiếng Việt (25/10/2026):** infographic "SEO không thiếu việc, nhưng AI đang thay đổi cuộc chơi" của Danh Nolan (danhnolan.com) chia 5 cấp SEO × 7 mảng việc theo mức AI tự động hóa. Bài kiểm đối chiếu với tài liệu Google ở [mục 08](../08-awesome-lists-learning/README.md) §2h: khung "tác vụ, không phải vai trò" hợp lý, nhưng ảnh thiếu phần đo lường khi click giảm và phần kiểm soát crawler/snippet, và không nói ranh giới scaled content abuse.

**Công cụ sáng tạo do người Việt làm (13/10/2026):** `letuandat131/whiteboard-animation-vi` (~56★, mã gốc CC0-1.0) biến ảnh tĩnh thành video vẽ bảng trắng bằng app Gradio chạy cục bộ, tách nền bằng ISNet. Hồ sơ và kiểm ảnh ở [mục 22](../22-motion-design-animation/README.md) §9d. Lưu ý: giao diện tiếng Anh, ảnh bàn tay và tranh demo chưa có giấy phép.

## 4d. Nâng cấp 31/10/2026: rà repo lớn

> Hai việc. (1) Đọc lại số sao, license, trạng thái của 15 repo GitHub đã có trong mục 18 (GitHub search API và `meta_all` ngày 31/10/2026; với underthesea thì clone để đọc lịch sử LICENSE). (2) Tìm repo AI/dev Việt Nam còn thiếu: 16 truy vấn GitHub ("vietnamese llm/tts/asr/ocr/dataset/nlp/rag/whisper/legal/agent", topic `vietnamese`, "tiếng việt", repo tạo sau 1/10/2025). Hệ sinh thái nhỏ: ngoài VieNeu-TTS, không repo AI tiếng Việt mới nào vượt 1k★. Chọn **7 repo**, clone `--filter=blob:none`, đọc LICENSE, manifest, script cài, mã nạp model. **Không chạy script nào.** Số sao đọc 31/10/2026.

### 4d.1 Repo cũ: điều đã đổi

| Repo | Thay đổi | Hệ quả |
|---|---|---|
| `undertheseanlp/underthesea` | **Đổi license GPL-3.0 → Apache-2.0** (commit `d9c9ad3`, 7/2/2026); 1,8k★, v9.5.0, commit 29/10/2026 | Catalog đang ghi GPL-3.0 là sai. Nay nhúng được vào sản phẩm đóng mà không phải mở mã |
| `VinAIResearch/PhoGPT` | 794★; GitHub nhận **BSD-3-Clause** cho mã (catalog ghi "custom"); push cuối **12/11/2024** | Đóng băng gần 2 năm; điều khoản weights cần đọc riêng trên HF |
| `vncorenlp/VnCoreNLP` | 679★; push cuối **12/2/2023**; GitHub `NOASSERTION` | Đóng băng; dùng underthesea (nay Apache-2.0) thay thế |
| `vndee/awsome-vietnamese-nlp` | 320★; push cuối 28/10/2025 | Danh sách một năm chưa cập nhật, thiếu các model 2025–2026 |
| `VinAIResearch/PhoWhisper` · `nguyenthienhy/F5-TTS-Vietnamese` · `thinhlpg/vixtts-demo` · `ZaloAI-Jaist/VMLU` | Không đổi từ 11/2024 · 4/2025 · 4/2025 · 5/2024 | Đã ghi đóng băng ở §4c; nay có thay thế mới ở 4d.2 (ASR, TTS) |
| `pnnbao97/VieNeu-TTS` | 2,8k → **3,1k**★, 943 fork, commit 30/10/2026 | Vẫn là repo AI tiếng Việt lớn nhất và hoạt động mạnh nhất |
| `Viet-Mistral/Vistral-7B-Chat` | Không tồn tại trên GitHub (đây là model trên Hugging Face) | Trường `repo` trong catalog trỏ sai nền tảng |
| `DAMO-NLP-SG/SeaLLMs` | Repo còn (ls-remote có HEAD) nhưng search API không trả kết quả | Chưa đọc được số sao mới |

### 4d.2 Bảng nhanh 7 repo mới

| Repo | Nhóm | ★ · license | Commit cuối | Một dòng | Cờ |
|---|---|---|---|---|---|
| `thanglequoc/vietnamese-provinces-database` | Dữ liệu cho dev | 1,8k · MIT | 22/9/2026 | 34 tỉnh, 3.321 xã/phường sau sáp nhập; SQL cho 6 CSDL, JSON, Redis, Elasticsearch, GIS, mã bưu chính | Ranh giới GIS lấy từ bản đồ của nhà xuất bản |
| `th1nhhdk/local_ai_ocr` | OCR cục bộ | 888 · Apache-2.0 | 5/7/2026 | App PySide6 chạy DeepSeek-OCR-2 trên máy: ảnh/PDF → Markdown/Word | `trust_remote_code` với repo model bên thứ ba |
| `duydo/elasticsearch-analysis-vietnamese` | Tìm kiếm | 565 · Apache-2.0 | 30/10/2026 | Plugin `vi_analyzer` cho Elasticsearch 9.x, dùng bộ tách từ của Cốc Cốc | Cần build thư viện C++ |
| `tronghieuit/v-tts` | TTS | 385 · **CC-BY-NC-4.0** | 23/7/2026 | TTS 74,8M tham số, 5 giọng, clone giọng zero-shot, app `.exe` | Cấm thương mại; GitHub báo NOASSERTION |
| `zeroweight-ai/ZeroTTS` | TTS | 308 · MIT (code + weights) | 17/9/2026 | TTS zero-shot 202M tham số, ONNX trên CPU, không cần PyTorch | Benchmark không so với VieNeu-TTS |
| `ggroup-ai-lab/gipformer` | ASR | 156 · **không có LICENSE** | 17/9/2026 | Zipformer RNN-T 68M tham số, mạnh ở cuộc gọi tổng đài | README ghi MIT nhưng repo không có file |

### 4d.3 Hồ sơ ngắn

- **vietnamese-provinces-database.** 612 commit từ 11/2021, Thang Le Quoc 605 commit. Theo dõi từng nghị quyết sắp xếp đơn vị hành chính; bản v5.2.0 theo **388/NQ-UBTVQH16, hiệu lực 20/9/2026** (theo bảng trong README, chưa đối chiếu văn bản gốc). Dữ liệu tỉnh/xã sinh từ API của Tổng cục Thống kê bằng script Go có trong repo, nên tái tạo được; thêm bảng vùng, loại đơn vị, tên tiếng Anh, slug. Bản phát hành tải từ CDN riêng `vn-provinces-ds.thanglequoc.xyz`. Có `AGENTS.md` và cấu hình OpenCode để agent bảo trì. ⚠️ Ranh giới GIS "derived from" bản đồ `sapnhap.bando.com.vn` của NXB Tài nguyên Môi trường và Bản đồ; README cấp MIT cho toàn bộ, nhưng quyền phân phối lại dữ liệu bản đồ gốc **(chưa xác minh)**. 0/14 action ghim SHA. Dùng: tải zip đúng phiên bản theo bảng Download, đừng lấy nhánh `master`.
- **local_ai_ocr.** Một người viết (52 commit, 11/2025–7/2026), giao diện tiếng Việt tự bật khi máy có Cốc Cốc hoặc Zalo. `env_setup_linux.sh` tải Python standalone, PyTorch cu130, wheel flash-attn từ repo cá nhân `mjun0812`, rồi `huggingface-cli download Dogacel/Universal-DeepSeek-OCR-2` (6,67 GB). ⚠️ README ghi "không liên lạc đi đâu", nhưng `transformers_service.py` nạp model bằng ID Hub với **`trust_remote_code=True`**, không ghim `revision`, không đặt `HF_HUB_OFFLINE`: khi có mạng, mỗi lần nạp vẫn hỏi Hub, và mã Python của repo model **bên thứ ba** (không phải `deepseek-ai`) sẽ được chạy. Muốn dùng cho tài liệu nhạy cảm: đặt `HF_HUB_OFFLINE=1` sau khi tải, đọc mã trong thư mục model, hoặc chuyển sang model chính chủ. Không có CI.
- **elasticsearch-analysis-vietnamese.** Plugin lâu năm (từ 3/2014, 283 commit, v9.3.0), bọc bộ tách từ C++ của Cốc Cốc; trả token như "cộng hòa", "xã hội" thay vì từng âm tiết. Hữu ích cho RAG lai (BM25 + embedding BKAI ở §4c) với tài liệu tiếng Việt. Cần build `coccoc-tokenizer` và đặt từ điển ở `/usr/local/share/tokenizer/dicts`; license của thư viện Cốc Cốc cần kiểm riêng **(chưa xác minh)**. Commit 7/2026 thêm một file "Arcade architecture analysis" do tác giả ẩn danh viết, không ảnh hưởng mã.
- **v-tts.** 22 commit của một người (12/2025–7/2026). File LICENSE là **CC-BY-NC-4.0** (GitHub không nhận dạng nên báo NOASSERTION): cấm dùng thương mại, giống F5-TTS-Vietnamese và viXTTS ở §4c. Bản `.exe` 394 MB không ký số, lần đầu chạy tải model ~100 MB từ Hugging Face. Trong `dist/` còn con trỏ LFS tên `ValtecTTS.exe`, gợi ý dự án từng mang tên khác; nguồn gốc dữ liệu huấn luyện không ghi **(chưa xác minh)**.
- **ZeroTTS.** 63 commit (15/8–17/9/2026), bản PyPI `zerotts` 0.1.5. Code và weights **MIT**; `NOTICE` và `LICENSES/` liệt kê đúng phần bên thứ ba (decoder MOSS-Audio-Tokenizer Apache-2.0, quy tắc chuẩn hoá số của `soe-vinorm` MIT). Suy luận chỉ cần `onnxruntime`, không PyTorch; weights ~900 MB tải từ Hub, có tuỳ chọn `--revision` để ghim. ⚠️ Câu "chính xác nhất trong các TTS tiếng Việt mở" dựa trên benchmark ZeroBench-TTS tự làm (WER 1,03%), chỉ so với OmniVoice, XTTS-v2-vietnamese, viXTTS; **không có VieNeu-TTS**, repo phổ biến nhất. Bộ benchmark là CC-BY-NC-4.0. Repo đứng yên từ 17/9.
- **gipformer (G-Group).** 12 commit, chỉ có script suy luận (`infer_onnx.py`, `infer_pytorch.py`) và 18 file âm thanh mẫu; model trên HF `g-group-ai-lab/gipformer1.5-68M-rnnt`. Bảng WER so với 13 model (PhoWhisper, Qwen3-ASR, Parakeet…): tốt nhất trên 4 tập tổng đài **riêng tư** và 4 tập miền công khai do chính nhóm phát hành; trên vivos/Common Voice/VLSP thì `hynt/Zipformer-30M-RNNT-6000h` (30M) tốt hơn. ❌ README gắn badge "License: MIT" và link `LICENSE`, nhưng repo **không có file LICENSE**: về mặt pháp lý chưa được cấp quyền. Hợp làm ứng viên ASR nhẹ thay PhoWhisper (đóng băng) sau khi nhóm bổ sung license.

### 4d.4 Mẫu chung rút ra

1. **License tiếng Việt hay "lệch nhãn"**: underthesea đổi sang Apache-2.0 mà catalog chưa biết; v-tts là CC-BY-NC nhưng GitHub báo NOASSERTION; gipformer ghi MIT mà không có file. Đọc file LICENSE và lịch sử của nó.
2. **TTS tiếng Việt cho thương mại giờ có hai lựa chọn mở**: VieNeu-TTS v3 (Apache-2.0) và ZeroTTS (MIT, ONNX/CPU). F5-TTS-Vietnamese, viXTTS, v-tts đều cấm thương mại.
3. **App "offline" vẫn có thể chạy mã tải về**: `trust_remote_code=True` với repo model không ghim là đường cho mã lạ chạy trên máy. Ghim `revision` và đặt `HF_HUB_OFFLINE=1`.
4. **Ngày push không phản ánh nội dung**: commit gần đây có thể chỉ là CI, font hoặc README. Kiểm commit chạm vào mã/dữ liệu, không chỉ ngày.
5. **Benchmark tự làm bỏ sót đối thủ mạnh** (ZeroTTS không so VieNeu-TTS; gipformer mạnh nhất trên tập riêng tư). Với tiếng Việt, vẫn thiếu một leaderboard ASR/TTS độc lập; VMLU cho LLM đã đóng băng từ 5/2024.

**Nguồn §4d:** GitHub search API 31/10/2026 (`repo:` cho repo cũ, 16 truy vấn) · `git ls-remote` cho `DAMO-NLP-SG/SeaLLMs`, `Viet-Mistral/Vistral-7B-Chat` · clone `undertheseanlp/underthesea` (LICENSE, `git log -- LICENSE`) · clone `--filter=blob:none` 7 repo mới, đọc: vietnamese-provinces-database (LICENSE, README (bảng nghị quyết, Download, GIS, FAQ), AGENTS.md, workflows), local_ai_ocr (LICENSE, README, `env_setup_linux.sh`, `requirements.txt`, `src/{transformers_service,lang_handler,config}.py`), elasticsearch-analysis-vietnamese (README, git log, tags), v-tts (LICENSE, README, `dist/`, `src/`), ZeroTTS (LICENSE, NOTICE, LICENSES/, README (Install, Benchmarks, License), `src/zerotts/{hub,cli}.py`), gipformer (README, cây file) · https://huggingface.co/g-group-ai-lab/gipformer1.5-68M-rnnt · https://huggingface.co/zeroweight-ai/ZeroTTS · https://sapnhap.bando.com.vn (link trong README, chưa mở)

## 4e. Hồ sơ mhfed/vn-law-check: skill audit pháp lý website và mobile app theo luật Việt Nam 2025–2026 (link người dùng gửi, đọc mã 3/11/2026)

> Đọc mã tại `5847e324337faab6886b6aedfd4e9bea4e0f2fea` (v1.3.0, 2/11/2026). Clone đủ lịch sử: 18 commit, toàn bộ trong ngày 2/11/2026, một tác giả. Số sao lấy từ GitHub search API ngày 3/11/2026. **Không chạy, cài hay build mã của repo**; `tests/run.sh` và `scan.sh` chỉ được đọc. Điều khoản luật đối chiếu với tóm tắt của EY và Luật Việt An, **chưa đọc toàn văn** (thuvienphapluat trả 403).

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/mhfed/vn-law-check |
| Mô tả 1 dòng | Bộ checklist + skill cho coding agent (Claude Code, Cursor, Copilot, Windsurf, Cline, Codex): quét code hoặc URL để phân loại site, rồi audit theo luật dữ liệu cá nhân, TMĐT, an ninh mạng, người tiêu dùng, quảng cáo, giao dịch điện tử và AI của Việt Nam, có dẫn Điều/khoản |
| Loại | checklist / agent skill + Claude plugin marketplace |
| License | MIT cho mã và cấu trúc. GitHub hiện `NOASSERTION` vì file `LICENSE` có thêm đoạn ghi chú sau văn bản MIT. Dòng copyright ghi "Contributors to vn-web-compliance-audit", là tên cũ của dự án. Văn bản pháp luật được dẫn là tài liệu công khai, không thuộc phạm vi license |
| Phiên bản đã đọc | `5847e324337faab6886b6aedfd4e9bea4e0f2fea` (plugin.json `1.3.0`) |
| Kiểm chứng | 2026-11-03; code-read: README, LICENSE, SKILL.md, AGENTS.md, 10 file `references/`, `sources/legal-references.md`, `scripts/scan.sh`, `scripts/fetch-site.sh`, `install.sh`, `tools/sync.sh`, `tests/run.sh` + 8 fixture `EXPECTED`, `.github/workflows/check.yml`, `.claude-plugin/marketplace.json`, `plugin.json`. Chưa chạy test |
| ★ (ngày) | 126★, 29 fork (2026-11-03, GitHub search API). Repo tạo 2/11/2026. Topic: `claude-plugin`, `agent-skills`, `cursor-rules`, `legal-tech`, `vietnam` |
| Tác giả | `mhfed`: dev web/TypeScript cá nhân. Các repo khác đều dưới 10★ (`next-query-sync`, `react-shadcn-shopping-cart`, `gom`…). README tự nhận "Mình là dev, không phải luật sư". Web search 3/11/2026 chưa thấy bài viết hay thảo luận bên ngoài về repo |

**Cấu trúc thật (đối chiếu với README)**

- **Một nguồn, nhiều bản copy.** Nguồn gốc là `AGENTS.md`, `SKILL.md`, `references/`, `sources/`, `examples/`, `scripts/`. `tools/sync.sh` sinh ra `CLAUDE.md`, `.windsurfrules`, `.clinerules`, `.github/copilot-instructions.md`, `.cursor/rules/*.mdc` (thêm frontmatter) và bản trong `plugins/vn-law-check/` (copy file thật, vì thư mục plugin của Claude không nhận symlink). CI chạy `sync.sh --check` và báo lỗi khi bản copy bị lệch so với nguồn.
- **Triage trước khi audit** (`references/00-triage.md`). `scan.sh` grep 10 nhóm tín hiệu (FORM, TRACKING, COMMERCE, AUTH, MARKETPLACE, AI, PERMISSIONS, SDK_TRACKING, ADS_SDK, FOREIGN_HOST), nhận diện Flutter/React Native/Expo/Android/iOS, rồi in `LEVEL=0..3 AI= FOREIGN_HOST= APP=` kèm bằng chứng `file:dòng:đoạn khớp`. Site mức 0 chỉ nhận 1 dòng kết luận, không phải bảng checklist dài. Regex có mẫu cho JSX đã compile (`jsx("form"`) để bắt form trong bundle React/Next. Script chạy được trên bash 3.2 của macOS vì không dùng `declare -A`.
- **Quét theo URL** (`fetch-site.sh`): tải trang chủ, tối đa 15 trang cùng gốc có tên gợi ý chính sách/giỏ hàng/đăng nhập và tối đa 20 file JS, rồi quét như code. Header phản hồi được dùng để đoán hosting (Vercel, Cloudflare, CloudFront…).
- **Test**: 8 fixture (static-blog, landing-form, shop, marketplace, ai-chat, spa-url phục vụ qua `python3 -m http.server`, rn-app, flutter-shop), mỗi fixture có `EXPECTED` dạng `LEVEL=… AI=… APP=…`.
- **Cách ghi chưa chắc chắn**: điều khoản nào chưa đối chiếu toàn văn thì ghi `CHƯA XÁC MINH` ngay tại chỗ, và SKILL.md cấm agent tự điền số điều hay mức phạt cho các mục đó. Mỗi phát hiện xếp 🔴/🟡/🟢/⚪. Báo cáo phải đóng bằng phần giới hạn và khuyến nghị tham vấn luật sư.
- **Không có telemetry.** Mạng chỉ dùng trong `fetch-site.sh` (GET tới site đang quét, UA `vn-law-check (+github…)`) và `install.sh` (`git clone` nhánh `main`).

**Vì sao đáng tham khảo**

- Đây là bộ rule compliance theo **luật Việt Nam mới** đầu tiên cho coding agent mà kho tìm được. Các bộ privacy lớn hơn vẫn dẫn luật cũ: `mukul975/Privacy-Data-Protection-Skills` (328★, Apache-2.0, đọc HEAD `9b2ef9e` ngày 16/3/2026) vẫn ghi "Decree 13/2023/ND-CP" trong nhiều skill APAC, trong khi NĐ 13 hết hiệu lực từ 01/01/2026.
- Mẫu đáng học cho mọi skill "audit theo luật": **triage bằng máy có bằng chứng** → chỉ mở checklist áp dụng được → mỗi dòng có Điều/khoản → chỗ chưa kiểm ghi rõ và cấm agent bịa. Cách này khác GESF (mục 09 §2b), nơi công cụ tự chấm điểm "100%".
- Thời hạn xử lý quyền chủ thể dữ liệu ghi theo **Điều 5 NĐ 356/2025**: phản hồi 2 ngày làm việc; xem/sửa 10 ngày; rút đồng ý/hạn chế/phản đối 15 ngày; xóa 20 ngày. Hai bản tóm tắt độc lập (EY, Luật Việt An) cho cùng các mốc này, kèm mốc 15/20/30 ngày khi phải phối hợp bên thứ ba. Mốc "72 giờ" chung là của NĐ 13/2023 cũ. Chỗ này lệch với X-Templates (xem dưới).
- Tách nguồn khỏi bản copy cho từng công cụ và có CI chặn lệch là cách phân phối một bộ rule cho 6 agent mà không phải sửa tay 6 chỗ.

**Hạn chế / rủi ro (tự kiểm 3/11/2026)**

- ⚠️ **README ghi "còn 32 chỗ CHƯA XÁC MINH", nhưng tại HEAD đếm được 43 dòng** trong `references/`. 11 dòng thêm đến từ `09-mobile-app.md`, mới thêm ở v1.3.0 (43 − 11 = 32), nên con số trong README đã cũ sau đợt thêm mobile.
- ⚠️ Bảng mức trong `00-triage.md` ghi mức 3 = "Toàn bộ `01`–`08`" và "không áp đủ 8 checklist", chưa tính `09-mobile-app`. Bảng mô tả mức 3 là "có tài khoản, **hoặc** xử lý dữ liệu lớn, **hoặc** là nền tảng", nhưng `scan.sh` chỉ xếp mức 3 khi có **cả** AUTH **và** MARKETPLACE. Một SaaS có đăng nhập mà không có từ khóa người bán sẽ bị xếp mức 1 hoặc 2.
- ⚠️ `fetch-site.sh` lọc link cùng gốc bằng so khớp tiền tố (`[[ "$href" == "$origin"* ]]`), nên `https://shop.vn.example.com/...` vẫn lọt qua khi quét `https://shop.vn`. Thêm vào đó `curl -L` đi theo redirect sang miền khác. Tuyên bố "không gửi request đi đâu khác" vì vậy chỉ đúng với site bình thường **(suy từ mã, chưa chạy thử)**.
- Grep heuristic: chữ "thanh toán" trong bài blog cũng bị tính là COMMERCE, và tài liệu tự nói phải xem lại bằng chứng. Quét qua URL không thấy được phía server (chatbot gọi AI ở backend, nơi lưu dữ liệu).
- Tuổi đời một ngày, một tác giả không phải luật sư, chưa có issue hay PR từ bên ngoài. Phần lớn số điều lấy từ tóm tắt của công ty luật và báo chí. Mức phạt NĐ 330/2026 và toàn bộ khung phạt TMĐT, quảng cáo, AI còn `CHƯA XÁC MINH`.
- Cài bằng `curl … | bash` sẽ clone `main` không ghim tag. `install.sh` chèn khối có marker vào `AGENTS.md`/`CLAUDE.md` của dự án (không ghi đè, chạy lại không chèn trùng) nhưng xóa và tạo lại `.vn-law-check/` mỗi lần chạy.

**So với lựa chọn cùng loại (GitHub search API 3/11/2026)**

| Repo | ★ · license | Phạm vi | Khác biệt |
|---|---|---|---|
| **mhfed/vn-law-check** | 126 · MIT (+ghi chú) | Luật VN 2025–2026, web + mobile | Triage bằng `scan.sh` + fixture CI. Đánh dấu `CHƯA XÁC MINH` tại chỗ |
| `waldo-van-der-code/deutsches-recht-mit-claude` | 44 · MIT (`4c5e72d`, 20/10/2026) | DSGVO/BFSG/Widerruf của Đức | Mẫu gần nhất: 4 skill thuần Markdown, `/legal-audit` quét code hoặc URL. Không có script quét hay test |
| `mukul975/Privacy-Data-Protection-Skills` | 328 · Apache-2.0 (`9b2ef9e`, 16/3/2026) | 282+ skill GDPR/CCPA/PIPL/DPDP… | Rộng nhưng phần Việt Nam còn dẫn NĐ 13/2023 đã hết hiệu lực |
| `Sushegaad/Claude-Skills-Governance-Risk-and-Compliance` | 1.031 · MIT | ISO 27001, SOC 2, GDPR… | Hướng dẫn GRC tổng quát, không theo luật VN **(chỉ đọc mô tả)** |
| `greenarmor/GESF` (mục 09 §2b) | 48 · MIT | GDPR/OWASP/CIS dạng control JSON | CLI tự chấm điểm, không có checklist VN |

**Tích hợp**

- Dùng làm **bước rà soát ban đầu** trước khi phát hành site hoặc app có người dùng Việt Nam. Không dùng làm bằng chứng tuân thủ gửi ra ngoài. Ghim commit hoặc tag khi cài (`git clone` rồi checkout `5847e32`) thay vì `curl | bash` vào `main`.
- Dự án đã có khung compliance (X-Templates `framework/16-compliance-privacy/vietnam-data-law.md`) nên đối chiếu từng mốc thời hạn và số điều, chưa nên nhúng nguyên bộ. Phần đáng lấy là triage và kỷ luật `CHƯA XÁC MINH`.
- Khi quét URL của site người khác: chỉ dùng kết quả để báo riêng cho chủ site, đúng như README dặn.

**Liên quan:** mục 09 §2b (GESF), mục 20 (Claude plugin marketplace, SKILL.md), mục 04 (AGENTS.md), §4b (pháp lý số tại VN, nhận định NĐ 13/2023 lấy từ docs nội bộ đã cũ), mục 23.

**Nguồn §4e:** clone đủ lịch sử `mhfed/vn-law-check` HEAD `5847e324337faab6886b6aedfd4e9bea4e0f2fea` (3/11/2026) · GitHub search API 3/11/2026 (`repo:mhfed/vn-law-check`, `user:mhfed`, 3 truy vấn chủ đề compliance/GDPR skill) · clone `--depth 1 --filter=blob:none`: `waldo-van-der-code/deutsches-recht-mit-claude` `4c5e72d`, `mukul975/Privacy-Data-Protection-Skills` `9b2ef9e` (grep "Decree 13/2023") · https://www.ey.com/vi_vn/technical/tax/tax-and-law-updates/nghi-dinh-so-356-2025-nd-cp-quy-dinh-chi-tiet-mot-so-dieu-va-bien-phap-thi-hanh-luat-bao-ve-du-lieu-ca-nhan · https://luatvietan.vn/diem-moi-cua-nghi-dinh-356-2025-so-voi-nghi-dinh-13-2023-ve-huong-dan-bao-ve-du-lieu-ca-nhan.html · https://english.luatvietnam.vn/legal-updates/the-latest-law-on-personal-data-protection-and-the-guiding-documents-892-106778-article.html

## 5. Gợi ý bổ sung tiếp

- Thêm link GitHub cụ thể của từng model/toolkit (số sao, ngày cập nhật) khi có.
- Theo dõi: Hugging Face `vinai`, `VietAI`, `Vi-VLM`, `GreenNode`; GitHub topic `vietnamese-nlp`.

## 5b. Nâng trần 2/11/2026: benchmark tiếng Việt chạy được và cổng kiểm văn bản tiếng Việt (yêu cầu người dùng)

> Tìm cổng đo cho model và văn bản tiếng Việt. Gồm 6 truy vấn GitHub ("vietnamese benchmark llm", "vietnamese llm evaluation", "VNHSGE", "vietnamese mteb", "SEA-HELM", "vietnamese eval") và đọc mã của ba bộ đánh giá lớn (MTEB, lm-evaluation-harness, HELM) để đếm task tiếng Việt. Số sao lấy từ GitHub search API ngày 2/11/2026. **Không chạy mã nào của các repo.** Hệ sinh thái nhỏ: phần lớn benchmark tiếng Việt riêng lẻ trên GitHub có dưới 5★ (VLegal-Bench, V-MTEB của haisonle001, ViLegalREB…), nên không thêm.

**Trần hiện tại**

- Benchmark LLM duy nhất là VMLU (§4c), đóng băng từ 5/2024. Embedding tiếng Việt (§4c) chỉ có điểm **tự báo cáo** trên một tập pháp luật.
- §4d.4 ý 5 đã ghi: thiếu leaderboard độc lập. TTS và ASR chỉ có benchmark tự làm.
- Chưa có **cổng máy cho văn bản tiếng Việt** do agent sinh (Unicode NFC, kiểu đặt dấu, câu dịch máy), dù các repo của chủ kho viết toàn bằng tiếng Việt (§4b).

**Bảng repo mới**

| Repo | Lớp | ★ · license (2/11/2026) | Commit cuối | Vì sao nâng trần | Rủi ro |
|---|---|---|---|---|---|
| `embeddings-benchmark/mteb` (benchmark **VN-MTEB**) | Cổng máy | 3,5k · Apache-2.0 | 2/11/2026 | Benchmark `VN-MTEB (vie, v1)` gồm **50 task**: 24 retrieval, 12 classification, 5 clustering, 3 pair-classification, 3 reranking, 3 STS. Tham chiếu EACL 2026 Findings. Đã khai báo sẵn model tiếng Việt trong `vi_vn_models.py`: bi-encoder BKAI, AITeamVN/Vietnamese_Embedding (§4c), 4 model GreenNode, halong_embedding, sup-SimCSE PhoBERT | Tên task (`MSMARCO-VN`, `FiQA2018-VN`, `Banking77VNClassification`…) cho thấy phần lớn được dịch từ tập tiếng Anh, có thể lệch tiếng Việt tự nhiên. Cách dịch **(chưa xác minh)** |
| `aisingapore/SEA-HELM` | Cổng máy | 42 · LICENSE là MIT, `pyproject.toml` ghi Apache-2.0 | 5/8/2026 | Bộ đánh giá LLM Đông Nam Á của AI Singapore (v1.3.0), làm nền cho leaderboard SEA-LION. Khoảng **20 nhóm task có cấu hình `vi`**: NLU, NLG, NLR, an toàn (toxicity, nội dung văn hoá), IFEval, MT-Bench, long-context, vision. Điểm tính trên 8 lượt chạy, có khoảng tin cậy | ❌ License trong file và trong manifest mâu thuẫn. Python ghim 3.12, phụ thuộc flashinfer bản cu129 (cần GPU NVIDIA). Ít sao |
| `Xdao85/VNHSGE` | Dữ liệu benchmark | 31 · **không có LICENSE** | 30/10/2026 | Đề thi tốt nghiệp THPT: 9 môn, 19.000 câu trắc nghiệm + 300 câu tự luận Văn, có ảnh, song ngữ (arXiv 2305.12199). Ngày 30/10/2026 thêm bộ train/test cho 5 môn; `Dataset/NOTES.md` ghi lại mọi chỗ sửa tay | Không có LICENSE nên chưa được cấp quyền dùng. Một phần lấy từ sách đề thi thử có bản quyền (theo NOTES). Đề công khai 2019–2023 nhiều khả năng đã nằm trong dữ liệu huấn luyện của model (nhiễm dữ liệu) |
| `jangtrinh/design-os-vietnamese` | Cổng máy (lint văn bản) | 10 · **PolyForm Shield 1.0.0** (không phải license OSI) | 1/11/2026 | Linter offline `shared/scripts/validate_copy.py` (1.745 dòng): chuẩn hoá NFC, kiểu dấu cũ/mới (`hoà`/`hòa`), câu dịch máy, luật theo ngành. `check_i18n_parity.py` kiểm khớp khoá và plural ICU giữa en/vi. Có 16 skill cho Claude Code/Codex/Gemini, CI chạy unittest | PolyForm Shield cấm dùng trong sản phẩm cạnh tranh với tác giả. ⚠️ README ghi "489 golden evaluation pairs" nhưng đếm được **575 dòng** trong `evals/*/pairs.jsonl`. Luật pháp lý trong rule chưa đối chiếu văn bản gốc. Tác giả cũng là upstream của `design-os-3d-blender` (mục 23 §6.1) |

**Cổng có sẵn trong công cụ kho đã có (không thêm vào catalog):**

- `EleutherAI/lm-evaluation-harness` (mục 07) có task tiếng Việt chạy ngay. Đếm file theo nhóm: `global_mmlu` vi (64), `mmlu_prox` (33), `include` (18), `mlqa` (13), `global_piqa` (4), `okapi` (5), cùng `belebele` `vie_Latn`, `xcopa`, `xnli`, `xquad`.
- `stanford-crfm/helm` (mục 07 đã loại vì vào chế độ bảo trì từ 1/6/2026) chứa bộ **MELT** cho tiếng Việt, 21 scenario: ViMMRC, Zalo QA, VSEC (sửa chính tả), VLSP/VSFC (cảm xúc), ViHSD/ViCTSD (độc hại), PhoMT, VietNews, kèm metric thiên kiến và độc hại. ⚠️ "VHELM" trong HELM là đánh giá **vision-language**, không phải tiếng Việt.

**Stack nâng trần**

1. **RAG tiếng Việt**: chạy phần retrieval của VN-MTEB cho bi-encoder BKAI và Vietnamese_Embedding (§4c) trên cùng cấu hình, thay cho MRR tự báo cáo. Ghép BM25 qua `elasticsearch-analysis-vietnamese` (§4d), rồi đo lại.
2. **Chọn LLM**: dùng task `vi` của lm-evaluation-harness (global_mmlu vi, belebele) làm cổng nhanh trong CI. VMLU (§4c) và VNHSGE đo kiến thức phổ thông. SEA-HELM dùng khi cần đánh giá rộng, có an toàn và văn hoá.
3. **Văn bản agent sinh**: chuẩn hoá NFC, thống nhất một kiểu đặt dấu và kiểm khớp khoá i18n en/vi trước khi merge nội dung UI. Lấy ý tưởng từ design-os-vietnamese; nếu sản phẩm có thể cạnh tranh với tác giả thì tự viết lại, đừng nhúng mã.
4. **Chống nhiễm dữ liệu**: giữ một tập test riêng gồm đề hoặc văn bản ra đời **sau** mốc dữ liệu của model, và công bố phương pháp (bài học từ gipformer, §4d).

**Nguồn §5b:** GitHub search API 2/11/2026 (6 truy vấn chủ đề; `repo:` cho 6 repo) · clone `--filter=blob:none`: embeddings-benchmark/mteb (HEAD `da9f201` 2/11/2026: LICENSE, `mteb/benchmarks/benchmarks/benchmarks.py` khối `VN_MTEB`, `mteb/models/model_implementations/vi_vn_models.py`), aisingapore/SEA-HELM (`9be3986` 5/8/2026: LICENSE, README.md, pyproject.toml, `seahelm_tasks/**` khoá `vi:`), Xdao85/VNHSGE (`04c845d` 30/10/2026: README.md, `Dataset/NOTES.md`, cây file), jangtrinh/design-os-vietnamese (`63dc654` 1/11/2026: LICENSE, README.md, `shared/scripts/validate_copy.py`, `evals/*/pairs.jsonl`, `.github/workflows/ci.yml`), EleutherAI/lm-evaluation-harness (`d6de816` 14/9/2026: cây `lm_eval/tasks`), stanford-crfm/helm (`63754d0` 5/6/2026: `run_entries_melt.conf`, `melt_*` scenario, `docs/vhelm.md`) · https://aclanthology.org/2026.findings-eacl.86/ · https://arxiv.org/abs/2305.12199 · https://leaderboard.sea-lion.ai/

## 5c. Vietnamese domain evaluation

> Mở rộng ngày 2/11/2026. §5b đã có VMLU/VN-MTEB/SEA-HELM và linter tiếng Việt; mục tiêu tiếp theo là **đúng domain, bền trước biến thể ngôn ngữ, hiển thị đúng trong sản phẩm**. Không coi một điểm leaderboard là đủ để chọn model cho mọi ứng dụng tiếng Việt.

### 5c.1 Retrieval theo domain và phương ngữ

| Nguồn | Cơ chế / giá trị | Trạng thái kiểm và giới hạn |
|---|---|---|
| [ViRE — longstnguyen/ViRE](https://github.com/longstnguyen/ViRE/tree/60ea7155134eaa426ab1d0a82d2bbbf327d1b470) | Benchmark retrieval đa domain; [paper EACL 2026](https://aclanthology.org/2026.findings-eacl.110/) mô tả sáu domain, mười dataset và so lexical/dense/sparse/late-interaction/hybrid cùng giao thức | 7★ · code MIT · HEAD `60ea715` (2026-10-17), đọc 2/11/2026. Đọc README, LICENSE và mã eval; quyền dữ liệu nguồn phải kiểm từng dataset, không suy ra từ code MIT; chưa tái lập điểm |
| [VialectBench](https://vialectbench.github.io/) + [paper](https://arxiv.org/abs/2608.10414) | So cặp câu chuẩn/phương ngữ giữ nguyên ý và nhãn; đo giảm điểm và đổi từ đúng sang sai | Đã đọc trang/paper metadata 2/11/2026; link “Code” trên trang dẫn tới tổ chức chỉ thấy website công khai, chưa xác minh có harness và tập dữ liệu đầy đủ. Chỉ dùng thiết kế phép đo và ví dụ công khai; không gọi là bộ eval đã chạy được |
| VMLU / SEA-HELM / VN-MTEB (§5b) | Năng lực tổng quát, văn hóa/an toàn và embedding retrieval | Dùng làm baseline; [paper VMLU](https://aclanthology.org/2025.acl-long.563/) cho thấy thiết kế prompt ảnh hưởng kết quả, nên luôn ghi template/chat format và revision |

**ViRE (Long S. T. Nguyen, Tho T. Quan):** khác bảng xếp hạng model đơn lẻ ở chỗ giữ giao thức so retrieval xuyên domain. Nên lấy tập giống dữ liệu sản phẩm và so BM25, embedding, hybrid rồi reranker trong cùng corpus/chunking; không chuyển kết quả trên bộ giáo dục thành lời khuyên chắc chắn cho pháp lý/y tế. Liên kết cổng nDCG/Recall và chunking ở mục 10, kiểm dữ liệu ở mục 15, chống nhiễm tập test ở mục 24. Đọc [`cli.py`](https://github.com/longstnguyen/ViRE/blob/60ea7155134eaa426ab1d0a82d2bbbf327d1b470/src/vi_retrieval_eval/cli.py) và [`metrics.py`](https://github.com/longstnguyen/ViRE/blob/60ea7155134eaa426ab1d0a82d2bbbf327d1b470/src/vi_retrieval_eval/metrics.py): quickstart lấy mẫu cả query và candidate corpus; metric loại gold index ngoài miền và có heuristic đổi chỉ số 1-based. Vì vậy phải báo kích thước candidate pool, kiểm coverage/qrels và chuẩn hóa ID tường minh trước khi so hệ thống; điểm trên corpus lấy mẫu không đại diện chỉ mục production đầy đủ.

### 5c.2 Chuẩn Unicode và bản địa hóa

| Lớp | Quy tắc tham khảo | Cổng nên có |
|---|---|---|
| Nội dung lưu/truy vấn | [UAX #15 — Unicode Normalization Forms](https://www.unicode.org/reports/tr15/) | Kiểm cặp NFC/NFD tiếng Việt cho tìm kiếm, khóa và so khớp; lưu bản gốc khi cần audit. NFKC là compatibility normalization, không tự thay NFC hay bỏ dấu |
| Ngày, số, tiền, plural | [UTS #35 / CLDR](https://www.unicode.org/reports/tr35/) | Test `vi-VN`, `en-US` và timezone do người dùng chọn; không ghép chuỗi số/ngày bằng tay. Việc tiếng Việt ít biến thể plural không cho phép bỏ placeholder ở locale khác |
| Catalog dịch và UI | i18next/Lingui/Weblate ở [mục 06 §7u](../06-ui-ux-design/README.md#i18n-lifecycle-2026-11-02) | Kiểm key thiếu/thừa, placeholder, glossary; pseudo-localization, font dấu Việt và overflow; người có chuyên môn duyệt thuật ngữ |
| Giọng nói | WER/CER + task outcome ở [mục 14 §5e](../14-voice-multimodal/README.md#5e-voice-reliability) | Cùng câu chuẩn/phương ngữ, số tiền, tên riêng, địa chỉ; báo từng nhóm giọng/điều kiện ồn, không chỉ điểm gộp |

UAX #15 được đọc ở bản revision 58 (12/8/2026); CLDR và runtime được ghim phiên bản khi dự án đích chạy. Cổng NFC không sửa được câu sai nghĩa; cổng linter tiếng Việt (§5b) không thay người chấm nội dung chuyên ngành.

### 5c.3 Thang đánh giá cho sản phẩm tiếng Việt

1. Chọn use case và hậu quả sai: gia sư, tìm tài liệu, OCR biểu mẫu hay điều khiển công cụ; gán owner/rubric riêng, giữ tập test ngoài dữ liệu tune.
2. Báo baseline công khai và tập giữ riêng theo domain; chia kết quả theo vùng/ngôn ngữ trộn, độ dài, dấu và trường quan trọng; dùng confidence interval hoặc số lượng mẫu thay vì chỉ một tỷ lệ.
3. Lưu model revision, prompt, retrieval corpus/chunking, normalizer, rubric và người chấm. Nhận định pháp lý ở §4b/§7 của mục 23 vẫn là dữ liệu từ docs nội bộ **(chưa xác minh)** cho đến khi đối chiếu văn bản gốc.
4. Dùng replay để CI phát hiện thay đổi giao thức và ca đã biết; lấy mẫu chạy live định kỳ để phát hiện provider/model drift. Replay không chứng minh chất lượng trả lời của model hiện tại.
5. Chỉ phát hành khi task outcome, an toàn và bản địa hóa đều qua cổng; liên kết kết quả với commit sản phẩm để không tái dùng báo cáo cũ sau khi đổi model/prompt.

**Nguồn §5c:** GitHub metadata/clone ViRE ngày 2/11/2026 (LICENSE, README, mã eval) và permalink trên; paper EACL 2026, VMLU ACL 2025, VialectBench (trang công bố; harness đầy đủ chưa xác minh), Unicode UAX #15 và UTS #35. Không tải dữ liệu người dùng và không chạy benchmark.

## 5d. Hồ sơ jangtrinh/design-os-vietnamese: 16 skill viết tiếng Việt theo ngành, linter tất định và kho tri thức có neo SHA-256 (link người dùng gửi, đọc mã 3/11/2026)

> §5b chỉ có một dòng bảng. Đây là hồ sơ đầy đủ, đọc lại tại `63dc65459628c72bf44691ded75c195d69f9e1d7` (1/11/2026). Upstream **không có commit mới** kể từ lần đọc 2/11. Clone `--filter=blob:none`, 63 commit từ 26/10/2026. **Không chạy mã** (`validate_copy.py`, `verify_ukmc.py`, test).

### 5d.1 Hồ sơ nhanh

| Thuộc tính | Giá trị (3/11/2026) |
|---|---|
| Repo | https://github.com/jangtrinh/design-os-vietnamese · **10★, 0 fork**, 0 issue mở (GitHub search API) |
| Tác giả | Jang Trịnh (`jangtrinh`), một người: 62/63 commit. Cũng là upstream của `design-os-3d-blender` (mục 23 §6.1). 36 dòng trailer Co-Authored-By |
| License | **PolyForm Shield 1.0.0** (GitHub hiển thị `NOASSERTION`): source-available, **cấm dùng trong sản phẩm cạnh tranh** với tác giả. Không phải license OSI, nên catalog ghi `open_source: false` |
| Nội dung | **16 skill** cho Claude Code, Codex, Gemini CLI, Antigravity: landing, e-commerce, tài chính, bảo hiểm, y tế, giáo dục, pháp lý–hợp đồng, nhân sự, chính phủ–dịch vụ công, bất động sản–xây dựng, du lịch, truyền thông–PR, an ninh mạng, tech writing, business comms, design system UX. Có `shared/references/` dùng chung (register-matrix 31 đối tượng, banned-phrases, compliance, locale-formatting) và mỗi skill có một bản copy |
| Cổng máy | `shared/scripts/validate_copy.py` (1.745 dòng, chỉ dùng thư viện chuẩn) với 23 mã rule kiểu `LAW001`, `PROD004`, `SPAM001`, `PLAIN001–007`… Thêm `plain_tone.py`, `check_i18n_parity.py`, `check_font_coverage.py` và `writing_context.py`. CI chạy `self_check.py`, `verify_ukmc.py`, `unittest` và pre-commit |
| Kho tri thức | 18 module "UKMC.v1" trong `knowledge/`. Mỗi đoạn có neo `<!-- ease:source uri=… sha256=… -->` trỏ tới nguồn đã đóng băng trong `knowledge/_evidence/vn-design-os-261026/sources/` (văn bản tải từ vbpl.vn, hethongphapluat.com, hoatieu.vn) |

### 5d.2 Điểm đáng học

- **Kiểm hiệu lực văn bản bằng dữ liệu máy đọc.** Báo cáo `plans/reports/knowledge-261028-2016-legal-validity-and-rule-variant-tables.md` (28–29/10) lấy trạng thái từ trường schema.org `legislationLegalForce` trên trang vbpl.vn (InForce, NotInForce, PartiallyInForce) và đóng băng thành dòng 1 của mỗi file nguồn. Đợt này đã **gỡ nhận định cũ coi NĐ 13/2023 là văn bản đang hiệu lực** (`state.json`, `retired_claim_ids`) và chuyển sang Luật 91/2025 + NĐ 356/2025, kèm NĐ 330/2026 về xử phạt. Đây là cách làm chặt hơn hẳn cách "tóm tắt từ blog luật".
- **Đếm nguồn độc lập theo nhà xuất bản, không theo file.** Báo cáo tự ghi: hai file của cùng một nơi chỉ là một nguồn. Kết quả: 3 nhà xuất bản bên ngoài, 0 trước đợt này.
- **Reviewer độc lập khác model** (`review.json`: `passed: true`, 29/10/2026). Rule có "negation guard": "không phải số 1" không bị bắt là quảng cáo bậc nhất. Muốn giữ claim bậc nhất thì phải ghi chú `<!-- proof: … -->`.

### 5d.3 Lệch giữa README, cổng và nội dung (tự kiểm)

- ⚠️ **Module TMĐT vẫn theo khung cũ.** `shared/references/compliance.md` §4 (footer bắt buộc, mã `LND004`) và `knowledge/ecommerce-retail-and-consumer-law.md` dẫn **NĐ 52/2013 + NĐ 85/2021**, không nhắc **Luật TMĐT 122/2025** (hiệu lực 01/07/2026) và NĐ 248/2026. Grep `122/2025|248/2026` trong repo không có kết quả. Đợt kiểm hiệu lực 28/10 không có TMĐT trong bảng, và nguồn của module này là corpus do dự án tự viết (`06-realestate-ecommerce-…-corpus.md`). Theo vn-law-check (§4e), website đăng ký theo khung cũ còn hoạt động được tới 30/06/2027. Nội dung footer có đổi hay không **(chưa xác minh)**.
- ⚠️ **README chỉ nêu cổng dễ hơn.** README ghi 18 module "STOP_SUFFICIENT"; `verify_ukmc.py` đúng là trả kết quả đó. Nhưng cổng chặt hơn của chính dự án (`kb gate`) vẫn là **DEEPEN** (§14 của báo cáo), vì mới bão hòa 1/3 vòng và còn câu hỏi mở: điều khoản nào của Luật KDBĐS 29/2023 đã hết hiệu lực, nghị định nào thay NĐ 15/2018, từ điển. `state.json`: `status: RUNNING`, vòng 13.
- ⚠️ README ghi "489 golden evaluation pairs" nhưng `evals/*/pairs.jsonl` (17 file) có **575 dòng**, đúng như §5b đã ghi. Chưa sửa.
- `register-matrix.md` và `compliance.md` được copy vào từng skill. Sửa ở `shared/` mà không đồng bộ thì các bản copy lệch nhau, và repo không có cổng chặn lệch kiểu `sync.sh --check` của vn-law-check **(chưa thấy, chưa kiểm hết `self_check.py`)**.

### 5d.4 So với cùng loại

| Repo | ★ (3/11) | License | Khác |
|---|---|---|---|
| **jangtrinh/design-os-vietnamese** | 10 | PolyForm Shield | Viết tiếng Việt theo ngành, linter tất định, tri thức có neo SHA-256 + reviewer độc lập |
| `mhfed/vn-law-check` (§4e) | 126 | MIT (+ghi chú) | Audit pháp lý website/app, không viết copy. Đã theo Luật TMĐT 122/2025 |
| antislop (mục 06 §7i) | 8k | MIT | Lọc "AI slop" cho UI và văn bản tiếng Anh, không có luật VN |
| X-Templates `framework/16-compliance-privacy` | – | – | Khung yêu cầu, không phải linter |

### 5d.5 Dùng thế nào

- Lấy **ý tưởng** linter (NFC, kiểu dấu, câu dịch máy, claim bậc nhất có proof, giờ gửi tin quảng cáo) và cách neo nguồn bằng hash. Nếu sản phẩm của bạn có thể cạnh tranh với tác giả thì đừng nhúng mã (PolyForm Shield).
- Với nội dung TMĐT, đối chiếu thêm Luật 122/2025 và NĐ 248/2026 trước khi tin rule `LND004`. Với dữ liệu cá nhân thì module đã cập nhật theo luật mới.
- Đọc `plans/reports/…legal-validity…md` §14 để biết những phần nào còn mở trước khi dùng các module tương ứng.

**Nguồn §5d:** link người dùng gửi 3/11/2026 · clone https://github.com/jangtrinh/design-os-vietnamese HEAD `63dc65459628c72bf44691ded75c195d69f9e1d7` (README.md, LICENSE, `shared/references/{compliance,register-matrix,banned-phrases}.md`, `shared/scripts/*.py`, `knowledge/ecommerce-retail-and-consumer-law.md`, `knowledge/_evidence/vn-design-os-261026/{state,review}.json`, `plans/reports/knowledge-261028-2016-legal-validity-and-rule-variant-tables.md`, `.github/workflows/*`, `evals/*/pairs.jsonl`; grep `122/2025|248/2026|52/2013|85/2021`) · GitHub search API `repo:jangtrinh/design-os-vietnamese` 3/11/2026.

<a id="factory-vietnam-product-2026-11-04"></a>

## 5e. Nâng trần 4/11/2026: tiếng Việt phải đi qua hợp đồng sản phẩm và dữ liệu nghiệp vụ

**Trần và khoảng trống.** Mục này có mô hình/NLP, dữ liệu địa giới, benchmark và skill pháp lý; mục 14 có giọng nói, mục 26 có OCR. Xưởng còn cần kiểm **người dùng Việt hoàn thành tác vụ thật**: đăng ký, tìm kiếm, địa chỉ, ngày/tiền, tải tài liệu và hỗ trợ. Điểm benchmark ngôn ngữ cao không chứng minh biểu mẫu, hóa đơn hay luồng phục hồi tài khoản đúng.

### 5e.1 libphonenumber: chuẩn hóa và kiểm số điện thoại, tách khỏi xác minh chủ thể

| Thuộc tính | Kết quả đọc 4/11/2026 |
|---|---|
| Repo / tác giả | `google/libphonenumber`; thư viện gốc Java/C++/JavaScript của Google và cộng đồng; không phải dự án chỉ cho Việt Nam |
| License · phiên bản | Apache-2.0; HEAD `c9b437b1251b59a71efbd054999ae26f624b0079`; không thu thập sao; wrapper ngôn ngữ khác có vòng phát hành/license riêng |
| Mã đã đọc | `PhoneNumberUtil.isValidNumber` tìm region rồi gọi `isValidNumberForRegion`; nhánh region kiểm country calling code, metadata và type pattern |
| Giới hạn quan trọng | “Valid” là dải/mẫu số phù hợp metadata, **không biết số đang được cấp hay ai sở hữu**. FAQ yêu cầu bước xác minh riêng nếu cần chứng minh reachability; short number nằm ở `ShortNumberInfo` |
| CI | `java-unit-test.yml` chạy Maven tests và Ant JUnit; không đồng nghĩa mọi wrapper JS/Python có cùng metadata hôm nay; chưa chạy thư viện trong đợt này |
| Tích hợp | Parse với region phù hợp khi thiếu mã quốc gia; lưu dạng chuẩn hóa để đối chiếu, hiển thị dạng phù hợp người dùng; không tự đổi quốc gia chỉ theo vị trí IP |

[Implementation và callsite]( https://github.com/google/libphonenumber/blob/c9b437b1251b59a71efbd054999ae26f624b0079/java/libphonenumber/src/com/google/i18n/phonenumbers/PhoneNumberUtil.java ) · [FAQ possible/valid/reachable]( https://github.com/google/libphonenumber/blob/c9b437b1251b59a71efbd054999ae26f624b0079/FAQ.md ) · [các giả định hay sai]( https://github.com/google/libphonenumber/blob/c9b437b1251b59a71efbd054999ae26f624b0079/FALSEHOODS.md ) · [license]( https://github.com/google/libphonenumber/blob/c9b437b1251b59a71efbd054999ae26f624b0079/LICENSE ) · [CI]( https://github.com/google/libphonenumber/blob/c9b437b1251b59a71efbd054999ae26f624b0079/.github/workflows/java-unit-test.yml ).

### 5e.2 So lựa chọn theo tác vụ của sản phẩm Việt Nam

| Tác vụ | Lựa chọn / baseline | Cổng nghiệm thu ở dự án dùng |
|---|---|---|
| Số điện thoại | libphonenumber; regex hẹp nếu chỉ kiểm cú pháp; input mask để hỗ trợ nhập; OTP qua provider khi cần xác minh | Phân biệt parse, valid pattern và verified ownership. Ca có `+84`, số nội địa, khoảng trắng, số nước ngoài, máy bàn, short number và metadata đổi |
| Tên/địa chỉ | Dữ liệu địa giới đã có §4d + lưu version nguồn; form văn bản linh hoạt khi không có mã phù hợp | Không suy tên người từ hai trường first/last bắt buộc; giữ địa chỉ lịch sử theo thời điểm giao dịch, có ánh xạ địa giới mới/cũ, không ghi đè dữ liệu cũ chỉ vì danh mục mới |
| Dịch giao diện | Lingui/Weblate (mục 13) hoặc tập message nhỏ được review; NLP/model ở §1–§3 cho tác vụ riêng | Key thiếu, placeholder đổi kiểu, plural/date/currency, Unicode và layout dài; screenshot/luồng người dùng với nội dung tiếng Việt thật |
| Tìm kiếm/RAG | Baseline có/không dấu; PhoBERT/embedding/ViRE đã có §3, §5b–§5c | Corpus truy vấn miền ứng dụng, alias/viết tắt, tên riêng và không dấu; đo theo nhóm truy vấn, không lấy một điểm retrieval làm điểm đúng câu trả lời |
| Pháp lý và dữ liệu cá nhân | `vn-law-check`, DESIGN:OS Vietnamese (§4e, §5d) để triage có bằng chứng; người có trách nhiệm đối chiếu văn bản gốc | Ghi văn bản/hiệu lực/phạm vi và điều chưa xác minh; checklist của skill không phải ý kiến pháp lý hay chứng nhận tuân thủ |

### 5e.3 Pipeline nghiệm thu cho một sản phẩm phục vụ người Việt

1. Chọn vài luồng tạo giá trị cụ thể, persona và thiết bị; mỗi luồng giữ input mẫu đã ẩn danh, kết quả mong đợi và người chịu trách nhiệm nội dung.
2. Đóng băng version của message catalog, thư viện locale/phone và dữ liệu địa giới. Không trộn ngày snapshot với ngày pháp lý có hiệu lực; nguồn dữ liệu hành chính và quyền phân phối phải được xem riêng.
3. Test tất định các ranh giới: Unicode tổ hợp/tách dấu, dấu nháy/tên dài, số/tiền/ngày, locale/timezone, biểu mẫu và thông báo lỗi. Chuẩn hóa để tìm kiếm không được làm mất bản gốc cần hiển thị/chứng từ.
4. Chạy kiểm frontend/backend cùng contract; giữ ví dụ không hợp lệ và thông báo có thể sửa được. Mask, parser và server phải không bất đồng đến mức người dùng được gửi rồi bị từ chối không rõ lý do.
5. Với LLM/ASR/OCR, phân nhóm miền ứng dụng và vùng giọng/loại tài liệu như §5b–§5c và mục 14/26; giữ ca có chi phí lỗi cao, tỷ lệ từ chối và đường chuyển người thật.
6. Nghiệm thu accessibility/E2E (mục 30), đo completion/drop-off có sự đồng ý phù hợp (mục 28), review lại khi danh mục địa giới, cách đánh số hoặc văn bản nguồn đổi. Ngưỡng chất lượng phải do sản phẩm đặt; đợt này không có số đo người dùng mới.

**Đã nâng sâu:** từ danh sách công cụ/cộng đồng tiếng Việt sang hợp đồng đầu vào, phiên bản dữ liệu và luồng nghiệm thu sản phẩm. libphonenumber không tự xử lý tên/địa chỉ hay xác minh pháp lý; các nhánh đó có baseline riêng.

**Nguồn §5e:** implementation/LICENSE/CI/FAQ/`FALSEHOODS.md` upstream đã ghim; các hồ sơ địa giới, benchmark, pháp lý hiện có trong mục này và localization mục 13. Chưa gọi OTP, không dùng dữ liệu khách hàng thật, không chạy upstream.

<a id="ch-vieneu-tts-rust"></a>

## 5f. Hồ sơ vuisme/VieNeu-TTS-Rust: bản chuyển VieNeu-TTS v3 Turbo sang Rust + ONNX Runtime, kèm CLI và HTTP API kiểu OpenAI (ảnh người dùng gửi, đọc mã 18/12/2026)

> Đọc mã tại `617999fdecdeca3f331b3c804c74e8a6ba2a7558` (Cargo `0.1.2`, commit 19/12/2026 02:52 giờ Việt Nam, tức 18/12 theo UTC). Clone nông rồi `git fetch --depth=1000`: 8 commit trong khoảng 6 giờ, một tác giả, repo tạo ngày 18/12/2026. Số sao lấy từ GitHub search API ngày 18/12/2026; license và revision model đọc từ HuggingFace API cùng ngày. Ngày 19/12/2026 đã **build, chạy test và chạy tổng hợp thật trên CPU** (mục *Tự đo* bên dưới); **không có GPU** nên các số GPU, độ giống giọng (`SECS`) và 4 tệp WAV mẫu chưa kiểm, vẫn là tuyên bố của tác giả **(chưa xác minh)**. Ảnh người dùng gửi là infographic của repo (ghi `v0.1.0`), nội dung trùng `docs/images/benchmark-4k.png` mà README nhúng.

**Đọc lại 25/12/2026** (chỉ đọc mã, chưa build lại, chưa chạy): 59 commit mới, từ 0.1.2 lên 0.2.8. Theo tiêu đề commit, bản mới thêm backend Candle (backend `auto` ưu tiên Candle), model GGUF Q8 và `nano`, gộp batch trên GPU, điều khiển cảm xúc (ghi là thử nghiệm) và `--speed`; cây nay có 220 tệp. Kiểm lại các rủi ro đã ghi:

- **Vẫn còn:** server trả `Access-Control-Allow-Origin: *`; API key là tuỳ chọn; gói ONNX Runtime tải về không kiểm checksum; tệp model đã có trên đĩa chỉ được tính SHA-256 để ghi manifest, không đối chiếu; `HF_TOKEN` được gửi kèm khi tải từ `HF_ENDPOINT` do người dùng đặt; không thấy cổng đồng ý hay watermark khi clone giọng.
- **Đã đổi:** model tiền xử lý (HTDemucs) nay được đối chiếu SHA-256 với `onnx-manifest.json` trước khi nạp.
- **Cần để ý với Docker:** ảnh chạy `--host 0.0.0.0`, `docker-compose.yml` mở cổng 8080 trên mọi giao diện mạng và `VIENEU_API_KEY` mặc định rỗng. Đặt khoá, hoặc đổi thành `127.0.0.1:8080:8080`, trước khi chạy.

Số đo và kết quả test trong mục này thuộc bản 0.1.2. Nguồn lần đọc lại: [crates/vieneu-tts/src/engine.rs](https://github.com/vuisme/VieNeu-TTS-Rust/blob/ce1050160097a3ce7b9dddb4010910bd7901f3fb/crates/vieneu-tts/src/engine.rs) · [crates/vieneu-cli/src/server.rs](https://github.com/vuisme/VieNeu-TTS-Rust/blob/ce1050160097a3ce7b9dddb4010910bd7901f3fb/crates/vieneu-cli/src/server.rs) · [Dockerfile](https://github.com/vuisme/VieNeu-TTS-Rust/blob/ce1050160097a3ce7b9dddb4010910bd7901f3fb/Dockerfile) · [docker-compose.yml](https://github.com/vuisme/VieNeu-TTS-Rust/blob/ce1050160097a3ce7b9dddb4010910bd7901f3fb/docker-compose.yml).

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/vuisme/VieNeu-TTS-Rust |
| Mô tả 1 dòng | Workspace Rust gồm thư viện `vieneu-tts`, CLI `vieneu` và server HTTP `vieneu serve` chạy đồ thị ONNX của VieNeu-TTS v3 Turbo (48 kHz, 25 giọng dựng sẵn, clone giọng zero-shot) trên ONNX Runtime CPU hoặc CUDA; tự tải model từ HuggingFace, không cần Python |
| Loại | speech / TTS runtime (thư viện + CLI + HTTP API) |
| License | Apache-2.0 cho mã (`LICENSE` đủ văn bản, không có `NOTICE`; ba `Cargo.toml` không khai trường `license`). Model tải lúc chạy theo thẻ HuggingFace: `pnnbao-ump/VieNeu-TTS-v3-Turbo` Apache-2.0, `OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX` Apache-2.0, `blaze-voice-ai/vienue-v3-turbo-enhanced` Apache-2.0 nhưng `gated: auto` (phải bấm chấp nhận và dùng token). ONNX Runtime và FFmpeg là thành phần ngoài, theo license riêng |
| Phiên bản đã đọc | `ce1050160097a3ce7b9dddb4010910bd7901f3fb` (25/12/2026, Cargo `0.2.8`). Lần đầu đọc, build và đo ở `617999fdecdeca3f331b3c804c74e8a6ba2a7558` (19/12/2026, Cargo `0.1.2`); model ghim trong mã ghi ở lần đó chưa đọc lại |
| Kiểm chứng | 2026-12-19; checks-run (CPU, 4 vCPU, không GPU): `cargo build --release` (1 phút 57 giây, 1 cảnh báo), `cargo test --workspace` (14 test qua, 0,19 giây), `vieneu info/speak/stream`, so với Python `vieneu 3.8.3` trên cùng máy. Đọc mã 2026-12-18: README, LICENSE, 4 `Cargo.toml`, `ci.yml`, `release.yml`, `.gitignore`, `crates/vieneu-cli/src/main.rs` và `server.rs` (phần phân tích tham số, middleware, route, tải tệp lên, FFmpeg, test), `crates/vieneu-tts/src/engine.rs` (trình tải, hằng revision, luồng clone giọng, test), `ort_runtime.rs`, `demucs.rs`, `lib.rs`, đầu `crates/sea-g2p/src/lib.rs`; đếm trường trong `assets/voices_v3_turbo.json`. Chưa đọc hết vòng suy luận trong `engine.rs` (5.809 dòng) và crate `sea-g2p`. Chưa xem kết quả chạy CI. Chưa chạy: GPU/CUDA, bản enhanced (gated), clone giọng, `serve`, FFmpeg |
| ★ (ngày) | 200★ (GitHub search API, 25/12/2026); ngày 18/12 là 30★, 19 fork |
| Tác giả | Tài khoản `vuisme`, commit ký tên `RustLogin`. Không phải tác giả VieNeu-TTS (`pnnbao97`); đây là bản chuyển độc lập dùng model và bộ chuẩn hoá văn bản của thượng nguồn |

**Cấu trúc thật (đối chiếu với README)**

- **Ba crate, 63 tệp.** `crates/vieneu-tts` (engine 5.809 dòng trong một tệp, `ort_runtime.rs` 812 dòng, `demucs.rs` 288 dòng), `crates/vieneu-cli` (`main.rs` 1.178 dòng, `server.rs` 2.016 dòng, axum 0.8 + tokio) và `crates/sea-g2p` là bản chép mã Rust của `pnnbao97/sea-g2p` (Apache-2.0, Cargo ghi `0.10.0`, tính năng PyO3 tắt mặc định).
- **Suy luận nằm trong ONNX Runtime, không nằm trong Rust.** Crate `ort` ghim `=2.0.0-rc.15` (bản release candidate) với `load-dynamic`: binary nạp thư viện `onnxruntime` (C++) lúc chạy từ `runtime/` hoặc `ORT_DYLIB_PATH`. Rust làm phần tiền xử lý, G2P, lấy mẫu, streaming, WAV và HTTP. Vì vậy "không Python, không PyTorch" đúng với mã đã đọc; "100% thuần Rust" thì không đúng theo nghĩa đen.
- **Trình tải model.** `vieneu download` lấy ba repo HuggingFace theo **revision SHA đầy đủ ghim trong mã**, `sea_g2p.bin` từ release `v0.11.0` của `pnnbao97/sea-g2p` và gói ONNX Runtime `1.31.1` từ GitHub Releases của Microsoft (macOS dùng `1.19.2` hoặc `1.23.2` tùy phiên bản hệ điều hành). Ghi `models/manifest.json` gồm kích thước và SHA-256 từng tệp.
- **Server.** Mặc định nghe `127.0.0.1:8080`. 10 cặp method + route đúng như bảng README (`/health`, `/v1/models`, `/v1/models/unload`, `/v1/voices`, `/v1/voices/clone`, `/v1/voices/{id}` GET và DELETE, `/v1/audio/speech`, `/v1/audio/clone`, `/v1/g2p`). Bearer API key là tùy chọn (`--api-key` hoặc `VIENEU_API_KEY`), `/health` được miễn. Giới hạn body 25 MB. Một luồng engine duy nhất nhận lệnh qua hàng đợi 32 phần tử, nên các yêu cầu tổng hợp chạy lần lượt trên một bản model.
- **Tự giải phóng model sau 20 giây rảnh** (`--idle-timeout`, `0` để giữ nóng) có trong mã, kèm 2 test server dùng engine giả và 1 test phân tích tham số.
- **Clone giọng.** Giải mã WAV bằng Rust (định dạng khác gọi FFmpeg ngoài), cắt lặng hai đầu và giới hạn 8 giây, khử nhiễu có cổng ba mức theo cosine giữa embedding trước và sau khử nhiễu (từ 0,94: dùng; từ 0,86: trộn; thấp hơn: bỏ qua), trích `speaker_emb` 192 chiều và mã codec, lưu hồ sơ vào `voices/<id>.json`. `id` chỉ nhận `[A-Za-z0-9_-]` dài 1–64 ký tự (có test chặn `../`); phần mở rộng tệp tải lên được lọc còn chữ và số trước khi ghi vào thư mục tạm.
- **Test và CI.** 14 hàm test (9 ở engine, 4 ở server, 1 ở CLI). `ci.yml` chạy `cargo check`, `cargo test`, `cargo build --release` trên 4 hệ (Ubuntu, Windows, macOS ARM, macOS Intel). `release.yml` đóng 4 gói kèm ONNX Runtime CPU và sinh `SHA256SUMS.txt`.

**Tự đo (19/12/2026, VM 4 vCPU, 15 GB RAM, không GPU, một người đo, mỗi chế độ 4–6 lần)**

Cùng câu mẫu của README, giọng `hai_dang`, model `pnnbao-ump/VieNeu-TTS-v3-Turbo` ONNX FP32 chạy CPU. Bản Rust: `0.1.2` build từ mã, ONNX Runtime 1.31.1. Bản Python: `vieneu 3.8.3` cài mặc định (không torch), `backend="onnx"`, `apply_watermark=False`, ONNX Runtime 1.32.0, `tokenizers<1`. VM dùng chung nên dao động lớn giữa các lần chạy.

| Chỉ số | Rust (`vieneu`) | Python `vieneu 3.8.3` | README ghi (Core Gen 13, 6 luồng) |
|---|---|---|---|
| Nạp model | 2,45–2,86 giây | 3,1 giây | 2,35 giây (Rust), 4,66 giây (Python) |
| Âm thanh đầu, streaming | 463, 543, 581, 611 ms | 471–667 ms (8 lần) | 180 ms (Rust), 387 ms (Python), nhanh gấp 2,15× |
| RTF streaming | 0,81–1,01 | 0,78–1,07 | 0,346 và 0,687 |
| RTF batch | 0,77 và 0,87 | 0,67–0,93 | 0,336 và 0,599 |
| RAM đỉnh một lần chạy | 1.377 MB | 1.670 MB | 1,46 GB và 1,6–1,9 GB |
| Cài đặt | binary 11,3 MB + ONNX Runtime 28 MB | venv 770 MB (kéo cả `gradio`, `librosa`) | 11 MB + 20 MB và 350–500 MB |

- **Không tái hiện được lợi thế 2,15× về độ trễ trên CPU**: hai bản ngang nhau trong sai số đo. Chỉ có ba khác biệt khá ổn định: nạp model nhanh hơn khoảng 10–20%, RAM thấp hơn khoảng 18%, dung lượng cài nhỏ hơn hẳn. Cả hai bản đều không đạt thời gian thực ổn định (RTF khoảng 0,8–1,0) trên máy 4 nhân này. Kết quả chỉ đúng với máy này; phần GPU không đo được.
- **Đầu ra khớp về thời lượng nhưng không giống từng byte**: cùng `seed 42` cho 6,24 giây và 599.084 byte như mẫu số 1 của repo, nhưng SHA-256 khác cả bốn tệp mẫu (khác đường chạy CUDA/CPU hoặc thứ tự dấu phẩy động). Chưa nghe, chưa chấm chất lượng.
- **Xác nhận bằng chạy thật**: `vieneu info` báo `Preclean (BGM): AudioSet=false, Demucs=false` sau khi có đủ tệp theo đúng danh sách của lệnh `download`, nên bước tách nhạc nền không hoạt động ở cài đặt chuẩn.
- **Phát hiện mới khi chạy**: (1) `vieneu download` lỗi ngay lần đầu (`error sending request`) khi có proxy chặn TLS, vì `reqwest` dùng `rustls-tls` với gốc tin cậy đóng gói sẵn, không đọc `SSL_CERT_FILE`; phải tải tay bằng curl rồi chỉ `--home`. (2) Không đặt `--home` thì binary lấy thư mục repo làm gốc và báo thiếu model. (3) `pip install vieneu==3.8.3` kéo `tokenizers 1.0.0` và gãy ở `Tokenizer.encode` (`AttributeError`); phải ghim `tokenizers<1`, tức baseline Python cũng không "chạy ngay" với phụ thuộc mới nhất. (4) `cargo test` chỉ có 14 test, 0,19 giây; hai test suy luận thật thoát sớm vì không có model, nên không test nào xác nhận chất lượng âm thanh.

**Vì sao đáng tham khảo**

- Đây là runtime TTS tiếng Việt mã mở đầu tiên trong kho đóng thành **một binary + thư viện ONNX Runtime**, không kéo theo môi trường Python. Phù hợp khi cần nhúng giọng đọc tiếng Việt vào app desktop, dịch vụ nội bộ hoặc pipeline video mà không muốn vận hành venv PyTorch.
- **Ghim model theo SHA revision** thay vì `main` là thói quen đúng cho mọi công cụ tự tải weights: cùng một bản binary luôn lấy cùng một bộ tệp từ HuggingFace.
- API bám hình dạng OpenAI `/v1/audio/speech` kèm bảng ánh xạ `alloy`/`echo`/`fable`/`onyx`/`nova`/`shimmer` sang giọng Việt, nên client đang gọi OpenAI TTS chỉ cần đổi `base_url`.
- Cổng khử nhiễu ba mức (dùng, trộn, bỏ qua) là mẫu đáng học: bước làm sạch không được phép làm đổi chất giọng mà không đo.
- Mẫu vận hành cho model cục bộ: tự nhả RAM/VRAM khi rảnh và nạp lại theo yêu cầu, có đường tắt thủ công `POST /v1/models/unload`.

**Hạn chế / rủi ro (tự kiểm 18/12/2026)**

- ⚠️ **Số liệu trong ảnh chưa tái hiện được.** Repo không có script đo, log thô hay cấu hình benchmark; chỉ có bảng README đo trên một máy (RTX 3060 12 GB, Windows 11), một câu khoảng 4,8 giây, một giọng. Ảnh chọn các cột có lợi: "nhanh gấp 3,9×" là độ trễ âm thanh đầu khi streaming trên GPU. Chính README ghi ở chế độ batch trên GPU thì Python PyTorch nhanh hơn (0,53 giây so với 1,40 giây của bản Rust), chi tiết này không có trong ảnh. Phần CPU đã tự đo lại (mục *Tự đo*): không thấy lợi thế 2,15×; phần GPU chưa đo được.
- ⚠️ **"Nhẹ hơn 500×" so 11 MB binary với 5,5 GB venv PyTorch CUDA** và không tính thư viện ONNX Runtime, CUDA/cuDNN hay model. So với cột Python ONNX CPU trong cùng bảng README (350–500 MB) thì tỉ lệ chỉ còn khoảng 30–45 lần.
- ⚠️ **Tách nhạc nền bằng HTDemucs không hoạt động sau cài đặt chuẩn (suy từ mã; `vieneu info` xác nhận thiếu model; chưa chạy clone).** Mã tìm model ở `models/preclean/` kèm `onnx-manifest.json`, nhưng ba danh sách tệp của `vieneu download` không có các model này, mã không chứa URL nào cho chúng và README không nói lấy ở đâu. Khi thiếu, hàm dò nhạc nền trả `None` và bước tách bị bỏ qua không báo lỗi. Ảnh và README lại mô tả đây là bước tự động.
- ⚠️ **SHA-256 chỉ được ghi lại, không được đối chiếu.** Trình tải băm từng tệp rồi ghi vào `manifest.json` cùng trường `verifiedAt`, nhưng không so với giá trị mong đợi nào. Gói ONNX Runtime tải về cũng không kiểm checksum (kết quả băm bị bỏ). Tệp `SHA256SUMS` của bản enhanced được tải nhưng không có mã nào đọc. Nguồn dự phòng của `sea_g2p.bin` và `voices_v3_turbo.json` trỏ nhánh `main`, không ghim.
- ⚠️ **`HF_TOKEN` được gửi tới bất kỳ `HF_ENDPOINT` nào** và cho mọi tệp, kể cả repo công khai. README gợi ý mirror `hf-mirror.com`; dùng mirror cùng token nghĩa là trao token cho bên vận hành mirror, và việc ghim revision không còn bảo đảm nội dung.
- ⚠️ **CORS `*` trên mọi phản hồi, mặc định không có API key.** Khi server chạy ở cấu hình mặc định, một trang web bất kỳ đang mở trong trình duyệt cùng máy có thể gọi API cục bộ: tổng hợp giọng, đăng ký hoặc xoá hồ sơ giọng clone **(suy từ mã, chưa chạy)**. Ví dụ Linux trong README chạy `--host 0.0.0.0` kèm chú thích "sẵn sàng cho server / production" mà không đặt `--api-key`. API key so bằng `!=` thông thường, không có TLS.
- ⚠️ **Clone giọng không có cổng đồng ý và không gắn watermark** (gói Python thượng nguồn có tham số `apply_watermark=True` mặc định, qua extra `watermark`; bản Rust không có tương đương, chưa kiểm kỹ gói Python). Chỉ cần một tệp 3,5–5 giây qua CLI hoặc HTTP. CIT Voice Studio (mục 19) cùng model có bước xác nhận ghi âm trực tiếp. 25 giọng dựng sẵn mang tên người (chép từ JSON của thượng nguồn); repo không nêu quyền với giọng mẫu.
- **CI không chạy suy luận.** (Chạy `cargo test` cục bộ: 14 qua.) Hai test nặng nhất (đối chiếu G2P/tokenizer và tổng hợp + clone đầu-cuối) thoát sớm khi không có model cục bộ, mà CI không tải model. Crate `sea-g2p` được chép sang không kèm thư mục `tests/` mà chính tài liệu của nó nhắc tới, nên phần chuẩn hoá văn bản không có test nào trong repo này. Mã chép là `0.10.0` trong khi từ điển tải về thuộc release `v0.11.0` **(chưa kiểm tác động)**.
- **README lệch với dữ liệu của chính nó.** README và ảnh ghi "14 Bắc · 2 Trung · 9 Nam"; `voices_v3_turbo.json` và bảng 25 giọng trong README đều cho 15 Bắc, 2 Trung, 8 Nam (14 nam, 11 nữ thì khớp). Ảnh ghi `v0.1.0`, mã đã là `0.1.2`.
- **Rất mới và một người làm.** Repo một ngày tuổi, 8 commit, 3 bản phát hành trong vài giờ, engine dồn trong một tệp 5.809 dòng, phụ thuộc lõi là bản release candidate. Binary phát hành không ký số (README hướng dẫn gỡ cờ quarantine của macOS); action trong workflow ghim theo tag, không theo SHA.
- Bảng so sánh trong README ghi phía Python "cần dựng thêm FastAPI/Uvicorn" để có HTTP API, trong khi hồ sơ thượng nguồn của kho (đọc 23/11/2026) ghi README của VieNeu-TTS đã có API tương thích OpenAI và Docker **(chưa đối chiếu lại thượng nguồn trong đợt này)**.
- Thượng nguồn đã chuyển bản mạnh nhất (v4) sang API đóng; bản này chỉ bám v3 Turbo.

**So với lựa chọn cùng loại (GitHub search API 18/12/2026)**

| Repo | ★ · license | Chạy bằng | Khác biệt |
|---|---|---|---|
| **vuisme/VieNeu-TTS-Rust** | 30 · Apache-2.0 | Binary Rust + ONNX Runtime (CPU/CUDA) | Một binary, HTTP API kiểu OpenAI, clone giọng. Một ngày tuổi, số đo tự công bố |
| [`pnnbao97/VieNeu-TTS`](#ch-vieneu-tts) | 3.881 · Apache-2.0 | Python (PyTorch, GGUF, ONNX) | Thượng nguồn và là nơi phát hành model; hồ sơ 23/11/2026 ghi có API tương thích OpenAI và Docker. v4 đóng |
| [`zeroweight-ai/ZeroTTS`](#ch-zerotts) | 369 · MIT (mã và weights) | Python + `onnxruntime` CPU | Model khác (202M tham số), không cần PyTorch nhưng vẫn cần Python |
| `Cuongyd196/cit-voice-studio` (mục 19 §1f) | 350 · Apache-2.0 theo LICENSE, không có mã nguồn | App đóng gói chạy VieNeu v3 Turbo ONNX | Có giao diện và cổng đồng ý khi clone; không có mã nguồn để kiểm |
| `k2-fsa/sherpa-onnx` (mục 08) | 16.705 · Apache-2.0 | C++ + ONNX Runtime, binding nhiều ngôn ngữ | Runtime ASR/TTS đa model, trưởng thành hơn nhiều; hồ sơ trong kho **chưa đọc lại** để biết có model tiếng Việt tương đương hay không |

**Tích hợp**

- Dùng thử trên máy cá nhân: ghim tag hoặc commit, build từ mã (`cargo build --release --bin vieneu`, cần Rust 1.92+ theo README; build thử với Rust 1.97 mất khoảng 2 phút trên 4 vCPU) thay vì tải binary chưa ký. Truyền `--home <thư mục>` khi chạy binary ngoài thư mục phát hành. Nếu mạng có proxy chặn TLS, `vieneu download` sẽ lỗi (xem mục *Tự đo*): tải tay rồi chỉ `--home`. Sau `vieneu download`, tự đối chiếu SHA-256 trong `models/manifest.json` với giá trị trên trang HuggingFace nếu môi trường cần chuỗi cung ứng kiểm được.
- Chạy server: luôn đặt `--api-key`, giữ `127.0.0.1` và đặt sau reverse proxy có TLS nếu cần truy cập từ máy khác. Không mở `0.0.0.0` trần. Không đặt `HF_TOKEN` khi dùng `HF_ENDPOINT` trỏ mirror.
- Clone giọng: chỉ dùng giọng của chính mình hoặc đã có văn bản đồng ý; tự thêm bước xác nhận và nhãn "giọng tổng hợp" ở lớp ứng dụng vì công cụ không có.
- Nếu máy đích chỉ có CPU, kỳ vọng ngang bản Python ONNX về tốc độ nhưng nhẹ hơn về RAM và dung lượng cài. Trước khi dựa vào các con số trong ảnh, đo lại trên máy đích: độ trễ âm thanh đầu, RTF streaming và batch, RAM, và chấm MOS tự động (UTMOSv2, mục 14) trên một bộ câu cố định cho cả bản Rust lẫn bản Python.
- Cần hỗ trợ dài hạn hoặc model mới hơn thì theo thượng nguồn `pnnbao97/VieNeu-TTS`; bản Rust phụ thuộc việc thượng nguồn còn phát hành đồ thị ONNX.

**Liên quan:** [VieNeu-TTS](#ch-vieneu-tts) và [ZeroTTS](#ch-zerotts) (mục này), mục 19 §1f (CIT Voice Studio và ba repo video gọi provider `vieneu`), mục 14 (Kokoro TTS, Voicebox, UTMOSv2, AudioSeal để gắn watermark giọng clone), mục 31 (chuỗi cung ứng phần mềm), mục 08 (sherpa-onnx).

**Nguồn §5f:** clone `vuisme/VieNeu-TTS-Rust` HEAD `617999fdecdeca3f331b3c804c74e8a6ba2a7558` (18/12/2026), `git fetch --depth=1000` và `git ls-remote --tags` · GitHub search API 18/12/2026 (`repo:vuisme/VieNeu-TTS-Rust`, và 5 repo so sánh) · HuggingFace API 18/12/2026: https://huggingface.co/api/models/pnnbao-ump/VieNeu-TTS-v3-Turbo (và `/revision/61b85e3d937fbbacb387714180e8182823512523`) · https://huggingface.co/api/models/blaze-voice-ai/vienue-v3-turbo-enhanced · https://huggingface.co/api/models/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX · ảnh infographic người dùng gửi (trùng `docs/images/benchmark-4k.png`).

## 6. Nguồn

- https://www.emergentmind.com/topics/phogpt · https://arxiv.org/html/2509.26189v2 · https://arxiv.org/html/2608.25478 · https://ai.stanford.edu/blog/crossing-linguistic-horizon/ · https://aisean.org/resources/ · https://huggingface.co/Vi-VLM/Vistral-V-7B · https://github.com/vndee/awsome-vietnamese-nlp
- https://pypi.org/project/underthesea/ · https://github.com/undertheseanlp/underthesea · https://aclanthology.org/N18-5012/
- https://www.sotatek.com/newsroom/sotatek-contributes-to-vigen-vietnams-first-open-source-vietnamese-language-dataset-for-ai/ · https://technode.global/2026/06/18/vietnams-developers-are-moving-from-outsourcing-to-ai-building/ · https://morsoftware.com/news/codex-community-hackathon-hanoi-2026 · https://www.vietnam.vn/en/khoi-dong-cuoc-thi-vietnam-ai-open-hackathon-2026 · https://www.vietnam.vn/en/lam-chu-ai-va-phat-trien-phan-mem-nguon-mo-an-toan · https://www.openhackathons.org/s/siteevent/a0CUP00004VRMiz2AH/se000492
- Repo/model đã xác minh (12/10/2026): https://github.com/VinAIResearch/PhoBERT · https://huggingface.co/vinai/phobert-base · https://huggingface.co/vinai/phobert-base-v2 · https://github.com/VinAIResearch/PhoWhisper · https://huggingface.co/vinai/PhoWhisper-large · https://github.com/DAMO-NLP-SG/SeaLLMs · https://huggingface.co/SeaLLMs/SeaLLMs-v3-7B-Chat · https://github.com/pnnbao97/VieNeu-TTS · https://github.com/nguyenthienhy/F5-TTS-Vietnamese · https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice · https://github.com/thinhlpg/vixtts-demo · https://huggingface.co/capleaf/viXTTS · https://huggingface.co/bkai-foundation-models/vietnamese-bi-encoder · https://huggingface.co/AITeamVN/Vietnamese_Embedding · https://github.com/ZaloAI-Jaist/VMLU · https://github.com/VinAIResearch/BARTpho · https://github.com/vietai/ViT5 · https://github.com/trungtv/pyvi

<a id="chuan-hoa-2026-11-23"></a>

## Chuẩn hóa bằng chứng hồ sơ cũ — 23/11/2026

Các hồ sơ dưới đây có từ trước khi kho ghi mức kiểm. Ngày 2026-11-23 mỗi repo được clone nông tại commit ghi trong bảng, đọc LICENSE, README, manifest và CI (nếu có); không cài, build hay chạy mã upstream. Nhận định cũ ở phần trên giữ nguyên; chỗ nào khác với lần đọc này được ghi trong cột Nhận định. Số sao lấy qua GitHub search API cùng ngày.

<a id="ch-awsome-vietnamese-nlp"></a>

### awsome-vietnamese-nlp

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/vndee/awsome-vietnamese-nlp |
| License | không có file LICENSE |
| Phiên bản đã đọc | `73cbd9e6bc72af46f4a0d889fbf34169fb9a0299` (commit 2025-10-28) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2025-10-28; chỉ là danh sách link. |
| Nhận định | Danh sách link (awesome-list) tài nguyên NLP tiếng Việt (LLM, ASR, TTS, bộ dữ liệu); không chứa mã. Không có LICENSE nên không có quyền tái sử dụng rõ ràng cho nội dung danh sách; chất lượng từng link chưa kiểm. |
| Nguồn | [README](https://github.com/vndee/awsome-vietnamese-nlp/blob/73cbd9e6bc72af46f4a0d889fbf34169fb9a0299/README.md) |

<a id="ch-elasticsearch-vietnamese-analysis"></a>

### Elasticsearch Vietnamese Analysis

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/duydo/elasticsearch-analysis-vietnamese |
| License | Apache-2.0 |
| Phiên bản đã đọc | `4f24e15a7be7f31caf964ae511dbbc9f65d45424` (commit 2026-10-30) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README, LICENSE.txt, pom.xml, arcade-architecture-analysis.yml; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-10-30; theo kịp Elasticsearch 9.3.0. |
| Nhận định | Plugin Elasticsearch cung cấp vi_analyzer, vi_tokenizer, vi_stop dùng bộ tách từ C++ của Cốc Cốc (cần dict_path). Phải build/cài theo đúng phiên bản Elasticsearch; compose mẫu dùng mật khẩu mặc định changeme chỉ cho thử nghiệm. |
| Nguồn | [README](https://github.com/duydo/elasticsearch-analysis-vietnamese/blob/4f24e15a7be7f31caf964ae511dbbc9f65d45424/README.md) · [LICENSE.txt](https://github.com/duydo/elasticsearch-analysis-vietnamese/blob/4f24e15a7be7f31caf964ae511dbbc9f65d45424/LICENSE.txt) · [pom.xml](https://github.com/duydo/elasticsearch-analysis-vietnamese/blob/4f24e15a7be7f31caf964ae511dbbc9f65d45424/pom.xml) · [arcade-architecture-analysis.yml](https://github.com/duydo/elasticsearch-analysis-vietnamese/blob/4f24e15a7be7f31caf964ae511dbbc9f65d45424/.github/workflows/arcade-architecture-analysis.yml) |

<a id="ch-f5-tts-vietnamese"></a>

### F5-TTS-Vietnamese

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/nguyenthienhy/F5-TTS-Vietnamese |
| License | MIT (mã nguồn); model trên Hugging Face theo CC-BY-NC-SA-4.0, chỉ cho nghiên cứu phi thương mại |
| Phiên bản đã đọc | `e74db9d5a5e521bb930490e7cd7912438bf7ae84` (commit 2025-04-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README, LICENSE, pyproject.toml; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2025-04-23; mức hoạt động thấp. |
| Nhận định | Quy trình tinh chỉnh F5-TTS cho tiếng Việt (script chuẩn bị metadata, mở rộng embedding/vocab, fine_tuning.sh, infer.sh) kèm mẹo huấn luyện; README chỉ dẫn demo trên Hugging Face. License weights chưa xác minh từ repo **(chưa xác minh)**. |
| Nguồn | [README](https://github.com/nguyenthienhy/F5-TTS-Vietnamese/blob/e74db9d5a5e521bb930490e7cd7912438bf7ae84/README.md) · [LICENSE](https://github.com/nguyenthienhy/F5-TTS-Vietnamese/blob/e74db9d5a5e521bb930490e7cd7912438bf7ae84/LICENSE) · [pyproject.toml](https://github.com/nguyenthienhy/F5-TTS-Vietnamese/blob/e74db9d5a5e521bb930490e7cd7912438bf7ae84/pyproject.toml) |

<a id="ch-gipformer"></a>

### Gipformer

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/ggroup-ai-lab/gipformer |
| License | Không có file LICENSE (README và pyproject tuyên bố MIT) |
| Phiên bản đã đọc | `0cac5b183d2e1a9e3429ff69080e09cc62ebdf9b` (commit 2026-09-17) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README, pyproject.toml; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-09-17. |
| Nhận định | Mã suy luận ASR tiếng Việt Zipformer RNN-T 68M (infer_onnx.py, infer_pytorch.py, audio mẫu); có hai checkpoint gipformer và gipformer1.5 trên Hugging Face. Ưu thế "SOTA/tổng đài" là tuyên bố README **(chưa xác minh)**; thiếu file LICENSE nên điều khoản chính thức mới chỉ là dòng tuyên bố. |
| Nguồn | [README](https://github.com/ggroup-ai-lab/gipformer/blob/0cac5b183d2e1a9e3429ff69080e09cc62ebdf9b/README.md) · [pyproject.toml](https://github.com/ggroup-ai-lab/gipformer/blob/0cac5b183d2e1a9e3429ff69080e09cc62ebdf9b/pyproject.toml) |

<a id="ch-local-ai-ocr"></a>

### Local AI OCR

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/th1nhhdk/local_ai_ocr |
| License | Apache-2.0 |
| Phiên bản đã đọc | `237410b5457823db45b2d4ce09b3faa58bcba6d6` (commit 2026-07-05) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-07-05; mức hoạt động thấp. |
| Nhận định | Ứng dụng PySide6 OCR ảnh/PDF cục bộ bằng DeepSeek-OCR-2, xếp hàng nhiều tệp, xuất kết quả kèm ảnh trích. Tuyên bố "offline tuyệt đối" chỉ đúng sau lần tải weights đầu **(chưa xác minh)**; license weights nằm ở repo model, không ở đây. |
| Nguồn | [README.md](https://github.com/th1nhhdk/local_ai_ocr/blob/237410b5457823db45b2d4ce09b3faa58bcba6d6/README.md) · [LICENSE](https://github.com/th1nhhdk/local_ai_ocr/blob/237410b5457823db45b2d4ce09b3faa58bcba6d6/LICENSE) |

<a id="ch-phobert"></a>

### PhoBERT

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/VinAIResearch/PhoBERT |
| License | MIT (base/large); AGPL-3.0 (base-v2) |
| Phiên bản đã đọc | `7b4a3e38cd316c14d4006fe0328d3e2d6f1edada` (commit 2026-08-04) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README, LICENSE, LICENSE_for_PhoBERT_v2; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-08-04; repo gần như chỉ có tài liệu. |
| Nhận định | Mô hình ngôn ngữ RoBERTa tiền huấn luyện cho tiếng Việt (base, large, base-v2); repo chỉ chứa README và license, trọng số nằm trên Hugging Face. Chọn base-v2 kéo theo điều khoản AGPL-3.0 khác với hai bản còn lại. |
| Nguồn | [README](https://github.com/VinAIResearch/PhoBERT/blob/7b4a3e38cd316c14d4006fe0328d3e2d6f1edada/README.md) · [LICENSE](https://github.com/VinAIResearch/PhoBERT/blob/7b4a3e38cd316c14d4006fe0328d3e2d6f1edada/LICENSE) · [LICENSE_for_PhoBERT_v2](https://github.com/VinAIResearch/PhoBERT/blob/7b4a3e38cd316c14d4006fe0328d3e2d6f1edada/LICENSE_for_PhoBERT_v2) |

<a id="ch-phogpt"></a>

### PhoGPT

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/VinAIResearch/PhoGPT |
| License | BSD-3-Clause (repo) (khác catalog cũ) |
| Phiên bản đã đọc | `92f7d303fda43002f80a9afd2957ee663171b866` (commit 2024-11-12) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README, LICENSE; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2024-11-12; mức hoạt động thấp. |
| Nhận định | Loạt mô hình sinh tiếng Việt PhoGPT-4B và PhoGPT-4B-Chat (tiền huấn luyện từ đầu); repo chứa README, cấu hình fine-tune và mẫu dữ liệu instruction, trọng số ở Hugging Face. Điều khoản dùng weights chưa kiểm **(chưa xác minh)**. |
| Nguồn | [README](https://github.com/VinAIResearch/PhoGPT/blob/92f7d303fda43002f80a9afd2957ee663171b866/README.md) · [LICENSE](https://github.com/VinAIResearch/PhoGPT/blob/92f7d303fda43002f80a9afd2957ee663171b866/LICENSE) |

<a id="ch-phowhisper"></a>

### PhoWhisper

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/VinAIResearch/PhoWhisper |
| License | BSD-3-Clause |
| Phiên bản đã đọc | `b06f1937995cfee75b9e4ad3e2ae0798faf1a562` (commit 2024-11-12) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README, LICENSE; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2024-11-12; không thấy cập nhật sau đó. |
| Nhận định | Whisper tinh chỉnh cho ASR tiếng Việt (844 giờ dữ liệu nhiều giọng vùng miền), trích dẫn paper ICLR 2024 Tiny Papers. Kết quả SOTA là tuyên bố tác giả **(chưa xác minh)**; repo chỉ có README và LICENSE, trọng số trên Hugging Face. |
| Nguồn | [README](https://github.com/VinAIResearch/PhoWhisper/blob/b06f1937995cfee75b9e4ad3e2ae0798faf1a562/README.md) · [LICENSE](https://github.com/VinAIResearch/PhoWhisper/blob/b06f1937995cfee75b9e4ad3e2ae0798faf1a562/LICENSE) |

<a id="ch-sea-helm"></a>

### SEA-HELM

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/aisingapore/SEA-HELM |
| License | MIT (mã); pyproject ghi Apache-2.0; dữ liệu theo license riêng |
| Phiên bản đã đọc | `9be3986d00185dc6d6ec362b71542ed29642a6be` (commit 2026-08-05) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README, LICENSE, pyproject.toml, pre-commit.yaml; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-08-05; v1.3.0. |
| Nhận định | Bộ đánh giá LLM cho tiếng Đông Nam Á của AI Singapore (nhiều nhóm tác vụ, có chat_templates, script slurm/pbs). Mã MIT nhưng khai báo license trong pyproject lệch (Apache-2.0) và từng dataset có license riêng; CI chỉ là pre-commit lint, không phải chạy benchmark. |
| Nguồn | [README](https://github.com/aisingapore/SEA-HELM/blob/9be3986d00185dc6d6ec362b71542ed29642a6be/README.md) · [LICENSE](https://github.com/aisingapore/SEA-HELM/blob/9be3986d00185dc6d6ec362b71542ed29642a6be/LICENSE) · [pyproject.toml](https://github.com/aisingapore/SEA-HELM/blob/9be3986d00185dc6d6ec362b71542ed29642a6be/pyproject.toml) · [pre-commit.yaml](https://github.com/aisingapore/SEA-HELM/blob/9be3986d00185dc6d6ec362b71542ed29642a6be/.github/workflows/pre-commit.yaml) |

<a id="ch-seallms"></a>

### SeaLLMs

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/DAMO-NLP-SG/SeaLLMs |
| License | Không có file LICENSE (README dẫn SeaLLMs Terms of Use) |
| Phiên bản đã đọc | `5841cc2ece1ba1ec3339c3d66a265209326c24bd` (commit 2024-07-30) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2024-07-30; không thấy cập nhật tiếp. |
| Nhận định | Trang giới thiệu họ LLM Đông Nam Á của DAMO/Alibaba (SeaLLM-7B-v2, v2.5, v3) cùng ảnh đánh giá và thư mục evaluation/vmlu; không chứa mã huấn luyện. Điều khoản dùng nằm ngoài repo (HF, chưa đọc) **(chưa xác minh)**; số liệu so ChatGPT là tuyên bố tác giả. |
| Nguồn | [README](https://github.com/DAMO-NLP-SG/SeaLLMs/blob/5841cc2ece1ba1ec3339c3d66a265209326c24bd/README.md) |

<a id="ch-underthesea"></a>

### underthesea

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/undertheseanlp/underthesea |
| License | Apache-2.0 |
| Phiên bản đã đọc | `22bdc17ec411622cfbd39333c61ed2b0005ef568` (commit 2026-11-16) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README, LICENSE, pyproject.toml; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-11-16; nhiều workflow CI/release. |
| Nhận định | Bộ công cụ Python cho NLP tiếng Việt (tách từ, POS, NER...) nay kèm module agent đa nhà cung cấp chỉ dùng thư viện chuẩn gọi API LLM. Phạm vi mở rộng sang agent/TTS khiến dependency và bề mặt API thay đổi; việc đổi license chưa kiểm lịch sử **(chưa xác minh)**. |
| Nguồn | [README](https://github.com/undertheseanlp/underthesea/blob/22bdc17ec411622cfbd39333c61ed2b0005ef568/README.md) · [LICENSE](https://github.com/undertheseanlp/underthesea/blob/22bdc17ec411622cfbd39333c61ed2b0005ef568/LICENSE) · [pyproject.toml](https://github.com/undertheseanlp/underthesea/blob/22bdc17ec411622cfbd39333c61ed2b0005ef568/pyproject.toml) |

<a id="ch-v-tts"></a>

### V-TTS

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/tronghieuit/v-tts |
| License | CC-BY-NC-4.0 |
| Phiên bản đã đọc | `e22eef3267869375e40a096b376cde94aa41e610` (commit 2026-07-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README, LICENSE, setup.py; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-07-23; README cập nhật 4/2026. |
| Nhận định | TTS tiếng Việt đa giọng và clone giọng zero-shot, 74,8M tham số, chạy CPU theo tuyên bố **(chưa xác minh)**; có Docker, demo Gradio, thư mục deployments (android/edge/web). License cấm thương mại; file .exe nhị phân không ký trong repo là rủi ro chuỗi cung ứng, không chạy. |
| Nguồn | [README](https://github.com/tronghieuit/v-tts/blob/e22eef3267869375e40a096b376cde94aa41e610/README.md) · [LICENSE](https://github.com/tronghieuit/v-tts/blob/e22eef3267869375e40a096b376cde94aa41e610/LICENSE) · [setup.py](https://github.com/tronghieuit/v-tts/blob/e22eef3267869375e40a096b376cde94aa41e610/setup.py) |

<a id="ch-vieneu-tts"></a>

### VieNeu-TTS

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/pnnbao97/VieNeu-TTS |
| License | Apache-2.0 |
| Phiên bản đã đọc | `6566468cf14974807050495036ab75cd041143f7` (commit 2026-11-19) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README, LICENSE, pyproject.toml, ci.yml; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-11-19; v1/v2 deprecated, v3 Turbo hiện hành. |
| Nhận định | TTS tiếng Việt chạy trên thiết bị, clone giọng từ mẫu 3-8 giây, API tương thích OpenAI và Docker. Bản mạnh nhất (v4) đóng, bản mở là v3 Turbo; số liệu độ trễ/RTF là tuyên bố README **(chưa xác minh)**; license weights nằm ở repo HF chưa đọc. |
| Nguồn | [README](https://github.com/pnnbao97/VieNeu-TTS/blob/6566468cf14974807050495036ab75cd041143f7/README.md) · [LICENSE](https://github.com/pnnbao97/VieNeu-TTS/blob/6566468cf14974807050495036ab75cd041143f7/LICENSE) · [pyproject.toml](https://github.com/pnnbao97/VieNeu-TTS/blob/6566468cf14974807050495036ab75cd041143f7/pyproject.toml) · [ci.yml](https://github.com/pnnbao97/VieNeu-TTS/blob/6566468cf14974807050495036ab75cd041143f7/.github/workflows/ci.yml) |

<a id="ch-vietnamese-bi-encoder-bkai"></a>

### vietnamese-bi-encoder (BKAI)

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://huggingface.co/bkai-foundation-models/vietnamese-bi-encoder |
| License | Apache-2.0 |
| Phiên bản đã đọc | Trang HF, lastModified 2024-03-11 (không có SHA) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc model card HF (README raw); chưa chạy upstream |
| Bảo trì | lastModified 2024-03-11; ~887k lượt tải (tổng, trang HF 2026-11-23). |
| Nhận định | Bi-encoder embedding tiếng Việt cho tìm kiếm ngữ nghĩa/RAG, đánh giá trên 20% còn lại của tập pháp lý Zalo 2021 (bảng Acc@k/MRR do tác giả công bố **(chưa xác minh)**). Dữ liệu dịch máy và miền pháp lý có thể lệch với miền khác; nền PhoBERT-v2 mang AGPL-3.0, cần kiểm khi tích hợp. |
| Nguồn | [Trang HF](https://huggingface.co/bkai-foundation-models/vietnamese-bi-encoder) · [README raw](https://huggingface.co/bkai-foundation-models/vietnamese-bi-encoder/raw/main/README.md) |

<a id="ch-vietnamese-embedding-aiteamvn"></a>

### Vietnamese_Embedding (AITeamVN)

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://huggingface.co/AITeamVN/Vietnamese_Embedding |
| License | Apache-2.0 |
| Phiên bản đã đọc | Trang HF, lastModified 2025-08-25 (không có SHA) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc model card HF (README raw); chưa chạy upstream |
| Bảo trì | lastModified 2025-08-25; ~9,3k lượt tải trang HF 2026-11-23. |
| Nhận định | Embedding truy hồi tiếng Việt (sentence-transformers, có ONNX) từ BGE-M3; điểm đáng tham khảo là độ dài 2048 và nền đa ngôn ngữ mạnh. Dữ liệu huấn luyện và số liệu đánh giá do tác giả công bố **(chưa xác minh)**; số lượt tải hiện ~9,3k khác ghi chú cũ (21,7k/tháng). |
| Nguồn | [Trang HF](https://huggingface.co/AITeamVN/Vietnamese_Embedding) · [README raw](https://huggingface.co/AITeamVN/Vietnamese_Embedding/raw/main/README.md) |

<a id="ch-vietnamese-provinces-database"></a>

### Vietnamese Provinces Database

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/thanglequoc/vietnamese-provinces-database |
| License | MIT |
| Phiên bản đã đọc | `8b78ba5118715e1fa81769286724db79346abf52` (commit 2026-09-22) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README, LICENSE, first-workflow.yml; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-09-22; bám các nghị quyết mới (v5.2.0). |
| Nhận định | CSDL đơn vị hành chính Việt Nam sau sáp nhập (34 tỉnh) xuất ra nhiều dạng SQL/NoSQL (MySQL, Postgres, Oracle, SQL Server, Mongo, Redis, Elasticsearch) kèm GIS, mã bưu chính và bộ sinh dữ liệu bằng Go. Nguồn là nghị quyết nhưng không phải nguồn chính thức, cần đối chiếu trước khi dùng pháp lý; có AGENTS.md/opencode cho agent. |
| Nguồn | [README](https://github.com/thanglequoc/vietnamese-provinces-database/blob/8b78ba5118715e1fa81769286724db79346abf52/README.md) · [LICENSE](https://github.com/thanglequoc/vietnamese-provinces-database/blob/8b78ba5118715e1fa81769286724db79346abf52/LICENSE) · [first-workflow.yml](https://github.com/thanglequoc/vietnamese-provinces-database/blob/8b78ba5118715e1fa81769286724db79346abf52/.github/workflows/first-workflow.yml) |

<a id="ch-vistral"></a>

### Vistral

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://huggingface.co/Viet-Mistral/Vistral-7B-Chat |
| License | AFL-3.0 (theo trang HF; không phải Apache-2.0) (khác catalog cũ) |
| Phiên bản đã đọc | Trang HF (không có SHA), lastModified 2024-02-27 |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc trang model HF (raw README trả 401); chưa chạy upstream |
| Bảo trì | Cập nhật cuối 2024-02-27; không thấy bản mới. |
| Nhận định | Mô hình chat tiếng Việt 7B (Mistral) của Viet-Mistral trên Hugging Face, không phải repo GitHub; truy cập qua gated, nội dung model card chỉ đọc từ trang HTML vì raw README trả 401. Benchmark là tuyên bố tác giả **(chưa xác minh)**. |
| Nguồn | [Trang HF](https://huggingface.co/Viet-Mistral/Vistral-7B-Chat) |

<a id="ch-vixtts"></a>

### viXTTS

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/thinhlpg/vixtts-demo |
| License | MPL-2.0 (repo demo); weights chưa kiểm |
| Phiên bản đã đọc | `13512f40f4f70b5bfa1691b5ca68fb2ca2f131be` (commit 2025-04-04) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README, LICENSE.txt; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2025-04-04; README nói không bảo trì tích cực. |
| Nhận định | Demo Gradio/Colab của viXTTS (XTTS-v2 tinh chỉnh tiếng Việt) clone giọng; chạy trên Ubuntu/WSL2. Tác giả nói không bảo trì tích cực; weights XTTS kế thừa điều khoản Coqui CPML (không thương mại) **(chưa xác minh)**. |
| Nguồn | [README](https://github.com/thinhlpg/vixtts-demo/blob/13512f40f4f70b5bfa1691b5ca68fb2ca2f131be/README.md) · [LICENSE.txt](https://github.com/thinhlpg/vixtts-demo/blob/13512f40f4f70b5bfa1691b5ca68fb2ca2f131be/LICENSE.txt) |

<a id="ch-vmlu"></a>

### VMLU

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/ZaloAI-Jaist/VMLU |
| License | MIT (mã); license dữ liệu chưa xác định |
| Phiên bản đã đọc | `b0225316f4eaa1e2ca39c4164075d1b1aee4e220` (commit 2024-05-04) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README, LICENSE.txt; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2024-05-04; không thấy cập nhật tiếp. |
| Nhận định | Benchmark LLM tiếng Việt VMLU (58 môn, 4 nhóm STEM/nhân văn/xã hội/khác) kèm code_benchmark mẫu và bảng thống kê; dữ liệu tải qua trang riêng, đáp án test không công khai. Điều khoản dùng dữ liệu chưa rõ (TBU) **(chưa xác minh)**. |
| Nguồn | [README](https://github.com/ZaloAI-Jaist/VMLU/blob/b0225316f4eaa1e2ca39c4164075d1b1aee4e220/README.md) · [LICENSE.txt](https://github.com/ZaloAI-Jaist/VMLU/blob/b0225316f4eaa1e2ca39c4164075d1b1aee4e220/LICENSE.txt) |

<a id="ch-vncorenlp"></a>

### VnCoreNLP

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/vncorenlp/VnCoreNLP |
| License | GPL-3.0-or-later |
| Phiên bản đã đọc | `62bbc58fe5d113c898eae112656be97dcf50b3a0` (commit 2023-02-11) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc Readme.md, LICENSE.md, pom.xml; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2023-02-11; không còn cập nhật. |
| Nhận định | Pipeline NLP tiếng Việt viết bằng Java (tách từ, POS, NER, phân tích phụ thuộc) dùng qua dòng lệnh/API, kèm file jar và mô hình có sẵn. GPL copyleft mạnh; dự án không còn cập nhật từ 2023. |
| Nguồn | [Readme.md](https://github.com/vncorenlp/VnCoreNLP/blob/62bbc58fe5d113c898eae112656be97dcf50b3a0/Readme.md) · [LICENSE.md](https://github.com/vncorenlp/VnCoreNLP/blob/62bbc58fe5d113c898eae112656be97dcf50b3a0/LICENSE.md) · [pom.xml](https://github.com/vncorenlp/VnCoreNLP/blob/62bbc58fe5d113c898eae112656be97dcf50b3a0/pom.xml) |

<a id="ch-vnhsge"></a>

### VNHSGE

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/Xdao85/VNHSGE |
| License | Không có file LICENSE |
| Phiên bản đã đọc | `04c845dccd5bf7b619e1e6b3ddae4d53c1264620` (commit 2026-10-30) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-10-30. |
| Nhận định | Bộ dữ liệu đề thi tốt nghiệp THPT dạng song ngữ, có hình ảnh, để đánh giá LLM. Không có LICENSE nên điều khoản tái sử dụng dữ liệu không rõ, và nguồn đề thuộc bộ giáo dục; không thấy phần nào kiểm chứng đáp án. |
| Nguồn | [README.md](https://github.com/Xdao85/VNHSGE/blob/04c845dccd5bf7b619e1e6b3ddae4d53c1264620/README.md) |

<a id="ch-zerotts"></a>

### ZeroTTS

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/zeroweight-ai/ZeroTTS |
| License | MIT |
| Phiên bản đã đọc | `319c3e07c8575c1e38617f07c773ec76a780a1f1` (commit 2026-09-17) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README, LICENSE, NOTICE, pyproject.toml, ci.yml, publish-pypi.yml; chưa chạy upstream |
| Bảo trì | commit 17/9/2026 (~2 tháng), có CI ci.yml (ruff, pytest ma trận Python 3.9/3.11/3.12) và publish-pypi.yml; pyproject ghi Beta, v0.1.5 |
| Nhận định | TTS tiếng Việt zero-shot chạy ONNX trên CPU (numpy + onnxruntime, không torch), có streaming, nhân bản giọng từ vài giây âm thanh, có cả bản C++/WASM và demo trình duyệt. Có test và CI thật. Các con số "ít lỗi từ hơn 4 lần", RTF 0,5, 70 ms là tuyên bố của tác giả **(chưa xác minh)**; weights khoảng 900 MB tải từ Hugging Face. |
| Nguồn | [README.md](https://github.com/zeroweight-ai/ZeroTTS/blob/319c3e07c8575c1e38617f07c773ec76a780a1f1/README.md) · [LICENSE](https://github.com/zeroweight-ai/ZeroTTS/blob/319c3e07c8575c1e38617f07c773ec76a780a1f1/LICENSE) · [NOTICE](https://github.com/zeroweight-ai/ZeroTTS/blob/319c3e07c8575c1e38617f07c773ec76a780a1f1/NOTICE) · [pyproject.toml](https://github.com/zeroweight-ai/ZeroTTS/blob/319c3e07c8575c1e38617f07c773ec76a780a1f1/pyproject.toml) · [ci.yml](https://github.com/zeroweight-ai/ZeroTTS/blob/319c3e07c8575c1e38617f07c773ec76a780a1f1/.github/workflows/ci.yml) · [publish-pypi.yml](https://github.com/zeroweight-ai/ZeroTTS/blob/319c3e07c8575c1e38617f07c773ec76a780a1f1/.github/workflows/publish-pypi.yml) |

<a id="nt-2026-11-23"></a>

## Nâng trần theo khoảng trống — 23/11/2026

Phần này có các hồ sơ mới của đợt nâng trần: mười trinh sát tìm trên internet và GitHub những mảng mà chuyên mục còn thiếu hoặc chỉ có hồ sơ cũ, rồi mỗi repo được clone nông tại một commit cố định, đọc LICENSE, README, ít nhất một file triển khai thật và CI nếu có; không cài hay chạy mã upstream. Mô tả của trinh sát nhiều chỗ sai so với mã thật, và các chỗ đó được sửa ngay trong từng hồ sơ. Số sao lấy sau bằng GitHub search API nên có thể để trống.

<a id="nt-openkey"></a>

### OpenKey

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/tuyenvm/OpenKey |
| License | GPL-3.0 |
| Phiên bản đã đọc | `89c2fd3bf258562f2349f89b49d81e2f140c3fc3` (commit 2026-06-15) |
| Kiểm chứng | 2026-11-23; code-read; đã đọc LICENSE, README.md, CHANGELOG.md, version.json, Sources/README.md, Sources/OpenKey/linux/README.md, Sources/OpenKey/engine/Engine.cpp, Sources/OpenKey/macOS/ModernKey/OpenKeyManager.m, Sources/OpenKey/macOS/OpenKey.entitlements, .github/workflows/msbuild.yml; chưa chạy upstream |
| Khoảng trống lấp | Tài nguyên tiếng Việt: bộ gõ (macOS và Windows) |
| Cơ chế đáng học | • Engine C++ dùng chung giữa các nền tảng (`Sources/OpenKey/engine/`: Engine.cpp 1558 dòng, Vietnamese.cpp bảng ký tự, Macro.cpp gõ tắt, ConvertTool.cpp chuyển mã VNI/TCVN3/Unicode).<br>• Kỹ thuật gửi Backspace thay vì gạch chân tạm; `checkSpelling` trong Engine.cpp kiểm phụ âm đầu, nguyên âm ghép, phụ âm cuối theo bảng, có tùy chọn Quick Telex và cho phép f z w j.<br>• Smart switch key nhớ chế độ gõ và bảng mã theo từng ứng dụng (`SmartSwitchKey.cpp`).<br>• Kiểm phiên bản bằng cách tải `version.json` từ raw.githubusercontent.com rồi hiện thông báo (macOS: `OpenKeyManager.m`). |
| Tiêu chí và cách kiểm | Không thấy test tự động nào cho engine; workflow `msbuild.yml` chỉ build Windows x86/x64, tải artifact và tạo attestation nguồn gốc build, không chạy kiểm thử. Độ đúng của bộ gõ dựa vào thử tay và changelog. |
| Giới hạn và rủi ro | GPL-3.0 (copyleft: sản phẩm dẫn xuất phải công bố mã). Mô tả trinh sát sai một phần: Linux chưa có mã, chỉ có README 'Coming soon' ở thư mục `linux/` và `Sources/README.md` nói đang xây dựng; mã có cho macOS và Windows. Changelog ghi đến 1.2 RC5 (2019) nên không phản ánh bản 2.0.x; commit mới nhất 2026-06-15. Bộ gõ nhận mọi phím gõ nên cần tin cậy nguồn build; macOS cần quyền Accessibility (chưa xác minh trong entitlements rỗng). Kiểm tra cập nhật gọi ra GitHub raw. Số sao 982 (chưa xác minh). |
| So với | Kho hiện chưa có bộ gõ khác; hồ sơ gần nhất trong mảng tiếng Việt là Vietnamese Provinces Database (dữ liệu hành chính) và Local AI OCR (OCR tiếng Việt). |
| Nguồn | [LICENSE](https://github.com/tuyenvm/OpenKey/blob/89c2fd3bf258562f2349f89b49d81e2f140c3fc3/LICENSE) · [README.md](https://github.com/tuyenvm/OpenKey/blob/89c2fd3bf258562f2349f89b49d81e2f140c3fc3/README.md) · [CHANGELOG.md](https://github.com/tuyenvm/OpenKey/blob/89c2fd3bf258562f2349f89b49d81e2f140c3fc3/CHANGELOG.md) · [version.json](https://github.com/tuyenvm/OpenKey/blob/89c2fd3bf258562f2349f89b49d81e2f140c3fc3/version.json) · [README.md](https://github.com/tuyenvm/OpenKey/blob/89c2fd3bf258562f2349f89b49d81e2f140c3fc3/Sources/README.md) · [README.md](https://github.com/tuyenvm/OpenKey/blob/89c2fd3bf258562f2349f89b49d81e2f140c3fc3/Sources/OpenKey/linux/README.md) · [Engine.cpp](https://github.com/tuyenvm/OpenKey/blob/89c2fd3bf258562f2349f89b49d81e2f140c3fc3/Sources/OpenKey/engine/Engine.cpp) · [OpenKeyManager.m](https://github.com/tuyenvm/OpenKey/blob/89c2fd3bf258562f2349f89b49d81e2f140c3fc3/Sources/OpenKey/macOS/ModernKey/OpenKeyManager.m) · [OpenKey.entitlements](https://github.com/tuyenvm/OpenKey/blob/89c2fd3bf258562f2349f89b49d81e2f140c3fc3/Sources/OpenKey/macOS/OpenKey.entitlements) · [msbuild.yml](https://github.com/tuyenvm/OpenKey/blob/89c2fd3bf258562f2349f89b49d81e2f140c3fc3/.github/workflows/msbuild.yml) |

<a id="nt-hostsvn"></a>

### hostsVN

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/bigdargon/hostsVN |
| License | MIT |
| Phiên bản đã đọc | `cf81902c19468dde6be6a293b17df16165baa427` (commit 2026-11-11) |
| Kiểm chứng | 2026-11-23; code-read; đã đọc LICENSE, README.md, makefile.sh, hosts, json/hostsVN.json; chưa chạy upstream |
| Khoảng trống lấp | Tài nguyên tiếng Việt: danh sách chặn quảng cáo và theo dõi cho web Việt |
| Cơ chế đáng học | • Một nguồn (`source/*.txt`) sinh nhiều định dạng đầu ra trong `option/`: hosts, domain-only, dnsmasq, dnscrypt, Surge, Shadowrocket, Loon, Quantumult X, Clash, sing-box (`makefile.sh`).<br>• `makefile.sh` kiểm trùng lặp trước khi xuất: có tên miền hoặc luật trùng thì dừng với exit 1; phần header ghi số miền bị chặn và phiên bản theo thời gian.<br>• Tách `hosts-VN` (chỉ miền Việt Nam) khỏi bản đầy đủ, và thư mục `extensions/` có danh sách riêng cho adult, gambling, threat, ip. |
| Tiêu chí và cách kiểm | Kiểm bằng máy duy nhất là đoạn kiểm trùng trong `makefile.sh` chạy tay; repo không có workflow CI (thư mục `.github` chỉ có FUNDING và ISSUE_TEMPLATE). Không thấy kiểm miền chết hay kiểm vỡ trang. |
| Giới hạn và rủi ro | MIT. Chặn theo tên miền nên có nguy cơ chặn nhầm; danh sách có cả các điểm cuối analytics của Apple (ví dụ securemetrics.apple.com) nên có thể ảnh hưởng tính năng hệ điều hành. Nguồn từng mục và quy trình rà soát không được ghi trong phần đã đọc; cập nhật phụ thuộc một người duy trì (header ghi 'Last modified 11 Nov 2026'). Hosts chỉ chặn theo miền, không chặn quảng cáo cùng miền với nội dung. Số sao 615 (chưa xác minh). |
| So với | Chưa có danh sách chặn quảng cáo nào trong kho; gần nhất theo mảng cộng đồng Việt là Vietnamese Provinces Database. |
| Nguồn | [LICENSE](https://github.com/bigdargon/hostsVN/blob/cf81902c19468dde6be6a293b17df16165baa427/LICENSE) · [README.md](https://github.com/bigdargon/hostsVN/blob/cf81902c19468dde6be6a293b17df16165baa427/README.md) · [makefile.sh](https://github.com/bigdargon/hostsVN/blob/cf81902c19468dde6be6a293b17df16165baa427/makefile.sh) · [hosts](https://github.com/bigdargon/hostsVN/blob/cf81902c19468dde6be6a293b17df16165baa427/hosts) · [hostsVN.json](https://github.com/bigdargon/hostsVN/blob/cf81902c19468dde6be6a293b17df16165baa427/json/hostsVN.json) |

<a id="nt-xkey"></a>

### XKey

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/xmannv/xkey |
| License | MIT |
| Phiên bản đã đọc | `9b5c9ab1264a5fe387b4b90d12738f899172ecca` (commit 2026-11-17) |
| Kiểm chứng | 2026-11-23; code-read; đã đọc README, LICENSE, TapEnvironment.swift, GoogleTranslateProvider.swift, Info.plist, CorpusRegressionTests.swift, workflow ci.yml; chưa chạy upstream |
| Khoảng trống lấp | Tài nguyên tiếng Việt: bộ gõ Telex/VNI cho macOS (Swift), có hai chế độ CGEvent và Input Method Kit |
| Cơ chế đáng học | <br>- Engine gõ tách thành `VNEngine*.swift` (từ điển, macro, smart switch, kiểm chính tả, phát hiện từ tiếng Anh) dưới `XKey/Core/Engine/`.<br>- `Shared/TapEnvironment.swift`: lớp event tap dùng chung cho XKey.app và XKeyIM; cố ý không có giá trị mặc định để host quên cấu hình thì không biên dịch được, kèm trần timeout cho AX.<br>- Bộ hồi quy Telex 8.046 dòng CSV (`XKeyTests/Resources`) với "sàn" theo nhóm hành vi (transform, keep_as_typed, restore_raw, cancel_keep_composed); sàn chỉ được nâng, ghi là mức đo của chính repo.<br>- Dịch nhanh bằng phím tắt qua Google, Tencent, Volcano có fallback giữa nhà cung cấp. |
| Tiêu chí và cách kiểm | CI `ci.yml` (đã mở) trên macOS dựng XKeyIM và chạy bộ test XKeyTests, bỏ test tích hợp dịch trực tiếp. `CorpusRegressionTests` đòi số ca đạt không thấp hơn sàn, ví dụ restore_raw 3776. Chú thích trong file test nêu 9.093 ca nhưng CSV hiện 8.046 dòng, tức chú thích lệch; sàn thấp là khoảng cách ngữ nghĩa với engine sinh corpus, không phải điểm chất lượng tuyệt đối. |
| Giới hạn và rủi ro | License MIT (file LICENSE, bản quyền ghi "XKey"). README tuyên bố chạy cục bộ, không thu thập dữ liệu (chưa xác minh toàn bộ): mã đã đọc cho thấy tính năng dịch gửi văn bản tới `translate.googleapis.com` (API miễn phí không chính thức) và hai nhà cung cấp khác, entitlement `network.client` bật; tự cập nhật qua Sparkle (`SUFeedURL` trỏ GitHub Pages, có `SUPublicEDKey`). Cần quyền Accessibility và theo dõi bàn phím, nên bộ gõ thấy mọi phím gõ; chế độ IMK ghi là thử nghiệm. Commit duy nhất trong clone nông, không đánh giá được lịch sử bảo trì; số sao 554 của trinh sát chưa xác minh. Chỉ macOS 12+. |
| So với | Chưa có hồ sơ bộ gõ tiếng Việt nào trong kho; so gần nhất: Ice (`jordanbaird-ice`, tiện ích macOS cần quyền Accessibility), elasticsearch-vietnamese-analysis (`elasticsearch-vietnamese-analysis`, xử lý tiếng Việt phía tìm kiếm), awsome-vietnamese-nlp (`awsome-vietnamese-nlp`, danh mục) |
| Nguồn | [LICENSE](https://github.com/xmannv/xkey/blob/9b5c9ab1264a5fe387b4b90d12738f899172ecca/LICENSE) · [README.md](https://github.com/xmannv/xkey/blob/9b5c9ab1264a5fe387b4b90d12738f899172ecca/README.md) · [TapEnvironment.swift](https://github.com/xmannv/xkey/blob/9b5c9ab1264a5fe387b4b90d12738f899172ecca/Shared/TapEnvironment.swift) · [GoogleTranslateProvider.swift](https://github.com/xmannv/xkey/blob/9b5c9ab1264a5fe387b4b90d12738f899172ecca/XKey/Core/Translation/GoogleTranslateProvider.swift) · [Info.plist](https://github.com/xmannv/xkey/blob/9b5c9ab1264a5fe387b4b90d12738f899172ecca/XKey/Info.plist) · [CorpusRegressionTests.swift](https://github.com/xmannv/xkey/blob/9b5c9ab1264a5fe387b4b90d12738f899172ecca/XKeyTests/CorpusRegressionTests.swift) · [ci.yml](https://github.com/xmannv/xkey/blob/9b5c9ab1264a5fe387b4b90d12738f899172ecca/.github/workflows/ci.yml) |

<a id="n2-2026-11-24"></a>

## Nâng trần đợt hai — 23/11/2026

Hồ sơ lập trong đợt nâng trần thứ hai: đọc mã hoặc tài liệu tại commit cố định, chưa chạy upstream; mô tả của trinh sát sai ở nhiều repo nên điều ghi ở đây là điều đã đọc.

<a id="n2-evkey"></a>

### EVKey

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/lamquangminh/EVKey |
| License | không có file LICENSE |
| Phiên bản đã đọc | `6b31c757c5afdfaa708b4b407511636267695eab` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, docs/LICENSE, temp/LICENSE, docs/privacy.html, evkau/evkau/sp_updater.cpp, stdafx.h; chưa chạy upstream |
| Khoảng trống lấp | Tài nguyên tiếng Việt: bộ gõ (EVKey, bộ gõ Windows phân phối dạng nhị phân) |
| Cơ chế đáng học | • Kho chỉ có mã nguồn của bộ cập nhật `evkau` (C++/Win32, `evkau/evkau/`); bộ gõ chính `EVKey32.exe`/`EVKey64.exe` nằm trong `release/` dưới dạng file nhị phân đã biên dịch, không có mã nguồn tương ứng trong kho.<br>• `sp_updater.cpp` đọc `release/cversion.txt` trên `raw.githubusercontent.com` (nhánh master), so phiên bản, hỏi người dùng rồi tải đè `EVKey<32/64>.exe`.<br>• Tuyên bố của tác giả về tính năng bộ gõ (chưa xác minh) vì không có mã bộ gõ để đọc. |
| Tiêu chí và cách kiểm | Không có test, CI, hay kiểm chữ ký/băm cho file tải về: sau khi tải đủ kích thước, bộ cập nhật ghi thẳng ra file thực thi rồi chạy lại (`sp_updater.cpp`). Tính toàn vẹn chỉ dựa vào HTTPS và quyền ghi vào repo. Biên dịch cấu hình `USE_CURL 0` (`stdafx.h`) nên dùng WinHTTP; nhánh libcurl trong mã có `CURLOPT_SSL_VERIFYPEER` bằng 0 nhưng bị loại khi biên dịch mặc định. |
| Giới hạn và rủi ro | Không có LICENSE gốc cho mã bộ gõ/bộ cập nhật (null). `docs/LICENSE` là MIT của chủ khác (Mauricio Urraco, theme trang web) và `temp/LICENSE` là AGPL-3.0, cả hai thuộc phần trang web chứ chưa chắc áp cho mã EVKey, nên không được coi là mã nguồn mở. Bộ gõ là nhị phân không kiểm được nguồn, loại phần mềm chạm bàn phím nên nhạy cảm về quyền riêng tư; trang web dùng Google AdSense và có thể dùng Google Analytics (`docs/privacy.html`). Sao do trinh sát ghi (307) chưa xác minh; mô tả trinh sát về license không rõ là đúng: không có license. |
| So với | underthesea cùng chuyên mục vietnam nhưng là thư viện NLP mã mở; hồ sơ bộ gõ khác chưa có trong kho |
| Nguồn | [README.md](https://github.com/lamquangminh/EVKey/blob/6b31c757c5afdfaa708b4b407511636267695eab/README.md) · [LICENSE](https://github.com/lamquangminh/EVKey/blob/6b31c757c5afdfaa708b4b407511636267695eab/docs/LICENSE) · [LICENSE](https://github.com/lamquangminh/EVKey/blob/6b31c757c5afdfaa708b4b407511636267695eab/temp/LICENSE) · [privacy.html](https://github.com/lamquangminh/EVKey/blob/6b31c757c5afdfaa708b4b407511636267695eab/docs/privacy.html) · [sp_updater.cpp](https://github.com/lamquangminh/EVKey/blob/6b31c757c5afdfaa708b4b407511636267695eab/evkau/evkau/sp_updater.cpp) · [stdafx.h](https://github.com/lamquangminh/EVKey/blob/6b31c757c5afdfaa708b4b407511636267695eab/evkau/evkau/stdafx.h) |

<a id="n2-bartpho"></a>

### BARTpho

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/VinAIResearch/BARTpho |
| License | MIT |
| Phiên bản đã đọc | `3dd783b41857afc6849c255eb94a24e1af03ed3c` (commit 2024-07-22) |
| Kiểm chứng | 2026-11-24; docs-read; đã đọc README.md, LICENSE, VietnameseToneNormalization.md; chưa chạy upstream |
| Khoảng trống lấp | Tài nguyên tiếng Việt: mô hình seq2seq tiền huấn luyện (tóm tắt, khôi phục hoa và dấu câu) |
| Cơ chế đáng học | • Hai họ mô hình tiền huấn luyện theo BART, mức âm tiết và mức từ, bản base và large (132M đến 420M tham số), nạp qua `transformers` từ `vinai/bartpho-*` (README).<br>• Mức từ cần tách từ bằng VnCoreNLP vì corpus tiền huấn luyện đã được chuẩn hoá dấu thanh và tách từ như vậy.<br>• `VietnameseToneNormalization.md` cho bảng thay thế dấu thanh (ví dụ `òa` thành `oà`) để chuẩn hoá đầu vào trước khi đưa vào mô hình. |
| Tiêu chí và cách kiểm | Không có test hay CI trong kho; kho chỉ có README, LICENSE và tài liệu chuẩn hoá dấu. Kết quả so với mBART trên tóm tắt, khôi phục hoa và dấu câu nằm trong bài báo Interspeech 2022, chưa xác minh. Trọng số tải từ Hugging Face và Google Drive (bản fairseq), không có băm trong kho. |
| Giới hạn và rủi ro | Không có mã huấn luyện hay đánh giá trong kho, nên chỉ đọc được tài liệu (docs-read). Bản fairseq cần cài fork cá nhân của fairseq và transformers (README), gánh rủi ro chuỗi cung ứng và độ cũ. Commit cuối 2024-07 nên ít bảo trì. License MIT áp cho kho, trọng số theo trang Hugging Face (chưa xác minh). |
| So với | phobert, vncorenlp (cùng nhóm VinAI; BARTpho là seq2seq còn PhoBERT là encoder) |
| Nguồn | [README.md](https://github.com/VinAIResearch/BARTpho/blob/3dd783b41857afc6849c255eb94a24e1af03ed3c/README.md) · [LICENSE](https://github.com/VinAIResearch/BARTpho/blob/3dd783b41857afc6849c255eb94a24e1af03ed3c/LICENSE) · [VietnameseToneNormalization.md](https://github.com/VinAIResearch/BARTpho/blob/3dd783b41857afc6849c255eb94a24e1af03ed3c/VietnameseToneNormalization.md) |

<a id="n2-phonlp"></a>

### PhoNLP

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/VinAIResearch/PhoNLP |
| License | BSD-3-Clause (file LICENSE; setup.py ghi MIT, không khớp) |
| Phiên bản đã đọc | `29909454b4f1e88fe91d0133058d4f74a897cf55` (commit 2024-12-31) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, LICENSE, setup.py, phonlp/run_script.py, tests/test_phonlp.py; chưa chạy upstream |
| Khoảng trống lấp | Tài nguyên tiếng Việt: mô hình đa tác vụ gán nhãn từ loại, nhận diện thực thể và phân tích phụ thuộc |
| Cơ chế đáng học | • Một mô hình BERT (PhoBERT) huấn luyện chung ba tác vụ POS, NER và dependency parsing với trọng số tổn thất `lambda_pos/ner/dep` cộng bằng 1 (README, `phonlp/models/`).<br>• API gọn: `phonlp.download(save_dir)` rồi `phonlp.load(save_dir)` và `model.annotate(...)` (`phonlp/run_script.py`); đầu vào phải tách từ trước (khuyên dùng VnCoreNLP).<br>• Cũng dùng được cho ngôn ngữ khác nếu có dữ liệu ba tác vụ và mô hình BERT (tuyên bố của tác giả, chưa xác minh). |
| Tiêu chí và cách kiểm | Chỉ có một test `tests/test_phonlp.py` là kịch bản chạy tay (tải mô hình, chạy, in kết quả, trỏ tới đường dẫn tuyệt đối của máy tác giả, không có khẳng định). Không có CI. Số liệu F1 nằm trong bài báo NAACL 2021, chưa xác minh. |
| Giới hạn và rủi ro | Hai khai báo license mâu thuẫn: file LICENSE là BSD 3-Clause còn `setup.py` có classifier MIT. Mô hình tải bằng `gdown` từ Google Drive (không ghim băm) rồi nạp bằng `torch.load` không `weights_only` (`run_script.py`): rủi ro thực thi mã nếu file bị thay. Ràng buộc `transformers>=3.2.0, torch>=1.4.0` quá cũ so với hiện tại; commit cuối 2024-12. |
| So với | vncorenlp, underthesea, phobert (bộ công cụ NLP tiếng Việt đã có trong kho) |
| Nguồn | [README.md](https://github.com/VinAIResearch/PhoNLP/blob/29909454b4f1e88fe91d0133058d4f74a897cf55/README.md) · [LICENSE](https://github.com/VinAIResearch/PhoNLP/blob/29909454b4f1e88fe91d0133058d4f74a897cf55/LICENSE) · [setup.py](https://github.com/VinAIResearch/PhoNLP/blob/29909454b4f1e88fe91d0133058d4f74a897cf55/setup.py) · [run_script.py](https://github.com/VinAIResearch/PhoNLP/blob/29909454b4f1e88fe91d0133058d4f74a897cf55/phonlp/run_script.py) · [test_phonlp.py](https://github.com/VinAIResearch/PhoNLP/blob/29909454b4f1e88fe91d0133058d4f74a897cf55/tests/test_phonlp.py) |

<a id="n2-vit5"></a>

### ViT5

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/vietai/ViT5 |
| License | MIT |
| Phiên bản đã đọc | `b3886e9a9f8d29837aa156b11f840977cf7565be` (commit 2023-02-06) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, LICENSE, src/task.py, src/metrics.py, configs/t5/vit5_base.gin, setup.py; chưa chạy upstream |
| Khoảng trống lấp | Tài nguyên tiếng Việt: mô hình text-to-text kiểu T5 cho sinh văn bản (tóm tắt, NER) |
| Cơ chế đáng học | • Mô hình T5 tiếng Việt base và large, cấu hình bằng gin cho T5X/JAX (`configs/t5/vit5_base.gin`, `vit5_large.gin`), từ vựng SentencePiece riêng trên GCS.<br>• `src/task.py` đăng ký tác vụ seqio đọc TSV (input, target) và gắn metric; `src/metrics.py` có rouge, macro_f1, accuracy.<br>• Đã có checkpoint HuggingFace (`VietAI/vit5-base`, `vit5-large`) và bản tinh chỉnh tóm tắt vietnews; kho kèm tập test nhỏ (vietnews, wikilingua, phomt) trong `data/`. |
| Tiêu chí và cách kiểm | Đo bằng ROUGE trên vietnews và wikilingua, bảng kết quả là ảnh trong README (chưa xác minh bằng chạy lại). Không có test tự động hay CI; `setup.py` cài thẳng T5X từ git bằng `os.system`. |
| Giới hạn và rủi ro | Ổn định cũ: commit cuối 2023-02, phụ thuộc T5X/JAX/TF thay đổi nhanh nên khó tái hiện (`src/metrics.py` dùng `load_metric` đã bị bỏ khỏi thư viện datasets mới, chưa xác minh phiên bản). Checkpoint ở GCS công khai không ghim băm. License MIT cho kho; dữ liệu nguồn (Vietnews, Wikilingua, PhoNER) có license riêng. |
| So với | phobert, phogpt (cùng nhóm mô hình ngôn ngữ tiếng Việt; ViT5 là encoder-decoder) |
| Nguồn | [README.md](https://github.com/vietai/ViT5/blob/b3886e9a9f8d29837aa156b11f840977cf7565be/README.md) · [LICENSE](https://github.com/vietai/ViT5/blob/b3886e9a9f8d29837aa156b11f840977cf7565be/LICENSE) · [task.py](https://github.com/vietai/ViT5/blob/b3886e9a9f8d29837aa156b11f840977cf7565be/src/task.py) · [metrics.py](https://github.com/vietai/ViT5/blob/b3886e9a9f8d29837aa156b11f840977cf7565be/src/metrics.py) · [vit5_base.gin](https://github.com/vietai/ViT5/blob/b3886e9a9f8d29837aa156b11f840977cf7565be/configs/t5/vit5_base.gin) · [setup.py](https://github.com/vietai/ViT5/blob/b3886e9a9f8d29837aa156b11f840977cf7565be/setup.py) |

<a id="n2-binhvq-news-corpus"></a>

### Binhvq News Corpus (đã ngừng phân phối)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/binhvq/news-corpus |
| License | MIT (file LICENSE là mẫu chưa điền; chỉ áp cho mã, không áp cho dữ liệu) |
| Phiên bản đã đọc | `724ea522d89e09f771bdbee027113ad7915198d2` (commit 2026-08-13) |
| Kiểm chứng | 2026-11-24; docs-read; đã đọc README.md, LICENSE; chưa chạy upstream |
| Khoảng trống lấp | Tài nguyên tiếng Việt: kho ngữ liệu tin tức, nay chỉ còn thông báo ngừng phân phối |
| Cơ chế đáng học | • Kho chỉ còn README và LICENSE: thông báo 08/2026 nói corpus đã ngừng phân phối vì bản quyền báo chí và dữ liệu cá nhân, link tải đã gỡ, file dữ liệu đã xoá.<br>• Thông tin lịch sử (do tác giả nêu, chưa xác minh): khoảng 14,9 triệu bài từ hơn 150 nguồn, ~111 triệu câu, thêm ~10 triệu bình luận Facebook.<br>• Bài học: dữ liệu cào báo chí và mạng xã hội có thể bị rút khỏi phân phối vì bản quyền và dữ liệu cá nhân. |
| Tiêu chí và cách kiểm | Không có dữ liệu, mã, test hay CI để kiểm. Tuyên bố trong README (repo archive chỉ đọc, dữ liệu đã xoá) chưa kiểm được qua clone nên đánh dấu chưa xác minh. |
| Giới hạn và rủi ro | Không dùng được làm nguồn dữ liệu: đã gỡ, tác giả xin đừng liên hệ. Các nghiên cứu cũ trích corpus này khó tái hiện. LICENSE là bản MIT chưa điền năm và tên (`[year] [fullname]`); README tự nói MIT không áp cho nội dung báo và bình luận. Mô tả trinh sát (corpus có sẵn để tải) lỗi thời: hiện không còn dữ liệu. |
| So với | awsome-vietnamese-nlp, vncorenlp (danh mục và công cụ tiếng Việt còn hoạt động) |
| Nguồn | [README.md](https://github.com/binhvq/news-corpus/blob/724ea522d89e09f771bdbee027113ad7915198d2/README.md) · [LICENSE](https://github.com/binhvq/news-corpus/blob/724ea522d89e09f771bdbee027113ad7915198d2/LICENSE) |

<a id="n2-ibus-bamboo"></a>

### IBus Bamboo

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/BambooEngine/ibus-bamboo |
| License | GPL-3.0 (lõi bamboo-core vendor MIT; từ điển đóng gói ghi GPLv3 kèm nguồn GPL/CC-BY-SA) |
| Phiên bản đã đọc | `49e03d7a36b8a8b796950c158b545af8cf9707d4` (commit 2026-05-19) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, config/config.go, engine.go (grep), x11_clipboard.c, spelling.go, release.yaml, tests/xtest.c, LICENSE.vietnamese.cm.dict; chưa chạy upstream |
| Khoảng trống lấp | Bộ gõ tiếng Việt trên Linux (kho mới có OpenKey/xkey cho macOS/Windows) |
| Cơ chế đáng học | - Lõi gõ tách thành `bamboo-core` (vendor, MIT): `spelling.go` mô tả dãy phụ âm đầu và nguyên âm hợp lệ, dùng để quyết định có biến đổi dấu hay không.<br>- Nhiều chế độ gõ theo ứng dụng (pre-edit, surrounding text, ForwardKeyEvent, backspace), lưu ánh xạ `InputModeMapping` theo ứng dụng trong `config/config.go`.<br>- Cấu hình và gõ tắt lưu ở `~/.config/ibus-bamboo/` dạng JSON và văn bản thường, không mã hóa.<br>- Có test Go (`engine_test.go`: `TestPreeditEngine`, `TestBsEngine`) và `tests/xtest.c` giả lập phím qua XTest. |
| Tiêu chí và cách kiểm | Cổng duy nhất là `make test` rồi `make build` trong workflow release (Ubuntu, FreeBSD VM, Nix flake) chạy mỗi lần push; không thấy đo độ chính xác gõ hay kiểm quyền riêng tư. Chưa đọc từng ca test. |
| Giới hạn và rủi ro | GPL-3.0. Quyền riêng tư: là engine IBus nên mọi phím gõ đi qua tiến trình; trong mã Go đã mở chỉ thấy `exec.Command("xdg-open")` mở trang, không thấy gọi mạng (grep không phải bảo đảm tuyệt đối). `x11_clipboard.c` chiếm quyền chủ sở hữu selection để dán chuỗi, và có dùng XTest/giám sát cửa sổ nên cần X11 hoặc Wayland qua wlr-foreign-toplevel. Dự án có thể không còn bảo trì. |
| So với | OpenKey và xkey (bộ gõ macOS/Windows, hồ sơ có sẵn); phương án thay thế ngoài kho là fcitx5-unikey theo README (chưa xác minh) |
| Nguồn | [LICENSE](https://github.com/BambooEngine/ibus-bamboo/blob/49e03d7a36b8a8b796950c158b545af8cf9707d4/LICENSE) · [README.md](https://github.com/BambooEngine/ibus-bamboo/blob/49e03d7a36b8a8b796950c158b545af8cf9707d4/README.md) · [config.go](https://github.com/BambooEngine/ibus-bamboo/blob/49e03d7a36b8a8b796950c158b545af8cf9707d4/config/config.go) · [engine.go](https://github.com/BambooEngine/ibus-bamboo/blob/49e03d7a36b8a8b796950c158b545af8cf9707d4/engine.go) · [x11_clipboard.c](https://github.com/BambooEngine/ibus-bamboo/blob/49e03d7a36b8a8b796950c158b545af8cf9707d4/x11_clipboard.c) · [LICENSE.vietnamese.cm.dict](https://github.com/BambooEngine/ibus-bamboo/blob/49e03d7a36b8a8b796950c158b545af8cf9707d4/data/LICENSE.vietnamese.cm.dict) · [spelling.go](https://github.com/BambooEngine/ibus-bamboo/blob/49e03d7a36b8a8b796950c158b545af8cf9707d4/vendor/github.com/BambooEngine/bamboo-core/spelling.go) · [release.yaml](https://github.com/BambooEngine/ibus-bamboo/blob/49e03d7a36b8a8b796950c158b545af8cf9707d4/.github/workflows/release.yaml) |
