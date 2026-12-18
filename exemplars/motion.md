<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Chuyển động, hoạt ảnh và video (7 mẫu)

Mẫu thư viện, preset và template chuyển động/video bằng mã có nguyên tắc rõ. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Motion (ex Framer Motion): cơ chế animation (spring/tween mặc định, frameloop, reduced motion) (10/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho thư viện animation UI: mặc định spring cho transform và tween ease cho giá trị khác, vòng lặp khung hình gom theo bước, tôn trọng prefers-reduced-motion.

[liên kết](https://github.com/motiondivision/motion) · `motiondivision/motion` · license: MIT (LICENSE.md; probe/API: MIT) · ★ 36.897 (2026-12-18) · đọc mã tại `95c12c66`

Hồ sơ đầy đủ trong kho: [motion-ex-framer-motion](../22-motion-design-animation/README.md#ch-motion-ex-framer-motion).

**Vì sao hay:**

- default-transitions.ts chọn mặc định theo loại thuộc tính. Transform dùng spring (stiffness 500, damping 25, restSpeed 10). Scale dùng spring gần tới hạn (stiffness 550, damping 30). Các thuộc tính còn lại dùng tween 0.3s với cubic-bezier [0.25, 0.1, 0.35, 1], và keyframes nhiều điểm dùng 0.8s.
- spring.ts có mặc định vật lý riêng cho spring thuần: stiffness 100, damping 10, mass 1. Chế độ duration/bounce có mặc định 800ms, bounce 0.3, kèm cận dưới/trên (duration 0.01s đến 10s, damping tối thiểu 0.05) để spring luôn dừng được.
- acceleratedValues chỉ liệt kê opacity, clipPath, filter, transform cho WAAPI tăng tốc phần cứng. Màu bị loại có chủ ý vì WAAPI trộn sRGB còn JS trộn linear, ngắt giữa chừng sẽ giật.
- batcher.ts chia mỗi khung thành các bước theo thứ tự trong order.ts (setup, read, resolveKeyframes, preUpdate, update, preRender, render, postRender) để tách đọc khỏi ghi DOM, giới hạn delta tối đa 40ms. VisualElement.unmount gọi cancelFrame và gỡ binding.
- Reduced motion: VisualElement.ts hỗ trợ cấu hình never/always/theo hệ thống và chỉ gắn listener matchMedia khi cần. visual-element-target.ts đặt type:false (nhảy thẳng) cho các khoá vị trí và transform (positionalKeys) khi bật giảm chuyển động, các thuộc tính khác như opacity vẫn animate.

**Học được:**

- Chọn mặc định theo thuộc tính: chuyển động vật lý (transform) dùng spring, thay đổi thị giác khác dùng tween ngắn khoảng 0.3s với đường cong ease dịu, nhiều keyframe thì dài hơn.
- Ưu tiên animate transform/opacity (và filter/clipPath nếu cần) để đi đường compositor. Khi giảm chuyển động thì bỏ chuyển động vị trí nhưng giữ fade.
- Gom đọc/ghi layout vào một vòng khung hình có thứ tự cố định, kẹp delta khung (tối đa 40ms) để tab nền không làm nhảy.
- Mọi spring cần ngưỡng dừng (restSpeed, restDelta) và cận thời lượng để không chạy vô hạn.
- Cho cấu hình reduced motion ba trạng thái (user/always/never) thay vì bật tắt cứng.

**Cách áp dụng:** Đọc default-transitions.ts để lấy bảng số mặc định, spring.ts để hiểu tham số spring, rồi VisualElement.ts để bắt chước cách xử lý reduced motion. Khi tự viết animation hoặc đánh giá thư viện, dùng bảng này làm mốc so sánh cho easing/spring mặc định.

**Tránh/giới hạn:** Chỉ học cách làm, không sao chép mã. Khi bật reduced motion mà vẫn animate opacity, nên kiểm lại với người dùng nhạy cảm chuyển động (fade vẫn là chuyển động). Chưa chạy bộ test của repo. Repo lớn (3699 file), không nên đọc cả.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/motion-dom/src/animation/utils/default-transitions.ts`, `packages/motion-dom/src/animation/generators/spring.ts`, `packages/motion-dom/src/animation/waapi/utils/accelerated-values.ts`, `packages/motion-dom/src/frameloop/batcher.ts`, `packages/motion-dom/src/frameloop/order.ts`, `packages/motion-dom/src/render/VisualElement.ts`, `packages/motion-dom/src/render/utils/reduced-motion/index.ts`, `packages/motion-dom/src/animation/interfaces/visual-element-target.ts`.

## react-spring: vật lý spring, preset cấu hình, rafz (10/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho animation spring tách khỏi React: preset tension/friction, bước tích phân 1ms, vòng rAF riêng và công tắc skipAnimation toàn cục.

[liên kết](https://github.com/pmndrs/react-spring) · `pmndrs/react-spring` · license: MIT (LICENSE; API: MIT) · ★ 29.397 (2026-12-18) · đọc mã tại `40c3ce88`

Hồ sơ đầy đủ trong kho: [pmndrs-react-spring](../06-ui-ux-design/README.md#anhkysuai-pmndrs-react-spring).

**Vì sao hay:**

- constants.ts có các preset đặt tên, mass mặc định 1: default tension 170/friction 26, gentle 120/14, wobbly 180/12, stiff 210/20, slow 280/60, molasses 280/120. Số cụ thể và có tên nên dễ chọn theo cảm giác.
- SpringValue.advance(dt) tích phân từng bước 1ms (numSteps = ceil(dt/1)), nên kết quả ổn định với dt bất kỳ. Ngưỡng dừng dựa trên precision tính theo khoảng cách (nhân 0.001 độ chênh, sàn bằng sai số số học) và restVelocity = precision/10; chú thích dẫn một lỗi cụ thể (#2208) khi sai số dấu phẩy động khiến spring không dừng.
- AnimationConfig.ts hỗ trợ cấu hình theo duration/bounce, clamp, decay với velocity ban đầu (vd. kéo thả). Nhánh duration dùng easing riêng nên tween và spring chung một API.
- rafz/src/index.ts là vòng rAF riêng: hàng đợi update/write/onStart/onFrame/onFinish, raf.cancel xoá hàm khỏi mọi hàng đợi, và kẹp delta khung tối đa 64ms (Math.min(64, ts - prevTs), khung đầu 16.667).
- Reduced motion: shared/src/hooks/useReducedMotion.ts nghe matchMedia, đặt skipAnimation toàn cục và gỡ listener khi unmount. Đây là hook tuỳ chọn, không tự động.

**Học được:**

- Tách vòng khung hình khỏi lớp UI: một hàng đợi có thứ tự (đọc/cập nhật/ghi) và kẹp delta lớn.
- Chia spring thành bước nhỏ cố định hoặc tích phân ổn định, và định nghĩa ngưỡng dừng theo khoảng cách + vận tốc, có xử lý sai số số học.
- Cung cấp preset có tên và số cụ thể thay vì để người dùng đoán tension/friction.
- Một công tắc toàn cục skipAnimation cho reduced motion và test; phải gắn nó vào hook nếu muốn tự động.

**Cách áp dụng:** Đọc constants.ts lấy preset, SpringValue.ts (advance, precision) lấy lõi vật lý, rafz/src/index.ts lấy vòng lặp, rồi useReducedMotion.ts để thấy chỗ cần tự nối. Dùng khi chọn thông số spring hoặc viết bộ tích phân spring riêng.

**Tránh/giới hạn:** Reduced motion không tự bật: ứng dụng phải gọi useReducedMotion (hoặc đặt skipAnimation), dễ bị bỏ sót. Thư viện animate giá trị bất kỳ, không tự giới hạn ở transform/opacity nên phải kỷ luật ở lớp dùng. Nhánh mặc định của repo là next. Chưa chạy test (vitest).

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `packages/core/src/constants.ts`, `packages/core/src/SpringValue.ts`, `packages/core/src/AnimationConfig.ts`, `packages/rafz/src/index.ts`, `packages/shared/src/hooks/useReducedMotion.ts`, `packages/shared/src/globals.ts`.

## Animate.css: thư viện keyframe CSS thuần và biến thời lượng (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho bộ animation CSS thuần: biến tuỳ biến thời lượng/độ trễ/lặp, keyframe dựa trên transform/opacity, tắt chuyển động khi reduced motion.

[liên kết](https://github.com/animate-css/animate.css) · `animate-css/animate.css` · license: Hippocratic-2.1 (LICENSE và package.json; không phải OSI, license đạo đức có điều kiện nhân quyền; API ghi NOASSERTION) · ★ 83.140 (2026-12-18) · đọc mã tại `3f8ab233`

**Vì sao hay:**

- source/\_vars.css khai báo --animate-duration: 1s, --animate-delay: 1s, --animate-repeat: 1; \_base.css dựng các lớp faster/fast/slow/slower bằng calc trên biến (chia 2, nhân 0.8, 2, 3), delay-1s tới 5s và repeat-1/2/3.
- Keyframe dùng transform và opacity: fadeInUp.css đi từ opacity 0, translate3d(0, 100%, 0) về opacity 1, translate3d(0, 0, 0); bounce.css đặt timing-function riêng cho từng đoạn bằng cubic-bezier (ví dụ 0.215, 0.61, 0.355, 1 và 0.755, 0.05, 0.855, 0.06) và dùng translate3d + scaleY.
- \_base.css có @media print, (prefers-reduced-motion: reduce) ép animation-duration/transition-duration về 1ms và lặp 1 lần (!important), và ẩn các lớp có 'Out' để không nhấp nháy lại.
- Cấu trúc thư mục source/ chia theo nhóm (attention\_seekers, fading\_entrances, sliding\_exits, ...) mỗi hiệu ứng một file nhỏ, được build bằng PostCSS thành animate.css/animate.min.css/animate.compat.css.

**Học được:**

- Dùng biến CSS làm đòn bẩy duy nhất cho thời lượng/độ trễ/lặp để người dùng chỉnh bằng một dòng.
- Khoá reduced-motion ở một chỗ chung (lớp nền) bằng thời lượng gần 0 thay vì sửa từng keyframe.
- Giữ keyframe chỉ ở transform/opacity và dùng translate3d để tránh reflow.
- Mỗi hiệu ứng một file nhỏ cùng quy ước tên để dễ thêm, dễ build.

**Cách áp dụng:** Đọc source/\_vars.css, source/\_base.css rồi một vài file trong fading\_entrances/ và attention\_seekers/ để học cách tổ chức biến và khoá reduced motion. Dùng làm khuôn khi tự xây bộ lớp tiện ích CSS animation cho dự án.

**Tránh/giới hạn:** License là Hippocratic License 2.1 (SPDX Hippocratic-2.1, không phải OSI, có điều kiện nhân quyền): chỉ rút ra quy tắc và viết lại bằng lời/mã riêng, không chép nguyên file keyframe vào sản phẩm khi chưa rà điều kiện. Commit cuối 2024-07-29 (lâu, không bị archive). Thời lượng 1s mặc định khá dài cho UI hiện đại. Chưa kiểm build/CI.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `LICENSE`, `package.json`, `source/_vars.css`, `source/_base.css`, `source/attention_seekers/bounce.css`, `source/fading_entrances/fadeInUp.css`.

## Remotion: video lập trình bằng React (composition theo khung hình) (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho animation xác định theo số khung hình (frame-driven): mọi giá trị là hàm thuần của frame, composition/sequence tạo cấu trúc thời gian.

[liên kết](https://github.com/remotion-dev/remotion) · `remotion-dev/remotion` · license: Remotion License riêng (LICENSE.md; không phải SPDX/OSI; API ghi NOASSERTION): Free License cho cá nhân, công ty vì lợi nhuận tới 3 nhân viên, phi lợi nhuận, người đang đánh giá; công ty còn lại cần Company License trả phí; cấm sao chép/sửa mã để bán hoặc cấp lại bản phái sinh · ★ 80.190 (2026-12-18) · đọc mã tại `cfb9e064`

Hồ sơ đầy đủ trong kho: [remotion](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026).

**Vì sao hay:**

- spring/index.ts là hàm thuần nhận frame, fps, config, from, to, delay, reverse, durationInFrames và trả về số, không có state hay requestAnimationFrame. Nhờ vậy render lại cùng frame luôn cho cùng kết quả, đúng yêu cầu của render video. Có validateFrame/validateFps ở đầu hàm.
- spring-utils.ts đặt mặc định damping 10, mass 1, stiffness 100 (giống spring thuần của Motion) và từ chối damping <= 0 với lý do rõ (spring sẽ không bao giờ dừng, gây vòng lặp vô hạn). measureSpring tính thời lượng tự nhiên để co giãn về durationInFrames.
- Composition.tsx khai báo cấu trúc video bằng prop: durationInFrames, fps, width, height, hoặc calculateMetadata nhận abortSignal (huỷ được) cho metadata bất đồng bộ. Có zod schema cho props và lazyComponent.
- Sequence.tsx dịch thời gian cục bộ bằng from/durationInFrames, hỗ trợ premountFor/postmountFor, kiểm lỗi bằng thông báo rõ (durationInFrames phải dương, loop cần độ dài hữu hạn). delay-render.ts có delayRender/continueRender kèm timeout để chặn render khi dữ liệu chưa sẵn sàng.

**Học được:**

- Với animation cần tái lập (video, ảnh tĩnh, test snapshot), viết giá trị là hàm thuần của frame, không dùng state/timer; interpolate với extrapolate rõ ràng, spring tính từ frame.
- Bọc thời gian trong cấu trúc Composition (fps, độ dài, kích thước) và Sequence (offset) thay vì rải delay thủ công.
- Có cơ chế chờ tài nguyên (delayRender/continueRender) với timeout để khung hình không bị chụp khi font/ảnh/dữ liệu chưa tải.
- Kiểm đầu vào ở biên (frame, fps, damping > 0) và báo lỗi bằng thông điệp chỉ ra cách sửa.

**Cách áp dụng:** Đọc Composition.tsx để lấy khuôn khai báo, spring/index.ts và spring-utils.ts để lấy cách viết spring thuần theo frame, Sequence.tsx để lấy mô hình offset thời gian. Dùng cho dự án sinh video/ảnh động xác định hoặc khi cần test animation bằng snapshot theo frame.

**Tránh/giới hạn:** License riêng của Remotion, không phải OSI: miễn phí cho cá nhân, công ty vì lợi nhuận tới 3 nhân viên, tổ chức phi lợi nhuận và người đang đánh giá; công ty lớn hơn cần Company License trả phí. Không được sao chép/sửa mã để bán, cho thuê hay cấp lại phái sinh của Remotion. Chỉ học khuôn, đừng chép mã vào sản phẩm có điều kiện. Không có xử lý prefers-reduced-motion vì đầu ra là video, không áp dụng cho UI trực tiếp. Chưa đọc LICENSE ở các gói con (packages/\*) nên có thể có điều khoản riêng.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `LICENSE.md`, `packages/core/src/spring/index.ts`, `packages/core/src/spring/spring-utils.ts`, `packages/core/src/Composition.tsx`, `packages/core/src/Sequence.tsx`, `packages/core/src/delay-render.ts`, `packages/core/src/interpolate.ts`.

## Lenis: cuộn mượt (lerp/easing, reduced motion, dọn dẹp) (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho animation giá trị số dựa trên lerp độc lập tốc độ khung hình, có chế độ dự phòng cho reduced motion và huỷ sạch.

[liên kết](https://github.com/darkroomengineering/lenis) · `darkroomengineering/lenis` · license: MIT (LICENSE; API: MIT) · ★ 17.885 (2026-12-18) · đọc mã tại `8ad191a7`

**Vì sao hay:**

- animate.ts có hai chế độ trong cùng một lớp: tween theo duration và easing, hoặc lerp qua damp(value, to, lerp\*60, deltaTime) có dt nên không phụ thuộc tần số quét. Lerp mặc định 0.1 (lenis.ts). Mỗi chế độ có điều kiện hoàn tất rõ ràng.
- Lerp tiệm cận không bao giờ chạm đích nên animate.ts dùng EPSILON = 0.05 (nhỏ hơn một pixel thiết bị) để chốt về đúng đích. Chú thích kể lại lý do (lỗi wheel delta nhỏ hơn nửa pixel bị trình duyệt làm tròn mất).
- Easing mặc định trong lenis.ts là hàm mũ min(1, 1.001 - 2^(-10t)). Chuyển sang chế độ thời gian khi cung cấp duration hoặc easing (duration mặc định 1 giây nếu chỉ có easing).
- lenis.ts: respectReducedMotion mặc định true. Khi bật, scrollTo lập trình nhảy ngay (immediate), còn cuộn do người dùng thì lerp = 1 (theo sát 1:1, bỏ easing). Có lớp phân biệt hai trường hợp.
- destroy() gỡ từng listener (scroll, scrollend, pointerdown, click), xoá timeout, huỷ instance lồng và các thành phần con (virtualScroll, dimensions).

**Học được:**

- Dùng damp có dt (lerp độc lập khung hình) thay vì nhân hệ số cố định mỗi khung.
- Luôn có ngưỡng chốt đích (epsilon nhỏ hơn đơn vị hiển thị nhỏ nhất) cho animation tiệm cận, để trạng thái isScrolling/onComplete không treo.
- Reduced motion: phân biệt chuyển động do mã (nhảy thẳng) với chuyển động do người dùng điều khiển (bám 1:1, không làm mượt), thay vì tắt hết.
- Mọi listener, timer và instance con đều phải có đường gỡ trong destroy().

**Cách áp dụng:** Đọc animate.ts (khoảng 100 dòng) và maths.ts để lấy mẫu lerp/tween có hoàn tất, rồi đoạn đầu scrollTo và destroy() trong lenis.ts để lấy cách xử lý reduced motion và dọn dẹp. Dùng khi tự viết vòng animation giá trị số hoặc kiểm một thư viện cuộn.

**Tránh/giới hạn:** Lenis đổi vị trí cuộn thật (scrollTop), không phải transform/opacity, nên quy tắc 'chỉ animate compositor' không áp dụng; cuộn tuỳ biến vẫn có rủi ro hỗ trợ tiếp cận và cuộn lồng nhau. Chưa chạy test hay playground. Chưa đọc các gói react/vue/snap.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `packages/core/src/animate.ts`, `packages/core/src/lenis.ts`, `packages/core/src/maths.ts`.

## AutoAnimate (FormKit): chuyển động tự động theo kiểu FLIP bằng WAAPI (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho animation không cấu hình: quan sát thay đổi DOM, tính vị trí cũ/mới rồi chạy FLIP bằng Web Animations API, kèm huỷ/dọn dẹp đầy đủ.

[liên kết](https://github.com/formkit/auto-animate) · `formkit/auto-animate` · license: MIT (LICENSE; API: MIT) · ★ 14.018 (2026-12-18) · đọc mã tại `cdaef566`

**Vì sao hay:**

- src/index.ts dùng MutationObserver, ResizeObserver, IntersectionObserver và các WeakMap (coords, animations, siblings...) để theo dõi phần tử mà không rò bộ nhớ khi phần tử bị gỡ. Mặc định duration 250ms, easing ease-in-out (getOptions).
- Di chuyển dùng FLIP: keyframe từ translate(deltaLeft, deltaTop) về translate(0, 0) qua el.animate(). Thêm phần tử dùng scale(.98) + opacity 0 → 1 và xoá dùng scale(.98) + opacity 1 → 0, duration tuỳ chọn (thêm là x1.5 với ease-in). Phần lớn chuyển động đi qua transform/opacity.
- Reduced motion: autoAnimate() kiểm matchMedia('(prefers-reduced-motion: reduce)') và không bật nếu người dùng chọn giảm; chỉ bỏ qua khi cấu hình tường minh disrespectUserMotionPreference.
- Controller trả về enable/disable/destroy. Disable và destroy huỷ animation đang chạy (cancel, hoặc finish cho phần tử đang bị xoá), xoá debounce/polling, ngắt observer và xoá state. Trước khi animate, animation cũ của phần tử bị cancel. Có 9+ spec e2e (memory.spec.ts, disable.spec.ts, offscreen.spec.ts...).

**Học được:**

- FLIP bằng WAAPI: đo vị trí trước/sau, rồi animate transform từ hiệu số về 0 thay vì animate top/left.
- Lưu state theo phần tử bằng WeakMap để không rò bộ nhớ, và có đường huỷ rõ cho mỗi tài nguyên (observer, timer, animation).
- Tôn trọng reduced motion ở điểm khởi tạo, kèm một lối thoát tường minh có tên rõ nghĩa.
- Giá trị mặc định ngắn gọn (250ms, ease-in-out) và cho phép ghi đè bằng tuỳ chọn hoặc plugin.

**Cách áp dụng:** Đọc hàm animate() và phần khởi tạo autoAnimate() trong src/index.ts để lấy khuôn FLIP và vòng đời, rồi tests/e2e để xem cách kiểm. Dùng khi cần thêm/bớt/sắp xếp lại danh sách mượt mà mà không viết animation tay.

**Tránh/giới hạn:** Đường di chuyển có thể animate cả width/height khi kích thước đổi (không thuần transform), gây layout; đừng khái quát thành 'chỉ transform'. Tự đặt position: relative cho phần tử cha nếu là static, có tác dụng phụ. Chưa chạy test e2e (Playwright). Chưa đọc các binding framework.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `src/index.ts`, `tests/e2e/disable.spec.ts`, `tests/e2e/memory.spec.ts`, `.github/workflows/main.yml`.

## Motion-Primitives: bộ thành phần chuyển động dựng trên Motion (8/10)

**Là khuôn chuẩn cho:** Khuôn cho thư viện thành phần chuyển động nhỏ, tuỳ biến được, đóng gói theo preset variant và cấu hình spring đặt tên, cài kiểu copy-paste.

[liên kết](https://github.com/ibelick/motion-primitives) · `ibelick/motion-primitives` · license: MIT (LICENCE.md; API: MIT) · ★ 7.229 (2026-12-18) · đọc mã tại `120f64f6`

Hồ sơ đầy đủ trong kho: [motion-primitives](../22-motion-design-animation/README.md#ch-motion-primitives).

**Vì sao hay:**

- components/core/ có khoảng 34 file, mỗi file một thành phần (dock, magnetic, tilt, text-effect, in-view, transition-panel...), gọn và độc lập, phù hợp mô hình sao chép vào dự án.
- magnetic.tsx đặt SPRING\_CONFIG = { stiffness: 26.7, damping: 4.1, mass: 0.2 } thành hằng đầu file, cho ghi đè qua springOptions, đồng thời dùng useMotionValue + useSpring (không setState mỗi khung) và gỡ listener mousemove trong cleanup của useEffect. dock.tsx mặc định spring mass 0.1, stiffness 150, damping 12.
- animated-group.tsx định nghĩa các preset spring cụ thể (ví dụ stiffness 300/damping 20, 400/10, 200/15, 300/8); text-effect.tsx có preset blur, fade-in-blur, scale, fade, slide và stagger 0.05; in-view.tsx dùng variants hidden/visible với mặc định chỉ đổi opacity.

**Học được:**

- Đặt cấu hình spring thành hằng có tên ở đầu file và cho phép ghi đè qua prop, thay vì rải số trong JSX.
- Dùng motion value + useSpring cho chuyển động theo con trỏ để tránh render lại, và dọn listener trong cleanup.
- Mô tả hiệu ứng vào/ra bằng cặp variants hidden/visible (có thể ghi đè) và preset đặt tên.
- Một thành phần một file, không phụ thuộc lẫn nhau, để người dùng sao chép được.

**Cách áp dụng:** Đọc magnetic.tsx, animated-group.tsx và text-effect.tsx để lấy cách khai báo preset và spring, rồi in-view.tsx để lấy mẫu kích hoạt theo vùng nhìn. Dùng làm khuôn khi viết thư viện thành phần chuyển động trên Motion cho dự án.

**Tránh/giới hạn:** Không thấy xử lý prefers-reduced-motion trong components, hooks, lib, app (đã grep, không có kết quả): agent phải tự thêm (MotionConfig reducedMotion hoặc useReducedMotion của Motion). Một số hiệu ứng animate blur/filter và chiều rộng/cao (text-roll, spotlight, magnetic có tính width/height khi đo) nên không phải lúc nào cũng chỉ transform/opacity. Mô hình copy-paste nghĩa là không có test; chưa đọc cli/ hoặc registry. Chưa kiểm demo trang web.

Điểm: nổi tiếng 2/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENCE.md`, `components/core/magnetic.tsx`, `components/core/dock.tsx`, `components/core/animated-group.tsx`, `components/core/text-effect.tsx`, `components/core/in-view.tsx`.
