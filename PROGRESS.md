# PROGRESS.md — stored

## Đang làm

- Không có việc dở. Lớp **exemplars** đã xong và merge: 106 mẫu (prompt 22, ui 19, code 19, motion 18, ops 8, docs 7, api 5, test 5, data 3) ở `data/exemplars.json` → `exemplars/*.md` + `exemplars()` trong `stored_kb`. Đợt 1 (30 mẫu) là #228, đợt 2 (76 mẫu, thêm 5 loại docs/api/ops/test/data) là #229. Mỗi mẫu đọc mã ở SHA ghim; SHA, sao, permalink nguồn, file đã đọc và regex số liệu kiểm chéo với clone; chưa chạy build/test của repo ngoài.

## Tiếp theo

0. Nhánh `claude/exemplars-sites-1766600000` (chưa mở PR): 537 mẫu, trong đó 245 mẫu `site` ở 34/35 ngành (còn `industry` = 0). Ngành mỏng (≤3 mẫu): health, gov, finance, sport, music, logistics, local, english, beauty, culture, religion, pets, agri, interior, realestate, nonprofit, events, crypto: repo mở đủ chuẩn rất ít, không hạ chuẩn. Chấm fame chưa đồng nhất giữa các agent (57-79 sao lúc 0 lúc 1). Clone còn nằm ở scratchpad (`ex_*/c/`, rm bị chặn). Hồ sơ `doorlessai/explainer-video` ở 22 §9o, XT-H-171.
1. Mở rộng exemplars khi cần: mẫu mới cần SHA ghim, license đọc ở LICENSE thật, ≥ 3 file đã đọc nếu chấm chất lượng 3, tổng điểm ≥ 6; thêm vào `data/exemplars.json` rồi `python3 -I scripts/build_exemplars.py`. Loại `type` mới: sửa `TYPES` ở `scripts/build_exemplars.py`, `choices` ở `src/stored_kb/cli.py`. Chưa có: Polaris (`Shopify/polaris*` không tra được qua search API, lỗi 422), docusaurus (cũng 422), three.js (không clone được), GSAP (license riêng). Đã loại: `nestjs/typescript-starter` (không LICENSE), `anthropics/claude-code` (all rights reserved), `anthropics/prompt-eng-interactive-tutorial` (không LICENSE). Repo đã probe nhưng chưa có mẫu: xem `data/exemplars.json` để biết repo nào đã vào kho.
2. Mốc X-Templates kế tiếp: 2.850 hồ sơ (hiện 2.807; `check_catalog.py` sẽ nhắc khi vượt). Làm đợt `data/xt-handoff.json` + `X-TEMPLATES.md` (mục kế tiếp XT-H-171, §4r) rồi đặt `meta.suggest_milestone`.
3. `data/xt-handoff.json`: `XT-H-164…167` vẫn ghi `proposal-pr-open` nhưng PR X-Templates #1240 đã được tài khoản chủ dự án merge (squash `1d3ec3d`); đổi trạng thái khi đối chiếu lại.
4. Mỗi lần catalog đổi: chạy `python3 -I scripts/build_adoption.py` rồi commit (CI đỏ nếu `adoption/` lệch).
5. Chưa xét bài học X-Templates: cụm SEO mục 28, hoangtien2k3 mục 34, AG-UI (04 §4g.1), OpenDesign telemetry, iphone-control (11). Ứng viên hồ sơ mới mục 22 chưa kiểm: `lumeland/lume`, `@tweenjs/tween.js`, Fabric.js, gif.js. Chưa có hồ sơ: `awesome-tested-design-skills` (cùng tác giả stringers).
6. Test `test_concurrent_decisions_stable` của X-Templates không ổn định (race `mock.patch.dict(os.environ)` giữa các luồng); chưa gửi bản sửa.

## Quyết định

- 2026-12-18 Kho áp dụng `adoption/`: chấm 1-10 từ dữ liệu catalog (khả năng áp dụng 0-3, bằng chứng 0-4, quyền tái dùng 0-2, không cờ rủi ro 0-1; trần archive 5, không quyền 7), chỉ giữ từ 6 điểm (1.039/2.807 hồ sơ) — lý do: lần đầu giữ 65% là quá rộng; chỉ đọc tài liệu cho 0 điểm bằng chứng để ưu tiên mục đã đọc mã. Điểm là chỉ số ưu tiên, không phải phán quyết chất lượng.
- 2026-12-18 Thư viện Python `stored_kb` (`src/`, `pyproject.toml`, không phụ thuộc ngoài) đóng gói dữ liệu `adoption.json` và `exemplars.json` trong `src/stored_kb/data/`; `CONTRIBUTING.md` ghi ngoại lệ cho thư viện của chính kho — lý do: người dùng muốn kho thành thư viện agent gọi được.
- 2026-12-18 Thêm kiểm adoption/exemplars/thư viện vào `lint.yml` và `xt.yaml` (chỉ thêm, không nới cổng).
- 2026-12-18 Thứ tự merge chuỗi PR sửa cùng `projects.json`: PR số nhỏ nhất ready trước, gộp `main` vào PR kế rồi mới merge — lý do: tránh xung đột lặp.
- 2026-12-18 Exemplars: clone nông không blob (chủ dự án cho phép đọc repo mẫu) rồi giao agent `researcher` đọc file cục bộ; kết quả chỉ vào kho sau khi kiểm chéo SHA/sao/nguồn/files_read và regex số liệu với clone (`checks` bị bỏ khi gộp) — lý do: không dựng mẫu từ trí nhớ. Điểm 0-10 = nổi tiếng 0-3 + chất lượng 0-3 + áp dụng được 0-2 + quyền dùng 0-2, giữ từ 6; chỉ đọc tài liệu thì chất lượng tối đa 1; license theo LICENSE thật (không theo API NOASSERTION), license chuyển tiếp/theo gói (Theatre studio AGPL, mcp-servers) thì quyền 1 và ghi trong `avoid`.
- Guard `REVIEW_MISSING` chặn merge #226 và #228 (làn chuẩn vì chạm cấu hình cổng, chưa có dấu review); không đánh dấu review giả, chủ dự án merge trên GitHub. #229 merge được qua `pr next`.
- Nợ kỹ thuật chấp nhận: không có.

## Bàn giao phiên

- Commit cuối trên nhánh chính: `76c3ab1c3640d0418b6a143d17cf0f578313b4ac` (squash PR #229) · CI: xanh.
- Đã merge trong phiên: #215-#222, #223 (lộ trình học AI), #224 (awesome-design-md), #225 (stringers), #226 (kho áp dụng + thư viện), #227 (PROGRESS), #228 (exemplars đợt 1), #229 (exemplars đợt 2). Catalog 2.807 hồ sơ; `data/xt-handoff.json` có 170 mục. Không có PR của tôi đang mở.
- Lệnh kiểm nhanh: `python3 -I scripts/check_catalog.py` (2.807) · `python3 -I scripts/build_catalog_views.py --check` · `python3 -I scripts/build_adoption.py --check` · `python3 -I scripts/build_exemplars.py --check` (106 mẫu) · `python3 -I scripts/test_check_catalog.py` · `python3 -I scripts/test_build_adoption.py` · `python3 -I scripts/test_build_exemplars.py` · `python3 -I scripts/test_stored_kb.py` → tất cả OK (2026-12-18).
- Đang chặn: không. Quyền đọc repo mẫu của chủ dự án gắn với phiên; phiên sau hỏi lại nếu clone bị chặn.
- Việc dở chưa commit: không.
- Câu hỏi cần người: có gửi đề xuất `XT-H-164…167` còn lại và làm đợt X-Templates mốc 2.850 khi catalog tới ngưỡng không?
