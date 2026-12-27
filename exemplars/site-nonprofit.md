<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Phi lợi nhuận, tổ chức, cộng đồng (3 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Podkrepi.bg: nền tảng quyên góp mã nguồn mở bằng Next.js và MUI (8/10)

**Là khuôn chuẩn cho:** khuôn nền tảng gây quỹ cho tổ chức phi lợi nhuận: thẻ chiến dịch có thanh tiến độ, trạng thái chiến dịch, biểu đồ thống kê quyên góp, chi tiêu công khai

[liên kết](https://github.com/podkrepi-bg/frontend) · `podkrepi-bg/frontend` · license: MIT · ★ 191 (2026-12-18) · đọc mã tại `4d8bcfc1`

**Vì sao hay:**

- src/components/client/campaigns/ gồm CampaignCard, CampaignProgress, CampaignInfo, CampaignDonations, CampaignPublicExpensesChart, CampaignStatistics/\*: chiến dịch tách thành nhiều khối nhỏ.
- CampaignCard.tsx tính số tiền đạt/mục tiêu, phần trăm, map CampaignState (active, paused, complete, partially\_financed) sang icon qua bảng tra, ảnh qua helper campaignListPictureUrl, tiền qua moneyPublic.
- src/common/theme.ts khai báo bảng màu (blue/yellow/gray), bo góc, shadow, gradient riêng của site vào createTheme MUI và dùng font Commissioner/Montserrat có subset cyrillic.
- Trang tổ chức ở src/pages/ (about, about-project, faq...) cùng nhóm components/client/ (donation-flow, support-form, faq, layout).

**Học được:**

- Tách logic hiển thị chiến dịch: tiến độ, trạng thái, chi tiêu công khai là component riêng.
- Minh bạch tài chính (chi tiêu công khai, thống kê theo giờ/ngày) là một phần giao diện.
- Tập trung màu, bo góc, bóng, gradient trong một theme.
- Dùng enum trạng thái và bảng tra icon thay vì if lồng nhau.

**Cách áp dụng:** Đọc src/components/client/campaigns/CampaignCard/CampaignCard.tsx, CampaignProgress.tsx và src/common/theme.ts. Dùng cho trang quyên góp, gây quỹ, tổ chức từ thiện có nhiều chiến dịch.

**Tránh/giới hạn:** Theo LICENSE MIT được dùng lại mã; không sao chép logo/tên Podkrepi.bg (tên và logo của Дарителска Платформа), ảnh chiến dịch và văn bản pháp lý. Cần backend API riêng và luồng thanh toán/pháp lý của từng nước.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `README.md`, `src/common/theme.ts`, `src/components/client/campaigns/CampaignCard/CampaignCard.tsx`, `src/components/client/campaigns/CampaignProgress.tsx`.

Nguồn ghim: [src/common/theme.ts](<https://github.com/podkrepi-bg/frontend/blob/4d8bcfc19edb12da7c49a5dff229ff35f25fcd38/src/common/theme.ts>), [src/components/client/campaigns/CampaignCard/CampaignCard.tsx](<https://github.com/podkrepi-bg/frontend/blob/4d8bcfc19edb12da7c49a5dff229ff35f25fcd38/src/components/client/campaigns/CampaignCard/CampaignCard.tsx>), [src/components/client/campaigns/CampaignProgress.tsx](<https://github.com/podkrepi-bg/frontend/blob/4d8bcfc19edb12da7c49a5dff229ff35f25fcd38/src/components/client/campaigns/CampaignProgress.tsx>).

## Hack for LA: website tổ chức tình nguyện công nghệ vì cộng đồng, dựng bằng Jekyll (7/10)

**Là khuôn chuẩn cho:** khuôn website tổ chức phi lợi nhuận: hero kêu gọi, trang dự án, quyên góp, nhà tài trợ, đối tác, số liệu tác động, hướng dẫn, design system công khai

[liên kết](https://github.com/hackforla/website) · `hackforla/website` · license: GPL-2.0 (LICENSE.txt, GNU General Public License v2) · ★ 365 (2026-12-18) · đọc mã tại `bf9088bb`

**Vì sao hay:**

- \_includes/about-page/ tách từng thẻ (donations, sponsors, partners, metrics, accomplishments, sustainability, executive-letter, our-locations) để trang Giới thiệu ghép lại.
- \_includes/hero.html: tiêu đề kêu gọi và câu mô tả ngắn, nhấn mạnh làm việc từ xa và ai cũng tham gia được; \_includes/donation/ có donate-gif-text, donation-circles, in-kind.
- \_config.yml khai báo collections projects, guide-pages, design-system, program-areas, redirections và defaults layout theo thư mục; \_layouts/default.html có skip link cho trợ năng.
- Design system công khai: \_design-system/ (components/button.md, page-card.md, styles/colors.md) dựa trên \_includes/design-system-page/examples/ và \_sass/variables/\_colors.scss.

**Học được:**

- Nội dung tổ chức (dự án, hướng dẫn, lĩnh vực) là collection Jekyll có layout theo thư mục.
- Trang giới thiệu ghép từ các thẻ include, thêm thẻ không đụng trang khác.
- Quyên góp và kêu gọi tình nguyện đặt ngay ở hero và nhóm include riêng.
- Có design system ghi ví dụ thật cho button và page-card để cộng tác viên thống nhất giao diện.

**Cách áp dụng:** Đọc \_config.yml, \_includes/hero.html, \_includes/about-page/about-card-donations.html và \_sass/variables/\_colors.scss. Dùng cho website tổ chức tình nguyện, hội, quỹ cộng đồng có nhiều dự án và nhà tài trợ.

**Tránh/giới hạn:** GPL-2.0 là copyleft: dùng lại mã phải giữ GPL; không sao chép logo, tên Hack for LA, ảnh người, số liệu tác động và nội dung nhà tài trợ. Repo lớn (khoảng 140 MB) nên chỉ đọc phần layout/include/sass.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `LICENSE.txt`, `_config.yml`, `_layouts/default.html`, `_includes/hero.html`, `_includes/about-page/about-card-donations.html`, `_sass/variables/_colors.scss`, `_design-system/components/page-card.md`.

Nguồn ghim: [\_config.yml](<https://github.com/hackforla/website/blob/bf9088bbeebc495989109e0bb1f15975bc80f45d/_config.yml>), [\_layouts/default.html](<https://github.com/hackforla/website/blob/bf9088bbeebc495989109e0bb1f15975bc80f45d/_layouts/default.html>), [\_includes/hero.html](<https://github.com/hackforla/website/blob/bf9088bbeebc495989109e0bb1f15975bc80f45d/_includes/hero.html>), [\_includes/about-page/about-card-donations.html](<https://github.com/hackforla/website/blob/bf9088bbeebc495989109e0bb1f15975bc80f45d/_includes/about-page/about-card-donations.html>), [\_sass/variables/\_colors.scss](<https://github.com/hackforla/website/blob/bf9088bbeebc495989109e0bb1f15975bc80f45d/_sass/variables/_colors.scss>), [\_design-system/components/page-card.md](<https://github.com/hackforla/website/blob/bf9088bbeebc495989109e0bb1f15975bc80f45d/_design-system/components/page-card.md>).

## Help a Family (Margarita Humanitarian Foundation): trang kêu gọi giúp gia đình khó khăn bằng Next.js (7/10)

**Là khuôn chuẩn cho:** khuôn trang tổ chức nhân đạo: hero kêu gọi, hàng thẻ hoạt động cuộn ngang (bữa ăn, bộ vệ sinh, phòng khám), form quyên góp Stripe, sáng/tối

[liên kết](https://github.com/margaritahumanitarian/helpafamily) · `margaritahumanitarian/helpafamily` · license: AGPL-3.0 (LICENSE, GNU Affero General Public License v3) · ★ 65 (2026-12-18) · đọc mã tại `6c4ef75c`

**Vì sao hay:**

- components/ có mỗi hoạt động một Card riêng (HotMealDayCard, HygieneKitsCard, HumanitarianClinicCard...) cùng component Card chung nhận ảnh, tiêu đề, đoạn văn, hành động, chi phí.
- components/CardsLayout.js bọc các thẻ thành hàng cuộn ngang với nút trái/phải ẩn khi hết mục (hook usePosition) và nền SVG.
- components/HeroSection.js: ảnh nền phủ lớp lọc, tiêu đề lớn 'Help Families in Need' kèm MainDonationForm ngay trong hero.
- components/ThemeContext.js giữ chế độ sáng/tối bằng class Tailwind và localStorage; pages/ có create-stripe-session API, give-devices, give-your-time, in-kind.

**Học được:**

- Mỗi hoạt động từ thiện là một thẻ có chi phí và nút hành động rõ.
- Form quyên góp đặt ngay ở hero.
- Có test snapshot cho Card và test cho form quyên góp.
- Chế độ sáng/tối qua context giữ trong localStorage.

**Cách áp dụng:** Đọc components/HeroSection.js, components/Card/index.js, components/CardsLayout.js và components/ThemeContext.js. Dùng cho trang quyên góp của quỹ nhân đạo hoặc tổ chức tình nguyện nhỏ.

**Tránh/giới hạn:** AGPL-3.0 là copyleft mạnh (kể cả khi chạy làm dịch vụ mạng): không sao chép logo Margarita Humanitarian Foundation, ảnh gia đình và văn bản gây quỹ; mã dùng lại phải mở nguồn theo AGPL. Luồng quyên góp dựa trên Stripe (pages/api/create-stripe-session.js).

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `LICENSE`, `README.md`, `components/HeroSection.js`, `components/Card/index.js`, `components/CardsLayout.js`, `components/ThemeContext.js`.

Nguồn ghim: [README.md](<https://github.com/margaritahumanitarian/helpafamily/blob/6c4ef75c8bc66795fb73f0b441a6d3c915f3f403/README.md>), [components/HeroSection.js](<https://github.com/margaritahumanitarian/helpafamily/blob/6c4ef75c8bc66795fb73f0b441a6d3c915f3f403/components/HeroSection.js>), [components/Card/index.js](<https://github.com/margaritahumanitarian/helpafamily/blob/6c4ef75c8bc66795fb73f0b441a6d3c915f3f403/components/Card/index.js>), [components/CardsLayout.js](<https://github.com/margaritahumanitarian/helpafamily/blob/6c4ef75c8bc66795fb73f0b441a6d3c915f3f403/components/CardsLayout.js>), [components/ThemeContext.js](<https://github.com/margaritahumanitarian/helpafamily/blob/6c4ef75c8bc66795fb73f0b441a6d3c915f3f403/components/ThemeContext.js>).
