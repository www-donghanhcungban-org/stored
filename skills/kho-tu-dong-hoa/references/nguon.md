# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Hai script là của kho, mới thử với dữ liệu tự dựng, **chưa thử với luồng n8n hay hóa đơn thật**. Chưa chạy lại n8n, Temporal, Cloudflare. Câu SQL giữ khóa đã thử logic trên SQLite, chưa thử trên PostgreSQL.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) `f370a6c` | `n8n-error-handling`, `n8n-expression-syntax`, `n8n-node-configuration` (bẫy từng nút, nút có sẵn), `n8n-validation-expert` (bảng rà), `n8n-subworkflows`, `n8n-self-hosting`, `n8n-workflow-patterns` (lịch, webhook), `n8n-agents` (duyệt) | MIT | Nhánh lỗi hai bước, lỗi thành `null`, nút bỏ dữ liệu im lặng, khóa mã hóa |
| [temporalio/skill-temporal-developer](https://github.com/temporalio/skill-temporal-developer) `db4cbca` | `SKILL.md`; `references/core/`: tính tất định, bẫy, mẫu, phiên bản, hàng đợi, gỡ lỗi | MIT | Phát lại, sửa mã khi còn việc đang chạy, giới hạn, đếm số lần |
| [cloudflare/skills](https://github.com/cloudflare/skills) `632f781` | `workflows`, `queues`, `cloudflare-email-service` (khả năng tới hộp thư) | Apache-2.0 | Kiểm rồi ghi không phải chống trùng; ngưỡng trả lại và khiếu nại |
| [google/skills](https://github.com/google/skills) `d2539b3` | `application-integration-authoring`, phần tạm dừng của `application-integration-troubleshooting` | Apache-2.0 | Phát hành bản mới hủy hồ sơ đang chờ, trần 31 ngày |
| [wshobson/agents](https://github.com/wshobson/agents) `6bd8827` | `workflow-orchestration-patterns`, `saga-orchestration`, `billing-automation` | MIT | Đăng ký bù trước khi làm, ngày gốc của chu kỳ, khóa cho mỗi lần thu |
| [stripe/ai](https://github.com/stripe/ai) `335fe82` | Phần webhook | MIT | Chữ ký trên thân gốc |

Đọc thêm, không lấy nội dung: [triggerdotdev/skills](https://github.com/triggerdotdev/skills), vì ở commit `3935725` repo không có tệp giấy phép.

## Chỗ các nguồn trái nhau, đã chọn

| Điểm | Nguồn nói | Chọn |
|---|---|---|
| Khóa chống trùng của activity | Temporal liệt kê "workflow id + tên activity + số lần thử" | Bỏ số lần thử: có nó thì mỗi lần thử là khóa mới |
| Khóa khi thu tiền lại | wshobson: mỗi lần thu một khóa | Đúng, và không trái dòng trên: "lần thu" là quyết định nghiệp vụ, "lần thử" là máy chạy lại |
| Kiểm rồi mới làm | Temporal coi là một mẫu; Cloudflare: không bảo đảm | Chèn giữ chỗ với ràng buộc duy nhất |
| Tự thử lại | n8n-skills: bật cho mọi nút mạng, gồm Slack, Gmail | Bật cho thao tác đọc; thao tác ghi phải có khóa chống trùng |
| Chống chạy chồng | n8n-skills: đọc khóa Redis, chưa có thì đặt | Một câu nguyên tử, có chủ khóa |
| Mốc đồng bộ | Mẫu n8n-skills: ghi `NOW()` khi xong | Giá trị sửa cuối lớn nhất của nguồn, có đoạn lùi |
| Đăng ký bước bù | Temporal: khi bước hoàn tất; wshobson: trước khi chạy | Trước, và bước bù chịu được "chưa có gì" |
| DMARC | Cloudflare gợi ý `p=quarantine` ngay | `p=none` trước nếu tên miền đang có nơi gửi khác |
| `$env` trong n8n | Hai tệp của cùng bộ nói khác nhau: dùng được, và luôn lỗi | Không dựa vào; để giá trị ở credential |

## Đính chính so với nguồn

Tra lại ngày 27/12/2026:

| Nguồn nói, hoặc hay hiểu sai | Thực tế | Căn cứ |
|---|---|---|
| n8n-skills: `queryReplacement` là chuỗi ngăn bằng dấu phẩy | Nhận cả mảng. Ở bản nút Postgres 2.5–2.7, giá trị chứa dấu phẩy bị tách thêm; từ 2.8 mỗi biểu thức là một giá trị | [Mã nút Postgres](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/Postgres/v2/actions/database/executeQuery.operation.ts) |
| Tham số `$1` tới CSDL đúng như đã truyền | Nút MySQL từ bản 2.3 chuyển mọi giá trị đổi được sang số, nên mất số 0 đầu. Đọc từ mã, chưa chạy thử | [Mã nút MySQL](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/MySql/v2/actions/database/executeQuery.operation.ts) |
| Hóa đơn sai thì hủy, theo Nghị định 123/2020 | Nghị định 254/2026/NĐ-CP thay từ 1/7/2026 ([EY](https://www.ey.com/vi_vn/technical/tax/tax-and-law-updates/nghi-dinh-254-2026-nd-cp-ve-hoa-don-dien-tu-va-chung-tu-dien-tu)); tờ sai thì điều chỉnh hoặc thay thế ([MISA](https://amis.misa.vn/80258/phuong-phap-huy-hoa-don-dien-tu/)) | Nguồn thứ cấp, **chưa đọc được văn bản gốc** |

Không có trong các skill trên, thêm từ hiểu biết chung nên cần kiểm lại: bộ quét thư tự mở đường dẫn, SPF và DMARC chi tiết, `Remove Duplicates` nhớ lúc mục đi qua, dữ liệu tĩnh không lưu khi chạy tay, bốn phần khóa hóa đơn, tên thẻ XML của hóa đơn điện tử Việt Nam, số kiểm tra của mã số thuế, mã 12 số cho cá nhân, lừa đổi số tài khoản.

Thêm từ trang [tự động hóa theo 13 loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/12-tu-dong-hoa-chi-tiet.md) của kho.
