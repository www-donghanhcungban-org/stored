<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Văn hoá, bảo tàng, thư viện (1 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## WebMuseum: bảo tàng số cuộn dọc về lịch sử Internet, tối giản kiểu bảo tàng tối màu (8/10)

**Là khuôn chuẩn cho:** khuôn bảo tàng/triển lãm số kể chuyện theo chương: mỗi chương là một khu trưng bày có nhãn, năm, tiêu đề, lời dẫn; có mục nguồn trích dẫn và điều khiển chuyển động

[liên kết](https://github.com/DMS-Menula/WebMuseum) · `DMS-Menula/WebMuseum` · license: MIT · ★ 74 (2026-12-18) · đọc mã tại `b1d4c9a3`

**Vì sao hay:**

- src/App.jsx ghép trang từ các section theo thứ tự chương (Hero, Beginning, InternetOrigins, BirthOfWeb, BrowserEra, SocialWeb, MobileEra, ModernWeb, Timeline, FutureWeb) cùng Preloader, ProgressBar, Navbar, Cursor, EraExplorer, AboutPanel; có skip-link 'Skip to main content' và lớp grain phủ trang.
- src/components/Chapter.jsx là khung chung cho mọi chương: nhãn kiểu bảo tàng (num, kicker, years), tiêu đề lớn, lời dẫn, tham số tone='paper' đổi sang giao diện giấy lưu trữ; đăng ký ScrollTrigger để báo chương đang xem cho thanh điều hướng.
- src/index.css khai báo token trong @theme của Tailwind (ink #101010, paper #f5f5f0, parchment, accent #d8ff3e, phông Space Grotesk/Inter/JetBrains Mono, ease-expo) và nhận diện 'dark-museum' điện ảnh; có :focus-visible rõ và nhánh prefers-reduced-motion.
- src/hooks/useMotionPreference.js lưu chế độ chuyển động auto/reduced/full vào localStorage (có try/catch) qua useSyncExternalStore, theo dõi matchMedia; App.jsx tắt cuộn mượt khi giảm chuyển động.
- src/data/chapters.js và src/data/sources.js tách dữ liệu khỏi giao diện: sổ chương dùng cho navbar, EraExplorer, timeline, footer; mỗi nguồn có id, tiêu đề, nhà xuất bản, URL, ghi chú 'mọi khẳng định lịch sử đều truy về mục này'.

**Học được:**

- Dùng một component Chapter làm khung cho mọi khu trưng bày để nhãn, năm, tiêu đề, lời dẫn nhất quán.
- Đặt sổ chương (chapters.js) làm nguồn duy nhất cho thanh điều hướng, timeline và footer.
- Cho khách bật/tắt chuyển động, lưu lựa chọn, tôn trọng prefers-reduced-motion toàn trang.
- Giữ danh mục nguồn trích dẫn có kiểm chứng riêng, hợp với tinh thần bảo tàng/thư viện.

**Cách áp dụng:** Đọc src/App.jsx, src/components/Chapter.jsx, src/index.css, src/hooks/useMotionPreference.js, src/data/chapters.js. Áp cho bảo tàng nhỏ, triển lãm trực tuyến, trang lưu trữ di sản hoặc thư viện số kể theo trục thời gian.

**Tránh/giới hạn:** Nội dung văn bản, câu chuyện lịch sử Internet và hình ảnh là của dự án; không sao chép nguyên văn, chỉ lấy khung và token. Dùng GSAP + ScrollTrigger + thư viện motion + cảnh three/ + cuộn mượt nên nặng, cần đo hiệu năng trên máy yếu. Chưa mở các section từng chương và cảnh three/.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `src/App.jsx`, `src/components/Chapter.jsx`, `src/index.css`, `src/hooks/useMotionPreference.js`, `src/data/chapters.js`, `src/data/sources.js`.

Nguồn ghim: [src/App.jsx](<https://github.com/DMS-Menula/WebMuseum/blob/b1d4c9a30d4e4a82d0584906a1629768eb583058/src/App.jsx>), [src/components/Chapter.jsx](<https://github.com/DMS-Menula/WebMuseum/blob/b1d4c9a30d4e4a82d0584906a1629768eb583058/src/components/Chapter.jsx>), [src/index.css](<https://github.com/DMS-Menula/WebMuseum/blob/b1d4c9a30d4e4a82d0584906a1629768eb583058/src/index.css>), [src/hooks/useMotionPreference.js](<https://github.com/DMS-Menula/WebMuseum/blob/b1d4c9a30d4e4a82d0584906a1629768eb583058/src/hooks/useMotionPreference.js>), [src/data/chapters.js](<https://github.com/DMS-Menula/WebMuseum/blob/b1d4c9a30d4e4a82d0584906a1629768eb583058/src/data/chapters.js>), [src/data/sources.js](<https://github.com/DMS-Menula/WebMuseum/blob/b1d4c9a30d4e4a82d0584906a1629768eb583058/src/data/sources.js>).
