# Kiểm tải

Mặc định k6. Chỉ bắn vào hệ thống của mình, đã báo người vận hành, ở môi trường thử. Bắn vào production, vào CDN hay API của bên thứ ba: dừng, hỏi người.

## Mục lục

- [Trước khi bắn](#trước-khi-bắn)
- [Đổi mục tiêu ra số](#đổi-mục-tiêu-ra-số)
- [Thứ tự các bài](#thứ-tự-các-bài)
- [Ngưỡng không xanh giả](#ngưỡng-không-xanh-giả)
- [Đọc kết quả](#đọc-kết-quả)

## Trước khi bắn

- Mục tiêu có số: luồng nào, bao nhiêu lượt mỗi giây, p95 bao nhiêu, tỷ lệ lỗi bao nhiêu. "Chịu được nhiều người" chưa phải mục tiêu.
- Kịch bản đúng luồng: chạy một lượt với một người ảo, kiểm nội dung trả về, không chỉ mã 200. Trang lỗi cũng hay trả 200.
- Dữ liệu cỡ thật. Bảng 1.000 dòng không lộ thiếu chỉ mục.
- Mỗi người ảo dùng tài khoản và sản phẩm khác nhau; dùng chung thì đo bộ nhớ đệm hoặc khóa dòng, không đo hệ thống.
- Chặn đường ra ngoài: thư, SMS, thanh toán, theo dõi phải tới máy chủ giả.
- Bị tường lửa hoặc lớp chặn bot chặn: nhờ người vận hành cho phép địa chỉ máy bắn. Không giả làm trình duyệt để lách.

## Đổi mục tiêu ra số

Số yêu cầu đang xử lý cùng lúc = lượt mỗi giây × thời gian mỗi lượt (giây).

- 1.000 người đang mở trang, mỗi người bấm một lần mỗi 20 giây = 50 lượt/giây, **không phải** 1.000 lượt/giây.
- 50 lượt/giây, mỗi lượt 0,4 giây = khoảng 20 người ảo bận liên tục nếu không có thời gian nghĩ.

| Câu hỏi | Bộ chạy k6 |
|---|---|
| Chịu được N lượt/giây không, gãy ở đâu | `constant-arrival-rate`, `ramping-arrival-rate` |
| N người dùng đồng thời với thời gian nghĩ | `ramping-vus` có `sleep` |

Với `ramping-vus`, máy chủ chậm lại thì người ảo cũng chậm theo, tải **tự giảm** và số liệu đẹp giả. Hỏi "chịu bao nhiêu lượt/giây" thì dùng loại theo lượt tới. Đặt `maxVUs` lớn hơn lượt/giây × thời gian lúc chậm nhất, và không để `sleep` trong bài tìm điểm gãy.

## Thứ tự các bài

1. **Khói:** 1–3 người ảo, 1 phút. Đỏ thì sửa kịch bản. Bài này không phải phép đo.
2. **Tải thường ngày:** tăng 2 phút, giữ 10 phút, giảm 2 phút.
3. **Tải cao:** gấp 2–3 lần thường ngày. Ghi ngưỡng nào vỡ trước, ở mức nào.
4. **Điểm gãy:** tăng lượt/giây tới khi vỡ, có `abortOnFail` kèm `delayAbortEval`.
5. **Nhọn:** tăng vọt trong 30 giây. Quan trọng nhất là **sau khi hạ tải có hồi phục không**.
6. **Dài:** trên 60 phút, trước khi thêm bộ đệm hoặc đổi kết nối cơ sở dữ liệu.

Thời lượng theo mẫu của grafana/skills. Dừng khi môi trường thử ảnh hưởng người khác; biết nút dừng trước khi bắt đầu.

## Ngưỡng không xanh giả

```js
export const options = {
  scenarios: {
    dat_hang: {
      executor: 'constant-arrival-rate',
      rate: 50, timeUnit: '1s', duration: '10m',
      preAllocatedVUs: 50, maxVUs: 300,
    },
  },
  thresholds: {
    http_req_failed: ['rate<0.01'],
    'http_req_duration{name:DatHang}': ['p(95)<800'],
    checks: ['rate>0.99'],
    dropped_iterations: ['count==0'],
  },
};
```

- `check` hỏng một mình **không** làm lần chạy trượt. Phải có ngưỡng trên `checks`.
- Ngưỡng trên số đo không có mẫu nào thì đạt. Gõ sai nhãn `name:` là ngưỡng vô nghĩa. Sau lần chạy khói, xem từng số đo có mẫu lớn hơn 0.
- Ngưỡng chung `http_req_duration` bị tệp tĩnh và API nhỏ kéo đẹp. Gắn `tags: { name }` cho từng hành động và đặt ngưỡng riêng.
- `check()` của k6 không chờ Promise, mà Promise luôn đúng. Trong bài có trình duyệt, dùng bản biết chờ của `k6-utils` hoặc `await` trước.
- Phản hồi 401, 404 có chủ ý làm vỡ `http_req_failed`. Khai trạng thái mong đợi cho đúng yêu cầu đó, không nới ngưỡng chung.
- `dropped_iterations` khác 0: k6 hết người ảo rảnh. Rơi ngay đầu bài mà phản hồi vẫn nhanh: thiếu `preAllocatedVUs`, `maxVUs` hoặc máy bắn yếu, tăng rồi chạy lại. Phản hồi chậm dần rồi mới rơi: **hệ thống không chịu nổi mức này**, đó là kết quả, ghi mức tải và phút bắt đầu. Cả hai đều không được nói "đã chịu được N lượt/giây".

## Đọc kết quả

- **Máy bắn nghẽn trước?** CPU máy bắn trên 80% (mốc của tài liệu k6): hỏng bài, đổi máy hoặc chia máy. Lượt đạt được thấp hơn lượt đặt ra: phân biệt như dòng `dropped_iterations` ở trên.
- Đọc p95, p99 và lỗi theo từng khoảng thời gian, không chỉ dòng tổng cuối. Đừng lấy trung bình của các p95.
- k6 chỉ thấy từ phía người gọi. "Cơ sở dữ liệu chậm" cần số đo phía máy chủ cùng khung giờ.
- Bộ nhớ của k6 tăng dần ở bài dài là do nó giữ mẫu. Kết luận rò rỉ phải nhìn bộ nhớ máy chủ.
- Một phát hiện gồm: hành động nào, số nào, từ phút nào, ở mức tải nào, bằng chứng ở đâu.
- So hai lần chỉ khi cùng máy, cùng dữ liệu, cùng kịch bản; chạy mỗi bản ít nhất ba lần (đề xuất).

Giao lại ba con số: chịu tới đâu còn đạt mục tiêu, gãy ở đâu và cái gì gãy trước, mất bao lâu để hồi phục. Kèm cấu hình máy, vì con số không mang sang máy khác được.
