---
name: kho-backend
description: "Viết và sửa phần máy chủ của ứng dụng: API, dựng đăng nhập và phân quyền nhiều khách hàng, thanh toán, nhận webhook, đổi schema, truy vấn chậm, khóa và tranh chấp, bộ nhớ đệm, hàng đợi trên PostgreSQL, MySQL, Redis. Dùng khi khách bị trừ tiền hai lần, bấm hai lần ra hai đơn, bán quá số tồn, webhook đến trùng, migration làm treo trang, API chậm, quá nhiều kết nối, deadlock, việc nền bị mất hoặc chạy hai lần. Đang bị người này xem dữ liệu người kia dùng kho-bao-mat; n8n, Temporal dùng kho-tu-dong-hoa; kho phân tích dùng kho-data. Keywords: backend, REST API, idempotency, Stripe, webhook signature, database migration, index, RLS, OAuth, cache, job queue, outbox."
---

# Backend: API, dữ liệu giao dịch, thanh toán

Mọi yêu cầu có thể đến hai lần, đến cùng lúc, hoặc chết giữa chừng. Để **ràng buộc và giao dịch của CSDL** giữ đúng sai; mã ứng dụng chỉ báo lỗi cho đẹp.

## Chọn nhánh

| Tình huống | Làm |
|---|---|
| Thêm, đổi, xóa cột, bảng, index, ràng buộc trên hệ thống đang chạy | [đổi schema](references/doi-schema.md), rồi chạy `scripts/soi_migration.py` |
| Truy vấn chậm, deadlock, hết kết nối, khác biệt PostgreSQL và MySQL | [truy vấn và khóa](references/truy-van-va-khoa.md) |
| API mới, khóa chống trùng, webhook, thanh toán, gọi dịch vụ ngoài | [API, webhook, thanh toán](references/api-webhook-thanh-toan.md) |
| Đăng nhập, phiên, OAuth, lọc theo khách hàng, RLS | [danh tính và quyền](references/danh-tinh-va-quyen.md) |
| Việc nền, outbox, bộ nhớ đệm | [hàng đợi và bộ nhớ đệm](references/hang-doi-va-cache.md) |

## Quy trình

1. **Đọc hiện trạng.** Bản CSDL đang chạy thật, công cụ migration (có tự bọc giao dịch không), bộ gộp kết nối và chế độ của nó, chỗ kiểm quyền hiện có. Nhiều lời khuyên đúng hay sai tùy vào bốn thứ này.
   Xong khi: ghi được bốn câu trả lời kèm tệp hoặc lệnh đã xem.
2. **Viết bất biến thành câu**, ví dụ "một đơn chỉ thu tiền một lần", "tồn kho không âm", "khách A không thấy đơn của B". Mỗi câu gắn với một ràng buộc duy nhất, `CHECK`, khóa ngoại, hoặc một câu `UPDATE` có điều kiện.
   Xong khi: không còn bất biến nào chỉ dựa vào `if` trong mã; cái nào không ràng buộc được thì có truy vấn đối soát.
3. **Viết phép thử đỏ trước** cho ca khó nhất: 20 yêu cầu song song cùng khóa, tài khoản B gọi mã số của A, webhook gửi hai lần và đảo thứ tự.
   Xong khi: thấy nó đỏ vì đúng lý do trên CSDL thật, không phải trên bản giả lập.
4. **Làm lát nhỏ nhất.** Gọi mạng nằm ngoài giao dịch. Mỗi lời gọi ra ngoài có ba kết cục: được, hỏng, **không biết**; ghi ý định trước khi gọi để kết cục thứ ba còn dấu vết mà xử lý.
   Xong khi: phép thử ở bước 3 xanh, chạy lại 10 lần vẫn xanh.
5. **Đổi schema tách khỏi đổi mã**: thêm → ghi cả hai → chép dữ liệu cũ → chuyển đọc → bỏ cái cũ ở lần phát hành sau.
   Xong khi: `python3 scripts/soi_migration.py <tệp.sql>` không còn LỖI (thêm `--boc-giao-dich` nếu công cụ tự bọc), và bản mã cũ chạy được trên schema mới.
6. **Đo trên dữ liệu cỡ thật**: kế hoạch truy vấn, số truy vấn mỗi yêu cầu, thời gian giữ khóa.
   Xong khi: có số trước và sau của đường nóng nhất.
7. **Phá thử**: tắt tiến trình giữa việc, bên ngoài trả về chậm quá hạn, xóa sạch bộ nhớ đệm.
   Xong khi: không mất việc, không trùng tiền, và biết dòng nhật ký nào báo điều đó.

## Bẫy

- `SELECT` xem khóa chống trùng có chưa rồi mới `INSERT` là cuộc đua, không phải lớp chặn. Cứ `INSERT`, để ràng buộc duy nhất chọn người thắng. `ON CONFLICT DO NOTHING RETURNING` trả về **0 dòng** khi trùng: phải đọc lại dòng cũ.
- `ALTER TABLE` chỉ mất vài mili giây vẫn làm sập trang: nó đứng chờ một truy vấn dài, và mọi truy vấn sau xếp hàng sau nó. Luôn đặt `lock_timeout` rồi thử lại, trừ lệnh `CONCURRENTLY`: lệnh đó đặt 0, vì hết hạn giữa chừng để lại chỉ mục hỏng.
- `NOT VALID` rồi `VALIDATE` trong **cùng một giao dịch** thì mất hết tác dụng. Nhiều công cụ tự bọc cả tệp: tách thành hai tệp.
- `CREATE INDEX CONCURRENTLY IF NOT EXISTS` báo thành công cả khi chỉ mục cũ đang hỏng dở. Kiểm `pg_index.indisvalid`, xóa rồi dựng lại.
- `SET` ở mức phiên khi kết nối đi qua PgBouncer kiểu transaction sẽ dính sang khách kế tiếp. Dùng `SET LOCAL` hoặc `set_config(…, true)` trong giao dịch. Rò mã khách hàng cho RLS xảy ra đúng ở đây.
- Chép dữ liệu cũ theo khoảng `id` mà dừng khi "0 dòng được sửa" sẽ dừng ở khoảng trống đầu tiên, bỏ lại phần sau. Dừng khi vượt `max(id)`. Bảng có `FORCE` RLS thì chính chủ bảng cũng thấy 0 dòng mà không báo lỗi, nên câu đếm "còn sót" ra 0 giả: chép bằng vai trò có `BYPASSRLS`, đặt `SET row_security = off` để bị lọc thì báo lỗi.
- Nhận việc bằng `WHERE id IN (SELECT … LIMIT 10 FOR UPDATE SKIP LOCKED)` có thể nhận **cả hàng đợi**, vì truy vấn con bị chạy lại cho từng dòng. Đặt phần `SELECT` vào `WITH … AS MATERIALIZED`.
- Trang "thanh toán thành công" không phải bằng chứng đã thu tiền. Khách có thể đóng trình duyệt trước đó, hoặc tự gõ địa chỉ trang.
- VND không có đơn vị lẻ. Với Stripe gửi `50000` là 50.000 đ; VNPay lại yêu cầu nhân 100. Đọc quy ước của từng cổng, viết một hàm đổi có test cho mỗi cổng.
- MySQL: `SELECT … FOR UPDATE` trên dòng **không tồn tại** vẫn khóa khoảng trống, và `UPDATE` lọc theo cột không có index khóa mọi dòng nó quét qua.
- Mã làm mới (refresh token) băm bằng bcrypt hay Argon2 thì không tra lại được vì mỗi lần ra một kết quả. Mã ngẫu nhiên dài thì băm SHA-256; hàm băm chậm chỉ dành cho mật khẩu.
- Quyền thường thủng ở đường phụ: xuất tệp, tìm kiếm, thao tác hàng loạt, việc nền, view. View trong PostgreSQL xét RLS theo **chủ view**, không theo người gọi; tạo với `security_invoker = true` (từ 15).

## Kiểm trước khi báo xong

- [ ] 20 yêu cầu song song cùng khóa cho đúng một kết quả; cùng khóa khác nội dung bị từ chối.
- [ ] Tài khoản B gọi mã số của A ở mọi đường dẫn, kể cả xuất tệp và tìm kiếm: không đọc, sửa, xóa được. Phép thử chạy bằng đúng vai trò CSDL của bản thật.
- [ ] Webhook: gửi trùng, đảo thứ tự, sai chữ ký, sửa một ký tự trong thân.
- [ ] Mọi danh sách có trần kích thước; mọi lời gọi ra ngoài có thời hạn.
- [ ] Migration đã soi, đã chạy trên bản sao cỡ thật, có lệnh lùi hoặc ghi rõ là không lùi được.
- [ ] Nhật ký và thông báo lỗi không chứa khóa, mật khẩu, lỗi thô của CSDL.

## Cần người quyết

Bật thu tiền thật, đổi luật hoàn tiền; `DROP`, `TRUNCATE`, xóa index hay dữ liệu ở bản thật; nới quyền hoặc tắt RLS; đổi phá vỡ API đang có người ngoài dùng; giữ dữ liệu cá nhân bao lâu.

## Giao lại

Bất biến và thứ đang bảo vệ từng cái; lệnh migration, lệnh lùi, điều kiện dừng; phép thử đã chạy kèm kết quả; số đo trước và sau; việc còn phải làm ở lần phát hành sau (bỏ cột cũ, tắt ghi kép).

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
