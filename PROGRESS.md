# PROGRESS.md — stored

> Giai đoạn hiện tại: bảo trì kho hồ sơ · Cập nhật: 2026-12-14 · Nhánh: seeker/loving-brown-8f42w6

## Đang làm

- Không có việc dở. Không còn PR nào đang mở ngoài PR bàn giao này.

## Tiếp theo

1. Mốc X-Templates: `check_catalog.py` nhắc đã vượt 2.800 hồ sơ (mốc đã xử lý: 2.700; mốc 2.750 cũng chưa làm). Làm một đợt bàn giao `data/xt-handoff.json` + `X-TEMPLATES.md` rồi đặt `meta.suggest_milestone = 2800`.
2. Chưa kiểm, chỉ nhắc tên (ứng viên hồ sơ mới ở mục 22): `lumeland/lume`, `@tweenjs/tween.js`, Fabric.js, gif.js.
3. Hồ sơ `cloudflare/security-audit-skill` đổi nhanh (10 commit riêng ngày 14/12): đọc lại khi cần dùng thật; bài thông báo chính thức của Cloudflare chưa mở được (mục 12 §3m, cập nhật 14/12).

## Quyết định

- 2026-12-14 Thêm 7 hồ sơ `animation-library` (Konva, Two.js, gifenc, Shifty, Lume, TweenJS, Ola) ở mục 22 §9n, mức `code-read`; 7 repo còn lại của bài đã có hồ sơ nên không nhân bản — lý do: CONTRIBUTING.md cấm nhân bản cùng hồ sơ.
- 2026-12-14 Đọc lại `cloudflare/security-audit-skill` tại `d05123a` (mục 12 §3m) thay vì thêm hồ sơ mới, vì repo đã có hồ sơ — lý do: cập nhật `projects.json` tại chỗ, giữ id cũ; ghi chú lại PLAYBOOK 1.5 vì README upstream không còn `npx skills add`.
- 2026-12-14 Đổi tiêu đề PR #215, #216, #217 sang dạng `<type>(scope): mô tả` — lý do: guard merge chỉ cho squash khi tiêu đề đúng dạng; nội dung PR không đổi.
- Nợ kỹ thuật chấp nhận: không có.

## Bàn giao phiên

- Commit cuối trên nhánh chính: `68737086f7c4a92933ab974068b5a6f626ff4ec9` (squash PR #218; tổ tiên của `main`) · CI: xanh (`markdownlint`, `catalog (json + csv)`).
- Đã merge trong phiên: #215, #216 (mục 06), #217 (mục 22 §9n, 7 hồ sơ), #218 (mục 12 §3m, đọc lại security-audit-skill). Catalog 2.804 hồ sơ.
- Lệnh kiểm nhanh: `python3 -I scripts/check_catalog.py` → exit 0 (2.804 hồ sơ); `python3 -I scripts/test_check_catalog.py` → OK; `python3 -I scripts/build_catalog_views.py --check` → OK (2026-12-14).
- Đang chặn: không.
- Việc dở chưa commit: không.
- Câu hỏi cần người: có làm đợt X-Templates mốc 2.800 trong phiên sau không.
