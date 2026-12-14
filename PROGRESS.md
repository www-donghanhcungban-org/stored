# PROGRESS.md — stored

> Giai đoạn hiện tại: bảo trì kho hồ sơ · Cập nhật: 2026-12-14 · Nhánh: claude/progress-handover-1765730000

## Đang làm

- Không có việc dở. Không còn PR nào đang mở ngoài PR bàn giao này.

## Tiếp theo

1. Mốc X-Templates kế tiếp: 2.850 hồ sơ (`check_catalog.py` sẽ nhắc khi vượt; mốc đã xử lý: 2.800, gộp cả 2.750). Làm đợt `data/xt-handoff.json` + `X-TEMPLATES.md` (mục kế tiếp: XT-H-171, §4r) rồi đặt `meta.suggest_milestone`.
2. Đề xuất `XT-H-164…167` (cột shallower) mới chỉ lưu trong stored, chưa gửi sang X-Templates; ID được đối chiếu theo bản cài `.xtemplates` v3.37.0, chưa đối chiếu HEAD repo X-Templates. Gửi khi chủ dự án yêu cầu.
3. Nội dung trong phạm vi `ed37692..a147236` chưa được xét bài học: cụm SEO mục 28, hoangtien2k3 mục 34, AG-UI (04 §4g.1), OpenDesign telemetry, iphone-control (11).
4. Chưa kiểm, chỉ nhắc tên (ứng viên hồ sơ mới ở mục 22): `lumeland/lume`, `@tweenjs/tween.js`, Fabric.js, gif.js.
5. Hồ sơ `cloudflare/security-audit-skill` đổi nhanh (10 commit riêng ngày 14/12): đọc lại khi cần dùng thật; bài thông báo chính thức của Cloudflare chưa mở được (mục 12 §3m, cập nhật 14/12).

## Quyết định

- 2026-12-14 Đợt X-Templates mốc 2.800: 7 mục `XT-H-164…170` (4 shallower, 2 deeper, 1 not_adding), chỉ chọn các bài học nổi bật của 49 commit thay vì quét hết — lý do: mỗi mục có đối chiếu nguyên văn control; phần chưa xét ghi ở "Tiếp theo" mục 3.
- 2026-12-14 Ghi rõ trong `X-TEMPLATES.md` §4q rằng đối chiếu theo bản cài v3.37.0 — lý do: không đọc được HEAD repo X-Templates trong phiên, không suy diễn commit.
- 2026-12-14 Thêm 7 hồ sơ `animation-library` ở mục 22 §9n và đọc lại `cloudflare/security-audit-skill` tại `d05123a` (mục 12 §3m) — lý do: CONTRIBUTING.md cấm nhân bản hồ sơ; cập nhật tại chỗ, giữ id cũ.
- 2026-12-14 Tiêu đề PR phải đúng dạng `<type>(scope): mô tả` — lý do: guard merge chỉ cho squash khi tiêu đề đúng dạng.
- Nợ kỹ thuật chấp nhận: không có.

## Bàn giao phiên

- Commit cuối trên nhánh chính: `89059e3795f4aa609028c21e80f64dd7eeed63ff` (squash PR #220; tổ tiên của `main`) · CI: xanh (`markdownlint`, `catalog (json + csv)`).
- Đã merge trong phiên: #215, #216 (mục 06), #217 (mục 22 §9n), #218 (mục 12 §3m), #219 (bàn giao), #220 (X-Templates mốc 2.800). Catalog 2.804 hồ sơ; `data/xt-handoff.json` có 170 mục.
- Lệnh kiểm nhanh: `python3 -I scripts/check_catalog.py` → exit 0 (2.804 hồ sơ); `python3 -I scripts/test_check_catalog.py` → OK; `python3 -I scripts/build_catalog_views.py --check` → OK (2026-12-14).
- Đang chặn: không.
- Việc dở chưa commit: không.
- Câu hỏi cần người: có gửi đề xuất `XT-H-164…167` sang X-Templates không.
