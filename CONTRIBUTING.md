# Đóng góp và đính chính

Đề xuất một repo, một chuẩn hoặc sửa một nhận định bằng link nguồn gốc, vấn đề nó giải quyết, khác biệt với hồ sơ đã có và lý do đáng khảo sát. Tìm trong `data/projects.json` trước; cùng upstream có thể có nhiều thực thể nhưng không nhân bản cùng hồ sơ chỉ để xuất hiện ở nhiều mục.

Đọc [WORKFLOW.md](WORKFLOW.md), [METHOD.md](METHOD.md) và [TEMPLATE.md](TEMPLATE.md). Khi thêm/sửa hồ sơ:

- Đọc LICENSE thật, file triển khai/callsite và CI tại commit được ghi; phân biệt tuyên bố của tác giả với điều tự xác minh.
- Nêu ít nhất 2–4 lựa chọn cùng loại hoặc dẫn bảng so sánh đã có. Ghi giới hạn, điều kiện license, dữ liệu rời máy và điểm chưa chạy khi liên quan.
- Giữ ID/neo cũ ổn định; thêm mục con hoặc đính chính tại chỗ. Hồ sơ cũ thiếu metadata không được tự gán mức code-read.
- Gán `category` và (khi category có danh mục con) `subcategory` theo `data/taxonomy.json`; sinh lại `catalog/` bằng `scripts/build_catalog_views.py`. Thêm `summary`, `integration`, và `maintenance` khi có căn cứ (xem [TEMPLATE.md](TEMPLATE.md)).
- Cập nhật Markdown, JSON, CSV, nguồn và mục lục cùng một PR. Với thay đổi lớn, thêm tuyến đọc chéo; bàn giao bài học X-Templates theo hợp đồng hiện có.
- Tóm tắt bằng lời của người đóng góp, không chép nguyên bài viết hoặc nội dung prompt có quyền không rõ. License upstream không tự cấp quyền cho asset/dataset/model của bên khác.
- Nêu quan hệ với dự án được giới thiệu hoặc lợi ích liên quan nếu có; đính chính claim sai cần nguồn cho phiên bản cụ thể.

Kiểm trước PR:

```bash
python3 -I scripts/check_catalog.py
python3 -I scripts/test_check_catalog.py
python3 -I scripts/build_catalog_views.py --check
python3 -I scripts/build_adoption.py --check
python3 -I scripts/test_build_adoption.py
python3 -I scripts/build_exemplars.py --check
python3 -I scripts/test_build_exemplars.py
python3 -I scripts/test_stored_kb.py
python3 -I scripts/check_skills.py
python3 -I scripts/test_check_skills.py
python3 -I scripts/check_links.py
python3 -I scripts/test_check_links.py
npx --yes markdownlint-cli2 '**/*.md'
```

Các kiểm trên chạy trên chính kho; không cần cài/chạy code của dự án được khảo sát. Không đặt app, skill, plugin hoặc demo thực thi của dự án được khảo sát trong kho; ngoại lệ là hai thứ kho tự viết: thư viện tra cứu `src/stored_kb` (chỉ đọc dữ liệu kho, không phụ thuộc ngoài, có test trong CI) và skill tổng ở `skills/kho-*` (viết lại bằng lời của kho theo [skills/CHUAN.md](skills/CHUAN.md), ghi nguồn kèm commit và giấy phép). Các vấn đề của repo ngoài được mô tả như dữ kiện nghiên cứu; việc sửa thuộc repo đó.

Nội dung tự biên soạn và script của kho phát hành theo giấy phép MIT (xem [LICENSE](LICENSE) và [NOTICE](NOTICE)); đóng góp được gộp vào kho theo cùng giấy phép. Không suy giấy phép của dự án được dẫn sang nội dung của kho, và MIT của kho không cấp quyền gì với dự án, tài liệu, ảnh hay nhãn hiệu của bên khác.
