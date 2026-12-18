<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Sàn giao dịch, đặt lịch, cộng đồng (5 mẫu)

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
