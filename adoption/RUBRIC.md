<!-- File sinh tự động bởi scripts/build_adoption.py; sửa data/projects.json rồi chạy lại. -->

# Thang điểm v1: 1-10, giữ từ 6

Điểm = **khả năng áp dụng** (0-3) + **bằng chứng** (0-4) + **quyền tái dùng** (0-2) + **không có cờ rủi ro** (0-1), rồi áp trần. Tất cả đọc từ trường có sẵn của `data/projects.json`; tính lại bằng `python3 -I scripts/build_adoption.py`.

| Tiêu chí | Điểm | Cách tính |
|---|---|---|
| Khả năng áp dụng | 0-3 | Hạng danh mục: A = 2 (skill, harness, giao thức, cổng chất lượng, bộ nhớ, sandbox, eval, bảo mật, agent, quy trình), B = 1 (công cụ/thư viện tích hợp được), C = 0 (tài liệu học, danh sách tuyển chọn, miền chuyên biệt, công cụ đóng, huấn luyện model). Cộng 1 nếu ghi chú nêu bề mặt tích hợp (SKILL.md, MCP, CLI, hook, plugin, SDK, API, docker, npm, pip). Tối đa 3 |
| Bằng chứng | 0-4 | `docs-read` 0 (mới đọc tài liệu, chưa đủ để áp dụng), `code-read` 3, `checks-run`/`reproduced` 4 |
| Quyền tái dùng | 0-2 | Mã nguồn mở, license dễ dãi (MIT, Apache, BSD, ISC, CC0, Unlicense…) 2; copyleft hoặc có phần license riêng 1; không license, độc quyền, phi thương mại, source-available 0 |
| Không có cờ rủi ro | 0-1 | 1 nếu ghi chú không có: đã archive/ngừng bảo trì, "(chưa xác minh)", phần mang license riêng, không có LICENSE |

**Trần:** hồ sơ có cờ archive tối đa 5; không có quyền tái dùng rõ (0 điểm quyền) tối đa 7. Mọi điểm nằm trong khoảng 1-10.

**Giới hạn đã biết**

- Hồ sơ chỉ `docs-read` tối đa 6 điểm (cần hạng A, có bề mặt tích hợp, license dễ dãi, không cờ rủi ro); điểm 10 đòi hỏi bằng chứng đã chạy kiểm (hiện gần như chưa có). Muốn nâng một mục: đọc mã và ghi `code-read` theo [CONTRIBUTING.md](../CONTRIBUTING.md).
- Số sao không được tính (catalog ghi rõ sao không đại diện chất lượng).
- Hồ sơ cũ mới ở mức `docs-read` có điểm bằng chứng thấp hơn mã đã đọc; đọc mã thêm sẽ nâng điểm, đây là chủ ý để ưu tiên việc đọc lại.
- Hạng danh mục là xấp xỉ: một công cụ hạng C có thể rất hợp một dự án cụ thể. Tra catalog đầy đủ khi tác vụ của bạn không có trong lớp này.
- Chuỗi license và ghi chú là văn bản tự do; phân loại bằng mẫu chuỗi có thể sai ở ca lạ. Sai lệch thì sửa hồ sơ gốc, không sửa điểm bằng tay.
