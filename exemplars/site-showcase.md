<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Trưng bày sản phẩm (7 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## apple-clone (sanidhyy): trang sản phẩm iPhone dùng nhiều khung 3D chung một Canvas, carousel video và GSAP (8/10)

**Là khuôn chuẩn cho:** khuôn trang sản phẩm một model có hai cỡ: mỗi khung 3D là một <View> drei, helper GSAP dùng lại, carousel video có thanh tiến độ

[liên kết](https://github.com/sanidhyy/apple-clone) · `sanidhyy/apple-clone` · license: MIT · ★ 173 (2026-12-18) · đọc mã tại `5acb5180`

**Vì sao hay:**

- src/components/ModelView.jsx dùng View của drei cho mỗi khung: ambientLight, PerspectiveCamera, OrbitControls tắt zoom/pan (rotateSpeed 0.4) và Suspense với Loader, nhận gsapType làm id và size để dựng hai cỡ từ cùng một component.
- src/utils/animations.js: animateWithGsap(target, animationProps, scrollProps) gói scrollTrigger mặc định (toggleActions restart/reverse, start 'top 85%'), animateWithGsapTimeline xoay model và chuyển hai khung bằng cùng một timeline.
- src/components/VideoCarousel.jsx quản lý trạng thái video (isEnd, startPlay, videoId, isPlaying) bằng useState, trượt #slider bằng gsap và vẽ thanh tiến độ theo anim.progress().
- Có LICENSE MIT, cấu hình Tailwind, netlify.toml và workflow cập nhật README.

**Học được:**

- Dùng View để có nhiều khung 3D độc lập chạy trên một WebGL context.
- Bọc GSAP + ScrollTrigger vào helper có tham số mặc định thay vì lặp ở từng section.
- Tách trạng thái phát video khỏi phần hiển thị carousel.

**Cách áp dụng:** Đọc ModelView.jsx, utils/animations.js, VideoCarousel.jsx, LICENSE. Dùng cho trang giới thiệu một sản phẩm có biến thể (hai cỡ/hai màu) và vài video minh hoạ.

**Tránh/giới hạn:** Nội dung, tên, hình, video và mô hình theo hãng Apple là tài sản bên thứ ba dù mã là MIT: không sao chép văn án/ảnh/model, thay bằng sản phẩm của mình.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `src/components/ModelView.jsx`, `src/utils/animations.js`, `src/components/VideoCarousel.jsx`.

Nguồn ghim: [src/components/ModelView.jsx](<https://github.com/sanidhyy/apple-clone/blob/5acb5180996fd04387db71d4cbcddc0b0b9ed91f/src/components/ModelView.jsx>), [src/utils/animations.js](<https://github.com/sanidhyy/apple-clone/blob/5acb5180996fd04387db71d4cbcddc0b0b9ed91f/src/utils/animations.js>), [src/components/VideoCarousel.jsx](<https://github.com/sanidhyy/apple-clone/blob/5acb5180996fd04387db71d4cbcddc0b0b9ed91f/src/components/VideoCarousel.jsx>), [LICENSE](<https://github.com/sanidhyy/apple-clone/blob/5acb5180996fd04387db71d4cbcddc0b0b9ed91f/LICENSE>).

## fizzifresh: landing sản phẩm đồ uống Next.js + Prismic slice, lon 3D bay theo cuộn và dự phòng khi không có WebGL (8/10)

**Là khuôn chuẩn cho:** khuôn landing sản phẩm quản trị nội dung bằng slice (Hero, AlternatingText, BigText, Carousel, SkyDive) kết hợp cảnh 3D theo cuộn

[liên kết](https://github.com/TheNeovimmer/fizzifresh) · `TheNeovimmer/fizzifresh` · license: MIT · ★ 69 (2026-12-18) · đọc mã tại `09365dd2`

**Vì sao hay:**

- src/slices/\* mỗi slice có index.tsx, model.json, mocks.json và (nếu có 3D) Scene.tsx: nội dung sửa trong Prismic, cảnh tách khỏi thành phần chữ.
- src/components/ViewCanvas.tsx kiểm tra WebGL (webgl2/webgl/experimental-webgl) rồi mới render Canvas, Canvas fixed, pointerEvents none, dpr [1, 1.5]; không có GPU thì trang vẫn dùng được, kèm drei Loader tải động.
- src/slices/Hero/Scene.tsx: nhiều lon với ref riêng, timeline mở màn (back.out) chỉ chạy khi scrollY < 20, rồi timeline cuộn scrub 1.5 xoay nhóm lon và dời từng lon.
- src/components/SodaCan.tsx: useGLTF.preload, ba mesh dùng chung vật liệu kim loại tái dùng, nhãn đổi theo thuộc tính flavor từ bản đồ flavorTextures.

**Học được:**

- Chia trang thành slice có model + mock để người không code sửa nội dung.
- Kiểm tra WebGL trước khi dựng 3D và cho trang chạy được khi không có.
- Đổi biến thể sản phẩm bằng một thuộc tính (flavor) cắm vào texture nhãn.

**Cách áp dụng:** Đọc ViewCanvas.tsx, Hero/Scene.tsx, SodaCan.tsx, slices/SkyDive/index.tsx, LICENSE. Dùng cho landing đồ uống/mỹ phẩm/đóng gói có nhiều vị hoặc màu.

**Tránh/giới hạn:** Mã MIT, nhưng tên Fizzi, nhãn lon (public/labels), model Soda-can.gltf và nội dung Prismic là của tác giả khác: không sao chép và đừng giữ thương hiệu. Cần Prismic (dịch vụ ngoài) để chạy đầy đủ.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `src/components/ViewCanvas.tsx`, `src/slices/Hero/Scene.tsx`, `src/components/SodaCan.tsx`, `src/slices/SkyDive/index.tsx`.

Nguồn ghim: [src/components/ViewCanvas.tsx](<https://github.com/TheNeovimmer/fizzifresh/blob/09365dd245c0e9cb17998614a3ec9d4f8458bad1/src/components/ViewCanvas.tsx>), [src/slices/Hero/Scene.tsx](<https://github.com/TheNeovimmer/fizzifresh/blob/09365dd245c0e9cb17998614a3ec9d4f8458bad1/src/slices/Hero/Scene.tsx>), [src/components/SodaCan.tsx](<https://github.com/TheNeovimmer/fizzifresh/blob/09365dd245c0e9cb17998614a3ec9d4f8458bad1/src/components/SodaCan.tsx>), [src/slices/SkyDive/index.tsx](<https://github.com/TheNeovimmer/fizzifresh/blob/09365dd245c0e9cb17998614a3ec9d4f8458bad1/src/slices/SkyDive/index.tsx>), [LICENSE](<https://github.com/TheNeovimmer/fizzifresh/blob/09365dd245c0e9cb17998614a3ec9d4f8458bad1/LICENSE>).

## gsap_macbook_landing: landing sản phẩm với bộ xem 3D đổi màu/kích cỡ và section ghim khi cuộn (6/10)

**Là khuôn chuẩn cho:** khuôn trang giới thiệu sản phẩm điện tử kiểu 'Take a closer look': viewer 3D react-three-fiber có chọn màu/cỡ, chuyển model bằng GSAP, section ghim theo cuộn

[liên kết](https://github.com/adrianhajdin/gsap_macbook_landing) · `adrianhajdin/gsap_macbook_landing` · license: Không có (repo không có LICENSE) · ★ 220 (2026-12-18) · đọc mã tại `5312059f`

**Vì sao hay:**

- src/components/ProductViewer.jsx: Canvas của react-three-fiber với StudioLights, hai nhóm điều khiển (màu: hai chấm; cỡ: 14"/16") đọc/ghi trạng thái từ store, đổi scale theo useMediaQuery cho di động.
- src/components/three/ModelSwitcher.jsx: hai model trong PresentationControls (snap), khi đổi cỡ thì dùng gsap.to trượt vị trí x ±5 và mờ dần opacity của mọi mesh qua group.traverse, hằng số ANIMATION\_DURATION/OFFSET\_DISTANCE đặt tên rõ.
- src/store/index.js: kho zustand rất gọn (color, scale, texture, reset) là nguồn sự thật duy nhất cho tuỳ chọn sản phẩm.
- src/components/Showcase.jsx: gsap.timeline với scrollTrigger {start:'top top', end:'bottom top', scrub:true, pin:true}, chỉ bật khi không phải tablet (điều kiện useMediaQuery), mask logo phóng to rồi hiện nội dung.

**Học được:**

- Gom tuỳ chọn sản phẩm (màu, cỡ) vào một store nhỏ, UI và canvas cùng đọc.
- Chuyển giữa hai biến thể bằng cách đẩy ngang + mờ thay vì tải lại model.
- Tắt hiệu ứng ghim trên thiết bị nhỏ để giữ cuộn mượt.

**Cách áp dụng:** Đọc ProductViewer.jsx, ModelSwitcher.jsx, store/index.js, Showcase.jsx. Dùng cho trang giới thiệu thiết bị/đồ dùng có vài biến thể màu-cỡ cần xem 3D.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách làm, không sao chép mã, nội dung hay asset. Nội dung và hình ảnh mô phỏng sản phẩm Apple (tên, văn án, video, model, logo) thuộc bên thứ ba: tự thay bằng sản phẩm và model có quyền dùng.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `src/components/ProductViewer.jsx`, `src/components/three/ModelSwitcher.jsx`, `src/store/index.js`, `src/components/Showcase.jsx`.

Nguồn ghim: [src/components/ProductViewer.jsx](<https://github.com/adrianhajdin/gsap_macbook_landing/blob/5312059f07a5311503927158f87c984962b40f44/src/components/ProductViewer.jsx>), [src/components/three/ModelSwitcher.jsx](<https://github.com/adrianhajdin/gsap_macbook_landing/blob/5312059f07a5311503927158f87c984962b40f44/src/components/three/ModelSwitcher.jsx>), [src/store/index.js](<https://github.com/adrianhajdin/gsap_macbook_landing/blob/5312059f07a5311503927158f87c984962b40f44/src/store/index.js>), [src/components/Showcase.jsx](<https://github.com/adrianhajdin/gsap_macbook_landing/blob/5312059f07a5311503927158f87c984962b40f44/src/components/Showcase.jsx>).

## drill-webgi-tutorial: trang cuộn điều khiển camera quanh model 3D sản phẩm bằng GSAP + Lenis + WEBGi (6/10)

**Là khuôn chuẩn cho:** khuôn landing sản phẩm thuần TypeScript (không framework UI): camera 3D bay qua các section khi cuộn, có màn hình tải và chế độ tuỳ biến

[liên kết](https://github.com/ektogamat/drill-webgi-tutorial) · `ektogamat/drill-webgi-tutorial` · license: Không có (repo không có LICENSE) · ★ 198 (2026-12-18) · đọc mã tại `3c77f76b`

**Vì sao hay:**

- src/index.ts: Lenis cuộn mượt (dừng lúc tải, start khi tải xong), ViewerApp gắn lần lượt các plugin dựng hình (Tonemap, SSR, SSAO, Bloom, GammaCorrection), nạp ./assets/drill3.glb và lấy vật liệu theo tên.
- Thanh tiến độ tải dựa trên sự kiện onProgress của importer (scaleX theo tỉ lệ), onLoad thì trượt .loader đi rồi mở overflowY và lenis.start().
- Ánh xạ cuộn sang camera: gsap.timeline có các bước tween position/target với scrollTrigger {trigger, start:'top bottom', end:'top top', scrub:true}; có nhánh riêng cho mobile (mobileAndTabletCheck) đặt lại vị trí và fov.
- Readme.md ghi rõ quy trình làm (chọn model, xuất ảnh bằng WEBGi editor, dựng HTML/CSS, thêm ScrollTrigger) và index.html có og/twitter meta đầy đủ cho trang sản phẩm.

**Học được:**

- Gắn camera vào cuộn bằng timeline có scrub thay vì animation tự chạy.
- Khoá cuộn cho tới khi tài nguyên 3D tải xong, có thanh tiến độ.
- Chuẩn bị riêng thông số camera cho thiết bị di động.

**Cách áp dụng:** Đọc src/index.ts, Readme.md, index.html. Dùng cho landing một sản phẩm thật (dụng cụ, đồ gia dụng) cần kể chuyện theo cuộn.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách làm, không sao chép mã, nội dung hay asset. Chạy được cần thư viện webgi (engine của bên khác, điều khoản riêng chưa xác minh) và file drill3.glb, tên tác giả trong tiêu đề: không dùng lại các thứ đó.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `Readme.md`, `src/index.ts`, `index.html`.

Nguồn ghim: [Readme.md](<https://github.com/ektogamat/drill-webgi-tutorial/blob/3c77f76bdfb75c5926f0f7c7d668c3b38ded5110/Readme.md>), [src/index.ts](<https://github.com/ektogamat/drill-webgi-tutorial/blob/3c77f76bdfb75c5926f0f7c7d668c3b38ded5110/src/index.ts>), [index.html](<https://github.com/ektogamat/drill-webgi-tutorial/blob/3c77f76bdfb75c5926f0f7c7d668c3b38ded5110/index.html>).

## 3D-Clothing-Configurator: tuỳ biến áo 3D (màu, logo, chữ, texture) với valtio và react-three-fiber (6/10)

**Là khuôn chuẩn cho:** khuôn bộ cấu hình sản phẩm 3D: trạng thái tuỳ chọn trong một store, model cập nhật tức thì, bảng tab chọn màu/logo/texture/tải file

[liên kết](https://github.com/afilahkle/3D-Clothing-Configurator) · `afilahkle/3D-Clothing-Configurator` · license: Không có (repo không có LICENSE) · ★ 89 (2026-12-18) · đọc mã tại `bae45842`

**Vì sao hay:**

- src/store/index.js: proxy valtio chứa toàn bộ tuỳ chọn (color, bật/tắt logo trước/sau, vị trí/tỉ lệ decal, chữ, font, cỡ chữ, màu chữ).
- src/canvas/Shirt.jsx: useSnapshot, easing.dampC (maath) làm màu vật liệu chuyển mượt theo useFrame, Decal của drei cho logo/texture, tạo CanvasTexture từ chữ người dùng nhập.
- src/canvas/CameraRig.jsx đặt vị trí camera theo breakpoint (<=1260 và <=600) để model không lệch trên màn nhỏ.
- src/pages/Customizer.jsx: switch theo activeEditorTab dựng ColorPicker/FilePicker/LogoControls/TextControls/TextureLogoPicker, handleDecals ghi vào store.

**Học được:**

- Một store trung tâm cho mọi tuỳ chọn, UI và canvas cùng nghe.
- Chuyển màu bằng damping thay vì đổi tức thì.
- Cho khách tải ảnh/nhập chữ và dựng thành decal.

**Cách áp dụng:** Đọc store/index.js, canvas/Shirt.jsx, canvas/CameraRig.jsx, pages/Customizer.jsx. Dùng cho trang tuỳ biến sản phẩm (áo, cốc, vỏ ốp) trước khi đặt hàng.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách làm, không sao chép mã, nội dung hay asset. Model shirt.glb, ảnh texture và logo mẫu thuộc tác giả/nguồn khác.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `src/store/index.js`, `src/canvas/Shirt.jsx`, `src/canvas/CameraRig.jsx`, `src/pages/Customizer.jsx`.

Nguồn ghim: [src/store/index.js](<https://github.com/afilahkle/3D-Clothing-Configurator/blob/bae45842ad70a07fd39e3d7149c7348ecd2a8ef4/src/store/index.js>), [src/canvas/Shirt.jsx](<https://github.com/afilahkle/3D-Clothing-Configurator/blob/bae45842ad70a07fd39e3d7149c7348ecd2a8ef4/src/canvas/Shirt.jsx>), [src/canvas/CameraRig.jsx](<https://github.com/afilahkle/3D-Clothing-Configurator/blob/bae45842ad70a07fd39e3d7149c7348ecd2a8ef4/src/canvas/CameraRig.jsx>), [src/pages/Customizer.jsx](<https://github.com/afilahkle/3D-Clothing-Configurator/blob/bae45842ad70a07fd39e3d7149c7348ecd2a8ef4/src/pages/Customizer.jsx>).

## awwwards-adidas: landing áo thun Next.js với một Canvas cố định, các khung View theo section và route từng mẫu (6/10)

**Là khuôn chuẩn cho:** khuôn trang sản phẩm quần áo 3D kiểu Awwwards: một Canvas fixed phủ toàn trang, mỗi section có View riêng, route động /shirts/[slug] chọn biến thể

[liên kết](https://github.com/Ali-Sanati/awwwards-adidas) · `Ali-Sanati/awwwards-adidas` · license: Không có (repo không có LICENSE) · ★ 63 (2026-12-18) · đọc mã tại `5723cd28`

**Vì sao hay:**

- components/ViewCanvas.tsx: Canvas position fixed inset 0, eventSource lấy từ document.body (eventPrefix 'client') để vẫn bắt chuột trên nội dung HTML, Suspense với LoadingSkeleton, View.Port và AssetsPreload.
- components/Scene.tsx: ba section (first, second nằm sau với -z-10, third ở top-[500vh]) mỗi section một View, model chọn theo shirtType (white/gray/sport), đăng ký ScrollTrigger.
- lib/patchThreeLoadingManager.ts bọc onStart/onLoad/onProgress/onError của DefaultLoadingManager bằng setTimeout để tránh cập nhật state trong lúc render.
- app/shirts/[slug]/page.tsx dùng useParams, notFound() khi thiếu slug và truyền shirtType xuống Scene và ScrollIndicator.

**Học được:**

- Một canvas toàn cục + View theo section tránh tạo nhiều WebGL context.
- Route động theo biến thể sản phẩm, cùng bộ cảnh.
- Hoãn callback của loading manager để tránh cảnh báo cập nhật khi render.

**Cách áp dụng:** Đọc ViewCanvas.tsx, Scene.tsx, lib/patchThreeLoadingManager.ts, app/shirts/[slug]/page.tsx. Dùng cho trang trưng bày một dòng sản phẩm có nhiều mẫu và cuộn kể chuyện.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách làm, không sao chép mã, nội dung hay asset. Tên, logo và hình mô phỏng thương hiệu Adidas là nhãn hiệu bên thứ ba; model áo, texture, nhạc là tài sản của tác giả/bên khác. Trang dùng nhiều section vị trí tuyệt đối theo vh, dễ vỡ ở màn hình lạ.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `components/ViewCanvas.tsx`, `components/Scene.tsx`, `lib/patchThreeLoadingManager.ts`, `app/shirts/[slug]/page.tsx`.

Nguồn ghim: [components/ViewCanvas.tsx](<https://github.com/Ali-Sanati/awwwards-adidas/blob/5723cd28590eb021e2573b06d853fc24f25df3ca/components/ViewCanvas.tsx>), [components/Scene.tsx](<https://github.com/Ali-Sanati/awwwards-adidas/blob/5723cd28590eb021e2573b06d853fc24f25df3ca/components/Scene.tsx>), [lib/patchThreeLoadingManager.ts](<https://github.com/Ali-Sanati/awwwards-adidas/blob/5723cd28590eb021e2573b06d853fc24f25df3ca/lib/patchThreeLoadingManager.ts>), [app/shirts/\\[slug\\]/page.tsx](<https://github.com/Ali-Sanati/awwwards-adidas/blob/5723cd28590eb021e2573b06d853fc24f25df3ca/app/shirts/[slug]/page.tsx>).

## 3D-Landing-page-for-Apple-iPhone: landing điện thoại có chọn màu đồng bộ nền section và camera 3D theo cuộn (5/10)

**Là khuôn chuẩn cho:** khuôn landing sản phẩm theo từng section (thiết kế, màn hình, camera, pin, màu, giá) với context màu đổi vật liệu model và nền

[liên kết](https://github.com/codebucks27/3D-Landing-page-for-Apple-iPhone) · `codebucks27/3D-Landing-page-for-Apple-iPhone` · license: Không có (repo không có LICENSE) · ★ 111 (2026-12-18) · đọc mã tại `d778d659`

**Vì sao hay:**

- src/context/ColorContext.js: một context giữ currentColor {color, text, rgbColor} và changeColorContext vừa đặt màu vật liệu Body trên model glTF vừa cập nhật state.
- src/sections/ColorSection.js: section ghim bằng gsap ScrollTrigger (end += offsetWidth+1000), hai nửa nền đổi rgba theo màu hiện tại (độ đục 0.8 và 0.4), tên màu xoay dọc bằng CSS, ẩn nửa phải trên di động.
- src/components/Scene.js: gsap.matchMedia tách điều kiện desktop/mobile, một timeline scrub gắn camera và xoay scene qua nhiều mốc đặt tên (key1, key2, key3), điều chỉnh fov theo chiều rộng cửa sổ.
- pleaseReadThis.txt dặn kiểm giấy phép tài nguyên trước khi dùng thương mại và ghi nguồn model Sketchfab CC-BY-4.0.

**Học được:**

- Một context màu để canvas và nền section luôn đồng bộ.
- Dùng matchMedia cho cấu hình cuộn khác nhau giữa desktop và mobile.
- Ghi nguồn và giấy phép của model 3D ngay trong repo.

**Cách áp dụng:** Đọc ColorContext.js, ColorSection.js, components/Scene.js, pleaseReadThis.txt. Dùng cho landing thiết bị có nhiều màu và vài section kể chuyện.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách làm, không sao chép mã, nội dung hay asset. Model iPhone 13 Pro Max của DatSketch theo CC-BY-4.0 (phải ghi công), tên và nội dung Apple là nhãn hiệu: không dùng lại. Còn mã isMobile viết thiếu dấu ngoặc ở media query, đừng chép nguyên.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 0/2. Đã đọc: `pleaseReadThis.txt`, `src/sections/ColorSection.js`, `src/context/ColorContext.js`, `src/components/Scene.js`.

Nguồn ghim: [pleaseReadThis.txt](<https://github.com/codebucks27/3D-Landing-page-for-Apple-iPhone/blob/d778d6596609b0d8967297b2e2242cd50e679c51/pleaseReadThis.txt>), [src/sections/ColorSection.js](<https://github.com/codebucks27/3D-Landing-page-for-Apple-iPhone/blob/d778d6596609b0d8967297b2e2242cd50e679c51/src/sections/ColorSection.js>), [src/context/ColorContext.js](<https://github.com/codebucks27/3D-Landing-page-for-Apple-iPhone/blob/d778d6596609b0d8967297b2e2242cd50e679c51/src/context/ColorContext.js>), [src/components/Scene.js](<https://github.com/codebucks27/3D-Landing-page-for-Apple-iPhone/blob/d778d6596609b0d8967297b2e2242cd50e679c51/src/components/Scene.js>).
