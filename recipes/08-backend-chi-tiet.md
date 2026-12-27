# 08 · Backend theo từng loại việc

Hạng mục `backend` tách thành 18 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung và câu giao việc nằm ở [trang nhóm 08](08-backend-du-lieu.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất, hãy đo lại trên hệ thống của bạn. Công cụ là thứ nên thử trước; kho chưa cài chạy chúng.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Dữ liệu | [1 Mô hình dữ liệu](#1-mô-hình-dữ-liệu-và-ràng-buộc) · [2 Đổi schema](#2-đổi-schema-khi-hệ-thống-đang-chạy) · [3 Truy vấn chậm](#3-truy-vấn-chậm-và-index) · [4 Tranh chấp, chống trùng](#4-tranh-chấp-và-chống-gửi-trùng) |
| API | [5 Thiết kế API](#5-thiết-kế-api) · [6 Webhook](#6-nhận-và-gửi-webhook) · [7 Gọi dịch vụ ngoài](#7-gọi-dịch-vụ-ngoài) · [8 Realtime](#8-realtime) |
| Danh tính | [9 Đăng nhập](#9-đăng-nhập-và-phiên) · [10 Phân quyền](#10-phân-quyền-và-nhiều-khách-hàng) |
| Xử lý nền | [11 Hàng đợi](#11-việc-nền-và-hàng-đợi) · [12 Cache](#12-cache) · [13 Nhập, xuất hàng loạt](#13-nhập-và-xuất-hàng-loạt) |
| Nghiệp vụ | [14 Thanh toán](#14-thanh-toán) · [15 Tệp tải lên](#15-tệp-tải-lên) · [16 Tìm kiếm](#16-tìm-kiếm) |
| Kiến trúc | [17 Chọn khung, chia mô-đun](#17-chọn-khung-và-chia-mô-đun) · [18 Dùng CMS, ERP hay tách dịch vụ](#18-dùng-nền-tảng-có-sẵn-hay-tách-dịch-vụ) |

**Thứ tự cho dự án mới:** 17 → 1 → 5 → 9 → 10 → 4 → 11, còn lại làm khi cần tới.

## Dữ liệu

### 1. Mô hình dữ liệu và ràng buộc

1. **Chuẩn bị:** danh sách bất biến viết bằng câu thường, ví dụ "một đơn chỉ thanh toán một lần"; vòng đời của từng thứ; 5 câu hỏi báo cáo sẽ hỏi.
2. **Bắt đầu từ:** vẽ 5–10 bảng lõi trên một trang, chưa viết mã.
3. **Làm:** đặt kiểu đúng (tiền là số nguyên hoặc thập phân chính xác, thời gian UTC) → khóa ngoại, duy nhất, `CHECK`, `NOT NULL` → trạng thái là danh sách đóng → lưu giá tại thời điểm bán, không chỉ trỏ tới giá hiện tại.
4. **Đạt khi:** ghi thẳng dữ liệu sai vào CSDL thì bị từ chối; mỗi bất biến chỉ ra được ràng buộc hoặc giao dịch bảo vệ nó.
5. **Bàn giao:** sơ đồ bảng, nghĩa từng cột khó hiểu, dữ liệu mẫu.
6. **Theo dõi:** truy vấn đối soát chạy hằng đêm tìm dòng vi phạm bất biến chưa ràng buộc được.

**Hay hỏng:** một cột JSON chứa mọi thứ; `NULL` vừa nghĩa là "chưa biết" vừa nghĩa là "không có"; xóa mềm nhưng quên lọc ở vài truy vấn.

### 2. Đổi schema khi hệ thống đang chạy

1. **Chuẩn bị:** cỡ bảng, lượng ghi, bản sao dữ liệu cỡ thật, backup đã thử khôi phục.
2. **Bắt đầu từ:** [pressly/goose](../34-backend-data-identity-integration/README.md#goose-migrations) để quản phiên bản, [ariga/atlas](../34-backend-data-identity-integration/README.md#n2-ariga-atlas) để soi migration nguy hiểm.
3. **Làm:** thêm cái mới → mã ghi cả hai → chép dữ liệu cũ theo lô nhỏ → chuyển đọc → bỏ cái cũ ở lần phát hành **sau**. Mọi lệnh có `lock_timeout`; index tạo bằng `CONCURRENTLY`; ràng buộc thêm `NOT VALID` rồi `VALIDATE`.
4. **Đạt khi:** bản mã cũ và mới cùng chạy được trên schema giữa chừng; đã đo thời gian khóa trên bản sao.
5. **Bàn giao:** lệnh chạy, lệnh lùi, điều kiện dừng, người theo dõi.
6. **Theo dõi:** khóa chờ, độ trễ bản sao, số dòng còn chưa chép.

**Hay hỏng:** đổi tên cột trong một bước; chép 10 triệu dòng trong một giao dịch; sửa tệp migration đã chạy ở nơi khác.

### 3. Truy vấn chậm và index

1. **Chuẩn bị:** danh sách truy vấn tốn nhất theo **tổng** thời gian, không chỉ câu chậm nhất; dữ liệu cỡ thật.
2. **Bắt đầu từ:** `EXPLAIN (ANALYZE, BUFFERS)` cho 3 truy vấn đứng đầu. `ANALYZE` chạy thật câu lệnh, nên với lệnh ghi phải bọc trong giao dịch rồi hủy.
3. **Làm:** bỏ gọi N+1 → chỉ lấy cột cần → index theo điều kiện bằng trước, khoảng sau → phân trang theo khóa thay `OFFSET` lớn → đo lại.
4. **Đạt khi:** p95 đạt mức đặt trước ở tải thật, và lệnh ghi không chậm đi đáng kể vì index mới.
5. **Bàn giao:** kế hoạch truy vấn trước và sau, lý do của từng index.
6. **Theo dõi:** index không ai dùng thì bỏ; xem lại khi dữ liệu tăng gấp mười.

**Hay hỏng:** thêm index theo cảm giác; đo trên máy dev có 100 dòng; dùng cache để che truy vấn tồi.

### 4. Tranh chấp và chống gửi trùng

1. **Chuẩn bị:** chỗ nào hai người có thể sửa cùng thứ; thao tác nào client sẽ gửi lại.
2. **Bắt đầu từ:** viết test bắn 20 yêu cầu song song trước, xem nó đỏ.
3. **Làm:** cập nhật có điều kiện trong một câu lệnh (`… SET ton = ton - 1 WHERE id = … AND ton > 0`) → không đủ thì `SELECT … FOR UPDATE` hoặc cột phiên bản → khóa chống trùng lưu với ràng buộc duy nhất, cùng giao dịch với kết quả. Mức cô lập mặc định của PostgreSQL là Read Committed; dùng mức cao hơn thì ứng dụng [phải sẵn sàng chạy lại cả giao dịch khi gặp mã lỗi `40001`](https://www.postgresql.org/docs/current/transaction-iso.html).
4. **Đạt khi:** 20 yêu cầu cùng khóa cho một kết quả; món cuối cùng chỉ bán một lần; cùng khóa nhưng khác nội dung thì bị từ chối.
5. **Bàn giao:** tài liệu nêu khóa giữ bao lâu, client nên thử lại khi nào.
6. **Theo dõi:** số lần đụng khóa, deadlock, yêu cầu trùng.

**Hay hỏng:** đọc rồi mới ghi; khóa trong bộ nhớ khi có hai máy chủ; gọi mạng trong lúc giữ khóa CSDL.

## API

### 5. Thiết kế API

1. **Chuẩn bị:** ai gọi, họ cần làm xong việc gì, phiên bản client cũ còn sống bao lâu.
2. **Bắt đầu từ:** viết OpenAPI cho 3 thao tác chính, để người gọi đọc thử; kiểm văn phong bằng [stoplightio/spectral](../29-software-architecture-api-contracts/README.md#ch-spectral).
3. **Làm:** tên theo nghiệp vụ → lỗi theo một khuôn, chuẩn sẵn có là [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) (`type`, `status`, `title`, `detail`, `instance`) → phân trang và trần kích thước cho mọi danh sách → khóa chống trùng cho lệnh tạo.
4. **Đạt khi:** [schemathesis/schemathesis](../30-software-testing-quality/README.md#schemathesis-factory) không tìm ra lỗi 500; [oasdiff/oasdiff](../29-software-architecture-api-contracts/README.md#oasdiff-compatibility-gates) trong CI chặn thay đổi phá client.
5. **Bàn giao:** tài liệu có ví dụ chạy được ([scalar/scalar](../16-docs-tools/README.md#ch-scalar)), mã lỗi, giới hạn tốc độ.
6. **Theo dõi:** ai còn gọi bản cũ, lỗi 4xx nhiều nhất là do tài liệu khó hiểu ở đâu.

**Hay hỏng:** trả 200 kèm `"success": false`; lộ mã lỗi CSDL ra ngoài; thêm trường bắt buộc vào API đang có người dùng.

### 6. Nhận và gửi webhook

1. **Chuẩn bị:** tài liệu của bên gửi, khóa ký, cách gửi lại sự kiện thử.
2. **Bắt đầu từ:** lưu nguyên thân yêu cầu rồi trả 2xx, chưa xử lý gì. Tự gửi webhook cho người khác thì theo [standard-webhooks/standard-webhooks](../34-backend-data-identity-integration/README.md#n2-standard-webhooks).
3. **Làm:** kiểm chữ ký trên **thân thô** → ghi mã sự kiện, trùng thì bỏ qua → đưa vào hàng đợi → trả 2xx → xử lý sau, khi cần thì hỏi lại API để lấy trạng thái mới nhất. Stripe nói rõ sự kiện [có thể đến trùng và không đúng thứ tự](https://docs.stripe.com/webhooks).
4. **Đạt khi:** gửi trùng, đảo thứ tự, chữ ký sai, thân bị sửa một ký tự đều cho kết quả đúng.
5. **Bàn giao:** cách phát lại một sự kiện, cách đổi khóa ký không gián đoạn.
6. **Theo dõi:** tuổi sự kiện cũ nhất chưa xử lý; đối soát hằng ngày với bên gửi để bắt sự kiện mất.

**Hay hỏng:** kiểm chữ ký sau khi đã đọc JSON; xử lý xong mới trả lời nên bị gửi lại; tin số tiền trong webhook mà không so với đơn.

### 7. Gọi dịch vụ ngoài

1. **Chuẩn bị:** giới hạn tốc độ, giá mỗi lần gọi, điều gì xảy ra với người dùng khi bên kia chết.
2. **Bắt đầu từ:** đặt thời hạn cho mọi lời gọi. Nhiều thư viện mặc định chờ rất lâu hoặc vô hạn.
3. **Làm:** gói sau một lớp của mình → thời hạn → thử lại giãn dần có ngẫu nhiên, chỉ với lỗi tạm thời và thao tác lặp lại an toàn → ngắt mạch khi lỗi liên tục → phương án khi hỏng.
4. **Đạt khi:** dùng [Shopify/toxiproxy](../30-software-testing-quality/README.md#nt-shopify-toxiproxy) làm chậm, cắt, trả lỗi thì hệ thống vẫn phục vụ phần còn lại.
5. **Bàn giao:** bảng phụ thuộc: chết thì mất tính năng nào, ai liên hệ.
6. **Theo dõi:** độ trễ và tỷ lệ lỗi theo từng nhà cung cấp, chi phí.

**Hay hỏng:** thử lại ở ba tầng, mỗi tầng ba lần, thành 27 lần gọi; ghi khóa API vào nhật ký; thử lại lệnh chuyển tiền không có khóa chống trùng.

### 8. Realtime

1. **Chuẩn bị:** dữ liệu cũ bao lâu thì vẫn chấp nhận được; số kết nối cùng lúc.
2. **Bắt đầu từ:** hỏi lại định kỳ, hoặc SSE nếu chỉ một chiều. Hai chiều mới dùng WebSocket ([websockets/ws](../34-backend-data-identity-integration/README.md#anhkysuai-websockets-ws), [socketio/socket.io](../34-backend-data-identity-integration/README.md#anhkysuai-socketio-socket.io)); âm thanh, hình ảnh thì [livekit/livekit](../34-backend-data-identity-integration/README.md#anhkysuai-livekit-livekit).
3. **Làm:** xác thực lúc mở kết nối → kiểm quyền từng kênh → đánh số tin → client nối lại thì xin phần thiếu → giới hạn bộ đệm cho client chậm.
4. **Đạt khi:** ngắt mạng 30 giây rồi nối lại không mất, không lặp tin; thu hồi quyền thì kết nối đang mở cũng dừng nhận.
5. **Bàn giao:** quy ước tin nhắn, cách khởi động lại máy chủ mà client tự nối lại.
6. **Theo dõi:** số kết nối, tỷ lệ nối lại, độ trễ từ lúc ghi tới lúc hiện.

**Hay hỏng:** mọi client nối lại cùng một giây sau khi triển khai; coi tin đã gửi là tin đã nhận; giữ trạng thái chỉ trong bộ nhớ của một máy.

## Danh tính

### 9. Đăng nhập và phiên

1. **Chuẩn bị:** ai đăng nhập, mức rủi ro, có cần đăng nhập chung của công ty không.
2. **Bắt đầu từ:** dùng đồ có sẵn: [better-auth/better-auth](../34-backend-data-identity-integration/README.md#anhkysuai-better-auth-better-auth) trong ứng dụng TypeScript, [keycloak/keycloak](../34-backend-data-identity-integration/README.md#keycloak) hoặc [goauthentik/authentik](../34-backend-data-identity-integration/README.md#anhkysuai-goauthentik-authentik) khi nhiều ứng dụng dùng chung.
3. **Làm:** passkey hoặc nhiều lớp cho quản trị → phiên lưu ở máy chủ, thu hồi được → cookie `HttpOnly`, `Secure`, `SameSite` → đổi mã phiên sau khi đăng nhập hoặc tăng quyền → giới hạn số lần thử. Buộc phải tự lưu mật khẩu thì OWASP nêu mức tối thiểu [Argon2id 19 MiB bộ nhớ, 2 vòng, 1 luồng](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).
4. **Đạt khi:** đổi mật khẩu thì phiên khác bị đăng xuất; liên kết đặt lại dùng một lần và hết hạn; thông báo không cho biết email nào đã tồn tại. OWASP yêu cầu mã phiên có [ít nhất 64 bit ngẫu nhiên](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html).
5. **Bàn giao:** cách khóa tài khoản, thu hồi mọi phiên, lấy lại quyền quản trị khi mất thiết bị.
6. **Theo dõi:** đăng nhập thất bại tăng vọt, nơi lạ, tỷ lệ người bật lớp hai.

**Hay hỏng:** JWT sống lâu, không thu hồi được; để token ở `localStorage`; luồng quên mật khẩu yếu hơn luồng đăng nhập.

### 10. Phân quyền và nhiều khách hàng

1. **Chuẩn bị:** bảng vai trò × hành động × đối tượng; dữ liệu nào thuộc khách nào.
2. **Bắt đầu từ:** test "tài khoản B đọc, sửa, xóa đồ của A" cho mọi đường dẫn có mã số.
3. **Làm:** kiểm ở máy chủ, một chỗ, mặc định từ chối → mọi truy vấn lọc theo khách → thêm lớp thứ hai bằng row-level security. Lưu ý của PostgreSQL: [siêu người dùng, vai trò có `BYPASSRLS` và thường cả chủ bảng đều bỏ qua luật này](https://www.postgresql.org/docs/current/ddl-rowsecurity.html), nên ứng dụng phải kết nối bằng vai trò khác. Luật phức tạp thì [cerbos/cerbos](../12-ai-security-guardrails/README.md#nt-cerbos) hoặc [openfga/openfga](../12-ai-security-guardrails/README.md#openfga).
4. **Đạt khi:** ma trận đủ ô, mỗi ô có test; test chạy bằng đúng vai trò CSDL của bản thật.
5. **Bàn giao:** ma trận quyền là tài liệu sống, cách cấp quyền tạm có hạn.
6. **Theo dõi:** lần bị từ chối bất thường; rà quyền quản trị mỗi quý.

**Hay hỏng:** quên lọc ở API xuất báo cáo, tìm kiếm, tải tệp và việc nền; chỉ ẩn nút; kết nối dùng chung giữ lại thông tin khách trước.

## Xử lý nền

### 11. Việc nền và hàng đợi

1. **Chuẩn bị:** việc nào người dùng không cần chờ; làm hai lần có hại gì.
2. **Bắt đầu từ:** hàng đợi trong Postgres đang có: [timgit/pg-boss](../21-autonomous-workflows/README.md#n2-timgit-pg-boss) hoặc [graphile/worker](../21-autonomous-workflows/README.md#n2-graphile-worker). PostgreSQL nêu `SKIP LOCKED` dùng được cho [bảng kiểu hàng đợi có nhiều nơi nhận việc](https://www.postgresql.org/docs/current/sql-select.html).
3. **Làm:** ghi việc cùng giao dịch với dữ liệu → tiến trình khác lấy → mỗi việc lặp lại được → thử lại có trần → hết lượt vào hàng chờ xử lý tay.
4. **Đạt khi:** tắt tiến trình ở giữa việc rồi bật lại: không mất, không gửi trùng; một việc lỗi không chặn việc sau.
5. **Bàn giao:** màn hình xem việc lỗi, nút chạy lại, cách tắt êm khi triển khai.
6. **Theo dõi:** **tuổi của việc cũ nhất**, quan trọng hơn số lượng; tỷ lệ lỗi theo loại.

**Hay hỏng:** ghi CSDL xong mới đẩy hàng đợi, chết ở giữa là mất việc; nhét cả đối tượng vào hàng đợi thay vì mã số; tin vào lời hứa "đúng một lần".

### 12. Cache

1. **Chuẩn bị:** số đo cho thấy chậm ở đâu; dữ liệu cũ bao lâu thì chấp nhận được.
2. **Bắt đầu từ:** sửa truy vấn trước, rồi tới cache HTTP; cuối cùng mới là [valkey-io/valkey](../34-backend-data-identity-integration/README.md#anhkysuai-valkey-io-valkey).
3. **Làm:** khóa có phiên bản và mã khách hàng → thời hạn cho mọi khóa, cộng ngẫu nhiên → cách làm mới khi ghi → chỉ một yêu cầu dựng lại khi hết hạn.
4. **Đạt khi:** xóa sạch cache lúc cao điểm mà hệ thống vẫn đứng; không ai thấy dữ liệu của người khác.
5. **Bàn giao:** bảng khóa: chứa gì, sống bao lâu, ai xóa.
6. **Theo dõi:** tỷ lệ trúng, bộ nhớ, thời gian khi trượt.

**Hay hỏng:** cache trang có thông tin cá nhân; khóa thiếu ngôn ngữ hoặc quyền; dùng cache làm nơi lưu duy nhất.

### 13. Nhập và xuất hàng loạt

1. **Chuẩn bị:** tệp thật xấu nhất: sai mã hóa, thiếu cột, ngày kiểu Việt Nam, số có dấu chấm phân cách.
2. **Bắt đầu từ:** chế độ xem trước: đếm đúng, sai, trùng, chưa ghi gì.
3. **Làm:** nạp vào bảng tạm → kiểm từng dòng → báo lỗi theo số dòng → người xác nhận → ghi theo lô, chạy lại an toàn. Xuất thì đọc theo luồng, chạy nền, gửi liên kết có hạn.
4. **Đạt khi:** nhập lại cùng tệp không nhân đôi; tổng tiền trước và sau khớp; mở bằng Excel không mất số 0 đầu và dấu tiếng Việt.
5. **Bàn giao:** tệp mẫu, danh sách lỗi hay gặp, cách hủy một lần nhập.
6. **Theo dõi:** cột nào bị sai nhiều thì sửa mẫu, không trách người nhập.

**Hay hỏng:** ô bắt đầu bằng `=` thành công thức khi mở bằng Excel; đọc cả tệp vào bộ nhớ; lỗi ở dòng 9.000 làm mất 8.999 dòng trước mà không báo.

## Nghiệp vụ

### 14. Thanh toán

1. **Chuẩn bị:** cổng thanh toán, môi trường thử, quy định hóa đơn, ai đối soát.
2. **Bắt đầu từ:** trang thanh toán của cổng, để số thẻ không đi qua máy chủ của bạn. Nhiều cổng thì xem [juspay/hyperswitch](../34-backend-data-identity-integration/README.md#anhkysuai-juspay-hyperswitch).
3. **Làm:** số tiền tính ở máy chủ → bảng trạng thái có chiều đi rõ ràng → khóa chống trùng → xác nhận bằng webhook hoặc hỏi lại cổng, **không** bằng trang quay về → sổ giao dịch chỉ thêm, không sửa.
4. **Đạt khi:** đóng trình duyệt giữa chừng, bấm hai lần, webhook đến trước trang quay về, hoàn một phần đều ra đúng số dư.
5. **Bàn giao:** quy trình hoàn tiền, khiếu nại, và đối soát cuối ngày.
6. **Theo dõi:** lệch với sao kê (mục tiêu 0), đơn treo quá lâu, tỷ lệ thất bại theo ngân hàng.

**Hay hỏng:** tin số tiền từ trình duyệt; dùng số thực cho tiền; làm tròn khác nhau giữa hóa đơn và tổng.

**Cần người quyết:** bật tiền thật, thay đổi luật hoàn tiền.

### 15. Tệp tải lên

1. **Chuẩn bị:** loại tệp thật sự cần, cỡ tối đa, ai được xem.
2. **Bắt đầu từ:** kho đối tượng riêng, liên kết ký có hạn; tự host xem [seaweedfs/seaweedfs](../34-backend-data-identity-integration/README.md#anhkysuai-seaweedfs-seaweedfs).
3. **Làm:** theo [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html): danh sách đuôi cho phép → kiểm loại thật, không tin `Content-Type` → tên do hệ thống đặt → giới hạn cỡ → chỉ người có quyền → lưu ngoài thư mục web. Thêm: xử lý ảnh, PDF trong môi trường cô lập.
4. **Đạt khi:** tệp giả đuôi, tên chứa `../`, tệp nén bung cực lớn đều bị chặn; người khác đoán liên kết không mở được.
5. **Bàn giao:** thời hạn giữ, cách xóa theo yêu cầu của chủ dữ liệu.
6. **Theo dõi:** dung lượng, tệp mồ côi không ai trỏ tới.

**Hay hỏng:** thư mục công khai; giữ nguyên vị trí GPS trong ảnh; backup CSDL mà quên backup tệp.

### 16. Tìm kiếm

1. **Chuẩn bị:** 50 câu tìm thật kèm kết quả mong muốn, gồm câu không dấu và gõ sai.
2. **Bắt đầu từ:** tìm toàn văn trong Postgres; khi cần sửa lỗi gõ và lọc nhanh thì [meilisearch/meilisearch](../34-backend-data-identity-integration/README.md#chuyen-meilisearch) hoặc [typesense/typesense](../34-backend-data-identity-integration/README.md#chuyen-typesense).
3. **Làm:** chuẩn hóa NFC, thêm bản không dấu → chọn trường và trọng số → lọc quyền → đồng bộ khi dữ liệu đổi → cách dựng lại toàn bộ.
4. **Đạt khi:** kết quả đúng nằm trong 5 vị trí đầu ở tỷ lệ đã đặt; sửa hoặc xóa thì chỉ mục đổi theo trong thời gian cho phép.
5. **Bàn giao:** lệnh dựng lại chỉ mục, danh sách từ đồng nghĩa.
6. **Theo dõi:** câu không có kết quả và câu không ai bấm, đó là danh sách việc cải tiến.

**Hay hỏng:** coi chỉ mục là dữ liệu gốc; tìm ra tiêu đề tài liệu mà người dùng không có quyền xem.

## Kiến trúc

### 17. Chọn khung và chia mô-đun

1. **Chuẩn bị:** nhóm đang giỏi gì, ai sẽ nuôi mã 3 năm tới, yêu cầu tải thật.
2. **Bắt đầu từ:** khung nhóm đã quen: [django/django](../13-dev-stack-devops/README.md#ch-django), [fastapi/fastapi](../13-dev-stack-devops/README.md#ch-fastapi), [nestjs/nest](../13-dev-stack-devops/README.md#ch-nestjs), [spring-projects/spring-boot](../13-dev-stack-devops/README.md#ch-spring-boot), [laravel/laravel](../34-backend-data-identity-integration/README.md#anhkysuai-2026-11-23-laravel-laravel) hoặc [gin-gonic/gin](../34-backend-data-identity-integration/README.md#chuyen-gin). Tốc độ khung hiếm khi là chỗ nghẽn; CSDL mới hay là.
3. **Làm:** một lát dọc chạy thật → chia mô-đun theo nghiệp vụ → mô-đun gọi nhau qua giao diện, không đọc bảng của nhau → luật nghiệp vụ tách khỏi khung.
4. **Đạt khi:** người mới dựng được môi trường trong một buổi; máy kiểm được luật phụ thuộc giữa mô-đun.
5. **Bàn giao:** bản ghi quyết định: chọn gì, bỏ gì, khi nào xem lại.
6. **Theo dõi:** chỗ sửa một việc phải đụng năm mô-đun là ranh giới đặt sai.

**Hay hỏng:** thêm lớp trừu tượng cho thứ chỉ có một cách làm; chọn theo bảng đo tốc độ; mẫu khởi tạo đầy tính năng không ai dùng.

### 18. Dùng nền tảng có sẵn hay tách dịch vụ

1. **Chuẩn bị:** phần nào làm nên khác biệt của bạn, phần nào ai cũng giống ai.
2. **Bắt đầu từ:** thử nền tảng có sẵn cho phần giống nhau: nội dung [payloadcms/payload](../34-backend-data-identity-integration/README.md#anhkysuai-payloadcms-payload) hoặc [strapi/strapi](../34-backend-data-identity-integration/README.md#chuyen-strapi); bán hàng [medusajs/medusa](../34-backend-data-identity-integration/README.md#chuyen-medusa); quản trị doanh nghiệp [frappe/erpnext](../34-backend-data-identity-integration/README.md#anhkysuai-frappe-erpnext) hoặc [odoo/odoo](../34-backend-data-identity-integration/README.md#anhkysuai-odoo-odoo); backend dựng sẵn [supabase/supabase](../13-dev-stack-devops/README.md#ch-supabase).
3. **Làm:** chạy 3 quy trình khó nhất trên bản thử → mở rộng qua điểm nối chính thức, không sửa lõi → kiểm đường xuất dữ liệu. Chỉ tách dịch vụ riêng khi có lý do vận hành: tải khác hẳn, nhóm khác chủ, hoặc cần cô lập rủi ro.
4. **Đạt khi:** nâng cấp được lên bản mới ở môi trường thử mà không mất phần tùy biến; dịch vụ tách ra triển khai độc lập được.
5. **Bàn giao:** danh sách tùy biến, license từng phần, cách rời đi.
6. **Theo dõi:** công nâng cấp mỗi bản, số chỗ phải sửa lõi.

**Hay hỏng:** ép quy trình đặc thù vào ERP bằng cách sửa lõi; tách microservice nhưng chung một CSDL; quên rằng phần mềm mở có phần thương mại riêng.

## Nguồn và giới hạn

OWASP, RFC 9457, PostgreSQL và Stripe đọc ngày 27/12/2026. Ba chỗ đọc qua bản trích của trang dài, nên mở lại nguyên văn trước khi dựa vào: `SKIP LOCKED`, thuộc tính cookie và việc đổi mã phiên. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo. Chi tiết công cụ: [mục 34](../34-backend-data-identity-integration/README.md).
