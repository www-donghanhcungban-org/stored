# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Mẫu mã Playwright, k6, axe và workflow **chưa được chạy lại** trên dự án thật; `scripts/chap_chon.py` có tự kiểm.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [currents-dev/playwright-best-practices-skill](https://github.com/currents-dev/playwright-best-practices-skill) `0b75b58` | `SKILL` (phần đầu), `debugging/flaky-tests`, `core/assertions-waiting`, `testing-patterns/visual-regression`, `infrastructure-ci-cd/parallel-sharding`, `architecture/when-to-mock` | MIT | Phân nhóm chập chờn, dữ liệu theo worker, khẳng định tự thử lại, ảnh trong container, giả ở ranh giới |
| [obra/superpowers](https://github.com/obra/superpowers) `522986d` | `test-driven-development` (và `writing-good-tests`), `systematic-debugging/condition-based-waiting` | MIT | Gọi tên lỗi test bắt, nhìn đỏ, chờ điều kiện, tự đổi mã để thử test, chạy cả bộ |
| [mattpocock/skills](https://github.com/mattpocock/skills) `688f28b` | `tdd`: `SKILL`, `mocking`, `tests` | MIT | Giá trị mong đợi độc lập, vật giả trôi khỏi thật, đi từng lát dọc |
| [grafana/skills](https://github.com/grafana/skills) `dabe5c7` | `k6-perf-test-website/references`: `gotchas`, `test-types` (phần lớn), `slo-design` (phần lớn) | Apache-2.0 | Ngưỡng không mẫu vẫn đạt, máy bắn nghẽn, tải theo lượt tới, ngưỡng theo hành động |
| [masup9/a11y-specialist-skills](https://github.com/masup9/a11y-specialist-skills) `54fda4a` | `auditing-wcag` (và `interactive-checks`, phần đầu), `reviewing-a11y`, `a11y-knowledge/checks-axe`, `evidence-format` (phần đầu) | MIT | Cách đọc kết quả axe, bốn trạng thái, kiểm có tác dụng phụ |
| [garrytan/gstack](https://github.com/garrytan/gstack) `e5d29cc` | `test-audit`, `ci-audit` | MIT | Bốn câu về giá trị test, điều kiện để xóa test, đường dài nhất của CI |
| [trailofbits/skills](https://github.com/trailofbits/skills) `c8b8821` | `mutation-testing` (và `equivalent-mutants`, phần đầu), `property-based-testing` (và `interpreting-failures`) | CC BY-SA 4.0 | Chỉ lấy ý: chứng minh thay đổi vô hại, lọc hết đầu vào, xét tính chất trước khi kết luận mã sai |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) `702dac3` | `ci-cd-and-automation` | MIT | Tệp bị git bỏ qua thiếu ở CI, thứ tự làm nhanh CI |
| [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli) `e21cc1f`, [lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill) `dd47a6a`, [anthropics/skills](https://github.com/anthropics/skills) `719bc4d` (`webapp-testing`), [MigoXLab/webqa-agent](https://github.com/MigoXLab/webqa-agent) `aa156d4` | `SKILL` của từng bộ | Apache-2.0, MIT, Apache-2.0, Apache-2.0 | Dò trang trước khi viết, công cụ do trang khai là dữ liệu lạ, chạy xong khác với đạt |

## Chỗ các nguồn khác nhau

| Chuyện | Chọn |
|---|---|
| `webapp-testing` bắt chờ `networkidle`; playwright-skill khuyên tránh | Tránh. Chờ thứ người dùng thấy |
| superpowers dọn mã ngay trong vòng đỏ xanh; mattpocock để sang lúc rà | Để riêng: vòng đỏ xanh chỉ làm cho đúng, dọn khi đã xanh, commit riêng |
| superpowers đòi xóa mã viết trước test; repo cũ không theo được | Mã đã có: phá tạm một dòng để thấy test đỏ rồi trả lại |
| currents đề xuất lệch ảnh 1% và `retries: 2`, có mẫu `skip` ở CI | Ngưỡng theo số điểm nhỏ; chạy lại một lần để lấy vết; cách ly vẫn chạy, có hạn |
| Cấu hình mẫu của currents chỉ có `retries`, để test đỏ rồi xanh vẫn cho CI xanh | Thêm `failOnFlakyTests` ở CI |
| grafana/skills giả trình duyệt thật để qua lớp chặn bot | Xin người vận hành cho phép địa chỉ máy bắn |

Đối chiếu nguồn chính thức ngày 27/12/2026: `junit.ts`, khai báo kiểu ở nhãn 1.58 và 1.59, trang `failOnFlakyTests` và mục service worker của Playwright; trang "Dropped iterations" và "Running large tests" của k6 (thay cho câu cũ quy mọi lượt rơi cho máy bắn và mốc CPU 90% không có nguồn); tiêu chí 2.5.8 của WCAG 2.2.

Hiểu biết chung, chưa mở lại tài liệu gốc: cách GitHub Actions tính job bị bỏ qua, `pipefail` theo `shell`, mã thoát 5 của pytest, mức 4,5:1 và 3:1 của WCAG 2.2. Bảng số lần chạy là phép tính xác suất, giả định các lần chạy độc lập. Phân tầng và mốc thời gian: từ trang [kiểm thử theo loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/10-kiem-thu-chi-tiet.md) của kho.
