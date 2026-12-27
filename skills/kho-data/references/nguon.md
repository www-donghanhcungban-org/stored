# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Hai script là của kho. Lệnh dbt, BigQuery, ClickHouse, Airflow lấy từ nguồn, **chưa chạy lại**.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [dbt-labs/dbt-agent-skills](https://github.com/dbt-labs/dbt-agent-skills) `b8facde` | `using-dbt-for-analytics-engineering` (kèm references), `running-dbt-commands`, `building-dbt-semantic-layer`, `answering-natural-language-questions-with-dbt`, `adding-dbt-unit-test` (phần nạp dần), `troubleshooting-dbt-job-errors` | Apache-2.0 | Khám bảng, xếp tầng phép kiểm, cờ lệnh, thứ tự nguồn khi hỏi bằng lời |
| [google/skills](https://github.com/google/skills) `d2539b3` | `bigquery-optimization` (SQL, phân vùng), `bigquery-migration-validator` (kèm `investigation`), `managed-airflow-dag-authoring` | Apache-2.0 | `MERGE` có cắt phân vùng, ba lớp đối soát, bảng đọc dấu vết |
| [ClickHouse/agent-skills](https://github.com/ClickHouse/agent-skills) `2ffc335` | `clickhouse-best-practices` (các tệp `rules/`), `clickhouse-schema-advisor` | Apache-2.0 | Cỡ lô, bỏ trùng, khung nhìn vật hóa, trần truy vấn |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) `e4e38c1` | `exploratory-data-analysis`, `statistical-analysis`, `statistical-power`, `polars` (kèm chuyển từ pandas), `timesfm-forecasting` (kèm quy trình, chuẩn bị dữ liệu) | MIT; riêng `timesfm-forecasting` Apache-2.0 | Đơn vị quan sát, Welch, khóa rỗng khi nối, lùi điểm cắt, khoảng danh nghĩa |
| [wshobson/agents](https://github.com/wshobson/agents) `6bd8827` | `dbt-transformation-patterns`, `data-quality-frameworks`, `airflow-dag-patterns`, `kpi-dashboard-design`, `forecast-audit` | MIT | `microbatch`, công thức giữ chân và chi phí mỗi khách, so dự báo trên điểm chung |

## Chỗ các nguồn trái nhau, đã chọn

| Điểm | Nguồn nói | Chọn |
|---|---|---|
| Giá trị thiếu | ClickHouse: tránh `Nullable`, ví dụ tuổi mặc định 0; K-Dense: thiếu và 0 thật phải tách | Tách. Cột đo giữ `NULL`; mặc định 0 chỉ cho bộ đếm |
| Dòng thiếu trong luồng mẫu | wshobson: `dropna()` cả bảng; K-Dense: không tự lọc | Không lọc im lặng; đếm và ghi lại |
| Mốc nạp dần | Ví dụ trong skill unit test của dbt dùng `>`; wshobson dùng `>=` rồi gộp | `>=`, thêm đoạn lùi |
| Lọc `NULL` trong `NOT IN` | Google: tối ưu tốc độ | Là chuyện **đúng sai**: có `NULL` thì kết quả rỗng, thêm bộ lọc sẽ đổi kết quả |
| Gộp sẵn chỉ số | dbt: tránh, để tầng chỉ số tính; wshobson, ClickHouse: nên gộp cho nhanh | Gộp được nếu chỉ chứa thành phần cộng được |
| Ngưỡng cảnh báo | wshobson: lệch quá 2 độ lệch chuẩn của 30 ngày | So với cùng thứ trong tuần; cách kia nhầm khi có nhịp tuần |
| `depends_on_past` | wshobson: không dùng | Không dùng, trừ bảng lũy kế |
| Kiểm giả định | Bảng tổng quát của K-Dense: luôn kiểm trước; phần thân: đừng đổi phép thử theo p của chẩn đoán | Chọn phép thử từ đầu, chẩn đoán để biết giới hạn |

Phép trừ ngày theo từng kho đối chiếu ngày 27/12/2026 với tài liệu [macro của dbt](https://docs.getdbt.com/reference/dbt-jinja-functions/cross-database-macros), [mã `dateadd` của dbt-bigquery](https://github.com/dbt-labs/dbt-adapters/blob/main/dbt-bigquery/src/dbt/include/bigquery/macros/utils/dateadd.sql) và [hàm TIMESTAMP của BigQuery](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/timestamp_functions); chưa chạy trên BigQuery.

Không có trong các skill trên, thêm từ hiểu biết chung nên cần kiểm lại: giao dịch dài mang mốc cũ, gộp khung nhìn vật hóa với bảng `ReplacingMergeTree`, tỷ lệ chia nhóm lệch trong A/B, tổng của khoảng dự báo, so theo ngày cách Tết.

Thêm từ trang [dữ liệu theo 18 loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/08-data-chi-tiet.md) của kho.
