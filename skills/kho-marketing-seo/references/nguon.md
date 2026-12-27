# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) `52e78c7` | `ai-seo` và sáu tệp tham khảo; `seo-audit` cùng `technical-seo`, `title-tags`, `rankings-push`, `international-seo`, `local-seo`; `copywriting` cùng `ai-tells`; `programmatic-seo`, `schema`, `cro`, `social` cùng `platform-limits` | MIT | Đẩy trang sắp lên, dẫn khác khuyên, phân loại đầu vào, từ chối kèm điều kiện mở, đo nhiều lượt |
| [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) `63e1a59` | `seo-geo` cùng `google-ai-optimization-guide`, `llmstxt-evidence`, `live-visibility-and-entity`; `seo-technical` | MIT | Điều Google nói không cần, bằng chứng về `llms.txt`, không tự chế điểm hiển thị, chống chèn lệnh cho AI |
| [blader/humanizer](https://github.com/blader/humanizer) `772ddef` | `SKILL.md` | MIT | Thứ phải giữ khi sửa văn, dấu hiệu đơn lẻ không đủ kết luận |
| [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills) `afa8da9` | `seo` | MIT | Tách kỹ thuật khỏi uy tín, số ký tự chỉ là mức soát, điểm Lighthouse không phải hạng |
| [mhfed/vn-law-check](https://github.com/mhfed/vn-law-check) `5f5f74e` | `05-advertising` | MIT | Từ ngữ tuyệt đối, bài tài trợ, người có ảnh hưởng ở Việt Nam |

Quy tắc canonical, bot, 28 ngày có đối chứng: từ [mục 39](https://github.com/www-donghanhcungban-org/stored/blob/main/39-web-seo-geo/README.md) của kho, đã dẫn tài liệu Google, OpenAI, Bing. Quy ước nhãn chiến dịch: trang [sản phẩm theo 15 loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/15-san-pham-chi-tiet.md).

## Chỗ các nguồn nói khác nhau

- **`llms.txt`.** marketingskills khuyên có, cùng `/pricing.md`; claude-seo cho trọng số 0, dẫn Google và nhật ký máy chủ (0,1% lượt bot). Chọn: chỉ làm cho sản phẩm có tài liệu cho lập trình viên.
- **Điều gì quyết định được AI nhắc.** claude-seo dẫn Ahrefs: lượt nhắc tên tương quan mạnh hơn liên kết. marketingskills dẫn SE Ranking: số tên miền trỏ về mạnh nhất. Cả hai là tương quan của bên bán công cụ. Chọn không nêu thứ hạng yếu tố, chỉ nói cần đồng thuận bên ngoài.
- **Độ dài đoạn trả lời.** 40–60 chữ ở nguồn này, 130–170 ở nguồn kia; Google nói không cần cắt khối. Chọn không đặt số chữ.
- **Bài so sánh và "top 10".** Phần chung của marketingskills khuyên làm, tệp `format-volatility` của chính nó cho thấy ChatGPT đã giảm dùng. Chọn: làm cho người mua đọc, không làm để được trích.
- **Phân trang.** Ví dụ ở web-quality-skills cho canonical trang con về trang danh sách; tài liệu Google và hai nguồn kia nói mỗi trang tự canonical. Theo Google.
- **Nhiều h1.** marketingskills coi là lỗi, web-quality-skills thì không. Chọn không báo lỗi; trang mới vẫn dùng một h1.
- **Ví dụ vi phạm luật của chính mình.** web-quality-skills lấy mô tả "4.9/5 by 10,000+ customers" làm mẫu tốt, `cro` khuyên "Join 10,000+ teams". Chỉ đúng khi có số thật; skill này đòi nguồn cho mọi số.
- **Câu mở đầu kiểu công thức.** `social` cho danh sách mẫu "Unpopular opinion", rồi cấm câu máy. Chọn bỏ danh sách mẫu, bắt đầu từ việc có thật.

## Đã tự thử và giới hạn

- `soi_trang.py --tu-kiem` đạt: nhóm riêng thay nhóm `*`, luật dài nhất thắng, `*` và `$`, title trong SVG không bị tính, 1.500.000 khớp `1500000`, 50 không khớp 150, hreflang một chiều, hai số đứng cạnh nhau không bị gộp, `max-image-preview:none` không phải `noindex`, "150k" khớp `150000`, trang bỏ `</head>` và `<body>`. Đã chạy trên một trang mẫu tự viết; chưa chạy trên trang thật.
- Script không đọc header HTTP, không chạy JavaScript, không biết chữ bị CSS ẩn, và danh sách câu cần chứng minh chỉ dò theo mẫu, có thể sót.
- Con số của Lily Ray, Peec AI, Princeton, Ahrefs, SE Ranking: lấy qua các repo trên, chưa mở bài gốc.
- Luật quảng cáo: chưa mở văn bản gốc; vn-law-check tự ghi phần Thông tư 12/2026 mới đối chiếu qua nguồn thứ cấp. Ý về chữ nước ngoài, vị thế dẫn đầu và thời hạn tài liệu lấy từ [bài của Tạp chí Luật sư Việt Nam](https://lsvn.vn/quy-dinh-ve-tai-lieu-chung-minh-khi-quang-cao-su-dung-tu-nhat-duy-nhat-tot-nhat-so-mot-a173667.html) về Điều 3.
- `robots.txt` trả 429: RFC 9309 gộp vào nhóm 4xx, trang [robots.txt của Google](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt) tách ra và coi như 5xx. Theo Google.
- Bảng dấu vết máy viết tiếng Việt là đề xuất, chưa thử với người đọc.
- Giới hạn ký tự mạng xã hội, tên bot, tính năng Search Console đổi nhanh: kiểm lại khi dùng.

Đọc thêm, không lấy nội dung: `jangtrinh/design-os-vietnamese` có phần viết tiếng Việt, giấy phép PolyForm Shield cấm dùng để cạnh tranh.
