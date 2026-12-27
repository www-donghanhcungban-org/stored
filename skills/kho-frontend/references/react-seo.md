# React, Next.js, SEO kỹ thuật

## Thứ tự đáng làm

Yêu cầu nối đuôi → JavaScript tải về → việc ở máy chủ → vẽ lại. Rải `useMemo` trước khi xem mạng là làm ngược.

## Lấy dữ liệu

- Hai `await` không phụ thuộc nhau: khởi động cả hai rồi mới chờ (`Promise.all`). Kiểm điều kiện rẻ **trước** khi `await` thứ đắt.
- Component máy chủ cha `await` xong mới vẽ con là một chuỗi nối đuôi ẩn: tách thành hai component anh em, mỗi cái tự lấy.
- `Suspense` cho phần chậm và phụ. Nội dung cần cho máy tìm kiếm và LCP thì nằm ngoài, tránh khung chờ nhảy.
- `React.cache` so tham số theo tham chiếu: truyền object viết tại chỗ thì luôn trượt cache. Truyền giá trị nguyên thủy.

## Ranh giới máy chủ và trình duyệt

- Mỗi Server Action tự kiểm: đăng nhập → quyền **trên đúng bản ghi đó** → lược đồ dữ liệu. Coi như API công khai.
- Không giữ dữ liệu của yêu cầu ở biến mức module. Truyền tham số hoặc dùng `React.cache`.
- Chỉ gửi xuống component phía trình duyệt các trường nó dùng. Truyền cả bản ghi `user` là gửi luôn cột nhạy cảm trong HTML.
- Props được khử trùng lặp theo tham chiếu: gửi `ds` và `ds.toSorted()` cùng lúc là gửi hai lần. Sắp ở phía trình duyệt.
- Biến có tiền tố `NEXT_PUBLIC_` nằm trong tệp JavaScript ai cũng đọc được.

## Vẽ lại

| Triệu chứng | Nguyên nhân | Sửa |
|---|---|---|
| Ô nhập mất focus mỗi phím | component khai báo trong component | đưa ra ngoài |
| `memo` không có tác dụng | giá trị mặc định `= () => {}` hoặc `= []` tạo mới mỗi lần | hằng ở mức module |
| Lọc danh sách giật khi gõ | vẽ lại danh sách theo từng phím | `useDeferredValue` **kèm** `useMemo` hoặc `memo` cho danh sách; thiếu vế sau thì vô ích |
| Dữ liệu tính được lại nằm trong state | `useEffect` đồng bộ hai state | tính ngay khi vẽ |
| Hiện chữ "0" | `{n && <X/>}` | `{n > 0 ? <X/> : null}` |
| Danh sách nhầm dòng sau khi xóa | `key` là chỉ số | khóa ổn định của dữ liệu |

Dự án đã bật React Compiler thì bỏ bước thêm `memo`, `useCallback` bằng tay; kiểm cấu hình trước khi khuyên.

## Hydration lệch

Do giá trị khác nhau giữa máy chủ và trình duyệt: `Date.now()`, `toLocaleString()` không nêu ngôn ngữ và múi giờ, `localStorage`, `Math.random()`.

- Ngày, tiền: truyền rõ `"vi-VN"` và `timeZone: "Asia/Ho_Chi_Minh"`.
- Giao diện sáng/tối không nháy: script ngắn đặt trong `<head>` ghi thuộc tính trước khi vẽ, đừng chờ `useEffect`.
- `suppressHydrationWarning` chỉ cho đúng phần tử biết trước là khác, không đặt ở gốc.

## Cỡ JavaScript

- Tệp gom export của thư viện biểu tượng, tiện ích có thể kéo cả nghìn module. Next.js: `optimizePackageImports`. Trước khi sửa thành đường dẫn sâu, kiểm gói có khai kiểu cho đường dẫn đó không.
- Trình soạn thảo, biểu đồ, bản đồ: nạp động khi mở tới. Nạp trước khi di chuột vào nút.
- Đo lường, chat: sau khi trang tương tác được.

## SEO kỹ thuật

Kiểm theo thứ tự, dừng ở chỗ hỏng đầu tiên:

1. `curl -sI <url>`: 200, không chuyển hướng vòng, không có `X-Robots-Tag: noindex`.
2. `robots.txt` không chặn trang **và** không chặn CSS, JavaScript.
3. HTML trả về (chưa chạy JavaScript) có `title`, `h1`, chữ chính, liên kết `<a href>` thật.
4. `canonical` trỏ về đúng chính nó, tuyệt đối, cùng giao thức và dấu `/` cuối.
5. Có trong sitemap; sitemap chỉ chứa URL 200, canonical, cho lập chỉ mục.
6. Kiểm bằng URL Inspection của Search Console nếu có quyền.

| Dễ sai | Đúng |
|---|---|
| Trang 2, 3 của danh sách đặt canonical về trang 1 | Mỗi trang tự canonical; `rel="prev/next"` Google đã bỏ từ 2019 |
| `noindex` trong HTML rồi JavaScript gỡ ra | Google có thể dừng ở `noindex`; trả đúng ngay từ máy chủ |
| Trang không tồn tại trả 200 với chữ "Không tìm thấy" | Trả 404 hoặc 410 |
| Chuyển hướng tạm mãi mãi | 301 hoặc 308 khi đổi hẳn |
| Bộ lọc sinh vô số URL được lập chỉ mục | Chọn vài bộ lọc có người tìm, còn lại canonical về danh sách hoặc `noindex` |
| Dữ liệu có cấu trúc nói điều trang không hiện | Chỉ khai thứ nhìn thấy được; đánh giá phải có thật |

- Một nguồn đã đọc đưa ví dụ canonical trang phân trang về trang đầu; hai nguồn khác dẫn tài liệu Google nói ngược lại. Skill này theo Google.
- Nhiều `h1` không bị phạt. Độ dài tiêu đề 50–60 ký tự chỉ là ước lượng, Google cắt theo bề rộng.
- `llms.txt` không phải yếu tố xếp hạng.
- Không hứa thứ hạng. Sau khi sửa, việc lập chỉ mục còn chờ máy tìm kiếm: ghi là "chờ xác nhận".
- Trang nhiều ngôn ngữ và `hreflang`: thuộc skill `kho-mau-ngon-ngu` nếu có cài.
