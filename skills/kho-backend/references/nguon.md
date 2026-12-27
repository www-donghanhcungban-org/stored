# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Đoạn SQL của PostgreSQL ghi "đã thử" đã chạy trên bản 16.15 với dữ liệu nhỏ; phần MySQL, Stripe, Redis chưa chạy lại.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [timescale/pg-aiguide](https://github.com/timescale/pg-aiguide) `973ba41` | `postgres-database-migration` (kèm `backfill-strategies`), `design-postgres-tables` | Apache-2.0 | Bảng khóa của DDL, `lock_timeout` hai kiểu, chép theo lô, kiểu dữ liệu |
| [supabase/agent-skills](https://github.com/supabase/agent-skills) `c9be0e9` | `supabase`, `supabase-postgres-best-practices` (các tệp `security-*`, `conn-*`, `lock-*`, `query-*`, `data-upsert`) | MIT | RLS, view, hàm quyền cao, hàng đợi `SKIP LOCKED`, thứ tự khóa |
| [planetscale/database-skills](https://github.com/planetscale/database-skills) `c8f8149` | `mysql` (DDL, khóa, cô lập, kiểu, khóa chính, chữ), `postgres` (PgBouncer, index, vacuum) | MIT | Toàn bộ phần MySQL, rò `SET` qua PgBouncer, chỉ mục hỏng dở |
| [stripe/ai](https://github.com/stripe/ai) `335fe82` | `stripe-best-practices` (`payments`, `billing`, `security`) | MIT | Chọn API, sự kiện phải xử lý, thuế, quyền của khóa |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) `702dac3` | `api-and-interface-design`, `performance-optimization` (phần đệm) | MIT | Khóa chống trùng, ba kết cục, thiết kế khóa đệm |
| [google/skills](https://github.com/google/skills) `d2539b3` | `google-cloud-solution-event-driven-decoupling` (outbox) | Apache-2.0 | Outbox nhận rồi mới gửi, hạn thuê, sai thứ tự |
| [getsentry/skills](https://github.com/getsentry/skills) `6bc9c0e` | `django-access-review`, `django-perf-review`, `security-review/business-logic` | Apache-2.0 | Lần theo mã số để tìm lỗ quyền, N+1 trong bộ xuất dữ liệu |
| [wshobson/agents](https://github.com/wshobson/agents) `6bd8827` | `auth-implementation-patterns`, `stripe-integration`, `python-background-jobs`, `saga-orchestration` | MIT | Cấu hình Celery; phần đăng nhập và webhook dùng làm ví dụ để tìm lỗi |
| [ClickHouse/agent-skills](https://github.com/ClickHouse/agent-skills) `2ffc335` | `clickhouse-managed-postgres-rca` | Apache-2.0 | Phân loại dấu hiệu chậm |
| [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) `87435c9` | `configuring-oauth2-authorization-flow` | Apache-2.0 | PKCE, `state`, mã làm mới dùng một lần |

## Chỗ các nguồn trái nhau, đã chọn

| Điểm | Nguồn nói | Chọn |
|---|---|---|
| `ADD COLUMN … DEFAULT now()` | pg-aiguide: ghi lại cả bảng | Không ghi lại. Đã thử: tệp dữ liệu của bảng không đổi, còn `clock_timestamp()` thì đổi |
| `lock_timeout` cho mọi DDL ở bản thật | pg-aiguide | Trừ `CONCURRENTLY`, đặt 0. Đã thử: hết hạn khi chờ giao dịch cũ để lại chỉ mục `indisvalid = f` |
| Thêm cột `GENERATED … STORED` bằng `ALTER TABLE` | pg-aiguide (`design-postgres-tables`): cho như việc thường | Ghi lại cả bảng. Đã thử, khớp [tài liệu ALTER TABLE](https://www.postgresql.org/docs/current/sql-altertable.html) |
| Nhận việc `SKIP LOCKED` | Supabase: `WHERE id = (… LIMIT 1 …)`, chỉ một việc | Nhiều việc thì `WITH … AS MATERIALIZED`. Đã thử: đổi `=` thành `IN` làm `LIMIT` mất tác dụng, xem [BUG #15715](https://www.postgresql.org/message-id/17074.1553696061@sss.pgh.pa.us) |
| View và RLS | Supabase: view bỏ qua RLS | View xét RLS theo chủ view; dưới `FORCE` có thể ra 0 dòng. Đã thử |
| `SET NOT NULL … NOT VALID` | pg-aiguide: dùng từ bản 18 | Dùng cách `CHECK`, chạy từ 12 trở đi |
| Dừng chép khi 0 dòng | pg-aiguide, ví dụ có theo dõi tiến độ | Dừng theo `max(id)`. Đã thử: cách kia bỏ sót 100 dòng sau khoảng trống |
| Đặt mã khách cho RLS | Supabase: `SET` mức phiên; PlanetScale: cấm `SET` qua PgBouncer | `set_config(…, true)` trong giao dịch |
| `LOCK=NONE` cho mọi `ALTER` MySQL | PlanetScale | Chỉ đi với `INPLACE`; `INSTANT` không nhận |
| Khử trùng webhook | wshobson: kiểm, làm, đánh dấu; Addy Osmani: chèn trước | Chèn trước |
| Khóa hai tài khoản khi chuyển tiền | Sentry: gửi rồi nhận; Supabase: theo `id` | Theo `id` |
| Thu tiền trong giao dịch giữ hàng | Sentry: trong; Supabase: ngoài | Ngoài, kèm hạn giữ hàng |

Không có trong các skill trên, thêm từ hiểu biết chung nên cần kiểm lại với tài liệu gốc: đơn vị tiền của Stripe và VNPay cho VND, `visibility_timeout` và `noeviction` của Redis, `lock_wait_timeout` của MySQL, luật gộp tài khoản theo email.

Các ngưỡng của OWASP, khuôn lỗi RFC 9457, `40001`: từ trang [backend theo 18 loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/08-backend-chi-tiet.md) của kho và nguồn ghi ở đó.
