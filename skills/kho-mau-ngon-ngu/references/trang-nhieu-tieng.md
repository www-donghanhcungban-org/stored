# Trang nhiều thứ tiếng

Mỗi ngôn ngữ một URL riêng, mỗi URL tự nói nó là tiếng gì. Đổi ngôn ngữ chỉ bằng cookie thì Google và người nhận liên kết không thấy bản kia.

## URL và chọn ngôn ngữ

- Mặc định `/vi/`, `/en/` trên cùng tên miền. Tên miền riêng từng nước khi có pháp nhân hoặc đội riêng ở đó.
- Không tự chuyển hướng theo IP hay `Accept-Language` ở trang sâu. Gợi ý bằng một dòng, để người dùng chọn, nhớ lựa chọn.
- Nút đổi ngôn ngữ đưa tới **đúng trang đang xem**, tên viết bằng chính tiếng đó ("Tiếng Việt", "English"). Không dùng cờ: cờ là nước, không phải ngôn ngữ.
- `<html lang="vi">` khớp thân bài. Đoạn chen tiếng khác đặt `lang` riêng để trình đọc màn hình đổi giọng.

## hreflang

```html
<link rel="canonical" href="https://example.com/vi/gia">
<link rel="alternate" hreflang="vi" href="https://example.com/vi/gia">
<link rel="alternate" hreflang="en" href="https://example.com/en/pricing">
<link rel="alternate" hreflang="x-default" href="https://example.com/en/pricing">
```

1. Mỗi trang liệt kê **đủ** các bản, gồm chính nó, và các bản trỏ về nhau. Thiếu chiều ngược thì cặp đó bị bỏ.
2. Mọi URL trả 200, cho lập chỉ mục, và trùng từng ký tự với canonical của nó, kể cả dấu gạch chéo cuối.
3. Mã: ngôn ngữ trước, nước sau và tùy chọn. Đúng: `vi`, `en-GB`, `zh-Hant`, `pt-BR`. Sai: `vn`, `en-uk`, `jp`, `es-LA`, mã nước đứng một mình.
4. Khai ở **một** nơi: HTML, sitemap hoặc header. Hai nơi lệch nhau là tự gây mâu thuẫn.
5. Chỉ nối trang thật sự tương ứng. Bài chưa dịch thì không khai bản dịch, đừng trỏ về trang chủ.

Canonical: bản **dịch** luôn tự canonical. Chỉ khi hai vùng dùng **cùng** thứ tiếng và nội dung gần như trùng (`de-DE`, `de-AT`) mới cân nhắc chọn một bản chính. hreflang là gợi ý chọn bản để hiện, không tăng hạng.

Báo cáo International Targeting trong Search Console đã bỏ từ 2022; đừng hướng dẫn người dùng vào đó. Dùng URL Inspection và tự thu thập trang để soát.

Dịch máy hàng loạt cả nghìn trang rồi công khai không ai đọc có thể rơi vào chính sách "nội dung quy mô lớn". Dịch bằng máy không bị cấm; vấn đề là trang không giúp ai. Chuỗi giao diện không thuộc chuyện này.

## Chữ từ phải sang trái

1. `<html lang="ar" dir="rtl">` ở gốc; không gắn `dir` rải rác.
2. Thuộc tính logic thay trái phải: `margin-inline-start`, `padding-inline-end`, `inset-inline-start`, `text-align: start`. Tailwind: `ms-`, `me-`, `ps-`, `pe-`; vị trí dùng `inset-s-`, `inset-e-` từ bản 4.2, bản cũ hơn dùng `start-`, `end-`.
3. Lật: mũi tên tới lui, thụt lề, thanh tiến trình, biểu tượng gửi. **Không** lật: nút phát, đồng hồ, dấu tích, logo, ảnh, biểu đồ thời gian nếu quy ước ngành giữ trái sang phải.
4. Chữ trộn chiều: tên người dùng nhập đặt trong `<bdi>`; số có dấu như `+12%` trong `<bdi dir="ltr">`. Ô email, số điện thoại, mã đặt `dir="ltr"`.
5. Chữ Ả Rập: `letter-spacing: 0` vì giãn chữ làm đứt nét nối; cao dòng rộng hơn, khoảng 1,6–1,8 (theo unslop); không in nghiêng, không HOA.
6. Xác nhận bằng người đọc được tiếng đó. Bạn chỉ thấy bố cục, không thấy chữ sai.

## Test

Chạy cùng luồng chính với từng ngôn ngữ trong Playwright: `locale` và `timezoneId` đặt theo project, ảnh chuẩn riêng từng ngôn ngữ.

```ts
projects: [
  { name: "vi", use: { locale: "vi-VN", timezoneId: "Asia/Ho_Chi_Minh" } },
  { name: "ar", use: { locale: "ar-EG", timezoneId: "Africa/Cairo" } },
]
```

- Tìm phần tử bằng vai trò và chữ **lấy từ tệp dịch**, không chép chữ vào test.
- Ca bắt buộc: đổi ngôn ngữ rồi tải lại; vào thẳng URL ngôn ngữ kia; khóa thiếu; đơn vừa tạo lúc 23:30 giờ địa phương hiện đúng ngày.
- Chạy một lượt với ngôn ngữ giả: chuỗi nào không có dấu ngoặc giả là viết cứng.
