# 39 · Phát triển web để người dùng tìm thấy và kiểm chứng được thông tin

**Mặc định cho web công khai · 26/12/2026.** Khi nhận một tính năng, xác định ai cần tìm trang nào, câu hỏi họ muốn giải quyết và hành động thành công. Viết tiêu chí nghiệm thu cùng với yêu cầu giao diện. Trang quản trị, dữ liệu tài khoản và môi trường thử nghiệm cần kiểm soát truy cập. Không mở chúng cho bot vì mục tiêu tăng khả năng hiển thị.

## Quyết định trước khi viết giao diện

| Loại URL | Quyết định mặc định | Kiểm tra trên bản triển khai |
|---|---|---|
| Trang dịch vụ, sản phẩm, tài liệu gốc | Địa chỉ ổn định, phản hồi 200, canonical tuyệt đối trỏ chính nó, có liên kết nội bộ và sitemap | Đọc nội dung chính, title, canonical và liên kết bằng HTTP rồi so với DOM sau khi chạy JS |
| URL theo dõi hoặc sắp xếp có cùng nội dung | Liên kết nội bộ dùng URL sạch, canonical về bản tương đương | Thử cả UTM và tổ hợp tham số. Bản đích trả 200 và được phép lập chỉ mục |
| Bộ lọc, phân trang, tìm kiếm nội bộ | Chọn trước tổ hợp có nhu cầu thật và nội dung riêng. Mỗi trang phân trang có URL và liên kết tiếp theo. Kiềm chế sinh vô hạn URL | Không canonical cả danh sách về trang 1. Kiểm tra sản phẩm cuối vẫn đến được qua liên kết |
| Nội dung chuyển chỗ hoặc bị xóa | 301/308 một bước tới bản thay thế tương đương, 404/410 nếu không còn. Cập nhật sitemap và liên kết nguồn | Không chuyển hàng loạt về trang chủ. Kiểm tra vòng lặp và trang lỗi trả 200 |
| Trang công khai cần loại khỏi kết quả | Cho bot đọc được noindex qua meta hoặc X-Robots-Tag, loại khỏi sitemap | Kiểm tra cả robots.txt, header trên CDN và HTML. Chặn crawl có thể che mất noindex |
| Quản trị, tài khoản, bản nháp, staging | Xác thực và phân quyền phía máy chủ, tách cache, không đưa vào liên kết công khai hay dịch vụ báo URL | Truy cập ẩn danh không lộ dữ liệu qua HTML, JSON hoặc cache. robots.txt không bảo mật dữ liệu |

Nguồn kỹ thuật gồm [canonical](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), [JavaScript SEO](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) và [quy tắc robots](https://www.rfc-editor.org/rfc/rfc9309.html). Canonical là tín hiệu để máy tìm kiếm chọn bản đại diện. Kiểm tra URL thực được chọn khi có quyền Search Console.

## Từ ý định tìm kiếm đến trải nghiệm sau lượt nhấp

1. **SEO nội dung và uy tín.** Nhóm truy vấn theo nhiệm vụ, kiểm tra kết quả thật ở thị trường đích, gán một trang chính cho mỗi nhu cầu. Nối trang tổng quan với bài chuyên sâu bằng liên kết có văn bản mô tả. Hợp nhất bài cạnh tranh cùng ý định khi nội dung thực sự tương đương. Thu hút liên kết bằng dữ liệu gốc, công cụ và hướng dẫn có thể kiểm chứng. Công khai quan hệ tài trợ, gắn rel=sponsored khi phù hợp. Tránh mua liên kết, trang cửa ngõ và sản xuất hàng loạt biến thể theo từ khóa theo [chính sách spam](https://developers.google.com/search/docs/essentials/spam-policies).
2. **SEO kỹ thuật.** Ưu tiên HTML dựng sẵn hoặc phía máy chủ cho nội dung cần khám phá. Với SPA, kiểm thử cả tải trực tiếp và chuyển trang phía client. Mỗi trang có title riêng, mô tả sát nội dung, tiêu đề rõ, liên kết a có href, ảnh có kích thước và alt theo chức năng. Đồng bộ OG với URL chia sẻ. Với video, thêm mô tả và phụ đề. Dùng sitemap cho URL chuẩn đủ điều kiện và chỉ cập nhật lastmod khi nội dung thay đổi đáng kể.
3. **AEO và GEO.** Đặt trả lời trực tiếp cạnh câu hỏi thật. Ghi rõ đối tượng, điều kiện, đơn vị, mốc thời gian, nguồn gốc số liệu và ngoại lệ. Nêu tác giả hoặc đơn vị chịu trách nhiệm, cách đo và lịch sử sửa khi hữu ích. Dùng bảng so sánh cùng tiêu chí, tiêu đề neo ổn định và văn bản có thể sao chép. Giữ nhất quán tên tổ chức, sản phẩm và địa chỉ giữa các trang. Không bịa trích dẫn, chèn lệnh ẩn cho mô hình hay hiển thị riêng cho bot.
4. **AIO và dữ liệu có cấu trúc.** Ở đây AIO chỉ khả năng xuất hiện trong phần tổng hợp AI. Chọn schema đúng nội dung hiển thị, ví dụ Article, Product hoặc BreadcrumbList khi phù hợp. Kiểm JSON-LD sau render, kiểm kiểu Schema.org và kiểm điều kiện riêng bằng Rich Results Test. Không có bảo đảm hiển thị. Không yêu cầu llms.txt, FAQ hoặc schema đặc biệt để vào Google AI. Xem [hướng dẫn Google cho AI](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) và [quy định dữ liệu có cấu trúc](https://developers.google.com/search/docs/appearance/structured-data/sd-policies).
5. **SXO và chuyển đổi.** Trên điện thoại, câu trả lời và hành động tiếp theo phải dễ tìm, dùng được bằng bàn phím và không bị lớp phủ che. Đo [Core Web Vitals](https://web.dev/articles/defining-core-web-vitals-thresholds) tại phân vị 75 theo thiết bị, mục tiêu LCP ≤ 2,5 giây, INP ≤ 200 ms, CLS ≤ 0,1. Ưu tiên ảnh chính, giữ chỗ media và giảm JS dài. Lighthouse dùng tìm hồi quy trong phòng thử. Khi thiếu dữ liệu thực, ghi chưa đủ mẫu.

### Tình huống cần điều chỉnh

- **Địa phương.** Đối chiếu [Google Business Profile](https://support.google.com/business/answer/7091) với địa chỉ, điện thoại, giờ mở cửa và vùng phục vụ thực. Trang chi nhánh cần bằng chứng riêng như đường đi, phạm vi dịch vụ và ảnh thật. Đo cuộc gọi hoặc chỉ đường nếu được phép.
- **Đa ngôn ngữ.** Mỗi phiên bản có URL riêng, canonical cùng ngôn ngữ, [hreflang đối ứng và tự tham chiếu](https://developers.google.com/search/docs/specialty/international/localized-versions). Thử đổi ngôn ngữ thủ công, không ép mọi người chuyển theo IP.
- **Thương mại điện tử.** Đồng bộ giá, tiền tệ, tồn kho và biến thể giữa HTML, Product và nguồn cấp hàng. Giữ trang còn giá trị khi tạm hết hàng. Không bịa đánh giá. Kiểm đường đi danh mục → sản phẩm → mua.
- **Di chuyển website.** Chụp danh sách URL có traffic, liên kết và chuyển đổi trước khi đổi. Lập ánh xạ cũ → mới, thử URL quan trọng và URL lỗi, kiểm cấu hình chặn staging trước khi mở. Sau phát hành theo dõi 404, URL chuẩn bị chọn sai và sụt chuyển đổi theo nhóm. Chuẩn bị hoàn tác nếu cấu hình chặn nhầm toàn site.

## Chính sách bot theo mục đích

| Hệ thống | Quyết định của chủ nội dung | Cách kiểm |
|---|---|---|
| [Google](https://developers.google.com/search/docs/fundamentals/gen-ai-controls) | Phân biệt Googlebot, lựa chọn Search generative AI trong Search Console và Google-Extended cho huấn luyện hoặc grounding ở sản phẩm Google khác | Đối chiếu cấu hình tài sản, giới hạn snippet và robots theo từng host. Không suy từ Google-Extended ra trạng thái Google Search |
| [OpenAI](https://developers.openai.com/api/docs/bots) | OAI-SearchBot phục vụ tìm kiếm, GPTBot liên quan huấn luyện, ChatGPT-User là truy cập do người dùng yêu cầu | Xét riêng từng mục đích. Kiểm tra CDN, WAF và dải IP công bố nếu có. Không tin chuỗi user-agent để cấp quyền |
| [Bing và Copilot](https://www2.bing.com/webmasters/help/Webmaster-Guidelines-30fba23a) | Kiểm crawl, index và điều kiện sử dụng nội dung. Có thể báo thay đổi cho máy hỗ trợ [IndexNow](https://www.indexnow.org/documentation) | Chỉ gửi URL công khai thuộc host đã xác minh khi tạo, sửa hoặc xóa. Ghi nhận lỗi và thử lại có giới hạn. Phản hồi nhận URL không đảm bảo index |

Không tự đổi chính sách huấn luyện hoặc gửi dữ liệu cho bên thứ ba. Với nhà cung cấp khác, kiểm lại tài liệu chủ quản tại thời điểm triển khai. Tách lưu lượng bot, lượt người truy cập từ AI và trích dẫn xuất hiện trong câu trả lời.

## Kiểm chứng và đo lường

**Trong PR.** Chọn ít nhất một URL mỗi mẫu bị tác động và một ca âm. Ghi URL thử, HTTP, robots, canonical, title, nội dung trước/sau JS, schema, liên kết, sitemap, kết quả mobile và sai lệch. Chặn phát hành khi lộ dữ liệu riêng, chặn nhầm trang chủ lực, canonical sai miền, mất nội dung chính hoặc schema sai sự thật. Chưa có môi trường đo thì ghi rõ phần chưa kiểm.

**Ví dụ nghiệm thu.** Với trang dịch vụ `/vi/bao-tri/`, bản có `?utm_source=test` trỏ canonical về URL sạch. Trang nêu khu vực, điều kiện báo giá, quy trình và cách đặt lịch. Bản tiếng Anh trỏ lại bằng hreflang. URL không tồn tại trả 404. Đích chuyển đổi là lịch hẹn được xác nhận, tránh đếm hai lần khi tải lại.

| Câu hỏi | Chỉ số và nguồn | Cách đọc |
|---|---|---|
| Có tìm thấy trang không? | URL đã index trên tập đủ điều kiện, impression, click, CTR theo trang, truy vấn, quốc gia và thiết bị trong Search Console | Tách thương hiệu và ngoài thương hiệu. Kiểm log crawl và báo cáo canonical khi mất impression |
| Có xuất hiện trong câu trả lời không? | [Báo cáo AI của Google](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) khi có và [AI Performance của Bing](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/) | Giữ riêng từng nền tảng và phạm vi báo cáo. Số trích dẫn không cho biết thứ hạng hay số click |
| Câu trả lời có đúng và dẫn đúng trang không? | Bộ câu hỏi cố định, ghi hệ thống, ngày, ngôn ngữ, vùng, phiên bản nếu biết, URL nguồn và nhận định đúng/sai | Tỷ lệ dẫn nguồn = số câu trả lời hợp lệ dẫn đúng miền / tổng câu trả lời hợp lệ. Tách nhắc tên, trích đúng URL và nguồn thực sự hỗ trợ phát biểu. Báo riêng lỗi và số mẫu |
| Người dùng có hoàn thành việc không? | Phiên organic và AI referral, chuyển đổi hợp lệ trên phiên, doanh thu hoặc lead đạt chuẩn | Loại bot và nội bộ, tuân thủ đồng ý đo lường. Thiếu referrer không chứng minh không có ảnh hưởng |

**Thử nghiệm GEO.** Ví dụ chọn 20 câu hỏi tiếng Việt chia theo tìm hiểu, so sánh, giao dịch và hỗ trợ. Chạy lặp 3 lần mỗi hệ thống trong điều kiện tương đương khi được phép, giữ cả kết quả không trích dẫn. So nhóm bài bổ sung bằng chứng gốc với nhóm tương đồng không đổi. Đối chiếu 28 ngày trước và sau khi thu thập lại, đánh dấu mùa vụ, thay đổi mô hình và chiến dịch. Đây là thiết kế thử nghiệm gợi ý, chưa phải kết quả. [Nghiên cứu GEO](https://arxiv.org/abs/2311.09735) cung cấp giả thuyết để thử trên dữ liệu riêng. Không ngoại suy mức tăng từ benchmark sang doanh thu.

## Bộ công cụ theo nhu cầu

Chọn khả năng có sẵn của framework trước. Không cài cả danh sách. Các liên kết sau trỏ tới hồ sơ đã có trong kho.

- **Kiểm trước phát hành** — [lycheeverse/lychee](../16-docs-tools/README.md#ch-lychee) · [GoogleChrome/lighthouse](../30-software-testing-quality/README.md#anhkysuai-googlechrome-lighthouse) · [GoogleChrome/lighthouse-ci](../13-dev-stack-devops/README.md#ch-lighthouse-ci) · [GoogleChrome/web-vitals](../30-software-testing-quality/README.md#ch-web-vitals) · [schemaorg/schemaorg](../24-ai-data-engineering/README.md#6c-business-ontology-cho-doanh-nghiệp-quy-trình-8-bước-core-mở-rộng-theo-ngành-kiến-trúc-5-lớp-và-công-cụ-mở-cho-từng-bước-3-infographic-người-dùng-gửi-8112026)
- **Thiết kế thử nghiệm** — [GEO-optim/GEO](../28-product-discovery-experimentation/README.md#seo-geo-paper) · [cxcscmu/AutoGEO](../28-product-discovery-experimentation/README.md#seo-autogeo) · [elmohq/elmo](../28-product-discovery-experimentation/README.md#seo-elmo) · [yaojingang/GEOInflow](../28-product-discovery-experimentation/README.md#seo-geoinflow) · [yaojingang/GEOFlow](../28-product-discovery-experimentation/README.md#seo-geoflow)
- **Quy trình và kiểm tra quyền dữ liệu** — [zubair-trabzada/geo-seo-claude](../28-product-discovery-experimentation/README.md#seo-geo-seo-claude) · [dodopayments/dualmark](../28-product-discovery-experimentation/README.md#seo-dualmark) · [Ryze-AI-Adgent/open-seo-mcp-claude-skills](../28-product-discovery-experimentation/README.md#seo-ryze-open-seo-mcp-skills) · [AgriciDaniel/claude-seo](../20-claude-plugins-ecosystem/README.md#3z-hồ-sơ-agricidanielclaude-seo-claude-seo-plugin-audit-seo-và-geo-cho-claude-code-26-skill--19-agent--1077-test-ảnh-readme-người-dùng-gửi-đọc-mã-5112026) · [every-app/open-seo](../36-self-hosting-homelab/README.md#chuyen-open-seo)

## Hồ sơ bổ sung

Đọc README tại commit ghim và metadata GitHub ngày 26/12/2026. Mức docs-read, chưa chạy upstream. Sao và mã giấy phép lấy từ GitHub API, cần đối chiếu văn bản license của phiên bản định phân phối.

<a id="google-robotstxt"></a>

### Google robots.txt

| Thuộc tính | Đánh giá |
|---|---|
| Repo và nguồn | [google/robotstxt](https://github.com/google/robotstxt) · [README tại commit](https://github.com/google/robotstxt/blob/22b355ff855419e6a3ff8ff09c0ad7fdb17116f9/README.md) |
| Loại và chức năng | quality-gate · Kiểm cặp user-agent và URL bằng bộ phân tích C++ của Google. |
| License và sao | Apache-2.0 · 3483 ★ (GitHub API, 2026-12-26) |
| Kiểm chứng | 2026-12-26 · docs-read · `22b355ff855419e6a3ff8ff09c0ad7fdb17116f9` |
| Tích hợp và kiểm thử | Tạo bảng ca thử cho /, /vi/, đường dẫn có tham số và các ngoại lệ Allow. So kết quả binary với chính sách mong muốn trong CI. |
| Hạn chế và lựa chọn | Không kiểm noindex, quyền truy cập, CDN hay quyết định của bot khác. Với site nhỏ có thể kiểm thủ công từng mẫu. |

<a id="ekalinin-sitemap-js"></a>

### sitemap.js

| Thuộc tính | Đánh giá |
|---|---|
| Repo và nguồn | [ekalinin/sitemap.js](https://github.com/ekalinin/sitemap.js) · [README tại commit](https://github.com/ekalinin/sitemap.js/blob/9ab308b84ad492e9c2a498cf6ddc8e988ecc9260/README.md) |
| Loại và chức năng | frontend · Sinh XML theo luồng từ nguồn URL chuẩn, có thể chia thành nhiều tệp và chỉ mục. |
| License và sao | MIT · 1714 ★ (GitHub API, 2026-12-26) |
| Kiểm chứng | 2026-12-26 · docs-read · `9ab308b84ad492e9c2a498cf6ddc8e988ecc9260` |
| Tích hợp và kiểm thử | Dùng SitemapStream từ gói sitemap với host cấu hình cố định. Parse lại XML và đối chiếu URL với bản build, kiểm ngày sửa thực. |
| Hạn chế và lựa chọn | Thư viện không biết trang nào riêng tư, trả lỗi hoặc trùng. Nếu framework đã sinh sitemap đúng thì giữ cơ chế đó. |

<a id="unjs-unhead"></a>

### Unhead

| Thuộc tính | Đánh giá |
|---|---|
| Repo và nguồn | [unjs/unhead](https://github.com/unjs/unhead) · [README tại commit](https://github.com/unjs/unhead/blob/faad3dd48a8429e3a8ea04d188d88f7997d96711/README.md) |
| Loại và chức năng | frontend · Quản lý head theo trạng thái trang trong ứng dụng có SSR. |
| License và sao | MIT · 1322 ★ (GitHub API, 2026-12-26) |
| Kiểm chứng | 2026-12-26 · docs-read · `faad3dd48a8429e3a8ea04d188d88f7997d96711` |
| Tích hợp và kiểm thử | Gắn title, description, canonical và OG vào dữ liệu route. Thử tải thẳng A rồi chuyển A → B → A, đếm canonical và kiểm thẻ cũ. |
| Hạn chế và lựa chọn | Không nhận HTML tùy ý từ CMS. Tránh chạy song song với cơ chế metadata sẵn có làm trùng thẻ. |

<a id="google-schema-dts"></a>

### schema-dts

| Thuộc tính | Đánh giá |
|---|---|
| Repo và nguồn | [google/schema-dts](https://github.com/google/schema-dts) · [README tại commit](https://github.com/google/schema-dts/blob/0dc1d1f518af5a727ada9d162c714ddf74710686/README.md) |
| Loại và chức năng | frontend · Kiểu TypeScript cho JSON-LD theo từ vựng Schema.org. |
| License và sao | Apache-2.0 · 1278 ★ (GitHub API, 2026-12-26) |
| Kiểm chứng | 2026-12-26 · docs-read · `0dc1d1f518af5a727ada9d162c714ddf74710686` |
| Tích hợp và kiểm thử | Dùng WithContext cho thực thể có thật, ánh xạ từ cùng dữ liệu dựng UI, serialize an toàn và kiểm lại HTML đầu ra. |
| Hạn chế và lựa chọn | Kiểu hợp lệ không xác nhận dữ liệu đúng hoặc đủ tiêu chuẩn Google. Kiểm runtime khi dữ liệu đến từ CMS. |

<a id="eliasdabbas-advertools"></a>

### advertools

| Thuộc tính | Đánh giá |
|---|---|
| Repo và nguồn | [eliasdabbas/advertools](https://github.com/eliasdabbas/advertools) · [README tại commit](https://github.com/eliasdabbas/advertools/blob/59dc2be7a98ab3bab2a711efacd5023f8ecffa14/README.rst) |
| Loại và chức năng | product-research · Bộ công cụ Python phân tích crawl, robots, sitemap và dữ liệu SEO. |
| License và sao | MIT · 1517 ★ (GitHub API, 2026-12-26) |
| Kiểm chứng | 2026-12-26 · docs-read · `59dc2be7a98ab3bab2a711efacd5023f8ecffa14` |
| Tích hợp và kiểm thử | So tập URL sitemap với tập liên kết nội bộ và log đã ẩn thông tin cá nhân. Tìm trang mồ côi, liên kết lỗi và đường dẫn bị chặn. |
| Hạn chế và lựa chọn | Giới hạn miền, tốc độ và số URL khi crawl site được phép. Tách phân tích offline khỏi API bên ngoài có thể tính phí. |

<a id="microsoft-indexnow-wordpress-plugin"></a>

### IndexNow cho WordPress

| Thuộc tính | Đánh giá |
|---|---|
| Repo và nguồn | [microsoft/indexnow-wordpress-plugin](https://github.com/microsoft/indexnow-wordpress-plugin) · [README tại commit](https://github.com/microsoft/indexnow-wordpress-plugin/blob/7c0550e37570335c9dcfd3fd1cbcf41d951a639c/README.md) |
| Loại và chức năng | frontend · Plugin của Microsoft báo thay đổi URL WordPress tới các máy tìm kiếm tham gia IndexNow. |
| License và sao | GPL-2.0 · 44 ★ (GitHub API, 2026-12-26) |
| Kiểm chứng | 2026-12-26 · docs-read · `7c0550e37570335c9dcfd3fd1cbcf41d951a639c` |
| Tích hợp và kiểm thử | Thử tạo, sửa, xóa trang công khai. Kiểm lịch sử gửi, danh sách đường dẫn loại trừ và xử lý lỗi. Chỉ bật sau khi duyệt chính sách chia sẻ. |
| Hạn chế và lựa chọn | Không dùng trên staging hay gửi URL cá nhân. Kiểm trùng với plugin SEO đang dùng. Với stack khác dùng giao thức IndexNow trực tiếp. |
