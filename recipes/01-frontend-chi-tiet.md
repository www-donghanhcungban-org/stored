# 01 · Frontend theo từng loại việc

Hạng mục `frontend` tách thành 18 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Phần thiết kế, bố cục và câu giao việc nằm ở [trang nhóm 01](01-giao-dien-web-app.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất, hãy đo lại trên trang của bạn. Công cụ là thứ nên thử trước; kho chưa cài chạy chúng.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Nền | [1 Chọn khung](#1-chọn-khung-và-cách-dựng-trang) · [2 TypeScript, công cụ dựng](#2-typescript-và-công-cụ-dựng) · [3 CSS và token](#3-css-và-token) |
| Dữ liệu trên màn | [4 Trạng thái](#4-trạng-thái) · [5 Lấy dữ liệu](#5-lấy-và-cập-nhật-dữ-liệu) · [6 Form](#6-form) · [7 Bảng, danh sách lớn](#7-bảng-và-danh-sách-lớn) |
| Dùng được cho mọi người | [8 Component dễ tiếp cận](#8-component-dễ-tiếp-cận) · [9 Đa ngôn ngữ](#9-đa-ngôn-ngữ-và-tiếng-việt) |
| Nhanh | [10 Hiện nhanh (LCP)](#10-nội-dung-chính-hiện-nhanh-lcp) · [11 Bấm nhạy (INP)](#11-bấm-là-phản-hồi-inp) · [12 Không nhảy (CLS)](#12-trang-không-nhảy-cls) · [13 Cache, phát hành](#13-cache-và-phát-hành-tệp-tĩnh) |
| An toàn và tìm thấy | [14 Dựng ở máy chủ](#14-dựng-ở-máy-chủ-và-bảo-mật) · [15 SEO kỹ thuật](#15-seo-kỹ-thuật-của-trang) |
| Dạng đặc biệt | [16 Ngoại tuyến](#16-chạy-ngoại-tuyến-và-đồng-bộ) · [17 App desktop](#17-app-desktop-bằng-web) |
| Kiểm | [18 Kiểm thử giao diện](#18-kiểm-thử-giao-diện) |

**Thứ tự cho dự án mới:** 1 → 2 → 3 → 5 → 6 → 8 → 18, rồi đo thật và làm 10, 11, 12 theo chỗ yếu nhất.

## Nền

### 1. Chọn khung và cách dựng trang

1. **Chuẩn bị:** trang chủ yếu để đọc hay để thao tác; có cần Google thấy không; nhóm biết gì; máy yếu nhất phải chạy.
2. **Bắt đầu từ:** nội dung là chính: [withastro/astro](../13-dev-stack-devops/README.md#ch-astro). App có đăng nhập và SEO: [vercel/next.js](../13-dev-stack-devops/README.md#ch-next-js), [nuxt/nuxt](../13-dev-stack-devops/README.md#ch-nuxt) hoặc [sveltejs/svelte](../13-dev-stack-devops/README.md#ch-svelte). Công cụ nội bộ sau đăng nhập: [vitejs/vite](../13-dev-stack-devops/README.md#ch-vite) với [react/react](../13-dev-stack-devops/README.md#anhkysuai-2026-11-23-identity-react) hoặc [vuejs/core](../13-dev-stack-devops/README.md#ch-vue). Máy chủ đã dựng sẵn HTML: [bigskysoftware/htmx](../06-ui-ux-design/README.md#anhkysuai-bigskysoftware-htmx).
3. **Làm:** dựng thử **một** màn khó nhất từ đầu tới cuối → đo JavaScript tải về và thời gian hiện → chọn → ghi lý do. Trang nào dựng sẵn được thì dựng sẵn.
4. **Đạt khi:** màn thử chạy ở máy yếu nhất, triển khai được nơi bạn sẽ chạy thật, và người thứ hai trong nhóm sửa được.
5. **Bàn giao:** quyết định một trang, phương án đã bỏ, điều kiện sẽ đổi.
6. **Theo dõi:** hạn hỗ trợ phiên bản, công nâng cấp mỗi năm.

**Hay hỏng:** app nặng JavaScript cho trang 5 mục; chọn theo độ nổi; phụ thuộc tính năng chỉ chạy ở một nhà cung cấp.

### 2. TypeScript và công cụ dựng

1. **Chuẩn bị:** trình duyệt phải hỗ trợ. Dùng mốc [Baseline](https://web.dev/baseline): "widely available" nghĩa là đã có ở mọi trình duyệt chính từ 30 tháng.
2. **Bắt đầu từ:** bật chế độ chặt của [microsoft/TypeScript](../37-programming-languages-runtimes/README.md#chuyen-typescript) từ ngày đầu; lint bằng [biomejs/biome](../13-dev-stack-devops/README.md#ch-biome) hoặc [eslint/eslint](../30-software-testing-quality/README.md#anhkysuai-eslint-eslint).
3. **Làm:** kiểu ở biên lấy từ hợp đồng API, kiểm lúc chạy bằng [colinhacks/zod](../30-software-testing-quality/README.md#anhkysuai-colinhacks-zod) → không dùng `any` ở biên → tách mã theo tuyến → bỏ mã chết bằng [webpro-nl/knip](../13-dev-stack-devops/README.md#ch-knip) → nhiều gói trong một repo mới cần [vercel/turborepo](../13-dev-stack-devops/README.md#chuyen-turborepo) hoặc [nrwl/nx](../13-dev-stack-devops/README.md#anhkysuai-nrwl-nx).
4. **Đạt khi:** kiểm kiểu và lint 0 lỗi ở CI; API trả sai dạng thì báo lỗi ở biên, không vỡ giữa màn.
5. **Bàn giao:** lệnh chạy, dựng, kiểm trong README; danh sách trình duyệt.
6. **Theo dõi:** cỡ gói theo từng PR, thời gian dựng.

**Hay hỏng:** ép kiểu `as` để im lỗi; một tệp gom mọi export kéo cả thư viện; polyfill cho trình duyệt không ai dùng.

### 3. CSS và token

1. **Chuẩn bị:** `DESIGN.md` hoặc bảng màu, chữ, khoảng cách; có chế độ tối không.
2. **Bắt đầu từ:** biến CSS đặt theo **vai trò** (`--surface`, `--text-muted`), không theo màu. Viết bằng [tailwindlabs/tailwindcss](../13-dev-stack-devops/README.md#ch-tailwind-css) hoặc [chakra-ui/panda](../06-ui-ux-design/README.md#ch-panda-css); component nền từ [shadcn-ui/ui](../06-ui-ux-design/README.md#ch-shadcn-ui).
3. **Làm:** token → bố cục bằng grid và flex → truy vấn theo khung chứa cho component dùng nhiều chỗ → trạng thái di chuột, focus, tắt, lỗi → tối và sáng → giảm chuyển động.
4. **Đạt khi:** không mã màu lẻ ngoài tệp token; không cuộn ngang ở 320 px; chữ phóng 200% vẫn dùng được; tương phản đạt ở cả hai chế độ.
5. **Bàn giao:** tệp token, trang mẫu mọi trạng thái.
6. **Theo dõi:** giá trị lẻ mới xuất hiện trong PR, cỡ CSS.

**Hay hỏng:** đè bằng `!important`; `z-index: 9999`; đảo màu tự động thành chế độ tối; bỏ viền focus vì "xấu".

## Dữ liệu trên màn

### 4. Trạng thái

1. **Chuẩn bị:** liệt kê mọi thứ thay đổi trên màn và hỏi "ai là nguồn thật": máy chủ, địa chỉ trang, hay chỉ màn này.
2. **Bắt đầu từ:** trạng thái cục bộ trong component. Bộ lọc, trang, tab nên nằm trên URL.
3. **Làm:** [gộp thứ đi cùng nhau, bỏ thứ mâu thuẫn, thừa, lặp, lồng sâu](https://react.dev/learn/choosing-the-state-structure) → tính được thì tính lúc vẽ, [không dùng effect để biến đổi dữ liệu hay xử lý thao tác người dùng](https://react.dev/learn/you-might-not-need-an-effect) → thật sự chia sẻ nhiều nơi mới dùng [pmndrs/zustand](../06-ui-ux-design/README.md#anhkysuai-pmndrs-zustand) hoặc [pmndrs/jotai](../13-dev-stack-devops/README.md#anhkysuai-pmndrs-jotai).
4. **Đạt khi:** không dựng được trạng thái vô lý như vừa "đang tải" vừa "lỗi"; tải lại trang và nút Quay lại giữ đúng bộ lọc.
5. **Bàn giao:** sơ đồ trạng thái cho màn phức tạp.
6. **Theo dõi:** lỗi "số cũ", số lần vẽ lại ở màn nặng.

**Hay hỏng:** chép dữ liệu máy chủ vào kho toàn cục rồi tự đồng bộ; bốn biến boolean thay cho một trạng thái; chuỗi effect gọi nhau.

### 5. Lấy và cập nhật dữ liệu

1. **Chuẩn bị:** mỗi dữ liệu được cũ bao lâu; thao tác nào cần thấy ngay.
2. **Bắt đầu từ:** [TanStack/query](../13-dev-stack-devops/README.md#ch-tanstack-query) hoặc [vercel/swr](../06-ui-ux-design/README.md#anhkysuai-vercel-swr), hoặc cơ chế có sẵn của khung.
3. **Làm:** đủ bốn trạng thái: tải, rỗng, lỗi có nút thử lại, có dữ liệu → tải song song, tránh nối đuôi → hủy hoặc bỏ qua phản hồi cũ khi đổi truy vấn → cập nhật trước ở việc dễ hoàn tác, hỏng thì trả lại và báo → chống bấm hai lần.
4. **Đạt khi:** gõ tìm kiếm nhanh không hiện kết quả của chữ cũ; mạng chậm và mất mạng vẫn có đường đi tiếp.
5. **Bàn giao:** thời gian giữ của từng loại dữ liệu, việc nào làm mới cái gì.
6. **Theo dõi:** tỷ lệ lỗi API nhìn từ trình duyệt, số yêu cầu mỗi màn.

**Hay hỏng:** vòng xoay vô tận khi lỗi; rỗng và lỗi trông giống nhau; cập nhật trước cho thanh toán.

### 6. Form

1. **Chuẩn bị:** bỏ mọi trường không dùng tới; quy tắc của từng trường; lỗi máy chủ có thể trả.
2. **Bắt đầu từ:** thẻ `form` và `input` thật với `type`, `autocomplete` đúng; form dài hoặc động mới cần [react-hook-form/react-hook-form](../06-ui-ux-design/README.md#ch-react-hook-form).
3. **Làm:** [mỗi ô có nhãn nối đúng](https://www.w3.org/WAI/tutorials/forms/labels/), không dùng chữ mờ thay nhãn → báo lỗi khi rời ô hoặc khi gửi, không báo lúc đang gõ → [danh sách lỗi ở đầu, liên kết tới từng ô, đưa focus về ô lỗi đầu tiên](https://www.w3.org/WAI/tutorials/forms/notifications/) → giữ nguyên thứ đã nhập → máy chủ kiểm lại tất cả.
4. **Đạt khi:** làm xong chỉ bằng bàn phím; bộ gõ tiếng Việt và tự điền chạy đúng; gửi hai lần chỉ tạo một bản ghi.
5. **Bàn giao:** bảng trường, quy tắc, câu báo lỗi.
6. **Theo dõi:** tỷ lệ hoàn thành, ô gây lỗi nhiều nhất.

**Hay hỏng:** chặn dán mật khẩu; nút gửi mờ mà không nói vì sao; số điện thoại chỉ nhận một cách viết; mất dữ liệu khi hết phiên.

### 7. Bảng và danh sách lớn

1. **Chuẩn bị:** số dòng thật và tối đa, người dùng tìm gì trong bảng.
2. **Bắt đầu từ:** phân trang, lọc, sắp xếp ở **máy chủ**. Thường đủ, không cần gì thêm.
3. **Làm:** bảng thật bằng `table`, tiêu đề có `scope` → số căn phải → [TanStack/table](../06-ui-ux-design/README.md#anhkysuai-tanstack-table) khi nhiều tính năng → chỉ vẽ dòng đang thấy khi buộc phải cuộn hàng nghìn dòng, ví dụ [bvaughn/react-virtualized](../06-ui-ux-design/README.md#ch-react-virtualized) → điện thoại: chọn cột quan trọng, không thu nhỏ cả bảng.
4. **Đạt khi:** cuộn mượt với dữ liệu tối đa trên máy yếu; sắp xếp áp dụng cho toàn bộ, không chỉ trang đang xem; đi hết bằng bàn phím.
5. **Bàn giao:** giới hạn dòng, cột mặc định, cách xuất tệp.
6. **Theo dõi:** thời gian truy vấn, bộ lọc hay dùng.

**Hay hỏng:** tải 10.000 dòng rồi lọc ở trình duyệt; vẽ ảo làm hỏng tìm trong trang và trình đọc màn hình; mất vị trí khi quay lại.

## Dùng được cho mọi người

### 8. Component dễ tiếp cận

1. **Chuẩn bị:** có phần tử HTML sẵn không: `button`, `select`, `dialog`, `details`. Có thì dùng.
2. **Bắt đầu từ:** thư viện đã lo bàn phím và focus: [radix-ui/primitives](../06-ui-ux-design/README.md#ch-radix-ui), [mui/base-ui](../06-ui-ux-design/README.md#ch-base-ui) hoặc [adobe/react-spectrum](../06-ui-ux-design/README.md#ch-react-spectrum-react-aria).
3. **Làm:** theo mẫu của W3C. Hộp thoại: [focus vào trong khi mở, Tab quay vòng, Escape đóng, focus trở về nút đã mở](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/), có tên → thông báo động có vùng báo → chỉ thêm ARIA khi HTML không đủ, vì [thà không có ARIA còn hơn ARIA sai](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/).
4. **Đạt khi:** [dequelabs/axe-core](../06-ui-ux-design/README.md#ch-axe-core) 0 lỗi, **và** đi hết luồng bằng bàn phím, **và** nghe thử bằng một trình đọc màn hình. Máy chỉ bắt được một phần lỗi.
5. **Bàn giao:** phím tắt, tên và vai trò từng component, phần chưa thử.
6. **Theo dõi:** kiểm tự động trong CI, phản hồi người dùng.

**Hay hỏng:** `div` bắt sự kiện bấm; nút chỉ có biểu tượng mà không có tên; bẫy focus trong menu; báo lỗi chỉ bằng màu đỏ.

### 9. Đa ngôn ngữ và tiếng Việt

1. **Chuẩn bị:** ngôn ngữ, ai dịch, chuỗi nào pháp lý; phông có đủ dấu tiếng Việt không.
2. **Bắt đầu từ:** tách chuỗi ngay từ đầu với [lingui/js-lingui](../06-ui-ux-design/README.md#i18n-lifecycle-2026-11-02); định dạng ngày, số, tiền bằng `Intl` của trình duyệt.
3. **Làm:** cả câu là một chuỗi có biến, không nối mảnh → câu dài thêm 30–40% không vỡ, nhãn và nút [dưới 10 ký tự](https://www.w3.org/International/articles/article-text-size) thử gấp ba → `lang` đúng → kiểm chữ có hai dấu ("Ế", "Ậ") không bị cắt ở dòng hẹp → so sánh chuỗi sau khi chuẩn hóa Unicode.
4. **Đạt khi:** chạy với chuỗi giả kéo dài không vỡ; 0 chuỗi cứng trong mã; tìm "Nguyen" và "Nguyễn" ra kết quả như đã định.
5. **Bàn giao:** bảng thuật ngữ, cách thêm ngôn ngữ, ngữ cảnh cho người dịch.
6. **Theo dõi:** chuỗi thiếu, ký tự rơi sang phông dự phòng.

**Hay hỏng:** phông tải về thiếu bộ `vietnamese`; chiều cao dòng bằng 1 làm mất dấu; đổi ngày ở máy người dùng làm lệch một ngày.

## Nhanh

Đo bằng số liệu **người dùng thật** trước, ví dụ [GoogleChrome/web-vitals](../30-software-testing-quality/README.md#ch-web-vitals); dùng máy đo trong phòng để tìm nguyên nhân. Đạt là đạt ở mức 75% số lượt xem.

### 10. Nội dung chính hiện nhanh (LCP)

1. **Chuẩn bị:** biết phần tử LCP là gì, trên điện thoại và máy tính.
2. **Bắt đầu từ:** chia thời gian thành [bốn phần](https://web.dev/articles/optimize-lcp): máy chủ trả lời (khoảng 40%), chờ tải tài nguyên (dưới 10%), tải tài nguyên (khoảng 40%), chờ vẽ (dưới 10%). Phần nào vượt thì sửa phần đó.
3. **Làm:** ảnh chính có ngay trong HTML, **không** tải lười, `fetchpriority="high"` cho một hai ảnh thôi → đúng cỡ, định dạng mới → bỏ CSS và JavaScript chặn vẽ → cache HTML ở gần người dùng.
4. **Đạt khi:** ≤ 2,5 giây ở mức 75% lượt xem.
5. **Bàn giao:** số trước và sau theo từng phần, ngân sách ảnh.
6. **Theo dõi:** ngân sách trong CI bằng [GoogleChrome/lighthouse-ci](../13-dev-stack-devops/README.md#ch-lighthouse-ci); số thật theo loại trang.

**Hay hỏng:** tải lười mọi ảnh, kể cả ảnh đầu trang; chữ chính chờ hiệu ứng hiện dần; chỉ đo trên máy của lập trình viên.

### 11. Bấm là phản hồi (INP)

1. **Chuẩn bị:** thao tác chậm nhất từ số liệu thật; máy Android tầm thấp hoặc giảm tốc CPU.
2. **Bắt đầu từ:** ghi hồ sơ hiệu năng thao tác đó và xem chậm ở [chờ xử lý, xử lý, hay chờ vẽ](https://web.dev/articles/optimize-inp).
3. **Làm:** cắt việc dài, nhường luồng chính → phản hồi nhìn thấy được trước, việc nặng sau → giảm số component vẽ lại và cỡ cây DOM → tính nặng chuyển sang worker → bớt script bên thứ ba.
4. **Đạt khi:** ≤ 200 ms ở mức 75% lượt xem.
5. **Bàn giao:** hồ sơ trước và sau, danh sách script bên thứ ba kèm lý do giữ.
6. **Theo dõi:** INP theo trang và thao tác, cỡ JavaScript.

**Hay hỏng:** thêm `useMemo` khắp nơi mà không đo; lọc 5.000 dòng ở mỗi phím; thẻ quảng cáo và chat tải ngay từ đầu.

### 12. Trang không nhảy (CLS)

1. **Chuẩn bị:** quay lại lúc tải ở mạng chậm và xem cái gì đẩy cái gì.
2. **Bắt đầu từ:** bốn thủ phạm hay gặp: [ảnh không có kích thước, quảng cáo và khung nhúng, nội dung chèn sau, phông web](https://web.dev/articles/optimize-cls).
3. **Làm:** `width` và `height` hoặc `aspect-ratio` cho mọi ảnh → giữ chỗ bằng `min-height` → khung chờ đúng cỡ thật → thông báo hiện đè, không đẩy nội dung → tải sớm phông, chỉnh số đo phông dự phòng, có thể nhờ [seek-oss/capsize](../06-ui-ux-design/README.md#ch-capsize) → chuyển động bằng `transform`.
4. **Đạt khi:** ≤ 0,1 ở mức 75% lượt xem, tính cả lúc cuộn, không chỉ lúc tải.
5. **Bàn giao:** ảnh so trước và sau, quy tắc giữ chỗ.
6. **Theo dõi:** CLS theo trang; kiểm khi thêm quảng cáo hoặc banner.

**Hay hỏng:** khung chờ thấp hơn nội dung thật; banner cookie đẩy cả trang; công cụ trong phòng báo 0 vì không cuộn.

### 13. Cache và phát hành tệp tĩnh

1. **Chuẩn bị:** các lớp cache đang có: trình duyệt, CDN, service worker.
2. **Bắt đầu từ:** hai luật: [tệp có mã băm trong tên giữ một năm, `immutable`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching); HTML thì `no-cache`, tức là giữ nhưng phải hỏi lại.
3. **Làm:** đẩy tệp mới trước, HTML sau → **giữ tệp của bản cũ** vài ngày → bắt lỗi tải mảnh mã và mời tải lại → phản hồi có dữ liệu cá nhân thì `private` hoặc `no-store`.
4. **Đạt khi:** tab mở từ trước bản phát hành vẫn chuyển trang được; người dùng thấy bản mới ở lần tải kế; hai tài khoản không thấy dữ liệu của nhau qua CDN.
5. **Bàn giao:** bảng luật theo loại tệp, cách xóa cache khẩn cấp, cách lùi.
6. **Theo dõi:** tỷ lệ trúng, lỗi tải mảnh mã sau phát hành.

**Hay hỏng:** service worker giữ bản cũ mãi; CDN cache trang đã đăng nhập; xóa tệp cũ ngay lúc phát hành.

## An toàn và tìm thấy

### 14. Dựng ở máy chủ và bảo mật

1. **Chuẩn bị:** đánh dấu phần nào chạy ở máy chủ, phần nào xuống trình duyệt; dữ liệu nào không được ra khỏi máy chủ.
2. **Bắt đầu từ:** một [lớp truy cập dữ liệu chỉ chạy ở máy chủ](https://nextjs.org/docs/app/guides/data-security), kiểm quyền ngay trong đó và trả về đúng trường cần.
3. **Làm:** chỉ lớp đó đọc biến môi trường → coi mỗi Server Action là một địa chỉ ai cũng gửi POST được, nên kiểm đăng nhập và quyền trong **từng** action → kiểm đầu vào → tránh HTML thô → thêm CSP. Phần còn lại xem [bảo mật mục 2 và 3](09-bao-mat-chi-tiet.md#2-kiểm-phân-quyền).
4. **Đạt khi:** gọi thẳng action bằng tài khoản khác thì bị từ chối; tìm trong tệp gửi xuống trình duyệt không thấy khóa hay trường thừa.
5. **Bàn giao:** danh sách action, quyền của từng cái, biến công khai.
6. **Theo dõi:** bản vá của khung, vì đây là phần phơi ra Internet; lần bị từ chối.

**Hay hỏng:** kiểm quyền ở bố cục hoặc middleware rồi thôi; truyền nguyên đối tượng người dùng xuống component; biến bắt đầu bằng `NEXT_PUBLIC_` chứa khóa thật; HTML hai bên lệch nhau vì giờ hoặc số ngẫu nhiên.

### 15. SEO kỹ thuật của trang

1. **Chuẩn bị:** trang nào **nên** được tìm thấy, mỗi trang trả lời câu hỏi gì.
2. **Bắt đầu từ:** xem HTML khi tắt JavaScript: tiêu đề, nội dung và liên kết phải có sẵn.
3. **Làm:** mỗi trang một `title` và mô tả riêng → một `h1` → đường dẫn chuẩn → mã 404 và chuyển hướng đúng → sơ đồ trang → dữ liệu có cấu trúc khớp với nội dung nhìn thấy, viết bằng [google/schema-dts](../39-web-seo-geo/README.md#google-schema-dts); thẻ đầu trang ngoài khung có thể dùng [unjs/unhead](../39-web-seo-geo/README.md#unjs-unhead).
4. **Đạt khi:** Search Console không báo lỗi ở trang chính; trang riêng tư không vào kết quả tìm kiếm.
5. **Bàn giao:** bảng trang → tiêu đề, mô tả, đường dẫn chuẩn.
6. **Theo dõi:** trang bị loại, liên kết hỏng, lượt hiện theo nhóm trang.

**Hay hỏng:** `noindex` của môi trường thử theo ra bản thật; trang không tồn tại trả mã 200; hàng nghìn trang mỏng. Chi tiết: [mục 39](../39-web-seo-geo/README.md).

## Dạng đặc biệt

### 16. Chạy ngoại tuyến và đồng bộ

1. **Chuẩn bị:** việc nào phải làm được khi mất mạng; hai người cùng sửa thì ai thắng.
2. **Bắt đầu từ:** chỉ cần đọc lại khi mất mạng thì service worker là đủ. Cần sửa khi mất mạng: [pubkey/rxdb](../34-backend-data-identity-integration/README.md#anhkysuai-pubkey-rxdb), [tinyplex/tinybase](../34-backend-data-identity-integration/README.md#nt-tinybase) hoặc [evoluhq/evolu](../34-backend-data-identity-integration/README.md#n2-evolu); cùng soạn tài liệu: [loro-dev/loro](../34-backend-data-identity-integration/README.md#nt-loro).
3. **Làm:** chọn luật xung đột theo từng loại dữ liệu → hàng đợi thay đổi có mã chống trùng → hiện rõ trạng thái đồng bộ → đổi cấu trúc dữ liệu ở máy người dùng → máy chủ vẫn kiểm quyền và luật.
4. **Đạt khi:** hai máy cùng sửa lúc mất mạng rồi nối lại: không mất dữ liệu, kết quả như luật đã viết; mở bằng bản cũ một tháng vẫn lên được.
5. **Bàn giao:** bảng luật xung đột, giới hạn dung lượng, cách khôi phục.
6. **Theo dõi:** thay đổi chờ quá lâu, xung đột, lỗi chuyển cấu trúc.

**Hay hỏng:** "ghi sau thắng" theo giờ máy người dùng; trình duyệt xóa kho lưu; dữ liệu của người vừa đăng xuất còn trên máy chung; tồn kho và tiền không hợp với kiểu tự gộp.

### 17. App desktop bằng web

1. **Chuẩn bị:** cần gì mà web không làm được: tệp, khay hệ thống, phím toàn cục; hệ điều hành nào.
2. **Bắt đầu từ:** nhóm biết web và cần mọi máy vẽ giống nhau: [electron/electron](../13-dev-stack-devops/README.md#chuyen-electron). Cần gói nhỏ, chịu được khác biệt trình duyệt hệ thống: [tauri-apps/tauri](../13-dev-stack-devops/README.md#ch-tauri) (Rust) hoặc [wailsapp/wails](../13-dev-stack-devops/README.md#anhkysuai-wailsapp-wails) (Go).
3. **Làm:** giao diện không có quyền hệ thống, gọi qua cầu nối hẹp có kiểm đầu vào → không nạp trang lạ trong cửa sổ có quyền → ký ứng dụng → tự cập nhật có kiểm chữ ký → đo bộ nhớ lúc rảnh.
4. **Đạt khi:** cài, cập nhật, gỡ sạch trên máy trắng ở từng hệ điều hành; bản cập nhật bị sửa thì bị từ chối.
5. **Bàn giao:** khóa ký ở đâu, cách phát hành, cách lùi.
6. **Theo dõi:** lỗi sập, tỷ lệ phiên bản, bản vá bảo mật của Electron.

**Hay hỏng:** bật quyền Node trong cửa sổ hiện nội dung ngoài; để ký ứng dụng tới tuần cuối; chỉ thử trên macOS.

**Cần người quyết:** tài khoản và chứng chỉ ký, là khoản trả phí.

## Kiểm

### 18. Kiểm thử giao diện

1. **Chuẩn bị:** 5 luồng mà hỏng là mất tiền hoặc mất người dùng.
2. **Bắt đầu từ:** [microsoft/playwright](../11-browser-computer-use-sandbox/README.md#playwright) cho 5 luồng đó, tìm phần tử theo vai trò và tên như người dùng thấy.
3. **Làm:** logic thuần bằng [vitest-dev/vitest](../30-software-testing-quality/README.md#vitest-factory) → component và mọi trạng thái trong [storybookjs/storybook](../06-ui-ux-design/README.md#storybook-addon-vitest-factory) → giả API ở tầng mạng bằng [mswjs/msw](../30-software-testing-quality/README.md#n2-msw), gồm lỗi và chậm → so ảnh cho vài màn ổn định → axe chạy trong từng luồng.
4. **Đạt khi:** phá một luồng thì test đỏ; chạy 20 lần liên tiếp đều xanh; bộ chạy trước khi gộp xong dưới 10 phút.
5. **Bàn giao:** luồng nào đã phủ, luồng nào kiểm tay, cách chạy ở máy.
6. **Theo dõi:** test chập chờn và thời gian chạy; lỗi lọt ra thật thì thêm một test.

**Hay hỏng:** chờ bằng số giây cố định; tìm theo tên lớp CSS; giả hết nên API đổi mà test vẫn xanh; chụp ảnh cả trang có ngày giờ. Nguyên tắc chung: [trang nhóm 10](10-kiem-thu.md).

## Nguồn và giới hạn

web.dev, React, W3C, Next.js và MDN đọc ngày 27/12/2026; lời khuyên cho HTML của MDN lấy qua bản tóm tắt. Tỷ lệ bốn phần của LCP là hướng dẫn, không phải ngưỡng đạt. Các mốc 30–40%, 10 phút, 20 lần là đề xuất. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo. Game trên web như [phaserjs/phaser](../06-ui-ux-design/README.md#anhkysuai-phaserjs-phaser) chưa tách thành loại việc riêng. Chi tiết công cụ: [mục 6](../06-ui-ux-design/README.md), [mục 37](../37-programming-languages-runtimes/README.md).
