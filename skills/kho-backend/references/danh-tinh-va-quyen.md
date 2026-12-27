# Danh tính và quyền

## Đăng nhập

Dùng thư viện hoặc máy chủ danh tính có sẵn. Tự viết chỉ khi có lý do ghi lại được. Khi rà hoặc nối mã, xem các điểm hay thiếu:

| Điểm | Đúng là |
|---|---|
| Đổi mã phiên | Tạo mã phiên **mới** ngay sau đăng nhập và khi tăng quyền. Mã mẫu hay chỉ gán `session.userId` vào phiên cũ |
| Đăng xuất, đổi mật khẩu, khóa người dùng | Thu hồi được ngay. JWT không tự hết hiệu lực khi xóa người dùng: để hạn 5–15 phút và kiểm phiên cho thao tác nhạy cảm |
| Mã làm mới | Dùng một lần, mỗi lần đổi mã mới. Mã cũ bị dùng lại thì thu hồi cả chuỗi. Lưu bản băm SHA-256 |
| Đăng ký, quên mật khẩu | Cùng câu trả lời, thời gian gần bằng nhau, dù email có hay không |
| Liên kết đặt lại | Dùng một lần, có hạn, lưu bản băm, dùng xong thu hồi mọi phiên |
| Giới hạn số lần | Theo tài khoản **và** theo địa chỉ, đếm ở kho chung chứ không trong bộ nhớ từng máy |
| Cookie | `HttpOnly`, `Secure`, `SameSite=Lax`. `Strict` làm hỏng lần quay về từ trang đăng nhập khác |
| Mật khẩu | Argon2id; mức tối thiểu của OWASP là 19 MiB, 2 vòng, 1 luồng |

## OAuth, OIDC

- Authorization Code kèm PKCE `S256` cho mọi loại client. Không dùng implicit và password grant.
- `state` ngẫu nhiên theo từng yêu cầu, gắn với phiên trình duyệt, kiểm khi quay về. `redirect_uri` so khớp tuyệt đối.
- Nhận dạng người dùng bằng cặp (nhà cung cấp, `sub`). Tự gộp tài khoản theo email chỉ khi nhà cung cấp xác nhận email đã kiểm; nếu không, ai đăng ký trước bằng email của người khác sẽ chiếm được tài khoản.
- Kiểm `iss`, `aud`, `exp` và ghim thuật toán ký. Không để thuật toán do mã gửi tới quyết định.
- Không đặt mã trong địa chỉ trang: nó nằm lại ở lịch sử, nhật ký máy chủ và `Referer`.

## Kiểm quyền theo đối tượng

Câu hỏi duy nhất cần trả lời cho mỗi đường dẫn: **A biết mã số đồ của B thì có đọc, sửa, xóa được không?** Lần theo từ chỗ mã số đi vào tới câu truy vấn:

1. Truy vấn có lọc theo chủ hoặc khách không? `IsAuthenticated` chỉ kiểm đã đăng nhập.
2. Chủ của bản ghi mới do máy chủ gán, hay lấy từ thân yêu cầu?
3. Đối tượng con có kiểm qua đối tượng cha không, ví dụ bình luận của tài liệu?
4. Thao tác hàng loạt, xuất tệp, tìm kiếm, việc nền, webhook nội bộ có đi qua cùng lớp lọc không?

Không thấy chỗ kiểm thì tìm tiếp ở lớp cha, middleware, bộ quản lý truy vấn, rồi mới kết luận. Sửa bằng mã thực thi, không bằng chú thích "người gọi phải kiểm quyền". Đồ không thuộc về người gọi thì trả 404, để không lộ mã số nào có thật.

## Nhiều khách hàng với RLS

Lọc ở ứng dụng là lớp một, RLS là lớp hai. Khuôn chạy được cả khi qua PgBouncer kiểu transaction (đã thử trên bản 16):

```sql
ALTER TABLE don_hang ENABLE ROW LEVEL SECURITY;
ALTER TABLE don_hang FORCE ROW LEVEL SECURITY;      -- áp cả cho chủ bảng
CREATE POLICY theo_khach ON don_hang TO ung_dung
  USING      (khach_id = (SELECT nullif(current_setting('app.khach', true), '')::bigint))
  WITH CHECK (khach_id = (SELECT nullif(current_setting('app.khach', true), '')::bigint));
CREATE INDEX CONCURRENTLY ON don_hang (khach_id);
```

```sql
BEGIN;
SELECT set_config('app.khach', $1, true);   -- true: chỉ sống trong giao dịch này
SELECT … FROM don_hang …;
COMMIT;
```

- `nullif(…, '')` cần thiết: sau khi giao dịch kết thúc, tham số trở về chuỗi rỗng chứ không phải `NULL`, và `''::bigint` là lỗi. Thiếu ngữ cảnh thì thấy 0 dòng, đúng ý muốn.
- Bọc trong `(SELECT …)` để hàm được tính một lần thay vì mỗi dòng một lần.
- Vai trò `ung_dung` không phải siêu người dùng, không có `BYPASSRLS`, không phải chủ bảng. Test bằng đúng vai trò này; test bằng tài khoản quản trị luôn xanh giả.
- Với `FORCE` và luật chỉ `TO ung_dung`, chính chủ bảng cũng thấy **0 dòng, sửa 0 dòng mà không báo lỗi** (đã thử trên bản 16); migration thường chạy bằng đúng vai trò này. Chép dữ liệu cũ, đếm dòng sót, `pg_dump` phải chạy bằng vai trò quản trị có `BYPASSRLS`, kèm `SET row_security = off` để PostgreSQL báo lỗi thay vì lọc im lặng (`pg_dump` tự đặt sẵn nên nó báo lỗi).
- Luật `UPDATE` thiếu `WITH CHECK`: có nguồn nói người dùng sang tên bản ghi được, nhưng thử trên bản 16 thì bị chặn vì PostgreSQL lấy `USING` thay thế. Vẫn viết đủ cả hai để người đọc sau không phải đoán; luật `INSERT` thì bắt buộc có `WITH CHECK`.
- `UPDATE … WHERE` cần luật cho phép đọc. Thiếu nó thì sửa 0 dòng mà không báo lỗi.
- View xét RLS theo **chủ view**, không theo người gọi, trừ `WITH (security_invoker = true)` từ bản 15. Đã thử với cùng người gọi: view của siêu người dùng, hoặc của chủ bảng khi không `FORCE`, cho thấy hết; view của chủ bảng khi có `FORCE` cho 0 dòng; view có tùy chọn này cho đúng phần được phép.
- Hàm `SECURITY DEFINER` chạy bằng quyền người tạo và mặc định ai cũng gọi được. Để ở schema riêng, đặt `search_path = ''`, kiểm người gọi bên trong, `REVOKE EXECUTE … FROM PUBLIC`.
- Khóa bộ nhớ đệm và tên tệp tải lên cũng phải mang mã khách. RLS không che được chúng.

### Supabase

- Bảng ở schema lộ ra ngoài (`public`) phải bật RLS. `TO authenticated` một mình là chưa phân quyền, vẫn cần điều kiện chủ sở hữu: `USING ((SELECT auth.uid()) = user_id)`.
- Không dùng `user_metadata` để quyết quyền vì người dùng tự sửa được; dùng `app_metadata`, và nhớ mã cũ còn giá trị tới khi làm mới.
- Khóa `service_role` hoặc khóa bí mật không bao giờ vào mã phía trình duyệt; biến `NEXT_PUBLIC_…` là công khai.
- Ghi đè tệp ở Storage cần cả quyền `INSERT`, `SELECT`, `UPDATE`.
