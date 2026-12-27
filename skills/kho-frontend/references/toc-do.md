# Tốc độ trang

## Đọc số cho đúng

| Nguồn | Trả lời câu | Không trả lời |
|---|---|---|
| CrUX, `web-vitals` gửi từ người dùng | Người dùng thật có chậm không (p75) | Vì sao |
| Trace trong DevTools | Vì sao, ở máy này | Bao nhiêu người gặp |
| Lighthouse | Hồi quy giữa hai bản dựng | INP thật (chỉ có TBT thay thế) |

- Mốc tốt ở p75: LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1.
- CrUX là cửa sổ trượt **28 ngày**: vừa phát hành thì chưa thấy gì. Không nói "người dùng đã nhanh hơn" trong tuần đầu; tự gửi `web-vitals` nếu cần biết sớm.
- Trang không có trong CrUX nghĩa là **không có dữ liệu**, không phải đạt.
- Lab: ít nhất 3 lần cùng điều kiện, báo trung vị và khoảng (web-quality-skills). So trung vị lab với p75 thực địa là so hai thứ khác nhau.
- Dùng số đo, không dùng điểm tổng: trọng số đổi theo phiên bản Lighthouse.

So hai bản dựng: mỗi bản chạy từ 3 lần rồi

```bash
npx lighthouse https://trang.vn --only-categories=performance --output=json --output-path=truoc/1.json
python3 scripts/so_lab.py --truoc truoc/*.json --sau sau/*.json
```

Mã thoát: 1 là có chỉ số chậm đi rõ; 2 là **chưa kết luận được** (tệp hỏng, thiếu số, dưới 3 lần mỗi bên), không phải đạt.

## LCP: nội dung chính hiện chậm

Tìm **phần tử** LCP trước, ở điện thoại và máy tính riêng (thường khác nhau). Rồi chia:

| Phần lớn nhất | Sửa |
|---|---|
| Chờ máy chủ (TTFB) | cache HTML, bớt chuyển hướng, dữ liệu gần người dùng |
| Chờ mới bắt đầu tải ảnh | ảnh nằm trong HTML, không ở nền CSS hay sau JavaScript; bỏ `lazy`; `fetchpriority="high"` |
| Tải ảnh | đúng cỡ, AVIF/WebP, `srcset` **kèm `sizes`** |
| Có rồi mà chưa vẽ | CSS và script chặn, hiệu ứng `opacity: 0`, chờ hydration, phông |

- `srcset` theo độ rộng mà thiếu `sizes`: trình duyệt coi ảnh rộng bằng màn, tải bản to nhất.
- `fetchpriority="high"` cho tối đa 1–2 ảnh. Ảnh ẩn trong băng chuyền: `fetchpriority="low"`.
- `preload` chỉ khi tài nguyên bị phát hiện muộn. Preload ảnh mặc định **ưu tiên thấp**, thêm `fetchpriority="high"`; ảnh có `srcset` thì dùng `imagesrcset`, `imagesizes`, nếu không sẽ tải hai lần.
- Preload phông cần `crossorigin` **kể cả cùng tên miền**; thiếu là tải hai lần. Với tiếng Việt, preload đúng tệp chứa bộ `vietnamese`, không phải tệp `latin`.
- Next.js 16: `priority` của `next/image` đã ngừng khuyên dùng, thay bằng `loading="eager"` kèm `fetchPriority="high"` cho ảnh LCP, hoặc `preload` khi muốn giữ đúng cách nạp trước cũ ([tài liệu Next.js](https://nextjs.org/docs/app/api-reference/components/image)). Chỉ đặt `fetchPriority` thì ảnh **vẫn** tải lười. Ngoại lệ: cặp ảnh sáng và tối ẩn hiện bằng CSS thì giữ tải lười, chỉ thêm `fetchPriority="high"`; `eager` hoặc `preload` sẽ tải cả hai. `fill` phải kèm `sizes`.

## INP: bấm bị đơ

Ghi từ người dùng thật, vì lab không bấm thay được:

```js
import { onINP } from "web-vitals/attribution";
onINP(({ value, attribution: a }) => gui({
  value, tren: a.interactionTarget,
  cho: a.inputDelay, xuLy: a.processingDuration, ve: a.presentationDelay,
}));
```

| Phần lớn nhất | Nguyên nhân | Sửa |
|---|---|---|
| Chờ nhận | việc dài lúc tải, script bên thứ ba | hoãn, tách, bỏ bớt |
| Xử lý | hàm xử lý nặng | hiện phản hồi trước, việc nặng sau khi nhường luồng |
| Chờ vẽ | DOM to, đọc xen ghi bố cục, bộ chọn CSS nặng | gom đọc trước ghi sau, giảm DOM, `content-visibility` |

- Việc < 50 ms để yên; 50–250 ms cắt nhỏ bằng `await scheduler.yield()` (không có thì `setTimeout(0)`); > 250 ms đưa sang worker (modern-web-guidance).
- Trong trace: thời gian *tính kiểu* cao là do bộ chọn và số phần tử; thời gian *bố cục* cao lặp lại là do đọc `offsetHeight` xen giữa các lần ghi.
- `debounce` làm giảm số lần chạy, không làm một lần chạy nhanh hơn. Đo lại lần chạy dài nhất.

## CLS: trang nhảy

Phần tử được DevTools tô là **nạn nhân**. Tìm thứ chèn vào phía trên nó.

- Ảnh, video, khung nhúng: `width` và `height`, hoặc `aspect-ratio`.
- Quảng cáo, thông báo cookie, dải khuyến mãi: chừa chỗ sẵn hoặc phủ lên, không đẩy.
- Phông: phông dự phòng khớp số đo bằng `size-adjust`, `ascent-override`, hoặc để khung làm sẵn (`next/font`). Số đo phải tính cho đúng cặp phông.
- Hiệu ứng: `transform`, không đổi `top`, `height`, `margin`.
- Nhảy trong 500 ms sau khi người dùng bấm không tính vào CLS, nhưng vẫn khó chịu.

## Chuyển trang

- `Cache-Control: no-store` trên HTML làm mất bfcache ở nhiều trường hợp, nút Quay lại phải tải lại. Trang không nhạy cảm: `no-cache`. Kiểm ở DevTools → Application → Back/forward cache.
- Speculation Rules: bắt đầu bằng `"eagerness": "moderate"`, loại trừ đăng xuất, thêm giỏ hàng và mọi GET có tác dụng phụ. Đo lường phải chờ `document.prerendering` kết thúc, nếu không sẽ đếm cả trang chưa ai xem.

## Quy tắc sửa

1. Một thay đổi mỗi lần, đo lại cùng cách.
2. Khoảng trước và sau chồng nhau thì nói "chưa thấy khác biệt", rồi bỏ thay đổi nếu nó làm mã phức tạp hơn.
3. Kiểm chỉ số còn lại: preload thêm ảnh có thể cứu LCP mà làm chậm phông.
4. Chặn tái phát: ngân sách cỡ JavaScript và ảnh trong CI.
