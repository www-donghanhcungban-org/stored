<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Khoa học, nghiên cứu, dược (5 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## acad-homepage: trang học thuật Jekyll một trang, số trích dẫn Google Scholar tự cập nhật bằng GitHub Actions (8/10)

**Là khuôn chuẩn cho:** khuôn trang cá nhân của nhà nghiên cứu: giới thiệu, tin tức, công bố có ảnh minh hoạ và huy hiệu hội nghị, menu neo cuộn trong một trang

[liên kết](https://github.com/RayeRen/acad-homepage.github.io) · `RayeRen/acad-homepage.github.io` · license: MIT · ★ 3.006 (2026-12-18) · đọc mã tại `2cc1577e`

**Vì sao hay:**

- \_pages/about.md là trang một cuộn gồm lời giới thiệu có tổng trích dẫn, mục News và Publications; mỗi công bố là khối paper-box gồm ảnh (huy hiệu CVPR 2016 đè lên ảnh), tiêu đề, tác giả, liên kết Project và số trích dẫn.
- \_data/navigation.yml khai báo menu bằng liên kết neo (About Me, News, Publications, Honors and Awards, Educations, Invited Talks, Internships: /#about-me, /#-news...) nên menu và mục lục sinh từ dữ liệu, không viết tay.
- google\_scholar\_crawler/main.py dùng thư viện scholarly lấy số liệu tác giả rồi ghi gs\_data.json và gs\_data\_shieldsio.json; .github/workflows/google\_scholar\_crawler.yaml chạy hằng ngày (cron 0 8) và đẩy kết quả lên nhánh google-scholar-stats.
- \_includes/fetch\_google\_scholar\_stats.html đọc JSON đó qua jsDelivr (hoặc raw.githubusercontent tuỳ google\_scholar\_stats\_use\_cdn) và điền tổng số trích dẫn cùng số từng bài vào các thẻ .show\_paper\_citations.

**Học được:**

- Tách số liệu thay đổi (trích dẫn) thành tệp JSON do tác vụ định kỳ sinh, trang tĩnh chỉ đọc.
- Dùng cờ cấu hình (CDN hay raw) để trang chạy được cả khi repo riêng tư/công khai.
- Biến mỗi công bố thành khối có ảnh + huy hiệu nơi đăng, dễ quét mắt.
- Menu neo sinh từ \_data giữ trang một cuộn gọn.

**Cách áp dụng:** Đọc \_pages/about.md, \_data/navigation.yml, \_includes/fetch\_google\_scholar\_stats.html, google\_scholar\_crawler/main.py và workflow. Áp cho trang nhà khoa học, nhóm nghiên cứu nhỏ hoặc nhà phát minh cần hiển thị công bố và chỉ số trích dẫn.

**Tránh/giới hạn:** Văn bản mẫu là Lorem ipsum nhưng tên bài, tác giả và ảnh minh hoạ lấy từ công bố có thật (ResNet...); không sao chép phần này, thay bằng nội dung của bạn. Workflow đẩy bằng token trong URL và --force lên nhánh riêng: nên dùng actions có sẵn. Hạ tầng cũ (jQuery 1.12, Sass vendor), nặng so với trang tĩnh thuần.

Điểm: nổi tiếng 2/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `_config.yml`, `_layouts/default.html`, `_pages/about.md`, `_data/navigation.yml`, `_includes/fetch_google_scholar_stats.html`, `.github/workflows/google_scholar_crawler.yaml`, `google_scholar_crawler/main.py`.

Nguồn ghim: [\_pages/about.md](<https://github.com/RayeRen/acad-homepage.github.io/blob/2cc1577eeaf2f74dede6d016a70722dbd409ea2f/_pages/about.md>), [\_data/navigation.yml](<https://github.com/RayeRen/acad-homepage.github.io/blob/2cc1577eeaf2f74dede6d016a70722dbd409ea2f/_data/navigation.yml>), [\_includes/fetch\_google\_scholar\_stats.html](<https://github.com/RayeRen/acad-homepage.github.io/blob/2cc1577eeaf2f74dede6d016a70722dbd409ea2f/_includes/fetch_google_scholar_stats.html>), [.github/workflows/google\_scholar\_crawler.yaml](<https://github.com/RayeRen/acad-homepage.github.io/blob/2cc1577eeaf2f74dede6d016a70722dbd409ea2f/.github/workflows/google_scholar_crawler.yaml>), [google\_scholar\_crawler/main.py](<https://github.com/RayeRen/acad-homepage.github.io/blob/2cc1577eeaf2f74dede6d016a70722dbd409ea2f/google_scholar_crawler/main.py>), [\_config.yml](<https://github.com/RayeRen/acad-homepage.github.io/blob/2cc1577eeaf2f74dede6d016a70722dbd409ea2f/_config.yml>).

## PRISM: trang học thuật Next.js, nội dung TOML/BibTeX, song ngữ, sáng/tối (8/10)

**Là khuôn chuẩn cho:** khuôn trang cá nhân nhà nghiên cứu dạng ứng dụng Next.js: toàn bộ nội dung ở thư mục content/\*.toml và publications.bib, giao diện không chứa chữ cứng

[liên kết](https://github.com/xyjoey/PRISM) · `xyjoey/PRISM` · license: MIT · ★ 760 (2026-12-18) · đọc mã tại `f2748db9`

**Vì sao hay:**

- content/ có about, awards, bio.md, cv, news, publications.toml + publications.bib, services, teaching; content\_zh/ là bản tiếng Trung song song. src/lib/content.ts tìm tệp theo locale rồi lùi về content/ nếu thiếu và cảnh báo.
- content/config.toml gom thông tin site, tác giả (tên, chức danh, cơ quan, ảnh), liên kết mạng (Google Scholar, ORCID, GitHub, LinkedIn), cờ tính năng enable\_likes.
- src/lib/bibtexParser.ts đọc BibTeX bằng bibtex-parse-js, ánh xạ article/inproceedings/phdthesis... sang kiểu công bố của site, bóc tên tác giả và tháng; PublicationsList.tsx cho lọc theo năm/loại, tìm kiếm, mở BibTeX và tóm tắt.
- src/app/globals.css khai báo token màu sáng/tối (Deep Navy & Gold, thang neutral, glass) và variant dark theo lớp; themeStore.ts (zustand, persist, mặc định theo hệ thống) bọc localStorage có nhánh khi không có window.

**Học được:**

- Để người dùng chỉ sửa TOML/BibTeX: giao diện đọc dữ liệu, không sửa mã.
- Nhập thẳng tệp .bib làm nguồn công bố thay vì nhập tay từng bài.
- Hỗ trợ đa ngôn ngữ bằng thư mục content theo locale có lùi mặc định.
- Lưu giao diện sáng/tối bằng store persist, có kiểm tra môi trường server.

**Cách áp dụng:** Đọc content/config.toml, src/lib/content.ts, src/lib/bibtexParser.ts, src/components/publications/PublicationsList.tsx và src/app/globals.css. Áp cho trang giảng viên, nhóm nghiên cứu hoặc nhà khoa học cần danh sách công bố có lọc.

**Tránh/giới hạn:** Tên, ảnh và số liệu ví dụ trong content/ là của tác giả mẫu; không sao chép nội dung này. globals.css tải phông Georgia từ máy chủ ngoài của tác giả: thay bằng phông tự host hoặc phông hệ thống. Có nút 'like' ghi localStorage riêng của tác giả, nên gỡ nếu không cần. Chưa đọc các thành phần About/News/Navigation.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `content/config.toml`, `content/publications.toml`, `src/lib/content.ts`, `src/lib/bibtexParser.ts`, `src/components/publications/PublicationsList.tsx`, `src/app/globals.css`, `src/lib/stores/themeStore.ts`, `src/components/home/Profile.tsx`.

Nguồn ghim: [content/config.toml](<https://github.com/xyjoey/PRISM/blob/f2748db9821e98ed487eee5104ce4cc282aa8c1e/content/config.toml>), [content/publications.toml](<https://github.com/xyjoey/PRISM/blob/f2748db9821e98ed487eee5104ce4cc282aa8c1e/content/publications.toml>), [src/lib/content.ts](<https://github.com/xyjoey/PRISM/blob/f2748db9821e98ed487eee5104ce4cc282aa8c1e/src/lib/content.ts>), [src/lib/bibtexParser.ts](<https://github.com/xyjoey/PRISM/blob/f2748db9821e98ed487eee5104ce4cc282aa8c1e/src/lib/bibtexParser.ts>), [src/components/publications/PublicationsList.tsx](<https://github.com/xyjoey/PRISM/blob/f2748db9821e98ed487eee5104ce4cc282aa8c1e/src/components/publications/PublicationsList.tsx>), [src/app/globals.css](<https://github.com/xyjoey/PRISM/blob/f2748db9821e98ed487eee5104ce4cc282aa8c1e/src/app/globals.css>), [src/lib/stores/themeStore.ts](<https://github.com/xyjoey/PRISM/blob/f2748db9821e98ed487eee5104ce4cc282aa8c1e/src/lib/stores/themeStore.ts>).

## academic-homepage: trang học thuật Jekyll + Bootstrap 4 với thẻ công bố, tin tức, trưng bày (8/10)

**Là khuôn chuẩn cho:** khuôn trang nhà nghiên cứu theo widget: thẻ hồ sơ, thẻ công bố có ảnh bìa hoặc hình băm bong bóng sinh theo id, tin tức, kinh nghiệm, trưng bày, blog

[liên kết](https://github.com/luost26/academic-homepage) · `luost26/academic-homepage` · license: MIT · ★ 747 (2026-12-18) · đọc mã tại `69f65893`

**Vì sao hay:**

- \_includes/widgets/ chia thành các widget (profile\_card, publication\_card, publication\_item, news\_card, experience\_card, carousel, author\_list...) dựng từ dữ liệu trong \_data (profile.yml, authors.yml, display.yml) và các bộ sưu tập \_publications, \_news, \_showcase, \_posts.
- \_includes/widgets/publication\_item.html có hai bố cục: bảng ba cột trên desktop (d-md-block) và thẻ ảnh bìa nền trên điện thoại; công bố không có ảnh dùng SVG 'bubble-visual-hash' sinh từ id (assets/js/bubble\_visual\_hash.js).
- assets/js/semantic\_scholar\_citation\_count.js đọc số trích dẫn từ Semantic Scholar theo data-semantic-scholar-id, có bộ nhớ đệm localStorage một giờ và try/catch khi storage không dùng được.
- \_layouts/default.html nạp Bootstrap, FontAwesome, academicons, KaTeX (render công thức tự động) kèm integrity; assets/css/global.css thêm navbar kính mờ (backdrop-filter) và bo góc 0.8rem.

**Học được:**

- Chia trang thành widget Liquid dùng lại, dữ liệu ở \_data và bộ sưu tập.
- Sinh hình thay thế từ id khi bài thiếu ảnh bìa, giữ lưới công bố đều đặn.
- Gọi API trích dẫn từ phía trình duyệt, có bộ nhớ đệm và lùi an toàn khi lỗi.
- Bố cục responsive tách riêng thay vì co dãn một bố cục.

**Cách áp dụng:** Đọc \_includes/widgets/publication\_item.html, \_layouts/default.html, assets/js/semantic\_scholar\_citation\_count.js, \_data/display.yml. Áp cho trang phòng thí nghiệm, nhà nghiên cứu hoặc giáo sư cần danh sách công bố trực quan.

**Tránh/giới hạn:** Nội dung \_publications, \_news, ảnh bìa và Lorem ipsum là mẫu: không sao chép, thay bằng của bạn. Footer có đề nghị giữ liên kết tới mẫu gốc. Phụ thuộc nhiều CDN (jQuery 3.5, Bootstrap 4.6, masonry từ unpkg).

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `_data/display.yml`, `_layouts/default.html`, `_includes/widgets/publication_item.html`, `assets/css/global.css`, `assets/js/semantic_scholar_citation_count.js`, `_publications/2023/2023-pub-example-1.md`.

Nguồn ghim: [\_data/display.yml](<https://github.com/luost26/academic-homepage/blob/69f658932b7c912305a861b88a0cadcfac46e071/_data/display.yml>), [\_layouts/default.html](<https://github.com/luost26/academic-homepage/blob/69f658932b7c912305a861b88a0cadcfac46e071/_layouts/default.html>), [\_includes/widgets/publication\_item.html](<https://github.com/luost26/academic-homepage/blob/69f658932b7c912305a861b88a0cadcfac46e071/_includes/widgets/publication_item.html>), [assets/css/global.css](<https://github.com/luost26/academic-homepage/blob/69f658932b7c912305a861b88a0cadcfac46e071/assets/css/global.css>), [assets/js/semantic\_scholar\_citation\_count.js](<https://github.com/luost26/academic-homepage/blob/69f658932b7c912305a861b88a0cadcfac46e071/assets/js/semantic_scholar_citation_count.js>), [\_publications/2023/2023-pub-example-1.md](<https://github.com/luost26/academic-homepage/blob/69f658932b7c912305a861b88a0cadcfac46e071/_publications/2023/2023-pub-example-1.md>).

## theme-research-group: khuôn Hugo cho nhóm nghiên cứu (landing theo khối, người, công bố, sự kiện) (7/10)

**Là khuôn chuẩn cho:** khuôn website nhóm nghiên cứu/tổ chức bằng Hugo: trang chủ ghép từ các khối cấu hình (hero, collection tin tức, markdown nền toàn màn, bài preprint kiểu trích dẫn, CTA)

[liên kết](https://github.com/HugoBlox/theme-research-group) · `HugoBlox/theme-research-group` · license: MIT · ★ 404 (2026-12-18) · đọc mã tại `b59e85b2`

**Vì sao hay:**

- content/\_index.md khai báo trang chủ kiểu landing bằng danh sách sections: block hero (tiêu đề, ảnh), block collection (số lượng, bộ lọc theo thư mục/loại, view card hoặc citation), block markdown nền ảnh toàn màn, nút CTA 'Meet the team'.
- Nội dung tách thư mục: people, publication (mỗi bài có index.md + cite.bib), event, post, contact, tour, authors/admin.
- config/\_default/params.yaml chọn theme\_day 'minimal', phông native, cỡ chữ L, SEO site\_type Organization; module.yaml nhập các module blox-bootstrap/v5, plugin Netlify và Decap CMS.
- Thư mục .github/workflows có import-publications.yml và publish.yaml (chỉ thấy tên tệp, chưa mở).

**Học được:**

- Mô tả trang chủ như dữ liệu (danh sách khối) để đổi bố cục không cần đụng mã.
- Mỗi công bố là một thư mục có siêu dữ liệu và tệp trích dẫn .bib riêng.
- Gắn CMS và triển khai (Netlify, Decap) ngay trong module cấu hình.

**Cách áp dụng:** Đọc content/\_index.md, config/\_default/params.yaml, config/\_default/module.yaml. Áp cho nhóm nghiên cứu, viện hoặc dự án khoa học mở cần trang có người, công bố, tin.

**Tránh/giới hạn:** Phần dựng giao diện nằm trong module Hugo Blox bên ngoài, repo này chủ yếu là cấu hình và nội dung mẫu nên chưa đọc được mã giao diện thật. Nội dung 'Wowchemy Research Group', ảnh welcome.jpg/coders.jpg và hồ sơ tác giả mẫu là của khung: không sao chép. Thương hiệu Wowchemy/Hugo Blox có thể cần ghi nguồn.

Điểm: nổi tiếng 1/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE.md`, `content/_index.md`, `config/_default/params.yaml`, `config/_default/module.yaml`.

Nguồn ghim: [LICENSE.md](<https://github.com/HugoBlox/theme-research-group/blob/b59e85b21b306dab4cbbe3183535b5043afbbb9b/LICENSE.md>), [content/\_index.md](<https://github.com/HugoBlox/theme-research-group/blob/b59e85b21b306dab4cbbe3183535b5043afbbb9b/content/_index.md>), [config/\_default/params.yaml](<https://github.com/HugoBlox/theme-research-group/blob/b59e85b21b306dab4cbbe3183535b5043afbbb9b/config/_default/params.yaml>), [config/\_default/module.yaml](<https://github.com/HugoBlox/theme-research-group/blob/b59e85b21b306dab4cbbe3183535b5043afbbb9b/config/_default/module.yaml>).

## Academic-project-page-template: trang dự án cho bài báo khoa học (Bulma, video, carousel, BibTeX) (6/10)

**Là khuôn chuẩn cho:** khuôn trang giới thiệu một bài báo/dự án nghiên cứu: hero đầu trang, video teaser, tóm tắt, carousel kết quả, hộp BibTeX có nút sao chép

[liên kết](https://github.com/eliahuhorwitz/Academic-project-page-template) · `eliahuhorwitz/Academic-project-page-template` · license: Không có tệp LICENSE (README ghi CC BY-SA 4.0 cho trang) · ★ 5.411 (2026-12-18) · đọc mã tại `d38af1cc`

**Vì sao hay:**

- index.html đánh dấu TODO ngay trên các thẻ meta cần thay (title, description, keywords, og:\*, twitter:\*, article:\*), gom SEO/OG cho một công bố vào phần đầu tệp.
- Trang xếp thành các section hero: hero đầu, video teaser tự phát tắt tiếng (muted loop), các khối nền is-light xen kẽ, carousel kết quả (bulma-carousel), vùng video, hộp BibTeX; dropdown 'More Works' ở góc.
- static/css/index.css khai báo biến :root (màu, bóng, gradient, bo góc, transition), scroll-behavior mượt và các điểm ngắt 480/768/1024 cùng khối @media print.
- static/js/index.js xử lý dropdown 'More Works' (đóng khi bấm ngoài hoặc Escape) và nút sao chép BibTeX.

**Học được:**

- Gói một bài báo thành một trang tĩnh thuần: không bước build, chỉ HTML + Bulma.
- Đưa sẵn mọi thẻ SEO/OG cho một công bố kèm chú thích TODO.
- Có kiểu in (@media print) cho trang kiểu tài liệu.

**Cách áp dụng:** Đọc index.html, static/css/index.css, static/js/index.js, README.md. Áp cho trang kèm bài báo, demo mô hình hoặc kết quả thí nghiệm của nhóm nghiên cứu.

**Tránh/giới hạn:** Repo không có tệp LICENSE; README ghi trang theo CC BY-SA 4.0 và nói một phần lấy từ trang Nerfies: chỉ dùng làm tham khảo bố cục, không sao chép mã, nội dung hay asset. Ảnh/video/pdf mẫu là của tác giả. Chưa đọc kỹ phần carousel ngoài mã trong index.html.

Điểm: nổi tiếng 2/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `index.html`, `static/css/index.css`, `static/js/index.js`.

Nguồn ghim: [README.md](<https://github.com/eliahuhorwitz/Academic-project-page-template/blob/d38af1ccae1ce82c3404d2820c4c646afd409f81/README.md>), [index.html](<https://github.com/eliahuhorwitz/Academic-project-page-template/blob/d38af1ccae1ce82c3404d2820c4c646afd409f81/index.html>), [static/css/index.css](<https://github.com/eliahuhorwitz/Academic-project-page-template/blob/d38af1ccae1ce82c3404d2820c4c646afd409f81/static/css/index.css>), [static/js/index.js](<https://github.com/eliahuhorwitz/Academic-project-page-template/blob/d38af1ccae1ce82c3404d2820c4c646afd409f81/static/js/index.js>).
