# Chữ Việt trên giao diện

Lỗi hay gặp nhất là phông không đủ dấu: trình duyệt lặng lẽ mượn phông khác cho riêng chữ "ợ", "ữ", nên không ai thấy lỗi cho tới khi nhìn gần. Chuẩn hóa dữ liệu, tìm không dấu, họ tên, địa chỉ: thuộc skill `kho-viet-nam` nếu có cài.

## Phông

Đối chiếu với danh mục sống của Google Fonts (`fonts.google.com/metadata/fonts`) ngày 27/12/2026: 1.961 phông, 522 phông khai có `vietnamese`.

| Kiểu | Có dấu Việt |
|---|---|
| Không chân, dùng chung | Inter, Geist, Be Vietnam Pro, Manrope, Plus Jakarta Sans, Public Sans, Work Sans, Hanken Grotesk, Source Sans 3, IBM Plex Sans, Onest, Roboto, Open Sans, Nunito, Mulish, Barlow, Fira Sans |
| Tiêu đề không chân | Space Grotesk, Bricolage Grotesque, Archivo, Epilogue, Lexend, Montserrat, Raleway, Oswald, Phudu |
| Có chân | Newsreader, Fraunces, Lora, Source Serif 4, Literata, Merriweather, Playfair Display, EB Garamond, Cormorant Garamond, Crimson Pro, Spectral, Bitter, Alegreya |
| Cỡ chữ đều | JetBrains Mono, IBM Plex Mono, Geist Mono, Space Mono |

**Không khai có dấu Việt**, dù rất hay được AI chọn: DM Sans, DM Serif Display, Poppins, Outfit, Sora, Figtree, Urbanist, Instrument Sans, Instrument Serif, Lato, Rubik, Jost, Syne, Schibsted Grotesk, Bebas Neue, Karla, Libre Baskerville, Red Hat Display, Fira Code, PT Sans, PT Serif, Titillium Web.

Danh mục đổi theo thời gian: Onest vắng trong bản chép cũ của ui-ux-pro-max, nay đã có. Cách kiểm chắc:

1. Khai `subsets: ["latin", "vietnamese"]` với `next/font/google`: phông không có thì lỗi kiểu hoặc lỗi dựng.
2. DevTools → chọn chữ → Computed → Rendered Fonts: chỉ một phông cho `Ặ Ẫ Ở Ữ ỵ ợ ẵ đ`.
3. Phông mua hoặc tự chép: thử cả bản đậm và nghiêng; nhiều phông chỉ có dấu ở bản thường.

Thay phông nhãn hiệu không có dấu: dùng nó cho logo và số, chọn phông khác có hình dáng gần cho mọi chữ còn lại. Không trộn hai phông trong một câu.

`next/font` chỉ khai `latin` thì trang tiếng Việt vẫn chạy: phần chữ có dấu tải từ tệp không được tải trước, nên chữ nháy một nhịp.

## Dòng, cắt, HOA

- Cao dòng (đề xuất): thân từ 1,5; tiêu đề nhiều dòng từ 1,2; dòng có `overflow: hidden` từ 1,4, nếu không mất dấu của "Ế" hoặc chân của "ỵ".
- Cắt theo ký tự bằng `slice` có thể rơi giữa chữ: "Việt" dạng tách dấu cắt 4 đơn vị ra "Viẹ". Cắt bằng CSS (`text-overflow`, `line-clamp`); buộc cắt trong mã thì chuẩn hóa NFC và dùng `Intl.Segmenter`.
- Nhãn không viết HOA toàn bộ: dấu chồng cao, và "HỌC SINH HỌC" khó đọc. Hai nút không được chỉ khác nhau ở hoa thường.
- Ký tự trang trí của ô chữ cái đầu tên: lấy chữ đầu của **tên gọi** (từ cuối), không phải họ, nếu không nửa danh sách là "N".

## Định dạng

Đã chạy trên Node 22, ICU 78:

| Việc | Cách | Ra |
|---|---|---|
| Số | `new Intl.NumberFormat("vi-VN").format(1234567.5)` | `1.234.567,5` |
| Tiền | thêm `{ style: "currency", currency: "VND" }` | `1.500.000 ₫`, trước ₫ là khoảng trắng không ngắt U+00A0 |
| Ngày mặc định | `new Intl.DateTimeFormat("vi-VN")` | `7/12/2026`, **không** có số 0 |
| Ngày đủ hai chữ số | `{ day: "2-digit", month: "2-digit", year: "numeric" }` | `07/12/2026` |
| Ngày dài | `{ dateStyle: "long" }` | `7 tháng 12, 2026`, không phải "ngày 7 tháng 12 năm 2026" |

- Văn bản hành chính cần "ngày … tháng … năm …" thì tự ghép; `Intl` không cho ra câu này.
- Luôn truyền `timeZone: "Asia/Ho_Chi_Minh"` khi vẽ ở máy chủ, nếu không máy chủ chạy UTC lệch ngày và React báo lệch hydration.
- Test so chuỗi tiền phải dùng `\u00a0`, và kết quả có thể đổi theo phiên bản ICU: đừng lưu chuỗi đã định dạng vào cơ sở dữ liệu.

## Sắp xếp và tìm

`sort()` mặc định đẩy "Ánh", "Đà Nẵng" xuống sau "zebra". Dùng `new Intl.Collator("vi").compare`.

`Intl.Collator("vi", { sensitivity: "base" })` **không** phải tìm không dấu: nó coi `a` bằng `á`, nhưng `a` khác `ă`, `o` khác `ơ`, `d` khác `đ`, vì đó là các chữ cái riêng trong tiếng Việt. Người gõ "Da Nang" sẽ không ra "Đà Nẵng". Muốn vậy phải có khóa bỏ dấu riêng, đổi "đ" thành "d" bằng tay sau khi tách NFD.
