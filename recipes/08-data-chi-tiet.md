# 08 · Dữ liệu theo từng loại việc

Hạng mục `data` tách thành 18 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung và câu giao việc nằm ở [trang nhóm 08](08-backend-du-lieu.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất, hãy đo lại trên dữ liệu của bạn. Công cụ là thứ nên thử trước; kho chưa cài chạy chúng.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Nền | [1 Chọn nơi lưu](#1-chọn-nơi-lưu-và-máy-tính-toán) · [2 Tệp và lakehouse](#2-tệp-parquet-và-lakehouse) · [3 Vận hành PostgreSQL](#3-vận-hành-postgresql) |
| Đưa dữ liệu vào | [4 Nạp từ API, CSDL](#4-nạp-dữ-liệu-từ-api-và-csdl) · [5 Đồng bộ thay đổi](#5-đồng-bộ-thay-đổi-cdc) · [6 Thu thập web](#6-thu-thập-từ-web) |
| Biến đổi và tin cậy | [7 Mô hình hóa](#7-mô-hình-hóa-và-biến-đổi) · [8 Kiểm chất lượng](#8-kiểm-chất-lượng) · [9 Điều phối, chạy lại](#9-điều-phối-và-chạy-lại) · [10 Nguồn gốc, hợp đồng](#10-nguồn-gốc-và-hợp-đồng-dữ-liệu) |
| Dùng dữ liệu | [11 Định nghĩa chỉ số](#11-định-nghĩa-chỉ-số) · [12 Dashboard](#12-dashboard-và-báo-cáo) · [13 Biểu đồ](#13-biểu-đồ) · [14 Phân tích một lần](#14-phân-tích-một-lần-và-notebook) · [15 Hỏi bằng lời](#15-hỏi-dữ-liệu-bằng-lời) |
| Dự đoán | [16 Model dữ liệu bảng](#16-model-trên-dữ-liệu-bảng) · [17 Dự báo chuỗi thời gian](#17-dự-báo-chuỗi-thời-gian) · [18 Dữ liệu tài chính](#18-thử-chiến-lược-tài-chính) |

**Thứ tự cho dự án mới:** 11 → 1 → 4 → 7 → 8 → 12 → 9. Viết định nghĩa chỉ số trước, vì nó quyết định cần nạp gì.

## Nền

### 1. Chọn nơi lưu và máy tính toán

1. **Chuẩn bị:** dung lượng hôm nay và sau một năm, số người truy vấn cùng lúc, độ tươi cần có, 5 truy vấn thật.
2. **Bắt đầu từ:** thứ nhỏ nhất đủ dùng. Một người phân tích trên một máy: [duckdb/duckdb](../15-ai-for-data/README.md#ch-duckdb) hoặc [pola-rs/polars](../15-ai-for-data/README.md#ch-polars). Đã có PostgreSQL và dữ liệu vừa phải: dùng bản sao chỉ đọc.
3. **Làm:** chạy 5 truy vấn thật trên dữ liệu cỡ thật → chỉ đổi khi có số. Nhiều sự kiện, nhiều người truy vấn: [ClickHouse/ClickHouse](../34-backend-data-identity-integration/README.md#anhkysuai-clickhouse-clickhouse). Chuỗi thời gian trong PostgreSQL: [timescale/timescaledb](../34-backend-data-identity-integration/README.md#anhkysuai-timescale-timescaledb), đọc phần giấy phép riêng. Kết quả luôn cập nhật từ luồng: [risingwavelabs/risingwave](../15-ai-for-data/README.md#n2-risingwave).
4. **Đạt khi:** 5 truy vấn đạt thời gian đặt trước với số người thật; biết chi phí tháng; đã thử xuất toàn bộ dữ liệu ra định dạng mở.
5. **Bàn giao:** bảng so sánh có số, lý do chọn, điều kiện sẽ đổi.
6. **Theo dõi:** dung lượng, truy vấn chậm nhất, chi phí mỗi truy vấn.

**Hay hỏng:** dựng cụm phân tán cho 20 GB; cho nhiều tiến trình cùng ghi một tệp DuckDB, trong khi ở chế độ nhúng DuckDB chỉ cho [một tiến trình ghi hoặc nhiều tiến trình chỉ đọc](https://duckdb.org/docs/2.0/connect/concurrency.html), nhiều tiến trình cùng ghi phải qua giao thức Quack của bản 2.0; chạy báo cáo nặng trên CSDL đang bán hàng.

### 2. Tệp Parquet và lakehouse

1. **Chuẩn bị:** ai ghi, ai đọc, cần sửa hay xóa từng dòng không, cần xem lại phiên bản cũ không.
2. **Bắt đầu từ:** Parquet chia thư mục theo ngày. Chỉ thêm định dạng bảng khi cần giao dịch, sửa dòng hoặc nhiều nơi cùng ghi.
3. **Làm:** chia theo cột hay lọc, không chia quá nhỏ → gộp tệp vụn định kỳ. Tài liệu Parquet khuyên [nhóm dòng 512 MB–1 GB](https://parquet.apache.org/docs/file-format/configurations/), hợp với quét lớn trên HDFS; dữ liệu nhỏ thì đo rồi chọn. Bảng nhiều công cụ cùng dùng: [apache/iceberg](../15-ai-for-data/README.md#nt-apache-iceberg); nhóm nhỏ quanh DuckDB: [duckdb/ducklake](../15-ai-for-data/README.md#n2-duckdb-ducklake).
4. **Đạt khi:** truy vấn một ngày chỉ đọc phần của ngày đó; ghi hỏng giữa chừng không để lại dữ liệu nửa vời.
5. **Bàn giao:** cách chia, chính sách gộp tệp và xóa bản cũ, công cụ nào đọc được.
6. **Theo dõi:** số tệp, cỡ trung bình, dung lượng bản cũ.

**Hay hỏng:** hàng triệu tệp vài KB; chia theo mã người dùng; dùng Iceberg mà không có lịch dọn.

### 3. Vận hành PostgreSQL

1. **Chuẩn bị:** được mất tối đa bao nhiêu dữ liệu, được ngừng bao lâu.
2. **Bắt đầu từ:** backup khôi phục được. [Khôi phục về một thời điểm](https://www.postgresql.org/docs/current/continuous-archiving.html) cần bản gốc cộng nhật ký ghi liên tục; `pg_dump` không dùng cho việc này được.
3. **Làm:** khôi phục thử sang máy khác → gộp kết nối → đặt giới hạn thời gian câu lệnh → bật thống kê truy vấn → để autovacuum chạy. Mỗi bảng phải được [dọn ít nhất một lần trong hai tỷ giao dịch](https://www.postgresql.org/docs/current/routine-vacuuming.html), nếu không CSDL sẽ ngừng cấp giao dịch mới.
4. **Đạt khi:** khôi phục thử đạt hai con số ở bước 1, có ghi giờ; thử mất máy chính.
5. **Bàn giao:** lệnh khôi phục, lịch thử, ai có quyền.
6. **Theo dõi:** tuổi giao dịch, đĩa, độ trễ bản sao, khe nhân bản không ai đọc, kết nối, giao dịch mở lâu.

**Hay hỏng:** backup có nhưng chưa từng khôi phục; tắt autovacuum vì "chậm"; giao dịch bỏ quên giữ cả bảng không dọn được.

## Đưa dữ liệu vào

### 4. Nạp dữ liệu từ API và CSDL

1. **Chuẩn bị:** khóa của bản ghi, cột cho biết lần sửa cuối, nguồn có báo xóa không, giới hạn gọi.
2. **Bắt đầu từ:** [dlt-hub/dlt](../15-ai-for-data/README.md#5-data-ingestion-and-asset-orchestration) khi viết bằng Python, [slingdata-io/sling-cli](../15-ai-for-data/README.md#n2-sling-cli) khi chép CSDL sang CSDL, [meltano/meltano](../24-ai-data-engineering/README.md#n2-meltano) khi cần nhiều đầu nối có sẵn. [airbytehq/airbyte](../24-ai-data-engineering/README.md#anhkysuai-airbytehq-airbyte) dùng giấy phép ELv2, đọc trước khi bán lại.
3. **Làm:** nạp thô nguyên bản, giữ lại → nạp phần mới theo mốc, có khoảng chồng để bắt bản ghi đến trễ → gộp theo khóa → ghi giờ nạp và nguồn → xử lý cột lạ: chặn hoặc báo, không im lặng bỏ.
4. **Đạt khi:** chạy lại hai lần cho cùng kết quả; số dòng và tổng tiền khớp nguồn; đã thử ngắt giữa chừng.
5. **Bàn giao:** bảng nguồn → đích, mốc hiện tại, cách nạp lại một khoảng ngày.
6. **Theo dõi:** độ trễ, số dòng so với cùng kỳ, thay đổi cấu trúc.

**Hay hỏng:** mốc là giờ của máy mình thay vì giờ của nguồn; bản ghi bị xóa ở nguồn sống mãi ở đích; phân trang theo số trang khi dữ liệu đang đổi. Vài công cụ bật thu thập số liệu dùng mặc định (dlt, dbt), xem cách tắt.

### 5. Đồng bộ thay đổi (CDC)

1. **Chuẩn bị:** có thật cần gần tức thời không; nạp mỗi 15 phút thường đủ và đơn giản hơn nhiều.
2. **Bắt đầu từ:** [debezium/debezium](../15-ai-for-data/README.md#5-data-ingestion-and-asset-orchestration) với một bảng ở môi trường thử.
3. **Làm:** chụp ban đầu → đọc nhật ký thay đổi → phía nhận gộp theo khóa và vị trí nhật ký. Tài liệu Debezium cho PostgreSQL nêu: bình thường là đúng một lần, [sau sự cố có thể gửi trùng](https://debezium.io/documentation/reference/stable/connectors/postgresql.html), nên phía nhận phải chịu được trùng → xử lý cả lệnh xóa và đổi cấu trúc.
4. **Đạt khi:** giết tiến trình giữa lúc tải cao rồi bật lại, dữ liệu hai bên khớp; đã thử thêm cột ở nguồn.
5. **Bàn giao:** cách chụp lại một bảng, cách bỏ khe nhân bản khi ngừng dùng.
6. **Theo dõi:** dung lượng nhật ký bị giữ ở nguồn, độ trễ; khi đầu nối ngừng, khe nhân bản giữ nhật ký và có thể **làm đầy đĩa CSDL chính**.

**Hay hỏng:** tắt đầu nối mà quên khe nhân bản; coi thứ tự giữa các bảng được bảo đảm; dùng CDC để thay sự kiện nghiệp vụ.

### 6. Thu thập từ web

1. **Chuẩn bị:** xem có API hoặc tệp tải sẵn không; đọc điều khoản và `robots.txt`; có dữ liệu cá nhân không.
2. **Bắt đầu từ:** một trang, đọc HTML tĩnh bằng [cheeriojs/cheerio](../24-ai-data-engineering/README.md#anhkysuai-2026-11-23-cheerio) hoặc [scrapy/scrapy](../24-ai-data-engineering/README.md#anhkysuai-2026-11-23-scrapy). Chỉ mở trình duyệt khi trang cần, ví dụ [apify/crawlee](../24-ai-data-engineering/README.md#anhkysuai-2026-11-23-crawlee).
3. **Làm:** lưu HTML gốc trước, bóc tách sau → ưu tiên dữ liệu có cấu trúc trong trang → giãn nhịp, có tên nhận diện, lùi khi bị 429 → dừng khi bị từ chối → kiểm lược đồ từng bản ghi.
4. **Đạt khi:** bóc lại được từ HTML đã lưu mà không tải lại; mẫu 50 bản ghi so bằng mắt đúng ≥ 98%; đổi giao diện thì báo lỗi, không ra dữ liệu rỗng.
5. **Bàn giao:** nguồn, ngày lấy, quyền dùng, cách chạy lại.
6. **Theo dõi:** tỷ lệ trường rỗng, mã trả về, số trang mỗi lần.

**Hay hỏng:** trường mất nhưng ghi thành 0; chạy 100 luồng vào trang nhỏ; dùng công cụ né chặn cho nơi đã từ chối.

**Cần người quyết:** quyền dùng lại dữ liệu và dữ liệu cá nhân.

## Biến đổi và tin cậy

### 7. Mô hình hóa và biến đổi

1. **Chuẩn bị:** viết một câu cho mỗi bảng: "một dòng là một …".
2. **Bắt đầu từ:** [dbt-labs/dbt](../15-ai-for-data/README.md#ch-dbt-v2-rust) hoặc [SQLMesh/sqlmesh](../15-ai-for-data/README.md#factory-2026-11-04-sqlmesh). Nhánh chính của dbt nay là bản 2 viết lại bằng Rust, nên ghim phiên bản và đọc hướng dẫn chuyển.
3. **Làm:** ba tầng: thô → sạch (đổi tên, kiểu, bỏ trùng) → dùng (sự kiện và chiều) → nạp toàn bộ trước, chỉ chuyển sang nạp phần mới khi quá chậm. Với dbt, [không khai `unique_key` thì phần lớn chỉ thêm dòng](https://docs.getdbt.com/docs/build/incremental-models), và cột khóa không được có `NULL` kẻo sinh dòng trùng.
4. **Đạt khi:** dựng lại từ đầu và nạp dần cho cùng kết quả; mỗi bảng dùng có khóa duy nhất đã kiểm.
5. **Bàn giao:** mô tả bảng và cột, sơ đồ phụ thuộc, chủ của từng bảng.
6. **Theo dõi:** thời gian chạy từng mô hình, bảng không ai đọc.

**Hay hỏng:** nối bảng làm nhân đôi doanh thu; dữ liệu đến trễ rơi khỏi khoảng nạp; chạy `--full-refresh` trên bảng lớn mà không biết nó xóa rồi dựng lại.

### 8. Kiểm chất lượng

1. **Chuẩn bị:** hỏi người dùng: sai kiểu gì thì gây quyết định sai.
2. **Bắt đầu từ:** bốn phép kiểm có sẵn của dbt: [duy nhất, không rỗng, giá trị cho phép, quan hệ](https://docs.getdbt.com/docs/build/data-tests).
3. **Làm:** thêm [độ tươi](https://docs.getdbt.com/reference/resource-properties/freshness) có mức cảnh báo và mức lỗi → số dòng so với cùng kỳ → đối soát tổng với hệ thống nguồn → kiểm ở **cửa vào** bằng [unionai-oss/pandera](../15-ai-for-data/README.md#n2-pandera) (khung dữ liệu Python) hoặc [sodadata/soda-core](../15-ai-for-data/README.md#ch-soda-core); bộ luật lớn hơn: [fivetran/great_expectations](../15-ai-for-data/README.md#ch-great-expectations-gx-core) → chia hai mức: chặn và chỉ báo.
4. **Đạt khi:** cố ý làm hỏng một nguồn thì luồng dừng trước khi báo cáo đổi số; mỗi cảnh báo có người nhận.
5. **Bàn giao:** bảng luật, mức, người nhận, cách xử lý dữ liệu bị cách ly.
6. **Theo dõi:** cảnh báo bị bỏ qua, thời gian từ lúc sai tới lúc biết.

**Hay hỏng:** 300 phép kiểm "không rỗng" mà không có đối soát tổng; kiểm xong vẫn cho dữ liệu sai đi tiếp; ngưỡng cố định trong khi dữ liệu theo mùa.

### 9. Điều phối và chạy lại

1. **Chuẩn bị:** các bước, phụ thuộc, hạn phải xong, ai được gọi khi hỏng.
2. **Bắt đầu từ:** cron và một tệp lệnh nếu dưới 5 bước. Lớn hơn: [dagster-io/dagster](../15-ai-for-data/README.md#5-data-ingestion-and-asset-orchestration), [apache/airflow](../08-awesome-lists-learning/README.md#6c511-giám-sát-csdl--phân-tích) hoặc [PrefectHQ/prefect](../08-awesome-lists-learning/README.md#6c55-container--devops).
3. **Làm:** mỗi bước [chạy lại cho cùng kết quả](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html): thay hoặc gộp thay vì chèn thêm; không dùng giờ hiện tại trong phép tính, lấy khoảng ngày làm tham số; đọc đúng phần của ngày đó, không đọc "mới nhất" → thử lại có lùi dần → giới hạn chạy song song.
4. **Đạt khi:** chạy lại một ngày của tháng trước ra đúng số cũ; chạy lại 30 ngày không ảnh hưởng luồng hằng ngày.
5. **Bàn giao:** lệnh chạy lại theo khoảng, hạn, cách xử lý khi hỏng từng bước.
6. **Theo dõi:** giờ xong so với hạn, số lần thử lại, việc chạy lâu bất thường. Cảnh báo cả khi việc **không chạy**.

**Hay hỏng:** múi giờ của lịch khác múi giờ của dữ liệu; xử lý nặng trong chính bộ điều phối; thử lại che lỗi thật.

### 10. Nguồn gốc và hợp đồng dữ liệu

1. **Chuẩn bị:** 10 bảng quan trọng nhất và người dùng của chúng.
2. **Bắt đầu từ:** hợp đồng cho **một** nguồn hay làm vỡ báo cáo, theo [bitol-io/open-data-contract-standard](../24-ai-data-engineering/README.md#nt-bitol-odcs).
3. **Làm:** ghi cấu trúc, nghĩa, độ tươi, chủ, cách báo thay đổi → kiểm trong CI của bên **phát** → thu nguồn gốc tự động qua [OpenLineage/OpenLineage](../15-ai-for-data/README.md#ch-openlineage) → nhiều nhóm mới cần danh mục như [open-metadata/OpenMetadata](../24-ai-data-engineering/README.md#chuyen-openmetadata) hoặc [datahub-project/datahub](../15-ai-for-data/README.md#ch-datahub).
4. **Đạt khi:** đổi tên cột ở nguồn thì PR đỏ trước khi gộp; trả lời được trong 5 phút "cột này hỏng thì báo cáo nào sai".
5. **Bàn giao:** hợp đồng, chủ, quy trình đổi phá vỡ.
6. **Theo dõi:** số lần vỡ vì đổi cấu trúc, bảng không có chủ.

**Hay hỏng:** mua danh mục trước khi có chủ dữ liệu; mô tả viết một lần rồi cũ; hợp đồng không ai kiểm bằng máy.

## Dùng dữ liệu

### 11. Định nghĩa chỉ số

1. **Chuẩn bị:** quyết định nào sẽ đổi khi con số đổi; ai là chủ.
2. **Bắt đầu từ:** viết một thẻ cho mỗi chỉ số: tên, công thức, đơn vị, loại trừ gì, mốc thời gian, múi giờ, nguồn.
3. **Làm:** tính tay trên 20 dòng → viết công thức một lần ở một chỗ → dùng lại ở mọi báo cáo. Nhiều công cụ cùng đọc thì thêm tầng chung: [cube-js/cube](../15-ai-for-data/README.md#ch-cube-core) hoặc [dbt-labs/metricflow](../24-ai-data-engineering/README.md#6c-business-ontology-cho-doanh-nghiệp-quy-trình-8-bước-core-mở-rộng-theo-ngành-kiến-trúc-5-lớp-và-công-cụ-mở-cho-từng-bước-3-infographic-người-dùng-gửi-8112026).
4. **Đạt khi:** hai người tính độc lập ra cùng số; dashboard, tệp xuất và câu trả lời của AI khớp nhau.
5. **Bàn giao:** thẻ chỉ số, ngày đổi định nghĩa, ảnh hưởng tới số cũ.
6. **Theo dõi:** đối soát định kỳ với sổ kế toán hoặc hệ thống gốc.

**Hay hỏng:** "người dùng hoạt động" mỗi nhóm một kiểu; cộng dồn số người duy nhất theo ngày thành tháng; trung bình của các tỷ lệ; đổi công thức mà không báo.

**Cần người quyết:** định nghĩa chỉ số liên quan tới tiền và thưởng.

### 12. Dashboard và báo cáo

1. **Chuẩn bị:** người xem, câu hỏi, họ làm gì sau khi xem; xem bao lâu một lần.
2. **Bắt đầu từ:** phác giấy với số thật. Người không viết SQL tự khám phá: [metabase/metabase](../15-ai-for-data/README.md#ch-metabase). Nhiều nguồn, tùy biến sâu: [apache/superset](../15-ai-for-data/README.md#ch-apache-superset). Báo cáo viết bằng mã, có kiểm duyệt: [evidence-dev/evidence](../15-ai-for-data/README.md#nt-evidence), [lightdash/lightdash](../15-ai-for-data/README.md#n2-lightdash-lightdash) hoặc [rilldata/rill](../15-ai-for-data/README.md#n2-rill).
3. **Làm:** câu trả lời ở trên cùng, kèm mốc so sánh → tối đa một màn cho phần chính → ghi "cập nhật lúc" → phân quyền theo dòng khi có nhiều nhóm → dùng chỉ số ở mục 11, không viết lại công thức.
4. **Đạt khi:** người xem thật trả lời đúng 3 câu hỏi trong 1 phút mà không cần giải thích; mở dưới 5 giây; số khớp nguồn.
5. **Bàn giao:** chủ, định nghĩa, lịch cập nhật, ngày xem lại.
6. **Theo dõi:** lượt xem; 90 ngày không ai mở thì gỡ.

**Hay hỏng:** 25 biểu đồ một trang; dữ liệu ngừng cập nhật mà không ai biết; liên kết công khai lộ dữ liệu khách hàng.

### 13. Biểu đồ

1. **Chuẩn bị:** viết tiêu đề là **kết luận** trước khi vẽ; vẽ cho ai, ở đâu.
2. **Bắt đầu từ:** cột cho so sánh, đường cho thời gian, chấm cho quan hệ, bảng khi cần tra số chính xác.
3. **Làm:** cột bắt đầu từ 0 → ghi nhãn ngay trên đường thay cho chú giải → một màu nhấn, còn lại xám → phân biệt được khi mù màu → chỗ thiếu dữ liệu để trống, không nối. Vẽ nhanh: [recharts/recharts](../06-ui-ux-design/README.md#anhkysuai-2026-11-23-recharts) hoặc [apache/echarts](../06-ui-ux-design/README.md#anhkysuai-2026-11-23-apache-echarts); hình đặc thù: [d3/d3](../06-ui-ux-design/README.md#chuyen-d3).
4. **Đạt khi:** người lạ nói đúng ý chính trong 10 giây; đọc được ở 375 px; có [mô tả ngắn và mô tả đầy đủ](https://www.w3.org/WAI/tutorials/images/complex/), ví dụ bảng số kèm theo.
5. **Bàn giao:** nguồn, ngày, cỡ mẫu, mã vẽ lại.
6. **Theo dõi:** dữ liệu mới có làm sai tiêu đề không.

**Hay hỏng:** hai trục tung để gợi ý quan hệ; bánh 12 miếng; cắt trục để phóng đại; dùng 3D.

### 14. Phân tích một lần và notebook

1. **Chuẩn bị:** câu hỏi, quyết định phụ thuộc vào nó, kết quả nào sẽ làm bạn đổi ý.
2. **Bắt đầu từ:** [marimo-team/marimo](../15-ai-for-data/README.md#ch-marimo) (tệp Python, tránh chạy ô lộn xộn) với DuckDB hoặc Polars.
3. **Làm:** xem dữ liệu trước khi tính: số dòng, trùng, rỗng, khoảng giá trị → tính lại một số đã biết để tin nguồn → phân tích → thử giải thích khác → nêu độ không chắc.
4. **Đạt khi:** chạy lại từ đầu trên máy khác ra cùng số; người thứ hai kiểm được truy vấn chính.
5. **Bàn giao:** một trang: kết luận, bằng chứng, giới hạn, việc nên làm; kèm mã và ngày lấy dữ liệu.
6. **Theo dõi:** dùng lại quá 3 lần thì chuyển thành mô hình hoặc báo cáo có kiểm.

**Hay hỏng:** chỉ xét người còn lại mà quên người đã rời; tương quan nói thành nhân quả; thử 20 cách cắt rồi chỉ báo cách ra kết quả.

### 15. Hỏi dữ liệu bằng lời

1. **Chuẩn bị:** 50 câu hỏi thật kèm **kết quả đúng** do người viết SQL kiểm; danh sách bảng được phép.
2. **Bắt đầu từ:** cho model đọc tầng chỉ số ở mục 11 thay vì bảng thô. Khung có sẵn: [Canner/WrenAI](../15-ai-for-data/README.md#ch-wrenai); nối agent với CSDL: [bytebase/dbhub](../15-ai-for-data/README.md#ch-dbhub).
3. **Làm:** tài khoản CSDL **chỉ đọc**, giới hạn thời gian và số dòng → phân tích câu SQL bằng [tobymao/sqlglot](../15-ai-for-data/README.md#ch-sqlglot) để chặn bảng ngoài danh sách → hiện SQL, định nghĩa và khoảng thời gian đã dùng → câu mơ hồ thì hỏi lại → ngoài phạm vi thì từ chối.
4. **Đạt khi:** chấm theo **kết quả** trên 50 câu; báo riêng ba nhóm: đúng, sai, từ chối. Sai mà tự tin tệ hơn từ chối. Bộ công khai như [xlang-ai/Spider2](../15-ai-for-data/README.md#ch-spider-2-0) chỉ để tham khảo.
5. **Bàn giao:** bộ câu hỏi, điểm, phạm vi được hỏi, người sửa định nghĩa.
6. **Theo dõi:** câu bị sửa, câu bị từ chối, chi phí; chạy lại bộ 50 câu khi đổi model hoặc cấu trúc.

**Hay hỏng:** chỉ chặn bằng lời nhắc "chỉ dùng SELECT"; dbhub mặc định cho ghi, phải bật chỉ đọc trong cấu hình; SQL chạy được bị coi là đúng; quyền theo dòng bị mất vì dùng chung một tài khoản.

## Dự đoán

### 16. Model trên dữ liệu bảng

1. **Chuẩn bị:** hành động theo sau dự đoán, giá của báo nhầm và bỏ sót, dữ liệu **có vào lúc dự đoán**.
2. **Bắt đầu từ:** mốc đơn giản: quy tắc hiện tại hoặc [scikit-learn/scikit-learn](../15-ai-for-data/README.md#anhkysuai-2026-11-23-scikit-learn) hồi quy; rồi [dmlc/xgboost](../15-ai-for-data/README.md#anhkysuai-2026-11-23-xgboost).
3. **Làm:** chia tập theo thời gian hoặc theo khách hàng → xử lý nằm trong pipeline, chỉ khớp trên tập huấn luyện → chỉnh → chọn ngưỡng theo chi phí → mở tập kiểm tra cuối **một lần**.
4. **Đạt khi:** hơn mốc đơn giản ở số đo tiền thật; đúng cho từng nhóm quan trọng; xác suất khớp thực tế.
5. **Bàn giao:** thẻ model: dữ liệu, số đo, nhóm yếu, khi nào không dùng.
6. **Theo dõi:** phân bố đầu vào, chất lượng khi có nhãn thật, ngày huấn luyện lại.

**Hay hỏng:** rò rỉ: cột chỉ có sau khi sự việc xảy ra; độ chính xác 99% trên dữ liệu 1% dương; cùng khách hàng nằm ở cả hai tập.

**Cần người quyết:** dùng cho tín dụng, tuyển dụng, y tế hoặc việc ảnh hưởng quyền lợi người khác.

### 17. Dự báo chuỗi thời gian

1. **Chuẩn bị:** dự báo xa bao nhiêu, dùng để làm gì, lịch nghỉ và sự kiện (Tết theo âm lịch).
2. **Bắt đầu từ:** mốc "bằng cùng kỳ tuần trước" hoặc "năm trước". Sau đó thử [meta/prophet](../15-ai-for-data/README.md#anhkysuai-meta-prophet) hoặc cây quyết định với đặc trưng trễ.
3. **Làm:** kiểm bằng cách lùi điểm cắt nhiều lần, luôn học quá khứ đoán tương lai → báo khoảng, không chỉ một số → tách ngày hết hàng khỏi ngày không ai mua.
4. **Đạt khi:** hơn mốc ở phần lớn các điểm cắt; khoảng 80% chứa khoảng 80% giá trị thật.
5. **Bàn giao:** sai số theo từng độ xa, sự kiện chưa tính được, cách sửa tay có ghi lại.
6. **Theo dõi:** sai số thật hằng tuần so với mốc; lệch một phía kéo dài.

**Hay hỏng:** chia ngẫu nhiên thay vì theo thời gian; dùng biến tương lai chưa biết như thời tiết thật; bỏ qua mốc đơn giản rồi mới biết nó tốt hơn.

### 18. Thử chiến lược tài chính

1. **Chuẩn bị:** giả thuyết viết trước; dữ liệu có cả mã đã hủy niêm yết; phí, thuế, trượt giá.
2. **Bắt đầu từ:** [microsoft/qlib](../15-ai-for-data/README.md#chuyen-qlib) trên dữ liệu mẫu, và mốc mua rồi giữ.
3. **Làm:** chỉ dùng thông tin đã công bố ở thời điểm đó → thêm chi phí thật → giữ một giai đoạn cuối không chạm tới → đếm số cấu hình đã thử và báo ra → chạy giấy trước khi dùng tiền.
4. **Đạt khi:** còn hơn mốc sau chi phí ở giai đoạn chưa chạm; kết quả không sụp khi tham số lệch nhẹ.
5. **Bàn giao:** mã, dữ liệu theo ngày, số lần thử, mức lỗ sâu nhất.
6. **Theo dõi:** chênh giữa chạy giấy và thử lại quá khứ; ngưỡng tự dừng.

**Hay hỏng:** nhìn trước tương lai; chọn cấu hình đẹp nhất trong 500 lần thử; bỏ qua thanh khoản. Kết quả quá khứ không bảo đảm tương lai; trang này không phải lời khuyên đầu tư.

**Cần người quyết:** mọi việc dùng tiền thật.

## Nguồn và giới hạn

dbt, Debezium, PostgreSQL, DuckDB, Parquet, Airflow và W3C đọc ngày 27/12/2026; trang Debezium và Airflow chỉ đọc một phần. Tài liệu dbt đã đọc không có phần xử lý dữ liệu đến trễ, nên cách nạp chồng ở mục 4 là đề xuất. Các mốc 98%, 50 câu, 5 giây, 90 ngày là đề xuất. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo. Chi tiết công cụ: [mục 15](../15-ai-for-data/README.md), [mục 24](../24-ai-data-engineering/README.md).
