<!-- File sinh tự động bởi scripts/build_adoption.py; sửa data/projects.json rồi chạy lại. -->

# Thang điểm v2: 1-10, giữ từ 6

Điểm = **khả năng áp dụng** (0-3) + **bằng chứng** (0-4) + **quyền tái dùng** (0-2) + **không có cờ rủi ro** (0-1), rồi áp trần. Tất cả đọc từ trường có sẵn của `data/projects.json`; tính lại bằng `python3 -I scripts/build_adoption.py`.

| Tiêu chí | Điểm | Cách tính |
|---|---|---|
| Khả năng áp dụng | 0-3 | Hạng danh mục: A = 2 (skill, harness, giao thức, cổng chất lượng, bộ nhớ, sandbox, eval, bảo mật, agent, quy trình), B = 1 (công cụ/thư viện tích hợp được), C = 0 (tài liệu học, danh sách tuyển chọn, miền chuyên biệt, công cụ đóng, huấn luyện model). Cộng 1 nếu trường `integration` hoặc ghi chú nêu bề mặt tích hợp (SKILL.md, MCP, CLI, hook, plugin, SDK, API, docker, npm, pip); chữ “GitHub API” ghi nguồn số sao không tính. Tối đa 3 |
| Bằng chứng | 0-4 | `docs-read` 0 (mới đọc tài liệu, chưa đủ để áp dụng), `code-read` 3, `checks-run`/`reproduced` 4 |
| Quyền tái dùng | 0-2 | Xét phần lõi đứng đầu chuỗi license: dễ dãi (MIT, Apache, BSD, ISC, CC0, Unlicense…) hoặc được chọn một giấy phép dễ dãi 2; copyleft, hay lõi dễ dãi nhưng có thư mục hoặc phần theo giấy phép khác (enterprise, thương mại, GPL, model, bị sửa đổi) 1; không license, độc quyền, phi thương mại, source-available 0 |
| Không có cờ rủi ro | 0-1 | 1 nếu không có cờ nào: trường `maintenance` là `archived` hoặc `unmaintained`, ghi chú hoặc license có "(chưa xác minh)", lõi dễ dãi nhưng có phần theo giấy phép khác, không có license rõ |

**Trần:** hồ sơ đã lưu trữ hoặc ngừng bảo trì tối đa 5; không có quyền tái dùng rõ (0 điểm quyền) tối đa 7. Mọi điểm nằm trong khoảng 1-10.

**Giới hạn đã biết**

- Hồ sơ chỉ `docs-read` tối đa 6 điểm (cần hạng A, có bề mặt tích hợp, license dễ dãi, không cờ rủi ro); điểm 10 đòi hỏi bằng chứng đã chạy kiểm (hiện gần như chưa có). Muốn nâng một mục: đọc mã và ghi `code-read` theo [CONTRIBUTING.md](../CONTRIBUTING.md).
- Số sao không được tính (catalog ghi rõ sao không đại diện chất lượng).
- Hồ sơ cũ mới ở mức `docs-read` có điểm bằng chứng thấp hơn mã đã đọc; đọc mã thêm sẽ nâng điểm, đây là chủ ý để ưu tiên việc đọc lại.
- Hạng danh mục là xấp xỉ: một công cụ hạng C có thể rất hợp một dự án cụ thể. Tra catalog đầy đủ khi tác vụ của bạn không có trong lớp này.
- `maintenance` lấy từ trạng thái archived của GitHub ở ngày `meta.maintenance_checked_at` và từ câu của chính tác giả; repo ngừng sau ngày đó hoặc ngừng mà không nói thì chưa có cờ.
- Bề mặt tích hợp ưu tiên trường `integration`; hồ sơ chưa có trường thì dò chữ trong ghi chú, nên vài mục được cộng nhầm vì ghi chú nhắc tên tệp như `Cargo.toml`. Mọi hồ sơ từ 5 điểm mà ghi chú không nhắc bề mặt nào đã được đọc README để điền trường (27/12/2026).
- Chuỗi license và ghi chú là văn bản tự do; phân loại bằng mẫu chuỗi có thể sai ở ca lạ. Sai lệch thì sửa hồ sơ gốc, không sửa điểm bằng tay.
