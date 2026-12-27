<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Nông nghiệp, môi trường, năng lượng sạch (1 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## farm-landing-page (Zou): landing đầu tư nông nghiệp SCSS thuần với hero, ba cơ hội, các bước hoạt động và băng chuyền lời chứng thực (5/10)

**Là khuôn chuẩn cho:** khuôn landing nền tảng gọi vốn nông nghiệp: hero một cột chữ + ảnh, ba lợi ích, khối đầu tư, thanh tiến trình 'how it works', băng chuyền lời chứng thực, CTA cuối

[liên kết](https://github.com/mustafadalga/farm-landing-page) · `mustafadalga/farm-landing-page` · license: Không có LICENSE (mọi quyền được giữ) · ★ 57 (2026-12-18) · đọc mã tại `eb4539c4`

**Vì sao hay:**

- index.html gồm hero, opportunities (ba thẻ, thẻ giữa có lớp active), invest, how-is-works, testimonials, farm-invest và footer; tên lớp theo BEM (hero\_\_title, opportunity\_\_icon, testimonials\_\_list).
- assets/scss/global.scss khai báo bảng màu bằng biến (xanh lá #66BB6A, xám đậm #263238, nền #f7f7f7), phông Chivo, html font-size 10px để dùng rem; mixins.scss có mixin btnShadow (bóng xanh) và btnHoverAnimate (nền quét bằng pseudo-element).
- assets/js/testimonials.js làm băng chuyền bằng translateX theo chỉ số, tính số thẻ hiển thị theo chiều rộng và khoá nút prev/next ở hai đầu; works.js chuyển bước trong thanh tiến trình qua data-step.
- mediaQueries.scss tách riêng 210 dòng cho responsive, và JS chia thành các module ES nhỏ (navigation, works, testimonials).

**Học được:**

- Màu xanh lá làm điểm nhấn trên nền xám nhạt gợi nông nghiệp mà không lòe loẹt.
- Tách SCSS thành global, mixins, main và mediaQueries để dễ bảo trì.
- Khối 'cách hoạt động' dạng bước có thể bấm thay cho đoạn văn dài.

**Cách áp dụng:** Đọc index.html, assets/scss/global.scss, assets/scss/mixins.scss và assets/js/testimonials.js. Dùng bố cục hero + lợi ích + bước + lời chứng thực cho dự án nông nghiệp, thực phẩm hữu cơ hoặc gọi vốn cộng đồng.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách tổ chức, không sao chép mã, nội dung hay asset. Bản dựng theo UI kit thương mại của UI Garage (README ghi nguồn), nên hình ảnh và thiết kế gốc có thể thuộc bên thứ ba. Nhiều đoạn Lorem Ipsum, mã đơn giản.

Điểm: nổi tiếng 1/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `index.html`, `assets/scss/global.scss`, `assets/scss/mixins.scss`, `assets/js/testimonials.js`, `assets/js/works.js`, `assets/js/navigation.js`.

Nguồn ghim: [README.md](<https://github.com/mustafadalga/farm-landing-page/blob/eb4539c4cc85083014866a22e21f0c7095d9fd29/README.md>), [index.html](<https://github.com/mustafadalga/farm-landing-page/blob/eb4539c4cc85083014866a22e21f0c7095d9fd29/index.html>), [assets/scss/global.scss](<https://github.com/mustafadalga/farm-landing-page/blob/eb4539c4cc85083014866a22e21f0c7095d9fd29/assets/scss/global.scss>), [assets/scss/mixins.scss](<https://github.com/mustafadalga/farm-landing-page/blob/eb4539c4cc85083014866a22e21f0c7095d9fd29/assets/scss/mixins.scss>), [assets/js/testimonials.js](<https://github.com/mustafadalga/farm-landing-page/blob/eb4539c4cc85083014866a22e21f0c7095d9fd29/assets/js/testimonials.js>), [assets/js/works.js](<https://github.com/mustafadalga/farm-landing-page/blob/eb4539c4cc85083014866a22e21f0c7095d9fd29/assets/js/works.js>), [assets/js/navigation.js](<https://github.com/mustafadalga/farm-landing-page/blob/eb4539c4cc85083014866a22e21f0c7095d9fd29/assets/js/navigation.js>).
