# Nạp, nạp dần và chạy lại

## Nạp thô

- Giữ một bản nguyên gốc, chỉ đọc; mọi thứ khác dựng lại được từ nó. Thêm hai cột: giờ nạp, mã lần nạp.
- Trước khi viết: khóa là gì, cột nào đổi mỗi lần bản ghi bị sửa, nguồn báo xóa bằng cách nào. Không có cách biết xóa thì định kỳ so danh sách khóa với nguồn (theo cửa sổ), đánh dấu xóa ở đích.
- Mốc nạp lấy từ **giá trị lớn nhất đã nạp của cột bên nguồn**, không lấy giờ máy mình. Chỉ lưu mốc sau khi ghi đích xong.
- Lùi mốc một đoạn mỗi lần chạy. Giao dịch dài ở nguồn có thể mang `updated_at` cũ nhưng hiện ra sau khi bạn đã đọc qua mốc đó. Đo độ trễ thật rồi chọn đoạn lùi phủ phần lớn, phần đuôi để lần nạp lại cả tuần hoặc cả tháng lo.
- Tệp CSV: mã số có số 0 đầu, số điện thoại, mã số thuế khai kiểu chữ. Đếm dòng không đọc được, không bỏ qua im lặng.

## Nạp dần bằng dbt

```sql
{{ config(materialized='incremental', unique_key='ma_don') }}
select … from {{ ref('stg_don') }}
{% if is_incremental() %}
where updated_at >= (
  select coalesce(max(updated_at), '1900-01-01') - interval '3 days' from {{ this }}
)
{% endif %}
```

Phần trừ ngày viết theo PostgreSQL. BigQuery không nhận `interval '3 days'`: viết `timestamp_sub(coalesce(max(updated_at), timestamp '1900-01-01'), interval 3 day)`. Chạy trên nhiều kho thì gọi macro `{{ dbt.dateadd("day", -3, "<biểu thức>") }}`: nháy kép bên ngoài, vì trong biểu thức có `'1900-01-01'`. Trên BigQuery macro này trả `DATETIME`, không so thẳng được với cột `TIMESTAMP`; bọc `cast(… as timestamp)`.

- Lọc theo **cột sửa cuối**, không theo ngày tạo: đơn tạo tháng trước mà hoàn tiền hôm nay sẽ bị sót nếu lọc theo ngày tạo.
- `>=` chứ không `>`: dòng trùng đúng mốc mà nạp ở lần sau sẽ mất với `>`. Đọc lại thì `unique_key` gộp, không nhân đôi.
- `coalesce` cho lúc bảng đích có nhưng rỗng: so với `NULL` cho 0 dòng mãi mãi.
- `unique_key` là khóa **thật của một dòng** và không rỗng. Trong một lô nguồn có hai bản của cùng khóa thì khử trùng trước khi gộp; nhiều kho báo lỗi hoặc chọn bừa.
- Bảng sự kiện lớn theo thời gian: chiến lược `microbatch` (dbt 1.9 trở lên) với `event_time`, `begin`, `batch_size`, `lookback`. Khai `event_time` ở cả mô hình **nguồn**, không thì mỗi lô đọc lại toàn bộ nguồn. Chạy lại khoảng cũ bằng `--event-time-start` và `--event-time-end`.
- Kiểm bằng cách dựng đầy đủ sang bảng khác rồi so với bảng nạp dần bằng `scripts/doi_soat.py`. Unit test của dbt cho mô hình nạp dần chỉ kiểm phần **sắp ghi**, không kiểm kết quả sau khi gộp.

## Chạy dbt mà không tự lừa

- `dbt build --select <mô hình>+` thay cho `dbt run`: có cả test, và chặn tầng sau khi test tầng trước đỏ. Luôn có `--select`.
- Chọn sai tên thì dbt vẫn báo thành công vì không có gì để chạy. Thêm `--warn-error-options '{"error": ["NoNodesForSelectionCriteria"]}'`.
- Xem dữ liệu: `dbt show --select <mô hình> --limit 10`. Dùng cờ, đừng viết `limit` cuối câu lệnh.
- Trên nhánh riêng: `--defer --state <thư mục manifest bản thật>` để không dựng lại cả cây phía trên.
- Đổi tên, xóa hay đổi kiểu cột của mô hình có người dùng là phá vỡ: tìm người dùng bằng `dbt ls --select <mô hình>+`, thêm cột mới và giữ cột cũ một thời gian, hoặc dùng phiên bản mô hình.

## MERGE vào bảng chia phân vùng (BigQuery)

`ON T.id = S.id AND T.ngay = S.ngay` vẫn quét **mọi** phân vùng của bảng đích: điều kiện so với cột của bảng khác là giá trị động. Đọc `MIN`, `MAX` ngày của nguồn vào biến rồi thêm `AND T.ngay BETWEEN tu AND den`.

Chỉ thêm như vậy khi cột phân vùng **thuộc khóa so khớp**. Bảng chia theo `updated_at` mà khớp theo `ma_don`: dòng cũ nằm ngoài khoảng, bị coi là chưa có và **chèn trùng**. Khi đó hỏi dòng có thể cũ tới bao lâu và lấy cửa sổ đó; không có cửa sổ an toàn thì chấp nhận quét hết. Với `WHEN NOT MATCHED BY SOURCE`, đặt bộ lọc ở điều kiện của `WHEN`, đừng đặt ở `ON`: đặt ở `ON` thì mọi dòng ngoài khoảng bị xóa.

Đặt `require_partition_filter = true` cho bảng lớn. Phân vùng dưới khoảng 10 GB là quá vụn (Google): chia theo tháng, `CLUSTER BY` theo cột hay lọc.

## ClickHouse khác CSDL thường ở đâu

- `ORDER BY` là chỉ mục chính và không đổi được sau khi tạo. Viết 5 truy vấn thật trước, xếp cột hay lọc và ít giá trị lên đầu.
- Ghi theo lô 10.000–100.000 dòng; nhiều lô nhỏ thì bật ghi bất đồng bộ.
- `ReplacingMergeTree` chỉ bỏ trùng **khi gộp nền**, không biết lúc nào. Đọc bằng `FINAL` hoặc `argMax(cot, phien_ban)`. Đừng đặt lịch `OPTIMIZE … FINAL`.
- Khung nhìn vật hóa kiểu tăng dần chỉ thấy khối vừa chèn: dữ liệu có sẵn phải nạp bù riêng, và nó không biết dòng nào là bản trùng sẽ bị bỏ sau. Nối nhiều bảng thì dùng loại làm mới theo lịch.
- Đếm người duy nhất: lưu `uniqState`, đọc `uniqMerge`. Đừng lưu số đã đếm.
- Phân vùng theo tháng, tổng khoảng 100–1.000 giá trị; phân vùng để xóa theo tuổi, không để tăng tốc.
- `LIMIT` không chặn quét. Truy vấn do AI viết phải kèm `max_execution_time` và `max_rows_to_read`.

## Điều phối và chạy lại

- Mỗi bước nhận **khoảng ngày làm tham số** và ghi kiểu thay thế đúng khoảng đó. Có `now()`, `today` hoặc "tệp mới nhất" trong phép tính thì không chạy lại quá khứ được.
- Đường dẫn tạm có mã lần chạy; tệp đích theo ngày. Truyền đường dẫn giữa các bước, không truyền cả bảng.
- Airflow 3: chạy tay có thể không có `logical_date`, khi đó `ds` trống. Dừng ngay, đừng ghi vào thư mục tên `None`.
- Airflow: không truy vấn hay gọi API ở mức ngoài cùng của tệp DAG, vì bộ lập lịch đọc lại tệp liên tục. Khai `catchup=False` trừ khi muốn chạy bù. Cảm biến chờ lâu dùng `deferrable=True` hoặc `mode='reschedule'`, không thì chiếm hết chỗ chạy.
- Mô hình lũy kế (số dư, tồn cuối ngày) phải chạy đúng thứ tự ngày; đây là ngoại lệ được dùng `depends_on_past`. Còn lại nên độc lập để chạy bù song song.
- Chạy bù 30 ngày: giới hạn song song, dùng hàng riêng, so tổng trước và sau từng ngày.
