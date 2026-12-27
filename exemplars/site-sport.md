<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Thể thao, fitness (2 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Fitnesszone: website phòng gym React + Tailwind ba ngôn ngữ (Anh, Pháp, Ả Rập RTL) có sáng/tối (7/10)

**Là khuôn chuẩn cho:** khuôn trang một trang cho phòng tập: chương trình, võ thuật, huấn luyện viên, bảng giá, đặt lịch, FAQ, kèm i18n và đảo chiều RTL

[liên kết](https://github.com/Jones-6199/Fitnesszone) · `Jones-6199/Fitnesszone` · license: MIT · ★ 113 (2026-12-18) · đọc mã tại `d678bddd`

**Vì sao hay:**

- src/pages/Home.jsx ghép 16 section (Hero, SocialProof, About, WhyChoose, Programs, CombatSports, InteractiveSection, Therapy, Pricing, Coaches, Owner, Transformations, ChallengesAwards, Testimonials, FAQ, Booking) và chuyển trang mờ theo i18n.language.
- src/i18n.js nạp en/ar/fr từ src/locales, tự phát hiện ngôn ngữ, và khi đổi ngôn ngữ cập nhật document.documentElement.dir và lang (RTL cho tiếng Ả Rập); ar.json dài 525 dòng, nội dung section lấy qua t() kể cả mảng (returnObjects).
- ThemeContext.jsx mặc định tối "cinematic" và bật/tắt lớp dark; tailwind.config.js khai báo darkMode class, màu brand #05B0C0 (3 sắc độ), nền sáng/tối và keyframes fadeIn/slideUp/scaleIn.
- App.jsx dùng Lenis để cuộn mượt (hủy khi unmount), có ScrollToTopOnRoute và các trang PrivacyPolicy/TermsOfService riêng.

**Học được:**

- Với thị trường đa ngôn ngữ, gắn dir/lang vào thẻ gốc ngay trong trình nghe languageChanged.
- Tách chữ ra locales và để component chỉ gọi t() giúp thêm ngôn ngữ không đụng JSX.
- Mỗi mục kinh doanh của phòng tập (chương trình, giá, HLV, kết quả, FAQ, đặt lịch) là một section riêng nên dễ bật/tắt.
- Khai báo token thương hiệu và hoạt ảnh trong tailwind.config.js thay vì class rời rạc.

**Cách áp dụng:** Đọc src/i18n.js, src/pages/Home.jsx, src/components/sections/Programs.jsx và tailwind.config.js. Dùng khung section + i18n RTL cho gym, câu lạc bộ võ, studio yoga hoặc huấn luyện viên cá nhân.

**Tránh/giới hạn:** Một số ảnh biểu tượng trong Programs.jsx là liên kết trực tiếp tới Google thumbnail, vectorstock, freepik, dreamstime: ảnh có bản quyền bên thứ ba, không sao chép, phải thay ảnh. README còn là bản mẫu Vite chưa mô tả dự án; nội dung bảng giá, HLV và lời chứng thực là dữ liệu mẫu cần viết lại. Chưa thấy test.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENCE`, `README.md`, `src/App.jsx`, `src/context/ThemeContext.jsx`, `src/i18n.js`, `tailwind.config.js`, `src/pages/Home.jsx`, `src/components/sections/Programs.jsx`, `src/components/sections/Booking.jsx`, `src/locales/ar.json`.

Nguồn ghim: [src/i18n.js](<https://github.com/Jones-6199/Fitnesszone/blob/d678bddddc61d4d558a334f55e8c4c5ab2ab59b4/src/i18n.js>), [src/pages/Home.jsx](<https://github.com/Jones-6199/Fitnesszone/blob/d678bddddc61d4d558a334f55e8c4c5ab2ab59b4/src/pages/Home.jsx>), [src/context/ThemeContext.jsx](<https://github.com/Jones-6199/Fitnesszone/blob/d678bddddc61d4d558a334f55e8c4c5ab2ab59b4/src/context/ThemeContext.jsx>), [tailwind.config.js](<https://github.com/Jones-6199/Fitnesszone/blob/d678bddddc61d4d558a334f55e8c4c5ab2ab59b4/tailwind.config.js>).

## Fitlife: landing phòng tập HTML/CSS/JS thuần với palette cam trên nền tối (5/10)

**Là khuôn chuẩn cho:** khuôn landing phòng gym/lớp tập: hero, giới thiệu, video, danh mục lớp học, blog, chân trang

[liên kết](https://github.com/codewithsadee/fitlife) · `codewithsadee/fitlife` · license: Không có LICENSE (mặc định bảo lưu mọi quyền) · ★ 169 (2026-12-18) · đọc mã tại `227353d4`

**Vì sao hay:**

- index.html chia section có id và aria-label (hero, about, video, class, blog); ảnh có width/height, loading="lazy", ảnh trang trí đánh aria-hidden="true", nút menu có aria-label.
- style.css dùng :root với màu coquelicot cam (hsl(12,98%,52%)), rich-black, font Catamaran/Rubik, --section-padding 80px, easing --cubic-in/--cubic-out; keyframes rotate360, move, moveUp, pulse.
- Các biến tạm theo thành phần (ví dụ nút dùng --color rồi :is(:hover, :focus) đổi --color) giúp một lớp .btn-link dùng được trên nền sáng lẫn tối.
- script.js 54 dòng: bật/tắt navbar qua data-navbar/data-nav-toggler và kích hoạt header/nút lên đầu trang sau khi cuộn; style-guide.md liệt kê font, icon và bảng màu.

**Học được:**

- Dùng biến tạm cục bộ (--color) cho trạng thái hover thay vì viết lại từng cặp màu.
- Gắn aria-label cho section và aria-hidden cho ảnh trang trí ngay trong HTML.
- Đưa style-guide.md vào repo để người nhận biết font, màu, icon chuẩn.

**Cách áp dụng:** Đọc assets/css/style.css (:root, #CLASS) và index.html. Dùng cho landing phòng gym, lớp yoga/fitness nhỏ cần trang tĩnh nhanh.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách tổ chức, không sao chép mã, nội dung hay asset. Ảnh lớp học, HLV và bài blog là nội dung mẫu của tác giả. Trang tĩnh, không có biểu mẫu đăng ký lớp hay lịch học thật.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `style-guide.md`, `index.html`, `assets/css/style.css`, `assets/js/script.js`.

Nguồn ghim: [index.html](<https://github.com/codewithsadee/fitlife/blob/227353d45ab04e4f7c90fb4a505121b56a8a475f/index.html>), [assets/css/style.css](<https://github.com/codewithsadee/fitlife/blob/227353d45ab04e4f7c90fb4a505121b56a8a475f/assets/css/style.css>), [assets/js/script.js](<https://github.com/codewithsadee/fitlife/blob/227353d45ab04e4f7c90fb4a505121b56a8a475f/assets/js/script.js>), [style-guide.md](<https://github.com/codewithsadee/fitlife/blob/227353d45ab04e4f7c90fb4a505121b56a8a475f/style-guide.md>).
