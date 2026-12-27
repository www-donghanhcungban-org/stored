# PROGRESS.md — stored

## Đang làm

- Audit toàn kho 27/12 đã sửa xong (dữ liệu, script, CI, tài liệu, 28 skill). Không còn việc dở. `data/discovery.json` là ứng viên chưa kiểm chứng.

## Tiếp theo

0. Exemplars `site` (đã merge ở #233): 245 mẫu ở 34/35 ngành (còn `industry` = 0). Ngành mỏng (≤3 mẫu): health, gov, finance, sport, music, logistics, local, english, beauty, culture, religion, pets, agri, interior, realestate, nonprofit, events, crypto: repo mở đủ chuẩn rất ít, không hạ chuẩn. Chấm fame chưa đồng nhất giữa các agent (57-79 sao lúc 0 lúc 1). Clone còn nằm ở scratchpad (`ex_*/c/`, rm bị chặn). Hồ sơ `doorlessai/explainer-video` ở 22 §9o, XT-H-171.
1. Mở rộng exemplars khi cần: mẫu mới cần SHA ghim, license đọc ở LICENSE thật, ≥ 3 file đã đọc nếu chấm chất lượng 3, tổng điểm ≥ 6; thêm vào `data/exemplars.json` rồi `python3 -I scripts/build_exemplars.py`. Loại `type` mới: sửa `TYPES` ở `scripts/build_exemplars.py`, `choices` ở `src/stored_kb/cli.py`. Chưa có: Polaris (`Shopify/polaris*` không tra được qua search API, lỗi 422), docusaurus (cũng 422), three.js (không clone được), GSAP (license riêng). Đã loại: `nestjs/typescript-starter` (không LICENSE), `anthropics/claude-code` (all rights reserved), `anthropics/prompt-eng-interactive-tutorial` (không LICENSE). Repo đã probe nhưng chưa có mẫu: xem `data/exemplars.json` để biết repo nào đã vào kho.
2. Mốc X-Templates kế tiếp: 2.900 hồ sơ (hiện 2.857; mốc 2.850 đã làm ở #264, `check_catalog.py` sẽ nhắc khi vượt). Làm đợt `data/xt-handoff.json` + `X-TEMPLATES.md` (XT-H-173 đã dùng ở #264, lấy số kế tiếp) rồi đặt `meta.suggest_milestone`.
3. `data/xt-handoff.json`: `XT-H-164…167` vẫn ghi `proposal-pr-open` nhưng PR X-Templates #1240 đã được tài khoản chủ dự án merge (squash `1d3ec3d`); repo đó ngoài phạm vi GitHub của phiên nên chưa đối chiếu được; đổi trạng thái khi xem lại được PR.
4. Mỗi lần catalog đổi: chạy `python3 -I scripts/build_adoption.py` rồi commit (CI đỏ nếu `adoption/` lệch).
5. Chưa xét bài học X-Templates: cụm SEO mục 28, hoangtien2k3 mục 34, AG-UI (04 §4g.1), OpenDesign telemetry, iphone-control (11). Đã thêm hồ sơ docs-read cho lume, tween.js, Fabric.js, gif.js (24/12). Chưa có hồ sơ: `awesome-tested-design-skills` (cùng tác giả stringers).
6. Test `test_concurrent_decisions_stable` của X-Templates không ổn định (race `mock.patch.dict(os.environ)` giữa các luồng); chưa gửi bản sửa.
7. `recipes/` (27/12): 17 trang cách làm phủ 72 category; 27 trang `*-chi-tiet.md` tách 394 loại việc, phủ cả 72 category. Ngưỡng ghi "Đề xuất" chưa đo; thêm category mới thì thêm vào bảng ở `recipes/README.md` và `recipes/bang-tong-hop.md`.
8. `skills/` (27/12): 28 skill tổng `kho-*`, chuẩn ở `skills/CHUAN.md`, kiểm bằng `check_skills.py`, gói cài ở `.claude-plugin/marketplace.json`. Chưa chạy trên dự án thật, `evals.json` chưa từng chạy; khi có lỗi dùng thật thì thêm ca vào `evals.json` trước. Thêm skill: cập nhật `skills/README.md` và `marketplace.json`. Repo skill của hãng đã đọc nhưng chưa có hồ sơ (huggingface/skills, supabase/agent-skills, hashicorp/agent-skills…): xem `nguon.md` từng skill; thêm hồ sơ thì để ý mốc 2.900.

## Quyết định

- 2026-12-27 Audit toàn kho: thêm ba trường tùy chọn `summary`, `maintenance`, `integration` (nghĩa ở `METHOD.md` §3); `adoption/` lấy trạng thái bảo trì từ trường thay vì dò chữ, bề mặt tích hợp ưu tiên trường rồi mới dò ghi chú; `open_source: true` chỉ khi mã lõi theo giấy phép nguồn mở, giấy phép thêm hạn chế là `false`; gộp 2 hồ sơ trùng repo. Cùng repo và cùng category phải khai trong `REPO_NHIEU_HO_SO` của `check_catalog.py`.
- 2026-12-27 Thêm cổng `check_links.py` (liên kết và neo nội bộ), ghim SHA cho GitHub Actions kèm Dependabot hằng tháng. Chỉ thêm, không nới cổng.
- 2026-12-27 Chủ dự án yêu cầu skill tổng cho từng nhóm nhỏ: kho được chứa skill **tự viết** ở `skills/` (ngoại lệ ghi ở `WORKFLOW.md`); không chép skill của repo khác. Nguồn nói trái tài liệu chính thức thì theo tài liệu chính thức và ghi đính chính ở `nguon.md`.
- 2026-12-25 Chủ dự án: gửi link repo đã có hồ sơ thì tự đọc lại và cập nhật, không hỏi.
- 2026-12-18 Kho áp dụng `adoption/`: chấm 1-10 từ dữ liệu catalog (khả năng áp dụng 0-3, bằng chứng 0-4, quyền tái dùng 0-2, không cờ rủi ro 0-1; trần archive 5, không quyền 7), chỉ giữ từ 6 điểm — lý do: lần đầu giữ 65% là quá rộng; chỉ đọc tài liệu cho 0 điểm bằng chứng để ưu tiên mục đã đọc mã. Điểm là chỉ số ưu tiên, không phải phán quyết chất lượng.
- 2026-12-18 Thư viện Python `stored_kb` (`src/`, `pyproject.toml`, không phụ thuộc ngoài) đóng gói dữ liệu `adoption.json` và `exemplars.json` trong `src/stored_kb/data/`; `CONTRIBUTING.md` ghi ngoại lệ cho thư viện của chính kho — lý do: người dùng muốn kho thành thư viện agent gọi được.
- 2026-12-18 Thứ tự merge chuỗi PR sửa cùng `projects.json`: PR số nhỏ nhất ready trước, gộp `main` vào PR kế rồi mới merge — lý do: tránh xung đột lặp.
- 2026-12-18 Exemplars: clone nông không blob (chủ dự án cho phép đọc repo mẫu) rồi giao agent `researcher` đọc file cục bộ; kết quả chỉ vào kho sau khi kiểm chéo SHA/sao/nguồn/files_read và regex số liệu với clone (`checks` bị bỏ khi gộp) — lý do: không dựng mẫu từ trí nhớ. Điểm 0-10 = nổi tiếng 0-3 + chất lượng 0-3 + áp dụng được 0-2 + quyền dùng 0-2, giữ từ 6; chỉ đọc tài liệu thì chất lượng tối đa 1; license theo LICENSE thật (không theo API NOASSERTION), license chuyển tiếp/theo gói (Theatre studio AGPL, mcp-servers) thì quyền 1 và ghi trong `avoid`.
- Guard `REVIEW_MISSING` chặn merge #226 và #228 (làn chuẩn vì chạm cấu hình cổng, chưa có dấu review); không đánh dấu review giả, chủ dự án merge trên GitHub. #229 merge được qua `pr next`.
- Nợ kỹ thuật chấp nhận: không có.

## Bàn giao phiên

- Catalog 2.857 hồ sơ, 72 category; `recipes/` 44 trang; `skills/` 28 skill; `exemplars/` theo `data/exemplars.json`.
- 2026-12-24 chủ dự án yêu cầu phiên tự merge: đặt `merge_actor: session` ở `xt.yaml` (trước là `steward` nhưng repo không có workflow pr-steward nên không PR nào được merge). PR nới khoá này do người merge.
- Lệnh kiểm nhanh: `python3 -I scripts/check_catalog.py` · `build_catalog_views.py --check` · `build_adoption.py --check` · `build_exemplars.py --check` · `check_skills.py` · `check_links.py`.
- Câu hỏi cần người: có gộp ba hồ sơ gần trùng `ragas`, `mindsdb`, `open-interpreter` không (chưa ai trả lời; giữ nguyên thì không hỏng gì).
