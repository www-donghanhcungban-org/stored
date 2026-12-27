<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Trung tâm tiếng Anh, ngoại ngữ (1 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Lingo (sanidhyy): web học ngoại ngữ Next.js có trang marketing, lộ trình bài học, khoá học và cửa hàng (7/10)

**Là khuôn chuẩn cho:** khuôn nền tảng khoá học ngoại ngữ trực tuyến: trang giới thiệu có nút đăng ký, chọn khoá, lộ trình theo unit và bài, bài kiểm tra, bảng xếp hạng, gói trả phí

[liên kết](https://github.com/sanidhyy/duolingo-clone) · `sanidhyy/duolingo-clone` · license: MIT · ★ 749 (2026-12-18) · đọc mã tại `954feb1f`

**Vì sao hay:**

- app/(marketing)/page.tsx: hero hai cột (ảnh minh hoạ, một câu giá trị, hai nút 'Get Started' và 'I already have an account') đổi thành 'Continue Learning' khi đã đăng nhập; header.tsx và footer.tsx tách riêng, footer ẩn trên màn nhỏ.
- components/ui/button.tsx định nghĩa biến thể bằng cva: primary, secondary, danger, super, locked, sidebar; nút có viền dưới dày (border-b-4) và active:border-b-0 tạo cảm giác nhấn như phím vật lý.
- db/schema.ts (Drizzle, Postgres) mô hình hoá courses, units, lessons, challenges (enum SELECT/ASSIST), challengeOptions, challengeProgress, userProgress, userSubscription, có quan hệ và xoá cascade.
- app/(main)/learn/lesson-button.tsx tính vị trí lệch ngang theo chu kỳ 8 bài để tạo đường uốn lượn, vòng tiến độ bằng react-circular-progressbar, trạng thái khoá, hiện tại, hoàn thành; unit-banner.tsx là banner đơn vị với nút Continue.

**Học được:**

- Mô hình dữ liệu khoá học: khoá, unit, bài, câu hỏi, lựa chọn, tiến độ, gói đăng ký.
- Trang giới thiệu tối giản chỉ có một lời hứa và hai nút hành động.
- Bộ nút biến thể gom ở một chỗ bằng cva, có trạng thái khoá và hoàn thành.
- Lộ trình học dạng đường cong với vòng tiến độ.

**Cách áp dụng:** Đọc app/(marketing)/page.tsx, components/ui/button.tsx, db/schema.ts và app/(main)/learn/lesson-button.tsx. Dùng cho trung tâm tiếng Anh hoặc ngoại ngữ muốn có cổng học trực tuyến kèm trang giới thiệu.

**Tránh/giới hạn:** Đây là ứng dụng học tập phỏng Duolingo hơn là website giới thiệu trung tâm: thiếu học phí, lịch khai giảng, giáo viên, form đăng ký tư vấn. Bố cục, mascot và màu nhận diện gần thương hiệu Duolingo nên đổi hẳn nhận diện, không sao chép hình, tên Lingo hay ảnh. Cần tài khoản Clerk, Postgres và Stripe.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `app/(marketing)/page.tsx`, `app/(marketing)/header.tsx`, `app/(marketing)/footer.tsx`, `components/ui/button.tsx`, `db/schema.ts`, `app/(main)/learn/lesson-button.tsx`, `app/(main)/learn/unit-banner.tsx`, `app/globals.css`.

Nguồn ghim: [app/(marketing)/page.tsx](<https://github.com/sanidhyy/duolingo-clone/blob/954feb1f067d3920379898f6bdd90d0528a0cb54/app/(marketing)/page.tsx>), [components/ui/button.tsx](<https://github.com/sanidhyy/duolingo-clone/blob/954feb1f067d3920379898f6bdd90d0528a0cb54/components/ui/button.tsx>), [db/schema.ts](<https://github.com/sanidhyy/duolingo-clone/blob/954feb1f067d3920379898f6bdd90d0528a0cb54/db/schema.ts>), [app/(main)/learn/lesson-button.tsx](<https://github.com/sanidhyy/duolingo-clone/blob/954feb1f067d3920379898f6bdd90d0528a0cb54/app/(main)/learn/lesson-button.tsx>), [app/(main)/learn/unit-banner.tsx](<https://github.com/sanidhyy/duolingo-clone/blob/954feb1f067d3920379898f6bdd90d0528a0cb54/app/(main)/learn/unit-banner.tsx>).
