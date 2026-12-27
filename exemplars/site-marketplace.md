<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Sàn giao dịch, đặt lịch, cộng đồng (13 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Apache Answer: giao diện hỏi đáp React + Bootstrap 5 có chủ đề (9/10)

**Là khuôn chuẩn cho:** khuôn trang hỏi đáp/cộng đồng trợ giúp: danh sách câu hỏi có sắp xếp, thẻ tag, phân trang, skeleton, chủ đề sáng/tối và meta SEO theo trang.

[liên kết](https://github.com/apache/answer/tree/dc6589fbe1517b69c7624faa92dfa13555aaee41/ui/src) · `apache/answer` · license: Apache-2.0 · ★ 15.732 (2026-12-18) · đọc mã tại `dc6589fb`

**Vì sao hay:**

- ui/src/common/color.scss khai báo token riêng `--an-*` (ví dụ `--an-side-nav-link: rgba(0, 0, 0, 0.65)`) và bản đảo trong khối `[data-bs-theme='dark']`, nên tối/sáng chỉ là đổi một thuộc tính trên html.
- ui/src/common/\_variable.scss rất nhỏ: chỉ vài biến Bootstrap (`$blue: #0033ff`, `$enable-negative-margins: true`, `$enable-smooth-scroll: false`) trước khi index.scss nhập `bootstrap/scss/bootstrap`; thương hiệu đổi ở một chỗ.
- components/QuestionList/index.tsx (234 dòng) dựng danh sách bằng `ListGroup`, `text-truncate-2` cho đoạn trích, dropdown sắp xếp, skeleton khi `isSkeletonShow`, tag trong `question-tags`.
- components/PageTags/index.tsx (122 dòng) dùng react-helmet-async đặt title, description, `og:type`, `og:title`, `og:site_name`, `og:url`, `og:image` theo từng trang.

**Học được:**

- Tạo bảng token ngữ nghĩa riêng đặt tên theo vai trò, rồi đảo giá trị trong chủ đề tối; component chỉ đọc `var(--an-...)`.
- Ghi đè biến Bootstrap ở một partial nhỏ rồi mới import khung, giữ nguyên node\_modules.
- Đặt thành phần PageTags dùng chung để mọi route có meta/OG nhất quán.
- Danh sách câu hỏi: tiêu đề, trích đoạn cắt hai dòng, tag, thống kê, có skeleton và pin ở đầu danh sách.

**Cách áp dụng:** Đọc common/color.scss, common/\_variable.scss, components/QuestionList/index.tsx, components/PageTags/index.tsx. Dùng cho trung tâm trợ giúp, diễn đàn hỏi đáp hoặc cộng đồng người bán/người mua cần chủ đề sáng/tối dựa trên Bootstrap.

**Tránh/giới hạn:** Apache-2.0 có yêu cầu giữ thông báo bản quyền và NOTICE nếu sao chép. Không sao chép logo/tên Apache Answer, bộ chuỗi i18n hay ảnh. Giao diện đã gắn nhiều plugin và hệ phân quyền; chưa đọc phần quản trị và trình soạn thảo. Chưa chạy giao diện.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `ui/src/index.scss`, `ui/src/common/_variable.scss`, `ui/src/common/color.scss`, `ui/src/components/QuestionList/index.tsx`, `ui/src/components/PageTags/index.tsx`.

Nguồn ghim: [ui/src/index.scss](<https://github.com/apache/answer/blob/dc6589fbe1517b69c7624faa92dfa13555aaee41/ui/src/index.scss>), [ui/src/common/\_variable.scss](<https://github.com/apache/answer/blob/dc6589fbe1517b69c7624faa92dfa13555aaee41/ui/src/common/_variable.scss>), [ui/src/common/color.scss](<https://github.com/apache/answer/blob/dc6589fbe1517b69c7624faa92dfa13555aaee41/ui/src/common/color.scss>), [ui/src/components/QuestionList/index.tsx](<https://github.com/apache/answer/blob/dc6589fbe1517b69c7624faa92dfa13555aaee41/ui/src/components/QuestionList/index.tsx>), [ui/src/components/PageTags/index.tsx](<https://github.com/apache/answer/blob/dc6589fbe1517b69c7624faa92dfa13555aaee41/ui/src/components/PageTags/index.tsx>).

## PaoPao-CE: giao diện cộng đồng Vue 3 + Naive UI (8/10)

**Là khuôn chuẩn cho:** khuôn trang dòng bài viết cộng đồng nhỏ: thanh bên, dòng bài cuộn vô hạn, khung xương khi tải, chế độ tối và chế độ di động.

[liên kết](https://github.com/rocboss/paopao-ce/tree/0b35d12b74c0379e4a1e6a769bd085342c5712b7/web/src) · `rocboss/paopao-ce` · license: MIT · ★ 4.509 (2026-12-18) · đọc mã tại `0b35d12b`

**Vì sao hay:**

- web/src/App.vue (74 dòng) bọc toàn bộ bằng `n-config-provider :theme="iTheme"` với `darkTheme` tính từ store; lớp `dark` và `mobile` gắn vào `app-container` để CSS có thể đổi theo.
- App.vue chỉ hiện `sidebar` khi `desktopModelShow` và đặt `router-view` có `keep-alive` theo `$route.meta.keepAlive`, giữ vị trí cuộn của danh sách.
- components/post-skeleton.vue (41 dòng) dùng `n-skeleton circle` + `n-skeleton text :repeat="3"`, cột avatar 42px, nội dung `calc(100% - 42px)`; infinite-load-more.vue (55 dòng) bọc v3-infinite-loading với chữ hoàn tất/lỗi.
- components/sidebar.vue (431 dòng) chuyển bố cục ở `@media screen and (max-width: 821px)`; post-item.vue (445 dòng) hiện thẻ trạng thái (ghim, riêng tư, bạn bè) bằng `n-tag` có màu ngữ nghĩa.

**Học được:**

- Một nơi duy nhất quyết định chủ đề sáng/tối (config-provider) và đồng bộ lớp `.dark` để phần CSS tự viết theo kịp.
- Dòng bài: thành phần skeleton cùng kích thước với thẻ thật và thành phần tải thêm riêng nhận `totalPage`, `noMore`.
- Cờ `desktopModelShow` từ store điều khiển cả sidebar lẫn tham số isMobile của thành phần con, thay vì mỗi nơi tự đo màn hình.
- Nhãn trạng thái bài dùng thẻ nhỏ có màu theo ý nghĩa thay vì chữ thường.

**Cách áp dụng:** Đọc App.vue, post-item.vue, post-skeleton.vue và infinite-load-more.vue. Dùng làm khuôn cho diễn đàn, mạng xã hội nội bộ, dòng đăng tin của chợ nhỏ bằng Vue 3 + Naive UI.

**Tránh/giới hạn:** Phần lớn chữ giao diện là tiếng Trung và bị mã hoá cứng trong component (ví dụ chữ ghim, riêng tư), không có i18n: đừng bắt chước điểm này. Không sao chép logo.png, tên PaoPao hay ảnh. MIT: giữ thông báo bản quyền nếu chép mã. Chưa đọc router, store và luồng đăng nhập; chưa chạy site.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `web/src/App.vue`, `web/src/components/post-item.vue`, `web/src/components/post-skeleton.vue`, `web/src/components/infinite-load-more.vue`, `web/src/components/sidebar.vue`.

Nguồn ghim: [web/src/App.vue](<https://github.com/rocboss/paopao-ce/blob/0b35d12b74c0379e4a1e6a769bd085342c5712b7/web/src/App.vue>), [web/src/components/post-item.vue](<https://github.com/rocboss/paopao-ce/blob/0b35d12b74c0379e4a1e6a769bd085342c5712b7/web/src/components/post-item.vue>), [web/src/components/post-skeleton.vue](<https://github.com/rocboss/paopao-ce/blob/0b35d12b74c0379e4a1e6a769bd085342c5712b7/web/src/components/post-skeleton.vue>), [web/src/components/infinite-load-more.vue](<https://github.com/rocboss/paopao-ce/blob/0b35d12b74c0379e4a1e6a769bd085342c5712b7/web/src/components/infinite-load-more.vue>).

## Internship Engine - bảng việc làm một file tĩnh (8/10)

**Là khuôn chuẩn cho:** khuôn trang bảng việc làm/niêm yết tối màu một file HTML tĩnh: thẻ số liệu, thanh lọc dính, bảng cuộn trong hộp riêng, lưu mục yêu thích bằng localStorage.

[liên kết](https://github.com/zshah101/Automated-List-Of-Summer-2027-and-Fall-2026-Tech-Internships) · `zshah101/Automated-List-Of-Summer-2027-and-Fall-2026-Tech-Internships` · license: MIT (LICENSE, Copyright 2026 Shah Zain) · ★ 998 (2026-12-18) · đọc mã tại `bbd3fe15`

**Vì sao hay:**

- docs/index.html là một file tự chứa do src/intern\_engine/dashboard.py (1078 dòng) sinh ra, dữ liệu nhúng sẵn; token :root gồm --bg, --card, --raise, --line, --accent, --r:14px, --r-sm:9px, --ease:cubic-bezier(.2,.7,.3,1).
- Hero 4 số dùng grid repeat(auto-fit,minmax(210px,1fr)) và ép 2x2 ở max-width:560px; ghi chú trong CSS giải thích lý do (tránh hàng mồ côi).
- Thanh lọc position:sticky; top:0; z-index:5 với backdrop-filter, bộ lọc phụ là <details class="more"> luôn mở ở desktop và thu gọn dưới 680px; từ 681px summary bị ẩn.
- Bảng 9 cột nằm trong .tscroll (overflow-x:auto), di động đặt .tscroll table { min-width:940px } để chỉ hộp cuộn ngang chứ không phải cả trang; các cột công ty/vai trò có min-width riêng.
- Có focus-visible cho ô sao, @media (prefers-reduced-motion:reduce), trạng thái rỗng #empty hidden, ★ lưu trong localStorage kèm bọc try/catch chế độ riêng tư, và tests/test\_dashboard.py kiểm hành vi gộp dòng.

**Học được:**

- Bảng dài trên di động: giữ min-width cho bảng và cho hộp bao cuộn ngang, không để bảng quyết định chiều rộng trang.
- Bộ lọc phụ dùng <details> mở sẵn ở desktop, thu gọn ở di động bằng media query thay vì hai bộ phần tử.
- Thẻ số liệu đầu trang chỉ chứa 4 con số khách quan tâm; số liệu vận hành chuyển vào panel thu gọn cuối trang.
- Trang tĩnh sinh từ mã (dashboard.py) với dữ liệu nhúng, lọc/tìm phía client bằng JS thuần, không máy chủ.
- Lưu cá nhân (yêu thích) chỉ ở trình duyệt, nói rõ cho người dùng 'không tài khoản'.

**Cách áp dụng:** Đọc docs/index.html (khối <style>) rồi dashboard.py (hàm \_hero và phần sinh bảng). Dùng cho bảng việc làm, bảng giá thuê, danh sách thầu; lấy khuôn thanh lọc dính + bảng cuộn + sao lưu cục bộ.

**Tránh/giới hạn:** Không sao chép dữ liệu công ty/việc làm hay nhãn H-1B. License MIT (LICENSE). Mã mang tính một dashboard dữ liệu, thiên về tối màu một tông; chưa kiểm tương phản màu --muted trên --card; file index.html 1,7 MB do nhúng dữ liệu nên đọc theo vùng, đừng nhúng toàn bộ dữ liệu ở dự án lớn.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `docs/index.html`, `src/intern_engine/dashboard.py`, `tests/test_dashboard.py`, `docs/confirm.html`.

Nguồn ghim: [docs/index.html](<https://github.com/zshah101/Automated-List-Of-Summer-2027-and-Fall-2026-Tech-Internships/blob/bbd3fe15f755e1dafaf717cfbfb853456fbcdcc0/docs/index.html>), [src/intern\_engine/dashboard.py](<https://github.com/zshah101/Automated-List-Of-Summer-2027-and-Fall-2026-Tech-Internships/blob/bbd3fe15f755e1dafaf717cfbfb853456fbcdcc0/src/intern_engine/dashboard.py>), [tests/test\_dashboard.py](<https://github.com/zshah101/Automated-List-Of-Summer-2027-and-Fall-2026-Tech-Internships/blob/bbd3fe15f755e1dafaf717cfbfb853456fbcdcc0/tests/test_dashboard.py>).

## Awesome Frappe - danh bạ thẻ có tìm kiếm (8/10)

**Là khuôn chuẩn cho:** khuôn trang danh bạ/thư mục tài nguyên một trang (Jekyll): hero có số đếm và ô tìm kiếm, mục lục nhóm, lưới thẻ có 'xem thêm', dữ liệu sinh từ README.

[liên kết](https://awesome-frappe.gavv.in) · `gavindsouza/awesome-frappe` · license: CC0-1.0 (Creative Commons Legal Code, CC0 1.0 Universal) · ★ 828 (2026-12-18) · đọc mã tại `34fa0910`

**Vì sao hay:**

- assets/css/style.scss khai token --color-\* hai tầng (sáng, và [data-theme="dark"]), --container-width: 1200px, --radius: 10px, --shadow và --shadow-hover; accent #2563eb sáng, #60a5fa tối.
- Lưới thẻ dùng repeat(auto-fill, minmax(350px, 1fr)) và thu về 1 cột ở @media (max-width: 768px); hero chia đôi 1fr 1fr rồi 1 cột ở 968px.
- \_includes/card.html chỉ hiện 9 thẻ đầu (class hidden-card khi forloop.index > 9), thẻ có huy hiệu Archived, sao GitHub, ngày push bằng <time datetime>, và mặt sau cài đặt (bench get-app) chỉ cho nhóm Apps/Developer Tooling.
- \_includes/structured\_data.html xuất JSON-LD (WebSite + ItemList) và \_layouts/default.html khai og:\*, twitter:\* theo số đếm site.data.counts; index.html lặp site.data.projects thành các category có id làm neo mục lục.
- Dữ liệu không viết tay: \_plugins/readme\_parser.rb và github\_enricher.rb dựng site.data từ README và API GitHub; nút 'Show all N items' dùng data-text-show/data-text-hide.

**Học được:**

- Danh bạ lớn nên có: số đếm trong tiêu đề, ô tìm kiếm tức thời, mục lục neo theo nhóm, và chỉ hiện 9 thẻ đầu mỗi nhóm.
- Thẻ mục: tên + mô tả + chỉ số (sao, ngày cập nhật) + huy hiệu trạng thái; hành động phụ (cài đặt) nằm ở mặt sau thẻ.
- Một nguồn dữ liệu (README) sinh ra cả trang lẫn JSON-LD ItemList nên SEO và nội dung luôn khớp.
- Chế độ tối bằng thuộc tính data-theme trên <html>, khởi tạo từ prefers-color-scheme trong assets/js/main.js.

**Cách áp dụng:** Đọc \_includes/card.html, assets/css/style.scss rồi index.html và \_includes/structured\_data.html. Bắt chước cho trang danh bạ nhà cung cấp, plugin, đối tác, kho mẫu; thay Liquid bằng framework khác vẫn giữ được khuôn thẻ và JSON-LD.

**Tránh/giới hạn:** Không sao chép video hero, logo, og-image, văn bản thương hiệu Frappe hay nội dung danh sách. License CC0-1.0 (LICENSE) nên mã dùng tự do. Thẻ có onclick/JS phụ thuộc main.js (437 dòng) chưa đọc hết; không kiểm hiệu năng với dữ liệu lớn.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `_includes/card.html`, `assets/css/style.scss`, `index.html`, `_includes/structured_data.html`, `_layouts/default.html`, `assets/js/main.js`.

Nguồn ghim: [\_includes/card.html](<https://github.com/gavindsouza/awesome-frappe/blob/34fa091084c440da963bec3523d0414d36f6dcaa/_includes/card.html>), [assets/css/style.scss](<https://github.com/gavindsouza/awesome-frappe/blob/34fa091084c440da963bec3523d0414d36f6dcaa/assets/css/style.scss>), [index.html](<https://github.com/gavindsouza/awesome-frappe/blob/34fa091084c440da963bec3523d0414d36f6dcaa/index.html>), [\_includes/structured\_data.html](<https://github.com/gavindsouza/awesome-frappe/blob/34fa091084c440da963bec3523d0414d36f6dcaa/_includes/structured_data.html>).

## Spanish Top Tech Companies - landing việc làm song ngữ (8/10)

**Là khuôn chuẩn cho:** khuôn trang landing một cột song ngữ (es/en) cho dịch vụ tìm việc: nav ba cột cân, h1 clamp, hai nút, ba số liệu, các bước, FAQ bằng <details>, sáng/tối bằng một công tắc.

[liên kết](https://github.com/pugarte7/spanish-top-tech-companies) · `pugarte7/spanish-top-tech-companies` · license: MIT (LICENSE, Copyright 2026 Pablo Ugarte) · ★ 673 (2026-12-18) · đọc mã tại `b840157b`

**Vì sao hay:**

- web/landing.css chỉ 172 dòng nhưng đủ hệ: --blue: #0000f2, --ink, --paper, --grey, --line, :root[data-theme="dark"] đổi sang #6060ff/#0a0a0a; focus-visible có outline 2px accent.
- Nav grid-template-columns: 1fr auto 1fr để tên đứng giữa trang, chuyển flex ở max-width:560px; h1 font-size: clamp(34px, 6.2vw, 56px) với text-wrap: balance.
- FAQ là <details>/<summary> không JS, dấu '+' xoay 45 độ bằng ::after; các bước đánh số có đường nối ::before; khối .stats 3 số dùng font-variant-numeric: tabular-nums.
- scripts/landing.py sinh trang từ từ điển TEXT es/en (title, search, description, h1, steps, faq), có hreflang cho chuyển ngôn ngữ; scripts/site.py thêm rel="canonical", hreflang alternates và og:image 1200x630 có alt.
- Cuối file có @media (prefers-reduced-motion: reduce) tắt cuộn mượt, logo xoay và hiệu ứng 'roll' của số.

**Học được:**

- Landing sản phẩm gọn: một cột 780px, mỗi khối cách nhau 104px, mọi thứ sau h1 chỉ có hai nút hành động.
- Song ngữ bằng từ điển một nơi + hreflang + canonical tuyệt đối; thẻ <title> viết theo từ khóa tìm kiếm, tiêu đề chia sẻ viết riêng.
- Trang phải đủ nội dung khi không có JS; JS chỉ thêm hiệu ứng, nút sao chép và công tắc theme (lưu localStorage).
- Trang con của từng công ty (company\_pages.py) dùng chung shell() với landing.

**Cách áp dụng:** Đọc web/landing.css rồi scripts/landing.py (TEXT, shell) và site.py (phần head SEO). Dùng làm khuôn landing cho bảng việc làm, dịch vụ giới thiệu ứng viên, marketplace nhỏ song ngữ.

**Tránh/giới hạn:** Không sao chép mascot, logo agent, ảnh trong web/agents/, tên Spanish Top Tech Companies hay dữ liệu công ty/việc làm. License MIT (LICENSE, Copyright 2026 Pablo Ugarte). Đây là landing cho máy chủ MCP nên nhiều chuỗi đặc thù MCP; chưa đọc landing.js.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `web/landing.css`, `scripts/landing.py`, `scripts/site.py`.

Nguồn ghim: [web/landing.css](<https://github.com/pugarte7/spanish-top-tech-companies/blob/b840157b4d2d2817f348e649e3e58560c8589fff/web/landing.css>), [scripts/landing.py](<https://github.com/pugarte7/spanish-top-tech-companies/blob/b840157b4d2d2817f348e649e3e58560c8589fff/scripts/landing.py>), [scripts/site.py](<https://github.com/pugarte7/spanish-top-tech-companies/blob/b840157b4d2d2817f348e649e3e58560c8589fff/scripts/site.py>).

## Kun Galgame Forum: diễn đàn Nuxt 4 với token bo góc và sidebar theo con trỏ (7/10)

**Là khuôn chuẩn cho:** khuôn trang cộng đồng/danh mục nội dung bằng Nuxt 4 + Tailwind 4: layout một cột có thanh rail trái chỉ cho thiết bị chuột, lưới thẻ skeleton, núm điều chỉnh bo góc toàn cục.

[liên kết](https://github.com/KunMoe/kun-galgame-forum/tree/5ce3d0e748bf1ae44a69eb16d51b960b0e7e5572/apps/web/app) · `KunMoe/kun-galgame-forum` · license: AGPL-3.0 (GNU Affero General Public License v3) · ★ 2.431 (2026-12-18) · đọc mã tại `5ce3d0e7`

**Vì sao hay:**

- apps/web/app/styles/tailwindcss.css khai báo `@custom-variant desktop-nav` chỉ bật khi `(min-width: 1024px) and (hover: hover) and (pointer: fine)`, vì thanh rail mở bằng hover; máy cảm ứng, kể cả iPad ngang, nhận menu hamburger. Ghi chú trong file nêu rõ lý do.
- Cùng file đặt `--kun-radius-scale: 1` và dẫn xuất `--radius-sm`...`--radius-3xl` bằng `calc(... * var(--kun-radius-scale))`, nên một biến đổi bo góc toàn trang (0 = vuông).
- layouts/default.vue: rail ẩn bằng `desktop-nav:block hidden`, nội dung chừa `desktop-nav:ml-[104px]` (rail rộng 80px cộng khoảng cách), vùng chính `max-w-7xl`.
- components/galgame/EntityGridSkeleton.vue đặt `aria-hidden="true"` và lưới `grid-cols-2 ... lg:grid-cols-3 xl:grid-cols-4` cho 12 thẻ giả; styles/tailwindcss.css còn đặt `overflow-y: scroll` + `scrollbar-gutter: stable` để nội dung không nhảy ngang.

**Học được:**

- Định nghĩa breakpoint theo khả năng thiết bị (hover + pointer) bằng custom variant thay vì chỉ dùng bề rộng.
- Một biến nhân (`--kun-radius-scale`) điều khiển mọi radius để làm tùy chọn người dùng.
- Giữ gutter cuộn ổn định để layout căn giữa không nhảy khi trang đổi từ cuộn sang không cuộn.
- Skeleton cho lưới dùng cùng số cột như lưới thật và ẩn khỏi trình đọc màn hình.

**Cách áp dụng:** Đọc styles/tailwindcss.css (chú thích dài giải thích lý do), layouts/default.vue, EntityGridSkeleton.vue. Dùng cho diễn đàn/danh mục chợ cần bố cục chạm khác chuột và tùy chọn bo góc.

**Tránh/giới hạn:** AGPL-3.0: chép mã sẽ kéo nghĩa vụ mở nguồn; chỉ học khuôn. Không sao chép mascot, ảnh nền (kohaku.webp, winter/sd.webp), tên thương hiệu, nội dung galgame; chữ giao diện không phải tiếng Việt. Token phụ thuộc gói @kungal/ui-tokens đã không đọc. Chưa chạy site.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `apps/web/app/styles/tailwindcss.css`, `apps/web/app/layouts/default.vue`, `apps/web/app/components/galgame/EntityGridSkeleton.vue`.

Nguồn ghim: [apps/web/app/styles/tailwindcss.css](<https://github.com/KunMoe/kun-galgame-forum/blob/5ce3d0e748bf1ae44a69eb16d51b960b0e7e5572/apps/web/app/styles/tailwindcss.css>), [apps/web/app/layouts/default.vue](<https://github.com/KunMoe/kun-galgame-forum/blob/5ce3d0e748bf1ae44a69eb16d51b960b0e7e5572/apps/web/app/layouts/default.vue>), [apps/web/app/components/galgame/EntityGridSkeleton.vue](<https://github.com/KunMoe/kun-galgame-forum/blob/5ce3d0e748bf1ae44a69eb16d51b960b0e7e5572/apps/web/app/components/galgame/EntityGridSkeleton.vue>).

## alf.io: trang bán vé sự kiện (Angular + Bootstrap 5) (7/10)

**Là khuôn chuẩn cho:** khuôn trang bán vé/đặt chỗ sự kiện: danh sách sự kiện, trang chi tiết với chọn loại vé, thẻ vé có giá và bộ chọn số lượng, danh sách chờ khi hết vé.

[liên kết](https://github.com/alfio-event/alf.io/tree/5d3e02f175979a3b5d6523a05c2202a69dafd186/frontend/public/src/app) · `alfio-event/alf.io` · license: GPL-3.0 (GNU General Public License v3) · ★ 1.638 (2026-12-18) · đọc mã tại `5d3e02f1`

**Vì sao hay:**

- frontend/public/src/app/home/home.component.html (42 dòng) dựng trang chủ chỉ bằng `container-xl`, lưới `row` + `col-md-5` lặp `app-basic-event-info`, nút 'xem tất cả' có điều kiện và trạng thái rỗng `event-list.no-events`.
- item-card/item-card.html + item-card.scss (26 và 48 dòng) dùng nội dung chiếu `ng-content select=".item-price"` v.v. và `order` của flexbox, có `make-col(2)` cho ô số lượng trên md trở lên; dưới sm thì xếp cột dọc; một thẻ vé gồm tiêu đề, giai đoạn bán, giá, số lượng, mô tả.
- event-display.component.html (231 dòng) đặt khu 'tickets' có huy hiệu `badge text-bg-warning` hiện số vé còn, `role="alert"` cho lỗi, và biểu mẫu danh sách chờ với `aria-required="true"` kèm `<label for>` đầy đủ.
- styles.scss (287 dòng) ghi đè biến Bootstrap như `$card-spacer-y: 1.25rem`, `$theme-colors` map-merge; nhãn lấy theo i18n qua pipe `translate`, nên một bản dựng phục vụ nhiều ngôn ngữ.

**Học được:**

- Thẻ sản phẩm/vé chia khe nội dung rõ (title, badges, price, qty selector, info) và đổi thứ tự bằng `order` thay vì viết hai bản desktop/mobile.
- Trạng thái nghiệp vụ hiển thị bằng alert có màu ngữ nghĩa (danger/success/warning) + `role="alert"`: hết vé, giảm giá động, chờ.
- Luồng hết vé không dừng: chuyển thành biểu mẫu danh sách chờ có trường bắt buộc đánh dấu `aria-required`.
- Tuỳ biến giao diện bằng biến SCSS của Bootstrap (map-merge theme-colors) để đổi thương hiệu mà không viết lại component.

**Cách áp dụng:** Đọc home.component.html, item-card.html/.scss rồi event-display.component.html. Dùng khuôn cho trang đặt vé, đặt chỗ khóa học/hội thảo hoặc chợ nhỏ có số lượng tồn; gắn khuôn thẻ vé cho bất kỳ danh mục có giá và số lượng.

**Tránh/giới hạn:** GPL-3.0: không đưa mã vào sản phẩm đóng; chỉ học khuôn. Không sao chép logo, ảnh, văn bản i18n của alf.io. Mã gắn với Angular cũ (ngIf/ngFor) và Bootstrap, cần chuyển nếu dùng stack khác. Chưa kiểm hiển thị thực, chưa đọc luồng thanh toán.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `frontend/public/src/app/home/home.component.html`, `frontend/public/src/app/item-card/item-card.html`, `frontend/public/src/app/item-card/item-card.scss`, `frontend/public/src/app/event-display/event-display.component.html`, `frontend/public/src/styles.scss`.

Nguồn ghim: [frontend/public/src/app/home/home.component.html](<https://github.com/alfio-event/alf.io/blob/5d3e02f175979a3b5d6523a05c2202a69dafd186/frontend/public/src/app/home/home.component.html>), [frontend/public/src/app/item-card/item-card.html](<https://github.com/alfio-event/alf.io/blob/5d3e02f175979a3b5d6523a05c2202a69dafd186/frontend/public/src/app/item-card/item-card.html>), [frontend/public/src/app/item-card/item-card.scss](<https://github.com/alfio-event/alf.io/blob/5d3e02f175979a3b5d6523a05c2202a69dafd186/frontend/public/src/app/item-card/item-card.scss>), [frontend/public/src/app/event-display/event-display.component.html](<https://github.com/alfio-event/alf.io/blob/5d3e02f175979a3b5d6523a05c2202a69dafd186/frontend/public/src/app/event-display/event-display.component.html>), [frontend/public/src/styles.scss](<https://github.com/alfio-event/alf.io/blob/5d3e02f175979a3b5d6523a05c2202a69dafd186/frontend/public/src/styles.scss>).

## Pinkary: mạng xã hội liên kết, layout ba cột Tailwind 4 + Blade (7/10)

**Là khuôn chuẩn cho:** khuôn trang cộng đồng/chợ kết nối người dùng kiểu ba cột (thanh trái cố định, dòng nội dung, cột gợi ý phải) có chế độ tối và thanh điều hướng đáy trên di động.

[liên kết](https://github.com/pinkary-project/pinkary.com/tree/af6bbd8447479e8562f2e2156641cf9d71c3e5b9/resources/views) · `pinkary-project/pinkary.com` · license: AGPL-3.0 (GNU Affero General Public License v3, đọc ở LICENSE) · ★ 1.540 (2026-12-18) · đọc mã tại `af6bbd84`

**Vì sao hay:**

- resources/views/layouts/app.blade.php (320 dòng) dựng khung bằng lưới `lg:grid-cols-[18rem_minmax(0,1fr)_22.5rem]` và chỉ đổi sang hai cột khi trang không cần cột phải; cột nội dung dùng `minmax(0,1fr)` để không tràn.
- resources/css/app.css khai báo token ngay trong CSS (Tailwind 4): `--font-mona`, `--breakpoint-xsm: 467px`, `@custom-variant dark` theo lớp `.dark`, nên chế độ tối điều khiển bằng class chứ không theo hệ điều hành.
- resources/views/components/badge.blade.php chỉ 5 dòng: chuỗi class mặc định nằm trong `@php`, rồi `$attributes->merge` cho phép nơi gọi ghi đè; đây là cách dựng thành phần Blade nhỏ gọn.
- resources/views/layouts/components/head.blade.php (193 dòng) gom toàn bộ meta: description, canonical, theme-color, og:\* và nhánh `og:type` = profile riêng cho trang hồ sơ người dùng.
- layouts/navigation.blade.php (392 dòng) thêm thanh điều hướng đáy `lg:hidden` có `pb-[max(0.65rem,env(safe-area-inset-bottom))]` để tránh vùng chữ nhật tai thỏ trên iPhone.

**Học được:**

- Tính biến thể bố cục (có/không cột phải) trong khối @php ở đầu layout bằng `routeIs`, rồi nối chuỗi class lưới, thay vì nhân bản layout.
- Dùng `minmax(0,1fr)` cho cột co giãn của lưới để nội dung dài (code, link) không đẩy vỡ trang.
- Di động: thanh tab dưới cố định cộng `env(safe-area-inset-bottom)`; máy tính: thanh bên trái `lg:sticky lg:h-screen`.
- Đặt token (font, breakpoint, variant dark) ở đầu app.css bằng @theme/@custom-variant của Tailwind 4 thay cho tailwind.config.js.
- Meta head tập trung một partial, nhánh og:type theo loại trang (profile/website).

**Cách áp dụng:** Đọc layouts/app.blade.php rồi layouts/components/head.blade.php và resources/css/app.css. Bắt chước cách chọn lưới theo trang và partial head cho dự án cộng đồng, mạng xã hội, hoặc trang kết nối người mua/bán dựng bằng Laravel + Tailwind.

**Tránh/giới hạn:** Giấy phép AGPL-3.0: chép mã vào sản phẩm đóng sẽ kéo theo nghĩa vụ mở nguồn; chỉ học khuôn, tự viết lại. Không sao chép logo, tên Pinkary, văn bản brand, font Mona Sans, ảnh hay nội dung mẫu. Chưa chạy site nên không kiểm được hiển thị thật; chuỗi class Tailwind rất dài trong Blade (form tìm kiếm lặp hai lần ở app.blade.php) là điểm nên tránh, nên tách component.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `resources/css/app.css`, `resources/views/layouts/app.blade.php`, `resources/views/components/badge.blade.php`, `resources/views/layouts/components/head.blade.php`, `resources/views/layouts/navigation.blade.php`.

Nguồn ghim: [resources/css/app.css](<https://github.com/pinkary-project/pinkary.com/blob/af6bbd8447479e8562f2e2156641cf9d71c3e5b9/resources/css/app.css>), [resources/views/layouts/app.blade.php](<https://github.com/pinkary-project/pinkary.com/blob/af6bbd8447479e8562f2e2156641cf9d71c3e5b9/resources/views/layouts/app.blade.php>), [resources/views/components/badge.blade.php](<https://github.com/pinkary-project/pinkary.com/blob/af6bbd8447479e8562f2e2156641cf9d71c3e5b9/resources/views/components/badge.blade.php>), [resources/views/layouts/components/head.blade.php](<https://github.com/pinkary-project/pinkary.com/blob/af6bbd8447479e8562f2e2156641cf9d71c3e5b9/resources/views/layouts/components/head.blade.php>).

## Thunderbird Appointment - luồng đặt lịch của khách (7/10)

**Là khuôn chuẩn cho:** khuôn trang đặt lịch hẹn công khai (chọn khung giờ theo tuần, nhập tên/email, xác nhận) dựng bằng Vue 3 với token và media tùy biến.

[liên kết](https://github.com/thunderbird/appointment) · `thunderbird/appointment` · license: MPL-2.0 (LICENSE, Mozilla Public License Version 2.0) · ★ 565 (2026-12-18) · đọc mã tại `9b8db543`

**Vì sao hay:**

- frontend/src/assets/styles/variables.css khai token trong html { --border-radius: 0.1875rem; --txt-input: 0.8125rem; --transition: all 250ms ease-out; ... } và &.dark xóa bóng thay vì đổi màu bóng.
- custom-media.pcss đặt 4 mốc dùng chung --sm 40rem, --md 48rem, --lg 64rem, --xl 80rem qua postcss-custom-media; style scoped của từng view import file này nên không lặp số px.
- views/BookerView/components/BookingViewSlotSelection.vue ghép WeekPicker + WeekCalendar + aside, ghi múi giờ khách bằng dj.tz.guess() và chân trang nhãn múi giờ; SlotSelectionAside.vue có form với <text-input required> và type="email", dùng checkValidity()/reportValidity() trước khi gửi.
- elements/SlidingPanel.vue dùng <dialog> với ::backdrop, nút đóng và nút 'về đầu' có aria-label, và chỉ chạy animation trong @media (prefers-reduced-motion: no-preference).
- Chữ nằm ở locales/en.json (457 dòng) qua vue-i18n, kể cả tiêu đề trang app.pageTitle; NavBar.vue gắn aria-label cho nút cài đặt và thu gọn thành NavBarMobile.vue.

**Học được:**

- Luồng đặt lịch: chọn tuần -> chọn khung giờ (bấm đổi trạng thái selected) -> aside tóm tắt ngày/giờ + form khách -> kết quả/hủy ở view riêng.
- Gom breakpoint thành custom-media dùng chung (rem, không px) để mọi component đồng bộ.
- Panel trượt dựng bằng phần tử <dialog> chuẩn, kèm tôn trọng giảm chuyển động.
- Dùng validation gốc của trình duyệt (required, type=email, reportValidity) trước khi gọi API.
- Hiển thị múi giờ của người đặt ngay cạnh lịch để tránh nhầm giờ.

**Cách áp dụng:** Đọc frontend/src/views/BookerView/components/BookingViewSlotSelection.vue và SlotSelectionAside.vue trước, rồi assets/styles/custom-media.pcss và variables.css. Dùng cho đặt lịch khám, tư vấn, cho thuê theo giờ trong marketplace dịch vụ.

**Tránh/giới hạn:** Không sao chép logo, tên và nhận diện Thunderbird/Mozilla, và không dùng gói @thunderbirdops/services-ui nếu không đọc điều khoản riêng; MPL-2.0 là copyleft theo từng file: file sửa từ mã này phải giữ MPL và công bố mã nguồn của file đó. Chỉ đọc mã, chưa chạy; phần backend Python không thuộc phạm vi mẫu.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `frontend/src/assets/styles/variables.css`, `frontend/src/assets/styles/custom-media.pcss`, `frontend/src/views/BookerView/components/BookingViewSlotSelection.vue`, `frontend/src/views/BookerView/components/SlotSelectionAside.vue`, `frontend/src/elements/SlidingPanel.vue`, `frontend/src/components/NavBar.vue`.

Nguồn ghim: [frontend/src/assets/styles/variables.css](<https://github.com/thunderbird/appointment/blob/9b8db54306ae63fd7c094e958f59db4f6b3db216/frontend/src/assets/styles/variables.css>), [frontend/src/assets/styles/custom-media.pcss](<https://github.com/thunderbird/appointment/blob/9b8db54306ae63fd7c094e958f59db4f6b3db216/frontend/src/assets/styles/custom-media.pcss>), [frontend/src/views/BookerView/components/BookingViewSlotSelection.vue](<https://github.com/thunderbird/appointment/blob/9b8db54306ae63fd7c094e958f59db4f6b3db216/frontend/src/views/BookerView/components/BookingViewSlotSelection.vue>), [frontend/src/views/BookerView/components/SlotSelectionAside.vue](<https://github.com/thunderbird/appointment/blob/9b8db54306ae63fd7c094e958f59db4f6b3db216/frontend/src/views/BookerView/components/SlotSelectionAside.vue>), [frontend/src/elements/SlidingPanel.vue](<https://github.com/thunderbird/appointment/blob/9b8db54306ae63fd7c094e958f59db4f6b3db216/frontend/src/elements/SlidingPanel.vue>).

## Discuit - bố cục ba cột, thẻ bài và chủ đề sáng/tối (7/10)

**Là khuôn chuẩn cho:** khuôn trang cộng đồng/diễn đàn dạng feed ba cột (thanh trái, luồng bài, thanh phải) với token màu RGB và chủ đề tối.

[liên kết](https://github.com/discuitnet/discuit) · `discuitnet/discuit` · license: AGPL-3.0 (LICENSE, GNU Affero General Public License v3) · ★ 559 (2026-12-18) · đọc mã tại `a7c11e73`

**Vì sao hay:**

- ui/src/scss/\_base.scss khai màu dạng bộ ba số (--base-brand: 107, 2, 242; --base-bg...) rồi dựng --color-\* bằng rgb(var(...)) nên có thể gắn độ trong suốt; html.theme-dark chỉ gán lại --base-brand 117,110,255, --base-bg 32,32,32 và các --color-button/--color-input.
- Thang chữ --fs-xs 1.2rem .. --fs-5xl 3.8rem trên --fs-base: 10px, --page-width-desktop: 1200px, --gap: 1.5rem; font Inter variable tự host với font-display: swap.
- Lưới trang: --grid-home: minmax(var(--sidebar-left-width), max-content) 9fr 4fr; thu về 5fr 2fr ở tablet và 1fr ở mobile qua mixin trong \_mixins.scss (mốc 768px và 1170px).
- components/PostCard/PostCard.tsx cho cả thẻ bài bấm được: handlePostCardClick duyệt cây DOM, bỏ qua nếu bấm vào BUTTON/A/.is-button, Ctrl/Meta mở tab mới; feed có FeedSkeleton.tsx cho trạng thái tải.
- ui/index.html khai og:title/og:image/og:site\_name và manifest PWA (ui/public/manifest.json, service-worker.js).

**Học được:**

- Token màu dạng 'r, g, b' để vừa dùng đặc, vừa dùng rgba(var(--x), .15) cho nền input/nút.
- Chủ đề tối là một class html.theme-dark ghi đè token, không nhân đôi component.
- Thẻ cả khối bấm được nhưng phần tử tương tác bên trong (link, nút bình chọn) vẫn hoạt động đúng.
- Khung ba cột bằng CSS grid với biến, thu cột qua mixin responsive tập trung.
- Có skeleton cho feed thay vì spinner.

**Cách áp dụng:** Đọc ui/src/scss/\_base.scss (token, lưới), \_mixins.scss, rồi components/PostCard/PostCard.tsx và Feed/FeedItem.jsx. Dùng cho cộng đồng người mua bán, hỏi đáp, diễn đàn ngành trong marketplace.

**Tránh/giới hạn:** Không sao chép logo, tên Discuit, ảnh banner, font Inter có giấy phép riêng ngoài quy định của nó. License AGPL-3.0 là copyleft mạnh: đưa mã vào dịch vụ mạng phải mở mã nguồn tương ứng; chỉ học khuôn, tự viết lại. Dự án là app đầy đủ có backend Go; chưa đọc chat/dashboard.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `ui/src/scss/_base.scss`, `ui/src/scss/_mixins.scss`, `ui/src/components/PostCard/PostCard.tsx`, `ui/index.html`.

Nguồn ghim: [ui/src/scss/\_base.scss](<https://github.com/discuitnet/discuit/blob/a7c11e73e0798cf11c7eb0ad8fe846d9d27a3840/ui/src/scss/_base.scss>), [ui/src/scss/\_mixins.scss](<https://github.com/discuitnet/discuit/blob/a7c11e73e0798cf11c7eb0ad8fe846d9d27a3840/ui/src/scss/_mixins.scss>), [ui/src/components/PostCard/PostCard.tsx](<https://github.com/discuitnet/discuit/blob/a7c11e73e0798cf11c7eb0ad8fe846d9d27a3840/ui/src/components/PostCard/PostCard.tsx>).

## OpenClassify - trang chủ và thẻ tin rao (7/10)

**Là khuôn chuẩn cho:** khuôn trang chủ sàn rao vặt/marketplace: hero có ô tìm kiếm, lưới danh mục, lưới thẻ tin rao có nút yêu thích, dựng bằng token CSS thuần.

[liên kết](https://github.com/openclassify/openclassify) · `openclassify/openclassify` · license: MIT (LICENSE.md, Copyright 2019-2026 OpenClassify) · ★ 344 (2026-12-18) · đọc mã tại `5aa96625`

**Vì sao hay:**

- resources/css/base/tokens.css gom thiết kế vào biến: thang chữ --text-2xs..--text-5xl (từ 2xl trở lên dùng clamp), thang khoảng cách --space-1..--space-24, bán kính --radius-xs 6px..--radius-xl 24px, --shell-max 1200px, --header-height 60px (68px từ 48rem).
- Chế độ tối chỉ là một khối @media (prefers-color-scheme: dark) gán lại các biến --ink-\*, --surface-\*, --accent, --focus-ring nên component không cần class dark riêng.
- components/ui/listing-card.blade.php là thẻ tin rao hoàn chỉnh: ảnh tỉ lệ 4/3 khai width/height 1080x810, loading="lazy" decoding="async", nhãn nổi bật/đã bán là badge, nút tim có aria-pressed và aria-label, giá đứng trên tiêu đề, thời gian dùng thẻ <time datetime>.
- Modules/Site/resources/views/home.blade.php xếp trang: hero (form role="search", label visually-hidden) -> 3 số thống kê -> danh mục phổ biến (tối đa 12) -> tin nổi bật -> tin mới -> banner đăng tin; khối tin mới có x-ui.empty-state khi rỗng.
- Chuỗi hiển thị đi qua \_\_('site::messages.\*') và mỗi trang khai @section('title') và @section('description'), tách chữ khỏi bố cục.

**Học được:**

- Dựng thiết kế bằng ba lớp token (ink/surface/accent) cộng thang chữ clamp và thang khoảng cách trước khi viết component; chế độ tối chỉ đổi giá trị token.
- Thẻ tin rao: ảnh 4/3 khai sẵn kích thước chống nhảy layout, giá trước tiêu đề, tiêu đề cắt 2 dòng (text-clamp-2), dòng meta 'nơi · thời gian tương đối'.
- Trang chủ marketplace theo trình tự tìm -> danh mục -> nổi bật -> mới -> kêu gọi đăng tin, luôn có empty-state.
- Tách component Blade vào components/ui (listing-card, rating, flash, icon, empty-state) để tái dùng ở trang danh sách, yêu thích, người bán.
- Số cột lưới tăng theo mốc rem trong responsive.css (6 cột từ 90rem, 7-8 cột ở màn rất rộng) thay vì mốc px.

**Cách áp dụng:** Đọc resources/css/base/tokens.css, rồi components/ui/listing-card.blade.php và Modules/Site/resources/views/home.blade.php. Bắt chước hệ token và thẻ tin cho sàn rao vặt, đồ cũ, dịch vụ; chuyển Blade sang JSX/Vue nếu cần nhưng giữ cấu trúc class BEM (listing-card\_\_media...).

**Tránh/giới hạn:** Không sao chép ảnh, logo, tên thương hiệu OpenClassify hay chuỗi dịch. License MIT (LICENSE.md) cho phép dùng mã kèm giữ thông báo bản quyền. Dự án là Laravel/Filament nhiều module: chỉ học lớp giao diện, không lấy backend. Chỉ đọc mã, chưa chạy thử.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `resources/css/base/tokens.css`, `resources/css/base/responsive.css`, `resources/views/components/ui/listing-card.blade.php`, `Modules/Site/resources/views/home.blade.php`.

Nguồn ghim: [resources/css/base/tokens.css](<https://github.com/openclassify/openclassify/blob/5aa966254a6360171428d2d48bcf877c0e3dbaa0/resources/css/base/tokens.css>), [resources/views/components/ui/listing-card.blade.php](<https://github.com/openclassify/openclassify/blob/5aa966254a6360171428d2d48bcf877c0e3dbaa0/resources/views/components/ui/listing-card.blade.php>), [Modules/Site/resources/views/home.blade.php](<https://github.com/openclassify/openclassify/blob/5aa966254a6360171428d2d48bcf877c0e3dbaa0/Modules/Site/resources/views/home.blade.php>).

## OpenClassify - trang duyệt có bộ lọc và chi tiết tin (7/10)

**Là khuôn chuẩn cho:** khuôn trang danh sách marketplace có bộ lọc dạng ngăn kéo trên di động và cột sticky trên desktop, cùng trang chi tiết tin có gallery và cột liên hệ dính.

[liên kết](https://github.com/openclassify/openclassify) · `openclassify/openclassify` · license: MIT (LICENSE.md, Copyright 2019-2026 OpenClassify) · ★ 344 (2026-12-18) · đọc mã tại `5aa96625`

**Vì sao hay:**

- Modules/Listing/.../themes/default/index.blade.php dựng bộ lọc trong <aside class="drawer" data-filter-drawer> với panel role="dialog" aria-modal="true", nút scrim và nút đóng đều có aria-label; bộ lọc gồm quốc gia, thành phố, khoảng giá (input number inputmode="numeric") và nút áp dụng.
- resources/css/components/listing.css biến cùng phần tử đó thành cột cố định: từ 64rem .browse-layout là grid 264px + minmax(0, 1fr), ngăn kéo thành position: sticky dưới header (top = --header-height + --space-8), ẩn scrim và nút đóng.
- Sắp xếp là <select data-filter-auto> có label visually-hidden và giữ lại các tham số truy vấn khác bằng input hidden; có nút 'lưu tìm kiếm' cho người đã đăng nhập.
- show.blade.php: breadcrumb aria-label="Breadcrumb", gallery có nút trước/sau, bộ đếm 'n / tổng' và thanh ảnh nhỏ nút bấm; thông số kỹ thuật là <dl class="spec-list"> hai cột từ 40rem; cột liên hệ dùng .sticky-aside, di động có .action-bar cố định đáy ẩn từ 64rem.

**Học được:**

- Một phần tử bộ lọc, hai hành vi: ngăn kéo modal ở màn nhỏ, cột sticky ở màn rộng, chỉ đổi bằng CSS theo mốc 64rem.
- Trang chi tiết tin: gallery + mô tả + danh sách thông số <dl> + cột liên hệ sticky; trên di động đẩy hành động chính xuống thanh cố định đáy.
- Lọc bằng form GET để URL chia sẻ được và phân trang giữ tham số; sắp xếp tự gửi form qua thuộc tính data.
- Đặt dữ liệu thông số tùy biến (custom fields) vào danh sách nhãn/giá trị thay vì bảng.

**Cách áp dụng:** Đọc listing.css (khối .browse-layout, .sticky-aside, .action-bar) rồi index.blade.php và show.blade.php. Dùng cho sàn tin rao, thuê nhà, dịch vụ cần lọc theo vùng và giá; bắt chước cách một DOM phục vụ cả di động lẫn desktop.

**Tránh/giới hạn:** Không sao chép ảnh, logo, chuỗi dịch hay dữ liệu mẫu. License MIT (LICENSE.md) yêu cầu giữ thông báo bản quyền. Phần JS điều khiển ngăn kéo/gallery (data-\* hook) chưa đọc kỹ; chỉ đọc mã, chưa chạy.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `Modules/Listing/resources/views/themes/default/index.blade.php`, `Modules/Listing/resources/views/themes/default/show.blade.php`, `resources/css/components/listing.css`.

Nguồn ghim: [Modules/Listing/resources/views/themes/default/index.blade.php](<https://github.com/openclassify/openclassify/blob/5aa966254a6360171428d2d48bcf877c0e3dbaa0/Modules/Listing/resources/views/themes/default/index.blade.php>), [Modules/Listing/resources/views/themes/default/show.blade.php](<https://github.com/openclassify/openclassify/blob/5aa966254a6360171428d2d48bcf877c0e3dbaa0/Modules/Listing/resources/views/themes/default/show.blade.php>), [resources/css/components/listing.css](<https://github.com/openclassify/openclassify/blob/5aa966254a6360171428d2d48bcf877c0e3dbaa0/resources/css/components/listing.css>).

## Full Calendar (shadcn) - lịch nhiều chế độ xem (6/10)

**Là khuôn chuẩn cho:** khuôn trang lịch đặt/quản lý lịch hẹn nhiều chế độ (agenda, ngày, tuần, tháng, năm) bằng Next.js, Tailwind 4 và shadcn/ui.

[liên kết](https://github.com/yassir-jeraidi/full-calendar) · `yassir-jeraidi/full-calendar` · license: MIT (LICENSE, Copyright 2025 Jeraidi Yassir) · ★ 488 (2026-12-18) · đọc mã tại `bd8eba93`

**Vì sao hay:**

- src/app/globals.css dùng Tailwind 4 (@import "tailwindcss", @custom-variant dark, @theme inline) với token shadcn dạng oklch (--background, --primary, --muted, --sidebar-\*), đúng khuôn để đổi theme.
- features/calendar/views/month-view/day-cell.tsx dùng cva (dayCellVariants) cho 7 màu sự kiện kèm biến thể dark:, MAX\_VISIBLE\_EVENTS = 3 để cắt và mở danh sách đầy đủ bằng EventListDialog, useMediaQuery('(max-width: 768px)') cho di động.
- views/week-and-day-view/event-block.tsx có 12 biến thể màu (6 màu nền nhạt và 6 màu 'dot') cho cả sáng/tối và focus-visible:outline-offset-2; header/view-tabs.tsx liệt kê 5 chế độ xem agenda/day/week/month/year bằng icon.
- Tổ chức theo tính năng: contexts/ (calendar, dnd), dialogs/ (thêm/sửa/xóa/chi tiết), dnd/ (draggable, resizable), skeletons/ cho từng view, schemas.ts kiểm dữ liệu.

**Học được:**

- Gán màu sự kiện qua cva + bảng COLORS thay vì chuỗi class rải rác; mỗi màu có biến thể dark.
- Giới hạn số mục hiển thị trong ô lịch và có đường 'xem thêm' mở danh sách.
- Mỗi view có skeleton riêng; kéo thả và đổi kích thước tách thành module dnd/.
- Chuyển chế độ xem bằng Tabs với icon, trạng thái nằm ở context.

**Cách áp dụng:** Đọc src/features/calendar/views/month-view/day-cell.tsx, event-block.tsx và header/view-tabs.tsx; lấy khuôn cva-màu và cấu trúc thư mục cho trang lịch đặt hẹn trong marketplace dịch vụ.

**Tránh/giới hạn:** Không sao chép ảnh src/assets/hero.png hay dữ liệu mock (mocks.ts). License MIT (LICENSE, Copyright 2025 Jeraidi Yassir) cần giữ thông báo bản quyền; nhiều chuỗi class dài lặp lại, không phải hệ token riêng; chỉ đọc mã, chưa kiểm khả năng truy cập bàn phím của kéo thả. Là app minh họa lịch, không có luồng thanh toán/đặt chỗ.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `src/app/globals.css`, `src/features/calendar/views/month-view/day-cell.tsx`, `src/features/calendar/views/week-and-day-view/event-block.tsx`, `src/features/calendar/header/view-tabs.tsx`, `src/features/calendar/constants.ts`.

Nguồn ghim: [src/app/globals.css](<https://github.com/yassir-jeraidi/full-calendar/blob/bd8eba932e4ec359353ec1f0cd9ec8daa9de16b1/src/app/globals.css>), [src/features/calendar/views/month-view/day-cell.tsx](<https://github.com/yassir-jeraidi/full-calendar/blob/bd8eba932e4ec359353ec1f0cd9ec8daa9de16b1/src/features/calendar/views/month-view/day-cell.tsx>), [src/features/calendar/views/week-and-day-view/event-block.tsx](<https://github.com/yassir-jeraidi/full-calendar/blob/bd8eba932e4ec359353ec1f0cd9ec8daa9de16b1/src/features/calendar/views/week-and-day-view/event-block.tsx>), [src/features/calendar/header/view-tabs.tsx](<https://github.com/yassir-jeraidi/full-calendar/blob/bd8eba932e4ec359353ec1f0cd9ec8daa9de16b1/src/features/calendar/header/view-tabs.tsx>).
