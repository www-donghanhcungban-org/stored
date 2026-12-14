# PROGRESS.md — stored

> Giai đoạn hiện tại: bảo trì kho hồ sơ · Cập nhật: 2026-12-14 · Nhánh: seeker/loving-brown-8f42w6

## Đang làm

- Không có việc dở. Đợt "14 repo cho agent làm UI động" (bài X của @maxinspo) đã xong và đẩy lên nhánh, chưa mở PR.

## Tiếp theo

1. Mở PR từ `seeker/loving-brown-8f42w6` vào `main` khi người dùng yêu cầu (WORKFLOW.md bước 8: mở nháp, bật auto-merge ngay sau khi tạo).
2. Mốc X-Templates: `check_catalog.py` nhắc đã vượt 2.800 hồ sơ (mốc đã xử lý: 2.700; mốc 2.750 cũng chưa làm). Làm một đợt bàn giao `data/xt-handoff.json` + `X-TEMPLATES.md` rồi đặt `meta.suggest_milestone = 2800`.
3. Chưa kiểm, chỉ nhắc tên: `lumeland/lume`, `@tweenjs/tween.js`, Fabric.js, gif.js (ứng viên hồ sơ mới ở mục 22).

## Quyết định

- 2026-12-14 Thêm 7 hồ sơ vào category `animation-library`, section 22 (Konva, Two.js, gifenc, Shifty, Lume, TweenJS, Ola), mức `code-read`; 7 repo còn lại của bài đã có hồ sơ nên không nhân bản — lý do: CONTRIBUTING.md cấm nhân bản cùng hồ sơ.
- 2026-12-14 Không sửa hồ sơ cũ của 7 repo đã có (chỉ ghi lại ★ ngày 14/12 trong §9n.1) — lý do: chưa đọc lại mã nên không được đổi ngày/mức kiểm.
- Nợ kỹ thuật chấp nhận: không có.

## Bàn giao phiên

- Commit cuối trên nhánh làm việc: xem `git log -1` của nhánh `seeker/loving-brown-8f42w6` (chưa vào `main`) · CI: chưa chạy (chưa có PR).
- Lệnh kiểm nhanh: `python3 -I scripts/check_catalog.py` → exit 0 (2.803 hồ sơ); `python3 -I scripts/test_check_catalog.py` → OK; `python3 -I scripts/build_catalog_views.py --check` → OK; `npx --yes markdownlint-cli2` trên 5 file đã sửa → 0 lỗi (2026-12-14).
- Đang chặn: không.
- Việc dở chưa commit: không.
- Câu hỏi cần người: có mở PR luôn không; có làm đợt X-Templates mốc 2.800 trong phiên sau không.
