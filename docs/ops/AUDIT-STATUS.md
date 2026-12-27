# AUDIT-STATUS — stored

> Cập nhật: 2026-12-27 · Báo cáo gần nhất: chưa có. Sổ này mở để ghi nợ review của PR #274; đợt audit 27/12 không quét theo 13 nhóm dưới đây.

## Nhóm

| # | Mã | Nhóm | Trạng thái | SHA | Ngày | Ghi chú |
|---|---|---|---|---|---|---|
| 1 | ARCH | Kiến trúc & ranh giới | chưa quét | | | |
| 2 | SEC | Bảo mật | chưa quét | | | |
| 3 | CODE | Chất lượng mã | chưa quét | | | |
| 4 | TEST | Kiểm thử | chưa quét | | | |
| 5 | PERF | Hiệu năng | chưa quét | | | |
| 6 | A11Y | A11y & UX | chưa quét | | | |
| 7 | DEP | Phụ thuộc | chưa quét | | | |
| 8 | CI | CI/CD | chưa quét | | | |
| 9 | DOC | Tài liệu | chưa quét | | | |
| 10 | DATA | Dữ liệu | chưa quét | | | |
| 11 | CFG | Cấu hình & bí mật | chưa quét | | | |
| 12 | XFEAT | Thống nhất chéo tính năng | chưa quét | | | |
| 13 | HAR | Harness & quy trình agent | chưa quét | | | |

## Phát hiện

| ID | Mức | Trạng thái | Tóm tắt | Bằng chứng | Gate | Ghi chú |
|---|---|---|---|---|---|---|
| AUD-CODE-001 | 🔴 | đã sửa | `soi_plan.py` không báo cổng 22/5432 mở ra internet khi nhóm bảo mật đã có sẵn một luật mở | đo được: ca egress mở sẵn thêm ingress 22 → nay CHẶN, exit 1 | `python3 -I skills/kho-devops/scripts/soi_plan.py --tu-kiem` | nợ-review: #274; sửa ở 270e739c13256d4c4123f850ffc2064e08541737 |
| AUD-CODE-002 | 🟠 | mở | `kho-backend` bước 5 chỉ đòi hết LỖI, nên `ALTER COLUMN … TYPE` và khối DO (báo XEM) đi qua | đo được: `ALTER TABLE don ALTER COLUMN ma TYPE varchar(20)` → XEM, exit 0 | `tay: bước 5 của skills/kho-backend/SKILL.md đòi trả lời từng dòng XEM` | nợ-review: #274 |
| AUD-CODE-003 | 🟠 | mở | `soi_migration.py` im với DELETE/UPDATE trong CTE và `LOCK TABLE` | đo được: `WITH m AS (DELETE FROM don RETURNING *) …` → exit 0 | `python3 -I skills/kho-backend/scripts/soi_migration.py --tu-kiem` | nợ-review: #274 |
| AUD-CODE-004 | 🟠 | mở | `kiem_ke_hoach.py` bỏ qua phụ thuộc viết khác `chờ:` mà không báo, nên hai việc phụ thuộc nhau bị xếp song song | đo được: `chờ : T2` → `đợt 1: T1, T2`, exit 0 | `python3 -I skills/kho-vong-lap-agent/scripts/kiem_ke_hoach.py --tu-kiem` | nợ-review: #274 |
| AUD-CODE-005 | 🟠 | mở | `kiem_ke_hoach.py` nhận `bằng chứng: chưa chạy` hoặc `TODO` là bằng chứng | đo được: việc `[x]` có `bằng chứng: TODO` → exit 0 | `python3 -I skills/kho-vong-lap-agent/scripts/kiem_ke_hoach.py --tu-kiem` | nợ-review: #274 |
| AUD-DOC-001 | 🟠 | mở | `n8n.md` khuyên `LPAD($1, 10, '0')` cho mã số thuế, cắt mất mã 12–13 số và mã chi nhánh | đo được: mô phỏng nút n8n, `0101234567-001` → `0101234567` | `tay: skills/kho-tu-dong-hoa/references/n8n.md không còn lời khuyên LPAD` | nợ-review: #274 |
| AUD-CODE-006 | 🟠 | mở | 29/32 script của skill dừng giữa chừng khi stdout không phải UTF-8 (hay gặp trên Windows) | đo được: `PYTHONIOENCODING=cp1252` → UnicodeEncodeError | `python3 -I scripts/check_skills.py` | nợ-review: #274 |
| AUD-CODE-007 | 🟢 | mở | Chín gợi ý nhỏ: `soi_migration`, `kiem_cong_cu`, `kiem_bang`, `thi_nghiem`, `kiem_ban_dich`, test và phạm vi của `check_skills`, ranh giới hai chiều trong description | đo được: review PR #274, mục G1–G9 | | nợ-review: #274 |
