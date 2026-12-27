<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Thú cưng, thú y (1 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## ARKA: landing phòng khám thú y Next.js kèm đặt lịch hẹn, trang quản trị xác nhận/từ chối và email giao dịch (8/10)

**Là khuôn chuẩn cho:** khuôn website phòng khám thú y kiêm salon grooming: trang giới thiệu (hero, về chúng tôi, dịch vụ, đội ngũ, chân trang có điện thoại/địa chỉ), đặt hẹn theo giờ mở cửa, quản trị lịch hẹn

[liên kết](https://github.com/pjborowiecki/ARKA-Veterinary-Clinic-Page-and-Appointment-Booking-System) · `pjborowiecki/ARKA-Veterinary-Clinic-Page-and-Appointment-Booking-System` · license: MIT (LICENSE, Copyright 2023, 2024 Piotr Borowiecki) · ★ 168 (2026-12-18) · đọc mã tại `3c352401`

**Vì sao hay:**

- src/app/(landing)/page.tsx lấy thông tin phòng khám từ DB rồi ghép HeroSection, AboutSection, ServicesSection, TeamSection và Footer, truyền địa chỉ/điện thoại xuống; hero có hai nút hành động (Umów wizytę, Nagłe Wypadki) và tiêu đề chuyển sắc xanh bằng bg-clip-text.
- src/data/services.ts khai báo từng dịch vụ (chirurgia, diagnostyka, salon groomerski, szpital) với danh sách gạch đầu dòng, và service-card.tsx hiển thị thành thẻ có icon băng dán, hover phóng 1.02.
- src/db/schema/index.ts có enum loại dịch vụ (weterynarz, salon fryzur), trạng thái đặt hẹn (niepotwierdzone, potwierdzone, anulowane, odrzucone) và trạng thái mở/đóng theo ngày; src/lib/booking.ts tính danh sách ngày nghỉ và khung giờ còn trống từ giờ làm việc và lịch đã đặt.
- src/validations/booking.ts kiểm biểu mẫu đặt hẹn bằng zod với thông báo lỗi tiếng Ba Lan; thư mục src/components/emails có sẵn mẫu email xác nhận, từ chối, huỷ và thông báo cho phòng khám.

**Học được:**

- Phòng khám thú y cần vừa giới thiệu dịch vụ vừa đặt hẹn: nút hành động chính và nút khẩn cấp ngay hero.
- Khung giờ hẹn nên tính từ giờ mở cửa và các lịch đã đặt, không cho chọn giờ trùng.
- Vòng đời lịch hẹn qua enum trạng thái và email giao dịch cho mỗi chuyển trạng thái.

**Cách áp dụng:** Đọc src/app/(landing)/page.tsx, src/components/sections/hero-section.tsx, src/data/services.ts, src/db/schema/index.ts và src/lib/booking.ts. Dùng cho phòng khám thú y, spa/grooming thú cưng hoặc dịch vụ hẹn giờ khác.

**Tránh/giới hạn:** README ghi dự án vẫn đang phát triển, bản demo chưa có liên kết. Văn bản, ảnh (navbar-and-hero-background), tên Arka và nội dung dịch vụ là tài sản khách hàng của tác giả, không sao chép; giao diện viết tiếng Ba Lan (nhãn enum cũng tiếng Ba Lan), cần dịch trước khi dùng. Cần Neon/Postgres, Resend và NextAuth nên chưa đọc phần đăng nhập.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `README.md`, `LICENSE`, `src/app/(landing)/page.tsx`, `src/components/sections/hero-section.tsx`, `src/data/services.ts`, `src/components/service-card.tsx`, `src/db/schema/index.ts`, `src/validations/booking.ts`, `src/lib/booking.ts`.

Nguồn ghim: [README.md](<https://github.com/pjborowiecki/ARKA-Veterinary-Clinic-Page-and-Appointment-Booking-System/blob/3c352401db7106b1f5dd62e8bfdb6283a2dcb817/README.md>), [src/app/(landing)/page.tsx](<https://github.com/pjborowiecki/ARKA-Veterinary-Clinic-Page-and-Appointment-Booking-System/blob/3c352401db7106b1f5dd62e8bfdb6283a2dcb817/src/app/(landing)/page.tsx>), [src/components/sections/hero-section.tsx](<https://github.com/pjborowiecki/ARKA-Veterinary-Clinic-Page-and-Appointment-Booking-System/blob/3c352401db7106b1f5dd62e8bfdb6283a2dcb817/src/components/sections/hero-section.tsx>), [src/data/services.ts](<https://github.com/pjborowiecki/ARKA-Veterinary-Clinic-Page-and-Appointment-Booking-System/blob/3c352401db7106b1f5dd62e8bfdb6283a2dcb817/src/data/services.ts>), [src/components/service-card.tsx](<https://github.com/pjborowiecki/ARKA-Veterinary-Clinic-Page-and-Appointment-Booking-System/blob/3c352401db7106b1f5dd62e8bfdb6283a2dcb817/src/components/service-card.tsx>), [src/db/schema/index.ts](<https://github.com/pjborowiecki/ARKA-Veterinary-Clinic-Page-and-Appointment-Booking-System/blob/3c352401db7106b1f5dd62e8bfdb6283a2dcb817/src/db/schema/index.ts>), [src/validations/booking.ts](<https://github.com/pjborowiecki/ARKA-Veterinary-Clinic-Page-and-Appointment-Booking-System/blob/3c352401db7106b1f5dd62e8bfdb6283a2dcb817/src/validations/booking.ts>), [src/lib/booking.ts](<https://github.com/pjborowiecki/ARKA-Veterinary-Clinic-Page-and-Appointment-Booking-System/blob/3c352401db7106b1f5dd62e8bfdb6283a2dcb817/src/lib/booking.ts>).
