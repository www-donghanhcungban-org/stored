# Rà mã và phân quyền

Đọc khi rà một phần mã, một PR, hoặc sửa lỗi "người này thấy dữ liệu của người kia".

## Cái gì là đầu vào của kẻ gây hại

| Họ điều khiển được | Thường không |
|---|---|
| Tham số, thân, đa số header, cookie không ký, tên và nội dung tệp tải lên | Cấu hình, biến môi trường, hằng số |
| Bản ghi CSDL do **người dùng khác** ghi | Bản ghi do quản trị hệ thống ghi |
| `Host`, `X-Forwarded-*` khi không có proxy nào xóa chúng | Cùng header đó khi proxy của mình ghi đè |
| Đầu ra của model AI, tin nhắn WebSocket, webhook chưa kiểm chữ ký | URL dịch vụ nội bộ trong cấu hình |

`requests.get(settings.API_URL)` không phải SSRF. `f"{settings.BASE}/{x}"` thì phải hỏi `x` từ đâu ra. `hashlib.md5` cho checksum tệp là ổn, cho mật khẩu là lỗi. `{{ x }}` của Django, `{x}` của React đã tự mã hóa; chỉ soi `|safe`, `mark_safe`, `dangerouslySetInnerHTML`, `v-html`.

## Phân quyền

Một câu hỏi: **tôi là A, biết mã bản ghi của B, tôi làm được gì với nó?** Tìm hiểu repo này kiểm quyền ở đâu (decorator, middleware, lớp cha, manager, chính sách dòng của CSDL) rồi mới tìm chỗ hở.

Đi đủ các đường tới cùng một dữ liệu:

- Liệt kê, chi tiết, tạo (ai đặt chủ sở hữu: máy chủ hay thân yêu cầu), sửa, xóa, thao tác hàng loạt.
- Xuất tệp, nhập tệp, bản xem trước, liên kết chia sẻ, liên kết đã ký, tìm kiếm, đếm, sắp xếp theo trường ẩn.
- Việc nền, webhook, bản API cũ, GraphQL, bộ phân giải mã chung (`node(id)`), con trỏ phân trang: con trỏ phải gắn với người dùng và bộ lọc ban đầu.
- Bản sao: bộ nhớ đệm, chỉ mục tìm kiếm, kho phân tích. Khóa đệm thiếu mã khách hàng là rò chéo. Đổi quyền xong bản sao nào còn cho xem, bao lâu.

Quyền theo **trường** tách khỏi quyền theo bản ghi. Đầu ra: danh sách trường được phép theo vai trò, không trả cả đối tượng. Đầu vào: danh sách trường được sửa; thử gửi kèm `role`, `owner_id`, `price`, `verified`.

Sửa đúng: đưa điều kiện sở hữu vào **chính truy vấn**, để bản ghi của người khác không bao giờ được tải lên.

```python
# hở: chỉ kiểm đăng nhập
don = Order.objects.get(pk=pk)
# đúng: không thuộc khách này thì coi như không có
don = get_object_or_404(Order, pk=pk, tenant_id=request.user.tenant_id)
```

Trả 404 cho cả "không có" và "không được xem"; hai mã khác nhau là cho dò. Mã UUID khó đoán không thay được kiểm quyền.

Test tối thiểu cho mỗi tài nguyên: A đọc, sửa, xóa, xuất của B đều bị từ chối; A làm với của A thì được; khách bị khóa hoặc vừa đổi quyền thì mất quyền ngay.

## Nhận URL từ ngoài

Gặp ở xem trước liên kết, webhook, nhập ảnh, tạo PDF, công cụ duyệt web của agent.

1. Nơi đến biết trước: nhận mã định danh, tự dựng URL. Hết việc.
2. Buộc nhận URL: chỉ `https`, bỏ phần tài khoản trong URL, phân giải **tất cả** địa chỉ, loại mọi địa chỉ không phải Internet công cộng (`python3 scripts/kiem_dia_chi.py`).
3. Kết nối tới đúng IP vừa kiểm nhưng giữ tên miền cho SNI và chứng chỉ. Mẫu hay gặp là thay tên bằng IP ngay trong URL rồi đặt header `Host`: với HTTPS nó hỏng kiểm chứng chỉ, và người ta "sửa" bằng cách tắt kiểm. Dùng hook kết nối hoặc transport của thư viện, hoặc proxy ra ngoài có lọc.
4. Tắt chuyển hướng; cần thì tự theo và kiểm lại từng chặng. Giới hạn thời gian và dung lượng.
5. Tiến trình gọi ra nằm ở mạng không với tới nội bộ. AWS: bắt buộc IMDSv2.
6. Chuyển sang máy chủ khác thì bỏ `Authorization` và cookie.

Ca phải bị chặn: `127.0.0.1`, `[::1]`, `169.254.169.254`, `[::ffff:169.254.169.254]`, `[::ffff:0:a9fe:a9fe]`, `[fec0::1]`, `100.64.0.1`, `http://2852039166/`, tên miền trỏ về nội bộ, chuyển hướng về nội bộ.

## Nghiệp vụ và đồng thời

Máy quét không thấy loại này.

- Kiểm rồi mới ghi ở hai bước: mã giảm giá, số dư, hạn mức, duyệt đơn, "tài khoản đầu tiên là quản trị". Gộp thành một câu ghi có điều kiện hoặc ràng buộc duy nhất, thử bằng hai yêu cầu đồng thời.
- Giá, số lượng, thuế, loại tiền tính lại ở máy chủ khi chốt. Thử số âm, 0, rất lớn, chuỗi thay số.
- Webhook thanh toán: kiểm chữ ký trên **thân gốc**, khử trùng theo mã sự kiện, khớp mã giao dịch, số tiền và loại tiền; tổng hoàn không vượt số đã thu.
- Duyệt một yêu cầu rồi sửa nội dung sau khi duyệt: gắn phê duyệt với mã băm của nội dung, dùng một lần, người tạo không tự duyệt.
- Dữ liệu từ kho, bản khôi phục, tệp nhập vào không mặc nhiên sạch vì "đã kiểm lúc vào".

## Mặc định của khung hay bị quên

Kiểm theo phiên bản trong tệp khóa. Những điểm dưới đây chỉ thấy khi biết cấu hình **thiếu** gì.

| Nơi | Kiểm |
|---|---|
| Express | Không có chống CSRF sẵn; `trust proxy: true` nhận IP từ header khách gửi; `cors({origin: true, credentials: true})` cho mọi trang đọc câu trả lời; `NODE_ENV` không đặt thì trả stack trace |
| Django | `ALLOWED_HOSTS=['*']` làm liên kết đặt lại mật khẩu theo `Host` của kẻ gây hại; `SESSION_COOKIE_SECURE` mặc định tắt |
| Flask | Không có CSRF sẵn; phiên là cookie đọc được, chỉ ký; mẫu không mang đuôi `.html`, `.xml` không tự mã hóa |
| Spring Boot | `management.endpoints.web.exposure.include=*` phơi mọi điểm quản trị. Bản mới che giá trị của `env`, và từ 3.5 khóa `heapdump`; chỉ báo lộ khóa khi thấy `management.endpoint.env.show-values` là `always` (`when-authorized` thì xem ai được coi là có quyền), `management.endpoint.heapdump.access` được mở, hoặc bản trước 3.5 phơi `heapdump` |
| nginx | `add_header` trong `location` xóa **mọi** `add_header` của `server`; `alias` thiếu `/` cuối ở `location` cho đi lên thư mục cha |
| Vite | Biến `VITE_*` là công khai |
| Nền tảng tĩnh | Tên miền xem trước và tên miền mặc định chạy cùng mã nhưng thường nằm ngoài lớp bảo vệ |

## Khóa rò qua đối tượng

Rò gián tiếp cần hai thứ, thường viết cách nhau nhiều tháng: một lớp **giữ** khóa trong trường, và một chỗ **ghi cả đối tượng** ra log, trace, báo lỗi.

- `field(repr=False)` của dataclass chỉ chặn `repr`, `asdict` vẫn ra khóa. Pydantic cần cả `repr=False` và `exclude=True`, hoặc `SecretStr`.
- `private` của TypeScript không chặn `JSON.stringify`; trường `#rieng` thì chặn.
- Test: đưa đối tượng qua đúng bộ ghi mà hệ thống dùng rồi khẳng định chuỗi khóa không có mặt.

## Mức nặng

- **Nghiêm trọng:** không cần đăng nhập mà chạy được mã, đọc toàn bộ kho, chiếm tài khoản bất kỳ.
- **Cao:** phá hẳn một lớp bảo vệ có hậu quả thật: vượt đăng nhập, đọc hoặc ghi chéo khách hàng, script lưu lại chạy ở máy người khác.
- **Vừa:** vượt ranh giới thật nhưng phạm vi hẹp hoặc điều kiện hiếm.
- **Thấp:** lộ thông tin không bí mật.

"Cần xác minh" thì chưa gán mức. Thiếu header, thiếu lớp phụ khi lớp chính đã chặn: để ở mục gợi ý, không gọi là lỗ hổng.
