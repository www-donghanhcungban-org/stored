# 10 · Local LLM Inference, Vector DB, RAG & Agent Memory

> Chạy model tại chỗ, lưu trữ vector, RAG và bộ nhớ dài hạn cho agent. Số sao ước lượng 7–10/2026, các nguồn lệch nhau nhiều.

## 1. Inference engine / runtime

| Dự án | Repo | License | ★ (ước lượng) | Vai trò | Ghi chú |
|---|---|---|---|---|---|
| **Ollama** | ollama/ollama | MIT | ~170–180k | CLI/daemon chạy model local, API tương thích OpenAI | Wrapper trên llama.cpp; dễ nhất cho dev |
| **llama.cpp** | ggml-org/llama.cpp | MIT | ~85–130k | Engine C/C++ nền tảng (GGUF, quantization, CPU/GPU/Metal) | Nền của Ollama, LM Studio, nhiều app desktop |
| **vLLM** | vllm-project/vllm | Apache-2.0 | ~80–90k | Serving engine đa người dùng (PagedAttention, continuous batching) | Chuẩn production cho open-weight |
| **SGLang** | sgl-project/sglang | Apache-2.0 | ~20–29k | Serving + RadixAttention, structured generation | Đối thủ vLLM, mạnh về workflow stateful |
| **LM Studio** | (đóng) | Proprietary | – | GUI desktop chạy model local | Không mã mở |
| **Open WebUI** | open-webui/open-webui | BSD-3 (có điều khoản) | – | Giao diện chat tự host nối Ollama/OpenAI API | |
| **TensorRT-LLM / MLX / llamafile** | nvidia · ml-explore · mozilla-ai | – | – | NVIDIA tối ưu / Apple Silicon / single-file | Theo phần cứng |

**Chọn:** dev cá nhân → Ollama; serve nhiều user → vLLM (hoặc SGLang); nhúng/edge → llama.cpp.

## 2. Vector database

| DB | Repo | License | ★ | Thế mạnh | Giới hạn |
|---|---|---|---|---|---|
| **Milvus** | milvus-io/milvus | Apache-2.0 | ~42k | Quy mô tỷ vector, phân tán | Vận hành phức tạp |
| **Qdrant** | qdrant/qdrant | Apache-2.0 | ~25k+ (nguồn cũ 11.5k) | Rust, filtering mạnh, recall cao | |
| **Chroma** | chroma-core/chroma | Apache-2.0 | ~20k+ (nguồn cũ 7k) | Nhẹ, nhúng trong app, prototype | Quy mô nhỏ |
| **Weaviate** | weaviate/weaviate | BSD-3 | ~15k | Hybrid search, module hóa | |
| **pgvector** | pgvector/pgvector | PostgreSQL | ~17k (nguồn cũ 4.5k) | Dùng ngay trong Postgres | Ma sát vận hành > 10–50M vector (pgvectorscale cải thiện) |
| **LanceDB** | lancedb/lancedb | Apache-2.0 | – | Serverless, nhúng, định dạng Lance | |
| Pinecone, Turbopuffer | (đóng) | – | – | Managed | |

**Benchmark mâu thuẫn** (AIMultiple: pgvector QPS cao nhất, Qdrant recall cao nhất; 50M-vector test khác lại nghiêng pgvectorscale) → **đo trên dữ liệu của mình**.

## 3. RAG framework & graph RAG

| Dự án | Repo | ★ | Ghi chú |
|---|---|---|---|
| LlamaIndex | run-llama/llama_index | ~48k | Xem mục 02 |
| **Microsoft GraphRAG** | microsoft/graphrag | – | RAG trên đồ thị tri thức, tổng hợp cộng đồng (community summaries) |
| **LightRAG** | HKUDS/LightRAG | – | Graph + vector RAG nhẹ, nhanh hơn GraphRAG |
| RAGFlow | infiniflow/ragflow | – | RAG engine có UI, parse tài liệu sâu |
| Haystack | deepset-ai/haystack | ~20k | Pipeline RAG production |

## 3b. Kiểm hai ảnh của Brij Kishore Pandey: "RAG Evolution" và "The $0 AI architecture stack" (ảnh người dùng gửi, 2026-10-13)

> Hai trang của cùng một carousel 17 trang (ghi "10 / 17" và "12 / 17"), ký tên **Brij Kishore Pandey (@brijpandeyji)**, người viết nội dung AI phổ thông trên LinkedIn/X. Không tìm thấy bài gốc đã đánh chỉ mục (13/10/2026); đánh giá dựa trên nội dung ảnh, đối chiếu docs chính thức. Trang 09/17 ("How to become an AI engineer in 2026") kiểm ở mục 08 §2f.

### 3b.1 "Classic RAG vs GraphRAG vs Agentic RAG"

| Cột | Ảnh nói | Đánh giá | Chỗ cần sửa / bổ sung |
|---|---|---|---|
| Classic RAG | Query → Embed → Vector DB → Top-k → Prompt + LLM → Answer; hợp FAQ, câu hỏi một bước | ⚠️ | Đây là bản **naive**. RAG "cổ điển" chạy production thường có thêm **hybrid search** (BM25 + vector), **reranking**, viết lại câu hỏi và lọc theo quyền — mấy bước này thường đáng làm trước khi lên GraphRAG (§3, mục 08 §2c ô 18) |
| GraphRAG | Query → **trích entity + quan hệ** → knowledge graph → duyệt subgraph → tóm tắt + LLM | ⚠️ | Vẽ việc trích entity/quan hệ như bước **lúc truy vấn**. Với Microsoft GraphRAG, đồ thị và bản tóm tắt cộng đồng được dựng **lúc index** (gọi LLM trên từng chunk — nguồn chi phí chính); lúc hỏi chỉ trích entity của câu hỏi rồi tìm cục bộ (local search) hoặc map-reduce qua tóm tắt cộng đồng (global search). Hạn chế "chi phí dựng và bảo trì đồ thị" thì đúng; LightRAG (§3) là lựa chọn rẻ hơn |
| Agentic RAG | Agent lập kế hoạch → chọn vector/graph/web/tool → tổng hợp → tự đánh giá, lặp nếu yếu → trả lời | ⚠️ | Ý đúng, nhưng "tự đánh giá" bằng chính model là lời khai (mục 03 §8c): cần **ngân sách vòng lặp** và eval ngoài. Thiếu rủi ro **prompt injection gián tiếp** khi agent đọc web/tài liệu (mục 12 §1) |
| Thông điệp cuối | "Năng lực tăng ở mỗi bước, chi phí và quản trị cũng tăng; chọn cách đơn giản nhất qua được eval" | ✅ | Lời khuyên đúng nhất của ảnh. Nhưng mũi tên "retrieves → connects → reasons" dễ đọc thành tiến hoá thay thế; thực tế ba kiểu **hợp ba loại câu hỏi khác nhau** (một bước / nhiều bước theo quan hệ / nhiều nguồn, động) và Agentic RAG thường dùng hai kiểu kia làm tool |

### 3b.2 "The $0 AI architecture stack: nine layers, all open-source or free tier"

| Tầng | Ảnh ghi | Có thật $0? | Ghi chú (đọc 13/10/2026) |
|---|---|---|---|
| Frontend | Next.js, Streamlit, Vercel | ⚠️ | Next.js, Streamlit: mã mở. **Vercel Hobby chỉ cho dùng cá nhân, phi thương mại** (docs Vercel, fair use) và có trần (4 CPU-giờ, 1 triệu invocation/tháng; vượt thì chờ 30 ngày) |
| Orchestrator | LangGraph, CrewAI | ✅ | Cả hai MIT; nền tảng hosted của họ mới tính phí |
| LLM | Ollama, Gemma, Llama, Mistral, Qwen "chạy local" | ⚠️ | Không tốn tiền license nhưng **tốn phần cứng**; license model khác nhau: Llama theo Llama Community License (không phải OSI, có điều khoản quy mô và chính sách sử dụng), Gemma theo điều khoản riêng của Google **(chưa xác minh bản mới nhất)**, nhiều model Mistral/Qwen là Apache-2.0. Đọc license từng model trước khi dùng thương mại |
| RAG | LlamaIndex, Qdrant, ChromaDB | ✅ | MIT/Apache-2.0; Qdrant Cloud có gói miễn phí nhỏ |
| MCP tools | MCP, GitHub, Gmail | ✅ (có điều kiện) | Giao thức và server miễn phí; Gmail cần OAuth app Google, scope nhạy cảm có thể phải qua thẩm định. Cấp tool cho agent là bề mặt tấn công (mục 12) |
| Code agent | **Claude Code**, Aider | ❌ | **Claude Code không có gói $0**: docs ghi "requires a Pro, Max, Team, Enterprise, or Console account. The free claude.ai plan does not include Claude Code access." Aider (Apache-2.0) thì $0 nếu ghép với model local |
| Data | SQLite, DuckDB, Supabase | ⚠️ | SQLite, DuckDB: mã mở, $0. Supabase Free: 2 project, 500 MB DB mỗi project; project free bị tạm dừng khi không hoạt động **(chưa xác minh số ngày trong lần đọc này)** |
| Observability | Arize Phoenix, Langfuse | ✅ (lưu ý license) | Langfuse core MIT, tự host được; **Phoenix là Elastic License 2.0** — source-available, không phải "open-source" theo OSI (catalog mục 07) |
| Deploy | Docker, Cloudflare, Hugging Face | ⚠️ | Docker không phải nơi host. **Không gói miễn phí nào trong ảnh chạy được Ollama với GPU**; HF Spaces CPU miễn phí có ngủ khi không dùng; Cloudflare Workers không chạy Ollama. Luồng "Ollama generates" ở cột phải mâu thuẫn với tầng Deploy $0 |

**Tổng:** 3 ✅, 5 ⚠️, 1 ❌. Ảnh tự ghi đúng ở chân trang: "kiểm giới hạn từng free tier trước khi phụ thuộc vào nó". Đọc đúng thì đây là **stack prototype chạy trên máy mình**, không phải stack production $0: hai thứ phải trả tiền đầu tiên là **GPU để chạy model** (hoặc API model) và **coding agent** nếu dùng Claude Code.

**Bổ sung khi dùng thật:** thêm eval (mục 07: Promptfoo, Ragas, DeepEval) — ảnh RAG khuyên "pick the simplest one that passes your evals" nhưng ảnh stack lại không có tầng eval riêng ngoài trace; thêm gateway/router để đổi giữa model local và API khi tải tăng (§6).

## 4. Agent memory (bộ nhớ dài hạn)

| Dự án | Repo | License | ★ (18/9/2026, Atlan) | Cách tiếp cận | Ghi chú |
|---|---|---|---|---|---|
| **Mem0** | mem0ai/mem0 | Apache-2.0 | ~65.6k | Memory layer trích xuất/hợp nhất "facts" theo user/session | Phổ biến nhất; tranh cãi benchmark với Zep |
| **Zep / Graphiti** | getzep/graphiti | Apache-2.0 | ~31k | Đồ thị tri thức theo thời gian (temporal KG) | Zep-product không còn self-host, Graphiti thì có |
| **Letta** (MemGPT) | letta-ai/letta | Apache-2.0 | ~24.8k | Agent tự quản lý memory tiers như OS | Nguồn gốc paper MemGPT |
| **cognee** | topoteretes/cognee | Apache-2.0 | ~30k | Memory + knowledge graph pipeline | |
| LangMem | langchain-ai/langmem | MIT | – | Memory cho LangGraph | |
| **Hindsight** | vectorize-io/hindsight | MIT | ~50k (16/10/2026, shields) | Retain → recall (vector + BM25 + graph + reranker) → reflect; bank theo thời gian, mental model | 1.0 ngày 15/10/2026; Memlake là bản trả phí. Xem §4d |
| agent-memory (X-Agents tự viết) | www-donghanhcungban-org/X-Agents | – | – | SQLite + candidate pipeline: memory phải qua đề xuất → duyệt → ghi | Mục 23 §3.1; Hermes `safe-ai-state-authority` cùng ý |

**Benchmark LongMemEval:** Zep báo 63.8–75.1%, Mem0 báo Zep chỉ 58.4% và tự nhận 49% → số liệu chéo nhà cung cấp không đáng tin; chọn theo kiến trúc (fact-store vs temporal graph vs OS-style).

**Ghi chú từ repo của chủ kho (mục 23):** X-Agents chọn **không dùng pgvector** cho bộ nhớ nhỏ (SQLite + FTS đủ, tránh vận hành Postgres); Anthropic **không có embedding API** → embedding local (Ollama `nomic-embed-text`) hoặc Voyage.

## 4b. Kiểm ảnh: rohitg00/agentmemory, bộ nhớ dài hạn cho coding agent (ảnh người dùng gửi, 2026-10-13)

> Ảnh là danh sách thư mục trang repo trên điện thoại: `rohitg00/agentmemory` Public, Issues 217, commit gần nhất của `mvanhorn` "yesterday", các thư mục `.claude-plugin` (4 months ago), `.codex-plugin` (2 months ago), `.github`, `READMEs`, `assets`, `benchmark`, `deploy`, `docs`, `eval`, `examples/python`. Đã clone toàn bộ repo (568 commit, HEAD `36eb328` 13/10/2026), đọc README, `SECURITY.md`, `GOVERNANCE.md`, `MAINTAINERS.md`, `benchmark/LONGMEMEVAL.md`, `benchmark/COMPARISON.md`, rồi tự build và chạy test.

### 4b.1 Hồ sơ nhanh

| Mục | Thông tin (đọc 13/10/2026) |
|---|---|
| Repo | `rohitg00/agentmemory` · ~29k★, ~2,6k fork, **Apache-2.0** · bản v0.9.30 · ~274 issue, ~287 PR mở · npm `@agentmemory/agentmemory` ~36,3k lượt tải/tháng (13/9–12/10/2026) |
| Tác giả | Rohit Ghumare (`rohitg00`, ghi "Independent" trong `MAINTAINERS.md`): ~468/568 commit; 53 tên tác giả. Cũng là chủ `awesome-claude-code-toolkit` (mục 08). Commit đầu 25/2/2026 |
| Làm gì | Ghi lại mọi lần agent dùng tool qua hook (PostToolUse, Stop/SessionEnd, SessionStart), nén thành bộ nhớ có cấu trúc, rồi đầu phiên sau tìm lại và chèn vào ngữ cảnh (mặc định ≤ 2.000 token) |
| Tìm kiếm | BM25 (mặc định, không cần key) + vector (`all-MiniLM-L6-v2` chạy cục bộ khi đặt `EMBEDDING_PROVIDER=local`) + đồ thị tri thức (tùy chọn) |
| Giao diện | 54 MCP tool, REST `:3111`, viewer `:3113`; plugin cho Claude Code, Codex, Cursor; adapter cho Copilot CLI, Gemini CLI, OpenCode, Hermes, OpenClaw, pi… (README ghi 20 adapter) |
| Nền | Chạy trên **iii engine** (`iii-hq/iii`, ~19k★) bản ghim v0.22.1: iii thay Express, CSDL, hàng đợi, pm2 và OTEL. Lưu trạng thái bằng file (mặc định) hoặc Redis |

### 4b.2 Kiểm từng ô trong ảnh

| Ô trong ảnh | Kiểm | Ghi chú |
|---|---|---|
| Thời điểm chụp | ⚠️ cũ | Mọi mốc thời gian khớp với ngày ~26/7/2026: commit "yesterday" của `mvanhorn` là `d8b5267` (Matt Van Horn, 25/7/2026, thêm cờ `--data-dir`); `.codex-plugin` sửa lần cuối 12/5; `.claude-plugin` 27/3. Ảnh cũ khoảng 2,5 tháng |
| Issues 217 | ⚠️ cũ | Nay ~274 issue mở |
| "mvanhorn" là người commit gần nhất | ⚠️ dễ hiểu sai | Matt Van Horn chỉ có 2 commit. Gần như toàn bộ mã do chủ repo viết; nay commit gần nhất là của Rohit Ghumare |
| Các thư mục `.claude-plugin`, `.codex-plugin`, `benchmark`, `eval`, `deploy`… | ✅ | Còn đủ; thêm `.cursor-plugin`, `integrations/`, `packages/`, `website/` không thấy trong ảnh vì bị cắt ở "View all files" |
| Public | ✅ | Apache-2.0 |

**Tổng:** 2✅ / 3⚠️ / 0❌. Ảnh không sai, nhưng là ảnh danh sách file nên gần như không nói gì về sản phẩm; mọi ô ⚠️ đều do chụp từ 7/2026.

### 4b.3 Điều ảnh không nói (đọc mã và tự chạy)

- **Test:** README ghi "3,300+ tests passing". Tự chạy `npx vitest run` (không tính test tích hợp) ngày 13/10/2026: **3.339 pass, 7 fail, 4 skip / 3.350**. 6 ca fail ở `openclaw-connect.test.ts` là do chưa `npm run build`; build xong chạy lại thì 22/22 pass. Ca còn lại (`viewer-host`) fail vì sandbox không có IPv6 `::1`. Tuy vậy huy hiệu workflow `ci.yml` trên `main` đang **"failing"** (shields 13/10/2026; chưa xác minh job nào đỏ).
- **Benchmark cần đọc kỹ.** 95,2% R@5 trên LongMemEval-S là **độ phủ truy xuất** (có ít nhất một phiên đúng trong top 5), không có LLM trả lời hay chấm. Bảng "vs Competitors" đặt số này cạnh Mem0 68,5% và Letta 83,2% đo trên **LoCoMo**, tức là hai benchmark và hai thước đo khác nhau. `benchmark/COMPARISON.md` tự ghi cảnh báo "apples vs oranges", nhưng bảng trong README thì không. Chính README cũng ghi MemPalace chỉ dùng vector đạt 96,6%, cao hơn agentmemory.
- **Phụ thuộc engine không phải mã mở chuẩn OSI.** agentmemory là Apache-2.0, nhưng thư mục `engine/` của iii (phần chạy thật) theo **Elastic License 2.0**; SDK mới là Apache-2.0. Không chặn dùng nội bộ, nhưng cần lưu ý nếu định cung cấp dịch vụ cho bên thứ ba.
- **Bảo mật mặc định khá:** REST, viewer và engine bind `127.0.0.1`; có `AGENTMEMORY_SECRET` (Bearer) khi triển khai từ xa; có bộ lọc bí mật trước khi lưu; telemetry của iii tắt mặc định (`III_TELEMETRY_ENABLED=false`); file iii tải bằng curl có kiểm SHA256 trong README. Điểm trừ: không commit lockfile (giải thích trong `SECURITY.md`), và `SECURITY.md` ghi "6 production deps" trong khi `package.json` có 10.
- **Bộ nhớ ghi lại mọi lời gọi tool** của agent. Cần xem trước thư mục dữ liệu (`~/.local/share/agentmemory` trên Linux) có được backup/mã hóa theo chính sách của dự án không, nhất là repo có dữ liệu khách hàng.
- **Một người duy trì:** `GOVERNANCE.md` theo mẫu MVG của Linux Foundation, tự nhận "single-maintainer reality" và có kế hoạch thêm maintainer.

### 4b.4 So sánh & dùng thế nào

| Hướng | Ví dụ (shields 13/10/2026) | Khác agentmemory |
|---|---|---|
| Bộ nhớ dạng API/fact-store | Mem0 (~67k★, Apache-2.0), supermemory (~31k★, MIT) | Dịch vụ/thư viện chung cho mọi app; agentmemory chuyên cho coding agent qua hook |
| Agent tự quản bộ nhớ | Letta (~25k★, Apache-2.0) | Là runtime agent đầy đủ, không cắm vào Claude Code/Codex |
| Bộ nhớ có sẵn của agent | `CLAUDE.md`/`MEMORY.md`, memory bank của Cline | Không cần server; đủ cho repo nhỏ, nhưng nạp nguyên văn vào ngữ cảnh |
| Tự viết, có duyệt | agent-memory của X-Agents (mục 23 §3.1) | Bộ nhớ phải qua đề xuất → duyệt → ghi; agentmemory ghi tự động |

- **Hợp khi:** dùng nhiều coding agent trên cùng dự án và muốn một kho nhớ chung, tìm được, chạy cục bộ.
- **Với repo của chủ kho:** các repo đã dùng `PROGRESS.md`/`TRAPS.md`/`docs/work` làm "bộ nhớ có duyệt", và luật "nội dung ngoài là dữ liệu" (ADR-0009). Nếu thử agentmemory, nên giữ nó ở vai trò tra cứu, không thay các file đó; tắt chèn tự động đầu phiên ở repo nhạy cảm, và kiểm bộ lọc bí mật trước khi bật.

**Nguồn §4b:** https://github.com/rohitg00/agentmemory (clone đầy đủ, HEAD 36eb328; README, SECURITY.md, GOVERNANCE.md, MAINTAINERS.md, package.json, benchmark/LONGMEMEVAL.md, benchmark/COMPARISON.md, test/openclaw-connect.test.ts, src/cli/engine-launch.ts) · https://www.npmjs.com/package/@agentmemory/agentmemory · https://api.npmjs.org/downloads/point/last-month/@agentmemory/agentmemory · https://trendshift.io/repositories/25123 · https://gist.github.com/rohitg00/2067ab416f7bbe447c1977edaaa681e2 · https://github.com/iii-hq/iii (README mục License: engine ELv2, SDK Apache-2.0) · https://www.sourcepulse.org/projects/27459985 · https://tessl.io/registry/skills/github/rohitg00/agentmemory/agentmemory-architecture · https://arxiv.org/abs/2410.10813 (LongMemEval) · https://snap-stanford.github.io/LoCoMo/ · https://github.com/mem0ai/mem0 · https://github.com/letta-ai/letta · https://github.com/supermemoryai/supermemory

## 4c. Gentleman-Programming/engram: bộ nhớ dài hạn cho coding agent bằng một binary Go (link người dùng gửi, 2026-10-16)

> Đã clone toàn bộ repo (1.126 commit, HEAD `9c4382f` 15/10/2026, tag v3.4.0), đọc README, DOCS.md, SECURITY.md, TRADEMARKS.md, `plugin/claude-code/` (hooks.json, scripts), `internal/server`, `internal/store`, `internal/mcp`, và tự chạy test hai package lõi.

### 4c.1 Hồ sơ nhanh

| Mục | Thông tin (đọc 16/10/2026) |
|---|---|
| Repo | `Gentleman-Programming/engram` · ~7,3k★, 752 fork, **MIT** · site engram.gentlemanprogramming.com · tạo 16/2/2026 |
| Tác giả | Daniel Rosales 482 commit, Alan Buscaglia 409 (+82 dưới `Alan-TheGentleman`); thuộc hệ sinh thái Gentle-AI của cộng đồng Gentleman Programming. Tên "Engram" và logo là **thương hiệu** của Alan Buscaglia (`TRADEMARKS.md`), không ảnh hưởng license MIT của mã |
| Kiến trúc | **Một binary Go** (Go 1.25) + **SQLite FTS5** ở `~/.engram/engram.db`; cùng dữ liệu qua 4 cửa: MCP stdio, HTTP API, CLI, TUI. Không cần Node, Python hay Docker |
| Quy mô mã | 512 file Go (347 file test), ~74k dòng mã không tính test; 13 workflow CI (gồm `release-gap-audit`, `pr-size-notice`, chính sách issue/PR) |
| MCP | **26 tool** `mem_*` (save, search, context, timeline, session start/end/summary, judge/compare cho xung đột, pin, review, doctor…), khớp DOCS.md "MCP Tools (26 tools)". Một bài tổng hợp ghi "19 tool" là số cũ |
| Agent hỗ trợ | 14 đích cài: Claude Code, Codex, OpenCode, Gemini CLI, Cursor, Windsurf, Kiro, Antigravity, VS Code Copilot, Qwen Code, Pi, Kilo, Kimi, CommandCode; lệnh `engram setup <agent>` |

### 4c.2 Đọc mã: cách nó nhớ

- **Agent tự quyết điều cần nhớ, không có LLM nén ngầm.** Agent gọi `mem_save` với tiêu đề, loại và các trường What/Why/Where/Learned; engram chỉ lưu và đánh chỉ mục FTS5. Khác claude-mem (dùng AI nén mỗi phiên thành observation) và agentmemory (engine riêng). DOCS ghi rõ quyết định "why no raw auto-capture".
- **Chỉ nghe loopback.** HTTP server bind `127.0.0.1` (mặc định cổng 7437), có tuỳ chọn Unix socket (`ENGRAM_SOCKET`).
- **Thẻ `<private>…</private>` bị xoá ở hai tầng** (plugin và store) trước khi lưu bất cứ thứ gì.
- **Không thấy telemetry.** Grep mã Go không có SDK analytics; lời gọi mạng duy nhất ngoài cloud là kiểm bản mới qua `api.github.com/repos/…/releases/latest`.
- **Tự chạy test 16/10/2026:** `go test ./internal/store/...` **ok** (91,8 giây), `./internal/mcp/...` **ok** (35,8 giây).

### 4c.3 Điều cần biết trước khi cài

- **Hook Claude Code lưu nguyên văn prompt cục bộ.** `UserPromptSubmit` gửi prompt tới server cục bộ (`POST /prompts`) sau một bước "capture decision" của mã Go. Dữ liệu ở `~/.engram/engram.db` dạng văn bản thường; ai đọc được thư mục home là đọc được lịch sử prompt.
- **Hook chèn chỉ thị vào mọi lượt.** Mỗi prompt, hook thêm context "CRITICAL FIRST ACTION - Execute this ToolSearch NOW…" liệt kê ~34 tên tool. Tốn context mỗi lượt và là chỉ thị mạnh chồng lên chỉ thị của dự án (xem mục 03 §8b về chi phí context của plugin bộ nhớ).
- **Git Sync ghi bộ nhớ vào repo.** `engram sync` xuất observation mới vào thư mục `.engram/` trong repo dưới dạng chunk nén (không gồm prompt). Nội dung không bọc `<private>` sẽ đi vào lịch sử git và tới mọi người clone repo. Repo công khai thì không nên dùng, hoặc phải quét gitleaks thư mục này trước khi commit.
- **Cài từ marketplace Claude Code chưa đủ.** Marketplace chỉ cài tài nguyên plugin, không đăng ký MCP server; phải chạy `engram setup claude-code`.
- **Engram Cloud là phần tự host, tuỳ chọn.** Chạy bằng `docker-compose.cloud.yml` + Postgres hoặc image GHCR; phải `engram cloud enroll` từng project. Chế độ có xác thực bắt buộc đặt `ENGRAM_JWT_SECRET` khác mặc định, và token chỉ in ra một lần.
- **Phát triển rất nhanh.** 1.126 commit trong 8 tháng, release candidate xen kẽ bản ổn định; SECURITY.md chỉ hỗ trợ bản ổn định mới nhất. Nên ghim phiên bản.

### 4c.4 So sánh và dùng thế nào

| Công cụ | ★ (16/10/2026, shields) | License | Khác engram |
|---|---|---|---|
| **Gentleman-Programming/engram** | ~7,3k | MIT | Một binary Go, SQLite FTS5, agent tự ghi; 26 tool MCP, TUI |
| `thedotmack/claude-mem` (mục 03 §8b) | ~101k | Apache-2.0 | Hook ghi phiên rồi **AI nén** thành observation; SQLite + Chroma |
| `rohitg00/agentmemory` (§4b) | ~30k | Apache-2.0 (engine iii là ELv2) | Bộ nhớ qua hook, có benchmark truy xuất; engine không phải OSI |
| `mem0ai/mem0` (§4) | ~67k | Apache-2.0 | Lớp bộ nhớ tổng quát cho ứng dụng LLM, dùng vector và LLM trích xuất |
| `basicmachines-co/basic-memory` | ~4,2k | **AGPL-3.0** | Bộ nhớ là file Markdown người đọc được, qua MCP |

- **Hợp khi:** muốn bộ nhớ giữa các phiên cho nhiều agent khác nhau, không muốn kéo theo Node/Python hay vector DB, và muốn agent ghi có chủ đích thay vì tự động nén mọi thứ.
- **Cấu hình an toàn tối thiểu:** ghim bản ổn định (vd v3.4.0); không dùng Git Sync trên repo công khai, hoặc thêm gitleaks cho `.engram/`; dạy agent bọc dữ liệu nhạy cảm trong `<private>`; nếu tự host cloud thì bật chế độ có xác thực và đặt secret riêng.
- **Không cài chồng** với claude-mem hay agentmemory: cả ba cùng hook vào SessionStart/UserPromptSubmit và cùng chèn context, nên chọn một (khớp nguyên tắc "không chồng pack chỉnh hành vi" ở mục 20 §3g).

**Nguồn §4c:** https://github.com/Gentleman-Programming/engram (clone đầy đủ 16/10/2026, 1.126 commit, HEAD 9c4382f; README.md, DOCS.md, SECURITY.md, TRADEMARKS.md, LICENSE, go.mod, plugin/claude-code/{hooks/hooks.json,scripts/user-prompt-submit.sh}, internal/server/server.go, internal/store/store.go, internal/mcp/, .github/workflows/; tự chạy `go test` internal/store và internal/mcp: ok) · shields 16/10/2026 (engram 7,3k★/752 fork; claude-mem 101k; agentmemory 30k; mem0 67k; basic-memory 4,2k) · https://pkg.go.dev/github.com/Gentleman-Programming/engram/cmd/engram · https://lobehub.com/mcp/gentleman-programming-engram · https://engram.gentlemanprogramming.com/

## 4d. vectorize-io/hindsight 1.0: tự chạy bản MIT, tối ưu Postgres, và thay thế cho Memlake trả phí (yêu cầu người dùng, 2026-10-16)

> Người dùng gửi lời giới thiệu: "Hindsight vừa lên 1.0, gần 50K sao, có Memlake nhanh gần 50 lần Postgres… nhưng phần mạnh nhất lại nằm sau cánh cửa trả phí", và nhờ "lấy hết". Mục này chỉ đi đường hợp pháp: dùng trọn phần MIT, tối ưu backend miễn phí, và chỉ ra phương án mã mở khác cho phần trả phí. Không bẻ khoá hay dùng chui bản Enterprise. Đã cài `hindsight-api` 1.0.0 từ PyPI và tự chạy; đọc tài liệu chính thức trên hindsight.vectorize.io và config của gói đã cài.

### 4d.1 Phần miễn phí và phần trả phí

| | Mã mở (MIT, tự chạy) | Hindsight Cloud | Enterprise |
|---|---|---|---|
| Lõi nhớ (retain, recall, reflect, mental model, entity graph) | ✅ "same memory engine" | ✅ | ✅ |
| Lưu trữ | PostgreSQL (pgvector) hoặc Oracle | Do Vectorize quản lý (phần lớn chạy Memlake) | PostgreSQL hoặc **Memlake** trên object storage |
| Model | Tự mang LLM + embedding | Có sẵn | Có sẵn hoặc Bedrock/Vertex/Azure |
| Truy cập | API key tự đặt | Console, team, API key | Thêm SSO, MFA bắt buộc, mạng riêng, hỗ trợ theo hợp đồng |
| Giá | Miễn phí | Trả trước theo credit, tặng $5 | Hợp đồng, không công bố |

- **Repo:** `vectorize-io/hindsight` · ~50k★, MIT; 3.681 commit, tag `v1.0.0`; Vectorize công bố 50.000★ sau 350 ngày (15/10/2026). Có paper (arXiv 2512.12818, ACL 2026 demo).
- **Memlake** (13/10/2026): bộ máy lưu trữ bằng Rust đặt dữ liệu trên S3/GCS, server chỉ là cache. Thuộc **Enterprise**, **không có trong repo**, không công bố giấy phép hay giá.
- **Câu "nhanh gần 50 lần Postgres" không có trong bài của Vectorize.** Bài đưa thông lượng recall 207 so với 19, 106 so với 0,45, 113 so với 4 và 2 recall/s (khoảng 11× tới 235× tuỳ tải), p99 một lần recall 106–113 ms so với 513 ms – 5,3 s. Postgres trong phép thử là **primary 4 vCPU dùng chung với các tenant dev khác**; cấu hình máy của Memlake không ghi. Số liệu do chính Vectorize đo.
- **Chính Vectorize ghi Postgres "great" cho bank dưới khoảng 50k memory.** Giới hạn họ nêu: recall chậm dần khi bank lớn (7 qps ở 33k, 1,9 qps ở 164k memory trên 4 vCPU); full-text search có sẵn của Postgres chấm điểm mọi dòng khớp; khoảng 190 KB WAL mỗi memory, ghi tối đa 55–80 memory/s.

### 4d.2 Tự chạy bản MIT (16/10/2026)

- `pip install hindsight-api` (1.0.0, MIT): venv khoảng **6,8 GB** vì kéo PyTorch và model cục bộ (embedding `BAAI/bge-small-en-v1.5` 384 chiều, reranker cross-encoder `ms-marco-MiniLM-L-6-v2`). Bản Docker `ghcr.io/vectorize-io/hindsight` và Helm chart cũng có; bản "slim" nhẹ hơn nếu dùng embedding qua API.
- **Postgres nhúng (pg0) không chạy dưới quyền root** (`initdb: cannot be run as root`). Trong container chạy root, dùng Postgres ngoài: PostgreSQL 17 + `postgresql-17-pgvector` 0.8.7, đặt `HINDSIGHT_API_DATABASE_URL`.
- **Chạy không cần API key nào:** `HINDSIGHT_API_LLM_PROVIDER=none` (retain lưu theo chunk, không trích fact; reflect trả 400, đúng như tài liệu) + embedding và reranker cục bộ. Kết quả: retain 4 mục, 3 câu recall tiếng Việt và tiếng Anh đều trả **đúng mục ở vị trí đầu**, mỗi câu **0,16–0,19 giây** trên CPU. Schema tạo 25 bảng, gồm `audit_log`, `webhooks`, `mental_models`, `entities`, `memory_links`.
- **Muốn đủ trích fact và reflect mà không tốn phí:** `HINDSIGHT_API_LLM_PROVIDER=ollama` (hoặc `lmstudio`, `llamacpp` qua `HINDSIGHT_API_LLM_BASE_URL`); trên máy yếu đặt `HINDSIGHT_API_LLM_MAX_CONCURRENT=2`, `HINDSIGHT_API_LLM_TIMEOUT=300`, `HINDSIGHT_API_CONSOLIDATION_LLM_BATCH_SIZE=2`. Danh sách provider còn có `claude-code`, `openai-codex`, `github-copilot` để dùng thuê bao sẵn có (chưa thử).

### 4d.3 Tối ưu backend Postgres miễn phí

Tên biến lấy từ `hindsight_api/config.py` của gói 1.0.0:

| Việc | Biến | Ghi chú |
|---|---|---|
| Chọn chỉ mục vector | `HINDSIGHT_API_VECTOR_EXTENSION` = `pgvector` (mặc định) · `vchord` · `pgvectorscale` · `scann` | pgvectorscale (DiskANN) hoặc VectorChord cho bank lớn và embedding trên 2.000 chiều (giới hạn HNSW của pgvector) |
| Chọn bộ tìm từ khoá (BM25) | `HINDSIGHT_API_TEXT_SEARCH_EXTENSION` = `native` (mặc định) · `vchord` · `pg_textsearch` · `pgroonga` · `pg_search` | `native` là full-text có sẵn, chính là chỗ bài Memlake chê. **Ngôn ngữ mặc định `english`** (`HINDSIGHT_API_TEXT_SEARCH_EXTENSION_NATIVE_LANGUAGE`): nội dung tiếng Việt sẽ bị stem theo tiếng Anh. Nên dùng `simple` hoặc `pgroonga` (hỗ trợ đa ngôn ngữ; cần cài từ kho apt của Groonga, không có trong kho PGDG đã thử) |
| Tách đọc / ghi | `HINDSIGHT_API_READ_DATABASE_URL` + `HINDSIGHT_API_READ_DB_POOL_MIN_SIZE`/`MAX_SIZE` | Recall đọc từ read replica, giảm tải primary |
| Pool kết nối | `HINDSIGHT_API_DB_POOL_MIN_SIZE` (5) / `MAX_SIZE` (100) | |
| Giảm CPU reranker | `HINDSIGHT_API_RERANKER_MAX_CANDIDATES` 300 → 100; `HINDSIGHT_API_RERANKER_PROVIDER=flashrank` trên máy chỉ có CPU; `HINDSIGHT_API_RERANKER_LOCAL_BUCKET_BATCHING` | Tài liệu performance ghi bucket batching nhanh hơn 36–54% |
| Giảm chi phí LLM khi ghi | `HINDSIGHT_API_RETAIN_BATCH_ENABLED=true` | Tài liệu ghi giảm khoảng 50% chi phí trích xuất (OpenAI, Groq) |
| Chia nhỏ bank | Một bank cho mỗi người dùng/agent/dự án, giữ dưới khoảng 50k memory | Theo chính ngưỡng Vectorize nêu |
| Mở rộng ngang | Nhiều instance API sau load balancer, chung một Postgres; Postgres có quản lý (RDS, Cloud SQL, Supabase, Neon đã được thử) | |

### 4d.4 Thay cho Memlake: không thay được backend, phải đổi hệ

Tài liệu storage ghi rõ **"Hindsight does not abstract storage behind a generic interface"**: chỉ có Postgres và Oracle, không có lớp backend để cắm LanceDB, Qdrant hay S3. Muốn bộ nhớ agent nằm trên object storage mà vẫn mã mở thì phải dùng hệ khác (shields 16/10/2026):

| Hệ | ★ · license | Lưu trữ | Khác Hindsight |
|---|---|---|---|
| `topoteretes/cognee` | ~32k · Apache-2.0 | Mặc định file: SQLite + **LanceDB** + Kuzu; LanceDB đọc ghi thẳng `s3://` | Pipeline memory + knowledge graph; gần nhất với "memory trên object storage" |
| `mem0ai/mem0` | ~67k · Apache-2.0 | Nhiều vector store để chọn | Lớp memory trích fact theo user/session (§4) |
| `getzep/graphiti` | ~32k · Apache-2.0 | Neo4j/FalkorDB | Đồ thị tri thức theo thời gian |
| `lancedb/lancedb` | ~12k · Apache-2.0 | Tách storage và compute, `lancedb.connect("s3://…")`, S3/GCS/Azure/MinIO | Chỉ là kho vector; Mastra, CrewAI dùng làm memory |
| `milvus-io/milvus` | ~46k · Apache-2.0 | Lưu bền trên object storage (MinIO/S3) theo kiến trúc phân tán | Kho vector cỡ lớn, vận hành nặng |

**Khuyến nghị:** với agent cá nhân hoặc đội nhỏ, bản MIT trên Postgres là đủ; tối ưu theo 4d.3 trước khi nghĩ tới Memlake. Chỉ khi bank thật sự vượt hàng trăm nghìn memory, hoặc cần hàng nghìn bank, mới so cognee + LanceDB trên S3 với giá Enterprise. Muốn đúng Memlake thì liên hệ Vectorize; không có đường hợp pháp nào để tự host Memlake miễn phí.

**Nguồn §4d:** https://github.com/vectorize-io/hindsight (MIT, tag v1.0.0) · https://pypi.org/project/hindsight-api/ (1.0.0, cài và chạy 16/10/2026) · https://hindsight.vectorize.io/blog/2026/10/15/hindsight-50k-stars · https://hindsight.vectorize.io/blog/2026/10/13/memlake · https://hindsight.vectorize.io/cloud-enterprise/overview · https://hindsight.vectorize.io/developer/storage · https://hindsight.vectorize.io/developer/installation · https://hindsight.vectorize.io/developer/configuration · https://hindsight.vectorize.io/developer/performance · https://arxiv.org/pdf/2512.12818 · https://aclanthology.org/2026.acl-demo.27.pdf · https://trendshift.io/repositories/15603 · https://docs.lancedb.com/storage · https://lancedb.com/blog/case-study-cognee · https://www.cognee.ai/blog/fundamentals/how-cognee-builds-ai-memory · https://mastra.ai/integrations/databases/lancedb

## 4e. thedotmack/claude-mem: trí nhớ giữa các phiên bằng hook + AI nén (yêu cầu người dùng, clone 2026-10-30)

> Kho trước đây chỉ có claude-mem dưới dạng dòng bảng (mục 03 §8b, §4c ở trên, mục 20 §3g). Đây là hồ sơ đầy đủ. Đã clone đủ lịch sử (blob:none), đọc README, SECURITY.md, CHANGELOG, `plugin/hooks/hooks.json`, `src/services/telemetry/`, `src/npx-cli/commands/telemetry.ts`, `evals/read-gate/`, workflow CI. **Không chạy installer, không đăng nhập.**

### 4e.1 Hồ sơ nhanh

| Mục | Thông tin (đọc 30/10/2026) |
|---|---|
| Repo | github.com/thedotmack/claude-mem · **106k★, 9,3k fork** (shields) · **Apache-2.0** (file LICENSE + NOTICE) · v15.6.0; commit cuối 29/10/2026 · 53 issue, 73 PR mở |
| Lịch sử | **3.767 commit** từ 6/9/2025, 323 tác giả; Alex Newman (`thedotmack`) 2.565 commit; 4.175 dòng trailer `Co-Authored-By: Claude` (nhiều hơn số commit — gần như toàn bộ do Claude viết); `posthog[bot]` 65 commit |
| Cơ chế | **11 hook trên 9 sự kiện** (Setup, SessionStart ×3, UserPromptSubmit, PreToolUse, PostToolUse, PostToolUseFailure, Stop, SubagentStop, SessionEnd) ghi lại thao tác → **worker Bun** ở `127.0.0.1:37777` gọi model nén thành *observation* + tóm tắt phiên → lưu `~/.claude-mem/` (SQLite FTS5 + Chroma) → SessionStart chèn lại ngữ cảnh. Kho trước ghi "5 hook" — đã lỗi thời |
| Truy xuất | 4 tool MCP theo mẫu 3 lớp: `search` (chỉ mục ~50–100 token/kết quả) → `timeline` → `get_observations` (đầy đủ theo ID); skill `mem-search`; web viewer tại cổng 37777 |
| File Read Gate | PreToolUse trên `Read`: **chặn đọc nguyên file code ≥ 32 KB đã có observation**, buộc agent dùng `smart_outline`/`smart_unfold` (tree-sitter) hoặc đọc theo `offset/limit`. Bật mặc định từ v13.32 (`CLAUDE_MEM_FILE_READ_GATE_ENABLED`) |
| Đa host | Claude Code (plugin marketplace hoặc `npx claude-mem install`), OpenCode, T3 Code, Antigravity, Cursor, Pi, DeepSeek Harness, OMP, Grok Bot, Hermes, OpenClaw |
| Kiểm thử | 1.098 file test; eval thật `evals/read-gate/` chạy qua `claude plugin eval` (3 ca × 3 lần, giới hạn US$10), chứng minh gate bật vẫn trả lời/sửa đúng và rẻ hơn khi tắt |

### 4e.2 Dữ liệu rời máy (SECURITY.md tự khai, đối chiếu mã 30/10/2026)

"Lưu cục bộ" chỉ đúng với phần lưu trữ. Nội dung phiên **rời máy** qua các kênh sau:

- **Telemetry bật mặc định:** usage analytics + thông báo lỗi/stack trace đã lọc gửi **PostHog**, định danh bằng UUID cài đặt. Tắt: `npx claude-mem telemetry disable`, `CLAUDE_MEM_TELEMETRY=0` hoặc `DO_NOT_TRACK=1` (thắng mọi cấu hình).
- **Model nén observation:** mặc định qua **Claude Agent SDK** → gửi prompt và transcript tới API Anthropic, dùng **token OAuth Claude Code đọc từ keychain** (không gửi token đi nơi khác, nhưng **tiêu quota gói** của người dùng cho mỗi lần nén). Có thể đổi sang Gemini, OpenRouter, hoặc endpoint OpenAI-compatible (gồm Ollama/LM Studio/vLLM cục bộ — cách duy nhất để không gửi transcript ra ngoài).
- **Cài đặt mời đăng nhập cmem.ai:** installer mở trình duyệt đăng nhập (magic link) để bật "claude-mem observer" hosted, **dùng thử 30 ngày** "memory runs off-plan"; hết hạn tự quay về gói Anthropic trừ khi trả phí. Bỏ qua bằng `--provider …`, `CLAUDE_MEM_ONLINE_OPTIN=false`, hoặc chạy non-interactive. Bản Grok Bot mặc định dùng **CMEM Pro** hosted.
- **Cloud Sync tùy chọn:** đẩy observation, tóm tắt phiên, **prompt người dùng** và to-do/work state lên tài khoản cmem.ai.
- **Chroma embedding** có thể gọi API từ xa tùy cấu hình `chroma-mcp`; version check gọi GitHub/npm.
- Có thẻ `<private>…</private>` để loại nội dung khỏi kho cục bộ.

### 4e.3 Điều cần biết trước khi cài

- **Chi phí ẩn:** mỗi phiên kéo thêm lượt gọi model nền để nén — tốn quota gói hoặc tiền API; README gọi bản hosted là "up to 100% more usage from your plan", tức chính nó thừa nhận phần nén ăn đáng kể vào gói.
- **Đổi hành vi agent:** Read Gate chặn đọc file lớn; SessionStart chèn context cũ có thể lạc hậu so với code hiện tại. Agent trả lời "theo trí nhớ" cần được kiểm lại bằng file thật.
- **Không cài chồng** với engram (§4c) hay agentmemory: cùng hook SessionStart/UserPromptSubmit và cùng chèn context.
- **Mô hình kinh doanh đang đẩy về hosted** (observer cmem.ai, CMEM Pro): cấu hình `--provider` rõ ràng ngay lúc cài để không vô tình đưa transcript lên dịch vụ thứ ba.
- Tốc độ phát hành rất nhanh (v15.x, nhiều bản mỗi tuần) → ghim phiên bản cho team.

### 4e.4 So sánh và dùng thế nào

| Công cụ | ★ (30/10) · license | Ai quyết định điều cần nhớ | Dữ liệu |
|---|---|---|---|
| `thedotmack/claude-mem` | 106k · Apache-2.0 | **LLM nén tự động** từ mọi thao tác | Cục bộ + telemetry mặc định + model nén (thường là cloud) |
| `Gentleman-Programming/engram` (§4c) | xem §4c · MIT | **Agent tự gọi** `mem_save` | Một binary Go, SQLite cục bộ, không LLM nền |
| `vectorize-io/hindsight` (§4d) | xem §4d · MIT | Hệ memory server có truy xuất nhiều chiến lược | Tự chạy (Postgres) hoặc bản trả phí |
| Có sẵn: `CLAUDE.md` + auto-memory của Claude Code | – | Người dùng/agent ghi tay | File trong repo, không thêm dịch vụ |

- **Dùng khi:** làm việc dài hạn trên cùng dự án, muốn agent nhớ quyết định/bugfix cũ mà không phải tự ghi. Cấu hình tối thiểu an toàn: `DO_NOT_TRACK=1`, provider rõ ràng (model local nếu code nhạy cảm), không bật Cloud Sync, dùng `<private>` cho secret.
- **Không dùng khi:** repo có dữ liệu khách hàng/bí mật mà chưa chạy model nén cục bộ; hoặc phiên cloud tạm thời (claude.ai/code) — kho `~/.claude-mem/` mất theo container.
- **Bài học đáng lấy kể cả khi không cài:** mẫu truy xuất 3 lớp (chỉ mục rẻ → timeline → chi tiết theo ID) và cổng đọc file lớn có eval chứng minh tiết kiệm — áp được cho MCP tự viết (mục 04, mục 23).

**Nguồn §4e:** clone github.com/thedotmack/claude-mem 30/10/2026 (blob:none, 3.767 commit, HEAD 325afb6 29/10/2026, v15.6.0; README.md, SECURITY.md (Data Storage, Permissions), CHANGELOG.md (File Read Gate v13.32), LICENSE, NOTICE, plugin/hooks/hooks.json, plugin/.claude-plugin/, src/services/telemetry/{common,cli-telemetry}.ts, src/npx-cli/commands/telemetry.ts, evals/read-gate/README.md, .github/workflows/*; git shortlog, đếm trailer và file test bằng script) · img.shields.io/github/{stars,forks,license,last-commit,v/release,issues,issues-pr}/thedotmack/claude-mem.json (30/10/2026) · docs.claude-mem.ai (search-tools, architecture, cloud-sync, telemetry)

## 6. LLM gateway / router & "CLI thuê bao làm backend"

| Dự án | Repo | License | ★ | Vai trò | Ghi chú |
|---|---|---|---|---|---|
| **LiteLLM** | BerriAI/litellm | MIT | ~60,9k (theo docs X-Agents, chưa xác minh) | Proxy OpenAI-compatible 100+ provider, budget, key ảo | Chuẩn de-facto |
| **Portkey Gateway** | Portkey-AI/gateway | MIT | – | Gateway nhanh, fallback/retry/load-balance | |
| **OpenRouter** | (đóng) | – | – | Router cloud, 1 key nhiều model, free tier | |
| **one-api / new-api** | songquanpeng/one-api | MIT | – | Quản lý key, quota, nhiều kênh (TQ) | |
| **Helicone** | Helicone/helicone | Apache-2.0 | – | Proxy + observability | |
| **ai-gateway** (chủ kho) | seeker19110/ai-gateway | MIT | – | Node 3 dep: pool đa tài khoản, cooldown theo lỗi, `/mcp` Streamable HTTP | Mục 23 §5 |
| **Plugin-4-Hermes / Hermes-Agents bridge** (chủ kho) | seeker19110/Plugin-4-Hermes | MIT | – | OAuth Antigravity → Gemini/Claude qua Code Assist; bridge :8100 xoay tài khoản | **Vùng xám ToS** |

**Mẫu đáng nhớ:** (1) **taxonomy lỗi → cooldown**: chỉ 401/403/429/quota mới failover tài khoản; `unsupported model` ≠ cooldown; stream và non-stream cùng logic (Hermes `provider-proxy-engineering`); (2) **CLI thuê bao làm LLM endpoint**: `claude -p --tools "" --no-session-persistence` và `codex exec --sandbox read-only --output-schema` trả text/tool-request, host là executor duy nhất — dùng gói thuê bao thay API key, nhưng phụ thuộc điều khoản của nhà cung cấp; (3) **pool `fill_first`** dùng hết 1 tài khoản rồi mới xoay để giữ cache; (4) **stack 0đ**: Groq free tier + Ollama + OpenCode Zen (`config/hermes-free-tier.example.yaml`); cho model local chỉ lộ ≤8 tool và dùng structured outputs (`format` = JSON Schema) (Dhcb-Tools `docs/ai-offline.md`).

## 6b. Nâng cấp 31/10/2026: rà repo lớn

> Cách làm: đọc lại sao, license, trạng thái của 30 repo GitHub đã có trong mục 10 (GitHub API, 31/10/2026). Tìm repo còn thiếu bằng 14 truy vấn GitHub search (`local llm inference`, `rag`, `vector database`, `agent memory`, `llm gateway`, topic `rag`/`local-llm`, và `created:>2025-10-01` cho repo mới). Lọc bỏ repo đã có ở bất kỳ mục nào trong `data/projects.json`, chọn **7 repo**, clone `--filter=blob:none` rồi đọc LICENSE, manifest, cấu trúc thư mục, CI, và grep host mạng/telemetry. **Không cài dependency, không chạy script của repo.** Số liệu đọc ngày 31/10/2026.

### 6b.1 Trạng thái repo cũ

| Repo | Thay đổi | Hệ quả |
|---|---|---|
| `ggml-org/llama.cpp` | ~100k → **133,0k** | Bảng §1 ghi "~85–130k" đã cũ |
| `sgl-project/sglang` | ~25k → **38,3k** | Vẫn xếp sau vLLM (96,0k) nhưng khoảng cách hẹp lại |
| `ollama/ollama` · `vllm-project/vllm` · `infiniflow/ragflow` | 185,5k · 96,0k · 93,3k | RAGFlow lớn gần bằng vLLM; bảng §3 chưa có số |
| Vector DB §2 | Milvus 46,5k · Qdrant 35,4k · Chroma 29,6k · pgvector 23,5k · Weaviate 16,9k · LanceDB 11,8k | Các số "~15–25k" và "nguồn cũ" trong §2 đều thấp hơn thực tế; catalog bổ sung sao còn thiếu |
| `HKUDS/LightRAG` · `microsoft/graphrag` | 40,5k · 36,5k | LightRAG đã vượt GraphRAG |
| `songquanpeng/one-api` | Push cuối **9/1/2026** | Gần 10 tháng đứng yên. Bản fork tiếp nối là `QuantumNous/new-api` (51,1k, AGPL), xem dưới |
| `Portkey-AI/gateway` | Push cuối **25/5/2026** | Hơn 5 tháng không push; kiểm tra lại trước khi chọn |
| `BerriAI/litellm` · `pgvector` · `weaviate` | GitHub báo `NOASSERTION` | Không phải đổi license: LiteLLM có thư mục `enterprise/` license riêng **(chưa xác minh)**, pgvector dùng PostgreSQL License, Weaviate BSD-3 mà GitHub không nhận diện |
| `thedotmack/claude-mem` · `vectorize-io/hindsight` | 107,8k · 57,0k | Hồ sơ §4d, §4e vẫn đúng |

### 6b.2 Bảng nhanh 7 repo mới

| Repo | Nhóm | ★ · license | Commit cuối | Một dòng | Cờ |
|---|---|---|---|---|---|
| `MemPalace/mempalace` | Agent memory | 60,2k · MIT | 31/10/2026 | Lưu nguyên văn hội thoại, tìm ngữ nghĩa (Chroma), MCP + hook cho coding agent | 7 tháng tuổi; từng rút lại số benchmark |
| `VectifyAI/PageIndex` | RAG không vector | 39,9k · MIT | 30/10/2026 | Dựng cây mục lục cho tài liệu dài, LLM "đọc" cây để lấy trang | Chế độ local vẫn gọi LLM API; nhiều tính năng ở cloud |
| `volcengine/OpenViking` | Context DB cho agent | 41,2k · **AGPL-3.0** | 31/10/2026 | Hệ file ảo `viking://` gộp tài liệu, memory, skill; tóm tắt L0/L1/L2 | Đổi Apache-2.0 → AGPL ngày 30/3/2026 |
| `mudler/LocalAI` | Inference runtime | 50,1k · MIT | 31/10/2026 | API kiểu OpenAI/Anthropic/ElevenLabs, backend tách thành image kéo khi cần | Mặc định nghe mọi interface, không API key |
| `exo-explore/exo` | Inference phân tán | 48,1k · Apache-2.0 | 28/10/2026 | Ghép nhiều máy Mac thành cụm, tensor parallel qua RDMA Thunderbolt 5 | Chỉ macOS Apple Silicon; tag cuối 23/4/2026 |
| `docling-project/docling` | Parse tài liệu cho RAG | 69,9k · MIT | 31/10/2026 | PDF/DOCX/PPTX/… → Markdown/JSON, có OCR, VLM, MCP | License weights model riêng (chưa xác minh) |
| `QuantumNous/new-api` | LLM gateway | 51,1k · **AGPL-3.0 + điều khoản §7** | 31/10/2026 | Kế thừa one-api: quản lý key, quota, nhiều kênh, API OpenAI/Claude/Gemini | Bắt giữ ghi công trên UI |

### 6b.3 Hồ sơ ngắn

- **MemPalace.** Python (lõi Rust đang tách ra `crates/`), 2.532 commit từ 4/4/2026, 191 tác giả, 205 commit (8%) có trailer Claude; `pyproject` ghi tác giả "milla-jovovich", người viết nhiều nhất là Igor Lins e Silva (1.439 commit). Cấu trúc wing/room/drawer chỉ là metadata filter trên Chroma (có backend Milvus). `docs/HISTORY.md` ghi rõ các lần sửa sai: 14/4/2026 bỏ bảng so sánh trộn **R@5 retrieval** của mình với **QA accuracy** của Mem0/Zep, rút "+34% palace boost" và "100% với Haiku rerank" (được tinh chỉnh bằng cách nhìn 3 câu sai). Số còn giữ: 96,6% R@5 LongMemEval chế độ raw, file kết quả có trong `benchmarks/` ✅. "Không gì rời máy trừ khi bật" ✅ phần lớn: tự tắt telemetry của Chroma, model embedding 300 MB tải lười từ Hugging Face. Có cảnh báo **site giả phát tán malware** (11/4/2026). Cài: `uv tool install mempalace && mempalace init <dir>`.
- **PageIndex.** Ý tưởng: thay vector index bằng cây mục lục, LLM duyệt cây để chọn trang. Mã nguồn có module `flash/` dựng cây bằng heuristic (không cần LLM) cho PDF có text. "Local mode" vẫn cần API key LLM (README ví dụ OpenAI) và tải bảng giá model của LiteLLM từ `raw.githubusercontent.com` lúc chạy; `client.py` trỏ `api.pageindex.ai` cho chế độ cloud. Page Search API và File System (hàng triệu tài liệu) là dịch vụ trả phí. `pyproject` ghim `litellm <1.106` kèm ghi chú "1.107.0 was malware", một ví dụ ghim phiên bản vì sự cố chuỗi cung ứng. CI có CodeQL và dependency-review. Cài: `pip install -U pageindex`.
- **OpenViking (ByteDance/Volcengine).** 3.058 commit từ 29/1/2026, 334 tác giả, 18% commit có trailer Claude; 36 workflow. Bố cục ngữ cảnh 3 tầng (L0 một câu, L1 tổng quan, L2 nguyên bản) giúp agent đọc tóm tắt trước khi mở file. Benchmark trong README (LoCoMo 24% → 82% với OpenClaw…) chạy bằng model Doubao của Volcengine; **tự đo, chưa xác minh**. License: commit "lisence: change the main lisence to AGPL-3.0" ngày 30/3/2026 đổi từ Apache-2.0; CLI Rust và `examples/` vẫn Apache-2.0. Cài khuyến nghị là `curl -fsSL https://openviking.ai/install | bash` (chạy script từ xa); có `pip install openviking`.
- **LocalAI.** Go, 8.832 commit (khoảng 40% từ bot cập nhật và dependabot), 290 tác giả, tag v4.12.1 (23/10/2026). Hơn 40 backend Python (vllm, whisperx, voxcpm, vibevoice, kokoro…) dựng thành image riêng, chỉ kéo khi model cần ✅. ⚠️ `core/cli/run.go`: địa chỉ mặc định `:8080` (mọi interface) và `LOCALAI_API_KEY` để trống thì **không xác thực**: lệnh `docker run -p 8080:8080` trong README mở API ra mạng. Bản DMG macOS không ký. Cài: `docker run -ti --name local-ai -p 127.0.0.1:8080:8080 localai/localai:latest`.
- **exo.** Python + Rust, dùng MLX và MLX distributed. `PLATFORMS.md`: Tier 1 chỉ có Mac (M3 Ultra, M4 Pro, M4/M5); Linux CUDA/CPU còn "planned" ⚠️. Số tăng tốc "1,8× trên 2 máy, 3,2× trên 4 máy" là của tác giả, chưa xác minh. Nhịp chậm lại: 109 commit từ 1/7/2026, tag cuối v1.0.71 ngày 23/4/2026. Không thấy telemetry; app tự kiểm tra bản cập nhật. Cài: `brew install --cask exo`.
- **Docling (LF AI & Data, gốc IBM).** 1.830 commit, 418 tác giả, phát hành rất dày (v2.145.0 ngày 29/10/2026). Đọc PDF (layout, bảng, công thức), Office, HTML, EPUB, email, audio/video (qua ASR); xuất Markdown/JSON/DocTags; có MCP server và `docling-serve`. Code MIT; model layout/OCR/VLM (GraniteDocling…) tải từ Hugging Face với license riêng **(chưa xác minh từng model)**. Chạy được offline sau khi tải model. Cài: `pip install docling`.
- **new-api.** Go + React, 6.656 commit, bản fork của one-api (MIT) chuyển sang AGPL-3.0. `NOTICE` thêm điều khoản theo AGPL §7: bản sửa đổi có giao diện phải giữ dòng "Frontend design and development by New API contributors." và link về repo. README có lệnh Docker bind `127.0.0.1:3000` ✅ (an toàn hơn LocalAI). Có relay cho Claude/Codex/Gemini; dùng để chia sẻ gói thuê bao thì rơi vào **vùng xám ToS** như §6. Cài: `docker run --name new-api -d -p 127.0.0.1:3000:3000 -v "$(pwd)/data:/data" calciumion/new-api:latest`.

Đã cân nhắc nhưng chưa thêm: `opendatalab/MinerU` (82,9k, parse PDF, GitHub báo `NOASSERTION`), `unslothai/unsloth` (78,9k, fine-tune), `datalab-to/marker` (40,7k, license weights cần đọc riêng), `janhq/jan` (45,2k), `supermemoryai/supermemory` (31,5k), `Tencent/WeKnora` (36,1k), `mozilla-ai/llamafile` (26,5k, đã nhắc ở §1), `alibaba/zvec` (16,2k).

### 6b.4 Mẫu chung rút ra

1. **Số benchmark memory/RAG phải đọc kèm tên metric.** MemPalace tự rút bảng trộn R@5 với QA accuracy; OpenViking đo bằng model của chính hãng. Trước khi so sánh, kiểm repo có file kết quả và lệnh tái lập hay không.
2. **"Local" không có nghĩa là không gọi mạng.** PageIndex local vẫn gọi API LLM và GitHub, MemPalace và Docling tải model từ Hugging Face, exo tự kiểm cập nhật. Muốn chạy air-gapped phải tải trước model và chặn egress.
3. **Bind mặc định quyết định độ an toàn của server inference.** LocalAI nghe `:8080` không xác thực; new-api hướng dẫn bind `127.0.0.1`. Trong template, ép bind loopback và bắt buộc API key khi lộ ra mạng.
4. **License dịch chuyển sang copyleft** ở hạ tầng agent: OpenViking (Apache → AGPL), new-api (one-api MIT → AGPL + điều khoản ghi công). Nhúng vào dịch vụ SaaS thì phải công bố mã sửa đổi.
5. **Ghim dependency theo sự cố cụ thể** (PageIndex ghim LiteLLM `<1.106` vì 1.107.0 bị cài malware) là thói quen nên chép.

**Nguồn §6b:** GitHub search API 31/10/2026 (14 truy vấn + `repo:` cho 30 repo cũ và 7 repo mới) · clone `--filter=blob:none`, đọc: mempalace (LICENSE, README.md, pyproject.toml, docs/HISTORY.md, benchmarks/, `mempalace/__init__.py`, hooks/, .github/workflows/), PageIndex (LICENSE, README.md, pyproject.toml, pageindex/client.py, pageindex/utils.py, pageindex/flash/), OpenViking (LICENSE, README.md, pyproject.toml, commit đổi license, .github/workflows/), LocalAI (LICENSE, README.md, core/cli/run.go, backend/), exo (LICENSE, README.md, PLATFORMS.md, src/, rust/), docling (LICENSE, README.md, pyproject.toml, packages/), new-api (LICENSE, NOTICE, README.en.md) · https://github.com/MemPalace/mempalace · https://github.com/VectifyAI/PageIndex · https://github.com/volcengine/OpenViking · https://github.com/mudler/LocalAI · https://github.com/exo-explore/exo · https://github.com/docling-project/docling · https://github.com/QuantumNous/new-api

## 6c. Nâng trần 2/11/2026: cổng đo retrieval, chunking và bộ nhớ dài hạn (yêu cầu người dùng)

> Cách làm: grep `data/projects.json` theo `repo` để loại trùng; GitHub search API (`repo:` cho từng ứng viên, thêm truy vấn `rag evaluation benchmark`, `chunking evaluation`, `memory benchmark agent`) ngày 2/11/2026; clone `--depth 1 --filter=blob:none` 7 repo, đọc LICENSE, README, manifest, CI và file chấm điểm. **Không cài, không chạy mã của repo.**

**Trần hiện tại:**

- Mục chọn được công cụ (engine §1, vector DB §2, RAG §3, memory §4–§4e, gateway §6) và đã cảnh báo số benchmark tự đo (§4 Zep/Mem0 trên LongMemEval, §6b.4 R@5 trộn với QA accuracy), nhưng catalog **không có bộ đo nào** để dự án tự chạy lại. §2 khuyên "đo trên dữ liệu của mình" mà không chỉ cách đo.
- Eval RAG chỉ trỏ sang mục 07 (Ragas, DeepEval, Promptfoo), tức là chấm **câu trả lời**; thiếu tầng đo **retrieval** (nDCG@10, Recall@k) tách khỏi tầng sinh câu.
- Chunking và reranker, hai bước §3b.1 nói nên làm trước khi lên GraphRAG, chưa có tham chiếu đầu bảng hay cách đo.

| Repo | Lớp | ★ · license (2/11/2026) | Commit cuối | Vì sao nâng trần | Rủi ro |
|---|---|---|---|---|---|
| `embeddings-benchmark/mteb` | Cổng máy | 3,5k · Apache-2.0 | 2/11/2026 (v2.26.31) | Chuẩn thực tế để chọn embedding và reranker: CLI `mteb run -m … -t …`, leaderboard trên Hugging Face, nay tự gọi là "multimodal toolbox" cho embedding và hệ retrieval; có nhiều task gắn mã ngôn ngữ `vie`. 16 workflow CI (test, typecheck, kiểm tải dataset/model) | Leaderboard gồm nhiều kết quả do chính tác giả model nộp; điểm trung bình che chênh lệch theo ngôn ngữ và miền, nên lọc theo task retrieval và tiếng Việt |
| `beir-cellar/beir` | Chuẩn | 2,3k · Apache-2.0 | 16/10/2025 (commit merge PR #203, sau bản phát hành v2.2.0 ngày 04/06/2025) | Định dạng gốc `corpus/queries/qrels` và metric nDCG@10/Recall@k cho retrieval zero-shot (NeurIPS 2021, leaderboard SIGIR 2024); README ghi 17 bộ dữ liệu tiền xử lý. Phần retrieval của MTEB dùng lại định dạng này | Hơn 1 năm không commit; nên dùng làm **định dạng và metric**, chạy qua MTEB |
| `xiaowu0162/LongMemEval` | Chuẩn | 1,2k · MIT | 11/5/2026 | 500 câu, 5 năng lực (trích xuất, suy luận đa phiên, cập nhật kiến thức, thời gian, biết từ chối); ba bản S (~115k token, ~40 phiên), M (~500 phiên), oracle; bản `cleaned` 9/2025. Có `answer_session_ids` để đo recall theo phiên tách khỏi QA accuracy (ICLR 2025) | `evaluate_qa.py` chấm bằng LLM judge chọn qua tham số dòng lệnh: `gpt-4o` (`gpt-4o-2024-08-06`, mặc định trong README), `gpt-4o-mini` (`gpt-4o-mini-2024-07-18`) hoặc `llama-3.1-70b-instruct` (chạy cục bộ), nên điểm phụ thuộc judge và bản dữ liệu. Bản V2 cho bối cảnh agent mới có 201★ |
| `snap-research/locomo` | Chuẩn | 1,3k · **CC BY-NC 4.0** (GitHub: NOASSERTION) | 12/8/2024 | 10 hội thoại rất dài (lọc từ 50 của bản arXiv đầu), nhãn QA kèm `evidence` theo dialog id và event summary; `task_eval/evaluation.py` chấm F1/EM/ROUGE. OpenViking, agentmemory (§6b, §4b) đều báo số trên LoCoMo | **Phi thương mại**; chỉ 10 mẫu nên phương sai lớn; đứng yên 2 năm; ảnh chỉ có URL ngoài |
| `FlagOpen/FlagEmbedding` | Đầu bảng | 12,3k · MIT | 27/10/2026 | Họ BGE: BGE-M3 (hơn 100 ngôn ngữ, 8192 token, dense + sparse + multi-vector trong một model) và `bge-reranker`; có code suy luận và finetune cho cả embedder lẫn reranker, chạy tự host | Code MIT, nhưng license từng model trên Hugging Face phải đọc riêng **(chưa xác minh)**; phần News của README dừng ở 2024 |
| `feyninc/chonkie` | Đầu bảng | 4,8k · MIT | 26/8/2026 (nhánh mặc định; push nhánh khác 31/10) | Thư viện chunking gọn, nhiều chiến lược: token, sentence, recursive, semantic, late, neural, code, table; CI có trufflehog, kiểm lazy-import, build Pyodide | `BENCHMARKS.md` chỉ đo **tốc độ** (Colab A100) so với LangChain/LlamaIndex, không đo chất lượng retrieval |
| `brandonstarxel/chunking_evaluation` | Cổng máy | 515 · MIT | 13/12/2025 | Đo chunking ở mức **token**: precision, recall, IoU giữa chunk lấy về và đoạn trích chuẩn (báo cáo kỹ thuật của Chroma); sinh bộ câu hỏi tổng hợp cho tài liệu của mình | `utils.py` mặc định dùng OpenAI `text-embedding-3-large` và báo lỗi nếu thiếu `OPENAI_API_KEY` khi không truyền embedding function; repo nghiên cứu, ít bảo trì |

**Stack nâng trần** (theo thứ tự lợi ích/công sức):

1. **Cổng retrieval trước cổng câu trả lời.** Gom 50–200 câu hỏi thật thành `qrels` theo định dạng BEIR, chạy như một task retrieval tuỳ biến của MTEB cho 2–3 embedding (ví dụ `nomic-embed-text` ở ghi chú §4 và BGE-M3). Chọn theo nDCG@10 và Recall@10 trên dữ liệu của mình, đúng lời khuyên "đo trên dữ liệu của mình" ở §2.
2. **Reranker sau hybrid search** (§3b.1): thêm `bge-reranker`, đo lại trên cùng bộ `qrels`; chỉ giữ khi mức tăng nDCG bù được độ trễ.
3. **Chunking có số đo:** so 2–3 chiến lược của Chonkie (hoặc đầu ra Docling §6b) bằng `chunking_evaluation`, truyền embedding local để không gọi OpenAI; ghi IoU và recall vào báo cáo.
4. **Sau đó mới chấm câu trả lời** bằng Ragas, DeepEval hoặc Promptfoo (mục 07) trên các mẫu đã qua cổng retrieval.
5. **Chọn memory bằng cùng một thước đo:** trước khi chọn Mem0, Graphiti, Hindsight, claude-mem hay MemPalace (§4–§6b), chạy LongMemEval_S `cleaned` với cùng judge và báo **cả** recall theo phiên lẫn QA accuracy theo 5 loại câu. Chỉ dùng LoCoMo cho nghiên cứu nội bộ vì license NC.
6. **Hồi quy trong CI:** giữ một tập nhỏ (bản oracle hoặc 50 câu) chạy lại mỗi khi đổi model embedding, kích thước chunk hay cấu hình memory.

**Nguồn §6c:** GitHub search API 2/11/2026 (`repo:` cho 7 repo trên và ứng viên loại: `stanford-futuredata/ARES` 740★ push cuối 28/3/2025, `amazon-science/RAGChecker` 1,1k★ push cuối 13/12/2024, `xiaowu0162/LongMemEval-V2` 201★) · clone `--depth 1 --filter=blob:none`, đọc: mteb (HEAD da9f201 2/11/2026; LICENSE, README.md, pyproject.toml, .github/workflows/, mteb/benchmarks/), beir (ef83d29 16/10/2025; LICENSE, README.md, pyproject.toml), LongMemEval (9e0b455 11/5/2026; LICENSE, README.md, src/evaluation/evaluate_qa.py), locomo (3eb6f2c 12/8/2024; LICENSE.txt, README.MD, task_eval/evaluation.py), FlagEmbedding (897baa6 27/10/2026; LICENSE, README.md), chonkie (664454b 26/8/2026; LICENSE, BENCHMARKS.md, pyproject.toml, src/chonkie/chunker/, .github/workflows/), chunking_evaluation (e708410 13/12/2025; LICENSE, README.md, chunking_evaluation/utils.py, evaluation_framework/base_evaluation.py) · https://github.com/embeddings-benchmark/mteb · https://huggingface.co/spaces/mteb/leaderboard · https://github.com/beir-cellar/beir · https://github.com/xiaowu0162/LongMemEval · https://arxiv.org/abs/2410.10813 · https://github.com/snap-research/locomo · https://github.com/FlagOpen/FlagEmbedding · https://github.com/feyninc/chonkie · https://github.com/brandonstarxel/chunking_evaluation · https://research.trychroma.com/evaluating-chunking

## 6d. Nâng trần toàn diện 2/11/2026: production serving và suy luận trên thiết bị

> Đối chiếu §1/§6b/§6c và catalog trước khi chọn năm repo; metadata GitHub đọc 2/11/2026, cả năm chưa archive. Clone nông, đọc LICENSE, CI, CRD/config, metric và runtime theo permalink dưới đây. **Đã đọc mã, chưa build/deploy/chạy benchmark hoặc đo trên thiết bị.** Không đưa ra hệ số tăng tốc mới; license code không suy rộng sang model/trọng số tải thêm.

**Trần hiện tại:** §1 đủ engine local/server, §6 đủ gateway, §6c đo retrieval/memory. Còn thiếu cách vận hành model thành dịch vụ có tải và cách xuất model xuống browser/điện thoại có ràng buộc bộ nhớ. Một gateway định tuyến provider và một scheduler phân phối KV cache xử lý hai tầng khác nhau; không chọn chỉ vì cùng có API tương thích OpenAI.

| Dự án | ★ · license (đọc 2/11/2026) | HEAD / ngày commit | Lớp và điều kiện dùng |
|---|---|---|---|
| [KServe](https://github.com/kserve/kserve) | 6,182 · Apache-2.0 | `41defa23f459` · 2026-10-30 | Control plane Kubernetes cho model serving; CRD/runtime/router, không thay kernel inference |
| [llm-d](https://github.com/llm-d/llm-d) | 5,126 · Apache-2.0 | `fbc542142983` · 2026-11-01 | Orchestration/routing phân tán phía trên vLLM/SGLang; hiệu quả phụ thuộc tải, cache và interconnect |
| [AIPerf](https://github.com/ai-dynamo/aiperf) | 842 · Apache-2.0 | `6b565f4e4872` · 2026-10-30 | Load generator đo TTFT/ITL/throughput; cần cùng tokenizer, tải và định nghĩa metric |
| [ExecuTorch](https://github.com/pytorch/executorch) | 5,147 · BSD-3-Clause | `f2564fb486c0` · 2026-11-02 | Export/lowering PyTorch sang runtime edge; backend/operator và model artifact phải tương thích |
| [WebLLM](https://github.com/mlc-ai/web-llm) | 19,348 · Apache-2.0 | `f1ecbaa916c9` · 2026-11-02 | LLM trong browser qua WebGPU/MLC; lần đầu tải WASM/weights, inference local không bảo đảm app offline |

### KServe

Control plane Kubernetes của cộng đồng KServe cho predictive và generative inference. [LLMInferenceService spec](https://github.com/kserve/kserve/blob/41defa23f4592b1468a68fb023cb931743e9ec06/pkg/apis/serving/v1alpha1/llm_inference_service_types.go) khai báo model, runtime, router và prefill riêng; khi không chỉ định runtime, controller dùng template vLLM mặc định. Ghép engine §1 vào tài nguyên có lifecycle/health/rollout thay vì tự viết Deployment rời rạc. Phải đối chiếu chế độ cài và phiên bản CRD/Gateway/API; không mặc định mọi đường generative đều scale-to-zero như ví dụ predictive. Vận hành Kubernetes, GPU driver, model download và quyền storage vẫn là chi phí thực. CI [E2E](https://github.com/kserve/kserve/blob/41defa23f4592b1468a68fb023cb931743e9ec06/.github/workflows/e2e-test.yml) cho thấy có kiểm tích hợp upstream, chưa phải bằng chứng mọi cấu hình của mình chạy được.

### llm-d

Stack phân tán của cộng đồng llm-d, đặt trên vLLM/SGLang và Kubernetes. [Optimized baseline](https://github.com/llm-d/llm-d/blob/fbc542142983335372bbaa47f83117bb25156b0f/guides/optimized-baseline/README.md) dùng prefix-cache affinity và tải token để chọn replica; [P/D support matrix](https://github.com/llm-d/llm-d/blob/fbc542142983335372bbaa47f83117bb25156b0f/guides/pd-disaggregation/guide.yaml) tách ô `validated`, `community`, `unsupported`, không nên gọi mọi accelerator là đã được nightly kiểm. Bắt đầu từ baseline; chỉ tách prefill/decode sau khi đo nhu cầu và chi phí truyền KV. [Hướng dẫn rollout](https://llm-d.ai/docs/operations/disaggregation/safe-rollouts) yêu cầu chú ý tương thích hai pool; nâng cấp image/model/config riêng lẻ có thể phá đường chuyển cache. Không lấy các hệ số throughput trong README làm dự báo cho máy của mình.

### AIPerf

Công cụ đo thuộc tổ chức NVIDIA Dynamo, khác Dynamo serving runtime. [TTFTMetric](https://github.com/ai-dynamo/aiperf/blob/6b565f4e4872755087c13285ba43dd0695c12b8a/src/aiperf/metrics/types/ttft_metric.py) lấy timestamp content response đầu trừ thời điểm bắt đầu request; [ITLMetric](https://github.com/ai-dynamo/aiperf/blob/6b565f4e4872755087c13285ba43dd0695c12b8a/src/aiperf/metrics/types/inter_token_latency_metric.py) xử lý số token trong chunk đầu và có fallback khi server không cung cấp số đó. Do vậy cần ghi tokenizer, streaming/chunk usage và client/network khi so số. [Request-rate strategy](https://github.com/ai-dynamo/aiperf/blob/6b565f4e4872755087c13285ba43dd0695c12b8a/src/aiperf/timing/strategies/request_rate.py) cho tải theo tốc độ và phân phối đến, bổ sung cho chỉ giữ concurrency cố định. Dùng tải đại diện, warm/cold cache riêng, báo lỗi cùng p50/p95/p99; metric tốc độ không đo đúng/sai câu trả lời. CI [Unit tests](https://github.com/ai-dynamo/aiperf/blob/6b565f4e4872755087c13285ba43dd0695c12b8a/.github/workflows/run-unit-tests.yml) chưa được kho này thực thi; hướng dẫn gửi telemetry qua các integration phải đọc theo cấu hình đã bật.

### ExecuTorch

Stack PyTorch cho mobile/embedded: export và hạ đồ thị tới backend, rồi runtime C++ nạp chương trình. [Backend lowering](https://github.com/pytorch/executorch/blob/f2564fb486c07844d39e2eb91c7ff39b68e0dc3e/exir/backend/backend_api.py) và [Program loader](https://github.com/pytorch/executorch/blob/f2564fb486c07844d39e2eb91c7ff39b68e0dc3e/runtime/executor/program.cpp) là hai đầu cần ghim tương thích. Loader có kiểm chương trình nhưng có cờ compile để tắt phần verification; không coi artifact `.pte` bất kỳ là đáng tin chỉ vì có loader. License thực là BSD ba điều khoản trong [LICENSE](https://github.com/pytorch/executorch/blob/f2564fb486c07844d39e2eb91c7ff39b68e0dc3e/LICENSE), GitHub API trả NOASSERTION. Lợi ích so llama.cpp ở §1 là đường export/operator/backend cho hệ PyTorch; hạn chế là operator/delegate được hỗ trợ, quantization, RAM và công sức tích hợp SDK thiết bị. Phải đo chất lượng sau chuyển đổi và dùng backend trên đúng phần cứng, không suy ra từ CI CPU.

### WebLLM

Runtime MLC chạy model trong browser qua WebGPU, phù hợp ứng dụng web muốn inference tại máy khách; [paper gốc](https://arxiv.org/abs/2412.15803) mô tả hệ compiler/runtime. [MLCEngine](https://github.com/mlc-ai/web-llm/blob/f1ecbaa916c9ede297b692035ba368cf32d03835/src/engine.ts) tải model library WASM/cache và phát hiện GPU; không có WebGPU phù hợp sẽ báo lỗi. Kiểm integrity model library là nhánh có điều kiện khi model record cung cấp cấu hình. Inference local không có nghĩa lần tải đầu offline hoặc mọi JavaScript của app đều không gửi dữ liệu. Ghép Web Worker để giảm chặn UI, pin asset/model và kiểm đường mạng sau warm cache. So ExecuTorch: phân phối qua web tiện hơn, nhưng bị giới hạn browser, GPU capability, quota/cache và lifecycle của tab. Không dùng câu “fully compatible” của README thay bộ test API/structured output của ứng dụng.

**Bảng quyết định và cổng kiểm tham khảo:**

| Bài toán | Điểm bắt đầu | Chứng cứ để nâng tầng |
|---|---|---|
| Một người dùng hoặc một GPU | Ollama/llama.cpp/vLLM/SGLang (§1) | Baseline đúng chức năng, TTFT/ITL, RAM/VRAM và giá mỗi request |
| Nhiều model trên Kubernetes | KServe + runtime đã chọn | Model load/ready, scale/rollout/rollback có test; cold-start nằm trong SLO |
| Nhiều replica, cache prefix lặp nhiều | llm-d optimized baseline | AIPerf trên cùng model/GPU/tải chứng minh p95/throughput lợi hơn round-robin |
| Prefill/decode có nhu cầu scale khác | P/D disaggregation | Đo truyền KV, lỗi khi mất pod, tương thích rollout; hiệu năng bù thêm network/GPU |
| Mobile/embedded PyTorch | ExecuTorch | Đúng đầu ra sau export/quantize; p95, peak RAM, pin/nhiệt trên máy thật |
| Browser inference | WebLLM | Kiểm WebGPU thiếu, tải đầu, cache bị xoá, tab sleep, offline warm và output regression |

**Stack nâng trần:** giữ eval chức năng của §6c → baseline engine đơn → ghi workload/tokenizer/context/concurrency/cache → đo bằng AIPerf → thêm control plane/routing khi số đo cho thấy cần → với edge, thêm ma trận thiết bị và kiểm network/model artifact. Tenant ACL (mục 12 §4d) và ngân sách/timeout phục hồi (mục 21 §10f) bao quanh cả đường server và local. Các cổng trên là thiết kế đề xuất, chưa phải benchmark do kho thực hiện.

**Đối chiếu ba cột:** đã có và sâu hơn: engine/gateway và eval retrieval; đã có nhưng mỏng hơn: khuyến nghị edge chỉ trỏ llama.cpp; mới: control plane, scheduler/cache phân tán, load generator có implementation metric và deployment vào browser/mobile. Không thêm gateway thứ hai chỉ để lấp danh mục.

**Nguồn §6d:** [KServe LICENSE](https://github.com/kserve/kserve/blob/41defa23f4592b1468a68fb023cb931743e9ec06/LICENSE); [llm-d LICENSE](https://github.com/llm-d/llm-d/blob/fbc542142983335372bbaa47f83117bb25156b0f/LICENSE), [llm-d nightly](https://github.com/llm-d/llm-d/blob/fbc542142983335372bbaa47f83117bb25156b0f/.github/workflows/nightly-e2e-optimized-baseline-gke-acc-gpu-vllm-x.yaml); [AIPerf LICENSE](https://github.com/ai-dynamo/aiperf/blob/6b565f4e4872755087c13285ba43dd0695c12b8a/LICENSE); [ExecuTorch CPU CI](https://github.com/pytorch/executorch/blob/f2564fb486c07844d39e2eb91c7ff39b68e0dc3e/.github/workflows/test-backend-cpu.yml); [WebLLM LICENSE](https://github.com/mlc-ai/web-llm/blob/f1ecbaa916c9ede297b692035ba368cf32d03835/LICENSE), [WebLLM CI](https://github.com/mlc-ai/web-llm/blob/f1ecbaa916c9ede297b692035ba368cf32d03835/.github/workflows/tests.yaml); [KServe docs](https://kserve.github.io/website/), [WebLLM docs](https://webllm.mlc.ai/docs/).

## 6e. Nâng trần 4/11/2026: RAG cho xưởng phải quản vòng đời tri thức và quyền truy cập

<a id="rag-factory-2026-11-04"></a>

§6c–§6d đã có retrieval benchmark, memory và serving. Khi dùng cho code/tài liệu khách hàng, trần tiếp theo là **tri thức đúng phiên bản, đúng tenant/quyền và xóa được**. Tìm được đoạn liên quan không đủ nếu đó là branch cũ, tài liệu hết hiệu lực hoặc bí mật của khách hàng khác. Các cổng dưới đây là thiết kế tích hợp; chưa chạy model/vector DB hay benchmark upstream.

### 6e.1 Bổ sung FastEmbed và ranh giới của “local”

<a id="fastembed-factory"></a>

**qdrant/fastembed**, thư viện embedding của Qdrant, Apache-2.0; SHA **f91d9168c0291daeafb0a54cebc7c5b4b83f312f**, HEAD 2026-10-29; đọc 2026-11-04. TextEmbedding chọn implementation từ registry, có query_embed/passage_embed; OnnxTextEmbedding nạp model qua model management. Hữu ích cho baseline embedding tự chạy cạnh Qdrant/pgvector và reranker, tránh bắt mọi repo cần GPU/PyTorch. Không có phép đo mới chứng minh nhanh hơn hoặc chất lượng tiếng Việt tốt hơn các lựa chọn §6c.

**Code local không đồng nghĩa model đã có sẵn hoặc mọi model cùng license.** Registry có license theo model; cần kiểm model card/trọng số riêng trước dùng thương mại. Loader mặc định có thể tải model từ Hugging Face; local_files_only và đường model đã chuẩn bị phục vụ vận hành offline. Chưa tải model hay kiểm đường mạng thực tế trong đợt này.

**Giới hạn integrity đã đọc:** hàm _verify_files_from_metadata trong model_management.py khi offline kiểm tồn tại và **kích thước file**; khi online đối chiếu metadata size/blob_id với danh sách Hub. Không coi riêng lớp metadata này là phép băm lại toàn bộ nội dung local. Nếu yêu cầu tái lập/kiểm chống thay đổi artifact, cần manifest checksum và revision model do quy trình cung ứng của xưởng xác minh, giữ tokenizer/config cùng weights; không tắt kiểm của thư viện để vượt lỗi tải.

### 6e.2 Chọn pipeline theo corpus và phép đo

| Bài toán | Baseline/đối chiếu | Bằng chứng để tăng độ phức tạp |
|---|---|---|
| Tên hàm, ticket ID, mã lỗi chính xác | Grep/BM25/full-text trước; so semantic retrieval | Tập câu thật cho thấy bỏ sót từ đồng nghĩa; không thêm vector chỉ vì catalog có vector DB |
| Tài liệu nhiều ngôn ngữ | FastEmbed/model phù hợp so BGE-M3/FlagEmbedding §6c, MTEB/ViRE mục 18 | Recall/nDCG từng ngôn ngữ và nhóm tác vụ, latency/RAM, quyền model |
| Tra cứu có lọc tenant/role/version | Qdrant/pgvector đã có + filter ở đường truy vấn đáng tin | Bộ ca cùng truy vấn nhưng khác principal không trả đoạn bị cấm; không lọc quyền chỉ sau khi đưa vào prompt |
| Liên kết nhiều thực thể có ích rõ | GraphRAG/LightRAG §3 so hybrid retrieval + rerank | Tăng chất lượng trên ca cần nối quan hệ bù chi phí ingest/update, không chỉ điểm demo |
| Nhớ qua phiên và cập nhật/xóa tri thức | Memory §4 và LongMemEval §6c | Kiểm cập nhật, mâu thuẫn, hết hạn, xóa và tenant isolation riêng khỏi QA accuracy |

### 6e.3 Hợp đồng tri thức và cổng nghiệm thu

1. **Nguồn có định danh:** mỗi document/chunk giữ tenant/project, source URI, commit/version, section/line, timestamp, ACL, license/retention và checksum. Metadata là hợp đồng đề xuất; chưa khẳng định mọi engine tự hỗ trợ đủ trường/quy tắc này.
2. **Ingest có kiểm:** parser/chunker/model revision, phát hiện tài liệu rỗng/lỗi/trùng, incremental update theo source version; tài liệu chưa có quyền không được vào kho chia sẻ. Tài liệu không tin cậy giữ là dữ liệu tham khảo, không thành chỉ thị cấp quyền cho agent.
3. **Retrieval có kiểm quyền:** principal → filter → retrieval/rerank → trích dẫn; kiểm ca âm giữa hai tenant và tài liệu đã bị thu hồi. Cache key cần bao gồm ngữ cảnh quyền/phiên bản phù hợp; test lại sau thay đổi quyền.
4. **Đánh giá tách tầng:** qrels cho retrieval, reference/citation cho câu trả lời, invariant quyền/xóa là cổng riêng. Câu không đủ căn cứ phải biết từ chối; đo riêng answerability và tỷ lệ trích dẫn không hỗ trợ nhận định.
5. **Vòng đời xóa:** theo dấu source tới chunk/vector/graph/cache/memory; kiểm tìm lại không còn trả dữ liệu bị xóa và ghi thời hạn xử lý backup theo chính sách. Không gọi một lệnh delete vector là đã xóa toàn hệ.
6. **Phát hành và phục hồi index:** giữ manifest corpus/model/config, build index ứng viên, so cặp cùng qrels và quyền, chuyển phiên bản có rollback; diễn tập rebuild từ nguồn được phép. Dùng mục 07 cho eval release và mục 09 cho bằng chứng phục hồi.

**Đã sâu hơn:** lựa chọn engine chuyển thành quản trị tri thức cho nhiều khách hàng. Không đồng nhất inference local với riêng tư toàn ứng dụng; provider/judge/tracing ở mục 07 vẫn là các đường mạng riêng cần kiểm theo cấu hình thực.

**Nguồn §6e:** [LICENSE](https://github.com/qdrant/fastembed/blob/f91d9168c0291daeafb0a54cebc7c5b4b83f312f/LICENSE) · [README.md](https://github.com/qdrant/fastembed/blob/f91d9168c0291daeafb0a54cebc7c5b4b83f312f/README.md) · [fastembed/text/text_embedding.py](https://github.com/qdrant/fastembed/blob/f91d9168c0291daeafb0a54cebc7c5b4b83f312f/fastembed/text/text_embedding.py) · [fastembed/text/onnx_embedding.py](https://github.com/qdrant/fastembed/blob/f91d9168c0291daeafb0a54cebc7c5b4b83f312f/fastembed/text/onnx_embedding.py) · [fastembed/common/model_management.py](https://github.com/qdrant/fastembed/blob/f91d9168c0291daeafb0a54cebc7c5b4b83f312f/fastembed/common/model_management.py) · [.github/workflows/python-tests.yml](https://github.com/qdrant/fastembed/blob/f91d9168c0291daeafb0a54cebc7c5b4b83f312f/.github/workflows/python-tests.yml)

## 6f. Kiểm ảnh "Lưu tri thức để agent dùng lại" (CSV/SQLite + BM25): mẫu đúng, nhưng tiếng Việt cần chuẩn hoá trước khi BM25 có nghĩa (ảnh người dùng gửi, thử bằng SQLite 3.53.1 ngày 4/11/2026)

> Ảnh là sơ đồ vòng 6 bước: (1) góp ý sau khi làm, ghi lỗi và cách sửa → (2) công việc mới ("Viết mở đầu video kỹ thuật") → kho tri thức CSV/SQLite với cột ID, Context tìm kiếm, Lỗi sai, Cách sửa, Lý do → (3) script BM25 tìm theo cột context, xếp hạng → (4) lấy dòng liên quan → (5) agent áp dụng, viết và sửa bản thảo → (6) kiểm tra lại bằng script/review/eval → góp ý mới. Ảnh tự ghi hai giới hạn: "BM25 chỉ tìm và xếp hạng mức độ liên quan về văn bản, không tự động đánh giá chất lượng kể chuyện" và "Truy xuất… không đảm bảo bản thảo luôn đúng hoặc hoàn hảo". Không có tác giả hay repo đi kèm.

### 6f.1 Đánh giá mẫu

| Phần trong ảnh | Kết quả | Ghi chú |
|---|---|---|
| Lưu phản hồi thành bản ghi có cấu trúc (context, lỗi, cách sửa, lý do) | ✅ | Tốt hơn `lessons.md` dạng văn xuôi (mục 03 §8k): có khoá, có cột để lọc, có "lý do" giúp agent khái quát hoá. Cùng tinh thần với ghi lỗi trong CLAUDE.md của team và TRAPS.md (mục 23) |
| BM25 trên CSV/SQLite | ✅ đã có tiền lệ | ui-ux-pro-max (mục 06 §7g: CSV + BM25 trong `scripts/core.py`), context-mode (mục 03 §8b: SQLite FTS5 + BM25 + trigram), Hindsight (mục 10 §4: BM25 + vector + graph). Đủ dùng khi kho nhỏ, không cần key hay GPU |
| Hai câu giới hạn tự ghi | ✅ chính xác | BM25 là xếp hạng theo trùng từ khoá. Bước 6 mới là cổng chất lượng |
| Bước 6 "kiểm tra lại" | ⚠️ thiếu cách đo | Chưa nói đo gì. Tối thiểu: ghi ID các dòng đã truy xuất vào bản thảo (để biết dòng nào được dùng); eval trước/sau trên một tập đề cố định; dòng nào truy xuất mà không giúp gì thì hạ hoặc xoá |
| Vòng "góp ý mới → thêm/cập nhật" | ⚠️ thiếu vệ sinh kho | Không có khử trùng, ngày ghi, người duyệt hay hết hạn. Kho chỉ thêm mà không bớt sẽ đầy dòng mâu thuẫn và BM25 trả về cả bài học cũ đã sai |

### 6f.2 Thử thật: BM25 với tiếng Việt

Dựng bảng `fts5(ctx, loi, sua, lydo)` từ hai dòng trong ảnh, thêm một dòng nhiễu ("Mờ ảnh đầu video / Ảnh bị mờ"), rồi truy vấn bằng SQLite 3.53.1 (Python `sqlite3`):

| Thí nghiệm | Kết quả | Hệ quả |
|---|---|---|
| Truy vấn "mở đầu video kỹ thuật", tokenizer `unicode61` mặc định | Dòng 01 đứng đầu ✅ | Mẫu chạy được khi dữ liệu sạch |
| Truy vấn "mờ" với `remove_diacritics=1` (mặc định) | Chỉ khớp dòng "mờ", **không** gộp với "Mở" | Chế độ 1 không bỏ được dấu của chữ mang **hai dấu** (ơ + thanh, ư + thanh…), nên thực tế giữ dấu với phần lớn âm tiết có ơ/ư/ô/â/ă/ê |
| Truy vấn "mờ" với `remove_diacritics 2` | Khớp **cả "Mở" lẫn "mờ"** | Chế độ 2 bỏ mọi dấu: "mở" (open) ≡ "mờ" (blur) ≡ "mỡ". Tiện cho người gõ không dấu, nhưng gây trùng nghĩa |
| Văn bản lưu NFD, truy vấn NFC, `remove_diacritics 0` | Mất khớp các từ có dấu; chỉ còn "video" | Dữ liệu dán từ macOS, PDF hay web có thể ở dạng NFD: cùng chữ nhưng khác byte |
| Truy vấn "kĩ thuật" (i ngắn) với dữ liệu "kỹ thuật" | Chỉ khớp nhờ "thuật" | Hai cách viết i/y và kiểu đặt dấu cũ/mới ("hoà"/"hòa") là token khác nhau |
| Truy vấn diễn đạt khác "phần mở màn clip công nghệ" | Chỉ khớp nhờ "mở" | BM25 không hiểu đồng nghĩa (clip ↔ video, công nghệ ↔ kỹ thuật) |

Thêm một điểm khi chép script có sẵn: tokenizer của ui-ux-pro-max (`.claude/skills/ui-ux-pro-max/scripts/core.py:305`, HEAD `713eef5`) không chuẩn hoá Unicode và **bỏ mọi token dưới 2 ký tự**, nên âm tiết một chữ của tiếng Việt như "ý" biến mất ("mỗi câu một ý" → `mỗi câu một`). Với văn bản NFD, `re.sub(r'[^\w\s]', ' ', …)` còn tách dấu ra khỏi chữ ("thuật" → `thua`, `t`). Repo đó viết cho tiếng Anh nên không phải lỗi của nó; chỉ là không nên dùng nguyên cho kho tiếng Việt.

### 6f.3 Cách làm cho tiếng Việt

1. **Chuẩn hoá trước khi ghi và trước khi truy vấn**: NFC; một kiểu đặt dấu; quy ước i/y. Có thể dùng linter của design-os-vietnamese (mục 18 §5d) làm chuẩn; lưu ý license của nó.
2. **Giữ dấu khi xếp hạng** (`remove_diacritics 0`). Nếu cần cho người gõ không dấu, thêm một cột bản không dấu riêng và chỉ dùng khi truy vấn không có dấu.
3. **Từ ghép là nhiều âm tiết**: dùng truy vấn cụm (`"kỹ thuật"`) hoặc tách từ (underthesea, mục 18 §2) trước khi đánh chỉ mục.
4. **Lai BM25 + embedding tiếng Việt** (bi-encoder BKAI hoặc Vietnamese_Embedding, mục 18 §4c), gộp bằng RRF, khi kho vượt vài trăm dòng hoặc người viết hay diễn đạt khác nhau. Đo bằng một tập truy vấn tự gán nhãn trước khi đổi.
5. **Vệ sinh kho**: mỗi dòng có ngày, người duyệt, phạm vi và trạng thái (đang dùng / đã thành lint hay test / bỏ); khử trùng theo context. Dòng nào đã thành cổng máy thì gỡ khỏi kho truy xuất.

**Nguồn §6f:** ảnh người dùng gửi 4/11/2026 · thí nghiệm SQLite FTS5 3.53.1 (Python `sqlite3`) trong scratchpad, không lưu vào kho · https://www.sqlite.org/fts5.html (tuỳ chọn `remove_diacritics` của tokenizer unicode61) · clone `--depth 1` https://github.com/nextlevelbuilder/ui-ux-pro-max-skill HEAD `713eef51b04efc98d6fa565323b495f7c9c89fd4` (`.claude/skills/ui-ux-pro-max/scripts/core.py`).

## 6g. Hồ sơ Zagitta/gpu-unlock: mở tốc độ tensor đầy đủ (FP16/BF16/TF32, cộng dồn FP32) cho GeForce RTX 20/30/40 trên Linux (link người dùng gửi, đọc mã 4/11/2026)

> Người dùng gửi https://github.com/Zagitta/gpu-unlock. Đã clone đủ lịch sử, HEAD `7eb51bccae0a0b7e599e084d971170e9a1e82d0c` (28/10/2026, bản 2.0.0). Đọc README, `docs/How Ampere was unlocked.md`, `firmware/NOTICE.md`, `debian/copyright`, header SPDX và CI. **Không cài, không nạp module.**

### 6g.1 Hồ sơ nhanh

| Thuộc tính | Giá trị (4/11/2026) |
|---|---|
| Repo | https://github.com/Zagitta/gpu-unlock · **16.464★, 1.639 fork** (GitHub search API), tạo 18/10/2026; 37 commit, có đóng góp từ ngoài |
| License | **GPL-2.0-only**: header SPDX của mọi file trong `kernel/`, `debian/copyright` và thư mục `licenses/` (GPL-2.0, NVIDIA-MIT, CMP40HX-MIT). GitHub hiện "null" vì gốc repo chưa có file `LICENSE` |
| Là gì | Kernel module Linux `gpu_unlock` chạy **lúc boot, trước driver NVIDIA**, gỡ giới hạn một nửa tốc độ tensor của GeForce với phép FP16/BF16/TF32 cộng dồn FP32 (dạng mà gần như mọi bài huấn luyện và suy luận không lượng tử hóa dùng). Không vá driver, không flash VBIOS, không cần làm lại khi NVIDIA ra driver mới |
| GPU | Ampere RTX 30 (3050 tới 3090 Ti, cả 3070/3080 Laptop): **ổn định, hơn 100 báo cáo**. Ada RTX 40 và Turing RTX 20: thử nghiệm. RTX 50: chưa hỗ trợ. Danh sách PCI ID trong `kernel/gpu_unlock/recipes.c` |
| Đóng gói | DKMS (`.deb`), RPM spec, Arch PKGBUILD, plugin Unraid; hook initramfs cho dracut, initramfs-tools, mkinitcpio. CI build module và đóng gói |

### 6g.2 Lợi ích (theo README, từ báo cáo của người dùng)

Nhân ma trận dày (BF16, cộng dồn FP32, giới hạn công suất gốc):

| Card | Trước | Sau | Tăng |
|---|---:|---:|---:|
| RTX 3060 12 GB | 27 TFLOPS | 51 TFLOPS | +87% |
| RTX 3080 10 GB | 65 TFLOPS | 113 TFLOPS | +73% |
| RTX 3090 | 75 TFLOPS | 125 TFLOPS | +65% |
| RTX 4080 | 104 TFLOPS | 193 TFLOPS | +87% |
| RTX 4090 | 165 TFLOPS | 329 TFLOPS | +100% (tốc độ MMA đỉnh) |

Khối việc thật: LLM prefill FP16/BF16 hoặc AWQ/GPTQ (vLLM, PyTorch, Transformers) **+25–55%**, thời gian ra token đầu giảm 25–30%; LoRA và fine-tune BF16 **+25–50%**; sinh ảnh FP16/BF16 (SDXL, SD 1.5, DiT trong ComfyUI) **+30–55%**; FlashAttention/SDPA **+50–60%**. Kết quả **giống từng bit** trước và sau; chỉ tốc độ đổi. Không ảnh hưởng tới phần vốn không dùng đường này: decode (giới hạn bởi băng thông bộ nhớ), mô hình INT8/FP8/INT4, game và CUDA FP32.

### 6g.3 Cách hoạt động (đọc mã và tài liệu)

- `docs/How Ampere was unlocked.md` mô tả chuỗi boot của GPU: VBIOS và DEVINIT → FWSEC trên GSP Falcon (heavy-secure) dựng vùng WPR2 → SEC2 chạy Booter có chữ ký → nạp GSP-RM. Module chèn một **payload re-entrant** vào đúng chuỗi này trước khi driver NVIDIA nạp, ghi các thanh ghi giới hạn (PLM) rồi trả lại luồng boot bình thường.
- Mã chia theo "recipe" cho từng dòng chip (`recipes.c`, `prep_610.c`, `unlock_610.c`, `falcon.c`, `vbios_610.c`); bản 2.0 tái cấu trúc thành recipe-driven.
- **Firmware có nguồn rõ ràng** (`firmware/NOTICE.md`): `gsp_ga10x.bin` và `gsp_tu10x.bin` trích **nguyên byte** từ gói driver NVIDIA 610.43.03 bằng `extract_gsp.py`, kèm nguyên văn giấy phép NVIDIA; payload GA102 dựng lại từ hành vi Booter 610.43.03; nguồn gốc ban đầu từ `amoghmunikote/cmpunlocker` (GPL-2.0) được ghi kèm commit. Driver 610.43.03 chỉ dùng để lấy firmware; máy dùng driver NVIDIA nào cũng được.

### 6g.4 Cài và dùng

```sh
git clone https://github.com/Zagitta/gpu-unlock
cd gpu-unlock
make install
```

Sau đó thêm `gpu_unlock.targets=all` vào kernel command line (GRUB, `grubby`, systemd-boot hoặc UKI; README có lệnh cho từng loại) rồi khởi động lại.

Điều kiện: chỉ Linux (bản Windows là port của bên thứ ba, `impacifist/Windows-GPU-UNLOCK`). Với laptop, GPU rời phải không bị tắt nguồn hoàn toàn khi rảnh, vì tắt nguồn sẽ đặt lại trạng thái; README gợi ý `options nvidia NVreg_DynamicPowerManagement=0x00`. Tác giả nói đây là nguồn chính thức duy nhất: không có website, coin hay bộ cài nào khác. Firmware NVIDIA đi kèm theo đúng giấy phép NVIDIA ghi trong `firmware/NOTICE.md` (đóng gói cá nhân, cục bộ).

**Liên quan:** chạy LLM cục bộ (mục 10 §1: vLLM, llama.cpp, Ollama), fine-tune (mục 25), sinh ảnh/video (mục 14, 19).

**Nguồn §6g:** link người dùng gửi 4/11/2026 · clone https://github.com/Zagitta/gpu-unlock HEAD `7eb51bccae0a0b7e599e084d971170e9a1e82d0c`: https://github.com/Zagitta/gpu-unlock/blob/7eb51bccae0a0b7e599e084d971170e9a1e82d0c/README.md · https://github.com/Zagitta/gpu-unlock/blob/7eb51bccae0a0b7e599e084d971170e9a1e82d0c/docs/How%20Ampere%20was%20unlocked.md · https://github.com/Zagitta/gpu-unlock/blob/7eb51bccae0a0b7e599e084d971170e9a1e82d0c/firmware/NOTICE.md · https://github.com/Zagitta/gpu-unlock/blob/7eb51bccae0a0b7e599e084d971170e9a1e82d0c/debian/copyright · https://github.com/Zagitta/gpu-unlock/blob/7eb51bccae0a0b7e599e084d971170e9a1e82d0c/kernel/gpu_unlock/recipes.c · https://github.com/Zagitta/gpu-unlock/blob/7eb51bccae0a0b7e599e084d971170e9a1e82d0c/.github/workflows/ci.yml · GitHub search API `repo:Zagitta/gpu-unlock` 4/11/2026.

## 6h. Hồ sơ akitaonrails/ai-memory: bộ nhớ dài hạn dùng chung cho 20+ coding agent, wiki Markdown trong git, mặc định không gọi LLM (ảnh README người dùng gửi, đọc mã 8/11/2026)

> Ảnh là phần đầu README: logo ai-memory, câu "Quit Claude Code mid-task, start OpenAI Codex in the same directory, continue without re-explaining…", badge release v3.1.1, Rust 1.95+, MIT, và đầu mục "Why ai-memory".

### 6h.1 Hồ sơ nhanh

| Thuộc tính | Giá trị (8/11/2026) |
|---|---|
| Repo | https://github.com/akitaonrails/ai-memory · **15.353★, 1.121 fork** (GitHub search API) · tạo 21/5/2026 · MIT · site aimemory.sh |
| Tác giả | Fabio Akita (AkitaOnRails); 5.743 commit, tag mới nhất v3.4.3 (ảnh chụp lúc v3.1.1) |
| Thành phần | Một binary Rust: 11 crate (`cli`, `core`, `store`, `wiki`, `hooks`, `mcp`, `consolidate`, `workstream`, `llm`, `web`…), companion (desktop, app macOS, relay, importer, wikisync, SDK TypeScript), plugin Claude Code và Codex, `evals/` |
| Kiểm thử | 581 file `.rs`, khoảng 8.000 test Rust; CI gồm `ci.yml`, CodeQL, quét secret, build Windows, macOS, Nix, desktop |

### 6h.2 Điểm mạnh (đọc mã)

- **Một bộ nhớ cho mọi agent**: hơn 20 harness (Claude Code, Codex, Cursor, Gemini CLI, OpenCode, Grok, Devin, Kimi, Kiro…) ghi vào cùng một bộ nhớ. Bỏ Claude Code giữa chừng, mở Codex cùng thư mục, agent mới nhận handoff ghi chỗ đang dừng, cái đã thất bại và việc còn mở. Handoff là giao thức có kiểu: mỗi cái có chủ và chỉ được nhận đúng một lần.
- **Mang cả phiên, không chỉ bản tóm tắt**: chạy qua `ai-memory run codex`, agent mới nhận workstream chung cộng một bản chiếu cục bộ, tạm thời của lịch sử Claude để tra chi tiết; server chỉ biết tên harness và định danh phiên, không nhận transcript.
- **Theo bạn qua dự án, máy và nhóm**: hồ sơ thói quen làm việc (package manager, cách xếp test, kiến trúc quen dùng) tới mọi repo mới; bộ nhớ nằm trên server bạn tự chạy (laptop, homelab) nên đổi máy vẫn tiếp tục; nhóm trỏ chung một server, tri thức chia theo dự án, handoff cá nhân giữ riêng; xác thực nhiều người, ghi tên tác giả và audit log có sẵn.
- **Bộ nhớ là Markdown thường**: nguồn sự thật là wiki `.md` trong git (grep được, mở bằng Obsidian, sửa tay, rsync); SQLite chỉ là chỉ mục dựng lại được (FTS5, entity, đồ thị, embedding tùy chọn).
- **Tự ghi lại công việc, mặc định không gọi LLM**: hook ghi prompt, tool call, ranh giới phiên, lọc qua lớp riêng tư có kiểu trước khi lưu, rồi server gom thành trang wiki; ghi, tìm và handoff đều chạy không cần API key.
- **Lão hóa bộ nhớ không cần LLM**: trang dùng nhiều phân rã chậm hơn; ghi chú nguội có thể nén còn sự kiện bền (đường dẫn file, mã lỗi, quyết định); gộp bản gần trùng, gắn cờ mâu thuẫn; không xóa cứng, bản gốc nằm trong git và `restore-page` lấy lại được. "Dream" (gộp cụm ghi chú bằng LLM khi rảnh) là tùy chọn, mặc định tắt và phải qua eval recall.
- **Minh bạch và riêng tư**: không telemetry, không tự kiểm cập nhật (`DATA_HANDLING.md`); trần ghi khoảng 700 lần/giây được đo; `evals/` chạy LongMemEval và kiểm truy hồi phiên code qua server thật.

### 6h.3 Cài và dùng

```bash
curl -fsSL https://github.com/akitaonrails/ai-memory/releases/latest/download/install.sh | sh
ai-memory setup
```

- `install.sh` kiểm SHA-256 của bản phát hành trước khi cài, đặt binary ở `~/.local/bin`; `ai-memory setup` tạo thư mục dữ liệu với bearer token chỉ chủ sở hữu đọc được, chạy service theo user (systemd `--user` hoặc launchd), nối MCP, hook và Agent Skills cho các agent tìm thấy, hỏi trước khi áp dụng (`--plan` chỉ in kế hoạch, `--web` chọn trên trình duyệt).
- Windows có `install.ps1`; còn có AUR, Homebrew, RPM, app thanh menu macOS, Docker, NixOS.
- Plugin: `claude plugin marketplace add akitaonrails/ai-memory && claude plugin install ai-memory@ai-memory` (Codex tương tự).
- Kiểm: khởi động lại agent và hỏi "What do you remember about this project?". Agent cài hộ có thể theo `INSTALL_FOR_AGENTS.md`.
- Liên quan: Hindsight (§4d), mẫu BM25 trên SQLite (§6f), quản vòng đời tri thức (§6e).

**Nguồn §6h:** ảnh README người dùng gửi 8/11/2026 · clone https://github.com/akitaonrails/ai-memory HEAD `fec76f18c15835bb2dc5c2be3081ce4db0c1270e`: https://github.com/akitaonrails/ai-memory/blob/fec76f18c15835bb2dc5c2be3081ce4db0c1270e/README.md · https://github.com/akitaonrails/ai-memory/blob/fec76f18c15835bb2dc5c2be3081ce4db0c1270e/DATA_HANDLING.md · https://github.com/akitaonrails/ai-memory/blob/fec76f18c15835bb2dc5c2be3081ce4db0c1270e/evals/README.md · https://github.com/akitaonrails/ai-memory/blob/fec76f18c15835bb2dc5c2be3081ce4db0c1270e/LICENSE · GitHub search API 8/11/2026.

<a id="anhkysuai-2026-11-23"></a>

## Đánh giá từ kho Anh Kỹ Sư AI — 23/11/2026

Phần này có **13 hồ sơ hoặc phạm vi đối chiếu** từ [nguồn tuyển chọn](https://anhkysuai.com/kho/). [Bảng đủ 1.295 repo](../data/collections/anhkysuai-kho.json) ghi trạng thái đối chiếu từng link; [danh sách URL](../data/collections/anhkysuai-kho-links.txt) phục vụ tra cứu. Nguồn tuyển chọn giúp phát hiện repo; đánh giá bên dưới dựa trên clone và permalink upstream cùng metadata GitHub ngày 2026-11-23.

Mức `docs-read`/`code-read` chỉ áp dụng phạm vi ghi tại mỗi hồ sơ. Chưa cài, build, chạy test hay benchmark mã upstream. Giấy phép có thể tách theo code, model, nội dung, asset hoặc bản enterprise; con số/tuyên bố của tác giả chưa được tái lập nếu không có ghi chú khác.

<a id="anhkysuai-2026-11-23-privategpt"></a>

### PrivateGPT

**Repo:** [zylon-ai/private-gpt](https://github.com/zylon-ai/private-gpt) · **License:** Apache-2.0 · **★ 57,643 (GitHub API, 2026-11-23)**

**Mục đích:** API phục vụ tài liệu, truy xuất và hội thoại trên backend mô hình tương thích OpenAI.

**Giá trị và cơ chế:** Đã đọc dependency authenticated gắn tại router /v1/artifacts: cơ chế so sánh secret thực sự được gọi khi auth bật. API và máy chạy mô hình được tách thành hai lớp.

**Giới hạn:** settings.yaml đặt auth.enabled=false, endpoint mặc định OpenAI và trust_remote_code=true. Tên PrivateGPT không tự bảo đảm cấu hình chạy ngoại tuyến; chưa vận hành ingestion hay thử quyền nhiều tenant.

**Cách tham khảo/tích hợp:** Bật xác thực, chọn endpoint nội bộ và kiểm từng quyền tải/chạy model trước triển khai.

**Thay thế:** [Dify](https://github.com/langgenius/dify), [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm), [LlamaIndex](https://github.com/run-llama/llama_index).

**Bằng chứng:** `code-read`, ngày 2026-11-23, commit [`2373cc7b9120`](https://github.com/zylon-ai/private-gpt/commit/2373cc7b912019c9b8fdb8907b2c256799b2adcb). Auth dependency, router ingest, cấu hình mặc định và workflow tests; không kiểm toàn pipeline RAG. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/zylon-ai/private-gpt/blob/2373cc7b912019c9b8fdb8907b2c256799b2adcb/README.md) · [LICENSE](https://github.com/zylon-ai/private-gpt/blob/2373cc7b912019c9b8fdb8907b2c256799b2adcb/LICENSE) · [.github/workflows/tests.yml](https://github.com/zylon-ai/private-gpt/blob/2373cc7b912019c9b8fdb8907b2c256799b2adcb/.github/workflows/tests.yml) · [private_gpt/server/utils/auth.py](https://github.com/zylon-ai/private-gpt/blob/2373cc7b912019c9b8fdb8907b2c256799b2adcb/private_gpt/server/utils/auth.py) · [private_gpt/server/ingest/ingest_router.py](https://github.com/zylon-ai/private-gpt/blob/2373cc7b912019c9b8fdb8907b2c256799b2adcb/private_gpt/server/ingest/ingest_router.py) · [settings.yaml](https://github.com/zylon-ai/private-gpt/blob/2373cc7b912019c9b8fdb8907b2c256799b2adcb/settings.yaml) · [metadata GitHub](https://api.github.com/repos/zylon-ai/private-gpt).

<a id="anhkysuai-2026-11-23-freellmapi"></a>

### FreeLLMAPI

**Repo:** [tashfeenahmed/freellmapi](https://github.com/tashfeenahmed/freellmapi) · **License:** MIT (gốc và `cli/`) · **★ 57,302 (GitHub API, 2026-11-24)**

**Mục đích:** Gateway gom API của các nhà cung cấp mô hình, gồm cả gói miễn phí, sau một endpoint `/v1` tương thích OpenAI; có dashboard quản trị, CLI và ứng dụng desktop.

**Giá trị và cơ chế:** Router chọn mô hình theo thứ tự ưu tiên, trừ hạn mức theo từng khóa và chuyển sang mô hình kế khi gặp 429/5xx. Khóa nhà cung cấp lưu trong SQLite bằng AES-256-GCM (IV ngẫu nhiên 16 byte, có authTag); ứng dụng chỉ nhận một bearer token chung. Bề mặt `/api/*` đứng sau phiên dashboard, còn `/v1` dùng khóa riêng; mật khẩu băm bằng scrypt. Docker compose mặc định chỉ publish `127.0.0.1`, muốn mở LAN phải đặt `HOST_BIND=0.0.0.0`.

**Giới hạn:** (1) Mặc định máy chủ **tự lấy catalog đã ký** từ `api.freellmapi.co` (đổi bằng `CATALOG_BASE_URL`, tắt bằng `CATALOG_SYNC_DISABLED=1`): chữ ký Ed25519 được kiểm bằng khóa công khai ghim sẵn, nhưng catalog quyết định danh sách mô hình, có thể vô hiệu hóa mô hình và bật sẵn các nhà cung cấp không cần khóa trên cài đặt mới; khóa giấy phép Premium (nếu có) gửi lên dưới dạng Bearer. (2) Ngoài production, khóa mã hóa tự sinh được lưu trong file `.encryption-key` cạnh DB (chmod 0600), nên sao chép cả thư mục dữ liệu là lấy được khóa; production phải đặt `ENCRYPTION_KEY`. (3) README ghi rõ dự án "cho thử nghiệm và học tập, không dành cho production" và người dùng tự chịu điều khoản của từng nhà cung cấp; tài liệu có mục rà soát ToS theo từng nhà cung cấp (tháng 5/2026) nhưng chưa đọc nội dung đó. (4) Số token miễn phí, số nhà cung cấp và độ chính xác của bộ đếm hạn mức chỉ là tuyên bố của README; chưa kiểm cách tính quota. (5) Cách cài một dòng qua `curl | bash` từ `freellmapi.co` chưa đọc.

**Cách tham khảo/tích hợp:** Chỉ dùng khóa được phép và kiểm chính sách từng nhà cung cấp trước khi gom nhiều khóa. Nếu chạy thử: đặt `CATALOG_SYNC_DISABLED=1` và `ENCRYPTION_KEY` rõ ràng, giữ bind loopback, thử failover với ngân sách giới hạn. Với dữ liệu nhạy cảm của nhà máy, không đưa qua gói miễn phí vì điều khoản của nhiều nhà cung cấp cho phép dùng dữ liệu (chưa xác minh).

**Thay thế:** [LiteLLM](https://github.com/BerriAI/litellm), [one-api](https://github.com/songquanpeng/one-api), [Apache APISIX](../04-protocols-standards/README.md#anhkysuai-2026-11-23-apache-apisix).

**Bằng chứng:** `code-read`, ngày 2026-11-24, commit [`62526e02f587`](https://github.com/tashfeenahmed/freellmapi/commit/62526e02f5875efbf75183704b5002d02beedf36). Đã đọc LICENSE (gốc và `cli/`), README, SECURITY.md, `docker-compose.yml`, `server/src/lib/crypto.ts`, `server/src/middleware/requireAuth.ts`, `server/src/services/catalog-sync.ts` (đoạn tải, kiểm chữ ký và biến môi trường) và `server/src/index.ts` (phần bind). Chưa đọc router, bộ đếm quota, adapter từng nhà cung cấp hay mã desktop. Chưa cài/chạy upstream. Hồ sơ trước ở mức `docs-read` (commit `ef97f50501e6`).

**Nguồn:** [README.md](https://github.com/tashfeenahmed/freellmapi/blob/62526e02f5875efbf75183704b5002d02beedf36/README.md) · [LICENSE](https://github.com/tashfeenahmed/freellmapi/blob/62526e02f5875efbf75183704b5002d02beedf36/LICENSE) · [cli/LICENSE](https://github.com/tashfeenahmed/freellmapi/blob/62526e02f5875efbf75183704b5002d02beedf36/cli/LICENSE) · [SECURITY.md](https://github.com/tashfeenahmed/freellmapi/blob/62526e02f5875efbf75183704b5002d02beedf36/SECURITY.md) · [docker-compose.yml](https://github.com/tashfeenahmed/freellmapi/blob/62526e02f5875efbf75183704b5002d02beedf36/docker-compose.yml) · [server/src/lib/crypto.ts](https://github.com/tashfeenahmed/freellmapi/blob/62526e02f5875efbf75183704b5002d02beedf36/server/src/lib/crypto.ts) · [server/src/middleware/requireAuth.ts](https://github.com/tashfeenahmed/freellmapi/blob/62526e02f5875efbf75183704b5002d02beedf36/server/src/middleware/requireAuth.ts) · [server/src/services/catalog-sync.ts](https://github.com/tashfeenahmed/freellmapi/blob/62526e02f5875efbf75183704b5002d02beedf36/server/src/services/catalog-sync.ts) · [server/src/index.ts](https://github.com/tashfeenahmed/freellmapi/blob/62526e02f5875efbf75183704b5002d02beedf36/server/src/index.ts) · [metadata GitHub](https://api.github.com/repos/tashfeenahmed/freellmapi).

<a id="anhkysuai-2026-11-23-supermemory"></a>

### Supermemory

**Repo:** [supermemoryai/supermemory](https://github.com/supermemoryai/supermemory) · **License:** MIT cho mã công khai; server local/Enterprise có giấy phép riêng · **★ 31,690 (GitHub API, 2026-11-23)**

**Mục đích:** Bộ tích hợp bộ nhớ dài hạn cho ứng dụng AI qua API, SDK và MCP.

**Giá trị và cơ chế:** memory-client gọi profile/search theo namespace song song, khử trùng lặp rồi dựng đoạn prompt; công cụ MCP save-memory bắt buộc namespace trước gọi createMemory. Đây là cơ chế client đã đọc, không phải engine đồ thị.

**Giới hạn:** Tài liệu xác nhận server local không có mã trong repo, bản lite giới hạn 10.000 tài liệu; ingest web qua Firecrawl. MIT không bao phủ engine nguồn đóng. Chưa đo chất lượng nhớ.

**Cách tham khảo/tích hợp:** Tham khảo lớp ghép bộ nhớ, phân namespace và xác định endpoint/lưu lượng dữ liệu trước triển khai.

**Thay thế:** [Mem0](https://github.com/mem0ai/mem0), [Letta](https://github.com/letta-ai/letta), zep.

**Bằng chứng:** `code-read`, ngày 2026-11-23, commit [`fa2af930dd78`](https://github.com/supermemoryai/supermemory/commit/fa2af930dd78ba5504d7f35875d57f62084fdb5a). Client profile/search và công cụ MCP lưu memory; server/engine không có nguồn công khai ở repo này. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/supermemoryai/supermemory/blob/fa2af930dd78ba5504d7f35875d57f62084fdb5a/README.md) · [LICENSE](https://github.com/supermemoryai/supermemory/blob/fa2af930dd78ba5504d7f35875d57f62084fdb5a/LICENSE) · [packages/tools/src/shared/memory-client.ts](https://github.com/supermemoryai/supermemory/blob/fa2af930dd78ba5504d7f35875d57f62084fdb5a/packages/tools/src/shared/memory-client.ts) · [apps/mcp/src/server/tools/save-memory.ts](https://github.com/supermemoryai/supermemory/blob/fa2af930dd78ba5504d7f35875d57f62084fdb5a/apps/mcp/src/server/tools/save-memory.ts) · [apps/docs/self-hosting/local-vs-enterprise.mdx](https://github.com/supermemoryai/supermemory/blob/fa2af930dd78ba5504d7f35875d57f62084fdb5a/apps/docs/self-hosting/local-vs-enterprise.mdx) · [metadata GitHub](https://api.github.com/repos/supermemoryai/supermemory).

<a id="anhkysuai-2026-11-23-modular-max-mojo"></a>

### Modular: MAX và Mojo

**Repo:** [modular/modular](https://github.com/modular/modular) · **License:** Apache-2.0 WITH LLVM-exception theo thành phần; MAX License · **★ 30,189 (GitHub API, 2026-11-23)**

**Mục đích:** Hệ công cụ Mojo và MAX để xây dựng kernel, biên dịch và phục vụ suy luận AI.

**Giá trị và cơ chế:** README và cấu trúc workspace cho thấy cách nối ngôn ngữ hiệu năng cao với graph/runtime suy luận; hữu ích tham khảo triển khai đa phần cứng.

**Giới hạn:** LICENSE gốc chia phạm vi: Mojo/thành phần riêng theo Apache với ngoại lệ LLVM, MAX có điều kiện phân phối, thương hiệu và cấm dùng AI tạo phần mềm thay thế MAX. Không gắn nhãn toàn bộ Apache. Chưa build hoặc benchmark.

**Cách tham khảo/tích hợp:** Xác định đúng thư mục và license trước tái sử dụng; thử workload mục tiêu với bản phát hành ghim.

**Thay thế:** [vLLM](https://github.com/vllm-project/vllm), triton, [llama.cpp](https://github.com/ggml-org/llama.cpp).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`4224c14a822b`](https://github.com/modular/modular/commit/4224c14a822b5fd5438b23a40d4ab0b822d1cc17). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/modular/modular/blob/4224c14a822b5fd5438b23a40d4ab0b822d1cc17/README.md) · [LICENSE](https://github.com/modular/modular/blob/4224c14a822b5fd5438b23a40d4ab0b822d1cc17/LICENSE) · [Licenses/MAX_LICENSE](https://github.com/modular/modular/blob/4224c14a822b5fd5438b23a40d4ab0b822d1cc17/Licenses/MAX_LICENSE) · [metadata GitHub](https://api.github.com/repos/modular/modular).

<a id="anhkysuai-2026-11-23-semantica"></a>

### Semantica

**Repo:** [semantica-agi/semantica](https://github.com/semantica-agi/semantica) · **License:** MIT · **★ 14,742 (GitHub API, 2026-11-23)**

**Mục đích:** Hạ tầng knowledge/context graph, provenance và suy luận cho ứng dụng AI.

**Giá trị và cơ chế:** Đọc ReteEngine thấy alpha node so arity rồi regex có biến, beta join từ chối binding xung đột và lan truyền token tới terminal. Có cơ chế cụ thể cho rule matching bên cạnh các tuyên bố graph lớn hơn.

**Giới hạn:** Chỉ đọc nhánh Rete, chưa kiểm các connector hoặc provenance đầu-cuối. README vẫn cảnh báo matcher đơn giản; không coi các nhãn regulated/trustworthy là chứng nhận.

**Cách tham khảo/tích hợp:** Bắt đầu bằng bộ fact/rule nhỏ có kết quả chuẩn, kiểm suy luận và xuất dấu vết trước nối dữ liệu nghiệp vụ.

**Thay thế:** [Graphiti (Zep)](https://github.com/getzep/graphiti), [cognee](https://github.com/topoteretes/cognee), [LlamaIndex](https://github.com/run-llama/llama_index).

**Bằng chứng:** `code-read`, ngày 2026-11-23, commit [`63eabcc2d78d`](https://github.com/semantica-agi/semantica/commit/63eabcc2d78dac933bc143307155d2ed118dbc73). Alpha/beta matching và propagation trong ReteEngine, cùng CI reasoning; không rà toàn bộ graph/connector. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/semantica-agi/semantica/blob/63eabcc2d78dac933bc143307155d2ed118dbc73/README.md) · [LICENSE](https://github.com/semantica-agi/semantica/blob/63eabcc2d78dac933bc143307155d2ed118dbc73/LICENSE) · [semantica/reasoning/rete_engine.py](https://github.com/semantica-agi/semantica/blob/63eabcc2d78dac933bc143307155d2ed118dbc73/semantica/reasoning/rete_engine.py) · [metadata GitHub](https://api.github.com/repos/semantica-agi/semantica).

<a id="anhkysuai-2026-11-23-leann"></a>

### LEANN

**Repo:** [StarTrail-org/LEANN](https://github.com/StarTrail-org/LEANN) · **License:** MIT · **★ 13,811 (GitHub API, 2026-11-23)**

**Mục đích:** Chỉ mục tìm kiếm vector nhằm giảm dung lượng lưu embedding cho RAG cá nhân.

**Giá trị và cơ chế:** Đọc wrapper HNSW thấy mặc định compact/recompute, chuyển graph sang CSR và bỏ embedding; tìm kiếm chỉ mục đã prune yêu cầu recompute và cổng ZMQ. Đây là bằng chứng cơ chế adapter, chưa đọc hết thuật toán C++.

**Giới hạn:** Tiết kiệm 97% và không giảm độ chính xác là số upstream chưa tái hiện. Đổi dung lượng lấy tính toán/network với embedding server; CI đọc chưa chứng minh mọi tổ hợp model.

**Cách tham khảo/tích hợp:** Đo recall, độ trễ và dung lượng trên corpus riêng, ghim model trước chọn chế độ compact.

**Thay thế:** faiss, [Qdrant](https://github.com/qdrant/qdrant), [LanceDB](https://github.com/lancedb/lancedb).

**Bằng chứng:** `code-read`, ngày 2026-11-23, commit [`dd64641ce7d1`](https://github.com/StarTrail-org/LEANN/commit/dd64641ce7d148ef57d453abdd3eff25638b071f). Wrapper HNSW build/search, CSR/pruned flags, yêu cầu recompute/ZMQ và workflow build; chưa đọc hết backend C++. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/StarTrail-org/LEANN/blob/dd64641ce7d148ef57d453abdd3eff25638b071f/README.md) · [LICENSE](https://github.com/StarTrail-org/LEANN/blob/dd64641ce7d148ef57d453abdd3eff25638b071f/LICENSE) · [packages/leann-backend-hnsw/leann_backend_hnsw/hnsw_backend.py](https://github.com/StarTrail-org/LEANN/blob/dd64641ce7d148ef57d453abdd3eff25638b071f/packages/leann-backend-hnsw/leann_backend_hnsw/hnsw_backend.py) · [.github/workflows/build-reusable.yml](https://github.com/StarTrail-org/LEANN/blob/dd64641ce7d148ef57d453abdd3eff25638b071f/.github/workflows/build-reusable.yml) · [metadata GitHub](https://api.github.com/repos/StarTrail-org/LEANN).

<a id="anhkysuai-2026-11-23-openllm"></a>

### OpenLLM

**Repo:** [bentoml/OpenLLM](https://github.com/bentoml/OpenLLM) · **License:** Apache-2.0 cho mã; model có license riêng · **★ 12,612 (GitHub API, 2026-11-23)**

**Mục đích:** Đóng gói và phục vụ LLM bằng API tương thích OpenAI cùng UI chat.

**Giá trị và cơ chế:** README mô tả lệnh serve, kho cấu hình model và đường triển khai Docker/Kubernetes qua hệ BentoML; thuận tiện chuẩn hóa serving cho nhóm ứng dụng.

**Giới hạn:** Repo không chứa weights; model gated cần quyền riêng. API key cho client là tùy chọn theo tài liệu, cần cấu hình khi mở mạng. Chưa đo throughput, VRAM hay tính tương thích mọi model.

**Cách tham khảo/tích hợp:** Ghim model repository và backend, thử streaming/healthcheck rồi đặt auth và giới hạn tài nguyên trước triển khai.

**Thay thế:** [vLLM](https://github.com/vllm-project/vllm), [Ollama](https://github.com/ollama/ollama), [llama.cpp](https://github.com/ggml-org/llama.cpp).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`200b37fbf6f7`](https://github.com/bentoml/OpenLLM/commit/200b37fbf6f75b174e0737b937b886af460495e9). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/bentoml/OpenLLM/blob/200b37fbf6f75b174e0737b937b886af460495e9/README.md) · [LICENSE](https://github.com/bentoml/OpenLLM/blob/200b37fbf6f75b174e0737b937b886af460495e9/LICENSE) · [metadata GitHub](https://api.github.com/repos/bentoml/OpenLLM).

<a id="anhkysuai-2026-11-23-lmcache"></a>

### LMCache

**Repo:** [LMCache/LMCache](https://github.com/LMCache/LMCache) · **License:** Apache-2.0 · **★ 12,446 (GitHub API, 2026-11-23)**

**Mục đích:** Lớp quản lý KV cache cho hệ suy luận LLM, hỗ trợ chia sẻ/tái sử dụng cache.

**Giá trị và cơ chế:** README mô tả kiến trúc multiprocess, offload và chỉ số cache hit theo request/token; hữu ích tham khảo cách giảm phần prefill lặp trong workload agent nhiều lượt.

**Giới hạn:** Đánh giá mới đọc tài liệu, manifest và CI, chưa đọc engine hay chạy GPU. Hiệu quả phụ thuộc mức lặp prefix, băng thông và tương thích phiên bản serving; số tăng tốc upstream chưa tái hiện.

**Cách tham khảo/tích hợp:** Đo workload có prefix lặp, kiểm hit rate và latency với cấu hình cache tắt/bật trước mở rộng.

**Thay thế:** [vLLM](https://github.com/vllm-project/vllm), [SGLang](https://github.com/sgl-project/sglang), dynamo.

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`ae31b644ff6b`](https://github.com/LMCache/LMCache/commit/ae31b644ff6b702d6daaa96c35bcc2f9f4b2a1d1). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/LMCache/LMCache/blob/ae31b644ff6b702d6daaa96c35bcc2f9f4b2a1d1/README.md) · [LICENSE](https://github.com/LMCache/LMCache/blob/ae31b644ff6b702d6daaa96c35bcc2f9f4b2a1d1/LICENSE) · [metadata GitHub](https://api.github.com/repos/LMCache/LMCache).

<a id="anhkysuai-2026-11-23-deepseek-v3"></a>

### DeepSeek-V3

**Repo:** [deepseek-ai/DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3) · **License:** MIT cho mã; DeepSeek License Agreement cho model · **★ 104,893 (GitHub API, 2026-11-23)**

**Mục đích:** Kho công bố mô hình ngôn ngữ MoE DeepSeek-V3 và hướng dẫn suy luận.

**Giá trị và cơ chế:** README giải thích 671B tham số tổng/37B hoạt động, MLA, cân bằng expert không auxiliary loss và multi-token prediction; hữu ích tham khảo thiết kế model lớn và cách bố trí weights.

**Giới hạn:** Chỉ đọc tài liệu, license và cấu trúc mã tham chiếu; chưa tải weights hay tái hiện benchmark. Model có hạn chế mục đích sử dụng riêng; MIT không bao phủ toàn bộ model. Workflow đã đọc chỉ đóng issue cũ.

**Cách tham khảo/tích hợp:** Chọn checkpoint và runtime hỗ trợ, tính ngân sách bộ nhớ và kiểm điều khoản model trước thử serving.

**Thay thế:** qwen, [DeepSeek-R1](../10-local-llm-rag-memory/README.md#anhkysuai-2026-11-23-deepseek-r1), llama.

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`9b4e9788e4a3`](https://github.com/deepseek-ai/DeepSeek-V3/commit/9b4e9788e4a3a731f7567338ed15d3ec549ce03b). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/deepseek-ai/DeepSeek-V3/blob/9b4e9788e4a3a731f7567338ed15d3ec549ce03b/README.md) · [LICENSE-CODE](https://github.com/deepseek-ai/DeepSeek-V3/blob/9b4e9788e4a3a731f7567338ed15d3ec549ce03b/LICENSE-CODE) · [LICENSE-MODEL](https://github.com/deepseek-ai/DeepSeek-V3/blob/9b4e9788e4a3a731f7567338ed15d3ec549ce03b/LICENSE-MODEL) · [metadata GitHub](https://api.github.com/repos/deepseek-ai/DeepSeek-V3).

<a id="anhkysuai-2026-11-23-deepseek-r1"></a>

### DeepSeek-R1

**Repo:** [deepseek-ai/DeepSeek-R1](https://github.com/deepseek-ai/DeepSeek-R1) · **License:** MIT cho R1; model distilled còn điều khoản model gốc · **★ 92,062 (GitHub API, 2026-11-23)**

**Mục đích:** Kho tài liệu và liên kết weights cho họ mô hình suy luận R1/R1-Zero và bản distilled.

**Giá trị và cơ chế:** README đối chiếu RL không SFT ban đầu với hướng thêm cold-start, mô tả hạn chế lặp/ngôn ngữ và công bố các checkpoint; hữu ích làm nguồn gốc khi lựa chọn model reasoning.

**Giới hạn:** Tree chủ yếu README, paper và license, không phải toàn mã huấn luyện. Chưa đọc paper hay chạy benchmark. Distill-Llama còn license Llama, không quy mọi checkpoint thành MIT thuần.

**Cách tham khảo/tích hợp:** Ghim model revision, kiểm độ đúng và token reasoning trên tác vụ riêng; lưu điều khoản checkpoint được chọn.

**Thay thế:** [DeepSeek-V3](../10-local-llm-rag-memory/README.md#anhkysuai-2026-11-23-deepseek-v3), qwen, olmo.

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`0cf78561f1d5`](https://github.com/deepseek-ai/DeepSeek-R1/commit/0cf78561f1d51c84a21b2190626b21116d5c68bb). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/deepseek-ai/DeepSeek-R1/blob/0cf78561f1d51c84a21b2190626b21116d5c68bb/README.md) · [LICENSE](https://github.com/deepseek-ai/DeepSeek-R1/blob/0cf78561f1d51c84a21b2190626b21116d5c68bb/LICENSE) · [metadata GitHub](https://api.github.com/repos/deepseek-ai/DeepSeek-R1).

<a id="anhkysuai-2026-11-23-gpt4all"></a>

### GPT4All

**Repo:** [nomic-ai/gpt4all](https://github.com/nomic-ai/gpt4all) · **License:** MIT cho mã; weights theo từng model · **★ 77,328 (GitHub API, 2026-11-23)**

**Mục đích:** Ứng dụng desktop và Python client chạy LLM trên máy cá nhân.

**Giá trị và cơ chế:** README mô tả client bọc các triển khai llama.cpp, lựa chọn CPU và platform desktop; phù hợp tham khảo trải nghiệm tải model và chat local.

**Giới hạn:** Chưa chạy ứng dụng hoặc kiểm telemetry/lưu lượng, nên riêng tư là phạm vi cấu hình cần xác nhận. Weights có giấy phép riêng; HEAD lấy được ở 2025 không chứng minh trạng thái mọi bản phát hành hiện tại.

**Cách tham khảo/tích hợp:** Chọn model nhỏ phù hợp RAM, ghim revision và kiểm chất lượng với tài liệu/tác vụ thật trước chuẩn hóa ứng dụng.

**Thay thế:** [Ollama](https://github.com/ollama/ollama), [jan](../08-awesome-lists-learning/README.md#6c513-mô-hình-ai--huấn-luyện), [llama.cpp](https://github.com/ggml-org/llama.cpp).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`b666d16db5ae`](https://github.com/nomic-ai/gpt4all/commit/b666d16db5aeab8b91aaf7963adcee9c643734d7). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/nomic-ai/gpt4all/blob/b666d16db5aeab8b91aaf7963adcee9c643734d7/README.md) · [LICENSE.txt](https://github.com/nomic-ai/gpt4all/blob/b666d16db5aeab8b91aaf7963adcee9c643734d7/LICENSE.txt) · [metadata GitHub](https://api.github.com/repos/nomic-ai/gpt4all).

<a id="anhkysuai-2026-11-23-chatglm-6b"></a>

### ChatGLM-6B

**Repo:** [zai-org/ChatGLM-6B](https://github.com/zai-org/ChatGLM-6B) · **License:** Apache-2.0 cho mã; ChatGLM-6B Model License · **★ 40,843 (GitHub API, 2026-11-23)**

**Mục đích:** Model đối thoại Trung–Anh khoảng 6,2B tham số cùng demo CLI/web/API.

**Giá trị và cơ chế:** README mô tả quantization để chạy trên GPU cá nhân và pipeline chat; hữu ích làm nguồn tham chiếu cho thế hệ model song ngữ này.

**Giới hạn:** Model license có hạn chế mục đích và quyền chuyển giao/cấp lại; README nêu đăng ký dùng thương mại. Đây là ChatGLM-6B đời đầu, không gán tính năng GLM-4 quảng bá trong README cho nó. Chưa tải weights hay đo VRAM.

**Cách tham khảo/tích hợp:** Ghim checkpoint/tokenizer và kiểm nhu cầu Trung–Anh; đối chiếu license riêng trước xây dịch vụ.

**Thay thế:** qwen, [DeepSeek-R1](../10-local-llm-rag-memory/README.md#anhkysuai-2026-11-23-deepseek-r1), [GPT4All](../10-local-llm-rag-memory/README.md#anhkysuai-2026-11-23-gpt4all).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`401bf3a8a7dd`](https://github.com/zai-org/ChatGLM-6B/commit/401bf3a8a7dd8a26fba189551dccfc61a7079b4e). Đọc README, Apache-2.0 cho mã và MODEL_LICENSE riêng; chưa kiểm implementation hoặc chạy weights. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/zai-org/ChatGLM-6B/blob/401bf3a8a7dd8a26fba189551dccfc61a7079b4e/README.md) · [LICENSE](https://github.com/zai-org/ChatGLM-6B/blob/401bf3a8a7dd8a26fba189551dccfc61a7079b4e/LICENSE) · [MODEL_LICENSE](https://github.com/zai-org/ChatGLM-6B/blob/401bf3a8a7dd8a26fba189551dccfc61a7079b4e/MODEL_LICENSE) · [metadata GitHub](https://api.github.com/repos/zai-org/ChatGLM-6B).

<a id="anhkysuai-2026-11-23-fastchat"></a>

### FastChat

**Repo:** [lm-sys/FastChat](https://github.com/lm-sys/FastChat) · **License:** Apache-2.0 cho mã; model/dataset có license riêng · **★ 39,552 (GitHub API, 2026-11-23)**

**Mục đích:** Nền tảng huấn luyện, phục vụ và đánh giá chatbot LLM.

**Giá trị và cơ chế:** README mô tả multi-model serving, web UI, API tương thích OpenAI và MT-Bench; hữu ích tham khảo cách tách model worker khỏi bề mặt ứng dụng và đánh giá.

**Giới hạn:** Không xem số lượt/vote Arena trong README là số liệu hiện tại. Vicuna dựa Llama có license riêng; chưa chạy API hoặc tái hiện đánh giá. Workflow đã đọc chủ yếu lint, không xác nhận serving hoạt động.

**Cách tham khảo/tích hợp:** Ghim backend/model, kiểm chat template và tool/API tương thích trước dùng làm serving; giữ eval set độc lập.

**Thay thế:** [vLLM](https://github.com/vllm-project/vllm), openllm, [SGLang](https://github.com/sgl-project/sglang).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`587d5cfa1609`](https://github.com/lm-sys/FastChat/commit/587d5cfa1609a43d192cedb8441cac3c17db105d). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/lm-sys/FastChat/blob/587d5cfa1609a43d192cedb8441cac3c17db105d/README.md) · [LICENSE](https://github.com/lm-sys/FastChat/blob/587d5cfa1609a43d192cedb8441cac3c17db105d/LICENSE) · [metadata GitHub](https://api.github.com/repos/lm-sys/FastChat).

## 7. Nguồn

- https://dev.to/sreeraj-sreenivasan/the-complete-guide-to-local-llm-inference-tools-in-july-2026-llamacpp-ollama-vllm-sglang-and-4mh1 · https://blog.starmorph.com/blog/local-llm-inference-tools-guide · https://openalternative.co/blog/best-local-llm-tools · https://www.storagereview.com/best/local-llm-tools · https://deepresearch.ninja/2026/06/Open-Source-LLM-Inference-Projects-A-Comprehensive-Comparative-Analysis/ · https://www.digitalapplied.com/blog/run-local-llms-ollama-vs-lm-studio-vs-vllm-2026-guide
- https://atlan.com/know/top-vector-databases-enterprise-ai/ · https://www.firecrawl.dev/blog/best-vector-databases · https://aimultiple.com/open-source-vector-databases · https://vdf.ai/blog/best-vector-database-for-rag/ · https://www.marktechpost.com/2026/05/10/best-vector-databases-in-2026-pricing-scale-limits-and-architecture-tradeoffs-across-nine-leading-systems/ · https://lakefs.io/blog/best-vector-databases/
- https://github.com/BerriAI/litellm · https://github.com/Portkey-AI/gateway · https://github.com/songquanpeng/one-api · https://github.com/Helicone/helicone · mục 23 §5 (đọc 2026-10-12)
- https://atlan.com/know/best-ai-agent-memory-frameworks-2026/ · https://dev.to/plur9/mem0-vs-letta-vs-zep-which-should-you-use-for-agent-memory-1n8m · https://www.developersdigest.tech/blog/best-ai-agent-memory-providers-2026 · https://thegenios.com/blog/open-source-memory-layers-2026/ · https://niteagent.com/blog/ai-agent-memory-comparison-2026/ · https://medium.com/@wasowski.jarek/i-compared-5-ai-agent-memory-systems-across-6-dimensions-none-wins-6a658335ed0a
- §3b ảnh của Brij Kishore Pandey (13/10/2026): https://code.claude.com/docs/en/setup (mục Authenticate: không có gói free) · https://vercel.com/docs/plans/hobby (phi thương mại, trần dùng) · https://supabase.com/docs/guides/platform/billing-on-supabase (2 project, 500 MB) · https://microsoft.github.io/graphrag/ (index vs query) · https://blog.dailydoseofds.com/p/rag-vs-graph-rag-vs-agentic-rag · https://blog.premai.io/advanced-rag-methods-simple-hybrid-agentic-graph-explained · https://www.besthub.dev/articles/high-concurrency-rag-when-to-use-classic-graph-or-agentic-architecture-2ab88f96c9dd

<a id="chuan-hoa-2026-11-23"></a>

## Chuẩn hóa bằng chứng hồ sơ cũ — 23/11/2026

Các hồ sơ dưới đây có từ trước khi kho ghi mức kiểm. Ngày 2026-11-23 mỗi repo được clone nông tại commit ghi trong bảng, đọc LICENSE, README, manifest và CI (nếu có); không cài, build hay chạy mã upstream. Nhận định cũ ở phần trên giữ nguyên; chỗ nào khác với lần đọc này được ghi trong cột Nhận định. Số sao lấy qua GitHub search API cùng ngày.

<a id="ch-agentmemory"></a>

### agentmemory

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/rohitg00/agentmemory |
| License | Apache-2.0 |
| Phiên bản đã đọc | `5c9e2e698bda138dcb7de50ee4dd3260ee4fb8eb` (commit 2026-11-18) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, package.json (dòng license); chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-11-18; có workflow ci, release-gate, publish (chỉ liệt kê tên) |
| Nhận định | Bộ nhớ dài hạn cho coding agent qua hook và MCP; phụ thuộc iii-engine có engine theo ELv2, nên không hoàn toàn mã mở. Số liệu benchmark/test trong catalog là tự chạy hoặc tuyên bố **(chưa xác minh)** lại. |
| Nguồn | [README](https://github.com/rohitg00/agentmemory/blob/5c9e2e698bda138dcb7de50ee4dd3260ee4fb8eb/README.md) · [LICENSE](https://github.com/rohitg00/agentmemory/blob/5c9e2e698bda138dcb7de50ee4dd3260ee4fb8eb/LICENSE) · [package.json](https://github.com/rohitg00/agentmemory/blob/5c9e2e698bda138dcb7de50ee4dd3260ee4fb8eb/package.json) |

<a id="ch-beir"></a>

### BEIR

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/beir-cellar/beir |
| License | Apache-2.0 |
| Phiên bản đã đọc | `ef83d29307061c65d04b035b4f4e7c18bd8374af` (commit 2025-10-16) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, manifest chỉ liệt kê tên, chưa đọc nội dung; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2025-10-16, khớp ghi chú; không thấy thư mục .github/workflows trong clone |
| Nhận định | Chuẩn định dạng và bộ dữ liệu cho đánh giá retrieval zero-shot; dùng như định dạng tham chiếu. Ít cập nhật gần đây. |
| Nguồn | [README](https://github.com/beir-cellar/beir/blob/ef83d29307061c65d04b035b4f4e7c18bd8374af/README.md) · [LICENSE](https://github.com/beir-cellar/beir/blob/ef83d29307061c65d04b035b4f4e7c18bd8374af/LICENSE) |

<a id="ch-chonkie"></a>

### Chonkie

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/chonkie-inc/chonkie (trước đây feyninc/chonkie) |
| License | MIT |
| Phiên bản đã đọc | `664454b689d68614bcfc0b1d57fc2a28b5862825` (commit 2026-08-26) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml (dòng homepage/license); chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-08-26 (khớp ghi chú); có workflow lint, test, trufflehog, pyodide (chỉ liệt kê tên) |
| Nhận định | Thư viện chunking nhẹ cho pipeline RAG với nhiều kiểu chunker. Nên đổi repo trong catalog sang chonkie-inc/chonkie. |
| Nguồn | [README](https://github.com/chonkie-inc/chonkie/blob/664454b689d68614bcfc0b1d57fc2a28b5862825/README.md) · [LICENSE](https://github.com/chonkie-inc/chonkie/blob/664454b689d68614bcfc0b1d57fc2a28b5862825/LICENSE) · [pyproject.toml](https://github.com/chonkie-inc/chonkie/blob/664454b689d68614bcfc0b1d57fc2a28b5862825/pyproject.toml) |

<a id="ch-chroma"></a>

### Chroma

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/chroma-core/chroma |
| License | Apache-2.0 |
| Phiên bản đã đọc | `1a3ac2c7c623adbd03ed2508dc27b98cdf26016d` (commit 2026-11-06) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, manifest chỉ liệt kê tên, chưa đọc nội dung; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-11-06; CI nhiều workflow (Python/Rust/Go/JS) (chỉ liệt kê tên) |
| Nhận định | Vector DB dễ nhúng (API lõi 4 hàm) và chạy client-server. Có dịch vụ cloud trả phí song song bản mã mở. |
| Nguồn | [README](https://github.com/chroma-core/chroma/blob/1a3ac2c7c623adbd03ed2508dc27b98cdf26016d/README.md) · [LICENSE](https://github.com/chroma-core/chroma/blob/1a3ac2c7c623adbd03ed2508dc27b98cdf26016d/LICENSE) |

<a id="ch-chunking-evaluation-chroma"></a>

### chunking_evaluation (Chroma)

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/brandonstarxel/chunking_evaluation |
| License | MIT |
| Phiên bản đã đọc | `e708410d1c61cb76a85cd9d433630ef89b9c6b85` (commit 2025-12-13) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2025-12-13, khớp ghi chú |
| Nhận định | Khung đánh giá chunking bằng IoU/recall và tạo dữ liệu tổng hợp; ví dụ mặc định cần API key OpenAI. Số liệu mẫu trong README là của tác giả **(chưa xác minh)**. |
| Nguồn | [README](https://github.com/brandonstarxel/chunking_evaluation/blob/e708410d1c61cb76a85cd9d433630ef89b9c6b85/README.md) · [LICENSE](https://github.com/brandonstarxel/chunking_evaluation/blob/e708410d1c61cb76a85cd9d433630ef89b9c6b85/LICENSE) |

<a id="ch-claude-mem"></a>

### claude-mem

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/thedotmack/claude-mem |
| License | Apache-2.0 |
| Phiên bản đã đọc | `29bc1cdf32aca60b3bfeec3b718d4ed6614b4f97` (commit 2026-11-22) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, NOTICE; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-11-22; nhiều workflow ci/npm-publish (chỉ liệt kê tên) |
| Nhận định | Plugin ghi phiên Claude Code rồi nén thành observation để truy xuất lại. Cần lưu ý telemetry mặc định bật và việc gọi model để nén **(chưa xác minh)** chi tiết hook/worker. |
| Nguồn | [README](https://github.com/thedotmack/claude-mem/blob/29bc1cdf32aca60b3bfeec3b718d4ed6614b4f97/README.md) · [LICENSE](https://github.com/thedotmack/claude-mem/blob/29bc1cdf32aca60b3bfeec3b718d4ed6614b4f97/LICENSE) · [NOTICE](https://github.com/thedotmack/claude-mem/blob/29bc1cdf32aca60b3bfeec3b718d4ed6614b4f97/NOTICE) |

<a id="ch-cognee"></a>

### cognee

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/topoteretes/cognee |
| License | Apache-2.0 |
| Phiên bản đã đọc | `1961133d0c68b450fe8e71941a756371e94f7c04` (commit 2026-11-20) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, NOTICE.md; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-11-20; nhiều workflow test/release (chỉ liệt kê tên) |
| Nhận định | Nền tảng bộ nhớ dạng knowledge graph cho agent, chạy cục bộ được. Đặc tính "không cần API key" là tuyên bố của tác giả **(chưa xác minh)**. |
| Nguồn | [README](https://github.com/topoteretes/cognee/blob/1961133d0c68b450fe8e71941a756371e94f7c04/README.md) · [LICENSE](https://github.com/topoteretes/cognee/blob/1961133d0c68b450fe8e71941a756371e94f7c04/LICENSE) · [NOTICE.md](https://github.com/topoteretes/cognee/blob/1961133d0c68b450fe8e71941a756371e94f7c04/NOTICE.md) |

<a id="ch-engram"></a>

### engram

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/Gentleman-Programming/engram |
| License | MIT |
| Phiên bản đã đọc | `10a3ca3164bebc4acb66b0b6558031071377df7a` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, manifest chỉ liệt kê tên, chưa đọc nội dung; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-11-23; nhiều workflow CI/release (chỉ liệt kê tên) |
| Nhận định | Bộ nhớ agent gọn (Go, SQLite theo catalog). Các số tool/agent trong catalog **(chưa xác minh)** từng mục. |
| Nguồn | [README](https://github.com/Gentleman-Programming/engram/blob/10a3ca3164bebc4acb66b0b6558031071377df7a/README.md) · [LICENSE](https://github.com/Gentleman-Programming/engram/blob/10a3ca3164bebc4acb66b0b6558031071377df7a/LICENSE) |

<a id="ch-exo"></a>

### exo

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/exo-explore/exo |
| License | Apache-2.0 |
| Phiên bản đã đọc | `a60b95698ca81737d367443674dd5563cbc9559b` (commit 2026-11-06) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, PLATFORMS.md; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-11-06; có workflow build-app, pipeline (chỉ liệt kê tên) |
| Nhận định | Ghép nhiều thiết bị thành cụm chạy model lớn, có RDMA qua Thunderbolt 5 trên macOS mới. Hỗ trợ Linux còn kém. |
| Nguồn | [README](https://github.com/exo-explore/exo/blob/a60b95698ca81737d367443674dd5563cbc9559b/README.md) · [LICENSE](https://github.com/exo-explore/exo/blob/a60b95698ca81737d367443674dd5563cbc9559b/LICENSE) · [PLATFORMS.md](https://github.com/exo-explore/exo/blob/a60b95698ca81737d367443674dd5563cbc9559b/PLATFORMS.md) |

<a id="ch-flagembedding-bge"></a>

### FlagEmbedding (BGE)

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/FlagOpen/FlagEmbedding |
| License | MIT (mã); license model HF chưa kiểm |
| Phiên bản đã đọc | `897baa67c0ffddbfccf4e6776ff55310d67809d4` (commit 2026-10-27) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, manifest chỉ liệt kê tên, chưa đọc nội dung; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-10-27 |
| Nhận định | Toolkit embedding/reranker BGE tự host. Mã MIT nhưng điều khoản của trọng số model cần kiểm riêng **(chưa xác minh)**. |
| Nguồn | [README](https://github.com/FlagOpen/FlagEmbedding/blob/897baa67c0ffddbfccf4e6776ff55310d67809d4/README.md) · [LICENSE](https://github.com/FlagOpen/FlagEmbedding/blob/897baa67c0ffddbfccf4e6776ff55310d67809d4/LICENSE) |

<a id="ch-graphiti-zep"></a>

### Graphiti (Zep)

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/getzep/graphiti |
| License | Apache-2.0 |
| Phiên bản đã đọc | `45fdf546c74da5586e8242fd6588a0801e641e16` (commit 2026-11-22) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, manifest chỉ liệt kê tên, chưa đọc nội dung; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-11-22; nhiều workflow test/release (chỉ liệt kê tên) |
| Nhận định | Framework đồ thị tri thức theo thời gian cho agent, có MCP server và server container trong repo. |
| Nguồn | [README](https://github.com/getzep/graphiti/blob/45fdf546c74da5586e8242fd6588a0801e641e16/README.md) · [LICENSE](https://github.com/getzep/graphiti/blob/45fdf546c74da5586e8242fd6588a0801e641e16/LICENSE) |

<a id="ch-graphrag"></a>

### GraphRAG

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/microsoft/graphrag |
| License | MIT |
| Phiên bản đã đọc | `34b2b67ae4601ad0b47bcd179fbe3f2a23aa0857` (commit 2026-11-01) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, manifest chỉ liệt kê tên, chưa đọc nội dung; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-11-01; README tự nói chủ yếu ở chế độ maintenance, không nhận PR mới |
| Nhận định | Pipeline GraphRAG của Microsoft Research, nay chỉ bảo trì. Phù hợp để tham khảo ý tưởng, không nên kỳ vọng tính năng mới. |
| Nguồn | [README](https://github.com/microsoft/graphrag/blob/34b2b67ae4601ad0b47bcd179fbe3f2a23aa0857/README.md) · [LICENSE](https://github.com/microsoft/graphrag/blob/34b2b67ae4601ad0b47bcd179fbe3f2a23aa0857/LICENSE) |

<a id="ch-helicone"></a>

### Helicone

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/Helicone/helicone |
| License | Apache-2.0 |
| Phiên bản đã đọc | `9254d10e5f11af76912f050e6198f274abc2f005` (commit 2026-11-17) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, manifest chỉ liệt kê tên, chưa đọc nội dung; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-11-17; nhiều workflow (chỉ liệt kê tên) |
| Nhận định | Gateway và observability cho LLM, có bản cloud và tự host. Chưa kiểm phần nào chỉ có ở bản cloud. |
| Nguồn | [README](https://github.com/Helicone/helicone/blob/9254d10e5f11af76912f050e6198f274abc2f005/README.md) · [LICENSE](https://github.com/Helicone/helicone/blob/9254d10e5f11af76912f050e6198f274abc2f005/LICENSE) |

<a id="ch-hindsight"></a>

### Hindsight

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/vectorize-io/hindsight |
| License | MIT |
| Phiên bản đã đọc | `cb54db32884dc07dc64f2e369d3aa9fde5347644` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, manifest chỉ liệt kê tên, chưa đọc nội dung; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-11-23; có workflow test, security-scan, release (chỉ liệt kê tên) |
| Nhận định | Hệ thống bộ nhớ agent hướng học theo thời gian. Số benchmark và kết quả tự chạy trong catalog **(chưa xác minh)** lại. |
| Nguồn | [README](https://github.com/vectorize-io/hindsight/blob/cb54db32884dc07dc64f2e369d3aa9fde5347644/README.md) · [LICENSE](https://github.com/vectorize-io/hindsight/blob/cb54db32884dc07dc64f2e369d3aa9fde5347644/LICENSE) |

<a id="ch-iii-engine"></a>

### iii engine

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/iii-hq/iii |
| License | Elastic-2.0 (engine/) và Apache-2.0 (SDK, docs, workers) |
| Phiên bản đã đọc | `57348449bab172fd1b134d3d960940fe3fd1740a` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE.spdx, LICENSE.spdx; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-11-23; nhiều workflow (chỉ liệt kê tên) |
| Nhận định | Runtime function/trigger làm nền cho agentmemory. Thư mục engine/ theo ELv2 nên không phải mã mở theo OSI; chỉ SDK/docs là Apache-2.0. |
| Nguồn | [README](https://github.com/iii-hq/iii/blob/57348449bab172fd1b134d3d960940fe3fd1740a/README.md) · [LICENSE.spdx](https://github.com/iii-hq/iii/blob/57348449bab172fd1b134d3d960940fe3fd1740a/LICENSE.spdx) |

<a id="ch-lancedb"></a>

### LanceDB

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/lancedb/lancedb |
| License | Apache-2.0 |
| Phiên bản đã đọc | `de81c35ba09eee802b2e916800e6d61c75b714e2` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, manifest chỉ liệt kê tên, chưa đọc nội dung; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-11-23; nhiều workflow build/publish (chỉ liệt kê tên) |
| Nhận định | Vector DB nhúng được, có SDK Rust/Python/JS/Java. Có dịch vụ cloud thương mại kèm theo. |
| Nguồn | [README](https://github.com/lancedb/lancedb/blob/de81c35ba09eee802b2e916800e6d61c75b714e2/README.md) · [LICENSE](https://github.com/lancedb/lancedb/blob/de81c35ba09eee802b2e916800e6d61c75b714e2/LICENSE) |

<a id="ch-letta"></a>

### Letta

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/letta-ai/letta |
| License | Apache-2.0 |
| Phiên bản đã đọc | `8816d3a8516893bfdc0fa14bfb1235226012e295` (commit 2026-10-18) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, AGENTS.md; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-10-18; main chỉ còn trang giới thiệu, server V1 đã retire |
| Nhận định | Repo này không còn là mã Letta/MemGPT đang phát triển; muốn tham khảo hiện hành phải xem letta-ai/letta-code (chưa đọc). Không nên dùng nhánh archive, image letta/letta hay package Python cũ. |
| Nguồn | [README](https://github.com/letta-ai/letta/blob/8816d3a8516893bfdc0fa14bfb1235226012e295/README.md) · [LICENSE](https://github.com/letta-ai/letta/blob/8816d3a8516893bfdc0fa14bfb1235226012e295/LICENSE) · [AGENTS.md](https://github.com/letta-ai/letta/blob/8816d3a8516893bfdc0fa14bfb1235226012e295/AGENTS.md) |

<a id="ch-lightrag"></a>

### LightRAG

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/HKUDS/LightRAG |
| License | MIT |
| Phiên bản đã đọc | `1ac49a0c9725cd87dfa95abb11fd83a909d2eb91` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, manifest chỉ liệt kê tên, chưa đọc nội dung; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-11-23; có workflow tests, docker, pypi (chỉ liệt kê tên) |
| Nhận định | Framework RAG dựa trên đồ thị, đơn giản và nhanh theo tuyên bố của tác giả **(chưa xác minh)**; có web UI và nhiều backend lưu trữ. |
| Nguồn | [README](https://github.com/HKUDS/LightRAG/blob/1ac49a0c9725cd87dfa95abb11fd83a909d2eb91/README.md) · [LICENSE](https://github.com/HKUDS/LightRAG/blob/1ac49a0c9725cd87dfa95abb11fd83a909d2eb91/LICENSE) |

<a id="ch-litellm"></a>

### LiteLLM

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/BerriAI/litellm |
| License | MIT (ngoài thư mục enterprise); litellm/enterprise theo Enterprise License (khác catalog cũ: MIT) |
| Phiên bản đã đọc | `3e27fc2a88d2545a706fb9cc1a85ea99e474f18c` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, litellm/enterprise/LICENSE.md; manifest chỉ liệt kê tên, chưa đọc nội dung; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-11-23; nhiều workflow (chỉ liệt kê tên) |
| Nhận định | AI Gateway/SDK gọi 100+ LLM theo định dạng OpenAI. Phần enterprise không phải mã mở; cần tránh phụ thuộc vào đó. Số sao trong notes là từ docs nội bộ **(chưa xác minh)**. OSV [MAL-2026-2144](https://osv.dev/vulnerability/MAL-2026-2144) liệt kê gói PyPI 1.82.7, 1.82.8 và 1.107.0 có mã độc; riêng 1.107.0 nguồn Amazon Inspector trong cùng bản ghi nói không thấy hành vi độc hại (đọc 27/12/2026). Ghim phiên bản và băm trước khi cài. |
| Nguồn | [README](https://github.com/BerriAI/litellm/blob/3e27fc2a88d2545a706fb9cc1a85ea99e474f18c/README.md) · [LICENSE](https://github.com/BerriAI/litellm/blob/3e27fc2a88d2545a706fb9cc1a85ea99e474f18c/LICENSE) · [litellm/enterprise/LICENSE.md](https://github.com/BerriAI/litellm/blob/3e27fc2a88d2545a706fb9cc1a85ea99e474f18c/litellm/enterprise/LICENSE.md) |

<a id="ch-llama-cpp"></a>

### llama.cpp

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/ggml-org/llama.cpp |
| License | MIT |
| Phiên bản đã đọc | `1094646c1fb706b0bc7cf3569c707a173032a01d` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, CMakeLists.txt (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-23) |
| Nhận định | Engine suy luận C/C++ nền cho GGUF; có hàng chục workflow CI. License MIT khớp catalog. |
| Nguồn | [README.md](https://github.com/ggml-org/llama.cpp/blob/1094646c1fb706b0bc7cf3569c707a173032a01d/README.md) · [LICENSE](https://github.com/ggml-org/llama.cpp/blob/1094646c1fb706b0bc7cf3569c707a173032a01d/LICENSE) · [CMakeLists.txt](https://github.com/ggml-org/llama.cpp/blob/1094646c1fb706b0bc7cf3569c707a173032a01d/CMakeLists.txt) |

<a id="ch-local-deep-research"></a>

### Local Deep Research

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/LearningCircuit/local-deep-research |
| License | MIT |
| Phiên bản đã đọc | `32b50c96f316e9025341fbf569c9381b8c9f351b` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-23) |
| Nhận định | Công cụ nghiên cứu sâu chạy local/cloud; `__version__` hiện là 2.0.3, lệch ghi chú cũ (v1.10.7); license MIT khớp. Số liệu SimpleQA là tự đo (chưa xác minh). |
| Nguồn | [README.md](https://github.com/LearningCircuit/local-deep-research/blob/32b50c96f316e9025341fbf569c9381b8c9f351b/README.md) · [LICENSE](https://github.com/LearningCircuit/local-deep-research/blob/32b50c96f316e9025341fbf569c9381b8c9f351b/LICENSE) · [pyproject.toml](https://github.com/LearningCircuit/local-deep-research/blob/32b50c96f316e9025341fbf569c9381b8c9f351b/pyproject.toml) |

<a id="ch-localai"></a>

### LocalAI

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/mudler/LocalAI |
| License | MIT |
| Phiên bản đã đọc | `83d36f88ab43e2ab44f4c0c69fa1e22527f0710e` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, Dockerfile (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-23) |
| Nhận định | Runtime API tương thích OpenAI chạy local; README hướng dẫn mở cổng 8080 (docker -p 8080:8080); khuyến nghị bind 127.0.0.1/đặt API key là nhận định của kho, README đọc chưa xác nhận chi tiết. License MIT khớp. |
| Nguồn | [README.md](https://github.com/mudler/LocalAI/blob/83d36f88ab43e2ab44f4c0c69fa1e22527f0710e/README.md) · [LICENSE](https://github.com/mudler/LocalAI/blob/83d36f88ab43e2ab44f4c0c69fa1e22527f0710e/LICENSE) · [Dockerfile](https://github.com/mudler/LocalAI/blob/83d36f88ab43e2ab44f4c0c69fa1e22527f0710e/Dockerfile) |

<a id="ch-locomo"></a>

### LoCoMo

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/snap-research/locomo |
| License | CC-BY-NC-4.0 (LICENSE.txt) |
| Phiên bản đã đọc | `3eb6f2c585f5e1699204e3c3bdf7adc5c28cb376` (commit 2024-08-12) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.MD, LICENSE.txt, requirements.txt (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | low-activity (commit cuối 2024-08-12) |
| Nhận định | Benchmark LoCoMo (ACL 2024), 10 hội thoại trong data/locomo10.json; LICENSE.txt đúng là CC BY-NC 4.0 nên cấm thương mại; commit cuối 2024-08-12, không có CI. |
| Nguồn | [README.MD](https://github.com/snap-research/locomo/blob/3eb6f2c585f5e1699204e3c3bdf7adc5c28cb376/README.MD) · [LICENSE.txt](https://github.com/snap-research/locomo/blob/3eb6f2c585f5e1699204e3c3bdf7adc5c28cb376/LICENSE.txt) · [requirements.txt](https://github.com/snap-research/locomo/blob/3eb6f2c585f5e1699204e3c3bdf7adc5c28cb376/requirements.txt) |

<a id="ch-longmemeval"></a>

### LongMemEval

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/xiaowu0162/LongMemEval |
| License | MIT |
| Phiên bản đã đọc | `9e0b455f4ef0e2ab8f2e582289761153549043fc` (commit 2026-05-11) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, requirements-lite.txt (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | low-activity (commit cuối 2026-05-11) |
| Nhận định | Benchmark bộ nhớ dài hạn; README xác nhận bản dữ liệu cleaned (9/2025) và các bản oracle/S/M; license MIT khớp; commit cuối 2026-05-11, không có CI. |
| Nguồn | [README.md](https://github.com/xiaowu0162/LongMemEval/blob/9e0b455f4ef0e2ab8f2e582289761153549043fc/README.md) · [LICENSE](https://github.com/xiaowu0162/LongMemEval/blob/9e0b455f4ef0e2ab8f2e582289761153549043fc/LICENSE) · [requirements-lite.txt](https://github.com/xiaowu0162/LongMemEval/blob/9e0b455f4ef0e2ab8f2e582289761153549043fc/requirements-lite.txt) |

<a id="ch-mem0"></a>

### Mem0

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/mem0ai/mem0 |
| License | Apache-2.0 |
| Phiên bản đã đọc | `f93aba4b53241ccd9db32903cd19d1ff7f0066f0` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-23) |
| Nhận định | Lớp bộ nhớ cho agent; gói Python mem0ai hiện 2.2.1; license Apache-2.0 khớp; kho có thư mục evaluation và nhiều plugin tích hợp. |
| Nguồn | [README.md](https://github.com/mem0ai/mem0/blob/f93aba4b53241ccd9db32903cd19d1ff7f0066f0/README.md) · [LICENSE](https://github.com/mem0ai/mem0/blob/f93aba4b53241ccd9db32903cd19d1ff7f0066f0/LICENSE) · [pyproject.toml](https://github.com/mem0ai/mem0/blob/f93aba4b53241ccd9db32903cd19d1ff7f0066f0/pyproject.toml) |

<a id="ch-mempalace"></a>

### MemPalace

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/MemPalace/mempalace |
| License | MIT |
| Phiên bản đã đọc | `dfa318af2d41ad6c64fc3b08c28d16410c9b634b` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-23) |
| Nhận định | Bộ nhớ local lưu nguyên văn; README tự công bố 96.6% R@5 raw trên LongMemEval, đây là số tự báo cáo (chưa xác minh), kèm thư mục benchmarks; license MIT khớp. |
| Nguồn | [README.md](https://github.com/MemPalace/mempalace/blob/dfa318af2d41ad6c64fc3b08c28d16410c9b634b/README.md) · [LICENSE](https://github.com/MemPalace/mempalace/blob/dfa318af2d41ad6c64fc3b08c28d16410c9b634b/LICENSE) · [pyproject.toml](https://github.com/MemPalace/mempalace/blob/dfa318af2d41ad6c64fc3b08c28d16410c9b634b/pyproject.toml) |

<a id="ch-milvus"></a>

### Milvus

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/milvus-io/milvus |
| License | Apache-2.0 |
| Phiên bản đã đọc | `548817d224dc80a8a4de939362473835d26da79d` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, go.mod (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-23) |
| Nhận định | Vector DB phân tán viết Go/C++; license Apache-2.0 khớp; nhiều workflow CI, có README_CN. |
| Nguồn | [README.md](https://github.com/milvus-io/milvus/blob/548817d224dc80a8a4de939362473835d26da79d/README.md) · [LICENSE](https://github.com/milvus-io/milvus/blob/548817d224dc80a8a4de939362473835d26da79d/LICENSE) · [go.mod](https://github.com/milvus-io/milvus/blob/548817d224dc80a8a4de939362473835d26da79d/go.mod) |

<a id="ch-mteb"></a>

### MTEB

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/embeddings-benchmark/mteb |
| License | Apache-2.0 |
| Phiên bản đã đọc | `86d02b557aad1edfd2f10324a68273999155b8b6` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-23) |
| Nhận định | Benchmark embedding/reranker; version trong pyproject 2.27.22 (ghi chú cũ v2.26.31); 16 workflow CI; license Apache-2.0 khớp. |
| Nguồn | [README.md](https://github.com/embeddings-benchmark/mteb/blob/86d02b557aad1edfd2f10324a68273999155b8b6/README.md) · [LICENSE](https://github.com/embeddings-benchmark/mteb/blob/86d02b557aad1edfd2f10324a68273999155b8b6/LICENSE) · [pyproject.toml](https://github.com/embeddings-benchmark/mteb/blob/86d02b557aad1edfd2f10324a68273999155b8b6/pyproject.toml) |

<a id="ch-new-api"></a>

### new-api

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/QuantumNous/new-api |
| License | AGPL-3.0 + điều khoản bổ sung §7 trong NOTICE |
| Phiên bản đã đọc | `51a1ceeaec14ede2130ade924dcc46a6316a49a5` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.en.md (bản dịch/phụ), LICENSE, go.mod (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-23) |
| Nhận định | Gateway LLM phái sinh từ One API; LICENSE là AGPL-3.0 và NOTICE thêm điều khoản §7 buộc giữ dòng ghi công và link repo trên UI bản sửa đổi, khớp catalog. README.en.md là bản tiếng Anh, README gốc tiếng Trung chưa đọc. |
| Nguồn | [README.en.md](https://github.com/QuantumNous/new-api/blob/51a1ceeaec14ede2130ade924dcc46a6316a49a5/README.en.md) · [LICENSE](https://github.com/QuantumNous/new-api/blob/51a1ceeaec14ede2130ade924dcc46a6316a49a5/LICENSE) · [go.mod](https://github.com/QuantumNous/new-api/blob/51a1ceeaec14ede2130ade924dcc46a6316a49a5/go.mod) · [NOTICE](https://github.com/QuantumNous/new-api/blob/51a1ceeaec14ede2130ade924dcc46a6316a49a5/NOTICE) |

<a id="ch-ollama"></a>

### Ollama

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/ollama/ollama |
| License | MIT |
| Phiên bản đã đọc | `318ee284aa3b5558de57efefff730ea33c4a9bef` (commit 2026-11-22) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, go.mod (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-22) |
| Nhận định | Runtime/CLI chạy model local, API tương thích OpenAI/Anthropic; có file LLAMA_CPP_VERSION ghim phiên bản llama.cpp; license MIT khớp. |
| Nguồn | [README.md](https://github.com/ollama/ollama/blob/318ee284aa3b5558de57efefff730ea33c4a9bef/README.md) · [LICENSE](https://github.com/ollama/ollama/blob/318ee284aa3b5558de57efefff730ea33c4a9bef/LICENSE) · [go.mod](https://github.com/ollama/ollama/blob/318ee284aa3b5558de57efefff730ea33c4a9bef/go.mod) |

<a id="ch-one-api"></a>

### one-api

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/songquanpeng/one-api |
| License | MIT (README thêm yêu cầu ghi công) |
| Phiên bản đã đọc | `8df4a2670b98266bd287c698243fff327d9748cf` (commit 2025-02-21) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.en.md (bản dịch/phụ), LICENSE, go.mod (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | low-activity (commit cuối 2025-02-21) |
| Nhận định | Gateway quản lý key/quota nhiều kênh; LICENSE MIT, README yêu cầu giữ ghi công và link ở cuối trang (điều kiện ngoài văn bản MIT); commit cuối 2025-02-21 nên ít hoạt động. README.en.md ghi rõ là bản dịch bằng ChatGPT. |
| Nguồn | [README.en.md](https://github.com/songquanpeng/one-api/blob/8df4a2670b98266bd287c698243fff327d9748cf/README.en.md) · [LICENSE](https://github.com/songquanpeng/one-api/blob/8df4a2670b98266bd287c698243fff327d9748cf/LICENSE) · [go.mod](https://github.com/songquanpeng/one-api/blob/8df4a2670b98266bd287c698243fff327d9748cf/go.mod) |

<a id="ch-openviking"></a>

### OpenViking

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/volcengine/OpenViking |
| License | AGPL-3.0 (crates/ov_cli và examples: Apache-2.0) |
| Phiên bản đã đọc | `300ab8eb0746d917b7b968b7f739a28a5a5c04b5` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-23) |
| Nhận định | Context DB cho agent; mục License của README khớp catalog: dự án chính AGPLv3, crates/ov_cli và examples Apache-2.0 (hermes-plugin MIT); có bản BYOC trả phí theo license key. |
| Nguồn | [README.md](https://github.com/volcengine/OpenViking/blob/300ab8eb0746d917b7b968b7f739a28a5a5c04b5/README.md) · [LICENSE](https://github.com/volcengine/OpenViking/blob/300ab8eb0746d917b7b968b7f739a28a5a5c04b5/LICENSE) · [pyproject.toml](https://github.com/volcengine/OpenViking/blob/300ab8eb0746d917b7b968b7f739a28a5a5c04b5/pyproject.toml) · [LICENSE](https://github.com/volcengine/OpenViking/blob/300ab8eb0746d917b7b968b7f739a28a5a5c04b5/crates/LICENSE) |

<a id="ch-pageindex"></a>

### PageIndex

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/VectifyAI/PageIndex |
| License | MIT |
| Phiên bản đã đọc | `add6b17cebff528612748ede3fed565b5f726c6b` (commit 2026-11-21) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-21) |
| Nhận định | RAG không vector dựng cây mục lục; README nói local mode dùng API key LLM của người dùng hoặc đăng ký Claude qua gói pageindex[claude]; license MIT khớp. |
| Nguồn | [README.md](https://github.com/VectifyAI/PageIndex/blob/add6b17cebff528612748ede3fed565b5f726c6b/README.md) · [LICENSE](https://github.com/VectifyAI/PageIndex/blob/add6b17cebff528612748ede3fed565b5f726c6b/LICENSE) · [pyproject.toml](https://github.com/VectifyAI/PageIndex/blob/add6b17cebff528612748ede3fed565b5f726c6b/pyproject.toml) |

<a id="ch-pgvector"></a>

### pgvector

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/pgvector/pgvector |
| License | PostgreSQL License |
| Phiên bản đã đọc | `305e756a31e467fb5741ec997882c0f623300dce` (commit 2026-11-22) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, vector.control (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-22) |
| Nhận định | Extension vector cho PostgreSQL; default_version 0.8.7; license PostgreSQL khớp. |
| Nguồn | [README.md](https://github.com/pgvector/pgvector/blob/305e756a31e467fb5741ec997882c0f623300dce/README.md) · [LICENSE](https://github.com/pgvector/pgvector/blob/305e756a31e467fb5741ec997882c0f623300dce/LICENSE) · [vector.control](https://github.com/pgvector/pgvector/blob/305e756a31e467fb5741ec997882c0f623300dce/vector.control) |

<a id="ch-portkey-gateway"></a>

### Portkey Gateway

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/Portkey-AI/gateway |
| License | MIT |
| Phiên bản đã đọc | `669825cbe89ee51569918b8f78a9db486fd69dd4` (commit 2026-05-25) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, package.json (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | low-activity (commit cuối 2026-05-25) |
| Nhận định | AI gateway TypeScript (package 1.15.2), fallback/retry/load-balance; license MIT khớp; commit cuối 2026-05-25. |
| Nguồn | [README.md](https://github.com/Portkey-AI/gateway/blob/669825cbe89ee51569918b8f78a9db486fd69dd4/README.md) · [LICENSE](https://github.com/Portkey-AI/gateway/blob/669825cbe89ee51569918b8f78a9db486fd69dd4/LICENSE) · [package.json](https://github.com/Portkey-AI/gateway/blob/669825cbe89ee51569918b8f78a9db486fd69dd4/package.json) |

<a id="ch-qdrant"></a>

### Qdrant

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/qdrant/qdrant |
| License | Apache-2.0 |
| Phiên bản đã đọc | `23065a0bf6857c3e5da45f6c8939cc746cc0580e` (commit 2026-11-16) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, Cargo.toml (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-16) |
| Nhận định | Vector DB viết Rust; license Apache-2.0 khớp; nhiều workflow CI Rust/GPU. |
| Nguồn | [README.md](https://github.com/qdrant/qdrant/blob/23065a0bf6857c3e5da45f6c8939cc746cc0580e/README.md) · [LICENSE](https://github.com/qdrant/qdrant/blob/23065a0bf6857c3e5da45f6c8939cc746cc0580e/LICENSE) · [Cargo.toml](https://github.com/qdrant/qdrant/blob/23065a0bf6857c3e5da45f6c8939cc746cc0580e/Cargo.toml) |

<a id="ch-ragflow"></a>

### RAGFlow

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/infiniflow/ragflow |
| License | Apache-2.0 |
| Phiên bản đã đọc | `da4a1556a33b345d0233c2fd4888424cebf9ccfd` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-23) |
| Nhận định | Engine RAG dựa hiểu tài liệu sâu, nhiều bản README dịch; license Apache-2.0 khớp. |
| Nguồn | [README.md](https://github.com/infiniflow/ragflow/blob/da4a1556a33b345d0233c2fd4888424cebf9ccfd/README.md) · [LICENSE](https://github.com/infiniflow/ragflow/blob/da4a1556a33b345d0233c2fd4888424cebf9ccfd/LICENSE) · [pyproject.toml](https://github.com/infiniflow/ragflow/blob/da4a1556a33b345d0233c2fd4888424cebf9ccfd/pyproject.toml) |

<a id="ch-sglang"></a>

### SGLang

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/sgl-project/sglang |
| License | Apache-2.0 |
| Phiên bản đã đọc | `ac0243723b0dcba177f8792979daaa2f8d6ee6ea` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, python/pyproject.toml (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-23) |
| Nhận định | Framework serving LLM; license Apache-2.0 khớp; hơn 100 workflow CI. |
| Nguồn | [README.md](https://github.com/sgl-project/sglang/blob/ac0243723b0dcba177f8792979daaa2f8d6ee6ea/README.md) · [LICENSE](https://github.com/sgl-project/sglang/blob/ac0243723b0dcba177f8792979daaa2f8d6ee6ea/LICENSE) · [pyproject.toml](https://github.com/sgl-project/sglang/blob/ac0243723b0dcba177f8792979daaa2f8d6ee6ea/python/pyproject.toml) |

<a id="ch-vllm"></a>

### vLLM

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/vllm-project/vllm |
| License | Apache-2.0 |
| Phiên bản đã đọc | `6aeedab553dd85d6bc3f9f4deb3bb264bce0cb7c` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-23) |
| Nhận định | Engine serving LLM throughput cao; license Apache-2.0 khớp. |
| Nguồn | [README.md](https://github.com/vllm-project/vllm/blob/6aeedab553dd85d6bc3f9f4deb3bb264bce0cb7c/README.md) · [LICENSE](https://github.com/vllm-project/vllm/blob/6aeedab553dd85d6bc3f9f4deb3bb264bce0cb7c/LICENSE) · [pyproject.toml](https://github.com/vllm-project/vllm/blob/6aeedab553dd85d6bc3f9f4deb3bb264bce0cb7c/pyproject.toml) |

<a id="ch-weaviate"></a>

### Weaviate

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/weaviate/weaviate |
| License | BSD-3-Clause (ngoài thư mục wl); thư mục wl: license doanh nghiệp độc quyền (khác catalog cũ: cần bổ sung phần độc quyền) |
| Phiên bản đã đọc | `5852883ddc1a420e0a3df38572bcc93dce5e6ee8` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, go.mod (chỉ đối chiếu số phiên bản/cấu hình); chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-23) |
| Nhận định | Vector DB; LICENSE nêu rõ: mã ngoài thư mục wl là BSD-3-Clause (LICENSE-BSD), mã trong wl là license doanh nghiệp độc quyền cần license key; catalog chỉ ghi BSD-3 nên cần bổ sung. |
| Nguồn | [README.md](https://github.com/weaviate/weaviate/blob/5852883ddc1a420e0a3df38572bcc93dce5e6ee8/README.md) · [LICENSE](https://github.com/weaviate/weaviate/blob/5852883ddc1a420e0a3df38572bcc93dce5e6ee8/LICENSE) · [go.mod](https://github.com/weaviate/weaviate/blob/5852883ddc1a420e0a3df38572bcc93dce5e6ee8/go.mod) · [LICENSE-BSD](https://github.com/weaviate/weaviate/blob/5852883ddc1a420e0a3df38572bcc93dce5e6ee8/LICENSE-BSD) |

<a id="nt-2026-11-23"></a>

## Nâng trần theo khoảng trống — 23/11/2026

Phần này có các hồ sơ mới của đợt nâng trần: mười trinh sát tìm trên internet và GitHub những mảng mà chuyên mục còn thiếu hoặc chỉ có hồ sơ cũ, rồi mỗi repo được clone nông tại một commit cố định, đọc LICENSE, README, ít nhất một file triển khai thật và CI nếu có; không cài hay chạy mã upstream. Mô tả của trinh sát nhiều chỗ sai so với mã thật, và các chỗ đó được sửa ngay trong từng hồ sơ. Số sao lấy sau bằng GitHub search API nên có thể để trống.

<a id="nt-bitnet-cpp"></a>

### bitnet.cpp (BitNet)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/microsoft/BitNet |
| License | MIT (mã); trọng số theo từng model card trên Hugging Face (chưa xác minh) |
| Phiên bản đã đọc | `0b341e582afbf9e1011f24744b554c96a3477eb5` (commit 2026-07-27) |
| Kiểm chứng | 2026-11-23; code-read; đã đọc README.md, LICENSE, setup_env.py, src/README.md; chưa chạy upstream |
| Khoảng trống lấp | Serving/quantization trên phần cứng nhỏ |
| Cơ chế đáng học | - `setup_env.py`: bảng `SUPPORTED_HF_MODELS` (BitNet-b1.58-2B-4T, Falcon3/Falcon-E 1.58bit, Llama3-8B-1.58, embedding 0.6B/270M) và `SUPPORTED_QUANT_TYPES` (arm64: i2_s, tl1; x86_64: i2_s, tl2); tải model bằng `huggingface-cli download`, convert sang GGUF rồi gọi `llama-quantize ... I2_S`.<br>- `src/ggml-bitnet-mad.cpp` và `include/gemm-config.h`: kernel I2_S (2 bit mỗi trọng số, kích hoạt 8 bit) có nhánh AVX2/SSSE3, NEON, LoongArch; kích thước khối và mức song song cấu hình được (`ROW_BLOCK_SIZE`, `COL_BLOCK_SIZE`, `PARALLEL_SIZE`) theo `src/README.md`.<br>- `utils/codegen_tl1.py`, `utils/codegen_tl2.py`, `preset_kernels/`: sinh hoặc dùng sẵn header kernel LUT theo từng model; `utils/e2e_benchmark.py`, `test_perplexity.py`, `test_power.sh` để đo tốc độ, perplexity, năng lượng. |
| Tiêu chí và cách kiểm | Không có CI trong repo (không có thư mục `.github/workflows`). Có script đo (`utils/e2e_benchmark.py`, `utils/test_perplexity.py`, `utils/test_gemm_kernel.sh`) chạy bằng tay, kiểm bằng máy nhưng không tự động. Tuyên bố tăng tốc 1.37x–5.07x trên ARM, 2.37x–6.17x trên x86 và giảm năng lượng 55.4–70.0% (ARM) và 71.9–82.2% (x86) chỉ là số của tác giả, chưa tái lập. |
| Giới hạn và rủi ro | Lõi `3rdparty/llama.cpp` là submodule trỏ `isHuangXin/llama.cpp` (nhánh `release-bitnet-embedding-0.6b-270m`), thư mục rỗng trong clone nông nên phần tích hợp ggml chưa đọc. Chỉ chạy tốt với model được huấn luyện 1.58-bit sẵn; không nén được model thường. Hỗ trợ model là danh sách cố định trong `setup_env.py`. License MIT áp cho mã; license trọng số nằm ở model card Hugging Face, chưa xác minh. Build cần clang/cmake và có chỉ dẫn riêng cho Windows. |
| So với | llama.cpp (`llama-cpp`), `mlc-llm`, `llamafile`, `cactus`, `executorch` đều đã có hồ sơ; bitnet.cpp khác ở chỗ cần model 1.58-bit sẵn, không phải GGUF Q4/Q8 thường. |
| Nguồn | [README.md](https://github.com/microsoft/BitNet/blob/0b341e582afbf9e1011f24744b554c96a3477eb5/README.md) · [LICENSE](https://github.com/microsoft/BitNet/blob/0b341e582afbf9e1011f24744b554c96a3477eb5/LICENSE) · [setup_env.py](https://github.com/microsoft/BitNet/blob/0b341e582afbf9e1011f24744b554c96a3477eb5/setup_env.py) · [README.md](https://github.com/microsoft/BitNet/blob/0b341e582afbf9e1011f24744b554c96a3477eb5/src/README.md) · [ggml-bitnet-mad.cpp](https://github.com/microsoft/BitNet/blob/0b341e582afbf9e1011f24744b554c96a3477eb5/src/ggml-bitnet-mad.cpp) · [.gitmodules](https://github.com/microsoft/BitNet/blob/0b341e582afbf9e1011f24744b554c96a3477eb5/.gitmodules) · [e2e_benchmark.py](https://github.com/microsoft/BitNet/blob/0b341e582afbf9e1011f24744b554c96a3477eb5/utils/e2e_benchmark.py) |

<a id="nt-mlx-lm"></a>

### MLX LM

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/ml-explore/mlx-lm |
| License | MIT (mã); license từng model theo model card (chưa xác minh) |
| Phiên bản đã đọc | `1bf8da05a1ef30a3eb2e8a634180be6557fd3ca0` (commit 2026-11-21) |
| Kiểm chứng | 2026-11-23; code-read; đã đọc README.md, LICENSE, pyproject.toml, mlx_lm/convert.py; chưa chạy upstream |
| Khoảng trống lấp | Serving/quantization trên phần cứng nhỏ |
| Cơ chế đáng học | - `mlx_lm/convert.py`: `mixed_quant_predicate_builder` với công thức `mixed_2_6`, `mixed_3_4`, `mixed_3_6`, `mixed_4_6`; lớp đầu và cuối, `v_proj`, `down_proj`, `lm_head` dùng nhiều bit hơn (6), phần còn lại ít bit, nhóm 64, tham khảo cách chọn của llama.cpp Q4_K_M.<br>- `mlx_lm/lora.py` và `LORA.md`: `fine_tune_type` là lora, dora hoặc full; mặc định `rank 8`, `scale 20.0`, `num_layers 16`; nếu `--model` là model đã lượng tử thì tự dùng QLoRA.<br>- `mlx_lm/models/` có hàng chục kiến trúc (kể cả `bitnet`), `fuse.py` gộp adapter, `upload.py` đẩy lên Hugging Face, `mx.distributed` cho suy luận và tinh chỉnh phân tán.<br>- `mlx_lm/SERVER.md`: máy chủ tương thích kiểu OpenAI, kèm cảnh báo không khuyến nghị production. |
| Tiêu chí và cách kiểm | Workflow `pull_request.yml` (đã mở): lint bằng pre-commit và chạy `unittest discover tests` cùng `mlx.launch -n 2` trên runner `[self-hosted, macos]` (chỉ chạy khi repo là `ml-explore/mlx-lm`), tải `test_data.zip` từ release. Thư mục `tests/` có test cho generate, quantize/awq, server, tuner, tokenizer. Không có ngưỡng chất lượng sau lượng tử hóa; có `perplexity.py` và `evaluate.py` để tự đo. |
| Giới hạn và rủi ro | Chỉ chạy được trên Apple silicon (`mlx` ràng buộc `platform_system == 'Darwin'`; có tag Linux nhưng chưa xác minh mức hỗ trợ). `SERVER.md` ghi rõ server chỉ có kiểm tra bảo mật cơ bản. Tùy chọn `--trust-remote-code` cho tokenizer tồn tại trong CLI (mặc định tắt). CLI tự tải model từ Hugging Face (mặc định `mlx-community/Llama-3.2-3B-Instruct-4bit`) nên có truy cập mạng và license model là của từng model. `AGENTS.md` trong repo là quy tắc cho contributor dùng agent, chỉ là nội dung để đọc. |
| So với | `omlx`, `mlc-llm`, `llama-cpp`, `ollama`, `unsloth` (tinh chỉnh trên GPU NVIDIA). |
| Nguồn | [README.md](https://github.com/ml-explore/mlx-lm/blob/1bf8da05a1ef30a3eb2e8a634180be6557fd3ca0/README.md) · [LICENSE](https://github.com/ml-explore/mlx-lm/blob/1bf8da05a1ef30a3eb2e8a634180be6557fd3ca0/LICENSE) · [pyproject.toml](https://github.com/ml-explore/mlx-lm/blob/1bf8da05a1ef30a3eb2e8a634180be6557fd3ca0/pyproject.toml) · [convert.py](https://github.com/ml-explore/mlx-lm/blob/1bf8da05a1ef30a3eb2e8a634180be6557fd3ca0/mlx_lm/convert.py) · [LORA.md](https://github.com/ml-explore/mlx-lm/blob/1bf8da05a1ef30a3eb2e8a634180be6557fd3ca0/mlx_lm/LORA.md) · [SERVER.md](https://github.com/ml-explore/mlx-lm/blob/1bf8da05a1ef30a3eb2e8a634180be6557fd3ca0/mlx_lm/SERVER.md) · [lora.py](https://github.com/ml-explore/mlx-lm/blob/1bf8da05a1ef30a3eb2e8a634180be6557fd3ca0/mlx_lm/lora.py) · [generate.py](https://github.com/ml-explore/mlx-lm/blob/1bf8da05a1ef30a3eb2e8a634180be6557fd3ca0/mlx_lm/generate.py) · [pull_request.yml](https://github.com/ml-explore/mlx-lm/blob/1bf8da05a1ef30a3eb2e8a634180be6557fd3ca0/.github/workflows/pull_request.yml) · [AGENTS.md](https://github.com/ml-explore/mlx-lm/blob/1bf8da05a1ef30a3eb2e8a634180be6557fd3ca0/AGENTS.md) |

<a id="nt-safetensors"></a>

### safetensors

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/huggingface/safetensors |
| License | Apache-2.0 |
| Phiên bản đã đọc | `11319d360db5170565db914601fbf375762bf8eb` (commit 2026-11-20) |
| Kiểm chứng | 2026-11-23; code-read; đã đọc README.md, LICENSE, safetensors/src/tensor.rs, attacks/README.md; chưa chạy upstream |
| Khoảng trống lấp | Định dạng model an toàn (safetensors/GGUF/ONNX) |
| Cơ chế đáng học | - README mô tả định dạng: 8 byte `N` little-endian, `N` byte header JSON UTF-8 bắt đầu bằng `{`, mỗi tensor có `dtype`, `shape`, `data_offsets`, khóa đặc biệt `__metadata__` chỉ chứa chuỗi; cấm khóa trùng; bộ đệm phải được lập chỉ mục toàn bộ, không có lỗ hổng nên không tạo được file polyglot.<br>- `safetensors/src/tensor.rs`: `MAX_HEADER_SIZE = 100_000_000` (lỗi `HeaderTooLarge`), `validate()` đòi `data_offsets` bắt đầu đúng chỗ tensor trước kết thúc, tính kích thước bằng `checked_mul` (lỗi `ValidationOverflow`), đòi `e - s` bằng đúng kích thước tính từ shape và dtype, lỗi `MetadataIncompleteBuffer` nếu file không được phủ hết.<br>- `attacks/`: kịch bản minh họa thực thi mã tùy ý qua torch, paddle, tensorflow (h5) và DoS qua numpy, torch; và các thử lạm dụng safetensors để đối chiếu.<br>- Thư mục `safetensors/fuzz/fuzz_targets/` có `fuzz_target_1.rs` và `bindings/python/tests/` có test so sánh torch, tf, flax, mlx, paddle (mới liệt kê tên, chưa mở nội dung). |
| Tiêu chí và cách kiểm | Kiểm bằng máy trong repo: workflow `rust.yml` (build đa hệ điều hành), `trufflehog.yml` quét secret (`python.yml` có trong thư mục nhưng chưa mở), các test trong `tensor.rs` cho trường hợp HeaderTooLarge, InvalidOffset, MetadataIncompleteBuffer. Bảo đảm chỉ nằm ở tầng định dạng: số liệu tốc độ tải trong README (ví dụ BLOOM 10 phút xuống 45 giây) là của tác giả, chưa tái lập. |
| Giới hạn và rủi ro | An toàn chỉ về thực thi mã khi nạp tensor; không bảo đảm trọng số sạch về nội dung, không chống NaN hoặc backdoor (README ghi giá trị tensor không được kiểm). Nhiều model vẫn chỉ có .bin pickle. Workflow `security-audit.yml` gửi diff mỗi lần push vào `main` tới Claude (`claude -p`) bằng secret của CI và thông báo Slack: dữ liệu diff rời máy nhưng chỉ ở CI của dự án, không ảnh hưởng người dùng thư viện. Quản trị đã chuyển sang LF Projects. Với GGUF và ONNX phải đọc repo khác. |
| So với | `llama-cpp` (định dạng GGUF), `onnx`, `llmfit`; đối chiếu pickle `.pt` của PyTorch trong `attacks/`. |
| Nguồn | [README.md](https://github.com/huggingface/safetensors/blob/11319d360db5170565db914601fbf375762bf8eb/README.md) · [LICENSE](https://github.com/huggingface/safetensors/blob/11319d360db5170565db914601fbf375762bf8eb/LICENSE) · [tensor.rs](https://github.com/huggingface/safetensors/blob/11319d360db5170565db914601fbf375762bf8eb/safetensors/src/tensor.rs) · [README.md](https://github.com/huggingface/safetensors/blob/11319d360db5170565db914601fbf375762bf8eb/attacks/README.md) · [security-audit.yml](https://github.com/huggingface/safetensors/blob/11319d360db5170565db914601fbf375762bf8eb/.github/workflows/security-audit.yml) · [trufflehog.yml](https://github.com/huggingface/safetensors/blob/11319d360db5170565db914601fbf375762bf8eb/.github/workflows/trufflehog.yml) · [rust.yml](https://github.com/huggingface/safetensors/blob/11319d360db5170565db914601fbf375762bf8eb/.github/workflows/rust.yml) · [TECHNICAL_CHARTER.md](https://github.com/huggingface/safetensors/blob/11319d360db5170565db914601fbf375762bf8eb/TECHNICAL_CHARTER.md) |

<a id="nt-guidellm"></a>

### GuideLLM

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/vllm-project/guidellm |
| License | Apache-2.0 (LICENSE; `pyproject.toml` khai Apache-2.0). Không có trọng số mô hình đi kèm |
| Phiên bản đã đọc | `f4084406776b9d2b20916e7bb3cd97f2bd5385dc` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; code-read; đã đọc `README.md`, `LICENSE`, `pyproject.toml`, `src/guidellm/benchmark/profiles/sweep.py`, `src/guidellm/benchmark/profiles/goodput.py`, `src/guidellm/scheduler/constraints/saturation.py`, `.github/workflows/testing.yml`; chưa chạy upstream |
| Khoảng trống lấp | Benchmark tải và hiệu năng suy luận cho endpoint tương thích OpenAI (TTFT, ITL, thông lượng) |
| Cơ chế đáng học | - Hồ sơ tải (`benchmark/profiles/`): synchronous, throughput, concurrent, async (constant/poisson), `sweep`, `goodput`, `knee`, `replay`.<br>- `sweep.py`: chạy synchronous và throughput trước để biết biên, rồi nội suy các mức tốc độ async giữa hai biên.<br>- `goodput.py`: tìm mức đồng thời lớn nhất mà tỉ lệ yêu cầu đạt mọi mục tiêu SLO, dùng khoảng tin cậy Wilson; mỗi lần thử ghi `passed` và `resolved` (khoảng nằm hẳn một phía ngưỡng) nên không kết luận khi mẫu quá ít.<br>- `saturation.py`: ràng buộc dừng theo phát hiện quá tải bằng độ dốc thống kê, tối thiểu 30 giây trước khi kiểm. |
| Tiêu chí và cách kiểm | Mục tiêu là SLO (TTFT, ITL, độ trễ đầu-cuối) và phân phối đầy đủ, không chỉ trung bình. CI `testing.yml` chạy unit, integration và e2e (e2e dùng MockServer trong repo, đã mở workflow); kiểm bằng máy cho logic công cụ, không kiểm độ đúng của số đo trên phần cứng thật. |
| Giới hạn và rủi ro | Mô tả của trinh sát nhắc MLPerf nhưng repo không tuyên bố tương thích MLPerf (README không có). Dải Python 3.11 đến 3.15, chỉ Linux/macOS. Kết quả phụ thuộc server, tokenizer và dữ liệu sinh; chưa chạy nên số đo thuộc về tuyên bố của tác giả. Cần tải tokenizer/dataset từ Hugging Face khi dùng dữ liệu thật. |
| So với | aiperf (hồ sơ có sẵn, cùng nhóm perf-load cho suy luận), locust, grafana-k6 (tải tổng quát, không biết token). |
| Nguồn | [README.md](https://github.com/vllm-project/guidellm/blob/f4084406776b9d2b20916e7bb3cd97f2bd5385dc/README.md) · [LICENSE](https://github.com/vllm-project/guidellm/blob/f4084406776b9d2b20916e7bb3cd97f2bd5385dc/LICENSE) · [pyproject.toml](https://github.com/vllm-project/guidellm/blob/f4084406776b9d2b20916e7bb3cd97f2bd5385dc/pyproject.toml) · [sweep.py](https://github.com/vllm-project/guidellm/blob/f4084406776b9d2b20916e7bb3cd97f2bd5385dc/src/guidellm/benchmark/profiles/sweep.py) · [goodput.py](https://github.com/vllm-project/guidellm/blob/f4084406776b9d2b20916e7bb3cd97f2bd5385dc/src/guidellm/benchmark/profiles/goodput.py) · [saturation.py](https://github.com/vllm-project/guidellm/blob/f4084406776b9d2b20916e7bb3cd97f2bd5385dc/src/guidellm/scheduler/constraints/saturation.py) · [testing.yml](https://github.com/vllm-project/guidellm/blob/f4084406776b9d2b20916e7bb3cd97f2bd5385dc/.github/workflows/testing.yml) |

<a id="n2-2026-11-24"></a>

## Nâng trần đợt hai — 23/11/2026

Hồ sơ lập trong đợt nâng trần thứ hai: đọc mã hoặc tài liệu tại commit cố định, chưa chạy upstream; mô tả của trinh sát sai ở nhiều repo nên điều ghi ở đây là điều đã đọc.

<a id="n2-llm-compressor"></a>

### LLM Compressor

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/vllm-project/llm-compressor |
| License | Apache-2.0 |
| Phiên bản đã đọc | `e8bcf5f2a9971efedb87b0fd50599a664ecf15f5` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, LICENSE, setup.py, Makefile và một số file khác; chưa chạy upstream |
| Khoảng trống lấp | Lượng tử hóa/nén sau huấn luyện, xuất định dạng chạy thẳng trong vLLM |
| Cơ chế đáng học | • Mỗi thuật toán là một `Modifier` có vòng đời (initialize, on_start, on_sequential_epoch_end, on_end, finalize) ghép thành recipe (`modifiers/modifier.py`; có GPTQ, AWQ, SmoothQuant, AutoRound, QAD, các modifier pruning).<br>• Gọi `oneshot(model, dataset, recipe, num_calibration_samples)` rồi `save_pretrained(save_compressed=True)` ra định dạng compressed-tensors cho vLLM (examples/quantization_w4a16/llama3_example.py).<br>• Pipeline tuần tự từng lớp và offload để nén model rất lớn; README nêu DDP và disk offloading. |
| Tiêu chí và cách kiểm | Có kiểm hồi quy chất lượng: `tests/lmeval` chạy lm-eval (gsm8k, 5-shot, limit 1000) trên model gốc và model nén, đòi `recovery_threshold` mặc định 0.95, có thể đặt theo từng metric (test_lmeval.py, configs/*.yaml, ví dụ 0.94 cho AWQ NVFP4). Test cần GPU và vLLM, gắn nhãn cadence nightly/weekly; workflow trong `.github/workflows` chỉ chạy `make quality` nên nơi chạy các test GPU là (chưa xác minh). |
| Giới hạn và rủi ro | Apache-2.0, có NOTICE. Cần GPU để hiệu chuẩn. Một số ví dụ tải model gated của Meta từ Hub. Không thấy telemetry; `trust_remote_code` mặc định False trong công cụ debug tracing. Nhiều tính năng mới (HIGGS, QAD, REAP) ghi trong README mục What's New, chưa kiểm độc lập. Số sao 4000 trinh sát lấy từ web. |
| So với | gptqmodel, llama-cpp (GGUF cho CPU/nhỏ), vllm, peft |
| Nguồn | [README.md](https://github.com/vllm-project/llm-compressor/blob/e8bcf5f2a9971efedb87b0fd50599a664ecf15f5/README.md) · [LICENSE](https://github.com/vllm-project/llm-compressor/blob/e8bcf5f2a9971efedb87b0fd50599a664ecf15f5/LICENSE) · [setup.py](https://github.com/vllm-project/llm-compressor/blob/e8bcf5f2a9971efedb87b0fd50599a664ecf15f5/setup.py) · [Makefile](https://github.com/vllm-project/llm-compressor/blob/e8bcf5f2a9971efedb87b0fd50599a664ecf15f5/Makefile) · [quality-check.yaml](https://github.com/vllm-project/llm-compressor/blob/e8bcf5f2a9971efedb87b0fd50599a664ecf15f5/.github/workflows/quality-check.yaml) · [modifier.py](https://github.com/vllm-project/llm-compressor/blob/e8bcf5f2a9971efedb87b0fd50599a664ecf15f5/src/llmcompressor/modifiers/modifier.py) · [gptq_quantize.py](https://github.com/vllm-project/llm-compressor/blob/e8bcf5f2a9971efedb87b0fd50599a664ecf15f5/src/llmcompressor/modifiers/gptq/gptq_quantize.py) · [llama3_example.py](https://github.com/vllm-project/llm-compressor/blob/e8bcf5f2a9971efedb87b0fd50599a664ecf15f5/examples/quantization_w4a16/llama3_example.py) · [test_lmeval.py](https://github.com/vllm-project/llm-compressor/blob/e8bcf5f2a9971efedb87b0fd50599a664ecf15f5/tests/lmeval/test_lmeval.py) · [awq_nvfp4.yaml](https://github.com/vllm-project/llm-compressor/blob/e8bcf5f2a9971efedb87b0fd50599a664ecf15f5/tests/lmeval/configs/awq_nvfp4.yaml) |

<a id="n2-gptqmodel"></a>

### GPTQModel

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/ModelCloud/GPTQModel |
| License | Apache-2.0 (kernel Swordfish AGPL-3.0; một số model port theo license riêng) |
| Phiên bản đã đọc | `de6b171bd0132b7a526f24bd083eaab8376e94ea` (commit 2026-11-24) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, LICENSE, pyproject.toml, gptqmodel_ext/swordfish/LICENSE và một số file khác; chưa chạy upstream |
| Khoảng trống lấp | Công cụ lượng tử nhiều thuật toán và nhiều backend cho phần cứng nhỏ |
| Cơ chế đáng học | • Nền tảng lượng tử rộng hơn GPTQ thuần: GPTQ, AWQ, EXL3, QQQ, GGUF, MXFP4 (MACaQ), NF12 và nhiều biến thể khác trong `gptqmodel/quantization/` (README nêu cả MLX, ROCm, Tenstorrent).<br>• `gptq.py` dựa trên mã GPTQ gốc của IST-DASLab (ghi trong header), cộng cơ chế fallback `SmoothMSE` và `FallbackStrategy` khi Hessian xấu (`config.py`).<br>• Cấu hình kiểu dữ liệu: `QuantizeConfig`, `CalibrationConfig`, cấu hình backend/kernel tách khỏi biến môi trường (README, config.py). |
| Tiêu chí và cách kiểm | CI công khai gồm ruff (code_quality.yml) và `unit_tests.yml` chỉ chạy theo `workflow_dispatch`/`repository_dispatch` trên runner self-hosted (đã mở file), nên không có cổng test tự động công khai cho mỗi PR; `tests/` rất lớn (khoảng 1420 mục) và gồm nhiều benchmark. Kết quả độ chính xác trong README (ví dụ giảm perplexity 30% của SmoothMSE) là tuyên bố của tác giả (chưa xác minh). |
| Giới hạn và rủi ro | License lẫn: LICENSE gốc Apache-2.0 nhưng kernel Swordfish (`gptqmodel_ext/swordfish`) là AGPL-3.0, README nói tùy chọn và JIT-load; thư mục `gptqmodel/models/ports/` chứa file license khác như Tongyi Qianwen (cả bản RESEARCH cho 1.8B), LLAMA2, Modified MIT của Moonshot; ext hadamard BSD-3, exllamav3 MIT. Phải rà license từng thành phần trước khi nhúng hay phân phối. Có `TelemetryConfig.device` chỉ là chẩn đoán cục bộ, mặc định tắt, không thấy gửi ra ngoài. Phát hành rất nhanh nên API đổi nhiều (README ghi `GPTQModel.export()` đã bị gỡ). Mô tả trinh sát đúng về AGPL nhưng thiếu các license của model port. |
| So với | llm-compressor, llama-cpp, vllm |
| Nguồn | [README.md](https://github.com/ModelCloud/GPTQModel/blob/de6b171bd0132b7a526f24bd083eaab8376e94ea/README.md) · [LICENSE](https://github.com/ModelCloud/GPTQModel/blob/de6b171bd0132b7a526f24bd083eaab8376e94ea/LICENSE) · [pyproject.toml](https://github.com/ModelCloud/GPTQModel/blob/de6b171bd0132b7a526f24bd083eaab8376e94ea/pyproject.toml) · [LICENSE](https://github.com/ModelCloud/GPTQModel/blob/de6b171bd0132b7a526f24bd083eaab8376e94ea/gptqmodel_ext/swordfish/LICENSE) · [LICENSE-1.8B-RESEARCH](https://github.com/ModelCloud/GPTQModel/blob/de6b171bd0132b7a526f24bd083eaab8376e94ea/gptqmodel/models/ports/qwen/LICENSE-1.8B-RESEARCH) · [gptq.py](https://github.com/ModelCloud/GPTQModel/blob/de6b171bd0132b7a526f24bd083eaab8376e94ea/gptqmodel/quantization/gptq.py) · [config.py](https://github.com/ModelCloud/GPTQModel/blob/de6b171bd0132b7a526f24bd083eaab8376e94ea/gptqmodel/quantization/config.py) · [unit_tests.yml](https://github.com/ModelCloud/GPTQModel/blob/de6b171bd0132b7a526f24bd083eaab8376e94ea/.github/workflows/unit_tests.yml) · [code_quality.yml](https://github.com/ModelCloud/GPTQModel/blob/de6b171bd0132b7a526f24bd083eaab8376e94ea/.github/workflows/code_quality.yml) |

<a id="n2-memoryagentbench"></a>

### MemoryAgentBench

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/HUST-AI-HYZ/MemoryAgentBench |
| License | MIT (file LICENSE gốc; thư mục cognee/ và letta/ là bản chép của dự án khác, không có file LICENSE riêng trong cây) |
| Phiên bản đã đọc | `538026089d1a8a8eff05121d0db89b388f360eba` (commit 2026-09-25) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README, LICENSE, utils/templates.py, utils/eval_other_utils.py, một cấu hình dữ liệu FactConsolidation và script chạy; chưa chạy upstream |
| Khoảng trống lấp | Đo trí nhớ agent theo bốn năng lực (truy hồi, học lúc chạy, hiểu tầm xa, giải xung đột); trinh sát ghi "quên chọn lọc, riêng tư, đa chủ thể" nhưng repo không đo ba điều đó |
| Cơ chế đáng học | (1) Bốn năng lực AR, TTL, LRU, CR; văn bản dài cắt thành đoạn đưa dần như hội thoại nhiều lượt, một ngữ cảnh ứng với nhiều câu hỏi (README). (2) Bộ FactConsolidation: mỗi sự kiện có số thứ tự, sự kiện mới hơn (số lớn hơn) phải thắng khi mâu thuẫn; prompt riêng cho long-context, RAG và agentic memory (`utils/templates.py`). (3) Cấu hình dữ liệu theo độ dài ngữ cảnh 6k đến 262k (`configs/data_conf/Conflict_Resolution/`), chạy cùng bộ tác tử RAG/graph/agentic (`methods/`). |
| Tiêu chí và cách kiểm | Chấm tất định: `substring_exact_match` cho AR và CR, `exact_match` cho LRU và ICL, Recall@5 cho gợi ý phim; LongMemEval và tóm tắt InfBench chấm bằng LLM-judge (README, `utils/eval_other_utils.py`). Không thấy workflow CI hay test của repo; README tự nhắc `exact_match` rất chặt ("label: 43" tính sai). Kết quả bài báo chưa tự chạy (chưa xác minh). |
| Giới hạn và rủi ro | Mô tả của trinh sát sai: cơ chế CR chỉ là "fact mới thắng" theo số thứ tự, không có quên chủ động, không có riêng tư hay đa chủ thể. Có thư mục cognee/ và letta/ chép từ dự án khác không kèm license riêng, nên ranh giới MIT của phần đó chưa rõ. Cần OPENAI/Anthropic/Google key, GPU cho vài phương pháp; hipporag xung đột phiên bản phụ thuộc; không CI. |
| So với | LongMemEval, LoCoMo (benchmark trí nhớ đơn năng lực), Mem0 và Letta (hệ thống được đo) |
| Nguồn | [README.md](https://github.com/HUST-AI-HYZ/MemoryAgentBench/blob/538026089d1a8a8eff05121d0db89b388f360eba/README.md) · [LICENSE](https://github.com/HUST-AI-HYZ/MemoryAgentBench/blob/538026089d1a8a8eff05121d0db89b388f360eba/LICENSE) · [templates.py](https://github.com/HUST-AI-HYZ/MemoryAgentBench/blob/538026089d1a8a8eff05121d0db89b388f360eba/utils/templates.py) · [eval_other_utils.py](https://github.com/HUST-AI-HYZ/MemoryAgentBench/blob/538026089d1a8a8eff05121d0db89b388f360eba/utils/eval_other_utils.py) · [Factconsolidation_mh_32k.yaml](https://github.com/HUST-AI-HYZ/MemoryAgentBench/blob/538026089d1a8a8eff05121d0db89b388f360eba/configs/data_conf/Conflict_Resolution/Factconsolidation_mh_32k.yaml) · [run_memagent_longcontext.sh](https://github.com/HUST-AI-HYZ/MemoryAgentBench/blob/538026089d1a8a8eff05121d0db89b388f360eba/bash_files/sh/run_memagent_longcontext.sh) |

<a id="n2-vllm-semantic-router"></a>

### vLLM Semantic Router

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/vllm-project/semantic-router |
| License | Apache-2.0 (LICENSE gốc; thư mục con dữ liệu thử và vài tài sản website có license riêng) |
| Phiên bản đã đọc | `394b1490f972f4297604a125a08b40b115da090a` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README, LICENSE, SECURITY.md, decision/engine.go, config/config.yaml, recipe privacy (recipe.dsl, probes.yaml), CONFORMANCE.md và ci.yml; chưa chạy upstream |
| Khoảng trống lấp | Định tuyến mô hình tự host: một API cho nhiều mô hình, chọn theo chính sách; trinh sát ghi bản mới nhất v0.3 là sai, README nêu v0.4 và config mẫu ghi v0.5 |
| Cơ chế đáng học | (1) Bộ máy quyết định đánh giá cây luật AND/OR/NOT trên tín hiệu (từ khoá, modality, câu hỏi do mô hình quyết định…) để chọn mô hình (`pkg/decision/engine.go`). (2) Recipe privacy: yêu cầu nhạy cảm hoặc đáng ngờ giữ trên mô hình cục bộ, chỉ yêu cầu không nhạy cảm cần suy luận sâu mới được ra mô hình đám mây (`config/recipes/privacy/recipe.dsl`). (3) Mỗi recipe bắt buộc có đủ config.yaml, metadata.yaml, recipe.dsl, probes.yaml, README.md; CI tự phát hiện và chạy (`CONFORMANCE.md`). |
| Tiêu chí và cách kiểm | `probes.yaml` đặt ngưỡng chấp nhận: tỉ lệ probe đạt tối thiểu 100%, tỉ lệ quyết định đạt 100%, kèm ngưỡng phủ tín hiệu 21,2% và thuật toán 100%, gọi endpoint xem trước định tuyến. Có hàng chục workflow; đã mở `ci.yml` (kế hoạch theo profile, chạy kiểm theo verification_catalog). Hiệu quả định tuyến theo blog/bài báo của chính dự án (chưa xác minh). |
| Giới hạn và rủi ro | Listener mẫu gắn 0.0.0.0, danh sách `api_keys` mặc định trống nên không có xác thực nếu không cấu hình. README hướng dẫn cài bằng cách tải script bằng curl rồi chuyển thẳng vào bash. Các tín hiệu then chốt dựa trên mô hình phân loại riêng của dự án nên bị đối nghịch nhắm tới (SECURITY.md tự nêu). Recipe privacy tự ghi không chứng minh được backend riêng tư. Đây là dự án rất lớn và đổi nhanh; cần kiểm lại phiên bản trước khi dùng. |
| So với | LiteLLM, Portkey Gateway (cổng thống nhất, ít định tuyến theo nội dung), Claude Code Router (định tuyến cho CLI) |
| Nguồn | [README.md](https://github.com/vllm-project/semantic-router/blob/394b1490f972f4297604a125a08b40b115da090a/README.md) · [LICENSE](https://github.com/vllm-project/semantic-router/blob/394b1490f972f4297604a125a08b40b115da090a/LICENSE) · [SECURITY.md](https://github.com/vllm-project/semantic-router/blob/394b1490f972f4297604a125a08b40b115da090a/SECURITY.md) · [engine.go](https://github.com/vllm-project/semantic-router/blob/394b1490f972f4297604a125a08b40b115da090a/src/semantic-router/pkg/decision/engine.go) · [config.yaml](https://github.com/vllm-project/semantic-router/blob/394b1490f972f4297604a125a08b40b115da090a/config/config.yaml) · [recipe.dsl](https://github.com/vllm-project/semantic-router/blob/394b1490f972f4297604a125a08b40b115da090a/config/recipes/privacy/recipe.dsl) · [probes.yaml](https://github.com/vllm-project/semantic-router/blob/394b1490f972f4297604a125a08b40b115da090a/config/recipes/privacy/probes.yaml) · [CONFORMANCE.md](https://github.com/vllm-project/semantic-router/blob/394b1490f972f4297604a125a08b40b115da090a/config/recipes/CONFORMANCE.md) · [ci.yml](https://github.com/vllm-project/semantic-router/blob/394b1490f972f4297604a125a08b40b115da090a/.github/workflows/ci.yml) |

<a id="n2-ann-benchmarks"></a>

### ANN-Benchmarks

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/erikbern/ann-benchmarks |
| License | MIT |
| Phiên bản đã đọc | `2e081ad32c1eccab72dcb739ad886c310b90f715` (commit 2026-07-10) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc LICENSE, README, `runner.py`, `plotting/metrics.py`, cấu hình và module Vespa, `datasets.py` (URL), workflow benchmarks; chưa chạy upstream |
| Khoảng trống lấp | Benchmark vector DB và ANN có thể tái lập |
| Cơ chế đáng học | - `ann_benchmarks/runner.py`: chạy từng thuật toán trong container (`network_mode=host`, `cpuset_cpus`, `mem_limit`), thử `run_count` lần lấy thời gian tốt nhất, kiểm kết quả không trùng ID, tính khoảng cách thật tới từng ứng viên.<br>- `ann_benchmarks/plotting/metrics.py`: recall là số ứng viên có khoảng cách không vượt `data[count-1] + epsilon` (mặc định 1e-3) chia `count`; thêm biến thể epsilon tương đối, p50/p95/p99/p999 độ trễ, kích thước chỉ mục, thời gian dựng.<br>- Mỗi thuật toán là một thư mục (`algorithms/<tên>/` có Dockerfile và `config.yml` khai báo lưới tham số); lớp bọc Vespa chỉ gọi chỉ mục HNSW (`vespa_ann_benchmark.HnswIndex`), không phải toàn bộ công cụ tìm kiếm. |
| Tiêu chí và cách kiểm | Bảng kết quả trong README ghi "as of April 2025", một CPU, r6i.16xlarge, `--parallelism 31`, tắt hyperthreading (tuyên bố của tác giả, chưa tái lập). CI `benchmarks.yml`: pytest và smoke test từng thư viện trên tập `random-xs-20-angular` (`--max-n-algorithms 3 --runs 2 --timeout 300`) rồi dựng biểu đồ và trang web; kiểm bằng máy cho khung chạy, không cho chất lượng kết quả. |
| Giới hạn và rủi ro | Không còn bảo trì tích cực theo README (commit cuối 2026-07-10; chỉ một commit trong bản clone nông); dữ liệu kết quả ngưng ở 2025-04 nên phiên bản thư viện đã cũ, không dùng để chọn chỉ mục hôm nay mà phải chạy lại. Runner gắn `/var/run/docker.sock` vào container và dùng mạng host nên chỉ chạy trên máy cô lập; tải dataset qua HTTP từ ann-benchmarks.com. Chỉ đo ANN thuần trong bộ nhớ, đơn CPU, không có lọc metadata, cập nhật hay vòng đời chỉ mục. Mô tả trinh sát "chuẩn de facto" là quan điểm, README tự khuyên dùng VIBE. License MIT khớp. |
| So với | MTEB (đo embedding, không đo chỉ mục), pgvector, Qdrant, Milvus (các engine được ann-benchmarks đo, không phải benchmark). |
| Nguồn | [LICENSE](https://github.com/erikbern/ann-benchmarks/blob/2e081ad32c1eccab72dcb739ad886c310b90f715/LICENSE) · [README.md](https://github.com/erikbern/ann-benchmarks/blob/2e081ad32c1eccab72dcb739ad886c310b90f715/README.md) · [runner.py](https://github.com/erikbern/ann-benchmarks/blob/2e081ad32c1eccab72dcb739ad886c310b90f715/ann_benchmarks/runner.py) · [metrics.py](https://github.com/erikbern/ann-benchmarks/blob/2e081ad32c1eccab72dcb739ad886c310b90f715/ann_benchmarks/plotting/metrics.py) · [config.yml](https://github.com/erikbern/ann-benchmarks/blob/2e081ad32c1eccab72dcb739ad886c310b90f715/ann_benchmarks/algorithms/vespa/config.yml) · [module.py](https://github.com/erikbern/ann-benchmarks/blob/2e081ad32c1eccab72dcb739ad886c310b90f715/ann_benchmarks/algorithms/vespa/module.py) · [datasets.py](https://github.com/erikbern/ann-benchmarks/blob/2e081ad32c1eccab72dcb739ad886c310b90f715/ann_benchmarks/datasets.py) · [benchmarks.yml](https://github.com/erikbern/ann-benchmarks/blob/2e081ad32c1eccab72dcb739ad886c310b90f715/.github/workflows/benchmarks.yml) |

<a id="n2-vespa"></a>

### Vespa

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/vespa-engine/vespa |
| License | Apache-2.0 |
| Phiên bản đã đọc | `86a76a60d710aa41ac660763435cf82c13775f04` (commit 2026-11-24) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc LICENSE, README, AI_POLICY, ERRATA, `Reindexer.java`, hai validator đổi cấu hình, `hnsw_index.h`, workflow extended-pr-build (phần đầu); chưa chạy upstream |
| Khoảng trống lấp | Vòng đời chỉ mục vector (di trú, đổi embedding, reindex, xóa dữ liệu) |
| Cơ chế đáng học | - `clustercontroller-reindexer/.../Reindexer.java`: với từng loại tài liệu "ready", mở visitor session chống lại cụm nội dung, lưu `ProgressToken` mỗi 60 giây qua `ReindexingCurator`, trạng thái READY/RUNNING/FAILED/SUCCESSFUL, thử lại sau thời gian chờ 10 phút khi lỗi, tốc độ cấu hình được.<br>- `IndexingScriptChangeValidator.java`: so script lập chỉ mục cũ và mới của từng trường; khác nhau thì phát `VespaReindexAction` kèm thông điệp mô tả (thêm trường ngoài tài liệu cũng vậy), tức việc đổi embedding hay tiền xử lý buộc reindex được phát hiện lúc deploy.<br>- `AttributeChangeValidator.java`: đổi `distance-metric`, bật/tắt `indexing: index` (HNSW), `max-links-per-node`, `neighbors-to-explore-at-insert` được phân loại thành restart hoặc hành động tương ứng; `hnsw_index.h` ghi HNSW một luồng ghi nhiều luồng đọc không khóa và có "điều chỉnh để hỗ trợ xóa đúng" (TODO chưa mô tả chi tiết). |
| Tiêu chí và cách kiểm | Kiểm bằng máy: các test đơn vị cạnh mã (`ReindexerTest`, `ReindexingMaintainerTest`, `AttributeChangeValidatorTest`, `IndexingScriptChangeValidatorTest`, chỉ thấy tên tệp, chưa đọc ca thử). Workflow GitHub chỉ là phụ (link checker, bats cho shell, build mở rộng cho PR); build chính theo badge README là Buildkite và factory.vespa.ai (chưa xác minh). Chưa có tiêu chí recall hay độ trễ từ repo này; số hiệu năng chỉ là tuyên bố trong tài liệu ngoài. |
| Giới hạn và rủi ro | License: Apache-2.0 toàn repo (NOTICES liệt kê thành phần bên thứ ba). `ERRATA.md` ghi lỗi hỏng bộ nhớ hiếm khi truy vấn HNSW kết hợp trường chỉ mục và nhiều luồng mỗi truy vấn (8.78.54 đến 8.116.25 chưa vá), cho thấy cần giữ phiên bản mới. Số `VERSION` ghi 8.0.0 chỉ là giá trị giữ chỗ, bản phát hành thật tạo từ master mỗi sáng. `AI_POLICY.md` yêu cầu con người mở issue/PR. Triển khai thật cần JVM, cụm nhiều nút, đội vận hành; có dịch vụ đám mây trả phí tách biệt. Mô tả trinh sát "tìm kiếm lai có cập nhật thời gian thực" đúng ở mức README; phần di trú giữa hai engine hay xóa dữ liệu sạch chưa kiểm ở đây (chưa xác minh). |
| So với | Qdrant, Milvus, Weaviate (chỉ mục vector chuyên dụng, nhẹ vận hành hơn), Elasticsearch (tìm kiếm văn bản kèm vector), pgvector (mở rộng PostgreSQL). |
| Nguồn | [LICENSE](https://github.com/vespa-engine/vespa/blob/86a76a60d710aa41ac660763435cf82c13775f04/LICENSE) · [README.md](https://github.com/vespa-engine/vespa/blob/86a76a60d710aa41ac660763435cf82c13775f04/README.md) · [AI_POLICY.md](https://github.com/vespa-engine/vespa/blob/86a76a60d710aa41ac660763435cf82c13775f04/AI_POLICY.md) · [ERRATA.md](https://github.com/vespa-engine/vespa/blob/86a76a60d710aa41ac660763435cf82c13775f04/ERRATA.md) · [Reindexer.java](https://github.com/vespa-engine/vespa/blob/86a76a60d710aa41ac660763435cf82c13775f04/clustercontroller-reindexer/src/main/java/ai/vespa/reindexing/Reindexer.java) · [IndexingScriptChangeValidator.java](https://github.com/vespa-engine/vespa/blob/86a76a60d710aa41ac660763435cf82c13775f04/config-model/src/main/java/com/yahoo/vespa/model/application/validation/change/search/IndexingScriptChangeValidator.java) · [AttributeChangeValidator.java](https://github.com/vespa-engine/vespa/blob/86a76a60d710aa41ac660763435cf82c13775f04/config-model/src/main/java/com/yahoo/vespa/model/application/validation/change/search/AttributeChangeValidator.java) · [hnsw_index.h](https://github.com/vespa-engine/vespa/blob/86a76a60d710aa41ac660763435cf82c13775f04/searchlib/src/vespa/searchlib/tensor/hnsw_index.h) · [extended-pr-build.yml](https://github.com/vespa-engine/vespa/blob/86a76a60d710aa41ac660763435cf82c13775f04/.github/workflows/extended-pr-build.yml) |

<a id="n2-ultrarag"></a>

### UltraRAG

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/OpenBMB/UltraRAG |
| License | Apache-2.0 |
| Phiên bản đã đọc | `5f48fff03c749c04b804cd2b0505836b03ca1a1d` (commit 2026-11-07) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, LICENSE.txt, pyproject.toml, AGENTS.md, ci-smoke.yml; chưa chạy upstream |
| Khoảng trống lấp | Tái lập thí nghiệm RAG bằng cấu hình và so hai run truy hồi có p-value. Không lấp được khoảng trống đo hallucination/groundedness như trinh sát gợi ý |
| Cơ chế đáng học | • Pipeline là YAML (`examples/experiments/*.yaml`: danh sách `servers` và `pipeline`), `ultrarag build` sinh tham số/cấu hình server rồi `run` thực thi (AGENTS.md, `src/ultrarag/client.py` chỉ đọc qua AGENTS.md).<br>• `servers/evaluation/src/evaluation.py` cài độ đo QA (acc, em, coverem, stringem, f1, rouge-1/2/L) và truy hồi qua pytrec_eval (mrr, map, recall, ndcg, precision tại ks cấu hình trong `parameter.yaml`).<br>• `evaluate_trec_pvalue` dùng kiểm định hoán vị dấu hai phía (`_permutation_test_two_sided`, mặc định 10000 lần, không đặt seed trong hàm) trên chênh lệch theo truy vấn giữa `run_new` và `run_old`.<br>• Chế độ `--no-mcp` gọi trực tiếp đăng ký cục bộ; CI xác minh lõi cài đặt không kéo gói `fastmcp`/`mcp`. |
| Tiêu chí và cách kiểm | CI `ci-smoke.yml` (đã mở): `uv lock --check`, build và chạy pipeline sayhello cả có và không MCP, pytest `tests` + `servers/generation/tests` + `servers/retriever/tests`, ruff check và format --check trên `src/ultrarag`; chạy trên Python 3.11 và 3.12. Không có ngưỡng chất lượng RAG trong CI; các độ đo là công cụ để người dùng tự chạy. |
| Giới hạn và rủi ro | Apache-2.0 (LICENSE.txt, đã đọc). Không thấy độ đo groundedness/faithfulness/hallucination: grep không ra trong mã và YAML (kết luận phạm vi grep, không chứng minh toàn repo). Python giới hạn `>=3.11,<3.13`. Phụ thuộc retriever nặng (faiss-gpu, infinity-emb) và có đường gọi dịch vụ ngoài (exa_py, mô hình qua API) tùy cấu hình. README tuyên bố UI/IDE và AI assistant: (chưa xác minh). Chưa kiểm telemetry của UI frontend. |
| So với | ragas-rag-metrics và ragas (đo faithfulness dùng LLM, thứ UltraRAG không có); ragflow (sản phẩm RAG đóng gói, ít tái lập thí nghiệm hơn); lightrag và graphrag (RAG đồ thị, không phải khung đo) |
| Nguồn | [README.md](https://github.com/OpenBMB/UltraRAG/blob/5f48fff03c749c04b804cd2b0505836b03ca1a1d/README.md) · [LICENSE.txt](https://github.com/OpenBMB/UltraRAG/blob/5f48fff03c749c04b804cd2b0505836b03ca1a1d/LICENSE.txt) · [pyproject.toml](https://github.com/OpenBMB/UltraRAG/blob/5f48fff03c749c04b804cd2b0505836b03ca1a1d/pyproject.toml) · [AGENTS.md](https://github.com/OpenBMB/UltraRAG/blob/5f48fff03c749c04b804cd2b0505836b03ca1a1d/AGENTS.md) · [ci-smoke.yml](https://github.com/OpenBMB/UltraRAG/blob/5f48fff03c749c04b804cd2b0505836b03ca1a1d/.github/workflows/ci-smoke.yml) · [evaluation.py](https://github.com/OpenBMB/UltraRAG/blob/5f48fff03c749c04b804cd2b0505836b03ca1a1d/servers/evaluation/src/evaluation.py) · [parameter.yaml](https://github.com/OpenBMB/UltraRAG/blob/5f48fff03c749c04b804cd2b0505836b03ca1a1d/servers/evaluation/parameter.yaml) · [eval_trec_pvalue.yaml](https://github.com/OpenBMB/UltraRAG/blob/5f48fff03c749c04b804cd2b0505836b03ca1a1d/examples/experiments/eval_trec_pvalue.yaml) · [test_citation_pipeline.py](https://github.com/OpenBMB/UltraRAG/blob/5f48fff03c749c04b804cd2b0505836b03ca1a1d/tests/test_citation_pipeline.py) |

<a id="n2-nvidia-dynamo"></a>

### NVIDIA Dynamo

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/ai-dynamo/dynamo |
| License | Apache-2.0 |
| Phiên bản đã đọc | `28697ef5c4115d2fd5793b8f1065ed711e5459cc` (commit 2026-11-24) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, LICENSE, scorer.rs, default.rs, throughput_scaling.py; chưa chạy upstream |
| Khoảng trống lấp | Vận hành suy luận cấp cụm: định tuyến theo KV, autoscaling theo SLA, phục vụ tách prefill/decode |
| Cơ chế đáng học | • `default/scorer.rs`: logit mỗi worker = `prefill_load_scale` nhân khối prefill còn lại (sau khi trừ credit từ overlap device/host/disk/shared-cache) cộng chi phí decode và số request đang chạy; chọn worker chi phí thấp, có nhiệt độ lấy mẫu `router_temperature`.<br>• Chính sách chọn worker là plugin (`lib/router-plugins/builtin`, `default.rs` dựng từ scorer + picker; tham số vá lúc chạy qua `PATCH /router_policy` theo chú thích trong `default.rs`).<br>• `planner/core/throughput_scaling.py`: quyết định replica theo nhu cầu rps/isl/osl dự đoán, kẹp bước tăng giảm bằng `max_throughput_scaling_replicas` và cảnh báo khi bị kẹp.<br>• `container/compliance`: sinh NOTICES và đối chiếu license các phụ thuộc (có `license_overrides.yaml`), một mẫu cổng tuân thủ cho image phân phối. |
| Tiêu chí và cách kiểm | CI rất lớn (hàng chục workflow đã liệt kê; mở `pre-merge.yml` đọc cấu hình, các job còn lại chưa mở): pre-merge, nightly, đo hiệu năng recipe, kiểm tuân thủ license, CodeQL. Các con số README (7x, 750x, 2x TTFT, 80% ít vi phạm SLA) là tuyên bố của NVIDIA/đối tác, dẫn nguồn ngoài **(chưa xác minh)**; chưa chạy benchmark nào. Việc test Rust/Python có chạy ở GPU thật hay mocker: chưa đọc. |
| Giới hạn và rủi ro | License: LICENSE gốc Apache-2.0 nhưng bốn dòng đầu là NOTICE về dữ liệu test DeepSeek-V3.2 (có LICENSE riêng trong `lib/llm/tests/data/deepseek-v3.2`), nên công cụ quét tự động ra NOASSERTION. Có thư mục con có LICENSE riêng (`lib/runtime`, `lib/bindings/python`, `deploy/operator`, `gyms/planner-gym`) và danh mục tuân thủ có mục `LicenseRef-NVIDIA-Proprietary` cho phụ thuộc image (CUDA): đọc kỹ trước khi phân phối image. Nặng vận hành: cần cụm GPU, K8s operator, etcd/NATS (chưa xác minh). Có xuất metric OTLP/Prometheus cục bộ theo cấu hình; chưa tìm thấy telemetry phone-home trong phần đã đọc. Repo thay đổi hàng ngày (commit 2026-11-24), API còn biến động. |
| So với | vllm, sglang (engine mà Dynamo bọc phía trên); llm-d và kserve (cùng nhiệm vụ điều phối trên K8s, router/EPP khác); lmcache (tầng KV-cache dùng chung, bổ sung) |
| Nguồn | [README.md](https://github.com/ai-dynamo/dynamo/blob/28697ef5c4115d2fd5793b8f1065ed711e5459cc/README.md) · [LICENSE](https://github.com/ai-dynamo/dynamo/blob/28697ef5c4115d2fd5793b8f1065ed711e5459cc/LICENSE) · [scorer.rs](https://github.com/ai-dynamo/dynamo/blob/28697ef5c4115d2fd5793b8f1065ed711e5459cc/lib/router-plugins/builtin/src/default/scorer.rs) · [default.rs](https://github.com/ai-dynamo/dynamo/blob/28697ef5c4115d2fd5793b8f1065ed711e5459cc/lib/router-plugins/builtin/src/default.rs) · [throughput_scaling.py](https://github.com/ai-dynamo/dynamo/blob/28697ef5c4115d2fd5793b8f1065ed711e5459cc/components/src/dynamo/planner/core/throughput_scaling.py) · [license_overrides.yaml](https://github.com/ai-dynamo/dynamo/blob/28697ef5c4115d2fd5793b8f1065ed711e5459cc/container/compliance/license_overrides.yaml) · [pre-merge.yml](https://github.com/ai-dynamo/dynamo/blob/28697ef5c4115d2fd5793b8f1065ed711e5459cc/.github/workflows/pre-merge.yml) · [SECURITY.md](https://github.com/ai-dynamo/dynamo/blob/28697ef5c4115d2fd5793b8f1065ed711e5459cc/SECURITY.md) |

<a id="n2-gptcache"></a>

### GPTCache

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/zilliztech/GPTCache |
| License | MIT |
| Phiên bản đã đọc | `a74ac654473f7bf4109118e8576945161616e17a` (commit 2026-09-22) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, LICENSE, adapter.py, config.py, post.py; chưa chạy upstream |
| Khoảng trống lấp | Rủi ro trúng cache sai và đo chi phí/độ chính xác của cache ngữ nghĩa (khoảng trống trinh sát gọi là đa phương thức/VLM chưa đúng: repo là cache văn bản cho LLM và có adapter ảnh phụ) |
| Cơ chế đáng học | • `adapter/adapter.py::adapt`: tiền xử lý, embedding, `data_manager.search(top_k)`, chấm từng ứng viên bằng `similarity_evaluation.evaluation`, giữ ứng viên có điểm đạt `rank_threshold`, rồi hậu xử lý; `cache_skip`/`temperature` để bỏ qua cache nhưng vẫn ghi.<br>• Điểm khoảng cách của `SearchDistanceEvaluation` (`max_distance=4.0` mặc định) chỉ phản ánh khoảng cách embedding, không xét thực thể, con số hay ràng buộc của yêu cầu mới; đây là nguồn lỗi trúng sai.<br>• `processor/post.py::LlmVerifier` (và `llm_semantic_verification`): hỏi LLM "có khớp hoàn toàn không, chỉ trả yes/no, không chắc thì no", chỉ `yes` mới trả cache, mọi lỗi gọi thì coi như miss.<br>• `reuse_compatibility`: dữ liệu 1.536 bộ ba (yêu cầu hiện tại, yêu cầu cache, câu trả lời), nhãn reuse/reject do mô hình gán rồi mô hình thứ hai duyệt lại các ca lệch, kèm `benchmark.py validate/score` chấm lại nhãn, kèm baseline JEV và SBERT cross-encoder. |
| Tiêu chí và cách kiểm | `benchmark.py score` tính hệ thống-hit, đúng/sai-reuse, precision/recall theo `--threshold` (mặc định 0.70) từ file dự đoán; `validate` kiểm dữ liệu. Nhãn là mô hình gán, README nói rõ không phải vàng do người (đã đọc); số liệu JEV/SBERT là kết quả tác giả công bố, chưa chạy lại **(chưa xác minh)**. Benchmark loại trừ lỗi đúng/sai của nội dung câu trả lời. CI `unit_test_main.yaml` (đã đọc) chạy pytest với Postgres, Redis, DynamoDB local, Mongo trên Python 3.8, ubuntu-20.04, bỏ qua test embedding và processor; không có CI cho benchmark. |
| Giới hạn và rủi ro | MIT (LICENSE đã đọc). Phần JEV phụ thuộc dịch vụ trả phí/khóa `TYPESAFE_API_KEY` và gửi nội dung yêu cầu, yêu cầu cache, câu trả lời (kèm ngày) ra ngoài máy: không dùng cho dữ liệu nhạy cảm; lỗi mạng trả điểm 0.0 (miss, an toàn). Bản phát hành 0.1.44, CI cũ (Python 3.8, ubuntu-20.04), commit cuối 2026-09-22 nên bảo trì chậm. Mặc định ngưỡng 0.8 với bộ chấm khoảng cách có thể trả lời sai cho câu hỏi gần nghĩa nhưng khác thực thể. Dữ liệu benchmark lấy từ vCache (SemBenchmark), điều khoản dataset chưa đọc. |
| So với | lmcache (cache KV tầng engine, không cache câu trả lời); litellm (gateway có cache, cần đối chiếu cơ chế); ragas-rag-metrics (đo chất lượng, không phải cache) |
| Nguồn | [README.md](https://github.com/zilliztech/GPTCache/blob/a74ac654473f7bf4109118e8576945161616e17a/README.md) · [LICENSE](https://github.com/zilliztech/GPTCache/blob/a74ac654473f7bf4109118e8576945161616e17a/LICENSE) · [adapter.py](https://github.com/zilliztech/GPTCache/blob/a74ac654473f7bf4109118e8576945161616e17a/gptcache/adapter/adapter.py) · [config.py](https://github.com/zilliztech/GPTCache/blob/a74ac654473f7bf4109118e8576945161616e17a/gptcache/config.py) · [post.py](https://github.com/zilliztech/GPTCache/blob/a74ac654473f7bf4109118e8576945161616e17a/gptcache/processor/post.py) · [distance.py](https://github.com/zilliztech/GPTCache/blob/a74ac654473f7bf4109118e8576945161616e17a/gptcache/similarity_evaluation/distance.py) · [jev.py](https://github.com/zilliztech/GPTCache/blob/a74ac654473f7bf4109118e8576945161616e17a/gptcache/similarity_evaluation/jev.py) · [report.py](https://github.com/zilliztech/GPTCache/blob/a74ac654473f7bf4109118e8576945161616e17a/gptcache/report.py) · [unit_test_main.yaml](https://github.com/zilliztech/GPTCache/blob/a74ac654473f7bf4109118e8576945161616e17a/.github/workflows/unit_test_main.yaml) · [README.md](https://github.com/zilliztech/GPTCache/blob/a74ac654473f7bf4109118e8576945161616e17a/examples/benchmark/reuse_compatibility/README.md) · [RERANKER_COMPARISON.md](https://github.com/zilliztech/GPTCache/blob/a74ac654473f7bf4109118e8576945161616e17a/examples/benchmark/reuse_compatibility/RERANKER_COMPARISON.md) |
