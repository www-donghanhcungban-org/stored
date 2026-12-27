<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Nội thất, kiến trúc, xây dựng (3 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Woodex: trang bán đồ nội thất HTML/CSS/JS thuần với token thiết kế và bộ lọc sản phẩm bằng data-attribute (6/10)

**Là khuôn chuẩn cho:** khuôn trang cửa hàng nội thất một trang: header đổi trạng thái khi cuộn, sidebar ngôn ngữ/tiền tệ, hero nhiều ảnh sản phẩm, lọc danh mục không cần framework

[liên kết](https://github.com/codewithsadee/woodex) · `codewithsadee/woodex` · license: Không có (repo không có LICENSE) · ★ 184 (2026-12-18) · đọc mã tại `5e03c9c7`

**Vì sao hay:**

- style-guide.md liệt kê token: bảng màu hsl (tan-crayola làm màu nhấn ấm), cặp font Roboto + Mr De Haviland (chữ viết tay cho điểm nhấn), thang cỡ chữ --fs-1..6, --section-padding, --transition-1/2 và hai đường cong --cubic-in/--cubic-out.
- assets/css/style.css khai báo toàn bộ token ở :root, có lớp tiện ích .img-holder (aspect-ratio theo --width/--height) + .img-cover (object-fit) để mọi ảnh sản phẩm cùng tỉ lệ, không nhảy bố cục.
- assets/js/script.js ngắn (khoảng 80 dòng): hàm addEventOnElem dùng chung, bật class active cho header và nút lên đầu trang khi scrollY > 100, bộ lọc sản phẩm chỉ đổi thuộc tính data-filter trên khung chứa để CSS lọc.
- index.html có preload 5 ảnh hero, thẻ meta title/description, preconnect Google Fonts, nút header có aria-label (user, favorite list, cart, open menu).

**Học được:**

- Gom token thiết kế vào một file style-guide.md và :root để mọi trang đồng nhất.
- Dùng cặp aspect-ratio + object-fit cho khung ảnh sản phẩm để lưới không giật khi ảnh tải.
- Lọc danh mục bằng data-attribute + CSS thay vì dựng lại DOM: nhẹ, dễ đọc.
- Preload ảnh hero và đặt aria-label cho nút chỉ có icon.

**Cách áp dụng:** Đọc style-guide.md, assets/css/style.css (phần :root và REUSED STYLE), assets/js/script.js. Dùng cho trang cửa hàng/showroom nội thất nhỏ hoặc trang giới thiệu bộ sưu tập đồ gỗ cần dựng nhanh không build.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách làm, không sao chép mã, nội dung hay asset. Ảnh sản phẩm, tên Woodex và dòng bản quyền codewithsadee là của tác giả. Chỉ là mẫu HTML tĩnh: giỏ hàng/yêu thích chỉ là nút giao diện, không có logic mua hàng.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `style-guide.md`, `assets/css/style.css`, `assets/js/script.js`, `index.html`.

Nguồn ghim: [style-guide.md](<https://github.com/codewithsadee/woodex/blob/5e03c9c76d6669d24a3600b2767ebe67739ee77c/style-guide.md>), [assets/css/style.css](<https://github.com/codewithsadee/woodex/blob/5e03c9c76d6669d24a3600b2767ebe67739ee77c/assets/css/style.css>), [assets/js/script.js](<https://github.com/codewithsadee/woodex/blob/5e03c9c76d6669d24a3600b2767ebe67739ee77c/assets/js/script.js>), [index.html](<https://github.com/codewithsadee/woodex/blob/5e03c9c76d6669d24a3600b2767ebe67739ee77c/index.html>).

## interior-design-website: landing studio nội thất Next.js + Chakra UI, lưới dự án so le (6/10)

**Là khuôn chuẩn cho:** khuôn landing một trang cho studio thiết kế nội thất: thứ tự section rõ (nav, header, dream home, about, service, giám đốc sáng tạo, dự án, footer) và lưới ảnh dự án đổi cột theo breakpoint

[liên kết](https://github.com/RafaelGoulartB/interior-design-website) · `RafaelGoulartB/interior-design-website` · license: MIT · ★ 88 (2026-12-18) · đọc mã tại `e7383dbe`

**Vì sao hay:**

- pages/index.tsx ghép trang chỉ bằng thứ tự component: Nav, Header, DreamHome, About, Service, CreativeDirector, OurProject, Footer; mỗi section một file trong components/.
- components/our-projects.tsx dựng lưới 3 cột 6 ảnh, mỗi ảnh đổi gridColumn theo mảng breakpoint ('1 / 3' rồi '2 / 4') để tạo hàng so le trên màn hình nhỏ và về 'auto' ở màn hình lớn.
- styles/theme.ts mở rộng theme Chakra: breakpoints 360/768/1024/1440px, font Mukta, màu cam nhấn 500 là #FBA442, cỡ chữ 5xl/6xl.
- Có LICENSE MIT; repo nhỏ (30 file) nên đọc hết trong vài phút.

**Học được:**

- Trang landing nội thất nên là chuỗi section ngắn, mỗi section một component.
- Dùng giá trị theo breakpoint trực tiếp trên thuộc tính layout để lưới ảnh co giãn không cần CSS riêng.
- Tập trung một màu nhấn ấm trong theme thay vì rải mã màu.

**Cách áp dụng:** Đọc pages/index.tsx, components/our-projects.tsx, styles/theme.ts. Dùng làm xương sống landing cho studio nội thất/kiến trúc nhỏ rồi thay lưới ảnh bằng dữ liệu dự án thật.

**Tránh/giới hạn:** Dùng @chakra-ui/core bản cũ (trước v1) nên khó nâng cấp, nên chỉ lấy cấu trúc section chứ không lấy phụ thuộc. Văn bản còn là Lorem Ipsum, ảnh /grid/\*.png là tài sản của tác giả: không sao chép ảnh và nội dung, tự thay bằng dự án thật.

Điểm: nổi tiếng 1/3 · chất lượng 2/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `styles/theme.ts`, `components/our-projects.tsx`, `pages/index.tsx`.

Nguồn ghim: [styles/theme.ts](<https://github.com/RafaelGoulartB/interior-design-website/blob/e7383dbe2f3f169968c1e4e727443b55756f0e92/styles/theme.ts>), [components/our-projects.tsx](<https://github.com/RafaelGoulartB/interior-design-website/blob/e7383dbe2f3f169968c1e4e727443b55756f0e92/components/our-projects.tsx>), [pages/index.tsx](<https://github.com/RafaelGoulartB/interior-design-website/blob/e7383dbe2f3f169968c1e4e727443b55756f0e92/pages/index.tsx>), [LICENSE](<https://github.com/RafaelGoulartB/interior-design-website/blob/e7383dbe2f3f169968c1e4e727443b55756f0e92/LICENSE>).

## interior-design (ionandrei44): landing cây trang trí nội thất React + Tailwind + Framer Motion (5/10)

**Là khuôn chuẩn cho:** khuôn landing sản phẩm trang trí nhà (cây nội thất): nội dung tách ra data.js, một component FadeIn dùng chung cho mọi hiệu ứng xuất hiện khi cuộn

[liên kết](https://github.com/ionandrei44/interior-design) · `ionandrei44/interior-design` · license: Không có (repo không có LICENSE) · ★ 55 (2026-12-18) · đọc mã tại `bddba8a3`

**Vì sao hay:**

- src/data.js chứa toàn bộ chữ và dữ liệu (heroTitle, services, products có title/price/img, careList...): sửa nội dung không đụng component.
- src/components/FadeIn.jsx dùng useInView({once:true}) + useAnimation của framer-motion, nhận props delay/direction/fullWidth/padding; hướng right/left/up/down quyết định x/y ban đầu, mọi section gọi cùng một hiệu ứng.
- src/views/Products.jsx dựng thẻ sản phẩm bo tròn: ảnh cây nhô lên khỏi thẻ nền (absolute -top-[120px]), khối trắng chứa tên, sao, giá và nút +; thẻ vào cảnh lệch nhịp (delay (i+1)\*0.2).
- tailwind.config.js định nghĩa màu ngữ nghĩa (fontBlack, fontGray, overlay) và thêm breakpoint xs/md/xl/2xl.

**Học được:**

- Tách nội dung ra file dữ liệu để chủ site tự sửa.
- Một wrapper animation dùng lại ở mọi section thay vì lặp cấu hình motion.
- Ảnh sản phẩm nhô khỏi thẻ tạo chiều sâu mà chỉ cần CSS absolute.

**Cách áp dụng:** Đọc src/data.js, src/components/FadeIn.jsx, src/views/Products.jsx. Dùng cho landing cửa hàng đồ trang trí, cây cảnh hoặc phụ kiện nội thất cỡ nhỏ.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách làm, không sao chép mã, nội dung hay asset. Tên thương hiệu, văn bản và các icon SVG trong src/assets là của tác giả. Repo là demo nhỏ: không có giỏ hàng, không có SEO/metadata đáng kể.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 0/2. Đã đọc: `src/data.js`, `src/components/FadeIn.jsx`, `src/views/Products.jsx`, `tailwind.config.js`.

Nguồn ghim: [src/data.js](<https://github.com/ionandrei44/interior-design/blob/bddba8a39571fcb69acaaa32f7266255a9a224b4/src/data.js>), [src/components/FadeIn.jsx](<https://github.com/ionandrei44/interior-design/blob/bddba8a39571fcb69acaaa32f7266255a9a224b4/src/components/FadeIn.jsx>), [src/views/Products.jsx](<https://github.com/ionandrei44/interior-design/blob/bddba8a39571fcb69acaaa32f7266255a9a224b4/src/views/Products.jsx>), [tailwind.config.js](<https://github.com/ionandrei44/interior-design/blob/bddba8a39571fcb69acaaa32f7266255a9a224b4/tailwind.config.js>).
