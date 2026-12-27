# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Các bước chưa được chạy lại trên dự án thật.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [qdrant/skills](https://github.com/qdrant/skills) `f4baed7` | `qdrant-search-quality/diagnosis`, `search-strategies`, `hybrid-search/combining-searches`, `qdrant-multitenancy`, `qdrant-model-migration` | Apache-2.0 | Tách lỗi chỉ mục khỏi lỗi model, thứ tự chỉnh, khoảng tin cậy, chia khách, đổi model không dừng |
| [timescale/pg-aiguide](https://github.com/timescale/pg-aiguide) `973ba41` | `pgvector-semantic-search`, `postgres-hybrid-text-search` | Apache-2.0 | Cấu hình pgvector, quét lặp, chiến lược lọc, ứng viên mỗi bên |
| [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills) `80d5f7b` | `evaluate-rag` | Apache-2.0 | Đo riêng tìm và trả lời, câu gài, bảng chẩn đoán |
| [muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) `0129d83` | `retrieval-diagnostics` | MIT | Lần từng chặng, `null` khác `[]`, thử đổi giá trị |
| [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) `87435c9` | `testing-prompt-injection-in-rag-pipelines` | Apache-2.0 | Loại tài liệu gài trong bộ thử |

Đính chính so với bản clone, theo tài liệu chính thức đọc 27/12/2026:

- [pgvector 1.0.0](https://github.com/pgvector/pgvector/blob/master/CHANGELOG.md): quét lặp HNSW bật sẵn, `strict_order`, bỏ PostgreSQL 13 và 14. Hướng dẫn tự bật `relaxed_order` chỉ hợp với 0.8.x.
- [Qdrant 1.21](https://skills.qdrant.tech/md/documentation/manage-data/indexing/): PiPNN bỏ qua `ef_construct`. [Tham số `idf`](https://skills.qdrant.tech/md/documentation/manage-data/multitenancy/) tính thống kê theo khách.
- PostgreSQL: [RLS không áp cho chủ bảng](https://www.postgresql.org/docs/current/ddl-rowsecurity.html), [`ts_rank` không dùng thống kê toàn kho](https://www.postgresql.org/docs/current/textsearch-controls.html). BM25: README của [pg_textsearch](https://github.com/timescale/pg_textsearch).
- MarkItDown: đọc mã bộ chuyển Excel và danh sách bộ chuyển trên nhánh `main`.

`scripts/do_tim_kiem.py` do kho tự viết; ngoài khoảng tin cậy còn dùng kiểm dấu hai phía, cùng phép với bảng của skill `kho-prompt-danh-gia`.

Phần tiếng Việt, đọc giấy tờ, che thông tin: từ trang [RAG theo 17 loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/07-rag-chi-tiet.md) của kho và nguồn ghi ở đó.
