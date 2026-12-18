# PROGRESS.md — stored

## Đang làm

- Lớp **exemplars** (30 mẫu hay, đẹp, nổi tiếng cho agent: 7 giao diện, 11 prompt/skill, 5 mã dự án, 7 chuyển động) đã xong ở nhánh `claude/exemplars-1766100000` (commit `32a72d2`), PR nháp chờ merge. Gồm `data/exemplars.json` (nguồn), `exemplars/*.md`, `scripts/build_exemplars.py` + test, `exemplars()` trong thư viện `stored_kb` 0.2.0. Mỗi mẫu đọc mã ở SHA ghim, kiểm chéo SHA/sao/nguồn và 34 số cụ thể với clone; chưa chạy build/test của repo ngoài.
- Sau khi PR exemplars merge: nếu catalog đã đổi thì chạy lại `python3 -I scripts/build_adoption.py` rồi commit (hai nhánh cùng sửa `README.md`, gộp `main` trước khi merge nhánh sau).

## Tiếp theo

1. Mở rộng exemplars khi cần: mẫu mới cần SHA ghim, license đọc ở LICENSE thật, ≥ 3 file đã đọc nếu chấm chất lượng 3, tổng điểm ≥ 6; thêm vào `data/exemplars.json` rồi `python3 -I scripts/build_exemplars.py`. Ứng viên đã loại: `nestjs/typescript-starter` (không có LICENSE). Chưa thu thập: Carbon, Ant Design, Polaris, cookiecutter-django, GSAP (license riêng), Theatre.js, Rive.
2. Mốc X-Templates kế tiếp: 2.850 hồ sơ (hiện 2.807; `check_catalog.py` sẽ nhắc khi vượt). Làm đợt `data/xt-handoff.json` + `X-TEMPLATES.md` (mục kế tiếp XT-H-171, §4r) rồi đặt `meta.suggest_milestone`.
3. `data/xt-handoff.json`: `XT-H-164…167` vẫn ghi `proposal-pr-open` nhưng PR X-Templates #1240 đã được tài khoản chủ dự án merge (squash `1d3ec3d`); đổi trạng thái khi đối chiếu lại.
4. Mỗi lần catalog đổi: chạy `python3 -I scripts/build_adoption.py` rồi commit (CI đỏ nếu `adoption/` lệch).
5. Chưa xét bài học X-Templates: cụm SEO mục 28, hoangtien2k3 mục 34, AG-UI (04 §4g.1), OpenDesign telemetry, iphone-control (11). Ứng viên hồ sơ mới mục 22 chưa kiểm: `lumeland/lume`, `@tweenjs/tween.js`, Fabric.js, gif.js. Chưa có hồ sơ: `awesome-tested-design-skills` (cùng tác giả stringers).
6. Test `test_concurrent_decisions_stable` của X-Templates không ổn định (race `mock.patch.dict(os.environ)` giữa các luồng); chưa gửi bản sửa.

## Quyết định

- 2026-12-18 Kho áp dụng `adoption/`: chấm 1-10 từ dữ liệu catalog (khả năng áp dụng 0-3, bằng chứng 0-4, quyền tái dùng 0-2, không cờ rủi ro 0-1; trần archive 5, không quyền 7), chỉ giữ từ 6 điểm (1.039/2.807 hồ sơ) — lý do: lần đầu giữ 65% là quá rộng; chỉ đọc tài liệu cho 0 điểm bằng chứng để ưu tiên mục đã đọc mã. Điểm là chỉ số ưu tiên, không phải phán quyết chất lượng.
- 2026-12-18 Thư viện Python `stored_kb` (`src/`, `pyproject.toml`, không phụ thuộc ngoài) đóng gói dữ liệu `adoption.json` một bản duy nhất trong `src/stored_kb/data/`; `CONTRIBUTING.md` ghi ngoại lệ cho thư viện của chính kho — lý do: người dùng muốn kho thành thư viện agent gọi được.
- 2026-12-18 Thêm kiểm adoption/thư viện vào `lint.yml` và `xt.yaml` (chỉ thêm, không nới cổng).
- 2026-12-18 Thứ tự merge chuỗi PR sửa cùng `projects.json`: PR số nhỏ nhất ready trước, gộp `main` vào PR kế rồi mới merge — lý do: tránh xung đột lặp.
- 2026-12-18 Exemplars: thu thập bằng clone nông không blob rồi giao 4 agent đọc file cục bộ (chủ dự án đã cho phép sau khi 4 agent bị 403 và clone bị bộ phân loại Auto chặn); kết quả agent chỉ vào kho sau khi tôi kiểm chéo SHA/sao/nguồn/số cụ thể với clone — lý do: không dựng mẫu từ trí nhớ. Điểm 0-10 = nổi tiếng 0-3 + chất lượng 0-3 + áp dụng được 0-2 + quyền dùng 0-2, giữ từ 6; chỉ đọc tài liệu thì chất lượng tối đa 1.
- Guard `REVIEW_MISSING` chặn merge #226 (làn chuẩn vì chạm cấu hình cổng, chưa có dấu review); không đánh dấu review giả, chủ dự án merge trên GitHub.
- Nợ kỹ thuật chấp nhận: không có.

## Bàn giao phiên

- Commit cuối trên nhánh chính: `699775b75f5825ac68a724134c976a4fdbf0f042` (squash PR #226) · CI: xanh.
- Đã merge trong phiên: #215-#222, #223 (lộ trình học AI 14 bước, mục 08), #224 (đọc lại awesome-design-md, mục 06), #225 (hồ sơ komako-workshop/stringers, mục 06), #226 (kho áp dụng + thư viện). Catalog 2.807 hồ sơ; `data/xt-handoff.json` có 170 mục.
- Lệnh kiểm nhanh: `python3 -I scripts/check_catalog.py` (2.807 hồ sơ) · `python3 -I scripts/build_catalog_views.py --check` · `python3 -I scripts/build_adoption.py --check` · `python3 -I scripts/test_check_catalog.py` · `python3 -I scripts/test_build_adoption.py` · `python3 -I scripts/test_stored_kb.py` → tất cả OK (2026-12-18); trên nhánh exemplars thêm `python3 -I scripts/build_exemplars.py --check` và `python3 -I scripts/test_build_exemplars.py` → OK.
- Đang chặn: không. Chủ dự án đã cho phép đọc repo mẫu (clone nông không blob vào scratchpad; mã không được chạy); quyền này gắn với phiên, phiên sau hỏi lại nếu bị chặn.
- Việc dở chưa commit: không; nhánh `claude/exemplars-1766100000` đã đẩy, PR nháp.
- Câu hỏi cần người: có gửi đề xuất `XT-H-164…167` còn lại và làm đợt X-Templates mốc 2.850 khi catalog tới ngưỡng không?
