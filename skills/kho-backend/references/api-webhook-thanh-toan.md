# API, chống trùng, webhook, thanh toán

## Thiết kế API

- Viết hợp đồng trước (OpenAPI hoặc kiểu), cho người gọi đọc thử 3 thao tác chính.
- Một khuôn lỗi cho cả hệ thống. Chưa có khuôn thì dùng RFC 9457 (`type`, `title`, `status`, `detail`, `instance`) và thêm một mã máy đọc được. Đã có khuôn thì theo khuôn đó, đừng đổi nửa chừng.
- Danh sách nào cũng có trần. Phân trang theo khóa `(tao_luc, id)`; số trang và `OFFSET` chỉ hợp với bảng nhỏ hoặc trang quản trị. Con trỏ phải có cột phá hòa, thiếu nó thì mất dòng khi trùng thời điểm.
- Thêm trường không bắt buộc là an toàn. Bỏ trường, đổi kiểu, thêm trường bắt buộc, đổi thứ tự mặc định, đổi câu chữ lỗi mà client đang so chuỗi: đều có thể phá client.
- Dữ liệu từ dịch vụ ngoài là đầu vào không tin được: kiểm khuôn trước khi dùng.

## Khóa chống trùng

Khóa sinh từ **ý định**, không từ lần thử:

| Khóa | Được không |
|---|---|
| Sinh mới ở mỗi lần thử, có giờ hiện tại | Không, lần thử lại nào cũng thành yêu cầu mới |
| `khach:sotien` | Không, hai lần mua thật bị gộp làm một |
| Client sinh một lần rồi dùng lại; `thu-tien:v1:<mã đơn>` | Được |

```sql
CREATE TABLE khoa_chong_trung (
  khach_id   bigint NOT NULL,
  khoa       text   NOT NULL,
  bam_than   text   NOT NULL,
  trang_thai text   NOT NULL DEFAULT 'dang_chay'
             CHECK (trang_thai IN ('dang_chay','xong','bi_tu_choi')),
  ket_qua    jsonb,
  tao_luc    timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (khach_id, khoa)
);
```

Hai trường hợp, đừng lẫn:

- **Tác dụng nằm trong cùng CSDL:** chèn khóa, ghi dữ liệu, lưu kết quả trong **một** giao dịch. Yêu cầu trùng sẽ chờ ở ràng buộc duy nhất rồi đọc kết quả đã lưu.
- **Tác dụng ở bên ngoài** (thu tiền, gửi thư): chèn khóa rồi `COMMIT` trước, gọi ra ngoài kèm khóa của bên đó, sau cùng ghi kết quả. Quá hạn hay đứt mạng thì **để nguyên** `dang_chay` cho tiến trình đối soát hỏi lại bên kia; đừng đổi sang hỏng, đừng cho người thứ hai chạy.

Gặp dòng đã có: khác `bam_than` → 422; `dang_chay` → 409 hoặc 202 kèm địa chỉ xem trạng thái; `xong`, `bi_tu_choi` → trả lại kết quả cũ.

Giữ khóa lâu hơn đường gửi lại dài nhất. Khóa sống 24 giờ mà hàng đợi lỗi giữ việc 7 ngày thì sẽ trùng.

## Nhận webhook

1. Lấy **thân thô** trước mọi bộ đọc JSON, kiểm chữ ký bằng thư viện của bên gửi. Khung nào tự đọc JSON thì tắt cho đúng đường dẫn này. Kiểm cả độ lệch thời gian nếu bên gửi có ký kèm giờ.
2. `INSERT` mã sự kiện vào bảng có khóa duy nhất, cùng thân thô. Trùng thì trả 2xx luôn.
3. Trả 2xx, xử lý sau ở việc nền. Lưu hỏng thì trả 5xx để bên kia gửi lại.
4. Khi xử lý, coi sự kiện là **lời báo có thay đổi**: hỏi lại API lấy trạng thái mới nhất rồi mới ghi. Nhờ vậy đến sai thứ tự không còn hại.
5. Mỗi ngày đối soát danh sách của bên gửi với bảng của mình để bắt sự kiện mất.

"Kiểm đã xử lý chưa → xử lý → đánh dấu" như một nguồn mẫu viết là cuộc đua: hai bản gửi trùng cùng thấy "chưa". Ghi dấu và tác dụng phải cùng một giao dịch.

Đổi khóa ký: nhận cả khóa cũ và mới trong thời gian chuyển, xong mới bỏ khóa cũ.

## Thanh toán

- Số tiền tính ở máy chủ từ giỏ hàng. Lưu giá lúc bán vào dòng đơn. Kiểm số lượng dương, giảm giá không vượt tổng, mã giảm giá có ràng buộc duy nhất theo khách.
- Tiền là số nguyên theo đơn vị nhỏ nhất, hoặc `numeric`. Làm tròn ở một chỗ; tổng hóa đơn bằng tổng các dòng đã làm tròn.
- Trạng thái đơn chỉ đi theo các bước cho phép: `UPDATE … SET trang_thai = 'da_tra' WHERE id = … AND trang_thai = 'cho_tra'`, rồi kiểm đúng 1 dòng đổi.
- Sổ giao dịch chỉ thêm. Hoàn tiền là dòng mới ngược dấu.
- Giữ hàng: trừ tồn trong giao dịch ngắn với hạn giữ, **không** gọi cổng thanh toán khi đang giữ khóa dòng. Quá hạn thì việc nền trả hàng lại.
- Chuyển khoản, QR: đối chiếu cả số tiền lẫn mã đơn; thiếu tiền, thừa tiền, chuyển hai lần đều cần nhánh xử lý.

### Stripe

Theo skill chính thức của Stripe, bản đọc tháng 12/2026; phiên bản API và SDK thay đổi nhanh, xem lại tài liệu trước khi viết.

- Mặc định là Checkout Sessions. PaymentIntents khi thu tiền lúc khách vắng mặt hoặc tự dựng trạng thái thanh toán. Không viết mới bằng Charges, Sources, Card Element.
- **Bỏ** `payment_method_types`: hình thức thanh toán chỉnh ở bảng điều khiển. Ngoại lệ là máy quẹt thẻ tại quầy.
- Giao hàng khi nhận `checkout.session.completed` **và** `checkout.session.async_payment_succeeded`, chỉ khi `payment_status` khác `unpaid`. Hình thức trả chậm báo `completed` lúc tiền chưa về.
- Gói thuê bao: xử lý thêm `invoice.paid`, `invoice.payment_failed`, `customer.subscription.*`, `charge.refunded`, `charge.dispute.created`, `radar.early_fraud_warning.created`.
- Mỗi gói (Cơ bản, Chuyên nghiệp) là một Product. Nhiều Price trên một Product chỉ cho tháng và năm, hoặc loại tiền.
- Bật `automatic_tax` mà chưa đăng ký thuế ở nơi khách ở thì Stripe thu 0 đồng thuế và không báo lỗi.
- Khóa chỉ cấp đúng quyền cần (`rk_`), mỗi dịch vụ một khóa. Tạo `StripeClient`, không gán khóa toàn cục.
- Môi trường thử: sandbox riêng cho máy dev và CI.

## Gọi dịch vụ ngoài

- Đặt cả thời hạn kết nối lẫn thời hạn đọc. Tổng thời hạn các lần thử phải nhỏ hơn thời hạn của yêu cầu gốc.
- Chỉ **một tầng** được thử lại: giãn dần, có ngẫu nhiên, chỉ với lỗi tạm thời và thao tác có khóa chống trùng. Tôn trọng `Retry-After`.
- 4xx không thử lại, trừ 408, 409 theo tài liệu bên đó, và 429.
