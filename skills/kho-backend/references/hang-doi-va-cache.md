# Hàng đợi, outbox, bộ nhớ đệm

Quy trình nhiều bước, chờ nhiều ngày, có người duyệt thì không giải ở đây; đó là việc của máy chạy bền (Temporal và tương tự; skill kho-tu-dong-hoa).

## Việc nền trong PostgreSQL

Đã có PostgreSQL thì bắt đầu bằng hàng đợi trong chính nó (`pg-boss`, `graphile-worker`): việc và dữ liệu cùng một giao dịch, hết chuyện ghi xong mà quên đẩy việc.

Tự viết thì khuôn là: **nhận trong giao dịch ngắn, làm ở ngoài, đánh dấu sau**.

```sql
WITH nhan AS MATERIALIZED (
  SELECT id FROM viec
  WHERE trang_thai = 'cho' AND chay_sau <= now()
  ORDER BY chay_sau LIMIT 10
  FOR UPDATE SKIP LOCKED)
UPDATE viec v SET trang_thai = 'dang_lam', nhan_luc = now(), lan_thu = v.lan_thu + 1
FROM nhan WHERE v.id = nhan.id
RETURNING v.*;
```

- Đừng viết `WHERE id IN (SELECT … LIMIT 10 FOR UPDATE SKIP LOCKED)`: khi bảng nhỏ hoặc thống kê cũ, truy vấn con bị chạy lại cho từng dòng và `LIMIT` mất tác dụng (đã thử trên bản 16: `LIMIT 1` nhận cả 40 việc). Kiểm số dòng trả về không vượt cỡ lô.
- Câu này tự chốt. Đừng giữ giao dịch mở trong lúc làm việc: vừa giữ khóa vừa chặn dọn rác.
- Tiến trình chết để lại việc kẹt ở `dang_lam`. Cần một việc quét trả về `cho` khi quá hạn thuê; hạn thuê phải **dài hơn** cỡ lô nhân thời hạn mỗi việc, nếu không việc đang chạy sẽ bị người khác nhận.
- Hết số lần thử thì sang `hong`, có cảnh báo và nút chạy lại. Một việc hỏng không được chặn cả lô.
- Đánh dấu xong thất bại nghĩa là việc sẽ chạy lại. Việc nào cũng phải chịu được chạy hai lần.
- Dữ liệu việc chỉ chứa mã số; người làm đọc lại bản mới nhất. Kiểm quyền và trạng thái lại lúc chạy, vì đơn có thể đã hủy.
- Theo dõi **tuổi việc chờ cũ nhất** và số việc `hong`. Độ dài hàng đợi một mình không nói lên điều gì.

Hàng đợi ngoài (Redis, SQS, RabbitMQ): xác nhận **sau** khi làm xong. Với Celery là `task_acks_late=True`, `task_reject_on_worker_lost=True`, `worker_prefetch_multiplier=1`. Kho Redis: thời hạn thấy lại (`visibility_timeout`) phải dài hơn việc dài nhất, nếu không việc dài bị phát lại khi đang chạy.

Kiểm trùng bằng cờ "đã làm chưa" ở kho khác rồi mới làm thì không chặn được trùng. Lớp chặn nằm ở đích: khóa duy nhất, hoặc khóa chống trùng của bên nhận.

## Outbox: ghi dữ liệu và phát sự kiện

`COMMIT` rồi mới gửi thì chết ở giữa là mất sự kiện. Gửi rồi mới `COMMIT` thì có thể báo điều chưa xảy ra. Cách làm: chèn dòng sự kiện vào bảng `outbox` **cùng giao dịch** với dữ liệu, một tiến trình khác nhận, gửi, đánh dấu.

- Mã sự kiện cố định theo nội dung, ví dụ UUIDv5 của mã đối tượng cộng số phiên bản, để lần gửi lại vẫn cùng mã. Bên nhận khử trùng theo mã này.
- Không giữ khóa dòng khi gọi mạng: nhận (`CLAIMED`), chốt, gửi, rồi mới `PUBLISHED`.
- Nhiều tiến trình cùng dùng `SKIP LOCKED` thì hai sự kiện của một đơn có thể ra sai thứ tự. Cần thứ tự thì một tiến trình phát, hoặc mỗi đối tượng chỉ nhận dòng cũ nhất chưa gửi. Không cần thì ghi rõ cho bên nhận.
- Thư viện gửi thường chạy ngầm: phải **đợi** kho tin xác nhận rồi mới đánh dấu.
- Bảng này là hàng đợi, không phải sổ: xóa dòng đã gửi sau vài ngày. Báo động khi có dòng `FAILED` hoặc dòng chờ quá lâu.

Chưa thêm được bảng mới: đánh dấu cột `cho_phat` trên bản ghi chính trong giao dịch, gửi ngay sau khi chốt, và một việc quét gửi lại dòng còn sót.

## Bộ nhớ đệm

Sửa truy vấn trước. Đệm một câu vốn đã nhanh chỉ thêm một chặng mạng và một lỗi dữ liệu cũ.

| Quyết định | Mặc định |
|---|---|
| Khóa | Có mọi thứ làm đổi kết quả: khách, ngôn ngữ, quyền, cờ tính năng, phiên bản khuôn dữ liệu |
| Làm mới | Thời hạn, ghi rõ được phép cũ bao lâu. Cần mới ngay thì **xóa khóa sau khi `COMMIT`** |
| Thời hạn | Cộng ngẫu nhiên 10–20% (đề xuất) để các khóa không hết hạn cùng lúc |
| Không có dữ liệu | Đệm luôn kết quả "không có" với thời hạn ngắn hơn. **Không** đệm lỗi của nguồn |
| Khóa nóng hết hạn | Một yêu cầu dựng lại, số khác dùng bản cũ thêm một lúc |

- Xóa khóa trước khi `COMMIT` thì người đọc xen vào sẽ nạp lại giá trị cũ và giữ nó tới hết hạn. Ngay cả xóa sau vẫn còn khe hẹp, nên luôn cần thời hạn.
- Gộp yêu cầu bằng `Map` trong bộ nhớ chỉ có tác dụng trong một tiến trình. Nhiều máy: `SET khoa ma_rieng NX PX 5000`, và khi mở khóa phải kiểm đúng `ma_rieng` trong một script, nếu không sẽ mở nhầm khóa của người khác.
- Khóa Redis hết hạn khi việc còn chạy. Chỉ dùng nó để đỡ tốn công; đúng sai của tiền và tồn kho để CSDL giữ.
- Đừng đệm: số dư, quyền, tồn kho lúc thanh toán. Nội dung theo người xem thì `Cache-Control: private`.
- Redis làm bộ đệm đặt `maxmemory` và `allkeys-lru`; Redis làm hàng đợi phải `noeviction`. Đừng dùng chung một máy cho cả hai.
