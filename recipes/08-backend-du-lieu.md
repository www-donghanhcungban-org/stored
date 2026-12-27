# 08 · Backend và dữ liệu

**Đích:** dữ liệu không bao giờ sai lặng lẽ. Hai người bấm cùng lúc, mạng rớt giữa chừng, yêu cầu gửi hai lần đều cho kết quả đúng.

Gồm các hạng mục: `backend`, `data`.

> Làm một việc cụ thể (đăng nhập, thanh toán, hàng đợi, migration…): xem [backend theo 18 loại việc](08-backend-chi-tiet.md). Nạp, kiểm, báo cáo, dự báo: xem [dữ liệu theo 18 loại việc](08-data-chi-tiet.md).

## Thế nào là đạt

| Kiểm | Ngưỡng | Cách đo | Căn cứ |
|---|---|---|---|
| Quy tắc nghiệp vụ | Ràng buộc nằm trong CSDL (khóa ngoại, duy nhất, kiểm tra), không chỉ trong mã | Ghi thẳng dữ liệu sai vào CSDL, phải bị từ chối | Đề xuất |
| Gửi trùng | Cùng một khóa chống trùng, kết quả một lần | Gửi song song 20 yêu cầu giống nhau | [Bản thảo Idempotency-Key](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/) (chưa phải RFC) |
| Quyền | Kiểm ở máy chủ, mọi yêu cầu, theo từng đối tượng, mặc định từ chối | Test: tài khoản B đọc, sửa, xóa đồ của A | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) |
| Migration | Chạy được khi hệ thống đang phục vụ, có đường lùi | Chạy trên bản sao cỡ thật, đo thời gian khóa | [PostgreSQL](https://www.postgresql.org/docs/current/sql-altertable.html) |
| Hợp đồng API | Không phá client cũ | [oasdiff/oasdiff](../29-software-architecture-api-contracts/README.md#oasdiff-compatibility-gates) trong CI | Đề xuất |
| Dữ liệu phân tích | Mỗi bảng có kiểm: khóa duy nhất, không rỗng, tươi, tổng khớp nguồn | Kiểm tự động chặn báo cáo | Đề xuất |

## Làm theo thứ tự

1. **Viết bất biến trước bảng.** Ví dụ "tồn kho không âm", "một đơn chỉ thanh toán một lần". Mỗi bất biến phải chỉ ra được ràng buộc hoặc giao dịch bảo vệ nó.
2. **Thiết kế kiểu dữ liệu đúng:** tiền là số nguyên hoặc số thập phân chính xác, thời gian lưu UTC kèm múi giờ hiển thị, mã ngoài khác khóa nội bộ, phân biệt rỗng với 0.
3. **Viết hợp đồng API** kèm lỗi có mã, phân trang, giới hạn kích thước.
4. **Một khối trước.** Chia mô-đun rõ trong một ứng dụng; tách dịch vụ khi có lý do vận hành thật.
5. **Truy vấn thật với CSDL thật** trong test. Không giả CSDL.
6. **Tác dụng phụ ra ngoài** (email, thanh toán) ghi vào bảng chờ gửi trong cùng giao dịch, tiến trình khác gửi đi.
7. **Đổi schema theo hai pha:** thêm cái mới → ghi cả hai → chép dữ liệu cũ theo lô → chuyển đọc → bỏ cái cũ ở lần phát hành sau.
8. **Đo trước khi tối ưu.** Xem kế hoạch truy vấn trên dữ liệu cỡ thật.

### Postgres: ba điều dễ gây sập

- Thêm ràng buộc trên bảng lớn: thêm `NOT VALID` trước rồi `VALIDATE CONSTRAINT` sau. Bước sau chỉ cần khóa nhẹ `SHARE UPDATE EXCLUSIVE`.
- Tạo index bằng `CREATE INDEX CONCURRENTLY`. Lệnh này không chạy trong giao dịch; [hỏng thì để lại index không hợp lệ](https://www.postgresql.org/docs/current/sql-createindex.html), phải xóa và làm lại.
- Đặt `lock_timeout` cho mọi migration để nó bỏ cuộc thay vì chặn cả hệ thống.

### Đường ống dữ liệu

Giữ dữ liệu thô nguyên bản. Chạy lại cùng một ngày cho cùng kết quả. Dữ liệu đến muộn và thay đổi cấu trúc nguồn phải báo lỗi rõ. Mỗi chỉ số có đúng một định nghĩa và một người chịu trách nhiệm.

## Công cụ tối thiểu

| Cần | Chọn | Ghi chú |
|---|---|---|
| Truy vấn có kiểu | [sqlc-dev/sqlc](../34-backend-data-identity-integration/README.md#sqlc) | |
| Migration | [pressly/goose](../34-backend-data-identity-integration/README.md#goose-migrations) | |
| Test với CSDL thật | [testcontainers/testcontainers-python](../30-software-testing-quality/README.md#testcontainers-python-factory) | |
| Tự sinh ca phá API | [schemathesis/schemathesis](../30-software-testing-quality/README.md#schemathesis-factory) | |
| Hàng đợi | [timgit/pg-boss](../21-autonomous-workflows/README.md#n2-timgit-pg-boss) nếu đã dùng Postgres; [taskforcesh/bullmq](../21-autonomous-workflows/README.md#n2-bullmq) nếu có Redis | |
| Đăng nhập | [keycloak/keycloak](../34-backend-data-identity-integration/README.md#keycloak) | Đừng tự viết; đăng nhập khác với phân quyền |
| Phân tích cục bộ | [duckdb/duckdb](../15-ai-for-data/README.md#ch-duckdb) | |
| Kiểm dữ liệu | [unionai-oss/pandera](../15-ai-for-data/README.md#n2-pandera) hoặc [fivetran/great_expectations](../15-ai-for-data/README.md#ch-great-expectations-gx-core) | |
| Báo cáo | [apache/superset](../15-ai-for-data/README.md#ch-apache-superset) hoặc [metabase/metabase](../15-ai-for-data/README.md#ch-metabase) | Metabase: AGPL cộng phần thương mại |

## Sai hay gặp

- Đọc rồi mới ghi, không khóa: hai yêu cầu cùng thấy còn 1 món.
- Bắt lỗi rồi bỏ qua.
- Danh sách không phân trang, chạy tốt tới ngày có khách lớn.
- Microservice cho nhóm ba người.
- Sửa migration đã chạy ở nơi khác.

## Câu giao việc

> Làm API [đặt hàng]. Trước hết liệt kê bất biến và chỗ bảo vệ từng cái. Test bắt buộc với Postgres thật: hai người mua món cuối cùng lúc, gửi trùng yêu cầu, tài khoản khác truy cập đơn, chết sau khi ghi CSDL trước khi gửi email. Migration phải chạy khi hệ thống đang mở, kèm lệnh lùi và ước lượng khóa.

## Nguồn và giới hạn

Tài liệu PostgreSQL và OWASP đọc ngày 27/12/2026; chi tiết khóa của `NOT VALID` đọc một phần qua bản trích, nên thử trên bản sao. Chi tiết: [mục 34](../34-backend-data-identity-integration/README.md), [mục 29](../29-software-architecture-api-contracts/README.md), [mục 24](../24-ai-data-engineering/README.md).
