<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Sự kiện, hội nghị, giải trí (3 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## jekyll-theme-conference: theme Jekyll cho hội nghị nhiều ngày có chương trình, đường "bây giờ", PWA và kiểm a11y (7/10)

**Là khuôn chuẩn cho:** khuôn website hội nghị dữ liệu-là-tệp: chương trình nhiều ngày/phòng, bài nói, diễn giả, bản đồ, phát trực tiếp, offline PWA, chế độ tối

[liên kết](https://github.com/DigitaleGesellschaft/jekyll-theme-conference) · `DigitaleGesellschaft/jekyll-theme-conference` · license: MIT · ★ 95 (2026-12-18) · đọc mã tại `64752b3e`

**Vì sao hay:**

- README liệt kê chương trình nhiều ngày, bài nói, diễn giả, bản đồ, chỉ báo thời gian thực, video, PWA ngoại tuyến và chế độ tối tự động; bài nói/diễn giả/phòng là các collection, lịch khai báo trong \_data/program.yml (days > rooms > talks với time\_start/time\_end).
- \_layouts/program.html nhận số ngày để đổi bố cục (nhiều ngày thì có nav-pills tab, ngày nhãn aria-label), thêm biểu tượng theo track ngoài màu để người mù màu phân biệt được.
- \_js/modules/nowline.js tính vị trí đường "bây giờ" bằng linePosition(times, end, now) trả null ngoài khoảng, dùng findLastIndex, chạy lại mỗi phút, giới hạn ngủ MAX\_SLEEP\_SECONDS 3600 vì timer trôi khi máy ngủ; darkmode.js theo prefers-color-scheme đặt data-bs-theme.
- \_includes/schema\_talk.html sinh JSON-LD Event cho từng bài nói với mốc giờ theo múi giờ site và thời lượng ISO 8601; test/e2e/a11y.spec.js chạy axe (wcag2a/aa, 21aa, 22aa) trên 11 trang ở cả sáng/tối, có kiểm vùng chạm tối thiểu 24px.

**Học được:**

- Coi lịch hội nghị là dữ liệu (YAML) rồi dựng trang, bài nói, JSON-LD từ cùng một nguồn.
- Thêm kiểm axe tự động cho cả hai chế độ màu vào e2e ngay từ đầu.
- Tách hàm tính vị trí đường thời gian thành hàm thuần có thể kiểm thử.
- Phân biệt track bằng biểu tượng chứ không chỉ bằng màu.

**Cách áp dụng:** Đọc \_data/program.yml, \_layouts/program.html, \_js/modules/nowline.js và test/e2e/a11y.spec.js. Dùng cho hội nghị, hội thảo, lễ hội nhiều sân khấu hay chương trình sự kiện cần lịch rõ ràng và truy cập tốt.

**Tránh/giới hạn:** Theme gắn với Jekyll/Bootstrap 5 và quy trình nhập từ pretalx (README dài ~1400 dòng, cần đọc kỹ cấu hình). Tên, logo, nội dung của Winterkongress/Digitale Gesellschaft là của tổ chức nên không sao chép; CLAUDE.md trong repo là chỉ dẫn riêng của dự án, không áp dụng cho dự án khác.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE.md`, `README.md`, `_config.yml`, `_data/program.yml`, `_layouts/program.html`, `_js/modules/nowline.js`, `_js/modules/darkmode.js`, `_includes/schema_talk.html`, `test/e2e/a11y.spec.js`.

Nguồn ghim: [\_data/program.yml](<https://github.com/DigitaleGesellschaft/jekyll-theme-conference/blob/64752b3ea9a0cdcd0fcdea0bd71607f827494f0b/_data/program.yml>), [\_layouts/program.html](<https://github.com/DigitaleGesellschaft/jekyll-theme-conference/blob/64752b3ea9a0cdcd0fcdea0bd71607f827494f0b/_layouts/program.html>), [\_js/modules/nowline.js](<https://github.com/DigitaleGesellschaft/jekyll-theme-conference/blob/64752b3ea9a0cdcd0fcdea0bd71607f827494f0b/_js/modules/nowline.js>), [\_includes/schema\_talk.html](<https://github.com/DigitaleGesellschaft/jekyll-theme-conference/blob/64752b3ea9a0cdcd0fcdea0bd71607f827494f0b/_includes/schema_talk.html>), [test/e2e/a11y.spec.js](<https://github.com/DigitaleGesellschaft/jekyll-theme-conference/blob/64752b3ea9a0cdcd0fcdea0bd71607f827494f0b/test/e2e/a11y.spec.js>), [LICENSE.md](<https://github.com/DigitaleGesellschaft/jekyll-theme-conference/blob/64752b3ea9a0cdcd0fcdea0bd71607f827494f0b/LICENSE.md>).

## miduConf: website hội nghị Next.js với đếm ngược, diễn giả hiệu ứng dithering và nền 3D (6/10)

**Là khuôn chuẩn cho:** khuôn website hội nghị lập trình kiểu "launch page": đếm ngược theo múi giờ người xem, danh sách diễn giả, nhà tài trợ chạy marquee, cảnh 3D

[liên kết](https://github.com/midudev/miduconf-website) · `midudev/miduconf-website` · license: Không có LICENSE (mặc định bảo lưu mọi quyền) · ★ 606 (2026-12-18) · đọc mã tại `b6341680`

**Vì sao hay:**

- src/config/conference.ts giữ một CONFERENCE\_DATE có offset (+02:00) và định dạng ngày theo múi giờ trình duyệt qua date-fns-tz, mặc định Europe/Madrid khi chạy phía server; nhãn múi giờ lấy từ Intl.DateTimeFormat.
- Countdown.tsx dùng hook useRemainingTime (ngày/giờ/phút/giây, alwaysPositive để không âm, padStart 2 chữ số, cờ countdownEnded) cộng đồng hồ SVG quay bằng gsap elastic.
- Speaker.tsx vẽ ảnh diễn giả trên canvas với ma trận Bayer 4x4 và các mức pixel 0.07 đến 1 kích hoạt bằng gsap ScrollTrigger; components/experience có DitheringEffect, MiduLogo3D và fragment.glsl cho cảnh 3D.
- components/magicui/Marquee.tsx (pauseOnHover, đảo chiều, kích thước large) cho băng nhà tài trợ; có sitemap.xml, robots.txt, site.webmanifest, tích hợp đăng nhập Supabase/GitHub và hook use-twitch-online.

**Học được:**

- Khai báo ngày sự kiện một chỗ có offset rõ ràng và dựng mọi định dạng từ đó.
- Giữ đếm ngược là hook thuần (không âm, đệm số 0, cờ kết thúc) tách khỏi phần hiển thị.
- Biến ảnh diễn giả thành điểm nhấn bằng hiệu ứng canvas gắn vào cuộn thay vì ảnh tĩnh.

**Cách áp dụng:** Đọc src/config/conference.ts, src/hooks/useRemainingTime.ts, src/components/Countdown.tsx và Speaker.tsx. Dùng cho trang hội nghị, ngày ra mắt, lễ hội cần đếm ngược và nhấn mạnh diễn giả.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách tổ chức, không sao chép mã, nội dung hay asset. useRemainingTime tính theo toLocaleString("en-US") nên dễ lệch múi giờ, nên tự viết lại bằng mốc UTC. Repo có tệp .env được commit (không mở, không dùng) và README còn ghi ngày 2024; tên, logo miduConf, ảnh diễn giả và nhà tài trợ thuộc chủ sở hữu.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `src/config/conference.ts`, `src/hooks/useRemainingTime.ts`, `src/components/Countdown.tsx`, `src/components/Speaker.tsx`, `src/components/magicui/Marquee.tsx`.

Nguồn ghim: [src/config/conference.ts](<https://github.com/midudev/miduconf-website/blob/b6341680cbae0aa3fa6c68b00f19c1c164682bb0/src/config/conference.ts>), [src/hooks/useRemainingTime.ts](<https://github.com/midudev/miduconf-website/blob/b6341680cbae0aa3fa6c68b00f19c1c164682bb0/src/hooks/useRemainingTime.ts>), [src/components/Countdown.tsx](<https://github.com/midudev/miduconf-website/blob/b6341680cbae0aa3fa6c68b00f19c1c164682bb0/src/components/Countdown.tsx>), [src/components/Speaker.tsx](<https://github.com/midudev/miduconf-website/blob/b6341680cbae0aa3fa6c68b00f19c1c164682bb0/src/components/Speaker.tsx>).

## Hackathon-website-template: trang hackathon React với lịch sự kiện, giải thưởng, nhà tài trợ, FAQ (6/10)

**Là khuôn chuẩn cho:** khuôn website hackathon cấu hình bằng một module dữ liệu: hero gõ chữ, giới thiệu, lịch, giải thưởng, tài trợ, ban giám khảo, đội ngũ, FAQ

[liên kết](https://github.com/Abusayid693/Hackathon-website-template) · `Abusayid693/Hackathon-website-template` · license: MIT · ★ 120 (2026-12-18) · đọc mã tại `d9638d18`

**Vì sao hay:**

- src/Module/General.tsx gom toàn bộ nội dung: TOP\_SECTION (tiêu đề, hiệu ứng gõ chữ, mô tả, liên kết biểu mẫu), SOCIALS, MIDDLE\_SECTION, Prizeinfo, sponsorLogos, TeamInfo, JudgesInfo, frequentlyAskedQuestions, schedule; README dặn "chỉ sửa General" để có trang của mình.
- src/containers/Home/HomePage.jsx ghép các component About, Accordion, Landing, Prizes, Sponsors, Team, Socials, Footer và lịch; lưới nhà tài trợ dựng bằng react-bootstrap Row/Col (sm 12, md 6, lg 4).
- Lịch tự dựng: containers/calender/index.tsx nạp schedule, reducers/calender.reducer.ts xử lý UPDATE\_CALENDER\_VIEW, SHOW\_EVENTS\_FOR\_SELECTED\_DATE, MONTH\_FORWARD/BACKWARD kể cả vòng năm (tháng 12 sang 1, năm +1).
- Có pre-commit/pre-push husky, prettier, workflow node.js.yml và pr-preview.yml, hook useMedia cho responsive.

**Học được:**

- Đặt nội dung sự kiện (ngày, giải, tài trợ, FAQ) trong một module dữ liệu để người tổ chức chỉ sửa một chỗ.
- Tách reducer cho lịch để xử lý ca biên tháng/năm có kiểm chứng được.
- Dùng preview theo PR để người tổ chức xem trước thay đổi nội dung.

**Cách áp dụng:** Đọc src/Module/General.tsx, src/containers/Home/HomePage.jsx và src/reducers/calender.reducer.ts. Dùng mô hình "một module nội dung + section" cho hackathon, hội thảo, ngày hội cộng đồng, buổi ra mắt.

**Tránh/giới hạn:** Công nghệ cũ (React 17, CRA, node-sass, bootstrap 4) cần nâng cấp trước khi dùng; General.tsx chứa liên kết biểu mẫu, mạng xã hội và logo nhà tài trợ của Limbo Hacks nên không sao chép nội dung, logo, tên. Nhiều tệp trộn .jsx/.tsx/.js; mới có App.test.js.

Điểm: nổi tiếng 0/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `README.md`, `package.json`, `src/index.js`, `src/Module/General.tsx`, `src/containers/Home/HomePage.jsx`, `src/containers/calender/index.tsx`, `src/reducers/calender.reducer.ts`, `src/components/Landing/index.jsx`, `src/components/Prizes/index.jsx`, `src/components/Sponsors/sponsors.jsx`.

Nguồn ghim: [src/Module/General.tsx](<https://github.com/Abusayid693/Hackathon-website-template/blob/d9638d18425fed47b462a486ec815d9f2540afa1/src/Module/General.tsx>), [src/containers/Home/HomePage.jsx](<https://github.com/Abusayid693/Hackathon-website-template/blob/d9638d18425fed47b462a486ec815d9f2540afa1/src/containers/Home/HomePage.jsx>), [src/reducers/calender.reducer.ts](<https://github.com/Abusayid693/Hackathon-website-template/blob/d9638d18425fed47b462a486ec815d9f2540afa1/src/reducers/calender.reducer.ts>), [LICENSE](<https://github.com/Abusayid693/Hackathon-website-template/blob/d9638d18425fed47b462a486ec815d9f2540afa1/LICENSE>).
