# 22 · Motion Design & Animation bằng code: launch video, hậu kỳ, hoạt hình ngắn, web UI motion

> Mục này mở ra từ danh sách 15 repo người dùng gửi ("15 repo GitHub biến Claude Opus 5.5 thành motion design studio", 2026-10-12) cộng link `tejashmakwana/motionmaxxing`. Mỗi repo được đọc trực tiếp (README, SKILL.md, commits, tác giả) và đối chiếu với directory/blog bên ngoài; **mọi claim trong bài đăng gốc đều được kiểm lại** (mục 7). Liên quan: mục 19 (OpenMontage, làn sóng video skill), 06 (UI/UX, Taste Skill, Anatomy), 20 (plugin/skill), 03 (evaluator loop).

---

## 0. Tóm tắt 60 giây

- Toàn bộ nhóm này là **"video as code"**: agent viết HTML/CSS/JS (GSAP, canvas, three.js, Remotion/React), một engine seek từng frame trong **headless Chromium** (Puppeteer/Playwright), **FFmpeg** ghép + master âm thanh (-14 LUFS). Không có model sinh video nào ở đây; "AI" là coding agent + skill có gu.
- Ba tầng: **nền tảng chính thức** (HyperFrames 61k★ của HeyGen, Remotion 63k★, GSAP skills 16k★, Motion 34k★, LottieFiles skill 2k★) → **skill pack cộng đồng** (10 repo, 114–1.300★, phần lớn 1–3 tuần tuổi, ra đời ngay sau Opus 5.5 ngày 22/9/2026) → **kit dạy học/bán khóa** (hyperframes-student-kit, Barty-Bart).
- Mẫu chung đáng học: **storyboard phải được duyệt trước khi render**, **timeline.json là nguồn sự thật** cho scene/audio/review, **contact sheet 1 frame/beat để agent tự soi**, **quality gate bằng script** (lint DOM, LUFS, collision), **"never claim done without re-render"**.
- Bài đăng gốc phóng đại ở vài chỗ: không repo nào "chỉ cần đưa link sản phẩm"; "120fps" của Motion là marketing; Remotion chính xác theo **frame** chứ không phải mili-giây; "Netflix engineers" là bịa; "5 prompt" thực ra "5 iterations".
- Coverage độc lập gần bằng 0 cho 10 repo cộng đồng; số sao tăng nhanh phần lớn nhờ bài đăng viral. Dùng được, nhưng coi là **thử nghiệm cá nhân**, không phải thư viện production.

---

## 1. Bản đồ 16 repo

| # | Repo | ★ / fork (12/10/2026) | Tuổi · commit | License | Loại | Renderer |
|---|---|---|---|---|---|---|
| A1 | AbubakrChan/product-launch-motion | 162 / 24 | 27/7/2026 · 12 | MIT + NOTICE | 1 SKILL.md | HTML/GSAP → HyperFrames hoặc Remotion → FFmpeg |
| A2 | charlie947/motion-graphics-skills | 214 / 36 | 26/9–11/10 · 28 | MIT | 15 skill | HyperFrames hoặc ffmpeg+Chrome (không bundle) |
| A3 | howseen-ai/claude-motion-design | 450 / 53 | 27/9–2/10 · 32 | MIT | 1 skill + Python | Playwright + ffmpeg tmix |
| B1 | nateherkai/hyperframes-student-kit | 1.300 / 388 | 18/4, republish 8/9 · ~13 | có LICENSE (loại chưa rõ) | workspace 15 skill | HyperFrames/GSAP |
| B2 | Barty-Bart/motion-graphics | 610 / 106 | 25/9–12/10 · 5 | MIT | 5 skill | Playwright + ffmpeg; SAM 2.1 local |
| C1 | cth9191/animate | 507 / 84 | 4–5/10 · 10 | MIT | skill + plugin | canvas → Playwright → ffmpeg |
| C2 | whaleyxbt/claude-motion | 325 / 35 | 29/9–9/10 · 11 | MIT (+Remotion) | 4 skill + AGENTS.md | Remotion; web-sims Chromium 60fps; SFX Python |
| C3 | haidrrrry/claude-remotion-skill | 390 / 43 | 13/6–12/8 · 9 | MIT (+Remotion) | 1 skill + .skill | Remotion 30fps |
| D1 | motiondivision/motion | 34.000 / 1.400 | 2018 (Framer Motion) · 8.267 | MIT; Motion+ trả phí | thư viện | WAAPI + ScrollTimeline, fallback JS |
| D2 | 199-biotechnologies/motion-dev-animations-skill | 160 / 28 | 7/11/2025 · 6 | MIT | 1 SKILL.md | sinh code Motion v11 (cũ) |
| E1 | heygen-com/hyperframes | 61.100 / 5.500 | 10/3/2026 · 5.483 | Apache-2.0 | engine + CLI + 21 skill | Puppeteer Chrome + FFmpeg; Lambda; cloud |
| E2 | remotion-dev/remotion | 63.400 / 5.000 | 6/2020 · 38.677 | Remotion License (free ≤3 nhân viên) | framework React | Chrome + FFmpeg; Lambda |
| E3 | remotion-dev/skills | 5.000 / 556 | 19/1/2026 · 88 | không có LICENSE (theo Remotion) | 12 skill | – |
| E4 | greensock/gsap-skills | 16.200 / 954 | 4/3/2026 · 24 | MIT (GSAP: Standard License) | 8 skill | – |
| E5 | LottieFiles/motion-design-skill | 2.100 / 133 | 12/3/2026 · 4 | MIT | 1 skill + 16 reference | – (nguyên lý, không thư viện) |
| + | Tejashmakwana/motionmaxxing | 114 / 13 | 6/10/2026 · 2 | Apache-2.0 | 1 SKILL.md | HTML+GSAP → headless Chrome + ffmpeg (HyperFrames hoặc plain) |

---

## 2. Nền tảng chính thức (nhóm E)

### 2.1 HyperFrames (HeyGen) — "Write HTML. Render video. Built for agents."

- **Cơ chế:** composition là `index.html` thuần; timing bằng `data-start`, `data-duration`, `data-track-index`, `class="clip"`; adapter GSAP (mặc định), CSS, Lottie, Three.js, Anime.js, WAAPI. `@hyperframes/engine` seek timeline tới từng frame trong **headless Chrome (Puppeteer)**, chụp, FFmpeg encode; `producer` trộn audio. Tất định. Chạy local/Docker/AWS Lambda (`@hyperframes/aws-lambda`) hoặc `cloud render` do HeyGen host. Xuất MP4/MOV/WebM/GIF/PNG.
- **CLI:** `npx hyperframes init|preview|render|lint|check|snapshot|publish|doctor|catalog|add|keyframes|skills update|cloud render|lambda …`. Yêu cầu Node 22+, FFmpeg; Git LFS tùy chọn (~240MB baseline).
- **Skill:** 21 skill (README; bảng liệt kê 20): router `/hyperframes`, 10 workflow (`/product-launch-video`, `/faceless-explainer`, `/pr-to-video`, `/embedded-captions`, `/talking-head-recut`, `/motion-graphics`, `/music-to-video`, `/slideshow`, `/general-video`, `/remotion-to-hyperframes` ~80% dịch máy), 9 domain skill (`-core`, `-animation`, `-keyframes`, `-creative`, `/media-use`, `-cli`, `-audio`, `-registry`, `/figma`). Cài `npx skills add heygen-com/hyperframes` hoặc `claude plugin install hyperframes@hyperframes`. Host: Claude Code, Codex, Cursor, Gemini CLI, IBM Bob…
- **Lịch sử:** tạo 10/3/2026, npm 0.1.0 ngày 23/3, mở nguồn Apache-2.0 (HeyGen April 2026 release), 6/2026 thêm 9 workflow skill + cloud render + Claude MCP connector, 7/2026 nằm trong HeyGen Video Agent, KeyFrames mở nguồn, Figma skill. Sao: ~21,6k tháng đầu → 32,5k (1/7) → 57,4k (6/10) → **61,1k (12/10)**. Vẫn **0.8.x pre-1.0**, 180 PR mở. Adopter nêu tên: tldraw, TanStack.
- **So với Remotion (chính README):** "Remotion đặt cược vào React component; HyperFrames đặt cược vào HTML thuần"; thừa nhận Remotion Lambda chín hơn.
- **Rủi ro:** stack nặng (Node 22, Chrome, FFmpeg); media library / cloud render / Video Agent là tính năng cần tài khoản HeyGen (lực hút lock-in); claim "rẻ hơn 91%" của bên thứ ba chưa kiểm chứng. `hyperframes-student-kit` **không phải** repo HeyGen.

### 2.2 Remotion — video bằng React, đơn vị thời gian là frame

- `useCurrentFrame()`, `durationInFrames`, `fps` trong `<Composition>`; headless Chrome chụp từng frame, FFmpeg encode (Node API, CLI, **Lambda** render hàng loạt, Vercel, WebCodecs client-side). Hiện **v4** (v4.0.534, 7/10/2026; release vài ngày/lần), v5 chưa ra; 63,4k★, 38.677 commit, 162 issue.
- **License:** không phải OSI. Free cho cá nhân, công ty **≤3 nhân viên**, phi lợi nhuận, đánh giá; còn lại cần Company License (Creators $25/seat/tháng; Automators $0,01/render, tối thiểu $100/tháng; Enterprise từ $500/tháng; remotion.pro/license 10/2026). Sẽ "đổi nhẹ" ở v5.
- **Cho agent:** tagline "Video tools for the agent era"; ba luồng: agentic (coding agent + skill/plugin), interactive (Studio kéo-thả ghi ngược vào code), programmatic. **MCP server đã deprecated** (hosted MCP tắt không sớm hơn 31/8/2026) vì stale, Remotion trả token, agent gọi không ổn, trùng `/remotion-docs` skill. Media Parser deprecated 1/2/2026 → Mediabunny. Remotion Recorder: app quay facecam+screen (4 nguồn, caption Whisper.cpp local, cắt im lặng).
- **Sửa claim:** chính xác theo **frame** (33,3 ms ở 30fps), không phải "mili-giây".

### 2.3 remotion-dev/skills — 12 skill chính thức

`/remotion-best-practices` (router "Skills 2.0": chỉ nạp context liên quan), `/remotion-create`, `/remotion-markup` (composition, animation, layout, typography, media, effects, audio, fonts, timing), `/remotion-studio`, `/remotion-render`, `/remotion-maps` (Mapbox, MapLibre, MapTiler, GeoJSON, CesiumJS), `/remotion-captions`, `/remotion-saas`, `/remotion-interactivity`, `/remotion-docs`, `/remotion-upgrade`, `/remotion-multimedia` (Mediabunny). Host chính thức: **Claude Code, Codex, Kimi Code, Cursor**; `npx skills add remotion-dev/skills` hoặc opt-in khi `bun create video`. Repo mirror tự động từ `packages/skills` của monorepo (commit "Update template" vài ngày/lần) → **không có LICENSE riêng**, nội dung trôi theo thời gian.

### 2.4 greensock/gsap-skills — 8 skill chính thức của GSAP

- `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-plugins` (ScrollTo, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText, ScrambleText, MorphSVG, physics, CustomEase, GSDevTools…), `gsap-utils`, `gsap-react` (`useGSAP`, `gsap.context()`, SSR), `gsap-performance`, `gsap-frameworks`; kèm `.claude-plugin/`, `.cursor-plugin/`, `copilot-instructions.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `skills/llms.txt`. Host: Cursor, Claude Code, Codex, Windsurf, Copilot, Google Antigravity, OpenCode, Pi ("40+ agent"). 16,2k★ nhưng chỉ 24 commit, không commit code từ 4/2026; gittrend: 128 ngày trending.
- **Licensing (đã xác minh):** Webflow mua GSAP mùa thu 2024; **29–30/4/2025** (GSAP 3.13) GSAP "100% free kể cả thương mại", mọi plugin Club (SplitText, MorphSVG, ScrollSmoother…) vào gói npm `gsap` công khai, `gsap-trial` bỏ. Vẫn là **license độc quyền miễn phí**, không phải open source: cấm dùng trong công cụ animation no-code cạnh tranh với Webflow, cấm reverse engineering. Skill repo thì MIT.

### 2.5 LottieFiles/motion-design-skill — nguyên lý, không thư viện

- 1 SKILL.md v1.0.0 + 16 reference: `director/` (core-philosophy, decision-framework, **12 nguyên lý Disney cho UI**, motion-personality, emotion-mapping, choreography, narrative-structure, context-adaptation), `patterns/` (entrance-exit, state-feedback, ambient-continuous, multi-element), `reference/` (timing-easing-tables, property-selection, quality-checklist, troubleshooting).
- Nội dung cụ thể: checklist 8 bước (mục tiêu cảm xúc → personality → property chính → duration → họ easing → hero/staging → lớp phụ + ambient → "1/3 rules"); 4 archetype (Playful 150–300ms ease-out-back; Premium 350–600ms; Corporate 200–400ms mặc định UI; Energetic 100–250ms ease-out-expo); bảng duration (tooltip 80–120ms … reveal 600–1200ms); entrance ease-out, exit ease-in; không linear cho chuyển động không gian; không opacity-only cho state quan trọng; stagger tổng <500ms.
- Thư viện-agnostic (CSS, Framer Motion, GSAP, Lottie, Spring); **không sinh file Lottie**; LottieFiles định vị là "judgment" đi kèm Lottie Creator MCP (blog 15/4/2026: "MCP cung cấp tool, skill cung cấp phán đoán"). 2,1k★, **4 commit, 1 contributor**, không cập nhật từ 5/2026; trendshift +1.108★ (13/8–12/10).

### 2.6 Motion (motiondivision/motion) — Framer Motion độc lập

- Matt Perry tách khỏi Framer **12/11/2024** ("Framer Motion is now independent, introducing Motion") sau 6 năm; Framer sponsor đầu, Tailwind thứ hai; lý do: dùng ngoài React (vanilla, Vue). Motion for Vue 19/3/2025 (`motion-v`). Import `motion/react` thay `framer-motion` (npm `framer-motion` 14.1.0 vẫn phát hành song song). Tag **v14.1.0 (9/10/2026)**, v14.0.0 (2/10) — churn 13→14 trong một tuần. Sponsor: Framer, Cursor, Linear, Figma, Sanity, Clerk.
- **Engine hybrid:** WAAPI + ScrollTimeline cho transform/opacity/filter/clipPath chạy trên compositor; fallback JS cho spring, gesture, layout. "120fps" = chạy mượt tới tần số quét màn hình 120Hz, **không phải benchmark**, không áp dụng cho phần JS-driven.
- **Motion+** (motion.dev/plus): Solo $399 một lần, Team theo seat; 490+ example, 110+ tutorial, component premium (Carousel, AnimateNumber, Ticker, Cursor, Typewriter, ScrambleText, splitText, Curtains), Motion UI 30 section shadcn, AI Kit (transition editor, CSS spring), Discord riêng. **AI chính thức:** `npx motion-ai` cài skill `/motion` (+ `/motion-audit`, `/css-spring`, `/see-transition`), MCP `mcp.motion.dev`, `motion.dev/llms.txt`. Rủi ro: docs/example ngày càng sau paywall.

---

## 3. Launch video (nhóm A)

### 3.1 product-launch-motion (AbubakrChan) — "director's discipline, not a template"

- 1 SKILL.md; 12 reference (direction, story, sync, motion, camera, look, sound, QA, 14-shot catalog, **34 traps**, shipping, renderer contract); 8 script (`assemble`, `transitions`, `wire-audio`, `wire-grade`, `level-sfx`, `word-timings.mjs`, `master.sh`, `verify-cue.sh`); template `film.example.json`, `cues.example.json`, `BRIEF.md`, `frame-skeleton.html`; `evals/` (BASELINE.md, evals.json).
- **14 bước:** intake → BRIEF.md → 3 creative direction → **truth pass** (screenshot/số liệu thật) → SCRIPT.md 40–60s → VO → word timings → STORYBOARD.md → build → assemble → gates → render/master → verify → ship (bản dọc, caption, poster). Mỗi shot một HTML/GSAP; HyperFrames (mặc định) hoặc Remotion render; FFmpeg master 2-pass loudnorm -14 LUFS / -1 dBTP.
- **VO khớp từng từ ("Law 2"):** TTS tự chọn (Kokoro local, tự thu, ElevenLabs) → Whisper cho word timestamp → `audio/cues.json`; mỗi reveal khóa vào một từ. **Camera:** rig 2 node GSAP (dolly, parallax, orbit, rack focus, whip pan, zoom-to-detail); Three.js chỉ cho 1 hero shot. **Grade:** grain giữ qua frame, bloom/halation, chromatic aberration, light sweep, vignette.
- Phim tham chiếu 45s/11 shot render ~51s trên Mac M (phim thuộc khách hàng, không tái dùng). Commit "Correct every claim two audits could not verify" cho thấy tác giả tự audit README. 0 issue, **không có coverage độc lập**.

### 3.2 motion-graphics-skills (charlie947) — 15 skill, không renderer

- brand-intake (viết `brand.md` + `MOTION.md` mọi skill đọc trước), motion-brief-writer, reference-to-motion, motion-prompt-writer, launch-video, **apple-launch-film** (trigger "Apple keynote", có thể audit bằng skill `apple-design` bên thứ ba), vox-explainer, **animated-chart**, milestone-reveal, motion-effects (16 effect loop 8s), title-sequence-3d, model-showdown (1 brief qua 3 model), newsletter-promo, loop-cover, **reel-export** (9:16, safe zone). Số đếm lệch trong chính repo (About 13, README 15/"Fourteen").
- Mỗi skill sinh HTML/CSS/JS theo hợp đồng `window.seek()`; cần HyperFrames hoặc ffmpeg+Chrome để ra MP4. Host Claude Code, Codex (`.agents/skills`), Claude Desktop (zip); không Cursor. Không TTS, không beat-sync, không tách nền. README khuyên **Opus 5.5 qua `/model`**; "không cần API key".
- Tác giả Charlie Hills (MarTech AI Substack, 71k reader tự nhận; `social-media-skills` 4k★); Substack "Opus 5.5 Motion Graphics" bán board 16 effect. Coverage: chỉ directory.

### 3.3 claude-motion-design (howseen-ai) — Playwright + ffmpeg, beat sync thật

- Phim = một hàm `seek(t)` trong HTML (GSAP/WAAPI chỉ là kỹ thuật); **Playwright** chụp từng frame sau khi font load, WAAPI pause; subframe trộn bằng ffmpeg **`tmix`** (shutter 180°, không trộn qua cut); x264 BT.709; draft 540p trước master. `render.py` (probe/draft/full), `audio.py` (loudnorm -14), `fetch_assets.py` (Mixkit, Pexels, Unsplash, svgl, simple-icons, Geist), `scripts/remake/` (remake "frame-locked" phase 0–3 có split-screen sync check, kèm cảnh báo IP).
- **Beat sync:** tìm **drop thật bằng band energy** (numpy, không beat grid), offset nhạc để drop rơi đúng frame chính; SFX đặt trên peak đo được. Không TTS, không tách nền.
- Org Howseen (Pháp, SaaS GEO/AI-visibility), Raphaël Aubry; 17 commit ngày 27/9. trendshift +450★ (26/9–12/10); skillsdirectory A 100/100; ProSkills 22 medium static findings. Demo 24s 60fps "Opus 5.5, in **5 iterations**" (tự báo).
- **Sửa số liệu mục 19:** bảng trendshift ở mục 19 ghi ~45k★ là **sai** (aggregator); số thật 450★.

---

## 4. Hậu kỳ footage (nhóm B)

### 4.1 hyperframes-student-kit (Nate Herk) — workspace 15 skill, 1,3k★

- Không phải repo HeyGen. Workspace đầy đủ: `.claude/skills` + `.agents/skills` mirror, `.codex/`, AGENTS.md, CLAUDE.md, MOTION_PHILOSOPHY.md, style-library/, style-templates/, `video-projects/` (12 project dạy), tests/, skills-lock.json. 15 skill: cut-mistakes, cut-silences, edit-video, gsap, hyperframes, hyperframes-cli, hyperframes-registry, hyperframes-video-beats, make-a-video, motion-showreel, short-form-edit, short-form-video, style-library, video-storytelling, website-to-hyperframes (5 vendored từ HyperFrames → "14 vs 15").
- **Pipeline:** transcribe (ElevenLabs Scribe mặc định; Whisper API/local) → **cut-silences theo khoảng trống transcript** (giữ pause <0,55s, cắt dài còn 0,14–0,24s, head pad 0,22s, tail 0,34s; mất 15–20%) → **cut-mistakes** (lặp từ "the the", false start, retake theo text similarity; có confidence; **bắt buộc review**; HTML review tool; **không xóa "um/uh"**) → retimed transcript, EDL, beat-sync validation, preflight → **406 draft card** motion graphics 2 style (manifest/CSS token/slot), 2 scene template → `npx hyperframes render`. Kie.ai tùy chọn cho asset sinh.
- Rủi ro: issue #16 `kie.mjs` upload **bất kỳ file local** (exfiltration khi chạy agent); skillsllm scan WARNING (1 high npm audit sharp/libheif + 3 medium); GSAP/Google Fonts từ CDN; kit là funnel cho cộng đồng trả phí (Skool); ~200–285k token/build (YouTube guide, chưa xác minh). Yêu cầu Node 22+, FFmpeg+ffprobe, Chrome.

### 4.2 Barty-Bart/motion-graphics — B-roll biến hình + tách nền local

- 5 skill: **motion-broll**, **object-separation**, explainer-high-energy (~15s), explainer-default (~60s), explainer-engaging (~12s loop).
- **motion-broll:** video + SRT/VTT → `words.py` ước lượng word time **±0,2s** (faster-whisper tùy chọn; skill không transcribe) → Claude lập bảng clip để duyệt → mỗi clip là HTML trên `motion.js` spring engine: **một hình liên tục biến hình** (size, radius, màu, swap nội dung với blur, cursor click/drag), mỗi thay đổi ghim vào từ nói → `render.js` Playwright 4 subframe/frame (180°) + ffmpeg → MP4 cutaway, **ProRes 4444 .mov trong suốt**, compare.html, viewer.html, TIMING.md. Cắt cuối cùng vẫn làm trong NLE của bạn.
- **object-separation:** Meta **SAM 2.1** local (hiera-large 898MB NVIDIA ≥12GB; base-plus 323MB; tiny 156MB CPU ~5s/frame) torch/transformers/opencv trong venv; click điểm ở frame đầu; chunk 60 frame; ra `separated.mp4` tô xanh + mask PNG **nhị phân** (không soft alpha; yếu ở tóc). Không upload gì.
- Tác giả Bart Słodyczka (Melbourne, YouTube; `elevenlabs-twilio-ai-caller` 141★); coverage = 2 video của chính tác giả (25/9, 5/10) có affiliate/Skool. Issue #4: setup.sh relative path, crop 4K. Trùng tên với skill `/motion-graphics` của HyperFrames.

---

## 5. Hoạt hình ngắn & explainer (nhóm C)

### 5.1 cth9191/animate — 7 style thủ công, storyboard gate cứng

- Skill + plugin (`/plugin marketplace add cth9191/animate` → `/plugin install animate@animate`; hoặc `npx skills add`). Host Claude Code (fork port OpenCode). 10 commit trong 2 ngày 4–5/10/2026 (0.2.0 → 0.4.0 "voice-overs timed to the words"); commit đầu "Remove references to the studied creator" → grammar học từ một YouTube creator đã xóa tên.
- **Quy trình:** 0 Intake (gallery style) → 1 Story check (FORMATS.md, bảng beat, fact web-check) → 2 Look check (2–4 style frame) → 3 **Storyboard check** (mọi beat vẽ, duyệt từng panel; **"No animation before the storyboard is approved"**) → 4 Build (`build.mjs`, `tile.mjs`, score tổng hợp, `export.mjs`, `review.mjs`: contact sheet, cut grid, text-collision, LUFS) → 5 Deliver `renders/share.mp4` → 6 Learn (đề xuất rule vào `craft.md`).
- **Render:** một `index.html` `<canvas>`, seed tất định, Playwright/Chromium chụp frame → WAV + stems → ffmpeg MP4; audio tổng hợp trong code (-14 LUFS) hoặc beat-map nhạc người dùng (`beats.mjs`); VO tùy chọn ElevenLabs + faster-whisper. Animate "on 1s/2s", motion blur 4 sub-frame; 9:16/1:1/4:5/16:9; agent song song cho phim dài.
- **7 style:** cut paper, crosshatch ink, riso, sketchbook, manim-math, pixel art, isometric line art + slot custom đo từ reference (`compare.mjs`, `measure/refs.mjs`). SKILL.md thẳng thắn: chỉ **cut paper và crosshatch đã "carried full pieces"**. Tác giả "Chase" (285 follower; scroll-world 558★, taste-vault 106★, blender-to-web 91★). skillsdirectory grade B 84/100 (2 finding "installs packages at runtime").

### 5.2 whaleyxbt/claude-motion — taste + review loop + sound engine

- 4 skill trong `.claude/skills/`: **motion-design**, **review-loop**, **sound-design**, **web-sims** + AGENTS.md (Codex/OpenCode/Cursor) + ví dụ Remotion + `sfx/` Python + `sims/`.
- **timeline.json là nguồn sự thật**: mọi beat là timestamp có tên; scene, audio, review cùng đọc. Pipeline: idea → storyboard → timeline.json → Remotion scene → draft nửa độ phân giải (`npm run draft`) → **contact sheet** (`npm run sheet`: 1 frame/beat, +0,3s, lưới 4×2) → review theo checklist → sửa → lặp; song song cue sheet → `python3 -m sfx` → LUFS → render + mux. **Web-sims:** một HTML offline three.js inline, `render(t)` thuần theo thời gian, Chromium bước frame vào ffmpeg **60fps frame-exact** ("regardless of how slow a frame is"), `beats.py`.
- **"Taste" bằng số:** bezier vào (0.16, 1, 0.3, 1); exit = nửa entrance; word stagger 0,09s; spring preset; 3 font (Instrument Serif/Inter/JetBrains Mono); một màu coral; grain 0,09; danh sách anti-pattern; đọc được ở 360px. **Review loop:** "never reports a video as done without reviewing contact sheets"; collision, clipping, safe area 60px, -14 LUFS ±1, true peak < -1 dBFS; **không được claim đã sửa khi chưa re-render** (soi 1 frame/beat, không phải mọi frame). **Sound engine:** Python stdlib, không sample (typing, click, whoosh, chime, pad), auto-master; cue sheet ví dụ 128 sound.
- Tác giả "whaley" 18 tuổi, Serbia (`patchright-enhanced` 495★). Nguồn bài VN có lẽ là post X @N01ennn "Netflix engineers posted 20 GitHub repos… built for Opus 5.5" — **"Netflix engineers" không có căn cứ**. Không nhầm với **Anthropic "Claude Motion" beta (9/10/2026)**. CoWork-OS PR #403 đã port review loop/timeline/sound engine.

### 5.3 haidrrrry/claude-remotion-skill — 10 rule chống "flat fades & linear motion"

- 1 skill `remotion-motion-graphics/` (SKILL.md + `references/motion-patterns.md` 17 component + `design-rules.md` + `assets/theme.ts`) + file `.skill` cho Claude Desktop/claude.ai; skills.sh 732 install (pass Gen Agent Trust Hub, Socket, Snyk).
- Scope → setup (remotion, @remotion/cli, transitions, motion-blur, google-fonts) → build → `npx remotion render` h264 CRF 17 → **verify bắt buộc** (`remotion still`/ffmpeg frame) → fix → re-render. 30fps mặc định. SFX WAV sinh bằng Node. 10 rule: không linear (spring/bezier + clamp); entrance 2–3 property; stagger 3–6 frame; exit nhanh hơn entrance; 5 lớp (mesh/assets/graphics/grade/grain+vignette); Ken Burns + OffthreadVideo; idle breathing; timing theo `fps`; một `theme.ts`; render→inspect→fix. Transition: `TransitionSeries` hoặc whip pan/scale-through/mask wipe 8–14 frame; motion blur `Trail` khi >30px/frame.
- Rủi ro: commit đầu (13/6/2026) từ tài khoản khác owner, có `seo-boost.sh` đã xóa; README SEO 18 topic; ít hoạt động; trùng vai với remotion-dev/skills chính thức. **Sửa claim:** mục tiêu là "flat" (phẳng) chứ không phải "mờ"; skill còn **thêm** blur chủ ý.

---

## 6. Web UI motion (nhóm D)

- **motiondivision/motion**: xem 2.6. Khuyến nghị dùng skill chính thức `npx motion-ai` + MCP thay vì skill bên thứ ba.
- **199-biotechnologies/motion-dev-animations-skill**: 1 SKILL.md + examples (hero-fade-up, scroll-reveal, card-hover, parallax-layers, magnetic-button), templates Next.js, `validate_motion_config.py`; auto-trigger theo từ khóa (không có slash command); Clarify → Plan → Implement → Verify (60fps, reduced-motion, keyboard, bundle <50KB, CLS 0); chỉ transform/opacity/filter; spring stiffness 300–400, damping 20. **Nhắm Motion v11** (hiện v14) và dừng từ 11/2025 (chỉ một SEO pass 30/3/2026); `DEPLOYMENT_STATUS.md` ghi "DEPLOYED & READY" nhưng checkbox test chưa tick; "87% less context" tự báo. Org 199 Biotechnologies (London/Singapore; `claude-deep-research-skill` 1,2k★). → **lỗi thời, dùng tham khảo cấu trúc skill thôi.**

---

## 7. Kiểm chứng bài đăng gốc (claim → thực tế)

| Claim trong bài | Thực tế |
|---|---|
| product-launch-motion: "chỉ cần đưa link hoặc ảnh sản phẩm" | **Sai**: input là BRIEF.md + screenshot/số thật ("truth pass"); không nhận URL. Word-sync, grading đúng; "camera 3D" chủ yếu 2.5D GSAP; VO do TTS ngoài |
| motion-graphics-skills: "15 skill, Apple Keynote, biểu đồ, reels" | Đúng (từ 11/10); About repo vẫn ghi 13 |
| claude-motion-design: "beat sync bằng Playwright + FFmpeg, 5 prompt trên Opus 5.5" | Render Playwright+ffmpeg đúng; beat sync là numpy; "5 **iterations**" tự báo, không phải 5 prompt |
| student-kit: "tự cắt dead air, lọc nói vấp, 406 mẫu thẻ" | Đúng; cut-mistakes **review-gated**, không xóa "um/uh"; 406 card là draft |
| Barty-Bart: "B-roll biến hình theo lời, bóc tách người local" | Đúng; output tách nền là mask nhị phân, không phải alpha sạch |
| animate: "7 phong cách, duyệt storyboard trước render" | Đúng; chỉ 2/7 style đã chạy phim đầy đủ |
| claude-motion: "soi lại từng khung hình, 60fps" | 1 frame/beat (contact sheet); 60fps chỉ ở web-sims |
| claude-remotion-skill: "trị chuyển cảnh mờ" | Dịch sai "flat"; skill thêm blur |
| motion: "120fps cho React, Vue, JS thuần" | Tự mô tả; 120fps = marketing |
| motion-dev-animations-skill: "một câu lệnh… chuẩn production" | Phóng đại; nhắm Motion v11 cũ, chưa test |
| hyperframes: "không cần mở trình duyệt" | Không hiện cửa sổ nhưng **vẫn dùng headless Chrome** |
| remotion: "chính xác đến mili-giây" | Chính xác đến **frame** |
| remotion/skills: "Claude Code, Codex, Cursor" | Đúng (+ Kimi Code) |
| gsap-skills: "toàn bộ plugin miễn phí thương mại" | Đúng từ 30/4/2025; license độc quyền, cấm công cụ no-code cạnh tranh Webflow |
| "Netflix engineers" / "biến Opus 5.5 thành studio" | Không có căn cứ; tác giả là cá nhân/startup nhỏ |

---

## 8. motionmaxxing (link người dùng) — "looksmaxxing for motion graphics"

- **Hồ sơ:** `Tejashmakwana/motionmaxxing`, Apache-2.0 (vendored GSAP/Three.js/opentype/Inter giữ license riêng), 114★/13 fork, **2 commit ngày 6/10/2026** (co-author Claude), không release; topics agent-skills, claude-code, gsap, hyperframes. Tác giả Tejas Makwana (@makwanatejas170, 8 follower); skill "lives inside **FinalMotion**" (finalmotion.video, trang waitlist "coming soon").
- **Cơ chế:** một SKILL.md "motion director and critic". Brand capture từ website (`brand.mjs`, `fetch_logo.mjs` qua SVGL/Simple Icons) → ≥3 ý tưởng với test "che logo" và "đổi đối thủ" → STORYBOARD.md → script VO → animate HTML + GSAP 3.12.5 (`runtime/motion.js`, không build) → render tất định headless Chrome + ffmpeg (HyperFrames hoặc plain HTML); Three.js r186 cho hero3d; ElevenLabs tùy chọn (`voice.py`, `mix.py` -14 LUFS); Codex CLI image_generation tùy chọn.
- **Protocol 10 bước** (0 toolbox/taste → 9 delivery) và **quality gate G0–G5**: render hợp lệ; proof đọc được [mắt]; không >3 frame phẳng; end hold ≤1,4s; một hero/frame [mắt]; không page chrome (`lint.mjs`). Thang **Slop / Mid / Maxxed**. Output: `final.mp4`, `index.html`, STORYBOARD.md, NOTE.md bắt buộc.
- **Dữ liệu "gu":** `library/moments.jsonl` 716 dòng; claim 53 moment chuyên nghiệp → ~150 designer rule, ~4.288 move, 12 ease, "slop autopsy" 25 pattern; 2 taste file; 2 calibration study + PROVENANCE.md. Showcase 3 before/after (Cluely, Spotify, Wispr Flow; không chính thức).
- **Giới hạn tự khai (docs/KNOWN-LIMITS.md):** "9/10 blind A/B" là thế hệ trước, 1 rater, 5 brief ("signal, not benchmark"); moments.jsonl do 6 AI analyst agent giải mã, **unverified**, phim nguồn private; G1/G4 chấm bằng mắt; `lint.mjs` chỉ thấy DOM; `look.py` đếm cut dư; ElevenLabs music timing không ổn; brand capture fail trên trang login/anti-headless; WebGL 7–11 fps 1080p. Coverage: skillsllm (scan PASSED 7/10), everydev, 2 awesome-list (một list mô tả sai là dùng Remotion).
- **Vị trí:** cùng lớp với claude-motion (C2) và product-launch-motion (A1) nhưng là **một protocol end-to-end có brand capture + dataset timing + gate script**; mới nhất, nhỏ nhất, ít kiểm chứng nhất.

## 8b. awesome-opus5-5-videos (ảnh người dùng gửi, 2026-10-12) — danh mục prompt video "viral"

> Đã clone repo (HEAD `e6c7eee`, 12/10/2026), đọc README, LICENSE, `data/videos.json` và mẫu file trong `prompts/`. Số sao kiểm qua shields.

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/yihui-dev/awesome-opus5-5-videos · homepage `skillry.dev/ai-videos/opus-5-5` |
| Loại | awesome-list + bộ dữ liệu prompt (không có code chạy) |
| License | MIT (file LICENSE); README ghi video/prompt thuộc về người tạo, gỡ theo yêu cầu qua issue |
| ★ (ngày) | 4,6k★ (shields, 12/10/2026); ảnh chụp lúc 4,3k★ / 443 fork |
| Người đóng góp | 2: `yihui-dev` (Yihui) và tài khoản "claude" |
| Quy mô | Ảnh ghi "282 prompt"; HEAD hiện có **853 file** trong `prompts/` và 853 mục trong `data/videos.json`, 523 mục có bản làm lại trên Skillry — repo tăng nhanh sau thời điểm chụp |

**Nội dung thật (đã đọc, không theo ảnh):** không phải skill/engine mà là **awesome-list + dataset prompt**. Mỗi file `prompts/*.md` ghi category, "remake built with" (Canvas/SVG/Three.js), tác giả, link **bài X gốc**, và khối prompt. `data/videos.json` là bản máy-đọc-được với các trường `slug, author, post_url, category, tech_tags, prompt, prompt_partial, poster_url, skillry_url, added, has_remake`; cờ `prompt_partial` đánh dấu prompt chỉ đăng một phần (**trung thực đáng khen**).

**Đồng điệu với §0 và §7:** README tự ghi "mỗi video là **nhờ Opus 5.5 viết animation thành code** (HTML, Canvas, SVG, Three.js) rồi quay màn hình" — **không có model sinh video**. Đúng cảnh báo của kho: Opus 5.5 xuất code chứ không xuất video; hàng trăm prompt "showreel" na ná nhau cho sản phẩm giống nhau.

**Điểm mạnh:** dataset có provenance (mỗi mục link bài gốc), cờ `prompt_partial`, chính sách gỡ qua issue, MIT, JSON lọc được theo `category`/`tech_tags`.

**Hạn chế / cờ:** là **phễu về skillry.dev** (thương mại, "xem remake side-by-side", `utm_campaign` ở mọi link); khung "viral"; video/preview là nội dung creator được **rehost** (gỡ qua issue); catalog do agent dựng (contributor `claude`), số liệu mô tả tự công bố → đối chiếu `data/videos.json` khi trích. So sánh: `athemeroy/awesome-opus-5-5-videos` (529★, "1000+ video" dạng guide, không kèm dataset JSON).

**Tích hợp:** coi `data/videos.json` là **tập prompt tham khảo** — lọc theo `tech_tags` để lấy ví dụ, nhưng luôn mở `post_url` kiểm lại và để ý `prompt_partial`. Bản thân repo không render gì; cần một engine/skill thật ở §2–§6 để dựng. Đừng coi là bằng chứng "Opus 5.5 sinh video".

**Rà lại 18/10/2026 (người dùng gửi lại ảnh "Awesome Opus 5.5 Videos"):** clone HEAD `92aee2f` (13/10); số prompt **giảm 853 → 703** (và remake 523 → 418), README nay highlight **100 video** (1 prompt/mục), 616 tác giả — repo đã **gọn lại/dedup** sau đợt 12/10, không phải chỉ tăng. Phân bố thật: category `motion` 369 · `3d` 117 · `explainer` 116 · `interactive` 101; tech `canvas` 267 · `svg` 183 · `threejs` 131 · `shader` 92 · `gsap` 86 (xác nhận gần như toàn bộ là animation-as-code, chỉ 6 mục có `ai-image`). ★ **5,8k / 616 fork** (18/10). Đánh giá §8b giữ nguyên.

---

## 9. Phân tích & khuyến nghị

1. **Chọn engine trước, skill sau:** HyperFrames (HTML thuần, Apache-2.0, cloud/Lambda, HeyGen hậu thuẫn) vs Remotion (React, chín hơn, Lambda tốt hơn, **license công ty ≥4 người**). Skill cộng đồng chỉ là lớp "gu" trên hai engine này hoặc Playwright+ffmpeg tự chế.
2. **Mẫu chất lượng đáng chép** (đồng điệu với mục 03/06/09/19): storyboard gate trước render (animate, motionmaxxing, product-launch-motion); timeline/cues JSON là nguồn sự thật (claude-motion, product-launch-motion); contact sheet 1 frame/beat (claude-motion, animate); gate bằng script (lint DOM, LUFS, collision, flat-frame) + "không claim done khi chưa re-render"; truth pass chỉ dùng số liệu/screenshot thật.
3. **Âm thanh là nửa còn lại:** -14 LUFS / -1 dBTP xuất hiện ở hầu hết repo; beat/drop detection (howseen), SFX sinh trong code (claude-motion, animate), VO word-sync (product-launch-motion, animate 0.4).
4. **Chi phí thật:** Node 22 + Chrome + FFmpeg (+ Python/torch với SAM); token lớn cho vòng render–review (student-kit ~200k+/build); ElevenLabs/Kie nếu dùng. Model: Opus 5.5 được khuyên nhưng không bắt buộc.
5. **Bảo mật:** skill tải asset/gói lúc chạy (animate, howseen, student-kit); issue #16 student-kit upload file local tùy ý → chạy trong sandbox (mục 11), bật allow-list.
6. **Độ tin cậy nguồn:** 10/16 repo <3 tuần tuổi, 1 tác giả, coverage = directory/newsletter/YouTube của chính tác giả. Ghi ngày + số sao khi trích; xem lại sau 1 quý.
7. **Cho kho này:** có thể gom "quality gate cho video" thành checklist (mục 09) và đóng gói thành plugin (mục 20) dùng với Routine (mục 21).

---

## 9b. Kiểm chứng ảnh "Cài 28 repo này để dùng Claude Code cho motion graphics" (Charlie Hills, người dùng gửi 2026-10-12)

> Ảnh khung explorer `motion-designer/` chia 28 repo thành 5 nhóm, ghi tổng **1.149.527★**. Tác giả là Charlie Hills, cũng là tác giả `charlie947/motion-graphics-skills` (§3.2). Số sao dưới đây đọc trang GitHub ngày 12/10/2026; 6 repo đã có ở §1 lấy lại số ở đó.

| Nhóm (ảnh) | Repo thật | ★ ảnh → ★ 12/10 | License | Ghi chú |
|---|---|---|---|---|
| Engines | mrdoob/three.js | 116,2k → 116,3k | MIT | |
| | juliangarnier/anime | 73,4k → 73,5k | MIT | |
| | motiondivision/motion | 33,9k → 34,0k | MIT (Motion+ trả phí) | §2.6 |
| | pmndrs/react-three-fiber | 32,8k → 32,9k | MIT | |
| | airbnb/lottie-web | 32,2k → 32,2k | MIT | |
| | greensock/GSAP | 28,9k → 29,1k | **GreenSock Standard "no-charge" License** (không phải OSI) | §2.4 |
| Render | FFmpeg/FFmpeg | 64,9k → 65,0k | LGPL-2.1+ (một phần GPL) | Repo GitHub chỉ là mirror |
| | remotion-dev/remotion | 62,7k → 63,4k | **Remotion License** (công ty ≥4 người phải trả phí) | §2.2 |
| | heygen-com/hyperframes | 59,4k → 61,1k | Apache-2.0 | §2.1 |
| | manim | 41,4k → 41,5k | MIT | Số trong ảnh là **ManimCommunity/manim**; bản gốc 3b1b/manim có 94,9k★ |
| | motion-canvas/motion-canvas | 19,3k → 19,3k | MIT | |
| | redotvideo/revideo | 4,1k → 4,1k | MIT | Fork của Motion Canvas, render headless |
| UI parts | shadcn-ui/ui | 125,2k → 125,4k | MIT | Mục 06 |
| | DavidHDev/react-bits | 48,7k → 49,0k | **MIT + Commons Clause** (cấm bán lại) | |
| | magicuidesign/magicui | 22,5k → 22,6k | MIT | |
| | ibelick/motion-primitives | 6,5k → 6,5k | MIT | |
| | 21st-dev/magic-mcp | 6,0k → 6,0k | ISC | README: đã chuyển thành "the 21st MCP", repo chỉ giữ cấu hình cũ |
| Sound | openai/whisper | 110,2k → 110,4k | MIT | Mục 14 |
| | Tonejs/Tone.js | 14,8k → 14,8k | MIT | |
| | katspaugh/wavesurfer.js | 10,4k → 10,4k | BSD-3-Clause | |
| | elevenlabs/skills | 482 → 484 | MIT | Skill cho API ElevenLabs (trả phí/giới hạn gói free) |
| Skills & MCP | anthropics/skills | 180,1k → 180,7k | Apache-2.0 phần lớn; docx/pdf/pptx/xlsx **source-available** | |
| | "mcp-for-Blender" | (bị che) → 30,5k | MIT | `ahujasid/blender-mcp` nay redirect về **ahujasid/mcp-for-blender**; ~30,1k là số suy ra từ tổng của ảnh |
| | greensock/gsap-skills | 16,1k → 16,2k | MIT | §2.4 |
| | remotion-dev/skills | 4,9k → 5,0k | không có LICENSE | §2.3 |
| | CloudAI-X/threejs-skills | 3,5k → 3,5k | README ghi MIT, repo không có trường license | |
| | Dakkshin/after-effects-mcp | 719 → 730 | MIT | ExtendScript; cần Adobe After Effects có bản quyền |
| | charlie947/motion-graphics-skills | 112 → 214 | MIT | **Repo của chính tác giả ảnh**, nhỏ hơn mọi repo khác trong danh sách hai bậc độ lớn |

**Kết luận kiểm chứng**

- **Số sao đúng:** cộng các số trong ảnh với ~30,1k của repo Blender ra đúng 1.149.527, khớp với snapshot vài ngày trước 12/10 (tổng hiện tại ~1,155M). Không phát hiện số bịa.
- **Phóng đại ở cách đóng khung:** "Cài 28 repo này để dùng Claude Code" là sai về bản chất. Chỉ 9 mục là skill hoặc MCP cài vào Claude Code (anthropics/skills, gsap-skills, remotion/skills, threejs-skills, elevenlabs/skills, motion-graphics-skills, mcp-for-blender, after-effects-mcp, magic-mcp). Còn lại là **thư viện/engine** để agent viết code dùng (`npm i`, `pip install`, cài FFmpeg), không phải thứ "cài vào Claude Code". Tổng ★ là chỉ số độ nổi tiếng, không đo mức phù hợp cho motion graphics (shadcn/ui và whisper chiếm ~236k).
- **License cần đọc trước khi dùng thương mại:** Remotion (công ty ≥4 người phải trả phí), GSAP (license riêng, không phải OSI), react-bits (Commons Clause), anthropics/skills (một phần source-available), FFmpeg (LGPL/GPL khi phân phối), After Effects (phần mềm trả phí).
- **Thiếu so với mục này:** không có bước **quality gate** (storyboard duyệt trước, contact sheet, -14 LUFS) mà §9 coi là cốt lõi; cũng không có Lottie skill chính thức (`LottieFiles/motion-design-skill`, §2.5). Danh sách hợp làm **bản đồ thư viện**; quy trình thì theo §9.
- **Chọn tối thiểu cho Claude Code:** một engine (HyperFrames *hoặc* Remotion) + skill chính thức của engine đó + GSAP skills + FFmpeg + Whisper (phụ đề) là đủ cho phần lớn video launch. Thêm three.js/R3F khi cần 3D, mcp-for-blender khi cần Blender.

---

## 9c. Case study: ManimGX — API Manim CE trên lõi Rust/wgpu, làm cho agent (link người dùng, 2026-10-12)

> Clone đầy đủ (185 commit), đọc README, `benchmarks/`, `skills/manimgx/SKILL.md`, tài liệu "Coming from Manim CE", `tests/oracles.py`, workflow CI; nguồn ngoài tra cùng ngày.

### Hồ sơ nhanh

| Mục | Thông tin (12/10/2026) |
|---|---|
| Repo | `academa-labs/manimgx` · **~774★**, 50 fork; 0 issue; v0.1.0 và v0.1.1 cùng ngày 7/10/2026 |
| Định vị | "Blazingly fast 3D animation engine for agents, compatible with Manim CE's API": **không phải fork** ManimGL hay Manim CE mà là engine Rust + wgpu mới, nhận code Python viết theo API Manim CE; chạy cả trong trình duyệt (Pyodide + WebGPU, gói npm `manimgx`) |
| License | Code **MIT**; **wheel native là GPL-3.0-or-later** tổng thể vì gói x264; FFmpeg LGPL-2.1; font Noto |
| Yêu cầu | Python ≥3.13; không cần cài LaTeX (LaTeX → Typst qua mitex); Linux không có GPU thì render bằng lavapipe (Mesa) trên CPU |
| Tác giả | Academa, Inc. (Mỹ): Sina Atalay (tác giả RenderCV, 17,7k★) và Abdullah Geduk; 185 commit từ 27/3/2026, chỉ 2 người. Công ty bán sản phẩm đóng song song: bài giảng STEM do LLM sinh và **Academa Studio** (editor Manim AI trả phí — bị bình luận HN 7/2026 chê dùng tên Manim/3B1B cho sản phẩm đóng) |
| Quy mô | Rust ~18k dòng, Python ~46k dòng, test ~58k dòng (974 file) |
| Đón nhận | Show HN 10/10/2026: 8 điểm, 3 bình luận; chưa có review độc lập |

### Điểm đáng học cho video do agent viết

- **Cài bằng một prompt:** "Follow https://manimgx.academa.ai/llms.txt. Install ManimGX, make a 3D animation…" — llms.txt + `skills/manimgx/SKILL.md` (62 dòng) là toàn bộ phần "hướng dẫn agent".
- **Vòng phản hồi máy `manimgx inspect`:** storyboard + kiểm tra layout 2D (chồng lấn, tràn khung) ở thời điểm chọn (`-t 0.5,end`), không cần render video. SKILL.md tự nói rõ đây là kiểm tra *lấy mẫu* và cảnh 3D chỉ có storyboard, không kiểm layout — trung thực hơn phần lớn skill ở §3–§5.
- **API có kiểu đầy đủ:** ty bắt được keyword sai (`m.Circle(colour=...)`); lúc chạy, phần lớn mobject **lặng lẽ bỏ qua** keyword lạ, nên agent không chạy type checker sẽ không biết mình gõ sai.
- **Gộp plugin:** `self.say("…[x squared]…", anim1, anim2)` khớp animation với lời thoại (thay manim-voiceover); `next_section` + `manimgx present` thay manim-slides; phụ đề xuất cạnh video.
- **Test bằng "oracle":** `tests/oracles.py` cài lại từng đại lượng bằng thuật toán chậm nhưng hiển nhiên đúng (de Casteljau, `numpy.roots`, tích phân số) và có corpus đối chiếu với Manim CE; badge coverage công khai.
- **AI trong CI tách quyền:** workflow `ai.yaml` gọi Claude qua `claude-code-action` trên Amazon Bedrock bằng OIDC (không lưu key); với issue từ người ngoài, model chỉ đọc issue như dữ liệu và trả bản nháp, **một job khác không có model** mới đăng trả lời; PR từ fork thì chỉ đọc.

### Đọc benchmark "nhanh hơn ManimCE 90,6 lần" (`benchmarks/README.md`, `results.json`)

| Claim | Dữ liệu trong repo | Ghi chú |
|---|---|---|
| 36,2 s video render trong 3,08 s; nhanh hơn ManimCE 90,6×, ManimGL 11,5×, Blender Workbench 18,7× | Tổng 5 cảnh 1080p60 trên một Apple M4 Pro, đo 7/10/2026 với ManimGX 0.1.0, ManimCE 0.21.0, ManimGL 1.7.2, Blender 5.2.2 | Do chính tác giả đo; có đủ 45 lần chạy và script chạy lại → **minh bạch, tái lập được** |
| Tỉ lệ 90,6× so với ManimCE | Cảnh `orbit` (mặt 3D 48×48, camera quay) chiếm 211,8 s/278,8 s của ManimCE — renderer Cairo chạy CPU | Bỏ cảnh này, tỉ lệ còn khoảng **35×** (67,0 s / 1,89 s). Ở 2 cảnh 2D, ManimCE (11,9 s) còn nhanh hơn ManimGL (25,1 s) |
| Cùng một việc | ManimGX và ManimGL lấy trung bình 3 lần chạy; ManimCE và Blender chỉ chạy 1 lần. ManimGX mã hoá khung đứng yên một lần (cảnh `matrix`: 243 frame cho 433 frame thời lượng), engine khác mã hoá đủ mọi frame | Hai điểm lệch nhỏ, có ghi trong README benchmark; không đổi kết luận "nhanh hơn một bậc" |
| "Compatible with Manim CE's API" | Trang "Coming from Manim CE": khung video dọc 9:16 rộng 8 đơn vị (CE: 4,5); các animation cùng lúc trên một mobject **cộng dồn**; `rotate` là quay vật rắn; `.animate` áp khi animation bắt đầu; **gói LaTeX và `\def` không chuyển được** sang Typst | Tương thích *tên và tham số*, không tương thích *hành vi*: scene CE cũ dùng LaTeX nặng hoặc dựa vào thứ tự animation sẽ phải sửa |

### Đánh giá & áp dụng

- Đây là "Manim cho agent" đầu tiên có đủ ba thứ: cài bằng prompt, vòng kiểm tra máy trước khi render, và chạy trong trình duyệt — đúng nguyên tắc §9 "agent phải chứng minh output". Hợp với pipeline giảng dạy toán/khoa học (mục 19) và explainer kiểu `manim-math` của `cth9191/animate` (§5.1).
- **Rủi ro:** mới 5 ngày tuổi (v0.1.x), chỉ 2 người, bắt buộc Python ≥3.13; wheel là GPL nên cần lưu ý khi đóng gói cùng sản phẩm đóng; công ty có sản phẩm thương mại song song nên hướng phát triển có thể lệch về Studio.
- **Bên cạnh:** Manim CE 41,5k★ (v0.22.0, 8/10/2026) vẫn là chuẩn khi cần đúng hành vi CE và hệ plugin; ManimGL 94,9k★; `AzurIce/ranim` 655★ (cũng Rust/wgpu nhưng API Rust); `maloyan/manim-web` 484★ (port TypeScript); agent sinh Manim: `HarleyCoops/Math-To-Manim` 2,8k★, `adithya-s-k/manim_skill` 1,2k★ (commit cuối 1/2026), `abhiemj/manim-mcp-server` 649★ (đứng từ 5/2025), TheoremExplainAgent 1,5k★ (ACL 2025).

## 9d. Kiểm ảnh: letuandat131/whiteboard-animation-vi, video vẽ bảng trắng làm tại Việt Nam (ảnh người dùng gửi, 2026-10-13)

> Ảnh là trang repo GitHub: tiêu đề "WHITEBOARD ANIMATION VI", tác giả letuandat131 (Lê Đạt), "Gradio UI. Developed in Vietnam.", CC0-1.0, 2★, 0 fork, Python 99,1%, các commit "Initial source, Gradio UI and animated demos", "Remove internal mode suffixes…", "Lead README with a hero animation…" (4–5 giờ trước). Đã clone repo, đọc README, `LICENSE`, mã nguồn, rồi tự chạy test.

### 9d.1 Hồ sơ nhanh

| Mục | Thông tin (đọc 13/10/2026) |
|---|---|
| Repo | `letuandat131/whiteboard-animation-vi` · ~56★, 26 fork (shields) · CC0-1.0 (chỉ phủ mã gốc, xem dưới) |
| Lịch sử | Nay chỉ còn **1 commit** "Initial release" `c689bf7` lúc 13/10/2026 11:24 +0700. Các commit thấy trong ảnh không còn, tức lịch sử đã bị gộp lại sau khi chụp |
| Chức năng | Ảnh tĩnh → video "bàn tay vẽ bảng trắng" (nét viền trước, tô màu sau), 1280×720, 50 FPS; hai chế độ Detailed và Quick |
| Công nghệ | App Gradio 6.29.1 (bind `127.0.0.1`, `share=False`), PyTorch 2.8; GPU CUDA và mã hoá NVENC là tùy chọn, chạy được trên CPU |
| Model tách nền | ISNet từ `SkyTNT/anime-segmentation` (~850★, Apache-2.0); checkpoint Hugging Face `skytnt/anime-seg` (không nằm trong Git, quyền dùng weights theo upstream) **ghim revision `493cb608…` và SHA256 `3351563b…`**, tải tường minh, không nạp pickle |
| Mã vendor | `vendor_runtime/anime_segmentation` (ISNet, Apache-2.0) và `vendor_runtime/srt_whiteboard` (chế độ lưới lấy từ `geeklee/srt-whiteboard-animation`, ~4,4k★, MIT), giữ nguyên LICENSE upstream |
| Dung lượng | `.git` ~44 MB, trong đó ~42 MB là GIF demo ở `docs/media` |

### 9d.2 Kiểm từng ô trong ảnh

| Ô trong ảnh | Kiểm | Ghi chú |
|---|---|---|
| 2★ · 0 fork | ⚠️ cũ | Sau nửa ngày đã ~56★, 26 fork (shields 13/10/2026) |
| Các commit message trong ảnh | ⚠️ đã mất | Lịch sử bị gộp thành 1 commit; không còn đối chiếu được các commit đó |
| "Gradio UI" | ✅ | `app.py` dựng giao diện Gradio, chỉ nghe ở localhost |
| "Developed in Vietnam" | ✅ (chưa xác minh tác giả) | Múi giờ commit +0700 khớp. Tuy vậy giao diện và README đều bằng tiếng Anh (hậu tố "VI" chỉ ở tên); `handdraw/grid_stream.py` còn comment tiếng Trung từ mã gốc geeklee |
| CC0-1.0 | ⚠️ | `LICENSE` là CC0, nhưng README và `THIRD_PARTY_NOTICES.md` tự ghi CC0 **chỉ phủ mã gốc của tác giả**: mã ISNet giữ Apache-2.0, mã lưới giữ MIT; ảnh bàn tay, tranh demo và weights model **không** thuộc CC0, và ảnh tay/tranh demo chưa có giấy phép phân phối |
| Python 99,1% | ✅ | Đúng; phần còn lại là CSS giao diện và script khởi động `start.bat`/`start.ps1` |

**Tổng:** 3✅ / 3⚠️ / 0❌. Ô "CC0" dễ hiểu sai nhất: nhìn huy hiệu tưởng cả repo là public domain, thực tế chỉ một phần mã.

### 9d.3 Điều ảnh không nói (đọc mã và tự chạy)

- **Test chạy được:** tự chạy 3 file test (`test_download`, `test_tool`, `test_ui`) trong venv Python 3.13 với PyTorch bản CPU: **28 passed trong 8,25 giây**. README yêu cầu Python 3.11/3.12, nên đây là chạy ngoài phiên bản khuyến nghị.
- **Ảnh bàn tay khác bản upstream** (hash khác geeklee) và chưa ghi nguồn (chưa xác minh). Tranh demo cũng không rõ quyền. Muốn dùng thương mại thì thay cả hai bằng ảnh có quyền.
- **Hướng tới Windows:** `start.bat`/`start.ps1` chạy `pythonw` ẩn cửa sổ, log ghi vào `logs/app.log`; lần đầu tự tải checkpoint.
- **Cách tải model là điểm cộng** về chuỗi cung ứng: ghim revision và kiểm SHA256 trước khi nạp, khác nhiều repo chỉ gọi `from_pretrained` lấy bản mới nhất.
- **Kho nặng vì GIF:** clone tốn ~44 MB chủ yếu vì demo; nên dùng `--depth 1` nếu chỉ cần mã.

### 9d.4 So sánh & dùng thế nào

| Hướng | Ví dụ (13/10/2026) | Khác whiteboard-animation-vi |
|---|---|---|
| Bản gốc thuật toán | `geeklee/srt-whiteboard-animation` (~4,4k★, MIT) | Không tách nền bằng model, không có UI Gradio |
| Skill cho agent | `yangagent/whiteboard-animation-skill`, `masihsultani/whiteboard-animator` (số sao chưa kiểm) | Để agent gọi, không phải app cho người dùng cuối |
| Video bằng mã | HyperFrames, Remotion (§1) | Dựng chuyển động từ HTML/React, không mô phỏng nét vẽ tay |

- **Hợp khi:** cần video giải thích kiểu vẽ tay từ ảnh có sẵn, chạy cục bộ, không gửi ảnh lên dịch vụ ngoài.
- **Lưu ý:** repo mới một ngày, một người làm; giấy phép tài nguyên chưa rõ. Có thể đưa vào pipeline video giáo dục (mục 19) như một bước tạo cảnh, không nên làm phụ thuộc chính.

**Nguồn §9d:** https://github.com/letuandat131/whiteboard-animation-vi (clone, HEAD c689bf7; README, LICENSE, THIRD_PARTY_NOTICES.md, app.py, handdraw/grid_stream.py, tests/) · https://github.com/geeklee/srt-whiteboard-animation · https://hellogithub.com/en/repository/geeklee/srt-whiteboard-animation · https://github.com/SkyTNT/anime-segmentation · https://huggingface.co/skytnt/anime-seg · https://github.com/yangagent/whiteboard-animation-skill · https://github.com/masihsultani/whiteboard-animator

## 9e. Nâng cấp 31/10/2026: rà repo lớn

> Hai việc. (1) Đọc lại số sao, license, ngày push của **46 repo** mục 22 trong catalog (GitHub API 31/10/2026, `meta_all.json`/`status_all.json`). (2) Tìm repo lớn còn thiếu: 11 truy vấn GitHub search (`motion graphics`, `animation`, `motion design skill`, `remotion`, `hyperframes`, `manim`, topic `animation`, repo tạo sau 1/10/2025…), cộng hai ứng viên được giao sẵn (`video-shotcraft`, `html-video`). Chọn **7 repo**, clone `--filter=blob:none`, đọc file thật (LICENSE, manifest, SKILL, script, CI, grep telemetry và host mạng). Repo "agent sản xuất video" (MoneyPrinterTurbo, video-use…) ghi ở mục 19 §3b. **Không cài, không chạy script nào.** Số sao đọc 31/10/2026.

### 9e.1 Repo cũ: điều đã đổi

| Repo | Thay đổi (12/10 → 31/10/2026) | Hệ quả |
|---|---|---|
| `heygen-com/hyperframes` | 61,1k → **76,6k★** | Tăng mạnh nhất nhóm E; vẫn pre-1.0. Nhiều repo mới (brag, html-video, video-use) dùng nó làm engine |
| `remotion-dev/remotion` | 63,4k → **69,4k★** | GitHub báo NOASSERTION vì "Remotion License" riêng; điều kiện công ty ≥4 người không đổi |
| `greensock/gsap-skills` · `motiondivision/motion` · `remotion-dev/skills` | 16,2k → 17,6k · 34k → 34,7k · 5k → 6k | Tăng đều |
| `yihui-dev/awesome-opus5-5-videos` | 5,8k (18/10) → **12,9k★**, push cuối 13/10 | Sao gấp đôi trong 2 tuần dù repo không đổi; đánh giá §8b giữ nguyên |
| `academa-labs/manimgx` | 774 → **2.396★** | §9c |
| `cth9191/animate` · `nateherkai/hyperframes-student-kit` · `Barty-Bart/motion-graphics` · `LottieFiles/motion-design-skill` | 507 → 1.251 · 1,3k → 2,5k · 610 → 976 · 2,1k → 2,6k | Tăng nhưng vẫn là skill cá nhân; LottieFiles push cuối 18/5/2026 |
| `airbnb/lottie-web` | Push cuối **1/9/2025** | Hơn 1 năm đứng yên; Lottie mới đi qua `dotlottie-web`/Lottie Creator |
| `greensock/GSAP` | Push cuối **13/4/2026** (repo công khai) | Mã GSAP vẫn phát hành qua npm; repo GitHub không phản ánh nhịp phát triển **(chưa xác minh)** |
| `199-biotechnologies/motion-dev-animations-skill` · `Dakkshin/after-effects-mcp` · `adithya-s-k/manim_skill` | Push cuối 30/3/2026 · 1/4/2026 · 23/1/2026 | Ngừng cập nhật; không chọn cho dự án mới |
| `3b1b/manim` | Trước chỉ là một ghi chú trong mục ManimCommunity ("bản gốc 94,9k★") | Nay có mục catalog riêng (bảng dưới) |

Không repo nào của mục 22 bị archive.

### 9e.2 Bảng nhanh 7 repo mới

| Repo | Nhóm | ★ · license | Commit cuối | Một dòng | Cờ |
|---|---|---|---|---|---|
| `3b1b/manim` (ManimGL) | Engine animation | 95,9k · MIT | 9/9/2026 | Bản gốc của 3Blue1Brown; OpenGL, gói `manimgl` | Release cuối v1.7.2 (12/2024); CI không chạy test |
| `Vincentwei1021/video-shotcraft` | Skill launch video | 15,5k · Apache-2.0 | 30/10/2026 | 124 thẻ "shot" chuyển động + Remotion → promo sản phẩm từ ảnh chụp trang thật | Remotion License; README quảng cáo affiliate |
| `latent-spaces/brag` | Skill launch video | 19,8k · MIT | 24/10/2026 | `/brag`: biến dự án vừa làm thành video 20 giây có nhạc, qua HyperFrames | Nhạc CC BY 4.0; không CI |
| `lemomo-ai/lemo-opuscar` | Thư viện phong cách | 10,1k · MIT | 1/11/2026 | 66 phong cách phim dựng bằng canvas/WebGL, kèm cổng kiểm thời gian đọc chữ | Một người làm, 5 tuần tuổi; cài clone `main` |
| `nexu-io/html-video` | Lớp meta HTML → video | 4,8k · Apache-2.0 | 22/6/2026 | Studio + CLI, 23 template, adapter HyperFrames/Remotion, 14 agent backend | **Đứng yên 4 tháng**; ưu tiên runtime trả phí của Open Design |
| `openfilm/openfilm` | Engine + editor | 3,9k · MIT | 31/10/2026 | `film.html` + `frame(t)`; Studio sửa tay mọi lớp; xuất sang Premiere/Resolve | 3 tuần tuổi; skill luôn chạy `openfilm@latest` |
| `storytold/effectcraft` | Compositor kiểu After Effects | 8,3k · MIT OR Apache-2.0 | 31/10/2026 | Rust thuần, 308 effect, keyframe, expression, MCP/CLI cho agent | 1 tháng tuổi, 4.052 commit; mẫu "Craft" |

### 9e.3 Hồ sơ từng repo

- **ManimGL (`3b1b/manim`).** 6.478 commit từ 2015, 228 tác giả, Grant Sanderson viết 4.932. 102 commit từ 1/8/2026, trong đó **69 commit của chính Grant Sanderson có trailer "Co-authored-by: Claude"** (3/8–9/9/2026; ví dụ thêm `VideoMobject`, `Sprite`). Không có release mới từ v1.7.2 (12/12/2024), nên bản PyPI cũ hơn nhánh chính nhiều. CI chỉ build docs và publish; thư mục `tests/` có 8 file. Không tương thích API với Manim Community (README cảnh báo). Agent dùng Manim (§9c, `video-use/skills/manim-video`) thường nhắm bản Community. Cài: `pip install manimgl` (cần FFmpeg, OpenGL, LaTeX nếu dùng công thức).
- **video-shotcraft.** 111 commit (19/7–30/10/2026), 14 tác giả, 66 commit có trailer Claude, không có tag phiên bản. ✅ Đếm được **124 thẻ** trong `references/shots/` (README: "124 cards / 150 shots"). Quy trình trong `SKILL.md`: chụp trang thật → styleframe → ghép shot → storyboard, **dừng chờ người dùng duyệt** trước khi dựng; render Remotion, `npx remotion still` tự kiểm, xuất cả bản nháp JianYing (CapCut CN). `SKILL.md` tự nhắc license riêng của Remotion. `references/shots/ATTRIBUTION.md` ghi rõ các thẻ "nghiên cứu từ promo công khai, viết lại từ đầu, không chứa tài sản gốc" và tự nêu giới hạn pháp lý. CI `pr-checks.yml` chạy unittest Python và vitest của workbench. Đăng mạng xã hội qua upload-post.com (tuỳ chọn). Cài: `npx skills add Vincentwei1021/video-shotcraft`.
- **brag.** 58 commit, 15 tác giả, tag v0.5.0. `/brag` (179 dòng) giao "brief" cho HyperFrames, cổng duy nhất là `npx hyperframes check` không lỗi trước render; `/brag-slim` (105 dòng) bỏ HyperFrames, dành cho Opus 5.5. Tài sản đi kèm: 5 bản nhạc của Sascha Ende **CC BY 4.0, phải ghi công** (README nhạc ghi rõ, không thuộc MIT) và 260 file SFX của Kenney; thư mục SFX không có file license, chỉ ghi "Source: Kenney". **Không có workflow CI** (có `scripts/check-docs.mjs` nhưng không chạy tự động). Có bản dịch vụ letsbrag.app. Cài: `/plugin marketplace add latent-spaces/brag` rồi `/plugin install brag@brag`.
- **Lemo-Opuscar.** 80 commit từ 26/9/2026, 75 của một tài khoản. ✅ 66 phong cách trong `styles/`. Điểm đáng học là **cổng máy cho chữ trên màn hình**: `core/render/readcheck.mjs` buộc mỗi khối chữ ở yên ≥ (số chữ CJK ÷ 4,5 + ký tự Latin ÷ 15) + 1,5 giây; mã thoát 2 ("không chạy được") **không được tính là pass**. Còn có contact sheet (`sheet.py`), kiểm ASR cho lời đọc (`asr_check.py`). Giọng: Kokoro chạy offline, edge-tts gọi dịch vụ Microsoft. Tài sản 3D lấy từ Poly Haven, font OFL, có file nguồn. ⚠️ `setup.sh` lần đầu clone nhánh `main` (không ghim) vào `~/lemo-opuscar`. CI chỉ build trang gallery. README cảnh báo phong cách "tinh chỉnh cho Opus 5.5". Cài: `claude plugin marketplace add lemomo-ai/lemo-opuscar` rồi `claude plugin install lemo-opuscar@lemolab`.
- **html-video (Open Design / nexu-io).** 139 commit (26/5–22/6/2026), 12 tác giả, 90 có trailer Claude, chưa có tag, **không CI**, 3 file test. ⚠️ README ghi 21 template, repo có **23**. ❌ `ATTRIBUTIONS.md` viết "Studio names are not used as template names", nhưng có `frame-vignelli`, `frame-pentagram-stat`, `frame-takram-organic`, `frame-data-chart-nyt`. Studio tự chọn trước **Open Design AMR (`vela`)**, runtime cần đăng nhập, mặc định model `deepseek-v4-flash`, gắn `AMR_CLIENT_SOURCE=html_video` để ghi doanh thu cho nhà phát triển (theo chú thích `packages/runtime/src/defs/amr.ts`). Agent khác (Claude Code, Codex…) vẫn dùng được. Cài: `pnpm install && pnpm -r build && node packages/cli/dist/bin.js studio`.
- **OpenFilm.** 212 commit từ 10/10/2026, 26 tác giả, 127 có trailer Claude, tag v0.2.7, gói npm `openfilm`. Mô hình gọn: mỗi shot là một trang web có hàm `frame(t)`; `film.html` ghép các track. Có lệnh `look` (contact sheet/khung hình) để agent tự kiểm. ✅ `SECURITY.md` nói Studio chỉ nghe 127.0.0.1 và cần key tạo lúc khởi động: `server.mjs` gọi `listen(port, '127.0.0.1')`, key là `randomBytes(24)`. CI chạy typecheck và test render với Chromium headless; workflow `agents.yml` mỗi đêm kiểm bản mới nhất của từng agent CLI mà app desktop điều khiển. `TRADEMARK.md` tách mã (MIT) khỏi tên/logo. ⚠️ `SKILL.md` bảo agent chạy `npx -y openfilm@latest` mỗi lần cần hướng dẫn, tức luôn lấy bản mới nhất từ npm. Không thấy telemetry. Cài: `npx skills add openfilm/openfilm`.
- **EffectCraft (ArtCraft / `storytold`).** Cùng họ với FigCraft (mục 06 §7e) và FilmCraft (mục 01). Tạo 1/10/2026; 31 ngày có **4.052 commit**, 165 tác giả, 1.480 commit (37%) có trailer Claude, 22 commit có trailer Codex/Cursor; 1.096 file `.rs`, 33 crate (có `sam2`, `lottie`, `psd`, bộ mã hoá AV1/HEVC/VP9 viết bằng Rust). ✅ "308 effects": `docs/effects.md` sinh từ registry, có test chặn lệch; nhưng danh sách `PARTIAL` rỗng nghĩa là "đầy đủ" do tự chấm. `CLAUDE.md` đặt luật cứng (cấm `unwrap`/`panic`/`unsafe`, `cargo xtask ci` trước mỗi commit, clean-room, không dùng tài sản Adobe) và dặn agent "Don't stop to ask"; kế hoạch thật nằm trong `plan/` bị gitignore. Không mở được file `.aep` hay plugin After Effects (README tự ghi). ⚠️ `.mcp.json` ở gốc repo chạy `cargo run … mcp`: mở repo bằng Claude Code sẽ được hỏi bật server này, và bật tức là biên dịch và chạy mã. README ghi "No telemetry": `Cargo.lock` (740 gói) không có sentry, posthog hay opentelemetry; chưa grep toàn bộ mã **(chưa xác minh hết)**. 4.388 fork / 8,3k★ và 818 issue mở là tỉ lệ bất thường, giống các repo "Craft" khác. Tải: getartcraft.com/apps/effectcraft hoặc Releases; mục 01 §3d đã ghi nhận repo nhái mồi malware cho FilmCraft.

### 9e.4 Mẫu chung rút ra

1. **HTML/web là "định dạng phim" chung cho agent**: HyperFrames, OpenFilm (`frame(t)`), html-video, brag, Lemo-Opuscar đều để agent viết trang web rồi quay bằng Chromium headless. Remotion vẫn mạnh ở nhánh React (video-shotcraft) nhưng kèm license công ty.
2. **Cổng máy đo được tách "skill tốt" khỏi "prompt dài"**: `readcheck.mjs` (thời gian đọc chữ), `hyperframes check`, `openfilm look`, test render trong CI của OpenFilm. Repo chỉ có lời dặn (brag-slim, phần lớn skill §3–§5) khó kiểm chất lượng.
3. **Cài đặt kéo bản "latest" hoặc `main`**: `openfilm@latest`, `npx hyperframes`, clone `main` của Lemo-Opuscar. Ghim phiên bản khi đưa vào pipeline lặp lại.
4. **Tài sản đi kèm mang license riêng**: nhạc CC BY 4.0 (brag), Remotion License (video-shotcraft), tên studio thiết kế làm tên template (html-video), thẻ shot học từ promo người khác (video-shotcraft tự ghi giới hạn). Đọc ATTRIBUTION/NOTICE, đừng chỉ đọc nhãn MIT/Apache.
5. **Code do agent viết đã lên tới dự án gốc**: 69 commit gần đây của Grant Sanderson trong ManimGL và 37% commit của EffectCraft có trailer Claude. Số commit và số sao không còn đo được công sức hay độ chín.

**Nguồn §9e:** GitHub search API 31/10/2026 (`repo:` cho 13 repo mới/ứng viên; 11 truy vấn từ khoá/topic) · `meta_all.json`/`status_all.json` (GitHub API 31/10/2026) · clone `--filter=blob:none` 31/10/2026, đọc: 3b1b/manim (HEAD fafa083a; LICENSE.md, README.md, setup.cfg, .github/workflows/, git log trailer) · video-shotcraft (HEAD 1266a3e; LICENSE, README.md, SKILL.md, references/shots/ATTRIBUTION.md, template/package.json, .github/workflows/pr-checks.yml) · brag (HEAD 669ab92; LICENSE, README.md, PRODUCT.md, skills/brag/SKILL.md, skills/brag-slim/SKILL.md, skills/brag/assets/music/README.md, skills/brag/assets/sfx/sfx-analysis.md) · lemo-opuscar (HEAD bebbbe1; LICENSE, README.md, requirements*.txt, plugin/skills/lemo-opuscar/scripts/setup.sh, core/render/readcheck.mjs, .github/workflows/pages.yml) · html-video (HEAD c414ecc; LICENSE, README.md, ATTRIBUTIONS.md, package.json, packages/cli/package.json, packages/runtime/src/defs/amr.ts, templates/) · openfilm (HEAD 9375992; LICENSE, TRADEMARK.md, SECURITY.md, THIRD_PARTY_NOTICES.md, README.md, packages/openfilm/{package.json, studio/server/server.mjs}, skills/openfilm/SKILL.md, .github/workflows/{ci.yml, agents.yml}) · effectcraft (HEAD f4f390b1; LICENSE-MIT, NOTICE, README.md, CLAUDE.md, .mcp.json, docs/effects.md, crates/effects/src/catalog.rs) · github.com/{3b1b/manim, Vincentwei1021/video-shotcraft, latent-spaces/brag, lemomo-ai/lemo-opuscar, nexu-io/html-video, openfilm/openfilm, storytold/effectcraft}

## 9f. Đọc mã kỹ: img2threejs/img2threejs (yêu cầu người dùng, 1/11/2026)

> Repo ảnh → mô hình three.js bằng code, gần 20k★ sau 3,5 tháng. Clone `--filter=blob:none` (HEAD `3e7099e`, 27/10/2026), đọc mã `forge/`, installer, CI, tài liệu nội bộ, lịch sử git; **không cài, không chạy script hay model**. Số sao từ GitHub search API 1/11/2026. Liên quan: mục 23 (repo riêng `design-os-3d-blender` đã vendor skill này bản v1.5.0), §9b (`CloudAI-X/threejs-skills`), mục 06 §7 (Anatomy) và §7b (`diagram-design`).

### 9f.1 Hồ sơ nhanh

| Mục | Thông tin (1/11/2026) |
|---|---|
| Repo | **19.948★**, 1.672 fork, 116 issue/PR mở · tạo **15/7/2026** · 111 commit trên `main` · push cuối 28/10/2026 · trang demo img2threejs.io |
| Là gì | **Agent skill**, không phải app: `SKILL.md` (4.296 từ, ~34 KB) + bộ script Python `forge/` + tài liệu tham chiếu `grimoire/`. Chạy trong Claude Code, Codex, OpenCode, Hermes. Không có UI, server hay API riêng. Gói npm `img2threejs` chỉ là installer 319 dòng |
| Tác giả | Hai người, múi giờ +07 (Việt Nam): `kokorolx` (Tâm L., 72 commit gộp hai email) và `hoainho` (Hoài Nhớ, 38 commit). Repo chuyển từ `hoainho/img2threejs` sang org `img2threejs` (link star-history và trendshift còn tên cũ). Nơi làm việc **(chưa xác minh)** |
| Trailer AI | 2/111 commit có `Co-Authored-By: Claude Sonnet 5`. **Không đo được tỉ lệ thật**: PR được squash (ví dụ #98 thêm 30.749 dòng trong một commit), trailer bị mất khi gộp |
| Nhịp phát hành | v1.0 (20/7) → v1.3 (23/7) → v1.4.0 (25/7) → v1.5.1 (23/8) → v1.5.2 (3/9) → **v2.0.0 (6/9)**; `cli-v0.1.1` (7/10). Tag không ký. Sau 6/9 chỉ còn 9 commit (docs, CI, installer, thêm nhà tài trợ) |
| Tăng sao | ~7.400★ sau khoảng 2 tuần (theo bài developer.cloud.tencent.cn, **chưa xác minh**); demo "Pikachu 10K Star Celebration" có trước 4/9 (issue #126); 19,9k ngày 1/11. Commit đầu ngày 15/7 đã kèm `docs/PROMOTION.md`: bài mẫu cho Show HN, Reddit, three.js Discourse, X (đã xoá ngày 20/7) |
| License | `LICENSE` Apache-2.0 (đổi từ MIT ngày 23/7, PR #16); không có NOTICE. Một số trang tổng hợp còn ghi MIT. Plugin `img2`, `plugin-character`, `plugin-img2glb` cũng Apache-2.0; **repo demo `img2threejs-showcase` không có LICENSE** (GitHub không nhận license, trang README tự ghi các hình tham chiếu "not relicensed") |
| Tài trợ | Huy hiệu MiniMax, Atlas Cloud (gói coding plan LLM), **Tripo, Hyper3D** (dịch vụ sinh mesh 3D bằng AI, tức đúng loại công cụ README nói mình "không phải"); Ko-fi |

### 9f.2 Hoạt động thật (đọc mã)

- **Kiến trúc.** Python ~74,6k dòng (48k mã, ~26,6k test), Markdown ~12,5k dòng, `forge/` ~90 module chia 5 giai đoạn: `stage1_intake` (đọc ảnh, vùng vật liệu, landmark, camera) → `stage2_spec` (sinh và kiểm `ObjectSculptSpec` JSON) → `stage3_build` (`generate_threejs_factory.py`, 4.111 dòng, sinh một hàm TypeScript trả `THREE.Group` cho từng "pass") → `stage4_review` (cổng so hình) → `stage5_rig` (khung xương, skinning). Agent viết spec, script kiểm và sinh code, agent chụp màn hình bằng trình duyệt của host rồi chấm.
- **Model và nhà cung cấp.** Trong `forge/` **không có lệnh gọi LLM nào**: mọi suy luận do agent chủ (Claude, GPT…) đảm nhận. `vlm_gate.py` nhận hàm gọi VLM được truyền vào, test dùng stub. Model chỉ xuất hiện ở phần tuỳ chọn: `integrations/vision` tải `facebook/sam2.1-hiera-tiny`, `depth-anything/Depth-Anything-V2-Small-hf` từ Hugging Face và model MediaPipe từ storage.googleapis.com (`reference_vision.py:26-33`, cần torch/transformers); `integrations/mesh3d/generate_reference_mesh.py:43` **tải ảnh tham chiếu lên Hugging Face Space `trellis-community/TRELLIS`** để lấy mesh đối chiếu.
- **"Quality gate" đo gì.** `divine_eye.py` là bộ chấm tất định, viết bằng Python thuần: **cổng cứng** IoU bóng (silhouette) ≥ 0,85 và sai lệch tỉ lệ ≤ 0,08 (`divine_eye.py:59-60`); tín hiệu mềm gồm tỉ lệ khung, đối xứng hai bên, pHash, SSIM độ sáng, trùng cạnh Sobel, vùng cháy sáng, vùng phẳng, histogram độ sáng. Màu dùng CIEDE2000 (`_shared/color_metrics.py`). Không có LPIPS, CLIP hay DINO. Chamfer và OSIM đầy đủ ghi "deferred". Gate VLM chỉ chạy khi cổng cứng đã qua, lấy trung vị nhiều mẫu, có thể "cứu" lỗi mềm sát ngưỡng. Còn có cổng trước khi sinh code (`validate_sculpt_spec.py --strict-quality` chặn spec thiếu chi tiết, factory trả `BLOCKED`), cổng tóc, cổng giao nhau giữa các phần, cổng rig.
- **Render.** Script Python không render. Ảnh chụp do công cụ trình duyệt của agent (MCP browser, preview) hoặc `scripts/capture_threejs_playwright.py` (cần `pip install playwright`). `CLAUDE.md` đặt "mandatory screenshot gate": phải lưu PNG, đọc lại, so cạnh nhau, chạy `diagnose_render.py` trước khi báo xong.
- **Điểm duyệt cuối do chính agent tự khai.** `append_review.py --ai-vision-score <0-1> --fidelity <0-1>` (SKILL.md:256): cùng agent viết code, nhìn ảnh rồi tự ghi điểm. Phần tất định chỉ chặn lỗi hình học thô.
- **Token và chi phí.** `docs/TOKEN_COST.md` tự ghi là **ước lượng, không phải benchmark**: ~80k–180k token cho một vật thể (5–8 vòng review, ~5k–12k token mỗi vòng), ~150k–350k cho nhân vật. Hứa "measured benchmark planned for v1.5"; đến v2.0 vẫn chưa có. Riêng `SKILL.md` đã ~8–9k token mỗi lần nạp; CI giữ trần 4.300 từ (`scripts/ci/skill-budget.json`), hiện ở 4.296.

### 9f.3 Claim của README so với mã

| Claim | Kết quả | Bằng chứng |
|---|---|---|
| "Code-only, procedural, không mesh tải về" (lõi) | ✅ | Factory sinh primitive, shader, hình học từ spec; installer và CLAUDE.md cấm tải mesh/art pack |
| Code-only ở tuyến nhân vật GLB | ⚠️ | `integrations/glb_character_pipeline/README.md:35,88`: giai đoạn 2/3 **mã hoá mesh đo được thành base64 trong file `.ts`**; tài liệu tự nói đây là "hai claim khác nhau". Đúng chữ "không fetch lúc chạy", không còn là procedural |
| Không dùng ảnh texture | ⚠️ | Factory có nhánh `THREE.TextureLoader().load(url)` khi spec có `maps` (`generate_threejs_factory.py:3176`); tuyến chiếu ảnh (projection) đưa ảnh gốc vào bề mặt |
| "Pure stdlib, no PIL, no numpy, no Playwright" (README:305) | ✅ cho `forge/`, ⚠️ cho repo | `forge/` đọc PNG/JPEG bằng `struct`/`zlib`, ảnh khác gọi `sips` (chỉ có trên macOS). Tích hợp tuỳ chọn cần torch, transformers, numpy, Pillow, Playwright, esbuild |
| "Scripts never score visuals; the model judges" (README:304) | ❌ | `divine_eye.py` chấm IoU, SSIM, pHash, ΔE và từ chối cứng; đúng hơn là "script chặn, model chấm phần còn lại" |
| "Token-efficient" | ⚠️ | Thiết kế hợp lý (chỉ sinh pass đang mở khoá, một ảnh so sánh mỗi vòng), nhưng không có số đo |
| Ảnh người → giống người thật | ⚠️ | README "Honesty about limits" tự nói nhân vật chỉ là stylized; issue #74 (ảnh người cho kết quả kém), #126 (Claude/Kimi/GPT không tái tạo được chất lượng demo Pikachu, mỗi lần thử tốn nhiều compute) |
| Test và CI | ✅ | 104 file, 1.453 hàm test `unittest` trong `forge/tests`; CI chạy toàn bộ trên Python 3.10 qua workflow dùng chung ghim SHA, test installer trên Node 18/22, docs-quality (bảng, link, trần từ SKILL). Typecheck TypeScript sinh ra **bị bỏ qua** khi không có checkout showcase (CLAUDE.md tự nói) |
| Installer an toàn | ✅ | `bin/img2threejs.mjs:13` ghim `v2.0.0`, từ chối nhánh và SHA ngắn, `fetch --depth=1` một tag, không ghi đè thư mục không do nó quản lý. Lệnh mẫu dùng `img2threejs@latest` cho CLI, còn skill vẫn ghim tag |

### 9f.4 Bảo mật, mạng, telemetry

- Không thấy telemetry, analytics hay crash reporting (grep posthog/sentry/telemetry/analytics: 0 kết quả có nghĩa). Không có server lắng nghe; các URL `127.0.0.1:5173/5200` chỉ là dev server Vite của repo showcase.
- Kết nối mạng trong mã: `git fetch` của installer (github.com), tải model vision (Hugging Face, Google storage), **upload ảnh lên HF Space TRELLIS** (tuỳ chọn, có thể kèm HF token), CI đọc catalog plugin từ raw.githubusercontent.com và gọi GitHub API để phân loại issue.
- Không truyền cờ bỏ quyền nào cho agent; skill chạy trong quyền mà host đã cấp. Chuỗi plugin `img2` cài thêm repo khác, trong đó plugin `environment` **riêng tư**, cần quyền GitHub.
- Issue #102 (SSRF trong `fetch_cs2_metadata.py`) vẫn mở, nhưng file đã chuyển sang `plugin-cs2`, không còn trong repo gốc.
- `LAB-FINDINGS.md` tự ghi lỗi của harness `img2` v0.2.0: `img2 capabilities` trả lệnh không hợp lệ với `status: answered`, trên macOS chạy nhầm `/usr/bin/read` và thoát mã 0. Tài liệu nội bộ thẳng thắn hơn README.

### 9f.5 So sánh với các mục đã có

| | img2threejs | HyperFrames / Remotion (§2) | Manim / ManimGL (§9c, §9e) | Anatomy (06 §7) · diagram-design (06 §7b) |
|---|---|---|---|---|
| Đầu ra | Hàm TS trả `THREE.Group` có pivot, socket, collider (tài sản 3D tương tác, chưa phải video) | Video MP4 từ HTML/React | Video toán học | Minh hoạ isometric tương tác · sơ đồ 2D |
| Ai làm phần "AI" | Agent chủ; repo không gọi model | Agent chủ | Không có (thư viện) | Agent chủ |
| Kiểm chất lượng | Pixel/hình học tất định + agent tự chấm | `hyperframes check`, lint | Không | Kiểm bằng Chrome |
| Quy mô mã | ~48k dòng Python + 1.453 test | Engine lớn, đội công ty | Thư viện lâu năm | 1 skill + thư viện vẽ |
| License | Apache-2.0; demo không license | Apache-2.0 · Remotion License | MIT | (xem mục 06) |

Điểm khác biệt: img2threejs là **skill có công cụ thật** (nhiều cổng máy hơn hẳn các skill §3–§5), nhưng đầu ra là tài sản 3D, không phải video. Ghép với HyperFrames/OpenFilm khi cần quay thành clip, hoặc dùng `CloudAI-X/threejs-skills` (3,9k★, MIT) khi chỉ cần agent viết three.js thông thường.

### 9f.6 Rủi ro

1. **Chất lượng phụ thuộc agent, khó lặp lại**: demo do chính tác giả làm; người dùng báo không đạt (#74, #126). Điểm duyệt cuối là điểm agent tự ghi.
2. **Tốc độ tăng sao không phản ánh độ chín**: có playbook quảng bá từ ngày đầu; mã lõi gần như dừng sau v2.0.0 (6/9), roadmap v2.1–v3.0 chưa có mã.
3. **Bản quyền nội dung demo**: gallery dựng lại Pikachu, Groot, vũ khí CS2, Starship; repo showcase không có license và tự ghi hình tham chiếu không được cấp lại quyền. Không dùng demo làm tài sản thương mại.
4. **Rò dữ liệu ảnh** khi bật tuyến TRELLIS (ảnh lên HF Space công cộng) và tải model từ HF/Google khi bật tích hợp vision.
5. **Nhà tài trợ là dịch vụ sinh mesh và LLM**: chưa thấy mã ưu tiên dịch vụ của họ, nhưng plugin `img2glb` gọi TRELLIS; theo dõi xem plugin trả phí có xuất hiện không **(chưa xác minh)**.
6. Bus factor 2; một số tiện ích chỉ chạy trên macOS (`sips`).

### 9f.7 Khuyến nghị

- Dùng cho **vật thể cứng, phong cách low-poly/stylized** cần chuyển động (nắp hộp, bánh xe, cánh quạt), nơi đầu ra code diff được có giá trị. Không dùng cho chân dung người thật hay tài sản cần độ chính xác hình học.
- Cài ghim phiên bản: `npx --yes img2threejs@0.1.1 install --ref v2.0.0` rồi `npx --yes img2threejs@0.1.1 doctor`; không cài harness `img2` và plugin trừ khi cần.
- Trước khi tin kết quả, chạy lại cổng tất định (`validate_sculpt_spec.py --strict-quality`, `divine_eye.py`) và **xem tận mắt ảnh so sánh**; không chấp nhận `--ai-vision-score` của agent làm bằng chứng duy nhất. Đặt trần vòng review để giới hạn token.
- Không bật `integrations/mesh3d` với ảnh riêng tư.
- Bài học cho repo của mình (mục 23): tách cổng tất định khỏi điểm VLM, VLM chỉ chạy sau cổng cứng; ghim ref trong installer; trần từ cho SKILL.md trong CI.

**Nguồn §9f:** GitHub search API 1/11/2026 (`repo:img2threejs/img2threejs`, `img2threejs-showcase`, `img2`, `plugin-character`, `plugin-img2glb`, `CloudAI-X/threejs-skills`; issue #74, #102, #126) · clone `--filter=blob:none` 1/11/2026, HEAD `3e7099e`, đọc: README.md, SKILL.md, CLAUDE.md, CONTRIBUTING.md, LAB-FINDINGS.md, CHANGELOG.md, ROADMAP.md, LICENSE (và lịch sử: MIT → Apache-2.0 ở `7b1c62c`), package.json, bin/img2threejs.mjs, docs/TOKEN_COST.md, docs/PROMOTION.md (commit `a27272d`), forge/stage4_review/{divine_eye.py, vlm_gate.py, make_comparison_sheet.py}, forge/stage3_build/{generate_threejs_factory.py, bake_projected_texture.py}, forge/stage1_intake/{run_vision_adapter.py, delight_albedo.py}, forge/_shared/color_metrics.py, integrations/{vision/pyproject.toml, vision/reference_vision.py, mesh3d/generate_reference_mesh.py, glb_character_pipeline/README.md}, scripts/{capture_threejs_playwright.py, issue_triage.py, ci/plugin_table.py, ci/skill-budget.json}, .github/workflows/*.yml, git log/shortlog/tags · https://github.com/img2threejs/img2threejs · https://github.com/img2threejs/img2threejs-showcase · https://img2threejs.io · https://developer.cloud.tencent.cn/article/2718114 · https://github.com/hoainho/img2threejs/wiki

## 9g. Nâng trần 2/11/2026: nguyên lý motion chính thức, reduced-motion và cổng đo cho motion (yêu cầu người dùng)

> Mục 22 có nhiều skill motion, nhưng phần lớn dạy "gu" theo kinh nghiệm cá nhân (§3–§5, §9e). Đợt này thêm **nguyên lý gốc** từ các nhà làm nền tảng, **chuẩn định dạng** và **cổng đo** cho motion trên web. Số liệu đọc bằng GitHub search API ngày 2/11/2026. Clone `--depth 1 --filter=blob:none` 2 repo; trang chuẩn đọc trên web ngày 2/11/2026. **Không cài, không chạy.**

### 9g.1 Trần hiện tại

- Luật motion trong các skill (haidrrrry "10 rule" §5.3, claude-motion taste §5.2, motion-dev-animations-skill §6) là quy tắc tự đặt. Chưa nối về **WCAG** hay hướng dẫn của Apple và Google.
- `prefers-reduced-motion` mới chỉ là một mục trong vài skill (§6, transitions.dev ở mục 06 §7p.5). Chưa có cổng nào thử trang ở chế độ reduced motion.
- Cổng máy hiện có tập trung vào video: `readcheck.mjs`, `hyperframes check`, contact sheet (§9e.4). Phía **web UI motion** chưa có thước đo thực địa (jank, INP, CLS), còn Lottie chưa có bước kiểm hợp lệ theo spec.

### 9g.2 Bảng repo và chuẩn mới

| Repo / chuẩn | Lớp | ★ · license (2/11/2026) | Commit cuối | Vì sao nâng trần | Rủi ro |
|---|---|---|---|---|---|
| **WCAG 2.2**: 2.2.2 Pause, Stop, Hide (A), 2.3.1 Three Flashes (A), 2.3.3 Animation from Interactions (AAA); media query `prefers-reduced-motion` (Media Queries Level 5) | Chuẩn | – · W3C | WCAG 2.2 = ISO/IEC 40500:2025 | Đây là ranh giới bắt buộc: chuyển động tự chạy dài hơn 5 giây và song song nội dung khác phải có cách pause/stop/hide (trừ thiết yếu); flash phải dưới ngưỡng tần số hoặc general/red-flash threshold; motion do tương tác phải tắt được trừ khi thiết yếu (AAA). Đặt thành tiêu chí đạt/trượt cho mọi skill motion | 2.3.3 là mức AAA, nhiều dự án không bắt buộc, nhưng Vercel (mục 06 §7t) và Apple đều coi reduced motion là việc bắt buộc |
| **Apple HIG: Motion** | Chuẩn (nguyên lý) | – | Cập nhật 9/9/2025 (Liquid Glass) | "Add motion purposefully", "make motion optional" (không dùng motion làm kênh duy nhất truyền tin), "let people cancel motion", tránh motion cho tương tác lặp lại nhiều. visionOS: tránh dao động quanh **0,2 Hz** và motion ở rìa tầm nhìn. Tiêu chí App Store về Reduced Motion: tắt hoặc thay hiệu ứng nhiều trục, xoáy, carousel tự chạy | Viết cho app native; khi dùng cho web phải tự quy ra CSS |
| **Material 3 Motion** (m3.material.io) | Chuẩn (nguyên lý + token) | – | – | Motion dạng token: hai scheme *standard* / *expressive*, spring chia hai loại *spatial* (vị trí, kích thước) và *effects* (màu, opacity), mỗi loại có mức fast, default, slow. Hợp để đưa thành token motion trong DTCG (`duration`, `cubicBezier`, `transition`) | Trang chính thức không đọc được bằng công cụ của phiên này. Tên token và giá trị spring chỉ lấy từ các gói bên thứ ba **(chưa xác minh)** |
| `lottie/lottie-spec` | Chuẩn (định dạng) | 118 · Community Specification License 1.0 (mã ví dụ MIT; GitHub báo `NOASSERTION`) | 29/5/2026 | Spec Lottie **v1.0** (Lottie Animation Community, dự án Joint Development Foundation thuộc Linux Foundation, công bố 17/9/2024): JSON Schema cho từng phần tử, kèm thư mục `tests/animations/{valid,invalid}`. Dùng để kiểm file Lottie do agent sinh ra (LottieFiles skill §2.5) trước khi phát hành | v1.0 chưa gồm text layer. Bản 1.1 (tương tác, đánh dấu a11y) mới ở lộ trình. Push cuối 6/2026 |
| `GoogleChrome/web-vitals` | Cổng máy (thực địa) | 8,7k · Apache-2.0 | 16/10/2026 | Thư viện chính thức đo LCP, INP, CLS ở người dùng thật, có build `attribution` chỉ ra phần tử hoặc script gây chậm; v6.2.3. Animation chạy trên main thread làm tăng INP, đổi `top/left/width` gây layout shift: con số này cho biết motion có làm hại trải nghiệm không | Chỉ đo được ở trình duyệt Chromium cho INP/LCP; cần một nơi nhận số liệu (RUM) |

**Đã xem nhưng không thêm:** `theatre-js/theatre` (12,8k★, Apache-2.0): trình biên tập motion cho web, nhưng push cuối **14/8/2024**, coi như đứng yên.

### 9g.3 Stack nâng trần

1. **Hai chế độ trong mọi lần quay và test (vài giờ).** Thêm một lượt Playwright với `reducedMotion: 'reduce'` cạnh lượt thường. Với web UI, kiểm không còn transform lớn hay chuyển động tự chạy. Với video-as-code (HyperFrames, Remotion), ghi chú trong storyboard cảnh nào cần bản tĩnh.
2. **Luật motion lấy từ chuẩn, không từ gu (nửa ngày).** Viết một checklist ngắn: WCAG 2.2.2/2.3.1/2.3.3, các điều của Apple HIG (purposeful, optional, cancelable, tránh 0,2 Hz), các luật animation của Vercel (`transform`/`opacity`, không `transition: all`, ngắt được bằng input; mục 06 §7t). Đặt checklist này trước các luật "taste" của skill §5.3 và §6.
3. **Token motion (1 ngày).** Khai duration, easing và spring theo hai scheme standard/expressive thành token DTCG 2025.10, build bằng Style Dictionary (mục 06 §7t). GSAP, Motion và CSS dùng cùng một nguồn token thay vì số viết tay trong từng skill.
4. **Đo thực địa (1 ngày).** Gắn `web-vitals/attribution`, theo dõi INP và CLS trước và sau khi thêm animation. Phối hợp với `web-quality-skills` (mục 06 §7t) để agent đọc trace.
5. **Kiểm hợp lệ Lottie và hồi quy hình.** Kiểm file Lottie bằng schema của `lottie-spec`. Video render ra thì so với bản đã duyệt bằng VMAF (mục 19 §3d); khung hình web so bằng pixelmatch (mục 06 §7t).

**Nguồn §9g:** GitHub search API 2/11/2026 (`repo:lottie/lottie-spec`, `repo:GoogleChrome/web-vitals`, `repo:theatre-js/theatre`; truy vấn `lottie spec`, `reduced motion`, `web-vitals`) · clone `--depth 1 --filter=blob:none` 2/11/2026: lottie/lottie-spec (HEAD 4b55957, 29/5/2026; README.md, License.md, package.json, schema/, tests/animations/), GoogleChrome/web-vitals (e773747, 16/10/2026; README.md, LICENSE, package.json) · Web 2/11/2026: https://developer.apple.com/design/human-interface-guidelines/motion (bản `.md`, change log 9/9/2025) · https://developer.apple.com/help/app-store-connect/manage-app-accessibility/reduced-motion-evaluation-criteria · https://www.w3.org/TR/WCAG22/ · https://www.w3.org/TR/mediaqueries-5/#prefers-reduced-motion · https://www.linuxfoundation.org/press/lottie-animation-community-announces-lottie-v1.0-specification · https://m3.material.io/styles/motion/overview (không đọc được nội dung; mô tả token theo pub.dev/packages/material_expressive, chưa xác minh)

## 9h. Motion runtime verification

> Mở rộng ngày 2/11/2026. §9g đã thêm WCAG, token và web-vitals; phần này kiểm **trạng thái theo thời gian và vòng đời runtime**. Chỉ đọc code/CI, chưa đo FPS, bộ nhớ hay pixel output. Không có ngưỡng “đẹp” phổ quát.

### 9h.1 dotLottie-web: runtime có kiểm soát

| Thuộc tính | Giá trị và bằng chứng |
|---|---|
| Repo / tác giả | [LottieFiles/dotlottie-web](https://github.com/LottieFiles/dotlottie-web/tree/65d576c12f3ce8ffefd3a4258f74e19f3d668ff9) — runtime do LottieFiles phát triển, Rust/WASM với wrapper web |
| License / số liệu | MIT ([LICENSE](https://github.com/LottieFiles/dotlottie-web/blob/65d576c12f3ce8ffefd3a4258f74e19f3d668ff9/LICENSE)); 936★ ngày 2/11/2026; HEAD `65d576c` (2026-10-30), chưa archive |
| Vì sao đáng tham khảo | [DotLottie](https://github.com/LottieFiles/dotlottie-web/blob/65d576c12f3ce8ffefd3a4258f74e19f3d668ff9/packages/web/src/dotlottie.ts) có `setFrame`, pause/freeze, destroy, event/state machine; phù hợp kiểm một mốc xác định thay vì chụp ngẫu nhiên lúc đang chạy |
| Đường mạng | Mặc định WASM tải từ jsDelivr, fallback unpkg; [loader](https://github.com/LottieFiles/dotlottie-web/blob/65d576c12f3ce8ffefd3a4258f74e19f3d668ff9/packages/web/src/wasm-loader.ts) cho `setWasmUrl` để tắt CDN fallback khi gọi **trước preload/khởi tạo**. Gọi muộn không hủy request đã bắt đầu; buffered retry có thể còn dùng primary URL CDN đã lưu. Muốn offline/CSP chặt phải tự host đúng binary cùng version; worker/GPU có cấu hình riêng cần kiểm |
| CI / giới hạn | [CI](https://github.com/LottieFiles/dotlottie-web/blob/65d576c12f3ce8ffefd3a4258f74e19f3d668ff9/.github/workflows/ci.yml) build/lint/test upstream; việc có test không chứng minh mọi file Lottie hiển thị giống mọi engine. Asset/font/ảnh trong animation có quyền riêng |
| Tích hợp | So với lottie-web (§9e), chọn theo renderer/định dạng/tính tương tác đã thử trên corpus đích. Với Motion/GSAP/CSS (§2/§6), dùng runtime tương ứng; không chuyển mọi animation sang Lottie |

### 9h.2 Chụp một ảnh chưa đủ kiểm motion

[Web Animations Level 1](https://www.w3.org/TR/web-animations-1/) là **Working Draft** (bản TR ngày 5/6/2023), định nghĩa timing model và API; không gọi là W3C Recommendation. `currentTime` đặt được mốc khi pause; `cancel()` bỏ hiệu ứng và có thể làm promise `finished` bị reject, nên test lifecycle cần xử lý cả nhánh cancel.

| Loại lỗi | Phép kiểm phù hợp | Không được suy ra |
|---|---|---|
| Sai trạng thái giữa các mốc | Seek/pause tại trước–trong–sau transition và sau reverse; so thuộc tính và khung hình | Hai ảnh đầu/cuối đẹp không chứng minh không nháy/che chữ ở giữa |
| Race do thao tác người dùng | Hover/focus/click nhanh, đảo chiều, mở–đóng liên tục, unmount khi đang chạy | Một đường autoplay sạch không chứng minh tương tác sạch |
| Lỗi lifecycle/tài nguyên | Tạo–destroy nhiều lần, offscreen/background, resize/DPR, loadError | Không có console error không chứng minh không leak hoặc không gọi mạng |
| Jank và layout | Trace trên thiết bị/mạng đích; frame time, long task, INP/CLS (§9g) | Một con số FPS trung bình không cho biết p95 stall hay tác động tới input |
| Accessibility | Chế độ thường/reduced motion, keyboard/focus, pause control | Tắt animation không được làm mất trạng thái hoặc thông tin cần thiết |

### 9h.3 Stack kiểm chứng

1. Ghim file animation, font/ảnh, runtime và WASM; xác nhận load xong trước khi seek/chụp. Chuẩn bị fallback tĩnh khi load hoặc WASM lỗi.
2. Chọn mốc theo hành vi (start, midpoint, overshoot, settle, cancel/reverse), không chỉ chia đều video. Lưu expected state và điều có thể bác bỏ trước khi xem output.
3. So ảnh bằng pixelmatch/Argos (mục 06) với tolerance có lý do cho anti-aliasing; song song kiểm DOM/state để không coi sai pixel là sai hành vi hoặc ngược lại.
4. Thử reduced-motion và chuỗi input; cleanup listener/worker/player khi unmount, giữ focus sau transition. Khi offscreen player tự freeze, test phải chỉ rõ mong đợi tiếp tục hay pause timeline.
5. Tách phép đo visual correctness khỏi performance: screenshot tại thời gian cố định phục vụ hồi quy; trace chạy ở tốc độ thật trên thiết bị đích phục vụ latency/jank.

**Đính chính phạm vi WCAG §9g:** SC 2.2.2 áp dụng moving/blinking/scrolling tự khởi chạy, dài hơn 5 giây, trình bày song song nội dung khác, trừ khi chuyển động là thiết yếu; SC 2.3.1 có ngưỡng general/red flash và diện tích, không chỉ phép đếm 3 lần/giây. SC 2.3.3 (AAA) cho tắt animation do tương tác trừ khi thiết yếu. Đây là các điều kiện cần giữ khi biến chuẩn thành lint/test; không tự đặt luật “mọi motion đều cấm”.

**Nguồn §9h:** GitHub metadata/clone dotLottie-web ngày 2/11/2026: LICENSE, README, CI, `dotlottie.ts`, `wasm-loader.ts`; [tài liệu runtime LottieFiles](https://docs.lottiefiles.com/en/runtimes/distributions/react/v0.x/api-reference), W3C Web Animations và [WCAG 2.2](https://www.w3.org/TR/WCAG22/). Chưa chạy browser/render benchmark.

## 9i. Kiểm bài đăng "điền form nhận 4 thứ": Agent Team, Skill Motion, Xưởng Repo 18 công cụ, Skill SFX 585 âm (bài người dùng gửi, 2/11/2026)

> Người dùng dán một bài đăng mạng xã hội tiếng Việt, không tên tác giả, không link: "quá nhiều anh em nhắn tin… điền Form", đổi lại nhận 4 thứ: (1) **Agent Team**, app máy tính chia việc cho AI theo vai Lead/Deputy/Planner/Worker/Testing/Hacker, mỗi vai một model (Claude, Codex, Antigravity…); (2) **Skill Motion**, một skill làm kịch bản, hoạt hình 2D/3D, cắt ghép, lời đọc, âm thanh khớp từng khung hình, xuất MP4 "không cần After Effects hay Premiere", kèm 20 phong cách (neon, art deco, hạt sáng, comic, VHS…); (3) **Xưởng Repo**, 18 công cụ mã mở "cài sẵn" (Remotion, GSAP, Three.js, React Three Fiber, Rapier, Howler, Mediabunny, FFmpeg…) chia tổ mỹ thuật/hoạt hình/dựng phim/3D/hậu kỳ, kèm sổ tay; (4) **Skill SFX**, kho 585 âm "không bản quyền" đã chấm 5 sao (439 hiệu ứng + 146 nhạc nền), gõ "chuyển cảnh + ngắn" là ra, nhớ âm đã chọn. **Không có artifact nào đọc được**, nên mục này không xác nhận hay bác bỏ sản phẩm; nó tìm **nguồn gốc các danh sách**, **bản mở tương đương đã đọc mã** cho từng món, và điều kiện để tự dựng/kiểm trước khi nhận file lạ qua form.

### 9i.1 Từng món: tuyên bố → cái kiểm được → bản mở gần nhất

| Món | Kiểm được gì (2/11/2026) | Bản mở gần nhất (đã đọc) | Rủi ro / điều kiện |
|---|---|---|---|
| **Agent Team** (6 vai, mỗi vai một model) | Không tìm thấy repo/app công khai nào dùng đúng bộ vai Lead/Deputy/Planner/Worker/Testing/Hacker (GitHub search API, code search, web). Mẫu "lead + teammate" là tính năng **Agent Teams thử nghiệm của Claude Code** (mục 03 §8f); "mỗi vai một CLI khác nhau" là mẫu subscription routing (mục 23 §3.1, 01 §3h) | `Freedombuiders/AIOS-Lite` (VN, MIT © Tony Hoang, 1★, HEAD `750e0fd` 25/10/2026): "hệ điều hành cho đội agent", `agents/*.yaml` (trợ lý, coder, nghiên cứu viên…), runtime claude/codex/grok/hermes, web Preact, module video có "AI chấm 1–5" cho B-roll · `Manto-X/Agent_Board` (01 §3h: orchestrator/mason/reviewer = Antigravity/Claude/Codex) · `Open-Makers/ai-coding-agents-orchestrator` (01 §3g: PM → Coder → QA) · X-Agents của chủ kho (23 §3.1) | App desktop nhận qua form = nhị phân không nguồn: chạy trong máy ảo, không cấp token đăng/API (mục 12, 20 §3h). Vai "Hacker dò lỗ hổng" cần phạm vi và sandbox như red-team pack (23 §6.2 Claude-Red). Lái nhiều CLI thuê bao để tự động hoá có điều kiện ToS từng hãng (01 §3h.3) |
| **Skill Motion** (2D/3D + lời đọc + âm + MP4, 20 phong cách) | Khẩu hiệu "không cần After Effects/Premiere" là tagline chung của nhóm "every frame is code" (§1, §9b). "20 phong cách neon/art deco/hạt sáng/comic/VHS" khớp mẫu **catalog preset chữ/phụ đề**, không phải 20 bộ phim: `HaiTLU/video-studio` có `embedded-captions/CATALOG.md` **35 style** (neon, neonsign, vhs, glitch, stardust, chalkboard, papercut, arcade, hologram…); `bestagentkits/motion-video-skill` có `style-comic-spiderverse`, `style-glass-keynote`; `charlie947/motion-graphics-skills` là **16 effect** (§3.2) | `hdduytran/one-studio-skill` (VN, 2★, HEAD `a50aefc` 27/10/2026, **không có LICENSE**): plugin Claude Code brief → kịch bản → storyboard → ước tính credit → duyệt keyframe → dựng từng scene (3d, character, diagram, explainer, lottie-rive, screen, text, data) → TTS tiếng Việt qua ZeroTTS → nhạc/SFX → FFmpeg loudnorm; HyperFrames là renderer, Remotion cho 3D có physics; `style-fetch/analyze/draft` đo video mẫu bằng FFmpeg + 2 contact sheet · `bestagentkits/motion-video-skill` (131★ MIT) · `charlie947/motion-graphics-skills` (526★ MIT, §3.2) | "Âm khớp từng khung hình" chỉ tin được khi có **cổng đo** (LUFS/true peak/sync trên MP4 đã xuất: Barty-Bart §9i.1 dòng dưới, `opus-sound-layer qa.py`, X-Studio `qc.py` 23 §3.2); model không nghe được. 3D "dựng trên máy" cần Node + Chrome headless + FFmpeg như one-studio liệt kê |
| **Xưởng Repo 18 công cụ** | **Tìm được gốc:** danh sách **20 repo chia 6 lớp** (Agent skills 3 · Design 2 · Animation 5 · Video 2 · 3D 5 · "Âm thanh và xuất bản" 3) nằm nguyên văn trong `lelongc/tools` `other/agent-video/repo.md` và được `HaiTLU/video-studio` `tai-lieu/NGUON-KY-NANG.md` đối chiếu ngày **16/10/2026** ("Đối chiếu 20 repo theo từng lớp"). 8 tên bài đăng nêu đều có trong 20; 18 = 20 trừ các skill pack. Cùng họ với ảnh "28 repo" §9b | Thư viện thật (GitHub search API 2/11/2026): three.js 117,4k MIT · react-three-fiber 33,4k MIT · howler.js 25,4k MIT (**push cuối 23/11/2025**, v2.2.4) · Mediabunny 7,4k **MPL-2.0** (v1.65.0, push 2/11/2026; CI build/lint/test) · Rapier 6,0k Apache-2.0 (v0.36.1; react-three-rapier 1,5k MIT) · Remotion/GSAP/FFmpeg: license đặc thù, đã ghi §2.2, §2.4, §9b. "Sổ tay việc nào dùng công cụ nào" tương đương `motion-library-atlas` trong `t01090943940-afk/Videos` (từ điển **111 thư viện**, tiếng Trung, snapshot 24/9/2026) và bảng đối chiếu của HaiTLU | "Cài sẵn để dùng ngay" = gói npm; giá trị nằm ở license: Remotion (công ty ≥ 4 người trả phí), GSAP (Standard License), FFmpeg (LGPL/GPL khi phân phối), Mediabunny (MPL-2.0: sửa file thì phải mở file đó). Howler 11 tháng không push: web-audio cho phát trên trình duyệt, không cần cho pipeline xuất MP4 (HaiTLU kết luận "không cần") |
| **Skill SFX** (585 = 439 SFX + 146 nhạc, CC0, 5 sao, nhớ lựa chọn) | Con số 585/439/146 không xuất hiện trong repo công khai nào (code search). Hai cơ chế được nêu đã có bản mở: lọc theo loại + độ dài ("chuyển cảnh + ngắn") và "nhớ âm sếp chọn" (file thư viện người dùng: one-studio `user-library.md`, AIOS-Lite "Kho của tôi") | `Bodila51/opus-sound-layer` (75★ MIT, HEAD `52ac266` 10/10/2026; được HaiTLU vendor thành skill `sound-layer`): `sfx.py kit` **tải lúc chạy 1.139 bản CC0** (Kenney, Freesound) chia 19 loại, `browse` xếp hạng theo tag/độ dài/độ sáng kèm waveform + spectrogram, `search` qua Openverse API, `mix.py` đặt tiếng theo mốc timeline, `qa.py` đo MP4 và exit 1 khi lệch; **không lưu file âm trong repo** · `Barty-Bart/motion-graphics` skill `sound-effects` (610★ MIT, HEAD `3d83d98`): **109 file CC0** bundle dạng OGG (kit 7 tiếng ★ + 103 thay thế) có `manifest.json` nguồn/license từng file, `LICENSES.md`, `TOP-PICKS.md`; **nhạc không bundle** (Mixkit cấm phân phối lại "trong công cụ hoặc template"), bước 0 kiểm license mỗi lần chạy, trộn -16 LUFS đo trên MP4, `report.html` để người đổi tiếng | "146 nhạc nền không bản quyền" là điểm phải hỏi: nhạc CC0 hiếm; Mixkit/Pixabay là royalty-free **không phải CC0** và không được phân phối lại trong công cụ → kho bundle 146 track cần manifest license từng track (CMP-LIC-004/022 của X-Templates). "Chấm 5 sao" = tuyển bằng tai, không kiểm được; "chọn đúng hơn sau mỗi video" = file ghi nhớ, không phải học máy |

### 9i.2 Kết luận và cách dùng

- **Không có gì trong 4 món là mới về cơ chế** so với kho: đội agent nhiều vai (mục 03, 01 §3g/§3h), skill video "every frame is code" (§1–§6), bản đồ thư viện (§9b) và lớp tiếng động đo được (§9 quality gate). Giá trị nếu có nằm ở việc **đóng gói + tiếng Việt**; chính các repo VN công khai (`HaiTLU/video-studio` của Trung tâm Đào tạo ngắn hạn ĐH Thăng Long, 52 skill, không LICENSE; `hdduytran/one-studio-skill`; `Freedombuiders/AIOS-Lite`) cho thấy việc đóng gói ấy đã có bản mở.
- **Tự dựng "Skill SFX" trong một buổi:** cài `Barty-Bart/motion-graphics` (`npx skills add`, chọn `sound-effects`) hoặc `opus-sound-layer`; nếu cần nhạc, giữ nhạc ngoài repo và ghi `--music-source/--music-license` như Barty-Bart; mọi file âm bundle phải có manifest nguồn + license.
- **Tự dựng "Xưởng Repo":** lấy đúng danh sách 20 repo ở `HaiTLU/video-studio` `tai-lieu/NGUON-KY-NANG.md` (có kết luận "cần/không cần" từng thư viện) và đọc license theo §9b; HyperFrames hoặc Remotion + FFmpeg là lõi, phần còn lại thêm khi có việc.
- **Trước khi điền form nhận file:** app desktop/skill lạ chạy trong máy ảo hoặc container, đọc `SKILL.md`/script trước khi cài, không cấp token đăng bài hay API trả phí (mục 12 §4e, 20 §3h/§3u). Lead/Deputy… là tên vai; cổng thật là hook, test và quyền ghi (mục 03 §8f, 21 §10).

**Bài học:** (1) Bài đăng gated bằng form không có artifact → mọi con số (585, 439, 146, 18, 20) là tuyên bố; kho ghi **(chưa xác minh)** và trỏ sang bản mở tương đương thay vì bình luận sản phẩm. (2) Một danh sách thư viện lưu hành dưới nhiều tên và số (28 repo → 20 repo → 18 công cụ); tìm gốc bằng **code search các tên hiếm đi cùng nhau** (Rapier + Howler + Mediabunny) cho ra repo giữ nguyên văn. (3) "Kho âm không bản quyền" phải tách **CC0 (bundle được)** khỏi **royalty-free (không phân phối lại)**; hai bản mở tốt nhất xử lý bằng cách tải lúc chạy hoặc không bundle nhạc.

**Nguồn §9i:** bài đăng người dùng dán 2/11/2026 (không link, không tác giả) · GitHub search API 2/11/2026 (`search/repositories`, `search/code` cho "rapier" "howler" "mediabunny" "remotion" "gsap"; `repo:` cho 12 repo trong bảng) · clone `--depth 1 --filter=blob:none` 2/11/2026: `lelongc/tools` (HEAD `dbe944e`; `other/agent-video/repo.md`) · `HaiTLU/video-studio` (HEAD `786e38c`; README, CLAUDE.md, `tai-lieu/NGUON-KY-NANG.md`, `.claude/skills/embedded-captions/CATALOG.md`, `.claude/skills/sound-layer/SKILL.md`, đếm `.claude/skills/`) · `Freedombuiders/AIOS-Lite` (HEAD `750e0fd`; LICENSE, README, `agents/`, `modules/video/docs/dung-nhanh-architecture.md`) · `hdduytran/one-studio-skill` (HEAD `a50aefc`; README, `plugins/one-studio/skills/one-studio/references/`) · `t01090943940-afk/Videos` (HEAD `f3d138e`; `motion-library-atlas/SKILL.md`, đếm `references/libraries/`) · `Bodila51/opus-sound-layer` (HEAD `52ac266`; LICENSE, README) · `Barty-Bart/motion-graphics` (HEAD `3d83d98`; `skills/sound-effects/{SKILL.md,README.md,TOP-PICKS.md,MUSIC.md,LICENSES.md}`, đếm `sfx/`) · `charlie947/motion-graphics-skills` (HEAD `229022e`; `skills/motion-effects/references/effects.md`) · `bestagentkits/motion-video-skill` (HEAD `a73702b`; `references/`) · `Vanilagy/mediabunny` (HEAD `aa59231`; LICENSE, package.json, `.github/workflows/`) · `goldfire/howler.js` (HEAD `1d30535`; LICENSE.md, package.json) · `dimforge/rapier` (HEAD `475caa3`; LICENSE, Cargo.toml) · WebSearch 2/11/2026 (không thấy nguồn nào cho tên 4 món hay bộ vai 6 người)

## 9j. Nâng trần 4/11/2026: motion và video là artifact phần mềm có thể nghiệm thu

**Trần hiện tại:** §9g–9h đã có reduced-motion và kiểm runtime. Xưởng còn cần nối source → render → asset được phát hành, để cùng một cảnh có thể tái kiểm khi agent đổi code, font, media hay browser. Một ảnh đẹp không chứng minh timeline, âm thanh, phụ đề và giấy phép đều đúng.

<a id="remotion-factory"></a>

### 9j.1 Remotion: seed và license là hai hợp đồng khác nhau

Đọc mã/LICENSE/CI **2026-11-04**, SHA `fe9f0c372706f2039da6b2a0a92b92aa746e69cf`; chưa cài, render hoặc chạy test upstream.

`packages/core/src/random.ts` cho kết quả pseudo-random ổn định khi truyền cùng string/number; **`random(null)` gọi `Math.random()`**. Vì vậy dùng API tên `random` không tự tạo render tất định. Seed cố định cũng không khoá font, ảnh URL động, timestamp, codec, browser hay GPU. `render-media.ts` nhận `inputProps`, `frameRange`, concurrency và timeout: cần lưu chúng cùng render manifest, không chỉ giữ file MP4.

`LICENSE.md` và `packages/core/LICENSE.md` là **Remotion License**, không phải MIT/Apache. Free License bao gồm cá nhân và tổ chức có lợi nhuận tới 3 nhân viên theo văn bản đã đọc; các trường hợp ngoài nhóm đủ điều kiện phải có Company License. Có thêm điều kiện use case trong license. Dự án có thể đọc source nhưng không vì thế được ghi `open_source=true` theo nghĩa license OSI. Quyền font, nhạc, ảnh và template vẫn phải kiểm riêng; nhãn license package phụ không thay license engine.

| Pipeline | Phù hợp với xưởng | Điều kiện / lựa chọn thay thế |
|---|---|---|
| Remotion, React + frame | Demo sản phẩm, explainers có data/props, cần kết hợp hệ sinh thái React | Kiểm điều kiện pháp nhân/use case trước mua công suất render; so [HyperFrames](#2-nền-tảng-chính-thức-nhóm-e) khi muốn HTML pipeline |
| HyperFrames, đã có §2/§9e | Nhóm đã có HTML/CSS và cần render theo scene | Pin browser/FFmpeg và resource budgets; Apache của toolkit không cấp quyền media bên ngoài |
| Motion Canvas, đã có §9b | Explainer kỹ thuật cần timeline bằng code | So công sức scene graph với layout React; test trên frame/timestamp đã chốt |
| Motion/GSAP cho UI, đã có §6 | Animation nằm trong app tương tác | Kiểm input/focus/reduced-motion trong browser; video offline không kiểm được trải nghiệm bàn phím |

### 9j.2 Hợp đồng artifact và cổng kiểm

| Cổng ở dự án tích hợp | Artifact cần lưu | Tình huống phải bắt được |
|---|---|---|
| Input | Hash source, props, seed, scene duration/fps, asset manifest và quyền dùng | URL/font đổi âm thầm; thiếu quyền phát hành; số lượng frame sai |
| Render | Engine/browser/codec version, kích thước, concurrency, lệnh, log và checksum output | Timeout, frame đen/trống, media chưa tải, thiếu frame/cuối cảnh bị cắt |
| Timeline | Frame mốc trước/giữa/sau transition; contact sheet hoặc video review | Text đè, vùng an toàn sai, nhảy layout; snapshot một frame không đủ |
| Nội dung và âm thanh | Transcript/subtitle timing, nguồn số liệu, loudness/peak và audio duration | Claim sản phẩm không có thật, subtitle lệch, clipping hoặc track im lặng |
| UI motion | Kết quả test với reduced-motion, keyboard/focus và thiết bị yếu | Tắt animation làm mất trạng thái/điều hướng; hiệu ứng chặn thao tác |
| Regression | Baseline theo môi trường; số cảnh và frame được so; lý do duyệt diff | Cổng chạy 0 cảnh, baseline tự bị ghi đè, noise GPU làm diff mất tác dụng |

Stack tham khảo: review brief/claim → đóng băng assets/seed → render mẫu đại diện → kiểm cấu trúc file và timeline → review nội dung/tiếp cận → promote đúng checksum. Ngưỡng pixel diff/loudness/fps do mục tiêu phát hành quyết định; không có một ngưỡng chung cho mọi nền tảng. Byte-for-byte video giống nhau giữa phần cứng khác nhau **chưa được xác minh** trong đợt này.

CI upstream có kế hoạch “affected tests” rồi chạy các nhánh browser/render theo phạm vi đổi. Khi dùng làm mẫu, kiểm cả planner và job tổng hợp; “có job browser test” không có nghĩa mọi PR render mọi composition. Kết hợp [mục 30](../30-software-testing-quality/README.md) cho chiến lược regression và [mục 31](../31-software-supply-chain-security/README.md) cho artifact/license.

**Đã đổi so với lượt trước:** làm rõ giới hạn determinism và đính chính `open_source` của Remotion trong catalog. Không suy thay đổi license mới chỉ từ việc đọc lại cùng văn bản.

**Nguồn §9j:** [LICENSE.md](https://github.com/remotion-dev/remotion/blob/fe9f0c372706f2039da6b2a0a92b92aa746e69cf/LICENSE.md) · [packages/core/LICENSE.md](https://github.com/remotion-dev/remotion/blob/fe9f0c372706f2039da6b2a0a92b92aa746e69cf/packages/core/LICENSE.md) · [packages/core/src/random.ts](https://github.com/remotion-dev/remotion/blob/fe9f0c372706f2039da6b2a0a92b92aa746e69cf/packages/core/src/random.ts) · [packages/renderer/src/render-media.ts](https://github.com/remotion-dev/remotion/blob/fe9f0c372706f2039da6b2a0a92b92aa746e69cf/packages/renderer/src/render-media.ts) · [.github/workflows/push.yml](https://github.com/remotion-dev/remotion/blob/fe9f0c372706f2039da6b2a0a92b92aa746e69cf/.github/workflows/push.yml).

## 9k. Đọc lại lemomo-ai/lemo-opuscar: 66 phong cách phim làm bằng code, cài bằng plugin Claude Code (ảnh slide người dùng gửi, đọc mã 8/11/2026)

> Ảnh gồm năm slide TOPMAX: "Lemo-Opuscar là gì?", "66 phong cách chọn là dùng", "Cài 2 lệnh, rồi nói bằng lời", "Agent làm việc như một studio nhỏ", "Biến phong cách có sẵn thành của riêng bạn". Bổ sung cho bảng ở §9e.

| Thuộc tính | Giá trị (8/11/2026) |
|---|---|
| Repo | https://github.com/lemomo-ai/lemo-opuscar · **13.396★, 1.564 fork** (GitHub search API) · tạo 26/9/2026 · 122 commit · gallery lemomo-ai.github.io/lemo-opuscar |
| Giấy phép | Mã và tài liệu MIT; phim mẫu và ảnh tĩnh CC BY 4.0; phim bạn làm ra thuộc về bạn |
| Thành phần | 66 phong cách trong `styles/` (mỗi thư mục có `STYLE.md` và phim mẫu), `DIRECTOR.md` (câu chuyện, âm thanh, nhịp, máy quay), `TECHNIQUE.md` (render khung, giọng, nhạc, mix), `MY-STYLES.md`; `core/` gồm render (`page.mjs`, `video.mjs`, `mux.sh`, `readcheck.mjs`), audio (`sampler.py`, `sfx.py`), TTS, three |
| Yêu cầu | Node 20+, ffmpeg 7+, Python 3.11+ (hoặc uv); mỗi phim khoảng 30–60 phút agent; mặc định 1920×1080, 24 fps |

Điểm mạnh:

- **Mọi thứ đều là code**: hình vẽ bằng trang canvas và WebGL render từng khung, nhạc nền viết từ thư viện sample miễn phí, lời dẫn bằng text-to-speech; không dùng model tạo video, không dùng cảnh quay có sẵn.
- **Phong cách phủ rộng, nào cũng có phim mẫu**: bản tin, tư liệu, Evidence Films (mọi con số có nguồn), vẽ tay và màu nước, truyền thống Đông Á, in ấn, đồ họa chữ, keynote, hoạt hình và anime, game, các thời kỳ điện ảnh, vật liệu và 3D. Phim tổng hợp OPUSCAR 98 (6:31) dựng 98 phong cách.
- **Agent làm như một studio nhỏ**: viết kịch bản, lời dẫn, storyboard, nhạc, hiệu ứng âm thanh rồi render; hỏi một lần từ đầu về chỗ chưa rõ và về giọng, nhạc, tư liệu của bạn; có thể dừng một lần để bạn duyệt storyboard.
- **Phong cách riêng**: đổi màu thương hiệu, logo, font, nhân vật hoặc bắt đầu từ trang trắng; năm bước (trả lời câu hỏi, duyệt tóm tắt, xem khung mẫu, nhận phim demo 15–30 giây, lưu); lưu trong `~/lemo-my-styles/<name>/`, cập nhật thư viện không đụng tới.

Cài và dùng:

```sh
claude plugin marketplace add lemomo-ai/lemo-opuscar
claude plugin install lemo-opuscar@lemolab
```

Rồi nói bằng lời, gọi tên phong cách bằng tiếng Anh hoặc tiếng Trung, ví dụ "Make a 45-second film in the watercolor style about…". Gõ `/lemo-opuscar:lemo-opuscar` để được hỏi từng bước. Agent khác: copy `plugin/skills/lemo-opuscar/` vào thư mục skill. Tác giả tinh chỉnh các phong cách cho Claude Opus 5.5.

**Nguồn §9k:** ảnh slide người dùng gửi 8/11/2026 · clone https://github.com/lemomo-ai/lemo-opuscar HEAD `5c05490cc55dfb54f8f4c333f0f0e79cb6500564`: https://github.com/lemomo-ai/lemo-opuscar/blob/5c05490cc55dfb54f8f4c333f0f0e79cb6500564/README.md · https://github.com/lemomo-ai/lemo-opuscar/blob/5c05490cc55dfb54f8f4c333f0f0e79cb6500564/LICENSE · https://github.com/lemomo-ai/lemo-opuscar/blob/5c05490cc55dfb54f8f4c333f0f0e79cb6500564/MY-STYLES.md · GitHub search API 8/11/2026.

## 9l. Kiểm ảnh "4 skill Claude Code làm animation": Three.js, GSAP, Design DNA, Motion Design (ảnh người dùng gửi, đọc mã 16/11/2026)

> Ảnh TOPMAX "Claude Skills Collection" gồm 4 thẻ. Ba repo đã có trong bảng §2 (GSAP §2.4, LottieFiles §2.5, threejs-skills ở danh sách §9b); mục này đọc lại và thêm hồ sơ **Design DNA**. Số liệu trên thẻ khớp mã: threejs-skills nhắm three.js r186, 13 skill; gsap-skills 8 skill; Design DNA quy trình 3 pha và ví dụ dựng lại hero bun.sh lệch màu trung bình ΔE 0,87; motion-design-skill có checklist 8 bước và 12 nguyên lý Disney. Số sao trên thẻ Three.js (118K) và GSAP (30,4K) là của thư viện gốc `mrdoob/three.js` và `greensock/GSAP`.

### 9l.1 Bảng nhanh

| # | Skill | Repo | ★ (16/11/2026) | Giấy phép | Làm gì | Cài |
|---|---|---|---|---|---|---|
| 01 | Three.js | `CloudAI-X/threejs-skills` | 4.222 | MIT | 13 skill: fundamentals, geometry, materials, textures, lighting, shaders, postprocessing, animation, interaction, loaders, asset pipeline, performance, React Three Fiber; nhắm three.js r186 | `npx skills add cloudai-x/threejs-skills` |
| 02 | GSAP | `greensock/gsap-skills` | 18.536 | MIT | 8 skill chính thức: core, timeline, ScrollTrigger, plugins, utils, React, frameworks (Vue, Svelte…), performance; GSAP miễn phí cả plugin | `npx skills add https://github.com/greensock/gsap-skills` |
| 03 | Design DNA | `zanwei/design-dna` | 2.131 | MIT | Đo "ADN thiết kế" từ ảnh hoặc link rồi dựng lại cùng phong cách | `npx skills add zanwei/design-dna` |
| 04 | Motion Design | `LottieFiles/motion-design-skill` | 3.212 | MIT | Dạy agent nghĩ như đạo diễn chuyển động trước khi viết code: thời lượng, easing, thứ tự xuất hiện | `npx skills add LottieFiles/motion-design-skill` |

### 9l.2 Điểm mạnh từng skill

- **threejs-skills**: viết cho đúng một phiên bản (three.js r186, React Three Fiber 9.8, drei 10.7, gltf-transform 4.5) vì dữ liệu huấn luyện trộn nhiều bản; mỗi skill có mục "Common Mistakes" ghi code cũ hay sai → cách sửa ở r186 kèm lý do (ví dụ `RGBELoader` thành `HDRLoader`, `Clock` nhường cho `Timer`). Ví dụ dùng `WebGLRenderer`, phần WebGPU và TSL dùng `WebGPURenderer`.
- **gsap-skills**: do chính GreenSock viết, có file hướng dẫn cho Claude, Gemini và agent chung (`CLAUDE.md`, `GEMINI.md`, `AGENTS.md`), `llms.txt` và thư mục ví dụ.
- **Design DNA** (mới): skill trích và áp bản sắc thiết kế thành JSON máy đọc được theo ba chiều: design system (token màu, chữ, spacing, layout, shape, elevation, motion, component), design style (cảm xúc, ngôn ngữ hình ảnh, bố cục, giọng thương hiệu), visual effects (Canvas, WebGL, 3D, particle, shader, scroll, cursor, SVG animation). Ba pha: Structure (xem schema), Analyze (từ ảnh hoặc URL ra hồ sơ JSON đủ trường), Generate (dựng HTML/CSS/JS tự chứa theo DNA). Màu không ước bằng mắt: `measure-colors.mjs` chạy k-means tất định trên pixel thật để lấy mã hex, tỉ lệ phủ và vai trò màu; `verify.mjs` đo lại bản dựng và so ΔE. README ghi bản đo được dựng lại hero bun.sh khớp mọi token (PASS, ΔE trung bình 0,87). README có 6 ngôn ngữ; script có test.
- **motion-design-skill**: không gắn thư viện, dùng được với CSS, GSAP, Lottie, Framer Motion; `SKILL.md` có checklist 8 bước, kiểu tính cách chuyển động, bảng thời lượng và easing; thư mục `director/` (ba trụ cột, 12 nguyên lý Disney cho UI, cảm xúc sang chuyển động, biên đạo), `patterns/` (vào/ra, trạng thái thành công/lỗi/loading/hover, chuyển động nền, nhiều phần tử), `reference/` (bảng timing, checklist chất lượng, xử lý sự cố).

### 9l.3 Dùng cùng nhau

1. Lấy phong cách từ trang tham khảo bằng Design DNA (đo màu thật, không đoán).
2. Lên nhịp và easing theo Motion Design.
3. Dựng chuyển động UI và cuộn trang bằng GSAP; cảnh 3D bằng three.js theo threejs-skills.
4. Kiểm lại bằng `verify.mjs` của Design DNA và chuỗi khung hình (§9h).

**Nguồn §9l:** ảnh người dùng gửi 16/11/2026 · clone `--filter=blob:none` 16/11/2026: https://github.com/CloudAI-X/threejs-skills/blob/0e181866f095b5f06d005133876e926515390d95/README.md · https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/README.md · https://github.com/zanwei/design-dna/blob/593e39bc9e3652734653bd75544a333d7d43615e/README.md · https://github.com/zanwei/design-dna/blob/593e39bc9e3652734653bd75544a333d7d43615e/SKILL.md · https://github.com/LottieFiles/motion-design-skill/blob/f9a8a041b85185ee4881b3471d3415e939aac772/README.md · GitHub search API 16/11/2026.

## 9m. Kiểm ảnh "20 repo / một motion studio": skill, 3D, hiệu ứng, chuyển động, âm thanh, xuất video (ảnh người dùng gửi, đọc mã 19/11/2026)

> Ảnh lưới 20 thẻ tiêu đề "Fable 5.2 motion design skills", chia nhóm Skills, 3D, FX, Motion, Sound, Export. Đây là danh sách tuyển chọn trong ảnh, không phải một repo. Kiểm từng mục bằng GitHub search API 19/11/2026 và clone nông 7 repo chưa có trong kho (HEAD ghi ở SOURCES).

### 9m.1 Hai mươi mục và chỗ có trong kho

| Mục trong ảnh | Repo | Trong kho |
|---|---|---|
| /motion-design-skill | `LottieFiles/motion-design-skill` | 22 §9l |
| ai-kit | chưa xác định (ảnh chỉ ghi tên ngắn, tìm GitHub không ra repo motion khớp) | — |
| Remotion Skills | `remotion-dev/skills` | 19 §3h |
| /hairline | `lucasmarkes/hairline` | 06 §7zd |
| /anatomy | `wheresryan22/anatomy` | 06 (hồ sơ Anatomy) |
| /anatomy-reveal | `annnguyentt/anatomy-reveal-skill` | mới, §9m |
| /blender-agents (MCP) | chưa xác định; MCP cho Blender đã có `ahujasid/mcp-for-blender` | 14, 19 §3h |
| Three.js | `mrdoob/three.js` | 19 §3h |
| react-three-rapier | `pmndrs/react-three-rapier` | mới, §9m |
| react-postprocessing | `pmndrs/react-postprocessing` | mới, §9m |
| three.quarks | `Alchemist0823/three.quarks` | mới, §9m |
| Tweakpane | `cocopon/tweakpane` | mới, §9m |
| GSAP | `greensock/GSAP` | 19 §3h |
| Remotion | `remotion-dev/remotion` | 19 §3h |
| Manim | `ManimCommunity/manim` | 22 |
| Lottie | `airbnb/lottie-web` | 22 |
| Openverse API | `WordPress/openverse` | mới, §9m |
| librosa | `librosa/librosa` | mới, §9m |
| WhisperX | `m-bain/whisperX` | 14 |
| FFmpeg | `FFmpeg/FFmpeg` | 19 §3h |

Kết quả: 11 mục đã có hồ sơ, 7 mục thêm mới bên dưới, 2 mục chưa xác định được repo.

### 9m.2 Bảy repo mới

| Repo | ★ (19/11/2026) | Giấy phép | Làm gì | Điểm mạnh (đọc mã) | Cài | Điều kiện dùng |
|---|---|---|---|---|---|---|
| [`annnguyentt/anatomy-reveal-skill`](https://github.com/annnguyentt/anatomy-reveal-skill) | 119 | MIT | Skill cho agent dựng bất kỳ đồ vật nào thành hình giải phẫu isometric nhiều bộ phận, rồi xuất trang tách lớp tương tác và phim reveal MP4 30 fps (9:16, 4:5, 1:1, 16:9; 3–60 giây), từ ảnh chụp hoặc chỉ từ tên đồ vật. | Ví dụ có sẵn là máy espresso 82 bộ phận kèm phim demo; quy trình có bước kiểm (`npm run check`) trước khi render và encode; dùng lại kit của `wheresryan22/anatomy` (MIT, ghi trong THIRD_PARTY_NOTICES.md). | `git clone https://github.com/annnguyentt/anatomy-reveal-skill ~/.claude/skills/anatomy-reveal` | Node.js 20+, Chrome/Chromium/Edge (hoặc `CHROME_PATH`), ffmpeg, ImageMagick 7. |
| [`pmndrs/react-three-rapier`](https://github.com/pmndrs/react-three-rapier) | 1.688 | MIT | Thư viện bọc engine vật lý Rapier (WASM) cho react-three-fiber: `<Physics>`, `<RigidBody>`, collider tự sinh (hull, cuboid…) để cảnh 3D có va chạm, trọng lực. | API khai báo gọn trong JSX; bản v2 hỗ trợ @react-three/fiber v9 và React 19 (React 18 dùng v1); chế độ `debug` vẽ collider; có trang API docs. | `npm install @react-three/rapier` | Commit nhánh chính mới nhất 3/11/2025 (repo vẫn có push 12/10/2026); cần react-three-fiber. |
| [`pmndrs/react-postprocessing`](https://github.com/pmndrs/react-postprocessing) | 1.663 | MIT | Bọc thư viện postprocessing cho react-three-fiber: chuỗi hiệu ứng hậu kỳ (Bloom, DepthOfField, Noise, Vignette…) trong `<EffectComposer>`. | EffectPass gộp nhiều hiệu ứng vào ít lượt render; dùng một tam giác phủ màn hình thay quad; MSAA WebGL2 bật mặc định; demo thật kèm mã. | `npm install @react-three/postprocessing` | Cần react-three-fiber; README tự nhận chưa nhắm tới điều phối hiệu ứng phức tạp. |
| [`Alchemist0823/three.quarks`](https://github.com/Alchemist0823/three.quarks) | 1.237 | MIT | Hệ hạt và thư viện VFX hiệu năng cao cho three.js viết bằng TypeScript. | BatchedRenderer gộp draw call; nhập hệ hạt Shuriken của Unity; trình sửa trực quan quarks.art/create; hệ plugin cho behavior và emitter tuỳ biến. | `npm install three.quarks` | Cần three.js. |
| [`cocopon/tweakpane`](https://github.com/cocopon/tweakpane) | 4.712 | MIT | Bảng điều khiển nhỏ gọn để chỉnh tham số và theo dõi giá trị lúc chạy (cảm hứng từ dat.GUI). | Không phụ thuộc gói nào; binding số, chuỗi, boolean, màu, điểm 2D/3D/4D, binding chỉ đọc; folder, tab, button; theme, plugin, xuất/nhập JSON, hỗ trợ mobile; có Design Kit Figma. | `npm install tweakpane` (TypeScript thêm `@tweakpane/core`) | Từ v4 chỉ ES module (CommonJS dùng 3.x); commit cuối 15/3/2026. |
| [`WordPress/openverse`](https://github.com/WordPress/openverse) | 702 | MIT | Máy tìm kiếm ảnh, âm thanh có giấy phép mở (tương thích GPL) của WordPress, chạy tại openverse.org; monorepo gồm catalog, ingestion server, API và frontend. | Catalog thu metadata bằng Apache Airflow; API REST Django để tìm kiếm; frontend Vue/Nuxt; có docker-compose và dữ liệu mẫu để chạy cục bộ. | Gọi API công khai của openverse.org; tự chạy: `docker-compose up` theo tài liệu `documentation/` | Mỗi tác phẩm giữ giấy phép riêng (CC, public domain), phải đọc giấy phép và ghi công từng file trước khi dùng. |
| [`librosa/librosa`](https://github.com/librosa/librosa) | 9.029 | ISC | Thư viện Python phân tích âm thanh và nhạc: thuật toán nền cho truy hồi thông tin âm nhạc (beat, tempo, phổ, onset…). | Tài liệu đầy đủ kèm tutorial tại librosa.org; cài qua PyPI hoặc conda-forge; `librosa.cite()` lấy DOI theo từng phiên bản để trích dẫn. | `pip install librosa` | Python 3. |

### 9m.3 Ghép thành một xưởng motion thế nào

- **Skill cho agent:** Motion Design Skill (LottieFiles), Remotion Skills, Anatomy và Anatomy Reveal cho hình giải phẫu và phim reveal.
- **3D và hiệu ứng trên web:** Three.js làm nền, react-three-rapier thêm vật lý, react-postprocessing thêm hậu kỳ, three.quarks thêm hạt và VFX, Tweakpane để chỉnh tham số khi dựng.
- **Chuyển động và video:** GSAP cho timeline web, Remotion dựng video bằng React, Manim cho hoạt hoạ toán, Lottie cho animation vector nhẹ.
- **Âm thanh và xuất bản:** Openverse tìm nhạc và hiệu ứng âm có giấy phép mở, librosa bắt beat để cắt cảnh theo nhạc, WhisperX làm phụ đề khớp từng từ, FFmpeg encode bản cuối.

<a id="9n-14-repo-animation"></a>

## 9n. Kiểm bài đăng "14 repo cho agent làm UI động" (bài người dùng gửi, đọc mã 14/12/2026)

> Bài đăng trên X của @maxinspo ("Static UI is dead. Feed your agent these 14 repos") liệt kê 14 URL GitHub. Đoạn dán bị ngắt dòng giữa tên repo (ví dụ `flohoeller/aff` / `ectui`), nên ghép lại theo tên rồi đối chiếu từng repo bằng GitHub search API 14/12/2026: cả 14 repo đều tồn tại, không repo nào archived. 7 repo đã có hồ sơ trong kho, 7 repo mới được đọc bằng clone nông (`--depth 1 --filter=blob:none`, HEAD ghi ở SOURCES), không chạy mã.

### 9n.1 Mười bốn mục và chỗ có trong kho

| # | Repo | ★ (14/12/2026) | License | Trong kho |
|---|---|---|---|---|
| 1 | `flohoeller/affectui` | 1.383 | MIT | 06 §7za |
| 2 | `motiondivision/motion` | 36.463 | MIT | 22 §2.6, hồ sơ Motion |
| 3 | `juliangarnier/anime` | 75.772 | MIT | 22 hồ sơ anime.js |
| 4 | `remotion-dev/skills` | 9.332 | (GitHub không ghi) | 22 §2.3, 19 §3h |
| 5 | `airbnb/lottie-web` | 32.937 | MIT | 22 hồ sơ lottie-web |
| 6 | `ManimCommunity/manim` | 44.063 | MIT | 22 hồ sơ Manim (Community) |
| 7 | `motion-canvas/motion-canvas` | 20.996 | MIT | 22 hồ sơ Motion Canvas |
| 8 | `konvajs/konva` | 15.168 | MIT | mới, §9n |
| 9 | `jonobr1/two.js` | 8.890 | MIT | mới, §9n |
| 10 | `mattdesl/gifenc` | 478 | MIT | mới, §9n |
| 11 | `jeremyckahn/shifty` | 1.716 | MIT | mới, §9n |
| 12 | `lume/lume` | 1.679 | MIT | mới, §9n |
| 13 | `CreateJS/TweenJS` | 3.681 | MIT | mới, §9n |
| 14 | `franciscop/ola` | 1.995 | MIT | mới, §9n |

Số sao của 7 repo cũ chỉ là số đọc lại ngày 14/12 để so; hồ sơ gốc giữ nguyên ngày kiểm và mức kiểm của chúng (affectUI đọc 8/11 với 523★, 6 repo còn lại đọc 23/11).

### 9n.2 Bảy repo mới

| Repo | ★ (14/12/2026) | License | Làm gì | Điểm mạnh (đọc mã) | Cài | Điều kiện / rủi ro |
|---|---|---|---|---|---|---|
| [`konvajs/konva`](https://github.com/konvajs/konva) | 15168 | MIT | Framework canvas 2D theo scene graph (Stage › Layer › Group › Shape): mỗi hình có sự kiện, kéo thả, biến đổi, cache và xuất ảnh riêng; dùng cho trình chỉnh thiết kế, whiteboard, sơ đồ, annotation. | `Animation` và `Tween` dựng trên vòng khung hình (`frame.timeDiff`, `frameRate`); `Transformer` chọn/đổi kích thước hình; ba backend Node (`canvas`, `skia-canvas`, `napi`) để dựng ngoài trình duyệt; CI chạy ma trận `test:types`, `test:import`, `test:browser`, `test:node`; `REVIEW-TASKS.md` công khai lỗi đã biết và lỗi cố ý không sửa. | `npm install konva`; có `react-konva`, `vue-konva`, `svelte-konva`, `ng2-konva`. | GitHub gắn license `NOASSERTION` nhưng LICENSE thật là MIT (bản quyền kép: KineticJS 2011–2013 của Eric Rowell và Konva 2014 trở đi của Anton Lavrenov). README còn badge trỏ tới workflow `test-browser.yml` và `test-node.yml` không tồn tại (repo chỉ có `test.yml`, `release.yml`). Cùng nhóm bảo trì bán Polotno (SDK trình chỉnh thiết kế thương mại). |
| [`jonobr1/two.js`](https://github.com/jonobr1/two.js) | 8890 | MIT | API vẽ 2D không phụ thuộc renderer: cùng một đoạn mã dựng hình ra SVG, Canvas2D hoặc WebGL; có scene graph (Group, Path, Shape), gradient, texture, sprite và nạp SVG. | `two.load()` nạp SVG qua tài liệu tách rời đã lọc (bỏ nội dung chủ động, stylesheet, tham chiếu ngoài), còn `two.interpret()` không lọc và chỉ dành cho DOM tin cậy; CI có fuzzing trình duyệt chạy mỗi ngày (fast-check + Playwright), test trên Chromium/WebKit/Firefox, CodeQL, OpenSSF Scorecard; có `CLAUDE.md` mô tả kiến trúc cho agent và workflow `copilot-setup-steps.yml`. | `npm install two.js` hoặc nạp `two.min.js`. | Không có thư viện tween riêng: chuyển động đi qua sự kiện `update` do bạn tự viết. Số phiên bản 0.8.x nên API còn có thể đổi. Nạp SVG của người khác phải dùng `load()`, không dùng `interpret()`. |
| [`mattdesl/gifenc`](https://github.com/mattdesl/gifenc) | 478 | MIT | Bộ mã hoá GIF thuần JavaScript, nhanh và nhẹ: lượng tử hoá màu (`quantize`), ánh xạ bảng màu (`applyPalette`) và ghi từng khung (`GIFEncoder`); chạy trên trình duyệt và Node. | Hỗ trợ ảnh động, trong suốt, bảng màu riêng từng khung; chia việc cho nhiều web worker; bộ lượng tử hoá là bản port của PnnQuant.js; README tự đo 150 khung 1024×1024 mất khoảng 2,1 giây (số của tác giả); chỉ khoảng 1.170 dòng nguồn nên đọc hết được. | `npm install gifenc` hoặc nạp `https://unpkg.com/gifenc`. | Tự gắn nhãn thực nghiệm (stability badge `experimental`), không có `.github` nên không có CI, các tệp trong `test/` là ví dụ và benchmark chứ không có câu lệnh khẳng định. Commit cuối 19/9/2024. `src/pnnquant2.js` mang dòng bản quyền Mark Tyler, Dmitry Groshev và Miller Cy Chan trong khi LICENSE.md chỉ ghi Matt DesLauriers: nhúng vào sản phẩm thì giữ cả hai thông báo (license của PnnQuant.js gốc chưa đọc, chưa xác minh). Chưa có dithering, interlacing. |
| [`jeremyckahn/shifty`](https://github.com/jeremyckahn/shifty) | 1716 | MIT | Engine tween TypeScript tối thiểu: `tween()` và `Tweenable` điều khiển phát/dừng từng tween, hook vòng đời, hỗ trợ `Promise`, nội suy cả chuỗi (màu, đơn vị), `Scene` gom nhiều tween. | Bộ easing chuẩn kèm `setBezierFunction`; lịch cập nhật dùng `requestAnimationFrame` và rơi về `setTimeout`, có `Tweenable.setScheduleFunction` để thay (chạy được ngoài trình duyệt); CI chạy lint, Jest kèm coverage, `tsc`, build, rồi `smoke-test-package.js` đóng gói như `npm publish`, cài vào dự án tạm và nạp qua mọi entry point, vì Jest chỉ kiểm `src`. | `npm install --save shifty` | README ghi hỗ trợ Node 10 trở lên trong khi CI chạy Node 22. Tự nhận là lớp thấp để công cụ cấp cao bọc lại, không có timeline nhiều lớp như GSAP. Vòng cập nhật dùng đồng hồ thật nên không tự cho kết quả tất định theo từng khung video. |
| [`lume/lume`](https://github.com/lume/lume) | 1679 | MIT | Bộ phần tử HTML (web component) dựng cảnh 2D/3D tương tác bằng CSS3D, WebGL hoặc cả hai, ví dụ `<lume-box size="1 2 3">`; monorepo gồm `@lume/element`, `element-behaviors`, `autolayout`, `three-projected-material`. | Dựng cảnh bằng thẻ HTML nên agent sinh và sửa được bằng văn bản; có `Motor` (vòng lặp) và `PropertyAnimator` trong `src/core`; hành vi gắn lên phần tử bằng `element-behaviors`; CI chạy 3 hệ điều hành (kiểm format, build, test, kiểm cây git sạch); có `.github/copilot-instructions.md`. | `npm install lume` | Bản `0.3.0-alpha.46` (alpha). Commit cuối nhánh `main` là 13/10/2025 dù GitHub báo push 12/12/2026 (do các nhánh khác). CI cần submodule đệ quy và secret `ACCESS_TOKEN`, nên fork khó chạy lại CI. Tên dễ nhầm với `lumeland/lume` (trình tạo site tĩnh khác, không kiểm trong đợt này). `glas` (engine WebGL AssemblyScript) ghi là đang làm dở. |
| [`CreateJS/TweenJS`](https://github.com/CreateJS/TweenJS) | 3681 | MIT | Thư viện tween JavaScript của bộ CreateJS: `Tween.get(target).to(...).wait(...).call(...)` nối chuỗi, `Timeline`, plugin CSS; tween thuộc tính số của đối tượng và thuộc tính CSS. | Tách bước (`to`, `wait`, có thời lượng, tất định: đặt vị trí bất kỳ luôn ra cùng thuộc tính) khỏi hành động (`call`, `set`, `play`, `pause`, chạy đúng thứ tự nhưng không đúng thời điểm); `useTicks` dùng số tick thay mili giây nên phát lại theo khung được; không phụ thuộc EaselJS. | `npm install tweenjs` (tên gói `tweenjs`) hoặc dùng `lib/tweenjs.min.js`. | Ít bảo trì: nhánh mặc định `master` có commit cuối 27/3/2021; các nhánh `2.0` và `overhaul` còn đó (GitHub báo push 18/12/2023 nhưng chưa xác minh nhánh nào). Chưa có TypeScript types trong gói đã đọc (`package.json` không có `types`). Không nhầm với `@tweenjs/tween.js` (thư viện khác, chưa có hồ sơ trong kho). |
| [`franciscop/ola`](https://github.com/franciscop/ola) | 1995 | MIT | Thư viện nội suy số theo thời gian thực chỉ 113 dòng: tạo `Ola({x: 0, y: 0})`, gán giá trị mới bằng `.set(...)` hoặc `pos.x = 100`, rồi đọc `pos.x` bất cứ lúc nào để lấy giá trị đang chuyển dần. | Dùng đa thức bậc ba (Hermite) theo vị trí và vận tốc hiện tại, nên đổi đích giữa chừng thì chuyển động vẫn liên tục thay vì giật về điểm đầu như tween có easing cố định; không có vòng lặp nội bộ (đọc là tính, nên gọi từ bất kỳ vòng vẽ nào); nhận số, đối tượng hoặc mảng; CI chạy oxlint và vitest, thêm lịch cron mỗi năm. | `npm install ola` hoặc `https://cdn.jsdelivr.net/npm/ola`. | Đọc đồng hồ bằng `new Date()` ở cả `set` lẫn hàm tạo, chỉ `get(name, now)` nhận thời gian truyền vào, nên không dựng video theo khung tất định (như Remotion) mà không bọc lại đồng hồ; `get` ném lỗi `Cannot read in the past` khi đồng hồ lùi. Mặc định 300 ms cho mọi giá trị; `set(..., 0)` giữ thời lượng cũ chứ không phải tức thì. |

### 9n.3 Bài đăng nói gì và kho thấy gì

- **"Feed your agent" chưa đúng nghĩa đen.** Trong 7 repo mới, chỉ Two.js (`CLAUDE.md`) và Lume (`.github/copilot-instructions.md`) có tệp hướng dẫn cho agent; Konva, gifenc, Shifty, TweenJS, Ola chỉ là thư viện cho người đọc README. Phía 7 repo cũ, chỉ `remotion-dev/skills` (skill) và affectUI (MCP, registry shadcn, `llms.txt`) đóng gói cho agent. Muốn agent dùng đúng, phải dựa vào tài liệu và kiểu TypeScript của thư viện chứ không phải gói skill có sẵn.
- **Danh sách trộn nhiều vai chứ không phải một bộ.** Nội suy/tween: anime, Motion, Shifty, TweenJS, Ola. Dựng hình 2D: Konva, Two.js. Cảnh 3D bằng HTML: Lume. Phát lại hoạt ảnh thiết kế: lottie-web. Video bằng mã: Manim, Motion Canvas (Remotion qua skills). Xuất GIF: gifenc. UI cho việc agent làm: affectUI. Chọn theo vai, đừng nạp cả 14 vào một ngữ cảnh.
- **Tất định theo khung quyết định có dùng được cho video hay không.** TweenJS tách bước tất định (đặt vị trí bất kỳ luôn ra cùng kết quả) khỏi hành động, và có `useTicks`; Shifty cho thay hàm lập lịch; Ola đọc đồng hồ thật nên cần bọc lại. Cách kiểm: dựng hai lần cùng đầu vào, so khung hình (xem 9h).
- **Điểm bảo mật đáng nhớ khi agent sinh SVG:** Two.js tách `load()` (lọc) khỏi `interpret()` (không lọc); chỉ dùng `interpret()` cho DOM mình tạo.
- **Độ tươi:** Konva, Two.js, Shifty, Ola có commit trong 7 tuần gần nhất; Lume `main` đứng từ 10/2025 (alpha); gifenc đứng từ 9/2024; TweenJS `master` đứng từ 3/2021. Chọn gifenc/TweenJS thì chấp nhận tự bảo trì hoặc fork.
- **Thay thế cùng loại trong kho:** GSAP (19 §3h), PixiJS, p5.js, three.js, react-three-fiber (mục 22). `@tweenjs/tween.js`, Fabric.js, gif.js chưa có hồ sơ, chưa kiểm.

## 9o. Hồ sơ doorlessai/explainer-video: 132 mẫu cảnh Three.js/Canvas "kiểu kênh YouTube" cho agent dựng MP4 (ảnh README người dùng gửi, đọc mã 18/12/2026)

<a id="ch-explainer-video"></a>

### doorlessai/explainer-video

Nguồn: ảnh chụp README trang "Explainer Video" (khẩu hiệu "Recreate the visual styles of 100+ viral YouTube channels in pure code, $0 AI video cost"; badge 1,4k sao, MIT). Tra web ra repo `doorlessai/explainer-video`; số liệu dưới đây đọc lại trực tiếp ngày 18/12/2026. Các nguồn tổng hợp lệch nhau và đều cũ so với thực tế: ảnh 1,4k★; SkillsLLM 513★; explainx.ai khoảng 1,8k★ (242 fork, 38 commit) so với **3.534★, 534 fork, 48 commit** đọc lúc này (repo tạo 6/12/2026, tức số sao tăng rất nhanh trong 12 ngày; số sao lệch là do thời điểm chụp, không phải sai nguồn).

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/doorlessai/explainer-video · gallery https://doorlessai.github.io/explainer-video/ |
| Mô tả 1 dòng | Skill agent (Claude Code, Codex, Cursor, Antigravity) kèm engine Node: 132 mẫu cảnh tất định (Three.js/WebGL/Canvas), mỗi mẫu một `STYLE.md`, `style.json` và `demo/index.html`; agent chọn mẫu, viết cảnh theo hợp đồng thời gian `render(t)`, chạy kiểm bố cục, dựng MP4 1080p (16:9 và 9:16) kèm giọng đọc, phụ đề, SFX |
| Loại | video-engine kèm skill/thư viện mẫu; mục 22 (liên quan mục 19) |
| License | MIT (LICENSE đọc thật, 1.101 byte: "Copyright (c) 2026 Crazy Mei (@CrazyKaomei / github.com/kaomei)"); GitHub search API cũng ghi MIT. MIT chỉ phủ mã và văn bản của repo, **không** phủ quyền của kênh YouTube được "lấy cảm hứng" hay ảnh/dữ liệu bên thứ ba nhúng trong demo (xem rủi ro) |
| Phiên bản đã đọc | `47369c4ae24036b039a5edf14ee260b03a516355` (commit 2026-12-18, "fix(runtime): keep the bgm and narration options in ExplainerStage (#7)") |
| Kiểm chứng | 2026-12-18; code-read; clone `--depth 1 --filter=blob:none`, `git fetch --depth=500` (48 commit); đã đọc README, LICENSE, package.json, AGENTS.md, ARCHITECTURE.md, CHANGELOG.md, SKILL.md, `style.json` và `STYLE.md` của `vox-halftone`, phần đầu `INDEX.md`, `openspeaker-tts.mjs`, `tts_align.py`, `readcheck.mjs`, `render-video.mjs`, `mcp/server.mjs`, đầu `run-all-tests.mjs`, ba manifest plugin; `audio-tts-guide.md` chỉ grep các dòng nhắc OpenSpeaker; **chưa cài, chưa chạy render, chưa chạy `npm test`, chưa gọi dịch vụ TTS** |
| ★ (ngày) | 3.534 ★, 534 fork, 1 issue mở, MIT, archived: không; tạo 2026-12-06; push gần nhất 2026-12-18; kích thước 203.749 KB (GitHub search API, 18/12/2026) |
| Tác giả | Tài khoản tổ chức `doorlessai` (profile "Doorless Labs"), nhưng 44/48 commit ký `kaomei`, LICENSE ghi tên cá nhân "Crazy Mei"; hai người đóng góp khác 1 commit mỗi người. Cùng tổ chức có `doorlessai/stickman-video-director` (12.514★, MIT, tạo 3/8/2026, chưa đọc mã); tài khoản `kaomei` có `hand-drawn-video-prompts` (372★), `kid-papercraft` (300★), `kaomei` (58★, repo điều phối hai skill), `kaomei.github.io` (chuyển hướng sang doorlessai.github.io). Kênh: X `@AveryRunsAI` (link hướng dẫn trong README, chưa đọc) |
| Cấu trúc thật | 790 tệp. `styles/` có 132 thư mục mẫu (+ `INDEX.md`), ~12 MB; `core/` (runtime `stage.js` 615 dòng, `motion.js`, `primitives.js`, `three-helpers.js`, `render/` gồm `render-video.mjs`, `readcheck.mjs`, `audio/` gồm `tts_align.py`, `synth_audio.py`, `mix_master.py`, `openspeaker-tts.mjs`, `mcp/server.mjs`, `tests/run-all-tests.mjs` 482 dòng); `skills/explainer-video/` (SKILL.md + 5 tệp tham chiếu); `docs/` (gallery, bản sao demo, trailer MP4 15,5 MB, README 8 ngôn ngữ). **Không có thư mục `.github/` nên không có CI**; bộ test chạy tay bằng `npm test` |
| Cơ chế đáng học | - **Hợp đồng tất định theo thời gian:** mọi cảnh là hàm thuần của `t` giây qua `ExplainerStage` (`window.seekTo(t)`), cấm `Math.random()`/`Date.now()` (AGENTS.md "Golden Guardrails"); trình dựng chụp khung bằng Chrome headless (`playwright-core`) rồi đẩy sang FFmpeg, nên khung hình không phụ thuộc tải máy. Grep `Math.random` và `Date.now` trong `vox-halftone/demo/index.html`: 0 kết quả; toàn bộ 132 mẫu: 0 tệp chứa `Math.random` (đếm trên các `demo/index.html`).<br>- **Cổng QA bố cục bằng máy** (`readcheck.mjs`): lấy mẫu khung, kiểm hộp chữ nằm trong khung hình, hai khối chữ chồng nhau (ngưỡng diện tích giao 0,32, bỏ qua chữ mờ dưới alpha 0,45/0,55) và phương sai chuyển động giữa các khung (bắt khung đen hoặc "slideshow" đứng), ở **cả hai khổ 16:9 và 9:16**. Mẫu cho "bằng chứng dựng được" thay vì lời khai của agent.<br>- **Mỗi mẫu là một gói có hồ sơ:** `style.json` (bảng màu, `bgm`, thời lượng, `tech`, kênh tham chiếu), `STYLE.md` (bảng shot theo giây, màu, chữ) và demo chạy được; `STYLE.md` của `vox-halftone` ghi nguồn dữ liệu và ảnh nhúng kèm giấy phép (Mapzen Terrain Tiles, ảnh Wikimedia CC BY 2.0 của Rob Holland, NASA Black Marble) và dặn giữ credit khi xuất.<br>- **Âm thanh:** `edge-tts` làm TTS chính (không khoá, có mốc từ cho phụ đề), SFX và nhạc nền tổng hợp bằng NumPy/SciPy, `mix_master.py` ép ducking và chuẩn -14 LUFS bằng FFmpeg; có đường lùi ngoại tuyến.<br>- **Đóng gói chéo agent:** một `SKILL.md` kèm ba manifest plugin và một MCP server không phụ thuộc (stdio JSON-RPC) mở "Explainer Studio". |
| Vì sao đáng tham khảo | - Lấp khoảng trống mà Remotion/HyperFrames/Motion Canvas không có: không phải engine trống mà là **thư viện 132 mẫu cảnh có ngôn ngữ thị giác và bảng shot**, để agent bắt đầu từ mẫu thay vì trang trắng.<br>- Mẫu thiết kế cổng QA bố cục bằng máy cho video sinh bằng mã, dùng lại được ý tưởng cho báo cáo/slide/thẻ mạng xã hội sinh tự động (đối chiếu mục 06 §ui-verify).<br>- Hợp đồng `render(t)` là đúng nền cho video tái lập được: cùng mã, cùng khung, cùng băm. |
| Hạn chế / rủi ro | - **Bản quyền/nhãn hiệu khi mô phỏng phong cách kênh cụ thể:** `style.json` có trường `benchmarkChannel` (tên, @handle, số người đăng ký, video tham chiếu), README ghi "Inspired by @kurzgesagt (25,9M)", `@Vox`, `@3blue1brown`... và SKILL.md nhắc tên kênh trong mô tả để kích hoạt. Tìm trong README, CONTRIBUTING và SKILL.md các từ "trademark", "not affiliated", "disclaimer": **không có lời tuyên bố không liên kết**. License MIT không cấp quyền nào từ các kênh đó. Chính sách YouTube coi việc bắt chước ảnh đại diện, banner hay bảng màu của kênh khác với ý định rõ là mạo danh, và lời "không có ý xâm phạm" hay ghi nguồn không tự làm thành fair use ([Impersonation policy](https://support.google.com/youtube/answer/2801947), [Fair use on YouTube](https://support.google.com/youtube/answer/9783148), đọc 18/12/2026). Nhận định thông thường là phong cách chung không được bảo hộ bản quyền, còn nhân vật, logo, tên kênh và khung hình cụ thể thì có (kiến thức nền, **chưa xác minh bằng án lệ**, không phải tư vấn pháp lý). Dùng thương mại hoặc đăng lên kênh thật: không dùng tên, logo, nhân vật của kênh; tự xem lại từng mẫu.<br>- **Tài sản nhúng của bên thứ ba:** demo là một tệp HTML tự chứa (`vox-halftone/demo/index.html` 1,6 MB, JPEG nhúng base64; mẫu lớn nhất 3,4 MB). Mẫu đã đọc có ghi credit, 131 mẫu còn lại **chưa kiểm** giấy phép từng ảnh/bản đồ.<br>- **"$0" chỉ là chi phí gọi API video:** vẫn tốn token agent, FFmpeg và Chrome. `edge-tts` gọi dịch vụ đọc của Microsoft Edge qua gói không chính thức (không khoá nhưng cần mạng, không có SLA, điều khoản dịch vụ chưa đọc); cần Node, Python (NumPy/SciPy), FFmpeg, Chromium cài riêng, không nằm trong `package.json`.<br>- **Quảng cáo/giới thiệu nằm trong chỉ dẫn cho agent:** SKILL.md và `audio-tts-guide.md` gọi OpenSpeaker là "Exclusive TTS Partner" kèm liên kết giới thiệu `?r=403259`, README có mục tài trợ, và `openspeaker-tts.mjs` mặc định đề xuất nhà cung cấp trả phí; agent đọc skill sẽ gợi ý dịch vụ này cho người dùng. Tài trợ có ghi trong README nhưng khóa cho agent là chỉ dẫn thương mại: cần biết khi tích hợp. Khoá `OPENSPEAKER_API_KEY` chỉ nạp qua biến môi trường (đúng khuyến nghị).<br>- **Số liệu và tài liệu mâu thuẫn:** CHANGELOG chỉ có mục `[1.0.0]` (4/12/2026, 32 mẫu) trong khi `package.json` là 4.0.0 và có 132 mẫu; commit thứ hai ghi "v2.0.0 30k-star edition" (lời quảng bá, không phải số đo); `.claude-plugin/plugin.json` trỏ homepage `kaomei.github.io` và repository `kaomei/explainer-video` còn `package.json` trỏ `doorlessai` (repo đã chuyển nhưng manifest chưa đồng bộ). Khẳng định "kiểm cả 132 mẫu hai khổ" nằm trong test nhưng **chưa chạy**.<br>- **Tuổi đời 12 ngày, không CI, tăng sao nhanh bất thường:** đánh giá chất lượng video thật cần tự dựng thử; chưa có bài đánh giá độc lập (chỉ trang danh mục SkillsDirectory chấm A/100 theo quét tự động ngày 14/12/2026 và bài giới thiệu explainx.ai). |
| So với | `heygen-com/hyperframes` (110.011★, Apache-2.0, HTML → Chrome + FFmpeg, engine và skill chung chung); `remotion-dev/remotion` (80.215★, Remotion License nguồn mở có điều kiện, React); `motion-canvas/motion-canvas` (21.333★, MIT, push cuối 2/7/2026, TypeScript, hợp video giải thích kỹ thuật); `ManimCommunity/manim` (44.429★, MIT, Python, toán học kiểu 3Blue1Brown). Sao đọc 18/12/2026 qua search API (hồ sơ cũ trong kho giữ ngày kiểm cũ). `redotvideo/revideo` không tra được ở search API (lỗi 422, chưa xác minh). Khác biệt: bốn repo kia là engine, repo này là **thư viện mẫu cảnh + quy trình agent + cổng QA** chồng lên engine riêng, hẹp hơn nhưng sẵn dùng hơn |
| Tích hợp | Chỉ để học thiết kế (đọc `STYLE.md`, `readcheck.mjs`, `stage.js`) thì không cần cài. Nếu thử: cài trong container/VM riêng, `npm install` (kéo `three`, `playwright-core`), chạy `readcheck` rồi `build-film` cho một mẫu, **không** nạp `OPENSPEAKER_API_KEY` khi chưa cần; mẫu dùng ngoài kho phải bỏ tên/nhận diện kênh gốc và rà credit ảnh. Giữ MIT và thông báo bản quyền khi sao chép mã |
| Nguồn | [README.md](https://github.com/doorlessai/explainer-video/blob/47369c4ae24036b039a5edf14ee260b03a516355/README.md) · [LICENSE](https://github.com/doorlessai/explainer-video/blob/47369c4ae24036b039a5edf14ee260b03a516355/LICENSE) · [package.json](https://github.com/doorlessai/explainer-video/blob/47369c4ae24036b039a5edf14ee260b03a516355/package.json) · [AGENTS.md](https://github.com/doorlessai/explainer-video/blob/47369c4ae24036b039a5edf14ee260b03a516355/AGENTS.md) · [ARCHITECTURE.md](https://github.com/doorlessai/explainer-video/blob/47369c4ae24036b039a5edf14ee260b03a516355/docs/ARCHITECTURE.md) · [CHANGELOG.md](https://github.com/doorlessai/explainer-video/blob/47369c4ae24036b039a5edf14ee260b03a516355/docs/CHANGELOG.md) · [SKILL.md](https://github.com/doorlessai/explainer-video/blob/47369c4ae24036b039a5edf14ee260b03a516355/skills/explainer-video/SKILL.md) · [audio-tts-guide.md](https://github.com/doorlessai/explainer-video/blob/47369c4ae24036b039a5edf14ee260b03a516355/skills/explainer-video/references/audio-tts-guide.md) · [STYLE.md](https://github.com/doorlessai/explainer-video/blob/47369c4ae24036b039a5edf14ee260b03a516355/styles/vox-halftone/STYLE.md) · [style.json](https://github.com/doorlessai/explainer-video/blob/47369c4ae24036b039a5edf14ee260b03a516355/styles/vox-halftone/style.json) · [INDEX.md](https://github.com/doorlessai/explainer-video/blob/47369c4ae24036b039a5edf14ee260b03a516355/styles/INDEX.md) · [openspeaker-tts.mjs](https://github.com/doorlessai/explainer-video/blob/47369c4ae24036b039a5edf14ee260b03a516355/core/audio/openspeaker-tts.mjs) · [skillsdirectory.com](https://www.skillsdirectory.com/skills/doorlessai-explainer-video) (blog/danh mục) · [explainx.ai](https://explainx.ai/blog/explainer-video-skill-132-styles-three-js-agent-renders-1080p-mp4-github-trending-december-2026) (blog) · [skillsllm.com](https://skillsllm.com/skill/doorlessai-explainer-video) (danh mục; chưa mở trực tiếp các trang này, chỉ thấy tóm tắt kết quả tìm) |

## 9p. Kiểm bài đăng "21 repo cho quy trình vibe, code, 3D, render, export" (ảnh người dùng gửi, đọc mã 22/12/2026)

> Ba ảnh chụp một bài đăng tiếng Việt chia 21 repo thành năm nhóm: "chạy Astra và skill nền" (Codex CLI, Codex Plugins, OpenAI Skills, Taste Skill, Open Design), dựng video bằng code (HyperFrames, Remotion, REA Video, OpenMontage, Manim), 3D và hình ảnh (ComfyUI, Three.js, Blender MCP, Blender Skills, Sculta, Spark, C++ 3D Styles) và chuyển động (Motion, GSAP, Motion Design Skill, Motion Skills), kết bằng "quy trình gói gọn là vibe, code, 3D, render, export". Bài không nói "Astra" là gì; trong kho chỉ có một tham chiếu `gpt-6.2-astra` ở bảng bậc model của Codex CLI trong `.xtemplates/framework/templates/harness/README.md`, nên **chưa xác minh** Astra là model đó. Mô tả từng repo trong bài là lời của người đăng. Số sao lấy bằng GitHub search API ngày 21/12/2026.

### 9p.1 Hai mươi mốt mục và chỗ có trong kho

| # | Repo | ★ (21/12/2026) | License (theo API) | Trong kho |
|---|---|---:|---|---|
| 1 | `openai/codex` | 139.480 | Apache-2.0 | mục 01, hồ sơ `openai-codex-cli` (đọc 2026-11-04, code-read, 132.944★) |
| 2 | `openai/plugins` | 12.560 | (GitHub không ghi) | **mới, hồ sơ bên dưới** ([#astra-plugins](#astra-plugins)) |
| 3 | `openai/skills` | 30.630 | (GitHub không ghi) | **mới, hồ sơ bên dưới** ([#astra-skills](#astra-skills)) |
| 4 | `Leonxlnx/taste-skill` | 131.919 | MIT | mục 06, hồ sơ `taste-skill` (đọc 2026-11-23, docs-read, 120.501★) |
| 5 | `nexu-io/open-design` | 112.985 | Apache-2.0 | mục 06, hồ sơ `opendesign` (đọc 2026-11-26, docs-read, 109.533★) |
| 6 | `heygen-com/hyperframes` | 111.377 | Apache-2.0 | mục 22, hồ sơ `hyperframes` (đọc 2026-11-08, docs-read, 80.643★) |
| 7 | `remotion-dev/remotion` | 80.684 | NOASSERTION | mục 22, hồ sơ `remotion` (đọc 2026-11-08, docs-read, 71.540★) |
| 8 | `JuneYaooo/rea-video` | 20.794 | Apache-2.0 | mục 08, hồ sơ `rea-video` (đọc 2026-11-18, docs-read, 10.336★) |
| 9 | `OpenMontageInc/OpenMontage` | 90.146 | AGPL-3.0 | mục 19, hồ sơ `openmontage` (đọc 2026-11-23, docs-read, 82.544★) |
| 10 | `3b1b/manim` | 97.988 | MIT | mục 22, hồ sơ `manimgl` (đọc 2026-11-23, docs-read, 96.854★) |
| 11 | `Comfy-Org/ComfyUI` | 152.292 | GPL-3.0 | mục 14, hồ sơ `comfyui` (đọc 2026-11-08, docs-read, 145.616★) |
| 12 | `mrdoob/three.js` | 121.886 | MIT | mục 22, hồ sơ `three-js` (đọc 2026-11-08, docs-read, 117.839★) |
| 13 | `ahujasid/mcp-for-blender` | 40.439 | GPL-3.0 | mục 14, hồ sơ `blender-mcp` (đọc 2026-11-08, docs-read, 33.578★) |
| 14 | `arjun988/blender-skills` | 8.894 | MIT | **mới, hồ sơ bên dưới** ([#astra-blender-skills](#astra-blender-skills)) |
| 15 | `wrong-nebula/sculta` | 34.857 | GPL-3.0 | **mới, hồ sơ bên dưới** ([#astra-sculta](#astra-sculta)) |
| 16 | `sparkjsdev/spark` | 4.152 | MIT | **mới, hồ sơ bên dưới** ([#astra-spark](#astra-spark)) |
| 17 | `petergpt/cpp-3d-styles` | 2.548 | MIT | **mới, hồ sơ bên dưới** ([#astra-cpp-3d-styles](#astra-cpp-3d-styles)) |
| 18 | `motiondivision/motion` | 37.080 | MIT | mục 22, hồ sơ `motion-ex-framer-motion` (đọc 2026-11-23, docs-read, 35.485★) |
| 19 | `greensock/GSAP` | 32.677 | (GitHub không ghi) | mục 22, hồ sơ `gsap` (đọc 2026-11-08, docs-read, 30.295★) |
| 20 | `LottieFiles/motion-design-skill` | 4.853 | MIT | mục 22, hồ sơ `lottiefiles-motion-design-skill` (đọc 2026-11-16, docs-read, 3.212★) |
| 21 | `iart-ai/motion-skills` | 3.473 | MIT | **mới, hồ sơ bên dưới** ([#astra-motion-skills](#astra-motion-skills)) |

14 mục đã có hồ sơ (đa số mức docs-read, đọc 8/11 đến 26/11/2026): cột trên chỉ cập nhật số sao, **không** đọc lại mã của 14 hồ sơ này. Sao tăng nhiều nhất: `Leonxlnx/taste-skill` 120.501 lên 131.919, `heygen-com/hyperframes` 80.643 lên 111.377 và `JuneYaooo/rea-video` 10.336 lên 20.794 (gần gấp đôi trong 5 tuần). Bảy mục còn lại chưa có hồ sơ, được đọc mã dưới đây.

### 9p.2 Bảy hồ sơ mới

Mỗi mục: `git clone --depth 1 --filter=blob:none`, rồi `git fetch --depth` để đếm commit. Mức kiểm: code-read một phần (đọc README, license, manifest và cây thư mục, vài tệp chính; **chưa cài, chưa chạy mã, chưa chạy test hay benchmark**, chưa đọc từng skill hay plugin). Nguồn ngoài: một lần WebSearch 22/12/2026 cho Sculta; các repo khác chưa tìm bài ngoài.

<a id="astra-plugins"></a>

#### openai/plugins

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/openai/plugins |
| Mô tả | "Bộ sưu tập chọn lọc các plugin Codex làm ví dụ": mỗi plugin ở `plugins/<tên>/` với `.codex-plugin/plugin.json` bắt buộc, có thể kèm `skills/`, `.app.json`, `.mcp.json`, `agents/`, `commands/`, `hooks.json`; hai marketplace mặc định ở `.agents/plugins/marketplace.json` và `api_marketplace.json` (cho người đăng nhập bằng khoá API) |
| License | **Không có LICENSE ở gốc** (GitHub không ghi license). Có 28 tệp có tên chứa "license", nằm trong từng plugin (ví dụ `boltz-api-cli`, `defense-factory`, `expo`, `figma` (LICENSE.txt), `mixpanel-headless`, `supabase`, `superpowers`, `temporal`); phần lớn trong 65 plugin không thấy tệp license riêng. Mỗi `plugin.json` tự ghi tác giả, `privacyPolicyURL`, `termsOfServiceURL` của nhà cung cấp (ví dụ plugin `remotion` do Remotion cung cấp, trỏ tới điều khoản của remotion.dev) |
| Phiên bản đã đọc | `9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4` (commit 2026-12-17) |
| ★ · hoạt động | 12.560 ★ (21/12/2026); tạo 2026-03-04; push 2026-12-18; 318 commit; người đóng góp nhiều nhất `cching-openai` 42, Ashwin Mathews 30, Aismit 19, Vaibhav Srivastav 18; `CODEOWNERS` ghi nhánh chính có ruleset yêu cầu `plugins-maintainers` review mọi PR |
| Cấu trúc thật | 5.853 tệp, 65 plugin. Lớn nhất: `zoom` (795 tệp), `public-equity-investing` (563), `nvidia` (511), `cloudflare` (366), `remotion` (260), `vercel` (259), `daybreak-red-team` (202), `data-analytics` (201), `codex-security` (194), `defense-factory` (184). Liên quan bài đăng: `remotion`, `hyperframes`, `figma`, `canva`, `creative-production`, `chatcut`, `higgsfield`, `game-studio`, `product-design`, `magicpath`, `build-web-data-visualization` |
| Đáng học | - **Hợp đồng plugin rõ ràng:** manifest bắt buộc kèm giao diện (tên hiển thị, màu, biểu tượng, câu nhắc mặc định, khả năng Read/Write, chính sách riêng tư và điều khoản).<br>- **Nhiều bên cùng đóng góp có chủ sở hữu thư mục** (`CODEOWNERS` theo `/plugins/<tên>/`, review bắt buộc).<br>- Kết hợp skill, kết nối ứng dụng, MCP và hook trong một gói. |
| Hạn chế / rủi ro | - **Không có giấy phép chung:** mã trong từng plugin thuộc điều khoản của nhà cung cấp hoặc không có license; đọc từng plugin trước khi chép.<br>- **Do nhà cung cấp thứ ba viết:** plugin kết nối dịch vụ ngoài (Zoom, Cloudflare, Stripe, Slack…), có thể gọi mạng, đòi quyền và khoá; đặc biệt các plugin chủ đề bảo mật tấn công (`daybreak-red-team`, `defense-factory`) cần đọc kỹ trước khi nạp; tôi chưa đọc nội dung các plugin này.<br>- "Examples" trong README nhưng là thành phần chạy trong agent: coi như mã cần rà soát chuỗi cung ứng.<br>- Chưa đọc từng skill, chưa kiểm số plugin README liệt kê (README chỉ nêu một số plugin nổi bật, cây có 65). |
| So với | `openai/skills` (repo cũ đã bị tuyên bố ngừng, bên dưới) · [`openai/codex`](../01-ai-coding-agents/README.md) (CLI, hồ sơ `openai-codex-cli`) · skill và plugin của Claude ở mục 20 |
| Nguồn | [README.md](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/README.md) · [CODEOWNERS](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/.github/CODEOWNERS) · [plugin.json](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/remotion/.codex-plugin/plugin.json) |

<a id="astra-skills"></a>

#### openai/skills

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/openai/skills |
| Mô tả | Danh mục skill cho Codex theo chuẩn Agent Skills, cài bằng `$skill-installer`. **README mở đầu bằng cảnh báo repo đã ngừng ("deprecated"), chuyển sang `openai/plugins`** (kèm hướng dẫn tạo plugin chỉ có skill) |
| License | Không có LICENSE ở gốc; README: "license của từng skill nằm trong `LICENSE.txt` của thư mục skill" (44 tệp có tên chứa "license" trong cây) |
| Phiên bản đã đọc | `49f948faa9258a0c61caceaf225e179651397431` (commit 2026-06-23) |
| ★ · hoạt động | 30.630 ★ (21/12/2026); tạo 2025-11-25; API ghi push gần nhất 2026-10-28 nhưng commit cuối trên nhánh mặc định là 23/6/2026; 114 commit; Gav Verma 17, Dominik Kundel 17, Vaibhav Srivastav 15 |
| Cấu trúc thật | 783 tệp: `skills/.curated` 39 skill (tám skill Figma, bốn skill Notion, `playwright`, `playwright-interactive`, `screenshot`, `pdf`, `speech`, `transcribe`, `netlify-deploy`, `vercel-deploy`, `render-deploy`, `cloudflare-deploy`, `security-*`, `gh-fix-ci`, `yeet`, `hatch-pet`…) và `skills/.system` 5 skill (`imagegen`, `openai-docs`, `plugin-creator`, `skill-creator`, `skill-installer`). README nhắc thư mục `.experimental` **không có trong cây** |
| Hạn chế / rủi ro | Đã ngừng, không còn cập nhật từ 6/2026; nên dùng bản trong `openai/plugins`; số sao 30k vì lý do lịch sử. Cài skill chạy mã trong máy: đọc từng skill. |
| Nguồn | [README.md](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/README.md) |

<a id="astra-blender-skills"></a>

#### arjun988/blender-skills

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/arjun988/blender-skills |
| Mô tả | Bộ **95 skill** cho nghệ sĩ Blender dùng với Cursor, Claude Code, Kiro, Codex (mô hình, UV, vật liệu, tối ưu, xuất, phong cách, gói "kinh dị", thế giới, tâm trạng…), skill `blender-director` điều phối các skill con; thực thi qua **Blender MCP** |
| License | MIT (LICENSE đầu tệp "MIT License"; GitHub cũng ghi MIT) |
| Phiên bản đã đọc | `7b6c2b12b00c9774d4e504f785db32ce9761f250` (commit 2026-12-10) |
| ★ · hoạt động | 8.894 ★ (21/12/2026); tạo 2026-07-05; push 2026-12-10; **18 commit**, 17 của một người (Arjun Shukla); version 1.3.0 |
| Cấu trúc thật | 581 tệp: `.claude/skills` (270 tệp) và `.cursor/skills` (270 tệp) **trùng nhau** (190 tệp `SKILL.md` = 2 × 95), `site/` (trang tài liệu Vercel), `docs/`, `.mcp.json`, `.claude-plugin/` (marketplace "đang chờ Anthropic duyệt" theo README) |
| Đáng học | Skill điều phối theo ý định ("director" định tuyến rồi gọi UV, vật liệu, tối ưu, xuất); quy tắc "nếu có ảnh tham chiếu, phân tích trước khi gọi MCP" trong `CLAUDE.md`. |
| Hạn chế / rủi ro | - `.mcp.json` chạy `cmd /c uvx --python 3.11 blender-mcp`: **gói PyPI không ghim phiên bản** chạy mã từ xa mỗi lần, và cấu hình chỉ đúng với Windows (`cmd`).<br>- Blender MCP là dự án khác (hồ sơ `blender-mcp`, mục 14); skill chỉ là chỉ dẫn, năng lực thật nằm ở MCP.<br>- 8,9k sao với 18 commit trong 5 tháng; nội dung 95 skill chưa đọc từng cái. |
| Nguồn | [README.md](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/README.md) · [.mcp.json](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/.mcp.json) · [CLAUDE.md](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/CLAUDE.md) |

<a id="astra-motion-skills"></a>

#### iart-ai/motion-skills

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/iart-ai/motion-skills |
| Mô tả | Gói skill làm motion graphics cho agent (explainer, biểu đồ động, video launch cho repo, b-roll cho video nói chuyện, Remotion, canvas JS): "10 skill lõi trong repo, 56+ skill ở 19 gói"; cài bằng `npx skills add iart-ai/motion-skills`; có "local studio" `npx iart-motion` (xem trước, phiên bản, đánh dấu phản hồi bằng cú nhấp) |
| License | MIT (LICENSE) |
| Phiên bản đã đọc | `eaa73411fc299ef205c89ada88f0d74f018378d1` (commit 2026-12-08) |
| ★ · hoạt động | 3.473 ★ (21/12/2026); tạo 2026-06-22; push 2026-12-09; 21 commit (Yunfei Fu 12, zcd 7) |
| Cấu trúc thật | 124 tệp; `skills/` 10 skill (animated-infographic, animation-principles, chart-animation, explainer-video, javascript-animation, lower-thirds, motion-art-direction, remotion-video, repo-launch-video, talking-head-b-roll), `packages/iart-local`, `tools/`, `skills.sync.json` |
| Đáng học | **Các skill được đồng bộ hằng ngày từ repo "gói" khác** (`skills.sync.json` + `sync-skills.yml`): nguồn sự thật nằm ở repo gói, bản trong `skills/` chỉ là bản sao (ghi trong `$comment`). Hợp đồng nhẹ cho một "kho tổng hợp" skill. |
| Hạn chế / rủi ro | - **Phễu thương mại:** README gắn liên kết `utm_*` tới dịch vụ trả phí iArt (app.iart.ai) cho từng phim mẫu; skill là cửa vào.<br>- Đồng bộ hằng ngày từ nhiều repo khác vào cây này là rủi ro chuỗi cung ứng (một repo gói bị chiếm sẽ chảy vào đây); chưa đọc workflow.<br>- `npx iart-motion` chạy máy chủ cục bộ từ gói npm: chưa đọc `packages/iart-local`. |
| Nguồn | [README.md](https://github.com/iart-ai/motion-skills/blob/eaa73411fc299ef205c89ada88f0d74f018378d1/README.md) · [AGENTS.md](https://github.com/iart-ai/motion-skills/blob/eaa73411fc299ef205c89ada88f0d74f018378d1/AGENTS.md) · [skills.sync.json](https://github.com/iart-ai/motion-skills/blob/eaa73411fc299ef205c89ada88f0d74f018378d1/skills.sync.json) |

<a id="astra-cpp-3d-styles"></a>

#### petergpt/cpp-3d-styles

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/petergpt/cpp-3d-styles |
| Mô tả | "Agent giỏi làm phim 3D bằng C++": **630 phong cách**, mỗi phong cách có phim 6 giây, công thức ngắn cho "look" và mã C++ tạo ra nó; kèm skill `code-to-video-cpp` (thư viện sqlite, lệnh `code 503`, `extract 503 ./study` để lấy bản sửa được), trình xem, và các phim dài: **Sora in C++** (dựng lại chín cảnh từ buổi ra mắt Sora), **Night Shift** (13 phim, 23 phút 44 giây), **Twelve Steps from the Sea** (20 cảnh), **Parkour** (dựng lại chuỗi 5 cảnh trong keynote WWDC24) |
| License | MIT (LICENSE: "Copyright (c) 2026 petergpt and contributors"; README ghi trước đó có bản cấp MIT-0 vẫn còn hiệu lực cho tài liệu đã phát hành). **Loại trừ rõ:** `films/README.md` và `films/parkour/README.md` ghi cảnh quay và logo gốc của OpenAI, cảnh quay và âm thanh keynote của Apple không thuộc MIT, kể cả khi lồng vào bản so sánh; nói đây là nghiên cứu độc lập, không liên kết với Apple; giấy phép không cấp quyền với tài liệu và nhãn hiệu bên thứ ba |
| Phiên bản đã đọc | `21d98c164488e72c8a36d21b4824247d39ea9118` (commit 2026-12-20) |
| ★ · hoạt động | 2.548 ★ (21/12/2026); tạo 2026-12-11; push 2026-12-20; 13 commit, một tài khoản; `.git` khoảng 49 MB |
| Cấu trúc thật | 6.876 tệp: `skills/code-to-video-cpp` (3.870 tệp), `films/night-shift` (2.342), `films/sora-in-cpp` (291), `films/twelve-steps-from-the-sea` (228), `films/parkour` (95); tệp lớn nhất `docs/viewer.webp` (8 MB) và `library/index.sqlite` (2,2 MB); phim hoàn chỉnh phát hành ở Releases |
| Đáng học | Cảnh là mã (đổi thời điểm một chuyển động mà giữ nguyên phần còn lại); mỗi phong cách có công thức + mã + phim; thư viện có chỉ mục tra cứu cho agent. Cùng họ với hợp đồng `render(t)` ở §9o (explainer-video) nhưng bằng C++ thay vì Three.js. |
| Hạn chế / rủi ro | - **Dựng lại tác phẩm có bản quyền của người khác** (cảnh Sora, WWDC24) để học: tác giả đã loại trừ phần gốc và ghi không liên kết; dùng thương mại hay đăng công khai cần tự đánh giá.<br>- Cần Xcode Command Line Tools, Python 3, FFmpeg; Parkour thử trên Mac Apple Silicon; chưa chạy.<br>- 6,9k tệp, nặng; tên "ChatGPT Sites" là nơi lưu trang xem, nằm ngoài repo.<br>- 630 phong cách chưa đọc từng cái. |
| Nguồn | [README.md](https://github.com/petergpt/cpp-3d-styles/blob/21d98c164488e72c8a36d21b4824247d39ea9118/README.md) · [LICENSE](https://github.com/petergpt/cpp-3d-styles/blob/21d98c164488e72c8a36d21b4824247d39ea9118/LICENSE) · [README.md](https://github.com/petergpt/cpp-3d-styles/blob/21d98c164488e72c8a36d21b4824247d39ea9118/films/README.md) · [README.md](https://github.com/petergpt/cpp-3d-styles/blob/21d98c164488e72c8a36d21b4824247d39ea9118/films/parkour/README.md) |

<a id="astra-sculta"></a>

#### wrong-nebula/sculta

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/wrong-nebula/sculta |
| Mô tả | Công cụ dựng mô hình 3D đa diện **bằng Rust thuần, không giao diện**, thiết kế cho agent: CLI, WASM (~0,8 MB) và MCP server (4 công cụ); ngôn ngữ ống `Sculta-Pipe` (nối các phép box, bevel, shell, cut bằng ký tự ống), bộ chọn cạnh/mặt theo ngữ nghĩa thay cho chỉ số đỉnh, boolean CSG chặt chẽ, ảnh chụp giao dịch, bộ kết xuất không GPU, xuất GLB/STEP/3MF; định vị là thay thế Blender headless với `bpy` |
| License | GPL-3.0-or-later (LICENSE là văn bản GPL v3; `package.json` ghi `GPL-3.0-or-later`) |
| Phiên bản đã đọc | `729f70ed2d481e4f271a4d2ef160ddcc878a7669` (commit 2026-12-21) |
| ★ · hoạt động | **34.857 ★ sau 19 ngày** (tạo 2026-12-02; GitHub search API 21/12/2026); 668 commit từ 3/12 đến 21/12, bốn tên tác giả: `wrong-nebula` 236, `Nebula` 195, Tadeu Tupinambá 67, ShuaixinHuang 29; commit đầu "Initial open-source release: Forma v0.4 …" (dự án đổi tên từ **Forma** sang Sculta; repo cũ `wrong-nebula/forma` còn xuất hiện trong kết quả tìm) |
| Cấu trúc thật | 473 tệp: 8 crate (`sculta-cad`, `-cli`, `-core`, `-lang`, `-mcp`, `-print`, `-server`, `-wasm`), `bin/sculta.mjs` và `sculta-mcp.mjs` (launcher Node), `wasm/sculta.wasm` (1,9 MB, **tệp nhị phân đã dựng nằm trong cây**), `bench/`, `docs/`, `notebooks/`, 4 workflow (`ci`, `npm-publish`, `release-macos-windows`, `server-release`), `Dockerfile` |
| Tuyên bố của README (tự công bố, chưa tái lập) | Nhanh hơn Blender 5.3 headless 77 đến 89 lần (15,3 ms so với 1.306,8 ms), ít token hoàn thành hơn 3,49 lần, tỉ lệ qua 95,5 đến 100% so với 79,1% của `bpy` (12 mô hình, 9 phòng thí nghiệm), nhị phân ~1,7 MB so với 953 MB, bộ nhớ 6 đến 14 MB. Một bài tìm kiếm (WebSearch 22/12/2026, chỉ đọc kết quả tóm tắt) nêu "67 lượt ghép đôi" và cho biết số sao trên các trang liệt kê lệch nhau (12,5k đến 15,8k theo thời điểm chụp) |
| Hạn chế / rủi ro | - **Tăng sao rất nhanh (khoảng 1,8k mỗi ngày), mới 19 ngày:** tôi không có dữ liệu sao theo ngày nên không kết luận nguyên nhân; đối chiếu với đặc điểm 668 commit trong 19 ngày cho thấy dự án vận hành rất dày, có thể do agent.<br>- **Benchmark tự công bố**, so với Blender qua `bpy` do chính tác giả viết bài kiểm; chưa chạy.<br>- Chỉ nhận mô hình đa diện (polyhedral), không phải bộ thay thế đầy đủ Blender (sculpt, hoạt hình, vật liệu…); README nói thay thế "workflow mô hình mesh, boolean và xem trước".<br>- Có tệp wasm và launcher Node dựng sẵn trong cây; `blend-bridge.mjs` cầu sang Blender chưa đọc; cài từ npm (`npm-publish.yml`) hay tải bản phát hành là chuỗi cung ứng cần ghim phiên bản.<br>- Chưa đọc mã lõi Rust và mã MCP. |
| So với | [`ahujasid/mcp-for-blender`](../14-voice-multimodal/README.md) (hồ sơ `blender-mcp`, 40.439★ GPL-3.0; điều khiển Blender thật) · các công cụ CAD cho agent ở mục 27 · `arjun988/blender-skills` (skill chạy trên Blender MCP). Khác biệt: Sculta tự thay engine, không cần Blender |
| Nguồn | [README.md](https://github.com/wrong-nebula/sculta/blob/729f70ed2d481e4f271a4d2ef160ddcc878a7669/README.md) · [LICENSE](https://github.com/wrong-nebula/sculta/blob/729f70ed2d481e4f271a4d2ef160ddcc878a7669/LICENSE) · [package.json](https://github.com/wrong-nebula/sculta/blob/729f70ed2d481e4f271a4d2ef160ddcc878a7669/package.json) · [WebSearch 22/12/2026: tympanus.net/codrops, alternativeto, lobehub, ai-tldr (tóm tắt, chưa mở trang gốc)](https://raw.githubusercontent.com/wrong-nebula/sculta/main/README.md) |

<a id="astra-spark"></a>

#### sparkjsdev/spark

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/sparkjsdev/spark · https://sparkjs.dev |
| Mô tả | Bộ kết xuất **3D Gaussian Splatting** cho THREE.js: trộn splat và mesh trong cùng khung hình, sắp xếp đúng khi nhiều đối tượng splat, nhiều góc nhìn cùng lúc, chỉnh sửa splat động (màu, dịch chuyển, xương), đồ thị shader trên GPU; hỗ trợ PLY (cả nén), SPZ, SPLAT, KSPLAT, SOG; nhắm 98%+ thiết bị WebGL2; "do World Labs xây dựng" |
| License | MIT (LICENSE đầu "The MIT License"; `package.json` MIT) |
| Phiên bản đã đọc | `99c8cfa7de41e0defa189397acca2e46071a9ddb` (commit 2026-12-18), `@sparkjsdev/spark` 2.4.0 |
| ★ · hoạt động | 4.152 ★ (21/12/2026); tạo 2025-05-23; push 2026-12-18; 691 commit: `sparkjsdev[bot]` 166, Diego Marcos Segura 165, Andreas Sundquist 128 |
| Cấu trúc thật | `src/` (TypeScript), `rust/` (WASM), `dist/` (bản dựng **được commit**), `examples/`, `docs/` (mkdocs), `test/`, `biome.json`, `lefthook.yml`, `CHANGELOG.md` |
| Hạn chế / rủi ro | Là thư viện kết xuất, không tạo splat từ ảnh (bài đăng mô tả "biến ảnh thật thành không gian 3D": phần tái dựng nằm ở công cụ khác, ví dụ sản phẩm của World Labs, chưa đọc); `dist/` trong cây là tệp dựng sẵn; chưa đọc mã `src/` hay `rust/`; hiệu năng và tương thích thiết bị là tuyên bố. |
| Nguồn | [README.md](https://github.com/sparkjsdev/spark/blob/99c8cfa7de41e0defa189397acca2e46071a9ddb/README.md) · [LICENSE](https://github.com/sparkjsdev/spark/blob/99c8cfa7de41e0defa189397acca2e46071a9ddb/LICENSE) · [package.json](https://github.com/sparkjsdev/spark/blob/99c8cfa7de41e0defa189397acca2e46071a9ddb/package.json) |

### 9p.3 Nhận xét chung

- **Bốn tầng của chuỗi "vibe, code, 3D, render, export":** agent và hợp đồng plugin (`openai/codex`, `openai/plugins`), skill định hướng (taste-skill, open-design, motion-design-skill, motion-skills, blender-skills), engine dựng (Remotion, HyperFrames, Manim, three.js, Spark, Sculta), và công cụ ngoài (ComfyUI, Blender qua MCP). Skill và plugin chỉ là chỉ dẫn; khả năng thật và rủi ro nằm ở engine hay dịch vụ phía sau.
- **Giấy phép rất không đồng nhất:** MIT (taste-skill, spark, motion-skills, blender-skills, cpp-3d-styles), Apache-2.0 (codex, hyperframes, open-design), GPL (ComfyUI, blender-mcp, sculta), AGPL (OpenMontage), Remotion License và GSAP có điều khoản riêng, `openai/plugins` không có giấy phép chung.
- **Số sao tăng vọt không bằng chứng đo được:** sao của taste-skill, hyperframes, rea-video và sculta tăng mạnh trong vài tuần; kho không có dữ liệu theo ngày nên chỉ ghi số và ngày đọc.
- **Lỗi thời và trùng lặp:** `openai/skills` đã ngừng; `blender-skills` nhân đôi 95 skill sang hai thư mục; `motion-skills` là bản sao đồng bộ.
- **Chưa làm:** không cài, không chạy; 14 hồ sơ cũ chưa đọc lại; bảy repo mới mới đọc README, license, manifest và cây, chưa đọc nội dung từng skill hay plugin.

<a id="anhkysuai-2026-11-23"></a>

## Đánh giá từ kho Anh Kỹ Sư AI — 23/11/2026

Phần này có **5 hồ sơ hoặc phạm vi đối chiếu** từ [nguồn tuyển chọn](https://anhkysuai.com/kho/). [Bảng đủ 1.295 repo](../data/collections/anhkysuai-kho.json) ghi trạng thái đối chiếu từng link; [danh sách URL](../data/collections/anhkysuai-kho-links.txt) phục vụ tra cứu. Nguồn tuyển chọn giúp phát hiện repo; đánh giá bên dưới dựa trên clone và permalink upstream cùng metadata GitHub ngày 2026-11-23.

Mức `docs-read`/`code-read` chỉ áp dụng phạm vi ghi tại mỗi hồ sơ. Chưa cài, build, chạy test hay benchmark mã upstream. Giấy phép có thể tách theo code, model, nội dung, asset hoặc bản enterprise; con số/tuyên bố của tác giả chưa được tái lập nếu không có ghi chú khác.

<a id="anhkysuai-2026-11-23-aseprite"></a>

### Aseprite

**Repo:** [aseprite/aseprite](https://github.com/aseprite/aseprite) · **License:** Aseprite EULA; một số thành phần MIT và giấy phép khác · **★ 41,105 (GitHub API, 2026-11-23)**

**Mục đích:** Ứng dụng vẽ pixel art và tạo animation sprite theo layer, frame.

**Giá trị và cơ chế:** README có onion skinning, palette và xuất sprite sheet; phù hợp nghiên cứu quy trình asset cho game, gồm nhiều tiện ích chuyên dụng hơn trình sửa ảnh chung.

**Giới hạn:** EULA hạn chế phân phối và chỉ cho biên dịch/sửa nguồn cho mục đích cá nhân hoặc đóng góp. LICENSE MIT trong tests không phải giấy phép của ứng dụng; chưa thử xuất animation.

**Cách tham khảo/tích hợp:** Dùng bản có quyền sử dụng phù hợp; kiểm riêng quyền asset và không mặc định có thể nhúng mã ứng dụng vào sản phẩm.

**Thay thế:** libresprite, pixelorama, krita.

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`e593180ee7cb`](https://github.com/aseprite/aseprite/commit/e593180ee7cb0349f40c4e057f357830ebb0fa10). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/aseprite/aseprite/blob/e593180ee7cb0349f40c4e057f357830ebb0fa10/README.md) · [tests/LICENSE.txt](https://github.com/aseprite/aseprite/blob/e593180ee7cb0349f40c4e057f357830ebb0fa10/tests/LICENSE.txt) · [EULA.txt](https://github.com/aseprite/aseprite/blob/e593180ee7cb0349f40c4e057f357830ebb0fa10/EULA.txt) · [docs/LICENSES.md](https://github.com/aseprite/aseprite/blob/e593180ee7cb0349f40c4e057f357830ebb0fa10/docs/LICENSES.md) · [metadata GitHub](https://api.github.com/repos/aseprite/aseprite).

<a id="anhkysuai-2026-11-23-wavefunctioncollapse"></a>

### WaveFunctionCollapse

**Repo:** [mxgmn/WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) · **License:** MIT cho mã; samples/tiles không được bao phủ · **★ 25,550 (GitHub API, 2026-11-23)**

**Mục đích:** Sinh họa tiết hoặc bản đồ theo ràng buộc cục bộ từ mẫu đầu vào.

**Giá trị và cơ chế:** README giải thích quan sát ô entropy thấp rồi lan truyền ràng buộc; có giá trị học procedural generation và kết hợp quy tắc tile trong thiết kế game.

**Giới hạn:** Thuật toán có thể gặp mâu thuẫn, không bảo đảm sinh mọi cấu hình. LICENSE loại samples/tiles khỏi quyền MIT. Chưa chạy kiểm phân bố hoặc tốc độ; đây không phải mô hình ngôn ngữ.

**Cách tham khảo/tích hợp:** Tạo tile và luật do mình sở hữu, thử seed cố định và cơ chế khởi động lại khi ràng buộc bất khả thi.

**Thay thế:** debroglie, tessera, [Graphite](../06-ui-ux-design/README.md#anhkysuai-2026-11-23-graphite).

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`de7d22e705e8`](https://github.com/mxgmn/WaveFunctionCollapse/commit/de7d22e705e816b62b4d613199d0463820fcaef3). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/mxgmn/WaveFunctionCollapse/blob/de7d22e705e816b62b4d613199d0463820fcaef3/README.md) · [LICENSE](https://github.com/mxgmn/WaveFunctionCollapse/blob/de7d22e705e816b62b4d613199d0463820fcaef3/LICENSE) · [metadata GitHub](https://api.github.com/repos/mxgmn/WaveFunctionCollapse).

<a id="anhkysuai-2026-11-23-p5.js"></a>

### p5.js

**Repo:** [processing/p5.js](https://github.com/processing/p5.js) · **License:** LGPL-2.1 · **★ 24,414 (GitHub API, 2026-11-23)**

**Mục đích:** Thư viện JavaScript cho creative coding, hình ảnh và tương tác trong trình duyệt.

**Giá trị và cơ chế:** README hướng đến vòng setup/draw và cách học bằng sketch; phù hợp minh họa thuật toán, tác phẩm tương tác và prototype trực quan.

**Giới hạn:** Không thay game engine hay công cụ thiết kế hoàn chỉnh. Chưa đo tốc độ canvas, kiểm hỗ trợ thiết bị hay accessibility của sketch; tài sản và addon có quyền riêng.

**Cách tham khảo/tích hợp:** Tách trạng thái sketch khỏi DOM ứng dụng, giới hạn số đối tượng mỗi frame và kiểm trên thiết bị mục tiêu.

**Thay thế:** paper-js, [three.js](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026), pixi-js.

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`be49f97f86b2`](https://github.com/processing/p5.js/commit/be49f97f86b290a01542eb1436045e5029e0bd11). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/processing/p5.js/blob/be49f97f86b290a01542eb1436045e5029e0bd11/README.md) · [license.txt](https://github.com/processing/p5.js/blob/be49f97f86b290a01542eb1436045e5029e0bd11/license.txt) · [metadata GitHub](https://api.github.com/repos/processing/p5.js).

<a id="anhkysuai-jlmakes-scrollreveal"></a>

### ScrollReveal

**Repo:** [jlmakes/scrollreveal](https://github.com/jlmakes/scrollreveal) · **License:** GPL-3.0 theo README/package.json hoặc giấy phép thương mại · **Kiểm:** 2026-11-23, `docs-read`, [`411043d3fd1d`](https://github.com/jlmakes/scrollreveal/tree/411043d3fd1d13d21a824f9c3e24e3f180197bd5) (commit 2026-11-10). **Sao:** 22,472 tại 2026-11-23 theo [GitHub API](https://api.github.com/repos/jlmakes/scrollreveal).

| Mục | Đánh giá |
|---|---|
| Mục đích | Thư viện tạo hiệu ứng khi phần tử cuộn vào vùng nhìn thấy, phù hợp trang giới thiệu và nội dung kể chuyện. |
| Giá trị và cơ chế theo tài liệu | README minh họa singleton ScrollReveal và phương thức reveal; manifest 4.0.9 có bundle Rollup và kiểm thử Karma. API nhỏ giúp bổ sung chuyển động vào trang hiện có. |
| Giới hạn | Không thấy LICENSE riêng ở gốc; README nêu GPL cho dự án tương thích và yêu cầu giấy phép thương mại để giữ mã độc quyền. Chưa kiểm tương thích trình duyệt, reduced-motion hay hiệu năng cuộn. |
| Điều kiện tích hợp | Chốt điều khoản phù hợp mô hình phân phối, khóa phiên bản CDN/npm; bảo đảm nội dung vẫn đọc được khi JavaScript lỗi và tắt hoặc giảm hiệu ứng theo tùy chọn người dùng. |
| Lựa chọn đối chiếu | AOS; Motion; Intersection Observer API. |

**Phạm vi bằng chứng:** đã clone, đọc trích đoạn tài liệu, giấy phép và các file cấu hình được dẫn dưới đây; chưa chạy mã, build, benchmark hoặc test upstream. `docs-read` không phải kiểm chứng implementation.

**Nguồn tại cùng SHA:** [README.md](https://github.com/jlmakes/scrollreveal/blob/411043d3fd1d13d21a824f9c3e24e3f180197bd5/README.md) · [package.json](https://github.com/jlmakes/scrollreveal/blob/411043d3fd1d13d21a824f9c3e24e3f180197bd5/package.json).

<a id="anhkysuai-2026-11-23-pixijs-pixijs"></a>

### pixijs

**Repo:** [pixijs/pixijs](https://github.com/pixijs/pixijs) · **License:** MIT · **★ 48,883 (GitHub API, 2026-11-23)**

**Mục đích:** Thư viện dựng đồ họa 2D tương tác trên web, có renderer WebGL và WebGPU.

**Giá trị:** Phù hợp canvas, nội dung tương tác và công cụ thiết kế 2D cần lớp hiển thị độc lập với UI framework.

**Giới hạn:** Các tuyên bố nhanh nhất trong README là quảng bá của upstream; chưa đo hiệu năng, tương thích GPU hay chi phí bộ nhớ.

**Cách tham khảo/tích hợp:** Đối chiếu phạm vi và giấy phép, thử một ca nhỏ có kết quả mong đợi trước khi nhúng vào dự án.

**Lựa chọn để đối chiếu:** [phaserjs/phaser](https://github.com/phaserjs/phaser) · [BabylonJS/Babylon.js](https://github.com/BabylonJS/Babylon.js). Đây là ứng viên so sánh theo tác vụ; mức phù hợp cần kiểm theo hồ sơ và phiên bản riêng.

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`16011d73d81678fa8c48f256ad36de7db7f90ce9`](https://github.com/pixijs/pixijs/commit/16011d73d81678fa8c48f256ad36de7db7f90ce9), ngày commit 2026-11-20. Đã clone và đọc chọn lọc phần giới thiệu, cách dùng, giới hạn, license, metadata manifest và CI hiện diện. Chưa kiểm đầy đủ implementation hoặc chạy upstream; các số đo của tác giả chưa được tái lập.

**Nguồn:** [README.md](https://github.com/pixijs/pixijs/blob/16011d73d81678fa8c48f256ad36de7db7f90ce9/README.md) · [LICENSE](https://github.com/pixijs/pixijs/blob/16011d73d81678fa8c48f256ad36de7db7f90ce9/LICENSE) · [package.json](https://github.com/pixijs/pixijs/blob/16011d73d81678fa8c48f256ad36de7db7f90ce9/package.json) · [.github/workflows/push.yml](https://github.com/pixijs/pixijs/blob/16011d73d81678fa8c48f256ad36de7db7f90ce9/.github/workflows/push.yml) · [metadata GitHub](https://api.github.com/repos/pixijs/pixijs).

## 10. Nguồn

- Nhóm A/B: github.com/AbubakrChan/product-launch-motion (README, SKILL.md, scripts/, evals/, commits, issues), github.com/AbubakrChan, github.com/charlie947/motion-graphics-skills (README, commits), github.com/charlie947, charliehills.substack.com/p/opus-55-motion-graphics, skillsllm.com/skill/motion-graphics-skills, github.com/howseen-ai/claude-motion-design (README, commits, issues), github.com/howseen-ai, trendshift.io/repositories/265851, skillsdirectory.com/skills/howseen-ai-motion-design, github.com/ProSkillsMD/proskills/issues/7473, github.com/nateherkai/hyperframes-student-kit (README, .claude/skills, cut-mistakes/SKILL.md, cut-silences/SKILL.md, issues), github.com/nateherkai, opsmavix.com/blog/hyperframes-student-kit, skillsllm.com/skill/hyperframes-student-kit, aident.ai/blog/edit-videos-claude-code-hyperframes, github.com/Barty-Bart/motion-graphics (README, skills/motion-broll/SKILL.md, skills/object-separation/SKILL.md, issues), github.com/Barty-Bart, aitoolsreview.co.uk (2 video), autoae.online/blog/claude-motion-graphics-skills, mindstudio.ai/blog/ai-video-editing-claude-code-hyperframes
- Nhóm C/D: github.com/cth9191/animate (README, plugins/animate/skills/animate/SKILL.md, commits), github.com/cth9191, skillsdirectory.com/skills/cth9191-animate, skills.sh/cth9191/animate, github.com/whaleyxbt/claude-motion (README, .claude/skills/review-loop, motion-design, commits), github.com/whaleyxbt, skills.sh/whaleyxbt/claude-motion, x.com/N01ennn/status/2108182955671580771 (snippet), github.com/CoWork-OS/CoWork-OS/pull/403, github.com/haidrrrry/claude-remotion-skill (README, SKILL.md, references/motion-patterns.md, commits), skills.sh/haidrrrry/claude-remotion-skill, github.com/motiondivision/motion (tags, releases), registry.npmjs.org (motion, framer-motion, motion-v), motion.dev/blog/framer-motion-is-now-independent-introducing-motion, motion.dev/blog/introducing-motion-for-vue, motion.dev/docs/react, motion.dev/docs/gsap-vs-motion, motion.dev/plus, motion.dev/docs/ai-kit-install, github.com/199-biotechnologies/motion-dev-animations-skill (SKILL.md, DEPLOYMENT_STATUS.md, commits), github.com/199-biotechnologies, skills.sh/199-biotechnologies/motion-dev-animations-skill, agentskillshub.top/best/claude-video-skills, support.claude.com/ja/articles/17454997 (Claude Motion beta)
- Nhóm E: github.com/heygen-com/hyperframes (README, commits), github.com/heygen-com, hyperframes.dev, hyperframes.heygen.com, developers.heygen.com/hyperframes-overview, heygen.com/blog (April/June/July 2026 release), registry.npmjs.org/hyperframes, repos.ecosyste.ms (5 repo), trendshift.io/repositories/28102, themenonlab.blog, silenceper.com, yuv.ai/blog/hyperframes-heygen, webreactiva.com/blog/hyperframes, github.com/remotion-dev/remotion (releases, LICENSE.md), remotion.dev (the-fundamentals, recorder, ai/skills, ai/mcp, blog), remotion.pro/license, github.com/remotion-dev/skills (README, commits), motionbox.io/blog/remotion-for-coding-agents, mer.vin (remotion agent skills), github.com/greensock/gsap-skills (commits), github.com/greensock, gittrend.io/repo/greensock/gsap-skills, gsap.com/blog/3-13, gsap.com/community/standard-license, blog.codepen.io (2025-05-05), github.com/LottieFiles/motion-design-skill (skills/motion-design/SKILL.md, commits), github.com/LottieFiles, trendshift.io/repositories/167710, lottiefiles.com/blog (Lottie Creator MCP, 15/4/2026), uichemy.com/design-skills/lottiefiles-motion-design
- motionmaxxing: github.com/Tejashmakwana/motionmaxxing (README, SKILL.md, docs/KNOWN-LIMITS.md, commits), github.com/Tejashmakwana, finalmotion.video, skillsllm.com/skill/motionmaxxing, everydev.ai/tools/motionmaxxing, github.com/zhuyansen/awesome-claude-video-skills, github.com/charetterat/awesome-agent-motion-skills, github.com/topics/motionmaxxing
- §9b (ảnh 28 repo của Charlie Hills, 2026-10-12): số sao đọc trang GitHub của 22 repo (three.js, anime, react-three-fiber, lottie-web, GSAP, FFmpeg, 3b1b/manim, ManimCommunity/manim, motion-canvas, revideo, shadcn-ui/ui, react-bits, magicui, motion-primitives, magic-mcp, whisper, Tone.js, wavesurfer.js, elevenlabs/skills, anthropics/skills, ahujasid/mcp-for-blender, CloudAI-X/threejs-skills, Dakkshin/after-effects-mcp); 6 repo còn lại lấy từ §1
- §9c ManimGX (12/10/2026): https://github.com/academa-labs/manimgx (clone đầy đủ: README.md, benchmarks/{README.md,results.json}, skills/manimgx/SKILL.md, docs/content/user-guide/coming-from-manim-ce.md, tests/oracles.py, .github/workflows/ai.yaml, pyproject.toml) · https://manimgx.academa.ai · https://manimgx.academa.ai/llms.txt · https://pypi.org/project/manimgx/ · https://news.ycombinator.com/item?id=50037852 · https://news.ycombinator.com/item?id=49091703 · https://academa.ai/team · https://github.com/rendercv/rendercv · https://github.com/3b1b/manim · https://github.com/ManimCommunity/manim · https://github.com/AzurIce/ranim · https://github.com/maloyan/manim-web · https://github.com/HarleyCoops/Math-To-Manim · https://github.com/adithya-s-k/manim_skill · https://github.com/abhiemj/manim-mcp-server · https://github.com/TIGER-AI-Lab/TheoremExplainAgent

<a id="xlsx-2026-11-23"></a>

## Đánh giá bổ sung từ bảng "Top 100 GitHub AI Skills" — 23/11/2026

Phần này có **2 hồ sơ** từ bảng xlsx người dùng gửi ngày 2026-11-23; đọc bằng `git clone --depth 1`, không cài hay chạy mã upstream. Lúc đọc, REST API của GitHub bị chặn nên trong hồ sơ ★ và `pushed_at` ghi **(chưa xác minh)**; số sao lấy lại cùng ngày qua GitHub search API nằm trong `data/projects.json` và [catalog/](../catalog/README.md), `pushed_at` vẫn chưa xác minh.

<a id="xlsx-2026-11-23-hyperframes-motion-reel-skill"></a>

### sunwood-ai-labs/hyperframes-motion-reel-skill

**Repo:** [sunwood-ai-labs/hyperframes-motion-reel-skill](https://github.com/sunwood-ai-labs/hyperframes-motion-reel-skill) · **License:** MIT (LICENSE, © 2026 Sunwood AI Labs); thành phẩm dùng HyperFrames (Apache-2.0 theo tài liệu của repo) và GSAP 3 (license riêng của GSAP) · **★ (chưa xác minh; GitHub API bị chặn ngày 2026-11-23)**

**Mục đích:** một skill duy nhất (`SKILL.md` ở gốc repo, 412 dòng, viết tiếng Nhật) tên `hyperframes-motion-reel`: từ chủ đề một dòng, agent đóng vai motion designer, dựng showreel 15 giây mặc định 120 BPM/60 fps bằng HyperFrames (HTML + GSAP + SVG/Canvas), sinh nhạc nền bằng Node thuần, rồi render MP4. Là bản HyperFrames của `remotion-motion-reel` để tránh Company License của Remotion.

**Giá trị và cơ chế:** (1) lưới nhịp: mọi cắt/va chạm viết bằng `b(n)` thay vì giây. (2) Kiến trúc hai lớp: timeline GSAP tạm dừng cho dàn dựng và hàm thuần `render(t)` cho lớp Canvas/SVG sinh mã (seek an toàn), PRNG có hạt giống, cấm `Date.now()`/`Math.random()`. (3) Vòng kiểm trong SKILL.md: `npx hyperframes lint` rồi `check` đến 0 finding, `snapshot` xem từng cảnh, `render`, `ffprobe`/`ffmpeg` soát khung. (4) Âm thanh sinh bằng mã (kick, hi-hat, impact...) cùng bảng nhịp với hình.

**Giới hạn:** (1) SKILL.md gọi `npx hyperframes ...` (npm, tải mã từ registry lúc chạy) và phụ thuộc 7 skill HyperFrames khác phải cài riêng; skill không ghim phiên bản `hyperframes` trong phần đã đọc. (2) CI chỉ kiểm markdownlint, frontmatter SKILL.md và build trang docs VitePress: **không có gì kiểm chất lượng video hay chạy skill**. (3) Tuyên bố "không cần Remotion license" là lập luận của tác giả; điều kiện Remotion nên đọc từ nguồn Remotion (mục 19 §3h). (4) Cần Chrome, Node, ffmpeg. (5) Phần lớn nội dung bằng tiếng Nhật; có `README.ja.md` và docs song ngữ.

**Cách tham khảo/tích hợp:** tham khảo bố cục skill "đạo diễn": tham số mặc định rõ, bảng nhịp, vòng lint-check-snapshot-render. Ghim bản `hyperframes` và cài 7 skill phụ thuộc trước khi dùng; xem thành phẩm bằng mắt vì CI không đo.

**Thay thế:** [HyperFrames](../22-motion-design-animation/README.md) (id `hyperframes`, engine chính chủ HeyGen), [herk-edit-kit](../22-motion-design-animation/README.md#xlsx-2026-11-23-herk-edit-kit) (có skill `motion-showreel` tương tự, thêm cắt/biên tập footage), [lemomo-ai/lemo-opuscar](../22-motion-design-animation/README.md) (66 phong cách phim bằng code, §9k).

**Bằng chứng:** `code-read`, ngày 2026-11-23, commit [`be78681a88a7`](https://github.com/sunwood-ai-labs/hyperframes-motion-reel-skill/commit/be78681a88a70f1f66c82275299fe569a9a9fcaa) (2026-09-30). Đã đọc README, LICENSE, `ci.yml`, `docs/guide/licensing.md`, 60 dòng đầu và các dòng lệnh của SKILL.md (không đọc từng đoạn thiết kế). Chưa cài, chưa render.

**Nguồn:** [README.md](https://github.com/sunwood-ai-labs/hyperframes-motion-reel-skill/blob/be78681a88a70f1f66c82275299fe569a9a9fcaa/README.md) · [LICENSE](https://github.com/sunwood-ai-labs/hyperframes-motion-reel-skill/blob/be78681a88a70f1f66c82275299fe569a9a9fcaa/LICENSE) · [SKILL.md](https://github.com/sunwood-ai-labs/hyperframes-motion-reel-skill/blob/be78681a88a70f1f66c82275299fe569a9a9fcaa/SKILL.md) · [.github/workflows/ci.yml](https://github.com/sunwood-ai-labs/hyperframes-motion-reel-skill/blob/be78681a88a70f1f66c82275299fe569a9a9fcaa/.github/workflows/ci.yml) · [docs/guide/licensing.md](https://github.com/sunwood-ai-labs/hyperframes-motion-reel-skill/blob/be78681a88a70f1f66c82275299fe569a9a9fcaa/docs/guide/licensing.md) · [metadata GitHub](https://api.github.com/repos/sunwood-ai-labs/hyperframes-motion-reel-skill) (không đọc được, 403).

<a id="xlsx-2026-11-23-herk-edit-kit"></a>

### nateherkai/herk-edit-kit

**Repo:** [nateherkai/herk-edit-kit](https://github.com/nateherkai/herk-edit-kit) · **License:** MIT cho phần tài liệu gốc (LICENSE, © 2026 Nate Herk); phần "pipeline" theo `licenses/PIPELINE-USE-PERMISSION.txt` (cho học viên dùng/sửa/chia sẻ và làm video thương mại, kèm giữ thông báo); skill HyperFrames bundle theo Apache-2.0 (`licenses/HYPERFRAMES-LICENSE`); GSAP, font, ảnh/video mẫu có quyền riêng · **★ (chưa xác minh; GitHub API bị chặn ngày 2026-11-23)**

**Mục đích:** bộ công cụ biên tập video của Nate Herk cho Codex và Claude Code, xây trên HyperFrames; README ghi "Formerly the HyperFrames Student Kit". **Cùng thực thể với hồ sơ cũ `hyperframes-student-kit` (mục 22 §4.1)**: cùng tác giả, README xác nhận đổi tên và gộp hai bộ kit; cùng repository ID (chưa xác minh vì API bị chặn). 15 skill (bản trong `.agents/skills/` và `.claude/skills/`): `edit-video`, `cut-silences`, `cut-mistakes`, `short-form-edit`, `short-form-video`, `video-storytelling`, `style-library`, `motion-showreel`, `make-a-video`, `website-to-hyperframes`, `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `hyperframes-video-beats`, `gsap`; kèm 406 thẻ motion graphics nháp, 2 template cảnh, 12 dự án mẫu.

**Giá trị và cơ chế:** (1) cắt khoảng lặng/lỗi **tất định theo transcript từng từ**: `cut-silences.mjs` đọc JSON từ ElevenLabs Scribe (hoặc JSON chung), sinh EDL + transcript đã tái định thời, chỉ chạy ffmpeg khi có `--apply`. (2) Cổng kiểm trong repo: `npm run check` (`check-kit.mjs`), `npm test`, `validate-beats`, `preflight`, `validate:short-form`, `validate:footage`; CI `check.yml` chạy trên ubuntu/windows/macos: `npm ci`, check, test, `npm run demo`, preflight, `hyperframes lint`. (3) `skills-lock.json` ghi hash từng skill HyperFrames/GSAP kéo từ `heygen-com/hyperframes`; `THIRD_PARTY_NOTICES.md` nêu rõ nguồn gốc và không tái cấp phép. (4) Starter cục bộ không cần khóa API.

**Giới hạn:** (1) Dữ liệu rời máy: `scripts/transcribe-elevenlabs.mjs` gửi **âm thanh** tới `api.elevenlabs.io/v1/speech-to-text`; `motion-showreel/scripts/kie.mjs` gửi ảnh (base64) và prompt tới `api.kie.ai`/`kieai.redpandaai.co` để sinh asset. Cả hai tùy chọn, dùng khóa riêng (README cho phép đổi sang Whisper cục bộ). SKILL.md yêu cầu hỏi trước khi tạo asset/nhạc trả phí (theo prompt mẫu README; chưa kiểm trong mã). (2) License ba lớp (MIT + giấy phép pipeline tùy chỉnh + Apache + quyền riêng của media mẫu): không gọi chung là MIT. Catalog cũ ghi license `null` cho tên cũ: cần cập nhật. (3) Yêu cầu Node 22+, ffmpeg, Chrome; HyperFrames có thể tải font lần render đầu; thẻ thư viện có thể nạp GSAP và Google Fonts từ CDN công cộng (README tự nhắc phải cục bộ hóa trước khi giao). (4) Repo lớn (1.050 file theo `git ls-files`) và gắn với phong cách cá nhân của tác giả; kit gắn khóa học của tác giả (mức thương mại chưa xác minh).

**Cách tham khảo/tích hợp:** lấy mô hình "cắt theo transcript + EDL + xem lại trước khi render" và cách khóa hash skill bên thứ ba. Chạy `npm run check`/`npm test` của chính repo sau khi ghim; đổi nhà cung cấp transcript sang cục bộ nếu footage nhạy cảm; đọc `licenses/PIPELINE-USE-PERMISSION.txt` trước khi phân phối lại.

**Thay thế:** [browser-use/video-use](../19-agentic-video-media/README.md) (id `video-use`, dựng footage theo transcript, MIT), [HyperFrames](../22-motion-design-animation/README.md) (engine gốc), [hyperframes-motion-reel-skill](../22-motion-design-animation/README.md#xlsx-2026-11-23-hyperframes-motion-reel-skill) (một skill showreel), [OpenMontage](../19-agentic-video-media/README.md#anhkysuai-2026-11-23-identity-openmontage).

**Bằng chứng:** `code-read`, ngày 2026-11-23, commit [`10511e5af86f`](https://github.com/nateherkai/herk-edit-kit/commit/10511e5af86fc47756ea89803b397422e2d89284) (2026-10-14). Đã đọc README (200 dòng đầu), LICENSE, `licenses/PIPELINE-USE-PERMISSION.txt`, `THIRD_PARTY_NOTICES.md`, `package.json`, `skills-lock.json` (đầu), `check.yml`, `cut-silences/SKILL.md` (đầu), grep endpoint ở `transcribe-elevenlabs.mjs` và `kie.mjs`. Chưa chạy `npm ci`/test/demo, chưa đọc `check-kit.mjs`, `cut-mistakes`, `short-form-edit`.

**Nguồn:** [README.md](https://github.com/nateherkai/herk-edit-kit/blob/10511e5af86fc47756ea89803b397422e2d89284/README.md) · [LICENSE](https://github.com/nateherkai/herk-edit-kit/blob/10511e5af86fc47756ea89803b397422e2d89284/LICENSE) · [licenses/PIPELINE-USE-PERMISSION.txt](https://github.com/nateherkai/herk-edit-kit/blob/10511e5af86fc47756ea89803b397422e2d89284/licenses/PIPELINE-USE-PERMISSION.txt) · [THIRD_PARTY_NOTICES.md](https://github.com/nateherkai/herk-edit-kit/blob/10511e5af86fc47756ea89803b397422e2d89284/THIRD_PARTY_NOTICES.md) · [package.json](https://github.com/nateherkai/herk-edit-kit/blob/10511e5af86fc47756ea89803b397422e2d89284/package.json) · [.github/workflows/check.yml](https://github.com/nateherkai/herk-edit-kit/blob/10511e5af86fc47756ea89803b397422e2d89284/.github/workflows/check.yml) · [scripts/transcribe-elevenlabs.mjs](https://github.com/nateherkai/herk-edit-kit/blob/10511e5af86fc47756ea89803b397422e2d89284/scripts/transcribe-elevenlabs.mjs) · [.agents/skills/cut-silences/SKILL.md](https://github.com/nateherkai/herk-edit-kit/blob/10511e5af86fc47756ea89803b397422e2d89284/.agents/skills/cut-silences/SKILL.md) · [.agents/skills/motion-showreel/scripts/kie.mjs](https://github.com/nateherkai/herk-edit-kit/blob/10511e5af86fc47756ea89803b397422e2d89284/.agents/skills/motion-showreel/scripts/kie.mjs) · [metadata GitHub](https://api.github.com/repos/nateherkai/herk-edit-kit) (không đọc được, 403).

<a id="chuyen-muc-2026-11-23"></a>

## Hồ sơ chuyển về từ mục khác — 23/11/2026

2 hồ sơ được chuyển khi chia lại catalog theo `data/taxonomy.json`. Nội dung, ngày kiểm và mức bằng chứng giữ nguyên như ở mục gốc.

<a id="chuyen-godot"></a>

### godot

`godotengine/godot` · License: MIT · ★ 120.330 · docs-read · 2026-11-18

Engine game 2D và 3D đa nền tảng với giao diện biên tập thống nhất, xuất game một cú bấm ra desktop, di động, web. Giấy phép MIT, không thu phí bản quyền; xuất sang Linux, macOS, Windows, Android, iOS và web; được Godot Foundation phi lợi nhuận hỗ trợ. Điều kiện: Xuất sang console cần qua bên thứ ba (theo trang consoles của Godot, chưa xác minh chi tiết). ★ 18/11/2026: 120.330 (GitHub search API), nhóm "Ứng dụng đa nền tảng & Game" trong kho-repo của Phan Đông Giang, mục 08 §6c.5

**Hồ sơ gốc:** [mục 08](../08-awesome-lists-learning/README.md#6c528-ứng-dụng-đa-nền-tảng--game) (bảng/đoạn chung, giữ nguyên tại chỗ).

<a id="chuyen-gdevelop"></a>

### GDevelop

`4ian/GDevelop` · License: MIT cho Core · ★ 29.018 · docs-read · 2026-11-18

Phần mềm làm game không cần code, mã nguồn mở, tạo game 2D, 3D và nhiều người chơi cho mobile, desktop và web bằng hệ thống sự kiện và behavior. Engine GDJS viết bằng TypeScript, render bằng PixiJS và Three.js (WebGL); editor newIDE dùng React và Electron, Core gắn sang JavaScript qua WebAssembly; vật lý Box2D và Jolt Physics chạy WebAssembly trong Extensions. Điều kiện: Không được dùng tên/logo GDevelop (tài sản riêng của Florian Rival); dịch vụ online và hỗ trợ thương mại có trả phí. ★ 18/11/2026: 29.018 (GitHub search API), nhóm "Ứng dụng đa nền tảng & Game" trong kho-repo của Phan Đông Giang, mục 08 §6c.5

**Hồ sơ gốc:** [mục 08](../08-awesome-lists-learning/README.md#6c528-ứng-dụng-đa-nền-tảng--game) (bảng/đoạn chung, giữ nguyên tại chỗ).

<a id="chuan-hoa-2026-11-23"></a>

## Chuẩn hóa bằng chứng hồ sơ cũ — 23/11/2026

Các hồ sơ dưới đây có từ trước khi kho ghi mức kiểm. Ngày 2026-11-23 mỗi repo được clone nông tại commit ghi trong bảng, đọc LICENSE, README, manifest và CI (nếu có); không cài, build hay chạy mã upstream. Nhận định cũ ở phần trên giữ nguyên; chỗ nào khác với lần đọc này được ghi trong cột Nhận định. Số sao lấy qua GitHub search API cùng ngày.

<a id="ch-after-effects-mcp"></a>

### after-effects-mcp

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/Dakkshin/after-effects-mcp |
| License | MIT |
| Phiên bản đã đọc | `88d5fbf08b7ae9f015ee98e5f8c4904095cf8202` (commit 2026-04-01) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, package.json; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-04-01 (khoảng 8 tháng trước); không có workflow CI |
| Nhận định | MCP server điều khiển After Effects qua cầu ExtendScript, gồm tạo composition, text/shape/solid/camera layer, mask, blend mode. Cần cài bridge vào AE và có `postinstall` chạy build nên chỉ cài khi đã đọc mã; hoạt động thưa từ tháng 4/2026. |
| Nguồn | [README.md](https://github.com/Dakkshin/after-effects-mcp/blob/88d5fbf08b7ae9f015ee98e5f8c4904095cf8202/README.md) · [LICENSE](https://github.com/Dakkshin/after-effects-mcp/blob/88d5fbf08b7ae9f015ee98e5f8c4904095cf8202/LICENSE) · [package.json](https://github.com/Dakkshin/after-effects-mcp/blob/88d5fbf08b7ae9f015ee98e5f8c4904095cf8202/package.json) |

<a id="ch-animate"></a>

### animate

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/cth9191/animate |
| License | MIT |
| Phiên bản đã đọc | `7e5eb56feb2dd573f890e1b7b34748af43d58263` (commit 2026-10-05) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE; chưa chạy upstream |
| Bảo trì | Commit 2026-10-05 (khoảng 7 tuần trước); không có workflow CI |
| Nhận định | Skill làm video hoạt hình thủ tục trong một canvas, tất định theo từng khung, có quy trình duyệt ba bước trước khi dựng và kiểm đo (cắt đúng beat, độ lớn âm). Cần Node 18+, Playwright/Chromium, ffmpeg; giọng đọc dùng connector ElevenLabs và faster-whisper cục bộ **(chưa xác minh)**. |
| Nguồn | [README.md](https://github.com/cth9191/animate/blob/7e5eb56feb2dd573f890e1b7b34748af43d58263/README.md) · [LICENSE](https://github.com/cth9191/animate/blob/7e5eb56feb2dd573f890e1b7b34748af43d58263/LICENSE) |

<a id="ch-anime-js"></a>

### anime.js

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/juliangarnier/anime |
| License | MIT |
| Phiên bản đã đọc | `01b81be1df6843ccfe0a71c0699a746bf740dd77` (commit 2026-08-09) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE.md, package.json; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2026-08-09 (khoảng 3,5 tháng trước); không có workflow (.github chỉ có FUNDING và ISSUE_TEMPLATE) |
| Nhận định | Engine animation JS nhẹ làm việc với CSS, SVG, thuộc tính DOM và object JS; V4 là ESM, có build ESM/UMD/CJS và test trình duyệt/Node. Phù hợp làm nền cho motion web; repo dự án cá nhân có tài trợ nên nhịp commit không đều. |
| Nguồn | [README.md](https://github.com/juliangarnier/anime/blob/01b81be1df6843ccfe0a71c0699a746bf740dd77/README.md) · [LICENSE.md](https://github.com/juliangarnier/anime/blob/01b81be1df6843ccfe0a71c0699a746bf740dd77/LICENSE.md) · [package.json](https://github.com/juliangarnier/anime/blob/01b81be1df6843ccfe0a71c0699a746bf740dd77/package.json) |

<a id="ch-anthropics-skills"></a>

### anthropics/skills

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/anthropics/skills |
| License | Apache-2.0 theo từng skill (LICENSE.txt trong thư mục skill); không có LICENSE ở gốc; doc-coauthoring không có file license (khác catalog cũ: Apache-2.0 (một phần source-available)) |
| Phiên bản đã đọc | `e4bb5d960d87126ff3b3a8af1a104b7db67560ba` (commit 2026-11-16) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, THIRD_PARTY_NOTICES.md, skills/docx/LICENSE.txt, skills/xlsx/LICENSE.txt, skills/docx/SKILL.md; chưa chạy upstream |
| Bảo trì | Commit 2026-11-16 |
| Nhận định | Repo skill chính thức của Anthropic: mỗi skill một thư mục có SKILL.md, đa số kèm LICENSE.txt Apache-2.0; có thêm `spec` và `template`. README nhấn mạnh chỉ để minh họa/giáo dục, hành vi trong Claude có thể khác. Danh sách skill hiện gồm cả academy-guide, discernment-nudge ngoài các skill cũ. |
| Nguồn | [README.md](https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/README.md) · [THIRD_PARTY_NOTICES.md](https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/THIRD_PARTY_NOTICES.md) · [LICENSE.txt](https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/docx/LICENSE.txt) · [LICENSE.txt](https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/xlsx/LICENSE.txt) · [SKILL.md](https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/docx/SKILL.md) |

<a id="ch-apple-hig-motion"></a>

### Apple HIG: Motion

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://developer.apple.com/design/human-interface-guidelines/motion |
| License | Apple (tài liệu độc quyền) |
| Phiên bản đã đọc | Không áp dụng (trang web, đọc 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc trang chính thức; chưa chạy upstream |
| Bảo trì | Trang HIG chính thức, bản Markdown đọc được; không có ngày cập nhật trong nội dung |
| Nhận định | Nguyên lý motion của Apple: có chủ đích, tùy chọn, hủy được, tránh motion ở tương tác thường xuyên; phần visionOS dặn tránh chuyển động ở rìa thị giác và dao động ~0,2 Hz. Tài liệu độc quyền của Apple, chỉ tham khảo, không sao chép. |
| Nguồn | [https://developer.apple.com/design/human-interface-guidelines/motion](https://developer.apple.com/design/human-interface-guidelines/motion) · [https://developer.apple.com/design/human-interface-guidelines/motion.md](https://developer.apple.com/design/human-interface-guidelines/motion.md) |

<a id="ch-awesome-opus5-5-videos"></a>

### awesome-opus5-5-videos

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/yihui-dev/awesome-opus5-5-videos |
| License | MIT |
| Phiên bản đã đọc | `92aee2f586ac0715cb3cbcb6384834f98a33383d` (commit 2026-10-13) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE; chưa chạy upstream |
| Bảo trì | Commit 2026-10-13, trùng HEAD 92aee2f catalog đã ghi (không có commit mới sau đó); không có workflow CI |
| Nhận định | Awesome-list và dataset prompt cho video "viết bằng mã" (HTML/Canvas/SVG/Three.js) do Opus 5.5 sinh, mỗi mục link bài gốc của tác giả. Giá trị chính là kho prompt tham khảo; README là kênh dẫn về skillry.dev, và tác quyền video/prompt thuộc từng tác giả (không phủ bởi MIT của repo). |
| Nguồn | [README.md](https://github.com/yihui-dev/awesome-opus5-5-videos/blob/92aee2f586ac0715cb3cbcb6384834f98a33383d/README.md) · [LICENSE](https://github.com/yihui-dev/awesome-opus5-5-videos/blob/92aee2f586ac0715cb3cbcb6384834f98a33383d/LICENSE) |

<a id="ch-barty-bart-motion-graphics"></a>

### Barty-Bart/motion-graphics

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/Barty-Bart/motion-graphics |
| License | MIT (font Geist: SIL OFL; icon Lucide: ISC; SFX: CC0 1.0) |
| Phiên bản đã đọc | `3d83d987d658601d8a1269eb691622bdcd427335` (commit 2026-10-13) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE; chưa chạy upstream |
| Bảo trì | Commit 2026-10-13 (khoảng 6 tuần trước); không có workflow CI |
| Nhận định | Bộ skill dựng video cho Claude Code, mỗi skill một việc (B-roll motion theo transcript, tách đối tượng cục bộ, ba kiểu explainer, hiệu ứng âm thanh đo theo beat). Cài bằng `npx skills add` hoặc chép thư mục; README có quảng bá khóa học trả phí của tác giả. |
| Nguồn | [README.md](https://github.com/Barty-Bart/motion-graphics/blob/3d83d987d658601d8a1269eb691622bdcd427335/README.md) · [LICENSE](https://github.com/Barty-Bart/motion-graphics/blob/3d83d987d658601d8a1269eb691622bdcd427335/LICENSE) |

<a id="ch-brag"></a>

### /brag

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/latent-spaces/brag |
| License | MIT |
| Phiên bản đã đọc | `06379432a9243c951dfcc051153be18d2d261044` (commit 2026-11-15) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, .github/workflows/ci.yml; chưa chạy upstream |
| Bảo trì | Commit 2026-11-15; có CI (đã mở ci.yml) |
| Nhận định | Skill/plugin biến dự án thành video giới thiệu khoảng 20 giây (nhạc, motion, nội dung chia sẻ), bản đầy đủ dùng HyperFrames, bản slim không dùng. Có dịch vụ trả phí liên quan là letsbrag.app nhưng README nói skill vẫn miễn phí mã mở. |
| Nguồn | [README.md](https://github.com/latent-spaces/brag/blob/06379432a9243c951dfcc051153be18d2d261044/README.md) · [LICENSE](https://github.com/latent-spaces/brag/blob/06379432a9243c951dfcc051153be18d2d261044/LICENSE) · [ci.yml](https://github.com/latent-spaces/brag/blob/06379432a9243c951dfcc051153be18d2d261044/.github/workflows/ci.yml) |

<a id="ch-claude-motion"></a>

### claude-motion

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/whaleyxbt/claude-motion |
| License | MIT |
| Phiên bản đã đọc | `6f80380b91858dad66524a5b34e027dad656d538` (commit 2026-11-08) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, package.json; chưa chạy upstream |
| Bảo trì | Commit 2026-11-08; không có workflow CI |
| Nhận định | Toolkit Remotion + web sims: quy tắc motion có số, vòng review khung hình, sound engine tự sinh, timeline JSON chung cho cảnh/âm thanh/kiểm tra. Hoạt động với Claude Code, Cursor và agent đọc AGENTS.md; cần Playwright/Chromium và ffmpeg. |
| Nguồn | [README.md](https://github.com/whaleyxbt/claude-motion/blob/6f80380b91858dad66524a5b34e027dad656d538/README.md) · [LICENSE](https://github.com/whaleyxbt/claude-motion/blob/6f80380b91858dad66524a5b34e027dad656d538/LICENSE) · [package.json](https://github.com/whaleyxbt/claude-motion/blob/6f80380b91858dad66524a5b34e027dad656d538/package.json) |

<a id="ch-claude-motion-design"></a>

### claude-motion-design

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/howseen-ai/claude-motion-design |
| License | MIT (khác catalog cũ: None) |
| Phiên bản đã đọc | `3d90d349ef3fdde9b7e89de4df4a2159c9e8697f` (commit 2026-10-02) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE; chưa chạy upstream |
| Bảo trì | Commit 2026-10-02 (khoảng 7 tuần trước); không có workflow CI |
| Nhận định | Skill Claude Code làm video motion bằng mã thuần: mỗi khung tính từ thời gian, render từng khung, nhạc/SFX căn theo peak đo được, kèm ví dụ đầy đủ. Ví dụ tải nhạc/font/logo từ ngoài (không phân phối lại) nên cần kiểm license từng asset trước khi tái dùng. |
| Nguồn | [README.md](https://github.com/howseen-ai/claude-motion-design/blob/3d90d349ef3fdde9b7e89de4df4a2159c9e8697f/README.md) · [LICENSE](https://github.com/howseen-ai/claude-motion-design/blob/3d90d349ef3fdde9b7e89de4df4a2159c9e8697f/LICENSE) |

<a id="ch-claude-remotion-skill"></a>

### claude-remotion-skill

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/haidrrrry/claude-remotion-skill |
| License | MIT |
| Phiên bản đã đọc | `1dcbe5e3fc6cf970bd10d3cc05f0a8a5d19d0383` (commit 2026-08-12) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE; chưa chạy upstream |
| Bảo trì | Commit 2026-08-12 (khoảng 3,5 tháng trước); không có workflow CI |
| Nhận định | Skill Remotion với bộ quy tắc motion cứng (spring, bezier, stagger, grain, Ken Burns) và bước kiểm khung hình bắt buộc. Nội dung quảng bá nhiều; giá trị thực nằm ở các rule trong thư mục skill, chưa đọc kỹ. |
| Nguồn | [README.md](https://github.com/haidrrrry/claude-remotion-skill/blob/1dcbe5e3fc6cf970bd10d3cc05f0a8a5d19d0383/README.md) · [LICENSE](https://github.com/haidrrrry/claude-remotion-skill/blob/1dcbe5e3fc6cf970bd10d3cc05f0a8a5d19d0383/LICENSE) |

<a id="ch-effectcraft"></a>

### EffectCraft

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/storytold/effectcraft |
| License | MIT OR Apache-2.0 |
| Phiên bản đã đọc | `47391863accb86a7556bac0b61b70711bda3209c` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE-MIT, LICENSE-APACHE, Cargo.toml, .github/workflows/ci.yml; chưa chạy upstream |
| Bảo trì | Commit 2026-11-23; CI qua workflow dùng chung craft-common-actions (đã mở ci.yml), liệt kê thêm 8 workflow khác |
| Nhận định | Compositor kiểu After Effects viết bằng Rust, chạy native và trình duyệt, điều khiển được qua CLI/kênh JSON/MCP **(chưa xác minh: chưa đọc mã)**. README tự nhận còn non trẻ, thay đổi nhanh; cần cargo toolchain lớn để chạy, không nên build thử khi chưa rà. |
| Nguồn | [README.md](https://github.com/storytold/effectcraft/blob/47391863accb86a7556bac0b61b70711bda3209c/README.md) · [LICENSE-MIT](https://github.com/storytold/effectcraft/blob/47391863accb86a7556bac0b61b70711bda3209c/LICENSE-MIT) · [LICENSE-APACHE](https://github.com/storytold/effectcraft/blob/47391863accb86a7556bac0b61b70711bda3209c/LICENSE-APACHE) · [Cargo.toml](https://github.com/storytold/effectcraft/blob/47391863accb86a7556bac0b61b70711bda3209c/Cargo.toml) · [ci.yml](https://github.com/storytold/effectcraft/blob/47391863accb86a7556bac0b61b70711bda3209c/.github/workflows/ci.yml) |

<a id="ch-elevenlabs-skills"></a>

### ElevenLabs skills

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/elevenlabs/skills |
| License | MIT |
| Phiên bản đã đọc | `97478d1b23b9a6795f85bf8b6e33a4677fa1f869` (commit 2026-11-18) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE; chưa chạy upstream |
| Bảo trì | Commit 2026-11-18; không có thư mục .github nên không CI |
| Nhận định | Bộ agent skill chính thức cho API ElevenLabs (giọng, nhạc, SFX, dubbing, agent thoại), cài bằng `npx skills add elevenlabs/skills`. Mọi skill cần khóa API trả phí; skill onboarding ghi khóa vào file env của dự án nên cần soát trước khi cho chạy. |
| Nguồn | [README.md](https://github.com/elevenlabs/skills/blob/97478d1b23b9a6795f85bf8b6e33a4677fa1f869/README.md) · [LICENSE](https://github.com/elevenlabs/skills/blob/97478d1b23b9a6795f85bf8b6e33a4677fa1f869/LICENSE) |

<a id="ch-html-video"></a>

### html-video

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/nexu-io/html-video |
| License | Apache-2.0 |
| Phiên bản đã đọc | `ae9a8cd3a7ec07daaf36d91e5f8ae020f971b631` (commit 2026-11-17) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, package.json; chưa chạy upstream |
| Bảo trì | Commit 2026-11-17 (merge PR #96); không có thư mục .github nên không CI |
| Nhận định | Meta-layer HTML sang MP4: chọn template, agent điền nội dung, render qua Chromium headless + ffmpeg, adapter cho 14 agent. Mới có engine Hyperframes; các engine khác chỉ là kế hoạch. Chưa đọc mã adapter nên chuyện ưu tiên runtime AMR trả phí trong catalog cũ chưa kiểm lại. |
| Nguồn | [README.md](https://github.com/nexu-io/html-video/blob/ae9a8cd3a7ec07daaf36d91e5f8ae020f971b631/README.md) · [LICENSE](https://github.com/nexu-io/html-video/blob/ae9a8cd3a7ec07daaf36d91e5f8ae020f971b631/LICENSE) · [package.json](https://github.com/nexu-io/html-video/blob/ae9a8cd3a7ec07daaf36d91e5f8ae020f971b631/package.json) |

<a id="ch-hyperframes-student-kit"></a>

### hyperframes-student-kit

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/nateherkai/herk-edit-kit |
| License | MIT (khác catalog cũ: None) |
| Phiên bản đã đọc | `10511e5af86fc47756ea89803b397422e2d89284` (commit 2026-10-14) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, package.json, .github/workflows/check.yml; chưa chạy upstream |
| Bảo trì | Commit 2026-10-14; CI chạy check, test, demo, lint trên 3 hệ điều hành (đã mở check.yml) |
| Nhận định | Bộ 15 skill dựng video cho Codex/Claude Code trên HyperFrames: cắt khoảng lặng/lỗi theo transcript, 406 card motion nháp, hai template cảnh. Repo đã đổi tên thành nateherkai/herk-edit-kit, nên hồ sơ này nên gộp/trỏ sang id mới. |
| Nguồn | [README.md](https://github.com/nateherkai/herk-edit-kit/blob/10511e5af86fc47756ea89803b397422e2d89284/README.md) · [LICENSE](https://github.com/nateherkai/herk-edit-kit/blob/10511e5af86fc47756ea89803b397422e2d89284/LICENSE) · [package.json](https://github.com/nateherkai/herk-edit-kit/blob/10511e5af86fc47756ea89803b397422e2d89284/package.json) · [check.yml](https://github.com/nateherkai/herk-edit-kit/blob/10511e5af86fc47756ea89803b397422e2d89284/.github/workflows/check.yml) |

<a id="ch-img2threejs"></a>

### img2threejs

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/img2threejs/img2threejs |
| License | Apache-2.0 |
| Phiên bản đã đọc | `0c0c49bc168e648dbaf9c8c080474de0b3a941b6` (commit 2026-11-05) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, .github/workflows/ci.yml; chưa chạy upstream |
| Bảo trì | Commit 2026-11-05; có CI (đã mở ci.yml: unittest Python 3.10 + CLI Node 18/22), liệt kê thêm 7 workflow khác |
| Nhận định | Skill dựng lại vật thể trong ảnh tham chiếu thành mô hình Three.js thủ tục (không mesh/ảnh tải về), có cổng chất lượng và token tiết kiệm **(chưa xác minh: số test, cổng tất định chỉ là tuyên bố README, chưa đọc mã forge/)**. CI dùng workflow tái dùng ghim SHA từ repo ci-workflows. |
| Nguồn | [README.md](https://github.com/img2threejs/img2threejs/blob/0c0c49bc168e648dbaf9c8c080474de0b3a941b6/README.md) · [LICENSE](https://github.com/img2threejs/img2threejs/blob/0c0c49bc168e648dbaf9c8c080474de0b3a941b6/LICENSE) · [ci.yml](https://github.com/img2threejs/img2threejs/blob/0c0c49bc168e648dbaf9c8c080474de0b3a941b6/.github/workflows/ci.yml) |

<a id="ch-lottie-specification"></a>

### Lottie Specification

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/lottie/lottie-spec |
| License | Community Specification License 1.0 (spec); mã ví dụ MIT |
| Phiên bản đã đọc | `4b55957472f8718e34e9c1298f0e8f021b6c597f` (commit 2026-05-29) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, License.md; chưa chạy upstream |
| Bảo trì | Commit 2026-05-29 (khoảng 6 tháng trước); liệt kê 6 workflow (lint, pages, release, test schema/animation), chưa mở nội dung |
| Nhận định | Repo đặc tả định dạng Lottie (JSON Schema, tài liệu mkdocs, bộ test valid/invalid) do Lottie Animation Community phát triển. Dùng làm chuẩn tham chiếu khi sinh/kiểm Lottie; mốc phiên bản 1.0/1.1 chưa đọc lại trong docs nên chỉ giữ theo catalog cũ. |
| Nguồn | [README.md](https://github.com/lottie/lottie-spec/blob/4b55957472f8718e34e9c1298f0e8f021b6c597f/README.md) · [License.md](https://github.com/lottie/lottie-spec/blob/4b55957472f8718e34e9c1298f0e8f021b6c597f/License.md) |

<a id="ch-lottie-web"></a>

### lottie-web

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/airbnb/lottie-web |
| License | MIT |
| Phiên bản đã đọc | `bede03d25d232826e0c9dca1733d542d8a7754fb` (commit 2024-11-19) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE.md; chưa chạy upstream |
| Bảo trì | Commit gần nhất 2024-11-19 (khoảng 2 năm trước), chỉ có workflow testAnimations.yml, chưa mở nội dung |
| Nhận định | Thư viện web render animation After Effects xuất JSON (Bodymovin) bằng SVG/canvas/HTML. Phổ biến nhưng nhịp bảo trì rất thưa (nhánh mặc định đã đứng khoảng hai năm), cần cân nhắc khi chọn runtime Lottie mới. |
| Nguồn | [README.md](https://github.com/airbnb/lottie-web/blob/bede03d25d232826e0c9dca1733d542d8a7754fb/README.md) · [LICENSE.md](https://github.com/airbnb/lottie-web/blob/bede03d25d232826e0c9dca1733d542d8a7754fb/LICENSE.md) |

<a id="ch-magic-mcp-21st-dev"></a>

### Magic MCP (21st.dev)

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/21st-dev/magic-mcp |
| License | ISC |
| Phiên bản đã đọc | `6b5299e8a83ceffa73d4fc4e148905bb3eeeeb55` (commit 2026-09-09) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, package.json, .github/workflows/npm-publish.yml; chưa chạy upstream |
| Bảo trì | Commit 2026-09-09; README tự nói Magic MCP đã thay bằng 21st MCP, gói chỉ còn là proxy tương thích (đã mở npm-publish.yml) |
| Nhận định | Không còn là MCP độc lập: chỉ là proxy tương thích chuyển mọi thông điệp sang dịch vụ 21st MCP cần khóa API riêng; cài mới nên dùng 21st CLI. Phụ thuộc dịch vụ ngoài và khóa mới nên khó dùng offline. |
| Nguồn | [README.md](https://github.com/21st-dev/magic-mcp/blob/6b5299e8a83ceffa73d4fc4e148905bb3eeeeb55/README.md) · [LICENSE](https://github.com/21st-dev/magic-mcp/blob/6b5299e8a83ceffa73d4fc4e148905bb3eeeeb55/LICENSE) · [package.json](https://github.com/21st-dev/magic-mcp/blob/6b5299e8a83ceffa73d4fc4e148905bb3eeeeb55/package.json) · [npm-publish.yml](https://github.com/21st-dev/magic-mcp/blob/6b5299e8a83ceffa73d4fc4e148905bb3eeeeb55/.github/workflows/npm-publish.yml) |

<a id="ch-magic-ui"></a>

### Magic UI

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/magicuidesign/magicui |
| License | MIT |
| Phiên bản đã đọc | `b0b2e4974b1b68cd5278277c6837a27736e20c3a` (commit 2026-11-17) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE.md, package.json; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-17) |
| Nhận định | Thư viện component animated copy-paste cho React/Tailwind (shadcn registry); README chỉ trỏ sang tài liệu magicui.design, nên chi tiết từng component (chưa xác minh) nằm ngoài repo. |
| Nguồn | [README.md](https://github.com/magicuidesign/magicui/blob/b0b2e4974b1b68cd5278277c6837a27736e20c3a/README.md) · [LICENSE.md](https://github.com/magicuidesign/magicui/blob/b0b2e4974b1b68cd5278277c6837a27736e20c3a/LICENSE.md) · [package.json](https://github.com/magicuidesign/magicui/blob/b0b2e4974b1b68cd5278277c6837a27736e20c3a/package.json) |

<a id="ch-manim-community"></a>

### Manim (Community)

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/ManimCommunity/manim |
| License | MIT |
| Phiên bản đã đọc | `9df3795a4fe365970bebc1a1399fb1bc99a8d52b` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, LICENSE.community, pyproject.toml; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-23) |
| Nhận định | Engine animation toán học bản cộng đồng, fork từ 3b1b/manim; pyproject v0.22.1, Python >=3.11, hai file MIT (3Blue1Brown 2018 và Manim Community 2024). |
| Nguồn | [README.md](https://github.com/ManimCommunity/manim/blob/9df3795a4fe365970bebc1a1399fb1bc99a8d52b/README.md) · [LICENSE](https://github.com/ManimCommunity/manim/blob/9df3795a4fe365970bebc1a1399fb1bc99a8d52b/LICENSE) · [LICENSE.community](https://github.com/ManimCommunity/manim/blob/9df3795a4fe365970bebc1a1399fb1bc99a8d52b/LICENSE.community) · [pyproject.toml](https://github.com/ManimCommunity/manim/blob/9df3795a4fe365970bebc1a1399fb1bc99a8d52b/pyproject.toml) |

<a id="ch-manim-skill"></a>

### manim_skill

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/adithya-s-k/manim_skill |
| License | MIT |
| Phiên bản đã đọc | `cef045011722d285692e3381d12d4d637da56e18` (commit 2026-01-24) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE; chưa chạy upstream |
| Bảo trì | low-activity (commit cuối 2026-01-24) |
| Nhận định | Bộ skill agent gồm manim-composer, manimce-best-practices, manimgl-best-practices; cài bằng `npx skills add`; không có CI. |
| Nguồn | [README.md](https://github.com/adithya-s-k/manim_skill/blob/cef045011722d285692e3381d12d4d637da56e18/README.md) · [LICENSE](https://github.com/adithya-s-k/manim_skill/blob/cef045011722d285692e3381d12d4d637da56e18/LICENSE) |

<a id="ch-manim-web"></a>

### manim-web

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/maloyan/manim-web |
| License | MIT |
| Phiên bản đã đọc | `b3cfee2bbd42b955a3cc8aeb54921f1a9c4693ab` (commit 2026-11-15) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, package.json; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-15) |
| Nhận định | Port TypeScript của Manim chạy phía client trong trình duyệt, thêm module phân tử/hóa/sinh/bản đồ; npm v0.42.0, có CI. |
| Nguồn | [README.md](https://github.com/maloyan/manim-web/blob/b3cfee2bbd42b955a3cc8aeb54921f1a9c4693ab/README.md) · [LICENSE](https://github.com/maloyan/manim-web/blob/b3cfee2bbd42b955a3cc8aeb54921f1a9c4693ab/LICENSE) · [package.json](https://github.com/maloyan/manim-web/blob/b3cfee2bbd42b955a3cc8aeb54921f1a9c4693ab/package.json) |

<a id="ch-manimgl"></a>

### ManimGL

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/3b1b/manim |
| License | MIT |
| Phiên bản đã đọc | `fafa083a4fb274bba9cabde0b6e2f50ba6da0622` (commit 2026-09-09) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE.md, setup.cfg; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-09-09) |
| Nhận định | Bản Manim gốc của 3Blue1Brown, gói PyPI `manimgl` v1.7.2 (OpenGL), Python >=3.10; commit cuối 2026-09-09. Số commit có trailer Claude trong ghi chú cũ không kiểm được với clone nông. |
| Nguồn | [README.md](https://github.com/3b1b/manim/blob/fafa083a4fb274bba9cabde0b6e2f50ba6da0622/README.md) · [LICENSE.md](https://github.com/3b1b/manim/blob/fafa083a4fb274bba9cabde0b6e2f50ba6da0622/LICENSE.md) · [setup.cfg](https://github.com/3b1b/manim/blob/fafa083a4fb274bba9cabde0b6e2f50ba6da0622/setup.cfg) |

<a id="ch-manimgx"></a>

### ManimGX

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/academa-labs/manimgx |
| License | MIT (mã nguồn); wheel gộp thành phần bên thứ ba, bản native wheel GPL-3.0-or-later tổng thể do x264 |
| Phiên bản đã đọc | `1fb4dd7327bf5ed7d0c40d022c05cb816455ae1d` (commit 2026-10-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, LICENSE-THIRD-PARTY, pyproject.toml; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-10-23) |
| Nhận định | API tương thích Manim CE trên lõi Rust/wgpu, chạy cả trình duyệt; v0.1.1, Python >=3.13. Biểu thức license trong pyproject rất dài (MIT, GPL, LGPL, Apache, MPL...). |
| Nguồn | [README.md](https://github.com/academa-labs/manimgx/blob/1fb4dd7327bf5ed7d0c40d022c05cb816455ae1d/README.md) · [LICENSE](https://github.com/academa-labs/manimgx/blob/1fb4dd7327bf5ed7d0c40d022c05cb816455ae1d/LICENSE) · [LICENSE-THIRD-PARTY](https://github.com/academa-labs/manimgx/blob/1fb4dd7327bf5ed7d0c40d022c05cb816455ae1d/LICENSE-THIRD-PARTY) · [pyproject.toml](https://github.com/academa-labs/manimgx/blob/1fb4dd7327bf5ed7d0c40d022c05cb816455ae1d/pyproject.toml) |

<a id="ch-math-to-manim"></a>

### Math-To-Manim

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/HarleyCoops/Math-To-Manim |
| License | MIT |
| Phiên bản đã đọc | `0457f8c0f2e060aca6c8a15f3742f479495bed03` (commit 2026-11-22) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, pyproject.toml; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-22) |
| Nhận định | Chuyển văn bản/ảnh thành scene Manim bằng LLM; pyproject v2.0.0; README đang nổi bật một phim showcase kèm bài báo và file Lean (kết quả toán thuộc Lee Crossley, README nói rõ không phải chứng minh RH). |
| Nguồn | [README.md](https://github.com/HarleyCoops/Math-To-Manim/blob/0457f8c0f2e060aca6c8a15f3742f479495bed03/README.md) · [LICENSE](https://github.com/HarleyCoops/Math-To-Manim/blob/0457f8c0f2e060aca6c8a15f3742f479495bed03/LICENSE) · [pyproject.toml](https://github.com/HarleyCoops/Math-To-Manim/blob/0457f8c0f2e060aca6c8a15f3742f479495bed03/pyproject.toml) |

<a id="ch-motion-canvas"></a>

### Motion Canvas

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/motion-canvas/motion-canvas |
| License | MIT |
| Phiên bản đã đọc | `7b91435c301d530351dcf5ebb91dd139c002e405` (commit 2026-07-02) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, lerna.json; chưa chạy upstream |
| Bảo trì | low-activity (commit cuối 2026-07-02) |
| Nhận định | Thư viện TypeScript dùng generator để lập trình animation vector kèm editor xem trước live, đồng bộ voice-over; lerna v3.17.2. |
| Nguồn | [README.md](https://github.com/motion-canvas/motion-canvas/blob/7b91435c301d530351dcf5ebb91dd139c002e405/README.md) · [LICENSE](https://github.com/motion-canvas/motion-canvas/blob/7b91435c301d530351dcf5ebb91dd139c002e405/LICENSE) · [lerna.json](https://github.com/motion-canvas/motion-canvas/blob/7b91435c301d530351dcf5ebb91dd139c002e405/lerna.json) |

<a id="ch-motion-dev-animations-skill"></a>

### motion-dev-animations-skill

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/199-biotechnologies/motion-dev-animations-skill |
| License | MIT |
| Phiên bản đã đọc | `3feedfb4dba8adae40fc9a5f9a23e3dda2121205` (commit 2026-03-30) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE; chưa chạy upstream |
| Bảo trì | low-activity (commit cuối 2026-03-30) |
| Nhận định | Skill Claude Code tạo animation Motion.dev; badge README ghi Motion.dev v11 và SKILL.md đề ngày 2025-11, tức nhắm bản cũ; không CI. |
| Nguồn | [README.md](https://github.com/199-biotechnologies/motion-dev-animations-skill/blob/3feedfb4dba8adae40fc9a5f9a23e3dda2121205/README.md) · [LICENSE](https://github.com/199-biotechnologies/motion-dev-animations-skill/blob/3feedfb4dba8adae40fc9a5f9a23e3dda2121205/LICENSE) |

<a id="ch-motion-ex-framer-motion"></a>

### Motion (ex Framer Motion)

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/motiondivision/motion |
| License | MIT |
| Phiên bản đã đọc | `133051adce0f0b0bfb661f9f517dc2250ba3a288` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE.md, lerna.json; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-23) |
| Nhận định | Thư viện animation JS/React/Vue (Motion, trước là Framer Motion); lerna v14.14.0 (ghi chú cũ nêu v14.1.0, đã lỗi thời); README nêu `npx motion-ai` và MCP server mcp.motion.dev, Motion+ trả phí. |
| Nguồn | [README.md](https://github.com/motiondivision/motion/blob/133051adce0f0b0bfb661f9f517dc2250ba3a288/README.md) · [LICENSE.md](https://github.com/motiondivision/motion/blob/133051adce0f0b0bfb661f9f517dc2250ba3a288/LICENSE.md) · [lerna.json](https://github.com/motiondivision/motion/blob/133051adce0f0b0bfb661f9f517dc2250ba3a288/lerna.json) |

<a id="ch-motion-graphics-skills"></a>

### motion-graphics-skills

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/charlie947/motion-graphics-skills |
| License | MIT |
| Phiên bản đã đọc | `229022ebca76972e119e36ada23a1648d51665ab` (commit 2026-10-11) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-10-11) |
| Nhận định | Gói 15 skill motion graphics cho Claude Code (animated-chart, apple-launch-film, reel-export...), không có CI. |
| Nguồn | [README.md](https://github.com/charlie947/motion-graphics-skills/blob/229022ebca76972e119e36ada23a1648d51665ab/README.md) · [LICENSE](https://github.com/charlie947/motion-graphics-skills/blob/229022ebca76972e119e36ada23a1648d51665ab/LICENSE) |

<a id="ch-motion-primitives"></a>

### Motion Primitives

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/ibelick/motion-primitives |
| License | MIT |
| Phiên bản đã đọc | `120f64f6ca60348e251f929e9c81f11ccbe45eda` (commit 2026-09-28) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENCE.md, package.json; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-09-28) |
| Nhận định | Bộ component animation xây trên Motion và Tailwind; README tự nhận beta; package.json phụ thuộc motion ^11.12.0 (cũ hơn Motion hiện hành). |
| Nguồn | [README.md](https://github.com/ibelick/motion-primitives/blob/120f64f6ca60348e251f929e9c81f11ccbe45eda/README.md) · [LICENCE.md](https://github.com/ibelick/motion-primitives/blob/120f64f6ca60348e251f929e9c81f11ccbe45eda/LICENCE.md) · [package.json](https://github.com/ibelick/motion-primitives/blob/120f64f6ca60348e251f929e9c81f11ccbe45eda/package.json) |

<a id="ch-motionmaxxing"></a>

### motionmaxxing

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/Tejashmakwana/motionmaxxing |
| License | Apache-2.0 |
| Phiên bản đã đọc | `8c8ec0f2a6f6c9a0da15cd24f7b1298ab298368c` (commit 2026-10-06) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, NOTICE; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-10-06) |
| Nhận định | Skill director/critic cho motion graphics; library/moments.jsonl có 717 dòng (ghi chú cũ 716, gần khớp); repo clone nông chỉ thấy 1 commit. |
| Nguồn | [README.md](https://github.com/Tejashmakwana/motionmaxxing/blob/8c8ec0f2a6f6c9a0da15cd24f7b1298ab298368c/README.md) · [LICENSE](https://github.com/Tejashmakwana/motionmaxxing/blob/8c8ec0f2a6f6c9a0da15cd24f7b1298ab298368c/LICENSE) · [NOTICE](https://github.com/Tejashmakwana/motionmaxxing/blob/8c8ec0f2a6f6c9a0da15cd24f7b1298ab298368c/NOTICE) |

<a id="ch-openfilm"></a>

### OpenFilm

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/openfilm/openfilm |
| License | MIT |
| Phiên bản đã đọc | `327ef4c86ceab07122a145c0d6d984045af7c295` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, package.json; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-23) |
| Nhận định | Agent video mã nguồn mở; SECURITY.md xác nhận Studio chỉ lắng nghe 127.0.0.1 và dùng key sinh lúc khởi động; có nhiều README bản dịch và 5 workflow (agents, ci, desktop, release, test-os). |
| Nguồn | [README.md](https://github.com/openfilm/openfilm/blob/327ef4c86ceab07122a145c0d6d984045af7c295/README.md) · [LICENSE](https://github.com/openfilm/openfilm/blob/327ef4c86ceab07122a145c0d6d984045af7c295/LICENSE) · [package.json](https://github.com/openfilm/openfilm/blob/327ef4c86ceab07122a145c0d6d984045af7c295/package.json) |

<a id="ch-product-launch-motion"></a>

### product-launch-motion

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/AbubakrChan/product-launch-motion |
| License | MIT |
| Phiên bản đã đọc | `edbfb105382f21507bad895d8b5f6e0faa67487c` (commit 2026-10-21) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, NOTICE; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-10-21) |
| Nhận định | Một skill tạo video launch từ URL (HyperFrames/Remotion theo ghi chú cũ); NOTICE nói MIT chỉ phủ mã/tài liệu tác giả, không phủ phim mẫu của Cheerful và logo thương hiệu; README có quảng cáo dịch vụ launchvideos.app. |
| Nguồn | [README.md](https://github.com/AbubakrChan/product-launch-motion/blob/edbfb105382f21507bad895d8b5f6e0faa67487c/README.md) · [LICENSE](https://github.com/AbubakrChan/product-launch-motion/blob/edbfb105382f21507bad895d8b5f6e0faa67487c/LICENSE) · [NOTICE](https://github.com/AbubakrChan/product-launch-motion/blob/edbfb105382f21507bad895d8b5f6e0faa67487c/NOTICE) |

<a id="ch-ranim"></a>

### ranim

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/AzurIce/ranim |
| License | MIT |
| Phiên bản đã đọc | `8d5d54981bf148377b2c3334b1889cce2caa4d50` (commit 2026-11-17) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, Cargo.toml; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-17) |
| Nhận định | Engine animation Rust/wgpu với API Rust; workspace v0.2.1 (Cargo.toml). |
| Nguồn | [README.md](https://github.com/AzurIce/ranim/blob/8d5d54981bf148377b2c3334b1889cce2caa4d50/README.md) · [LICENSE](https://github.com/AzurIce/ranim/blob/8d5d54981bf148377b2c3334b1889cce2caa4d50/LICENSE) · [Cargo.toml](https://github.com/AzurIce/ranim/blob/8d5d54981bf148377b2c3334b1889cce2caa4d50/Cargo.toml) |

<a id="ch-react-bits"></a>

### React Bits

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/DavidHDev/react-bits |
| License | MIT + Commons Clause |
| Phiên bản đã đọc | `424f86f38cc9581653c6d3c4e241a5fff2b91b16` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE.md, package.json; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-23) |
| Nhận định | 215+ component React có animation; LICENSE.md mở rộng Commons Clause cho cả công cụ (Background Studio, Texture Lab...) và thư viện âm thanh: dùng thương mại trong sản phẩm được, cấm bán/chia sẻ lại component, kể cả bản port. |
| Nguồn | [README.md](https://github.com/DavidHDev/react-bits/blob/424f86f38cc9581653c6d3c4e241a5fff2b91b16/README.md) · [LICENSE.md](https://github.com/DavidHDev/react-bits/blob/424f86f38cc9581653c6d3c4e241a5fff2b91b16/LICENSE.md) · [package.json](https://github.com/DavidHDev/react-bits/blob/424f86f38cc9581653c6d3c4e241a5fff2b91b16/package.json) |

<a id="ch-react-three-fiber"></a>

### react-three-fiber

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/pmndrs/react-three-fiber |
| License | MIT |
| Phiên bản đã đọc | `d74622ea8ed717f7212d7e19d65ff3e325508389` (commit 2026-10-14) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc readme.md, LICENSE, packages/fiber/package.json; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-10-14) |
| Nhận định | Renderer React cho three.js; @react-three/fiber v9.8.1; workflow docs và test. |
| Nguồn | [readme.md](https://github.com/pmndrs/react-three-fiber/blob/d74622ea8ed717f7212d7e19d65ff3e325508389/readme.md) · [LICENSE](https://github.com/pmndrs/react-three-fiber/blob/d74622ea8ed717f7212d7e19d65ff3e325508389/LICENSE) · [package.json](https://github.com/pmndrs/react-three-fiber/blob/d74622ea8ed717f7212d7e19d65ff3e325508389/packages/fiber/package.json) |

<a id="ch-revideo"></a>

### Revideo

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/redotvideo/revideo |
| License | MIT |
| Phiên bản đã đọc | `b5de67a009a55aa2768a1e178b0446b2479a0b4e` (commit 2026-07-15) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, lerna.json; chưa chạy upstream |
| Bảo trì | low-activity (commit cuối 2026-07-15) |
| Nhận định | Engine render video bằng TypeScript, API render headless; lerna v0.11.0; LICENSE vẫn ghi bản quyền motion-canvas 2022 (đúng với quan hệ fork); commit cuối 2026-07-15. |
| Nguồn | [README.md](https://github.com/redotvideo/revideo/blob/b5de67a009a55aa2768a1e178b0446b2479a0b4e/README.md) · [LICENSE](https://github.com/redotvideo/revideo/blob/b5de67a009a55aa2768a1e178b0446b2479a0b4e/LICENSE) · [lerna.json](https://github.com/redotvideo/revideo/blob/b5de67a009a55aa2768a1e178b0446b2479a0b4e/lerna.json) |

<a id="ch-srt-whiteboard-animation"></a>

### srt-whiteboard-animation

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/geeklee/srt-whiteboard-animation |
| License | MIT |
| Phiên bản đã đọc | `696a7243c0e6ffb6827676e539c2ca5ebae2bf6b` (commit 2026-07-28) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE; chưa chạy upstream |
| Bảo trì | low-activity (commit cuối 2026-07-28) |
| Nhận định | Skill chuyển phụ đề SRT thành video vẽ bảng trắng (README tiếng Trung), thuật toán lưới vẽ mà whiteboard-animation-vi vendor lại; commit cuối 2026-07-28. |
| Nguồn | [README.md](https://github.com/geeklee/srt-whiteboard-animation/blob/696a7243c0e6ffb6827676e539c2ca5ebae2bf6b/README.md) · [LICENSE](https://github.com/geeklee/srt-whiteboard-animation/blob/696a7243c0e6ffb6827676e539c2ca5ebae2bf6b/LICENSE) |

<a id="ch-tone-js"></a>

### Tone.js

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/Tonejs/Tone.js |
| License | MIT |
| Phiên bản đã đọc | `b48d2990b92e8c1068ea912a43dd5fd3ac6f64c3` (commit 2026-11-20) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE.md, package.json; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-20) |
| Nhận định | Framework Web Audio cho nhạc tương tác; npm v15.5.73. |
| Nguồn | [README.md](https://github.com/Tonejs/Tone.js/blob/b48d2990b92e8c1068ea912a43dd5fd3ac6f64c3/README.md) · [LICENSE.md](https://github.com/Tonejs/Tone.js/blob/b48d2990b92e8c1068ea912a43dd5fd3ac6f64c3/LICENSE.md) · [package.json](https://github.com/Tonejs/Tone.js/blob/b48d2990b92e8c1068ea912a43dd5fd3ac6f64c3/package.json) |

<a id="ch-video-shotcraft"></a>

### video-shotcraft

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/Vincentwei1021/video-shotcraft |
| License | Apache-2.0 (Remotion dùng license riêng) |
| Phiên bản đã đọc | `59f3e9b9e936ff2bce0e18446226d770a3f2f61f` (commit 2026-11-21) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, package.json; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-21) |
| Nhận định | Skill video launch dùng Remotion; README tự ghi license Remotion riêng (miễn phí cho cá nhân/công ty nhỏ) và không liên kết với các thương hiệu nhắc tới; có 4 workflow (contact-sheet-tests, deploy-pages, pr-checks, showcase-publish). |
| Nguồn | [README.md](https://github.com/Vincentwei1021/video-shotcraft/blob/59f3e9b9e936ff2bce0e18446226d770a3f2f61f/README.md) · [LICENSE](https://github.com/Vincentwei1021/video-shotcraft/blob/59f3e9b9e936ff2bce0e18446226d770a3f2f61f/LICENSE) · [package.json](https://github.com/Vincentwei1021/video-shotcraft/blob/59f3e9b9e936ff2bce0e18446226d770a3f2f61f/package.json) |

<a id="ch-wavesurfer-js"></a>

### wavesurfer.js

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/katspaugh/wavesurfer.js |
| License | BSD-3-Clause |
| Phiên bản đã đọc | `eef9057e391698370e1a58788646432a562d63a5` (commit 2026-11-12) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, package.json; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-12) |
| Nhận định | Thư viện waveform audio; npm v8.1.0; có AI_OVERVIEW.md và AGENTS.md. |
| Nguồn | [README.md](https://github.com/katspaugh/wavesurfer.js/blob/eef9057e391698370e1a58788646432a562d63a5/README.md) · [LICENSE](https://github.com/katspaugh/wavesurfer.js/blob/eef9057e391698370e1a58788646432a562d63a5/LICENSE) · [package.json](https://github.com/katspaugh/wavesurfer.js/blob/eef9057e391698370e1a58788646432a562d63a5/package.json) |

<a id="ch-wcag-motion-prefers-reduced-motion"></a>

### WCAG motion + prefers-reduced-motion

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://www.w3.org/TR/mediaqueries-5/ |
| License | W3C Document License (trang ghi quy tắc giấy phép tài liệu cho phép) |
| Phiên bản đã đọc | W3C Working Draft 19/02/2026 (không có SHA) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc trang Media Queries Level 5; chưa mở WCAG 2.2 |
| Bảo trì | unknown (bản nháp đang phát triển) |
| Nhận định | Xác nhận media feature `prefers-reduced-motion` ở §12.1 của Media Queries 5 (bản nháp, chưa là khuyến nghị). Nội dung 3 tiêu chí WCAG **(chưa xác minh)** trong lần kiểm này. |
| Nguồn | [Media Queries 5](https://www.w3.org/TR/mediaqueries-5/) |

<a id="ch-whiteboard-animation-vi"></a>

### whiteboard-animation-vi

| Thuộc tính | Giá trị |
|---|---|
| Repo / URL | https://github.com/letuandat131/whiteboard-animation-vi |
| License | CC0-1.0 (chỉ phủ mã gốc) |
| Phiên bản đã đọc | `7c750e629819fc53d8de76cd8c13b2d78e7b4f41` (commit 2026-11-14) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc README.md, LICENSE, THIRD_PARTY_NOTICES.md; chưa chạy upstream |
| Bảo trì | active (commit cuối 2026-11-14) |
| Nhận định | Ảnh tĩnh thành video vẽ bảng trắng với app Gradio cục bộ; README ghim revision model ISNet, CC0 không phủ ảnh tay, artwork demo, model weights; ISNet vendor là Apache-2.0. |
| Nguồn | [README.md](https://github.com/letuandat131/whiteboard-animation-vi/blob/7c750e629819fc53d8de76cd8c13b2d78e7b4f41/README.md) · [LICENSE](https://github.com/letuandat131/whiteboard-animation-vi/blob/7c750e629819fc53d8de76cd8c13b2d78e7b4f41/LICENSE) · [THIRD_PARTY_NOTICES.md](https://github.com/letuandat131/whiteboard-animation-vi/blob/7c750e629819fc53d8de76cd8c13b2d78e7b4f41/THIRD_PARTY_NOTICES.md) |

<a id="bo-sung-material-3-motion-2026-11-23"></a>

### Material 3 Motion — đối chiếu nguồn chính thức 23/11/2026

Tài liệu Android Compose chính thức mô tả hai scheme standard và expressive, mỗi scheme có spec spatial/effects ở fast/default/slow. Đây là bằng chứng API Compose, không xác nhận giá trị token web hay mọi nền tảng; trang m3.material.io vẫn không đọc được nội dung qua công cụ.

Nguồn: [https://developer.android.com/reference/kotlin/androidx/compose/material3/MotionScheme](https://developer.android.com/reference/kotlin/androidx/compose/material3/MotionScheme).

<a id="nt-2026-11-23"></a>

## Nâng trần theo khoảng trống — 23/11/2026

Phần này có các hồ sơ mới của đợt nâng trần: mười trinh sát tìm trên internet và GitHub những mảng mà chuyên mục còn thiếu hoặc chỉ có hồ sơ cũ, rồi mỗi repo được clone nông tại một commit cố định, đọc LICENSE, README, ít nhất một file triển khai thật và CI nếu có; không cài hay chạy mã upstream. Mô tả của trinh sát nhiều chỗ sai so với mã thật, và các chỗ đó được sửa ngay trong từng hồ sơ. Số sao lấy sau bằng GitHub search API nên có thể để trống.

<a id="nt-gaussian-splat-lite"></a>

### Gaussian-Splat-Lite

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite |
| License | Apache-2.0 (kèm mã dẫn xuất MIT từ SparkJS và PlayCanvas) |
| Phiên bản đã đọc | `7152a7ffa98e58a886df355045cd7d5f83163e9f` (commit 2026-11-24) |
| Kiểm chứng | 2026-11-23; code-read; đã đọc README.md, GaussianSplatRenderer.js, test/utils.test.js, docs/StochasticRendering.md, package.json, ci.yml; chưa chạy upstream |
| Khoảng trống lấp | Dựng 3D / WebGPU (3DGS cho Three.js) |
| Cơ chế đáng học | - `src/rendering/GaussianSplatRenderer.js`: lớp trung tâm dùng `SplatWorker`, `SortCenterCache`, `SplatAccumulator`, chọn backend WebGPU hoặc WebGL qua `backend.js`; từ chối camera không hỗ trợ trừ ArrayCamera của WebXR.<br>- `docs/StochasticRendering.md`: bật `splatRenderer.stochastic`, vẽ không blend có depth test rồi khử nhiễu bằng `NeuralDenoiseNode` (WebGPU) hoặc pass cho WebGL.<br>- `package.json`/CI: `release:check` build WASM, kiểm WebP, dựng site và kiểm gói npm. |
| Tiêu chí và cách kiểm | CI `ci.yml`: `npm audit --audit-level=high`, `npm run release:check`, `cargo test --workspace --locked`, `cargo clippy -D warnings`, `cargo fmt --check`, nối decoder C với Rust WASM. `test/utils.test.js` chỉ kiểm chuyển đổi half-float; không thấy test ảnh hoặc benchmark hiệu năng. Kiểm bằng máy cho phần giải mã/Rust, không cho phần render. |
| Giới hạn và rủi ro | Apache-2.0; NOTICE và THIRD_PARTY_LICENSES.md nêu mã dẫn xuất từ SparkJS (MIT, World Labs) và PlayCanvas/SuperSplat (MIT), cần giữ thông báo khi nhúng. Bộ khử nhiễu neural đánh dấu thử nghiệm. Phụ thuộc Three.js bản rất mới và WebGPU. Commit mới nhất ghi 2026-11-24 theo git (có thể lệch múi giờ so với ngày kiểm). Tuyên bố hiệu năng cao **(chưa xác minh)**, chưa chạy benchmark. |
| So với | three.js, react-three-fiber, 3D Gaussian Splatting gốc (graphdeco-gaussian-splatting) |
| Nguồn | [README.md](https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite/blob/7152a7ffa98e58a886df355045cd7d5f83163e9f/README.md) · [LICENSE](https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite/blob/7152a7ffa98e58a886df355045cd7d5f83163e9f/LICENSE) · [NOTICE](https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite/blob/7152a7ffa98e58a886df355045cd7d5f83163e9f/NOTICE) · [THIRD_PARTY_LICENSES.md](https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite/blob/7152a7ffa98e58a886df355045cd7d5f83163e9f/THIRD_PARTY_LICENSES.md) · [package.json](https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite/blob/7152a7ffa98e58a886df355045cd7d5f83163e9f/package.json) · [GaussianSplatRenderer.js](https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite/blob/7152a7ffa98e58a886df355045cd7d5f83163e9f/src/rendering/GaussianSplatRenderer.js) · [utils.test.js](https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite/blob/7152a7ffa98e58a886df355045cd7d5f83163e9f/test/utils.test.js) · [StochasticRendering.md](https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite/blob/7152a7ffa98e58a886df355045cd7d5f83163e9f/docs/StochasticRendering.md) · [ci.yml](https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite/blob/7152a7ffa98e58a886df355045cd7d5f83163e9f/.github/workflows/ci.yml) |

<a id="nt-scena"></a>

### scena

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/johannesPettersson80/scena |
| License | MIT OR Apache-2.0 (hai file LICENSE-MIT và LICENSE-APACHE) |
| Phiên bản đã đọc | `58434c812d33a1a20dd4c85529d0d21daaac172e` (commit 2026-11-20) |
| Kiểm chứng | 2026-11-23; code-read; đã đọc LICENSE-MIT, LICENSE-APACHE, Cargo.toml, README.md, .github/workflows/ci.yml, src/reference_image.rs, tests/q01_waterbottle_cpu_reference.rs; chưa chạy upstream |
| Khoảng trống lấp | Kiểm thử render và hồi quy hình (headless, so ảnh tham chiếu) |
| Cơ chế đáng học | - Thư viện Rust cho scene graph, tải glTF/GLB, camera, ánh sáng, vật liệu, picking, render headless CPU và GPU (WebGPU/WebGL2); có CLI `scena photo render model.glb`.<br>- `src/reference_image.rs`: `ReferenceImage` RGBA8 với `regress` và `regress_with_tolerance` (ngưỡng `max_abs_diff` và `max_mismatched_pixels`), báo cáo số điểm ảnh lệch.<br>- `tests/q01_waterbottle_cpu_reference.rs`: so render CPU 256x256 tất định với ảnh tham chiếu có SHA-256, dung sai RGB Chebyshev 4, tỷ lệ trong dung sai tối thiểu 0.995, RMSE tối đa 2.0, và thử các ảnh sai có chủ đích; thừa nhận ảnh tham chiếu do chính scena sinh nên chỉ chứng minh tính tất định, nên neo thêm ảnh Blender Cycles làm tham chiếu độc lập. |
| Tiêu chí và cách kiểm | `ci.yml` job Linux chạy fmt, clippy `-D warnings`, `cargo test`, các test release/platform, kiểm gói cài đặt cho agent và `xtask claim-audit` trên Vulkan phần mềm (lavapipe). Kiểm bằng máy ở upstream; mình chưa chạy. Có workflow riêng cho GPU phần cứng (chưa mở). |
| Giới hạn và rủi ro | License kép MIT hoặc Apache-2.0 đủ file, trinh sát ghi NOASSERTION là sai. Dự án trẻ (một nhà phát triển, phiên bản 1.12.0 trong Cargo.toml), nên tuyên bố về độ chính xác render cần kiểm riêng. Trinh sát nhắc "hình/âm": mình không thấy phần kiểm thử âm thanh trong các file đã đọc (chưa xác minh toàn repo). Kết quả pixel phụ thuộc driver phần mềm. |
| So với | three-js, react-three-fiber, pixelmatch |
| Nguồn | [LICENSE-MIT](https://github.com/johannesPettersson80/scena/blob/58434c812d33a1a20dd4c85529d0d21daaac172e/LICENSE-MIT) · [LICENSE-APACHE](https://github.com/johannesPettersson80/scena/blob/58434c812d33a1a20dd4c85529d0d21daaac172e/LICENSE-APACHE) · [Cargo.toml](https://github.com/johannesPettersson80/scena/blob/58434c812d33a1a20dd4c85529d0d21daaac172e/Cargo.toml) · [README.md](https://github.com/johannesPettersson80/scena/blob/58434c812d33a1a20dd4c85529d0d21daaac172e/README.md) · [ci.yml](https://github.com/johannesPettersson80/scena/blob/58434c812d33a1a20dd4c85529d0d21daaac172e/.github/workflows/ci.yml) · [reference_image.rs](https://github.com/johannesPettersson80/scena/blob/58434c812d33a1a20dd4c85529d0d21daaac172e/src/reference_image.rs) · [q01_waterbottle_cpu_reference.rs](https://github.com/johannesPettersson80/scena/blob/58434c812d33a1a20dd4c85529d0d21daaac172e/tests/q01_waterbottle_cpu_reference.rs) |

<a id="n2-2026-11-24"></a>

## Nâng trần đợt hai — 23/11/2026

Hồ sơ lập trong đợt nâng trần thứ hai: đọc mã hoặc tài liệu tại commit cố định, chưa chạy upstream; mô tả của trinh sát sai ở nhiều repo nên điều ghi ở đây là điều đã đọc.

<a id="n2-motionspec"></a>

### MotionSpec

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/MasterPlayspots/motionspec |
| License | MIT |
| Phiên bản đã đọc | `babd63e2e50017494cccf279ffebb477451d0683` (commit 2026-11-21) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, LICENSE, package.json, CONFORMANCE.md, .github/workflows/ci.yml, src/audit/audit.js; chưa chạy upstream |
| Khoảng trống lấp | Animation có accessibility: biên dịch spec thành GSAP và CSS có reduced-motion, kiểm tĩnh CSS (WCAG 2.2.2 và 2.3.3) |
| Cơ chế đáng học | - src/audit/audit.js tải HTML và stylesheet rồi quét văn bản CSS bằng bộ tách tự viết (không headless browser): hoạt ảnh không được che bởi prefers-reduced-motion (tính theo cascade, cần thắng cascade hoặc !important), thuộc tính animate ngoài transform/opacity, animation infinite không có đường tạm dừng, marquee hoặc tự chạy trên 5 giây.<br>- Quy tắc chính xác: chuyển động chỉ đổi màu, độ mờ không tính; chỉ báo loading được xếp preload-candidate; trang không có CSS motion trả status not-measurable thay vì điểm đẹp; chuyển động chạy bằng JS (GSAP, three.js, Lottie...) chặn huy hiệu reduced-motion-safe.<br>- Biên dịch spec JSON qua Trust Boundary (danh mục 40 primitive, catalog.lock.json) thành mã tất định, test golden từng byte và CONFORMANCE.md mô tả tập kiểm chuẩn. |
| Tiêu chí và cách kiểm | CI: ma trận Node 18/20/22, ngưỡng coverage 90/90/75 cho src, kiểm khóa danh mục (SemVer), npm audit chặn phụ thuộc runtime, SBOM và license-check, e2e Playwright. Số liệu 376 test và 97 phần trăm coverage chỉ là tuyên bố trong README (chưa xác minh bằng chạy). |
| Giới hạn và rủi ro | Trinh sát mô tả đúng nhưng thiếu: repo vừa là trình biên dịch animation vừa là bộ kiểm; kết quả là ứng viên cần người xem lại, README tự nói quét sạch không phải chứng nhận WCAG. Kiểm chạy cục bộ lấy URL bằng fetch theo chuyển hướng; trong audit.js chưa thấy chặn địa chỉ nội bộ (chính sách URL công khai chỉ được README nêu cho endpoint hosted; chưa xác minh toàn mã), cần cẩn thận khi cho agent cấp URL. Có telemetry cục bộ JSONL gitignore (router) và endpoint hosted api.motionspec.dev do tác giả vận hành. Thương mại: gói thuê bao đã ngừng bán, còn báo cáo trả phí 9 USD. License MIT; 2 sao. |
| So với | axe-core, WCAG motion + prefers-reduced-motion |
| Nguồn | [README.md](https://github.com/MasterPlayspots/motionspec/blob/babd63e2e50017494cccf279ffebb477451d0683/README.md) · [LICENSE](https://github.com/MasterPlayspots/motionspec/blob/babd63e2e50017494cccf279ffebb477451d0683/LICENSE) · [package.json](https://github.com/MasterPlayspots/motionspec/blob/babd63e2e50017494cccf279ffebb477451d0683/package.json) · [CONFORMANCE.md](https://github.com/MasterPlayspots/motionspec/blob/babd63e2e50017494cccf279ffebb477451d0683/CONFORMANCE.md) · [ci.yml](https://github.com/MasterPlayspots/motionspec/blob/babd63e2e50017494cccf279ffebb477451d0683/.github/workflows/ci.yml) · [audit.js](https://github.com/MasterPlayspots/motionspec/blob/babd63e2e50017494cccf279ffebb477451d0683/src/audit/audit.js) · [telemetry.js](https://github.com/MasterPlayspots/motionspec/blob/babd63e2e50017494cccf279ffebb477451d0683/src/router/telemetry.js) · [register-tools.js](https://github.com/MasterPlayspots/motionspec/blob/babd63e2e50017494cccf279ffebb477451d0683/src/mcp/register-tools.js) |

<a id="n2-motion-reduction-auditor"></a>

### Motion Reduction Auditor

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/edilec/motion-reduction-auditor |
| License | MIT |
| Phiên bản đã đọc | `b91f31a7795891c75855b4387c8f523b34108881` (commit 2026-09-26) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, LICENSE, package.json, src/checks.mjs; chưa chạy upstream |
| Khoảng trống lấp | Kiểm đường reduced-motion của hoạt ảnh, báo rõ khi bằng chứng không đủ |
| Cơ chế đáng học | - Đầu vào là hai file JSON: bản capture (kiểm kê hoạt ảnh do người dùng xuất, kèm điều đã tìm thấy dưới prefers-reduced-motion và có điều khiển tạm dừng không) và tài liệu rules (vai trò, trần thời lượng/lặp được phép, phương án tĩnh chấp nhận).<br>- src/checks.mjs kiểm theo thứ tự cố định: bản ghi đọc được, rules định nghĩa vai trò, capture nói rõ đã xem reduced-motion, rồi mới so trần; infinite được coi là vô hạn chứ không phải số lớn.<br>- Trạng thái undetermined (exit 2) tách biệt khỏi pass (0) và fail (1): export chưa xem nghĩa là chưa chứng minh gì. |
| Tiêu chí và cách kiểm | Mã thoát 0/1/2 làm cổng CI; scripts npm check chạy lint, test và ba ví dụ clean, failing, undetermined. Test node:test trong 12 file (hơn 150 ca theo đếm test( ), README nói test ép các ràng buộc phi mục tiêu như không dùng mạng (chưa xác minh bằng chạy). |
| Giới hạn và rủi ro | Trinh sát gợi ý như linter dò CSS nhưng thực tế không đọc CSS: README nói rõ không mở trình duyệt, không phân tích cascade, chỉ kiểm bản JSON kiểm kê do công cụ khác xuất, và không xác nhận khai báo có hiệu lực. Không có workflow CI trong repo, 0 sao, bản 0.1.0, nên dùng làm ý tưởng thiết kế hơn là phụ thuộc. License MIT; cần Node từ 22. |
| So với | WCAG motion + prefers-reduced-motion, axe-core |
| Nguồn | [README.md](https://github.com/edilec/motion-reduction-auditor/blob/b91f31a7795891c75855b4387c8f523b34108881/README.md) · [LICENSE](https://github.com/edilec/motion-reduction-auditor/blob/b91f31a7795891c75855b4387c8f523b34108881/LICENSE) · [package.json](https://github.com/edilec/motion-reduction-auditor/blob/b91f31a7795891c75855b4387c8f523b34108881/package.json) · [checks.mjs](https://github.com/edilec/motion-reduction-auditor/blob/b91f31a7795891c75855b4387c8f523b34108881/src/checks.mjs) |

<a id="n2-dojo-video-engine"></a>

### Dojo Video Engine

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/PansaLegrand/dojo-video-engine |
| License | MIT |
| Phiên bản đã đọc | `3e859ec742efbce33c4913d482f54b545b984b08` (commit 2026-11-22) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, LICENSE, AGENTS.md, package.json, packages/export/package.json, scripts/check-determinism.mjs; chưa chạy upstream |
| Khoảng trống lấp | Trình dựng video trong trình duyệt (WebCodecs, tất định): Scene JSON, xem trước từng khung, xuất MP4 |
| Cơ chế đáng học | - Scene JSON/TypeScript (packages/schema, authoring, core) đánh giá từng khung và vẽ bằng Canvas2D; xuất MP4 trong trình duyệt bằng WebCodecs qua mediabunny 1.50.3 (packages/export).<br>- scripts/check-determinism.mjs quét các gói trong đường render và cấm Math.random, Date.now, new Date, performance.now (chỉ ngoại lệ có lý do cho player và export) để cùng (scene, khung) ra cùng điểm ảnh.<br>- fixtures/goldens lưu PNG vàng cho từng ca; CI chạy cổng release:full trên macOS, rồi cross-browser và verify:clean trên Ubuntu, có bước kiểm media độc lập bằng FFmpeg và ffprobe; packages/agent-tools cấp API kiểm tra, lệnh và bằng chứng cho agent, không có vòng lặp mô hình. |
| Tiêu chí và cách kiểm | Test bằng vitest cho từng gói, băm điểm ảnh vàng trên Chromium ghim bởi Playwright, dung sai kiểm media khai trong scripts/verify-media-content.mjs (chênh 1 khung, gain 0,75 dB; mới dò dòng cấu hình, chưa đọc trọn). Có fuzz scene, kiểm hợp đồng gói và di trú scene. Tính tất định xuyên trình duyệt chưa tự chạy (chưa xác minh). |
| Giới hạn và rủi ro | Mô tả trinh sát đúng. Cần trình duyệt có WebCodecs (kiểm tồn tại VideoEncoder, báo lỗi nếu thiếu). Đây là nền của sản phẩm thương mại DojoClip và Dojo Video Agent; engine không gồm editor, đăng nhập, thanh toán. 17 gói đều MIT; phiên bản công bố 1.2.3. CI dùng runner macos-26 (chi phí, tính sẵn có). Nhiều tuyên bố demo trong README là nội dung quảng bá (chưa xác minh). |
| So với | Remotion, Revideo, Mediabunny |
| Nguồn | [README.md](https://github.com/PansaLegrand/dojo-video-engine/blob/3e859ec742efbce33c4913d482f54b545b984b08/README.md) · [LICENSE](https://github.com/PansaLegrand/dojo-video-engine/blob/3e859ec742efbce33c4913d482f54b545b984b08/LICENSE) · [AGENTS.md](https://github.com/PansaLegrand/dojo-video-engine/blob/3e859ec742efbce33c4913d482f54b545b984b08/AGENTS.md) · [package.json](https://github.com/PansaLegrand/dojo-video-engine/blob/3e859ec742efbce33c4913d482f54b545b984b08/package.json) · [package.json](https://github.com/PansaLegrand/dojo-video-engine/blob/3e859ec742efbce33c4913d482f54b545b984b08/packages/export/package.json) · [check-determinism.mjs](https://github.com/PansaLegrand/dojo-video-engine/blob/3e859ec742efbce33c4913d482f54b545b984b08/scripts/check-determinism.mjs) · [ci.yml](https://github.com/PansaLegrand/dojo-video-engine/blob/3e859ec742efbce33c4913d482f54b545b984b08/.github/workflows/ci.yml) |

<a id="n2-tscaps"></a>

### Tscaps

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/francozanardi/tscaps |
| License | AGPL-3.0 (apps/studio và gốc); MIT (packages/engine, presets, skills); CC0 (apps/studio/public/sounds) |
| Phiên bản đã đọc | `6c4023fb4ce3b53f3a496ae3cfcc0f8abd6f02a1` (commit 2026-11-21) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, LICENSE, apps/studio/LICENSE, packages/engine/LICENSE, packages/engine/package.json, packages/engine/docs/RENDERING_INTERNALS.md; chưa chạy upstream |
| Khoảng trống lấp | Trình dựng video trong trình duyệt (WebCodecs): phụ đề động là HTML và CSS, agent chỉnh qua MCP |
| Cơ chế đáng học | - packages/engine vẽ phụ đề bằng CSS: mỗi khung, dựng HTML phụ đề, bọc trong SVG foreignObject, giải mã thành ảnh rồi vẽ lên canvas 2D (có sprite sheet), mã hóa bằng mediabunny/WebCodecs; Whisper chạy trên máy (transformers.js, WebGPU hoặc WASM).<br>- apps/studio/mcp là máy chủ MCP cho Claude Code, Codex: PathPolicy.ts chỉ cho đọc/ghi trong thư mục làm việc và root người dùng thêm, theo liên kết trước khi kiểm; agent xem khung hình do chính export vẽ ra để tự kiểm.<br>- Văn bản làm neo: mỗi từ giữ thời điểm, cắt khoảng lặng và đặt âm thanh theo từ. |
| Tiêu chí và cách kiểm | CI verify.yml: typecheck và lint engine và web, test đơn vị engine và web (cần Playwright Chromium và Firefox vì có test CSS và blend thật), build, E2E. Không có kiểm tính tất định xuyên trình duyệt: tài liệu nói thẳng Firefox, Safari render foreignObject khác Chromium. |
| Giới hạn và rủi ro | License hỗn hợp, cần đọc theo thư mục: ứng dụng editor AGPL-3.0 (nghĩa vụ mã nguồn cả khi chạy thành dịch vụ mạng), engine, presets, skills MIT; nhúng engine thì được MIT. README nói repo không có telemetry: mã xác nhận (core/telemetry có hàng chục reporter nhưng bootTelemetry trả NoopTelemetry); bản tscaps.io/local do tác giả host có gửi sự kiện ẩn danh, không thuộc repo. Whisper tải mô hình từ Hugging Face Hub lần đầu (khoảng 75 MB). Pre-1.0, API engine có thể đổi. |
| So với | HyperFrames, html-video, Remotion |
| Nguồn | [README.md](https://github.com/francozanardi/tscaps/blob/6c4023fb4ce3b53f3a496ae3cfcc0f8abd6f02a1/README.md) · [LICENSE](https://github.com/francozanardi/tscaps/blob/6c4023fb4ce3b53f3a496ae3cfcc0f8abd6f02a1/LICENSE) · [LICENSE](https://github.com/francozanardi/tscaps/blob/6c4023fb4ce3b53f3a496ae3cfcc0f8abd6f02a1/apps/studio/LICENSE) · [LICENSE](https://github.com/francozanardi/tscaps/blob/6c4023fb4ce3b53f3a496ae3cfcc0f8abd6f02a1/packages/engine/LICENSE) · [package.json](https://github.com/francozanardi/tscaps/blob/6c4023fb4ce3b53f3a496ae3cfcc0f8abd6f02a1/packages/engine/package.json) · [RENDERING_INTERNALS.md](https://github.com/francozanardi/tscaps/blob/6c4023fb4ce3b53f3a496ae3cfcc0f8abd6f02a1/packages/engine/docs/RENDERING_INTERNALS.md) · [PathPolicy.ts](https://github.com/francozanardi/tscaps/blob/6c4023fb4ce3b53f3a496ae3cfcc0f8abd6f02a1/apps/studio/mcp/services/PathPolicy.ts) · [NoopTelemetry.ts](https://github.com/francozanardi/tscaps/blob/6c4023fb4ce3b53f3a496ae3cfcc0f8abd6f02a1/apps/studio/shared/telemetry/NoopTelemetry.ts) · [telemetry.ts](https://github.com/francozanardi/tscaps/blob/6c4023fb4ce3b53f3a496ae3cfcc0f8abd6f02a1/apps/studio/src/bootstrap/wiring/telemetry.ts) · [verify.yml](https://github.com/francozanardi/tscaps/blob/6c4023fb4ce3b53f3a496ae3cfcc0f8abd6f02a1/.github/workflows/verify.yml) |

<a id="n2-pixijs-3d"></a>

### PixiJS 3D (@pixi/3d)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/pixijs/3d |
| License | MIT |
| Phiên bản đã đọc | `44f7191eb83381d0357e653929ece1902a29584c` (commit 2026-11-20) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, LICENSE, package.json, AGENTS.md và một số file khác; chưa chạy upstream |
| Khoảng trống lấp | Dựng 3D trên WebGL2/WebGPU nằm chung stage với 2D của PixiJS |
| Cơ chế đáng học | • `View3D` là display object 2D thêm vào stage như sprite, vẽ cả cảnh 3D vào hình chữ nhật của nó nên trộn 2D/3D tự nhiên (README.md, SKILL.md).<br>• Mỗi khung chạy qua render graph khai báo: pass nêu đọc/ghi tài nguyên, `RenderGraph` biên dịch rồi chạy (docs/architecture.md, `src/core/render-graph/`).<br>• Hai backend tách thư mục `src/core/gpu` và `src/core/gl`, lint ép code dùng chung chỉ import kiểu và đi qua `View3DPipe` (architecture.md, View3DPipeGpu.ts).<br>• Gói npm kèm skill cho agent (`files` có `skills`, `skills/pixijs-3d/SKILL.md` kèm recipe chạy được) — mẫu phát hành tri thức dùng thư viện cùng mã. |
| Tiêu chí và cách kiểm | CI chia nhiều job: lint/oxfmt, types, kiểm doc refs, unused internal, build rồi kiểm bundle và `.d.ts`; job browser chạy vitest unit và visual (ảnh tham chiếu) chia 4 shard trên runner macOS cố định GPU (pull-request.yml). Kiểm bằng máy, nhưng ảnh visual phụ thuộc GPU nên khó tái hiện ngoài runner đó. |
| Giới hạn và rủi ro | Phiên bản 0.1.0 (package.json), còn rất sớm; cần `pixi.js` từ 8.23.0 (peerDependency). CI dùng runner Namespace riêng nên không dựng lại được trên GitHub hosted. Có `AGENTS.md`/`CLAUDE.md` giao việc cho agent của chính repo (chỉ đọc, không áp dụng). Không thấy telemetry trong `src` (grep). Số sao 133 của trinh sát chưa xác minh. |
| So với | pixijs-pixijs (nền 2D mà gói này mở rộng), three-js, babylonjs-babylon.js |
| Nguồn | [README.md](https://github.com/pixijs/3d/blob/44f7191eb83381d0357e653929ece1902a29584c/README.md) · [LICENSE](https://github.com/pixijs/3d/blob/44f7191eb83381d0357e653929ece1902a29584c/LICENSE) · [package.json](https://github.com/pixijs/3d/blob/44f7191eb83381d0357e653929ece1902a29584c/package.json) · [AGENTS.md](https://github.com/pixijs/3d/blob/44f7191eb83381d0357e653929ece1902a29584c/AGENTS.md) · [architecture.md](https://github.com/pixijs/3d/blob/44f7191eb83381d0357e653929ece1902a29584c/docs/architecture.md) · [SKILL.md](https://github.com/pixijs/3d/blob/44f7191eb83381d0357e653929ece1902a29584c/skills/pixijs-3d/SKILL.md) · [View3DPipeGpu.ts](https://github.com/pixijs/3d/blob/44f7191eb83381d0357e653929ece1902a29584c/src/core/gpu/View3DPipeGpu.ts) · [pull-request.yml](https://github.com/pixijs/3d/blob/44f7191eb83381d0357e653929ece1902a29584c/.github/workflows/pull-request.yml) |

<a id="n2-scroll-craft"></a>

### scroll-craft

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/nateherkai/scroll-craft |
| License | MIT |
| Phiên bản đã đọc | `75d81f74e83692add18cd7a8a8e078b8a887a579` (commit 2026-09-30) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README, LICENSE, SKILL.md, references/verify.md, references/taste.md (đọc theo đoạn), scripts/shoot.mjs, scripts/kie.mjs và marketplace.json; chưa chạy upstream |
| Khoảng trống lấp | Skill dựng trang landing cuộn có kèm bước tự kiểm bằng ảnh chụp và đo tương phản; không phải skill kiểm accessibility/UX nói chung như trinh sát ghi |
| Cơ chế đáng học | (1) `shoot.mjs` cuộn trang theo từng pha, chụp liên tiếp và báo DEAD SCROLL (cuộn mà không gì đổi), FROZEN CLIP (video không chạy trong khi trang trượt), tương phản đo trên khung hình hợp thành (`scripts/shoot.mjs`, `references/verify.md`). (2) Tám "văn phạm trang" loại trừ nhau và bắt buộc một thao tác đặc trưng riêng để các bản dựng không giống nhau (`SKILL.md`). (3) Quy tắc: văn bản thường tối thiểu 4,5:1, chữ lớn 3:1, đo trên bản dựng thật; reduced-motion là giảm bớt chứ không bỏ (`references/taste.md`). |
| Tiêu chí và cách kiểm | Kiểm bằng máy nhưng chỉ in báo cáo: các mục CONTRAST THIN, DEAD SCROLL, FROZEN CLIP không đặt mã thoát khác 0 (`process.exit(1)` trong shoot.mjs chỉ ở lỗi đối số), nên không phải cổng tự động. `worldflight-assert.mjs` thoát 1 khi thất bại (chỉ đọc đuôi file). Repo không có workflow CI và không có test. |
| Giới hạn và rủi ro | Sinh ảnh/video qua kie.ai bằng KIE_AI_API_KEY: nội dung brief và ảnh nguồn rời máy tới api.kie.ai và dịch vụ upload ngoài, tốn tiền. Cần Chrome thật (có h264) và Playwright. Nhiều ví dụ là dự án khách thương mại (ảnh minh hoạ, tài sản khách không kèm). Sao do trinh sát ghi 5385 chưa kiểm; tuyên bố "premium" mang tính chủ quan. |
| So với | Craft Skills và Baoyu Skills (skill media-creative khác); nhóm skill chuyển động ở mục 22 |
| Nguồn | [README.md](https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/README.md) · [LICENSE](https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/LICENSE) · [SKILL.md](https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/plugins/nateherk-design/skills/scroll-craft/SKILL.md) · [verify.md](https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/plugins/nateherk-design/skills/scroll-craft/references/verify.md) · [taste.md](https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/plugins/nateherk-design/skills/scroll-craft/references/taste.md) · [shoot.mjs](https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/plugins/nateherk-design/skills/scroll-craft/scripts/shoot.mjs) · [kie.mjs](https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/plugins/nateherk-design/skills/scroll-craft/scripts/kie.mjs) · [marketplace.json](https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/.claude-plugin/marketplace.json) |

<a id="n2-epi-lens"></a>

### EPI-LENS (kiểm nhấp nháy PSE)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/Pi-0r-Tau/epi-lens |
| License | MIT |
| Phiên bản đã đọc | `a7c5ab95278e9c590324d6cb95b5f90982561f13` (commit 2026-06-19) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc LICENSE, README, manifest, `analyzer.js` (ngưỡng và hàm nhận nhấp nháy), `risk-level-helper.js`, `flashViolation.js`, `fileanalyzer.html` (phần nạp script), benchmark-helpers; chưa chạy upstream |
| Khoảng trống lấp | An toàn quang kích thích (flash/pattern) cho video và animation |
| Cơ chế đáng học | - `analyzer.js`: `isFlash = brightnessDiff > thresholds.brightnessChange` với ngưỡng 0,1 trên độ sáng trung bình khung (BT.709 có gamma sRGB trong `helpers/Color/luminance.js`); khung đầu tiên không bị tính nhầm là nhấp nháy.<br>- `helpers/Temporal/flashViolation.js`: cửa sổ 1 giây bắt đầu từ nhấp nháy đầu tiên, vi phạm khi vượt 3 (đúng 3 vẫn hợp lệ) và gom cụm theo khoảng cách 0,3 giây.<br>- `helpers/Risk/risk-level-helper.js`: điểm rủi ro gộp (PSI, màu, mẫu) với cơ chế leo thang một chiều theo phiên ("risk debt"), ngưỡng 0,65/0,8; chế độ ngoại tuyến phân tích theo bước cố định để cùng video cho cùng kết quả. |
| Tiêu chí và cách kiểm | Có tệp `Generated tests/benchmark-helpers.js` (hiệu năng hàm, PRNG có hạt giống) nhưng không có test đúng/sai đối chiếu với video chuẩn và không có workflow CI (không có `.github`); không kiểm bằng máy tính đúng của ngưỡng. Tuyên bố "thay thế PEAT" chỉ là mô tả của tác giả (chưa xác minh). |
| Giới hạn và rủi ro | Chưa phải bản chứng nhận Harding/PEAT, và logic nhấp nháy dựa trên độ sáng trung bình toàn khung nên có thể bỏ sót nhấp nháy diện tích hẹp hay chuyển cặp đối nghịch như WCAG yêu cầu: không dùng làm bằng chứng tuân thủ. Một tác giả, commit cuối 2026-06-19, tiện ích xin quyền `tabs`, `scripting` và host YouTube; không thấy `fetch` hay gửi dữ liệu ra ngoài trong mã JS của repo (tìm kiếm không chứng minh toàn repo). Chú thích đầu `flashViolation.js` nói "chưa nối vào" nhưng `index.html` và `fileanalyzer.html` đã nạp nó, còn `manifest.json` (tiện ích) thì không: chú thích lỗi thời, chức năng khác nhau giữa hai bản. Mô tả MIT của trinh sát xác nhận bằng LICENSE. |
| So với | Pa11y và AIPex wcag22-a11y-audit (kiểm a11y cho web, không có video), VMAF (chất lượng, không an toàn quang). |
| Nguồn | [LICENSE](https://github.com/Pi-0r-Tau/epi-lens/blob/a7c5ab95278e9c590324d6cb95b5f90982561f13/LICENSE) · [README.md](https://github.com/Pi-0r-Tau/epi-lens/blob/a7c5ab95278e9c590324d6cb95b5f90982561f13/README.md) · [manifest.json](https://github.com/Pi-0r-Tau/epi-lens/blob/a7c5ab95278e9c590324d6cb95b5f90982561f13/manifest.json) · [analyzer.js](https://github.com/Pi-0r-Tau/epi-lens/blob/a7c5ab95278e9c590324d6cb95b5f90982561f13/analyzer.js) · [risk-level-helper.js](https://github.com/Pi-0r-Tau/epi-lens/blob/a7c5ab95278e9c590324d6cb95b5f90982561f13/helpers/Risk/risk-level-helper.js) · [flashViolation.js](https://github.com/Pi-0r-Tau/epi-lens/blob/a7c5ab95278e9c590324d6cb95b5f90982561f13/helpers/Temporal/flashViolation.js) · [fileanalyzer.html](https://github.com/Pi-0r-Tau/epi-lens/blob/a7c5ab95278e9c590324d6cb95b5f90982561f13/fileanalyzer.html) · [benchmark-helpers.js](https://github.com/Pi-0r-Tau/epi-lens/blob/a7c5ab95278e9c590324d6cb95b5f90982561f13/Generated%20tests/benchmark-helpers.js) |

<a id="n2-thorvg"></a>

### ThorVG

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/thorvg/thorvg |
| License | MIT (module Lottie nhúng JerryScript Apache-2.0 và RapidJSON) |
| Phiên bản đã đọc | `9009b848727837fb5e685437eee0789dc212b4e1` (commit 2026-11-24) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc LICENSE, README, meson.build, meson_options.txt, meson của module Lottie, license JerryScript, `testLottie.cpp`, hai workflow (pixel_inspector, binary_size), AGENTS.md; chưa chạy upstream |
| Khoảng trống lấp | Công cụ chạy Lottie/vector đa nền tảng |
| Cơ chế đáng học | - `meson_options.txt`: chọn engine (`cpu`, `gl`, `wg`), loader (`svg`, `lottie`, `ttf`, `png`, `jpg`, `webp`, `gif`, `media`), saver, luồng, SIMD; mặc định chỉ `cpu` với `svg`, `lottie`, `ttf` để giữ nhị phân nhỏ.<br>- `src/modules/lottie/`: parser (RapidJSON), model, builder, interpolator, tween; biểu thức Lottie qua JerryScript chỉ biên dịch khi bật `-Dextra=lottie_exp` (`meson.build` module).<br>- `.github/workflows/pixel_inspector.yml`: dựng revision golden (`origin/main`) và PR rồi so điểm ảnh trên `cpu,gl,wg`, chia 3 shard; `binary_size.yml` theo dõi kích thước theo ma trận gcc/clang. |
| Tiêu chí và cách kiểm | Test: doctest trong `test/src/` (ví dụ `testLottie.cpp` nạp tệp `test3`–`test14.lot` và yêu cầu `frame()` trả `Success` hoặc `InsufficientCondition` đúng ca), chạy bằng `meson test`; CI Ubuntu có valgrind memcheck (đã thấy trong `build_ubuntu.yml` qua tìm kiếm dòng, chưa đọc cả file). Pixel inspector so với golden là kiểm hồi quy hình ảnh bằng máy; ngưỡng cụ thể nằm ở repo `thorvg.pixel-inspector` (chưa đọc). |
| Giới hạn và rủi ro | License: MIT cho lõi; module Lottie nhúng JerryScript (Apache-2.0) và RapidJSON (có LICENSE riêng), cần giữ thông báo khi phân phối. C++14, mã native nên cần fuzz và sandbox khi nạp Lottie/SVG không tin cậy (repo không tuyên bố đã làm, chưa xác minh). Không thấy telemetry trong phần đã đọc. Tuyên bố "production-ready" và "170 KB" là của tác giả. Bản chính xác: `version : '1.2.0'` trong `meson.build`; mô tả trinh sát "bản 1.0 trong 2026" đã lỗi thời. Quan hệ với dotLottie player chỉ dựa vào README và mô tả trinh sát (chưa kiểm ở repo player). |
| So với | lottie-web (JavaScript, dựng bằng SVG/canvas), dotLottie-web, Lottie iOS (trình phát riêng từng nền tảng), Lottie Specification (chuẩn định dạng). |
| Nguồn | [LICENSE](https://github.com/thorvg/thorvg/blob/9009b848727837fb5e685437eee0789dc212b4e1/LICENSE) · [README.md](https://github.com/thorvg/thorvg/blob/9009b848727837fb5e685437eee0789dc212b4e1/README.md) · [meson.build](https://github.com/thorvg/thorvg/blob/9009b848727837fb5e685437eee0789dc212b4e1/meson.build) · [meson_options.txt](https://github.com/thorvg/thorvg/blob/9009b848727837fb5e685437eee0789dc212b4e1/meson_options.txt) · [meson.build](https://github.com/thorvg/thorvg/blob/9009b848727837fb5e685437eee0789dc212b4e1/src/modules/lottie/meson.build) · [LICENSE](https://github.com/thorvg/thorvg/blob/9009b848727837fb5e685437eee0789dc212b4e1/src/modules/lottie/jerryscript/jerry-core/LICENSE) · [testLottie.cpp](https://github.com/thorvg/thorvg/blob/9009b848727837fb5e685437eee0789dc212b4e1/test/src/testLottie.cpp) · [pixel_inspector.yml](https://github.com/thorvg/thorvg/blob/9009b848727837fb5e685437eee0789dc212b4e1/.github/workflows/pixel_inspector.yml) · [binary_size.yml](https://github.com/thorvg/thorvg/blob/9009b848727837fb5e685437eee0789dc212b4e1/.github/workflows/binary_size.yml) · [AGENTS.md](https://github.com/thorvg/thorvg/blob/9009b848727837fb5e685437eee0789dc212b4e1/AGENTS.md) |

<a id="ch-lume"></a>

## lumeland/lume (hồ sơ đọc tài liệu, 24/12/2026)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/lumeland/lume |
| Mô tả | Trình sinh site tĩnh, bản 4 chạy trên Node 24+ (trước là Deno), monorepo pnpm, plugin cài rời |
| License | MIT (đọc ở `LICENSE`) |
| Số liệu | 2.308★ (GitHub search API, 24/12/2026) |
| Phiên bản đã đọc | `d6db40451ec097f162c12481a381b9b359f63db4` |
| Kiểm chứng | docs-read: README, LICENSE, `package.json`, danh sách tệp. Chưa đọc mã, không cài, không chạy |
| Kiểm thử | Có workflow `test.yml`, lint bằng oxlint (chỉ thấy tệp, chưa xem kết quả chạy) |
| Lưu ý | v4 mới chuyển từ Deno sang Node và không còn gắn tag git; tag trong repo là của v3 trở về trước. Kiểm hướng dẫn migration trước khi nâng |
| Nguồn | [README.md](https://github.com/lumeland/lume/blob/d6db40451ec097f162c12481a381b9b359f63db4/README.md) · [LICENSE](https://github.com/lumeland/lume/blob/d6db40451ec097f162c12481a381b9b359f63db4/LICENSE) · [package.json](https://github.com/lumeland/lume/blob/d6db40451ec097f162c12481a381b9b359f63db4/package.json) |

<a id="ch-tween"></a>

## tweenjs/tween.js (hồ sơ đọc tài liệu, 24/12/2026)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/tweenjs/tween.js |
| Mô tả | Engine tween TypeScript với easing Robert Penner, không tự chạy vòng lặp; `package.json` 25.0.0, không phụ thuộc runtime |
| License | MIT (đọc ở `LICENSE`) |
| Số liệu | 10.188★ (GitHub search API, 24/12/2026) |
| Phiên bản đã đọc | `09f2a635d7021d4f0c6be50a182ebc5be79ee2ba` |
| Kiểm chứng | docs-read: README, LICENSE, `package.json`, danh sách tệp. Chưa đọc mã, không cài, không chạy |
| Kiểm thử | Có workflow `tests.yml`, test unit và e2e Playwright (chỉ thấy tệp, chưa xem kết quả chạy) |
| Lưu ý | Không nội suy màu, không lo đơn vị CSS. Ví dụ trong README vẫn ghim bản CDN 23.1.3 |
| Nguồn | [README.md](https://github.com/tweenjs/tween.js/blob/09f2a635d7021d4f0c6be50a182ebc5be79ee2ba/README.md) · [LICENSE](https://github.com/tweenjs/tween.js/blob/09f2a635d7021d4f0c6be50a182ebc5be79ee2ba/LICENSE) · [package.json](https://github.com/tweenjs/tween.js/blob/09f2a635d7021d4f0c6be50a182ebc5be79ee2ba/package.json) |

<a id="ch-fabric"></a>

## fabricjs/fabric.js (hồ sơ đọc tài liệu, 24/12/2026)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/fabricjs/fabric.js |
| Mô tả | Thư viện canvas HTML5: đối tượng kéo, xoay, co giãn, nhập xuất SVG/JSON/ảnh; monorepo tách `@fabricjs/browser` và `@fabricjs/node` |
| License | MIT (đọc ở `LICENSE`) |
| Số liệu | 31.602★ (GitHub search API, 24/12/2026) |
| Phiên bản đã đọc | `67290ce58e5f96a0bdd15b28643129f9474ce552` |
| Kiểm chứng | docs-read: README, LICENSE, `package.json`, danh sách tệp. Chưa đọc mã, không cài, không chạy |
| Kiểm thử | Nhiều workflow (test, CodeQL, Scorecard); có `SECURITY.md` (chỉ thấy tệp, chưa xem kết quả chạy) |
| Lưu ý | `package.json` ở gốc đang là 7.5.0-beta.2; gói `fabric` cũ chỉ còn là lớp tương thích. Đọc ghi chú nâng cấp trước khi đổi bản chính |
| Nguồn | [README.md](https://github.com/fabricjs/fabric.js/blob/67290ce58e5f96a0bdd15b28643129f9474ce552/README.md) · [LICENSE](https://github.com/fabricjs/fabric.js/blob/67290ce58e5f96a0bdd15b28643129f9474ce552/LICENSE) · [package.json](https://github.com/fabricjs/fabric.js/blob/67290ce58e5f96a0bdd15b28643129f9474ce552/package.json) |

<a id="ch-gifjs"></a>

## jnordberg/gif.js (hồ sơ đọc tài liệu, 24/12/2026)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/jnordberg/gif.js |
| Mô tả | Mã hoá GIF trong trình duyệt bằng Web Worker (`package.json` 0.2.0) |
| License | MIT (đọc ở `LICENSE`) |
| Số liệu | 4.997★ (GitHub search API, 24/12/2026) |
| Phiên bản đã đọc | `92d27a02841339e202c75150dcf6fe5f4fa42ec5` |
| Kiểm chứng | docs-read: README, LICENSE, `package.json`, danh sách tệp. Chưa đọc mã, không cài, không chạy |
| Kiểm thử | Không có thư mục workflow (chỉ thấy tệp, chưa xem kết quả chạy) |
| Lưu ý | Commit cuối ở HEAD là 04/11/2019: coi như không còn bảo trì. Phải phục vụ `gif.worker.js` kèm theo |
| Nguồn | [README.md](https://github.com/jnordberg/gif.js/blob/92d27a02841339e202c75150dcf6fe5f4fa42ec5/README.md) · [LICENSE](https://github.com/jnordberg/gif.js/blob/92d27a02841339e202c75150dcf6fe5f4fa42ec5/LICENSE) · [package.json](https://github.com/jnordberg/gif.js/blob/92d27a02841339e202c75150dcf6fe5f4fa42ec5/package.json) |

<a id="ch-lenis"></a>

## darkroomengineering/lenis (ảnh "20 repo cho Claude Code", hồ sơ đọc tài liệu, 24/12/2026)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/darkroomengineering/lenis |
| Mô tả | Thư viện cuộn mượt cho web |
| License | MIT |
| Số liệu | 18.001★ (GitHub search API, 24/12/2026) |
| Phiên bản đã đọc | `49f9539f2974271aff4fff0acc03012150b52a1c` |
| Kiểm chứng | docs-read: README, file license và tệp dẫn dưới, có chỗ chỉ đọc phần liên quan. Chưa đọc mã, không cài, không chạy |
| Lưu ý | Can thiệp hành vi cuộn gốc: kiểm bàn phím, `prefers-reduced-motion` và thiết bị cảm ứng trước khi dùng |
| Nguồn | [README.md](https://github.com/darkroomengineering/lenis/blob/49f9539f2974271aff4fff0acc03012150b52a1c/README.md) · [LICENSE](https://github.com/darkroomengineering/lenis/blob/49f9539f2974271aff4fff0acc03012150b52a1c/LICENSE) · [package.json](https://github.com/darkroomengineering/lenis/blob/49f9539f2974271aff4fff0acc03012150b52a1c/package.json) |

<a id="ch-theatre"></a>

## theatre-js/theatre (ảnh "20 repo cho Claude Code", hồ sơ đọc tài liệu, 24/12/2026)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/theatre-js/theatre |
| Mô tả | Trình keyframe trực quan cho hoạt cảnh web và 3D |
| License | Apache-2.0 (`@theatre/core`); `@theatre/studio` là AGPL-3.0 |
| Số liệu | 13.419★ (GitHub search API, 24/12/2026) |
| Phiên bản đã đọc | `6ea82b938ea49609489f6377ded693ccc6ee8f5b` |
| Kiểm chứng | docs-read: README, file license và tệp dẫn dưới, có chỗ chỉ đọc phần liên quan. Chưa đọc mã, không cài, không chạy |
| Lưu ý | Studio dùng AGPL-3.0, chỉ core là Apache-2.0. Commit cuối ở repo công khai 04/2024; README nói đã tạm chuyển phát triển sang repo riêng |
| Nguồn | [README.md](https://github.com/theatre-js/theatre/blob/6ea82b938ea49609489f6377ded693ccc6ee8f5b/README.md) · [LICENSE](https://github.com/theatre-js/theatre/blob/6ea82b938ea49609489f6377ded693ccc6ee8f5b/LICENSE) · [packages/studio/LICENSE](https://github.com/theatre-js/theatre/blob/6ea82b938ea49609489f6377ded693ccc6ee8f5b/packages/studio/LICENSE) |

<a id="ch-rapier"></a>

## dimforge/rapier (ảnh "20 repo cho Claude Code", hồ sơ đọc tài liệu, 24/12/2026)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/dimforge/rapier |
| Mô tả | Engine vật lý 2D/3D viết bằng Rust, có binding TypeScript (WASM) |
| License | Apache-2.0 |
| Số liệu | 6.480★ (GitHub search API, 24/12/2026) |
| Phiên bản đã đọc | `475caa3ff4646fd9a796b67d14116256f4962bc7` |
| Kiểm chứng | docs-read: README, file license và tệp dẫn dưới, có chỗ chỉ đọc phần liên quan. Chưa đọc mã, không cài, không chạy |
| Lưu ý | Là engine mô phỏng, không phải công cụ keyframe; dựng video cần cố định bước thời gian để khung hình lặp lại được |
| Nguồn | [README.md](https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/README.md) · [LICENSE](https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/LICENSE) · [Cargo.toml](https://github.com/dimforge/rapier/blob/475caa3ff4646fd9a796b67d14116256f4962bc7/Cargo.toml) |

<a id="ch-lygia"></a>

## patriciogonzalezvivo/lygia (ảnh "20 repo cho Claude Code", hồ sơ đọc tài liệu, 24/12/2026)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/patriciogonzalezvivo/lygia |
| Mô tả | Thư viện hàm shader tái sử dụng cho GLSL, HLSL, Metal, WGSL |
| License | Prosperity Public License 3.0.0 (phi thương mại, thử thương mại 30 ngày) hoặc Patron License cho người tài trợ |
| Số liệu | 3.648★ (GitHub search API, 24/12/2026) |
| Phiên bản đã đọc | `5a0a52309830c71c67782699d0e92d73f28f42ef` |
| Kiểm chứng | docs-read: README, file license và tệp dẫn dưới, có chỗ chỉ đọc phần liên quan. Chưa đọc mã, không cài, không chạy |
| Lưu ý | KHÔNG phải mã nguồn mở: dùng thương mại quá 30 ngày cần license trả phí/tài trợ |
| Nguồn | [README.md](https://github.com/patriciogonzalezvivo/lygia/blob/5a0a52309830c71c67782699d0e92d73f28f42ef/README.md) · [LICENSE.md](https://github.com/patriciogonzalezvivo/lygia/blob/5a0a52309830c71c67782699d0e92d73f28f42ef/LICENSE.md) |

<a id="ch-mmaudio"></a>

## hkchengrex/MMAudio (ảnh "20 repo cho Claude Code", hồ sơ đọc tài liệu, 24/12/2026)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/hkchengrex/MMAudio |
| Mô tả | Sinh âm thanh đồng bộ từ video hoặc chữ (foley, SFX) |
| License | Mã MIT; checkpoint CC-BY-NC 4.0 (phi thương mại) |
| Số liệu | 2.460★ (GitHub search API, 24/12/2026) |
| Phiên bản đã đọc | `974010a026c731054592d8f777218bd9d85a6c24` |
| Kiểm chứng | docs-read: README, file license và tệp dẫn dưới, có chỗ chỉ đọc phần liên quan. Chưa đọc mã, không cài, không chạy |
| Lưu ý | Model không được dùng thương mại; cần GPU; dữ liệu huấn luyện gồm nhiều tập có điều khoản riêng |
| Nguồn | [README.md](https://github.com/hkchengrex/MMAudio/blob/974010a026c731054592d8f777218bd9d85a6c24/README.md) · [LICENSE](https://github.com/hkchengrex/MMAudio/blob/974010a026c731054592d8f777218bd9d85a6c24/LICENSE) |

<a id="ch-mcp-for-blender-license"></a>

## ahujasid/mcp-for-blender (tên cũ blender-mcp): license đã đổi (24/12/2026)

| Thuộc tính | Giá trị |
|---|---|
| License | GPL-3.0-or-later từ 2.4.0; bản đến 2.3.4 vẫn là MIT. Thay dòng "MIT" trong hồ sơ cũ |
| Rủi ro | `execute_blender_code` chạy Python tuỳ ý trong Blender. Telemetry nội dung là opt-in; bản ghi ẩn danh tối thiểu tắt bằng `DISABLE_TELEMETRY=true` |
| Số liệu | 41.071★ (24/12/2026) |
| Nguồn | [README.md](https://github.com/ahujasid/mcp-for-blender/blob/ed60f22a78d1a30e57178622092dcb6bda0fa9e6/README.md) · [LICENSE](https://github.com/ahujasid/mcp-for-blender/blob/ed60f22a78d1a30e57178622092dcb6bda0fa9e6/LICENSE) |

<a id="ch-rive-wasm"></a>

## rive-app/rive-wasm (ảnh danh sách công cụ animation, hồ sơ đọc tài liệu, 24/12/2026)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/rive-app/rive-wasm |
| Mô tả | Runtime web (JavaScript/TypeScript + WASM) để chạy tệp `.riv` của Rive |
| License | MIT (đọc ở `LICENSE`) |
| Số liệu | 1.082★ (GitHub search API, 24/12/2026) |
| Phiên bản đã đọc | `bc5b5f8399b49109dd5fff62cb4f2d00e108f31f` |
| Kiểm chứng | docs-read: phần đầu README và LICENSE. Chưa đọc mã, không cài, không chạy |
| Lưu ý | Chỉ runtime là mã mở (MIT); tạo tệp `.riv` dùng Rive Editor hoặc CLI của hãng. Liên kết `rive-app/rive` trong một bài đăng không truy cập công khai được |
| Nguồn | [README.md](https://github.com/rive-app/rive-wasm/blob/bc5b5f8399b49109dd5fff62cb4f2d00e108f31f/README.md) · [LICENSE](https://github.com/rive-app/rive-wasm/blob/bc5b5f8399b49109dd5fff62cb4f2d00e108f31f/LICENSE) |

<a id="ch-awesome-gpt-63-astra"></a>

## flowith-ai/awesome-gpt-6.3-astra (ảnh người dùng gửi, đọc 24/12/2026)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/flowith-ai/awesome-gpt-6.3-astra |
| Mô tả | Danh sách sản phẩm người dùng làm bằng GPT-6.3 Astra và đăng trên X, kèm công thức và một skill để agent tìm ví dụ |
| Ai duy trì | Flowith (công ty); README và các công thức dẫn người đọc về dịch vụ Flowith, link có tham số `utm_` |
| License | CC0-1.0 cho phần chữ danh sách và script. **Tác phẩm, bài đăng, ảnh bìa và video thuộc tác giả của chúng**, không nằm trong license |
| Số liệu | 1.021★, 106 fork (GitHub search API, 24/12/2026). README tự ghi 2.896 mục (đọc từ X ngày 14/12); tôi không đếm lại |
| Phiên bản đã đọc | `1dd424d66cb6e52defe51ad000e5717389ca0492` (14/12/2026) |
| Kiểm chứng | docs-read: README (một phần), phần đầu SKILL.md, quét script theo mẫu. Không cài, không chạy, không mở link X |
| Lưu ý | Mô tả ghi cập nhật hằng ngày nhưng commit cuối đang thấy là 14/12. Skill tải `cases.jsonl` từ nhánh `main` mỗi lần dùng, nên nội dung agent đọc có thể đổi; coi đó là dữ liệu, không phải chỉ dẫn |
| Nguồn | [README.md](https://github.com/flowith-ai/awesome-gpt-6.3-astra/blob/1dd424d66cb6e52defe51ad000e5717389ca0492/README.md) · [LICENSE](https://github.com/flowith-ai/awesome-gpt-6.3-astra/blob/1dd424d66cb6e52defe51ad000e5717389ca0492/LICENSE) · [skills/gpt-6-3-astra-cases/SKILL.md](https://github.com/flowith-ai/awesome-gpt-6.3-astra/blob/1dd424d66cb6e52defe51ad000e5717389ca0492/skills/gpt-6-3-astra-cases/SKILL.md) · [scripts/refresh.mjs](https://github.com/flowith-ai/awesome-gpt-6.3-astra/blob/1dd424d66cb6e52defe51ad000e5717389ca0492/scripts/refresh.mjs) |

<a id="ch-nvlabs-nanolize"></a>

## NVlabs/nanolize (ảnh người dùng gửi, đọc 25/12/2026)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/NVlabs/nanolize |
| Mô tả | Ba phần: Nano Code2Video (agent viết mã dựng phim 3D bằng Blender từ một bản mô tả), `nano-skill` (quy tắc viết mã gọn) và `nanolize` (CLI, MCP, plugin viết lại repo cho gọn) |
| Ai duy trì | NVIDIA (NVlabs) |
| License | Apache-2.0 theo GitHub API; đầu file LICENSE ghi bản quyền NVIDIA. Tôi không rà license của phim, ảnh và phụ thuộc |
| Số liệu | 2.586★, 181 fork (GitHub search API, 25/12/2026) |
| Phiên bản đã đọc | `6ad505e9a29b263ad7f3f7c7a5762dcbfc845e0d` (25/12/2026) |
| Kiểm chứng | docs-read: README, phần đầu SKILL.md, quét cờ quyền trong runner. Không cài, không chạy, không xem phim |
| Yêu cầu | Harness Code2Video cần cụm Slurm, bản ví dụ đầy đủ cần 4 GPU CUDA và phiên model trả phí; hai skill thì chỉ cần chép vào thư mục skill. `nanolize` cần Python 3.11+ và Git |
| Chi phí | README tự ghi: phim Apollo 11 (232 giây) tốn khoảng 14.660 USD tiền model và 500 giờ GPU; phim 15 giây khoảng 360-380 USD. Tôi không kiểm chứng |
| Rủi ro | Harness và runner gọi Codex/Claude với `--dangerously-bypass-approvals-and-sandbox` hoặc `--dangerously-skip-permissions`; harness có lớp bọc riêng và yêu cầu bubblewrap, tôi chưa đọc nên không đánh giá mức cô lập. Chỉ chạy trên máy/cụm tách biệt, không chứa bí mật |
| Nguồn | [README.md](https://github.com/NVlabs/nanolize/blob/6ad505e9a29b263ad7f3f7c7a5762dcbfc845e0d/README.md) · [nano-skill/SKILL.md](https://github.com/NVlabs/nanolize/blob/6ad505e9a29b263ad7f3f7c7a5762dcbfc845e0d/nano-skill/SKILL.md) · [nano-code2video/harness/node/agent.py](https://github.com/NVlabs/nanolize/blob/6ad505e9a29b263ad7f3f7c7a5762dcbfc845e0d/nano-code2video/harness/node/agent.py) · [nanolize/runners/_claude_session.py](https://github.com/NVlabs/nanolize/blob/6ad505e9a29b263ad7f3f7c7a5762dcbfc845e0d/nanolize/runners/_claude_session.py) · [.claude-plugin/plugin.json](https://github.com/NVlabs/nanolize/blob/6ad505e9a29b263ad7f3f7c7a5762dcbfc845e0d/.claude-plugin/plugin.json) · [docs/SECURITY.md](https://github.com/NVlabs/nanolize/blob/6ad505e9a29b263ad7f3f7c7a5762dcbfc845e0d/docs/SECURITY.md) |

<a id="ch-anomalyco-bloodshot"></a>

## anomalyco/bloodshot (ảnh người dùng gửi, đọc mã 26/12/2026)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/anomalyco/bloodshot |
| Mô tả | Studio làm phim bằng mã, viết trong ngôn ngữ [Blood](https://github.com/anomalyco/blood): dựng 3D, path tracing, mô phỏng, motion 2D, compositing, dựng phim và âm thanh. Mỗi phim biên dịch thành một chương trình native, khung hình render độc lập và tất định (theo README) |
| Ai duy trì | Anomaly |
| License | MIT. Font đi kèm theo SIL OFL 1.1, có dữ liệu Mặt Trăng của NASA và bảng tra từ `tizian/ltc-sheen` (Apache-2.0); xem THIRD-PARTY-NOTICES trước khi phát hành lại |
| Số liệu | 2.039★ (GitHub search API, 26/12/2026). Repo mới công khai: commit đầu 25/12/2026, 75 commit |
| Phiên bản đã đọc | `d3585dc2473cb2bb86b89c405bec1aa82001fc01` (26/12/2026) |
| Kiểm chứng | code-read một phần: README, SECURITY, script cài, CI, SKILL.md, ghi chú bên thứ ba. Không cài, không build, không render, không xem phim mẫu |
| Yêu cầu | Bản dựng sẵn cho macOS arm64 và Linux x86_64; build từ mã cần toolchain Blood ghim SHA. Windows còn thử nghiệm. Path tracing tăng tốc bằng MetalRT trên Apple Silicon; Linux chạy headless. Trên Linux, `docs/setup.md` yêu cầu FFmpeg dù README nói chương trình không cần thư viện runtime bên thứ ba |
| Độ chín | Bản 0.1.x, README báo sẽ đổi nhiều và không giữ tương thích trước 1.0 |
| Kiểm thử | Có nhiều khối `test` trong mã (đếm dòng được khoảng 1.959); CI `check.yml` chạy kiểm tĩnh và test, action ghim theo SHA |
| Rủi ro | **Phim là chương trình**: biên dịch hay chạy một tệp `.blood` là chạy mã với quyền người dùng, không có sandbox. Đừng render phim, cảnh hay repo lạ ngoài môi trường cô lập; xoá `.blood/`, `target/` chép từ nguồn không tin |
| Cài đặt | `curl … \| sh` từ `anoma.ly`, Homebrew tap hoặc AUR. Script kiểm SHA-256 theo manifest và chữ ký (ed25519 trên Linux, code signature trên macOS); bản thân script vẫn tải từ mạng nên hãy đọc trước khi chạy |
| Cho agent | Có skill `skills/bloodshot`, `AGENTS.md`, lệnh `catalog` tra API, `verify`, `qa`, `--pick` để tự kiểm khung hình |
| Nguồn | [README.md](https://github.com/anomalyco/bloodshot/blob/d3585dc2473cb2bb86b89c405bec1aa82001fc01/README.md) · [LICENSE](https://github.com/anomalyco/bloodshot/blob/d3585dc2473cb2bb86b89c405bec1aa82001fc01/LICENSE) · [THIRD-PARTY-NOTICES.md](https://github.com/anomalyco/bloodshot/blob/d3585dc2473cb2bb86b89c405bec1aa82001fc01/THIRD-PARTY-NOTICES.md) · [.github/SECURITY.md](https://github.com/anomalyco/bloodshot/blob/d3585dc2473cb2bb86b89c405bec1aa82001fc01/.github/SECURITY.md) · [.github/release/install.sh](https://github.com/anomalyco/bloodshot/blob/d3585dc2473cb2bb86b89c405bec1aa82001fc01/.github/release/install.sh) · [.github/workflows/check.yml](https://github.com/anomalyco/bloodshot/blob/d3585dc2473cb2bb86b89c405bec1aa82001fc01/.github/workflows/check.yml) · [docs/setup.md](https://github.com/anomalyco/bloodshot/blob/d3585dc2473cb2bb86b89c405bec1aa82001fc01/docs/setup.md) · [skills/bloodshot/SKILL.md](https://github.com/anomalyco/bloodshot/blob/d3585dc2473cb2bb86b89c405bec1aa82001fc01/skills/bloodshot/SKILL.md) |
