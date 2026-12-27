<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Chuyển động, hoạt ảnh và video (18 mẫu)

Mẫu thư viện, preset và template chuyển động/video bằng mã có nguyên tắc rõ. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## 3b1b/manim (ManimGL): lõi hoạt ảnh tối giản và scene mẫu thực hành (10/10)

**Là khuôn chuẩn cho:** Cùng ý tưởng với bản cộng đồng nhưng cực tối giản (244 dòng animation.py, 109 dòng rate\_functions.py) và có file scene mẫu để học.

[liên kết](https://github.com/3b1b/manim/blob/fafa083a4fb274bba9cabde0b6e2f50ba6da0622/manimlib/animation/animation.py) · `3b1b/manim` · license: MIT (LICENSE.md đọc thật: MIT License, Copyright 2020-2026 3Blue1Brown LLC) · ★ 97.889 (2026-12-18) · đọc mã tại `fafa083a`

Hồ sơ đầy đủ trong kho: [manimgl](../22-motion-design-animation/README.md#ch-manimgl).

**Vì sao hay:**

- manimlib/utils/rate\_functions.py (109 dòng): toàn hàm thuần, `smooth` có comment toán học ('Zero first and second derivatives at t=0 and t=1'), `squish_rate_func` tạo hàm mới từ hàm có sẵn.
- manimlib/animation/animation.py (244 dòng): hằng `DEFAULT_ANIMATION_RUN_TIME = 1.0`, mỗi tham số trong `__init__` có comment (lag\_ratio, time\_span, remover); `begin()` ghi rõ 'As much initialization as possible ... should live in this method'.
- example\_scenes.py (736 dòng, 12 scene): đầu file ghi cách chạy (`manimgl example_scenes.py OpeningManimExample`) và các cờ -s/-w/-o/-n; mỗi scene minh hoạ một nhóm API.

**Học được:**

- Giữ rate function là hàm một biến, tạo biến thể bằng hàm bậc cao.
- Chuyển khởi tạo nặng vào begin(), giữ \_\_init\_\_ nhẹ.
- Kèm file scene mẫu chạy được bằng một lệnh, để học bằng ví dụ.

**Cách áp dụng:** Đọc rate\_functions.py rồi animation.py rồi example\_scenes.py. Dùng khi cần khuôn gọn để tự viết lõi hoạt ảnh; muốn kiểu và tài liệu đầy đủ thì xem mẫu Manim Community.

**Tránh/giới hạn:** Ít tài liệu hơn bản cộng đồng; API khác (ShowCreation so với Create) và phụ thuộc OpenGL/shader; chưa chạy scene (cần cài đặt). Không sao chép logo/tài nguyên. Hai repo là hai nhánh khác nhau cùng nguồn gốc.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `manimlib/utils/rate_functions.py`, `manimlib/animation/animation.py`, `example_scenes.py`, `LICENSE.md`.

Nguồn ghim: [manimlib/utils/rate\_functions.py](<https://github.com/3b1b/manim/blob/fafa083a4fb274bba9cabde0b6e2f50ba6da0622/manimlib/utils/rate_functions.py>), [manimlib/animation/animation.py](<https://github.com/3b1b/manim/blob/fafa083a4fb274bba9cabde0b6e2f50ba6da0622/manimlib/animation/animation.py>), [example\_scenes.py](<https://github.com/3b1b/manim/blob/fafa083a4fb274bba9cabde0b6e2f50ba6da0622/example_scenes.py>).

## anime.js: hợp đồng hành vi, test xác định và benchmark (10/10)

**Là khuôn chuẩn cho:** Khuôn kiểm thử engine hoạt ảnh: hợp đồng hành vi có cờ todo, đồng hồ giả để xác định, benchmark so sánh hai phiên bản.

[liên kết](https://github.com/juliangarnier/anime/blob/271ec6787976305647d63cb4d406a8b3ca4fe447/tests/README.md) · `juliangarnier/anime` · license: MIT (LICENSE.md thật, Copyright 2025 Julian Garnier) · ★ 76.083 (2026-12-18) · đọc mã tại `271ec678`

Hồ sơ đầy đủ trong kho: [anime-js](../22-motion-design-animation/README.md#ch-anime-js).

**Vì sao hay:**

- tests/README.md tách rõ: suite trình duyệt (tests/suites, 36 file, dùng DOM thật), test Node với đồng hồ giả (engine-scheduler.test.mjs 1117 dòng, pipeline.test.mjs 563 dòng) và contracts.test.mjs (2474 dòng).
- contracts.test.mjs có quy ước todo: hợp đồng chưa đạt được ghi nhận nhưng không làm hỏng chạy, bỏ cờ khi sửa xong: ghi nợ hành vi mà không nới cổng.
- 'npm test' chạy full-runner.mjs: build, kiểm kiểu nguồn/ví dụ/consumer (có và không strict), test trên nguồn lẫn bản build, rồi mọi test trình duyệt; lỗi một bước không che bước sau và exit code tổng hợp.
- Benchmark hiệu năng tách khỏi test chính (test:perf) vì phụ thuộc máy; mọi benchmark chạy trên cả hai phiên bản và kiểm đầu ra; engine.js đọc được có pauseOnDocumentHidden mặc định true.

**Học được:**

- Tách test tính tất định (đồng hồ cấp tay) khỏi test thời gian thực của trình duyệt.
- Viết hợp đồng hành vi cho refactor; hành vi còn thiếu đánh dấu todo thay vì xóa test.
- Chạy test trên cả mã nguồn và bản build; benchmark phải kiểm đúng đầu ra trước khi đo.
- Không đưa benchmark phụ thuộc máy vào cổng bắt buộc.

**Cách áp dụng:** Đọc tests/README.md, package.json (scripts) rồi mở đầu tests/node/contracts.test.mjs và engine-scheduler.test.mjs. Áp dụng khi dự án có engine hoạt ảnh/timer cần test lặp lại được.

**Tránh/giới hạn:** Chưa chạy bất kỳ test hay benchmark ('tuyên bố, chưa tự đo'). Chưa đọc hết 36 suite. Nhãn hiệu/ví dụ/asset của anime.js không sao chép. Hồ sơ catalog anime-js đã có; mục này chỉ về chiến lược test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE.md`, `tests/README.md`, `package.json`, `tests/node/contracts.test.mjs`, `src/engine/engine.js`.

Nguồn ghim: [tests/README.md](<https://github.com/juliangarnier/anime/blob/271ec6787976305647d63cb4d406a8b3ca4fe447/tests/README.md>), [package.json](<https://github.com/juliangarnier/anime/blob/271ec6787976305647d63cb4d406a8b3ca4fe447/package.json>), [tests/node/contracts.test.mjs](<https://github.com/juliangarnier/anime/blob/271ec6787976305647d63cb4d406a8b3ca4fe447/tests/node/contracts.test.mjs>), [src/engine/engine.js](<https://github.com/juliangarnier/anime/blob/271ec6787976305647d63cb4d406a8b3ca4fe447/src/engine/engine.js>).

## Manim Community: Animation API có tài liệu đầy đủ, rate function có kiểu và decorator (10/10)

**Là khuôn chuẩn cho:** Thư viện hoạt ảnh toán học có lớp Animation, nhóm hoạt ảnh và hàm tốc độ được gõ kiểu, tài liệu hoá bằng ví dụ chạy được.

[liên kết](https://github.com/ManimCommunity/manim/blob/637c86fd63af247eee6adde55fb9280a8e2ac422/manim/animation/animation.py) · `ManimCommunity/manim` · license: MIT (LICENSE: Copyright 2018 3Blue1Brown LLC; LICENSE.community: Copyright 2024 Manim Community Developers; đều đọc thật) · ★ 44.417 (2026-12-18) · đọc mã tại `637c86fd`

Hồ sơ đầy đủ trong kho: [manim-community](../22-motion-design-animation/README.md#ch-manim-community).

**Vì sao hay:**

- manim/utils/rate\_functions.py (525 dòng): `RateFunction(Protocol)` và decorator `unit_interval` ép t<0 về 0 và t>1 về 1, `__all__` liệt kê rõ hàm công khai, docstring đầu module có ví dụ `.. manim::` chạy được.
- manim/animation/composition.py: hằng `DEFAULT_LAGGED_START_LAG_RATIO: float = 0.05` có kiểu, `AnimationGroup.begin` ném ValueError rõ ('Please add at least one subanimation'), docstring numpy giải thích lag\_ratio không đổi tổng thời lượng.
- manim/animation/animation.py (768 dòng): docstring tham số đầy đủ (run\_time, rate\_func, remover, suspend\_mobject\_updating), có `set_default` cho giá trị mặc định cấp lớp và lớp `Wait`/`Add` kế thừa với begin/finish/interpolate.

**Học được:**

- Rate function là hàm thuần [0,1]→[0,1], dùng decorator bảo vệ miền thay vì kiểm tra ở mỗi hàm.
- Tham số hoạt ảnh thống nhất: run\_time, rate\_func, lag\_ratio, remover.
- Docstring chứa ví dụ chạy được, kiểm cùng tài liệu.
- Lỗi đầu vào báo thông điệp nêu cách sửa.

**Cách áp dụng:** Đọc rate\_functions.py, rồi composition.py, rồi animation.py. Dùng làm khuôn cho engine hoạt ảnh/timeline tự viết (Python hoặc TS).

**Tránh/giới hạn:** Repo lớn (mobject, renderer OpenGL); chỉ đọc 3 file. Có ghi chú TODO ParamSpec; lớp nhiều mức kế thừa. Không sao chép logo/ảnh. LICENSE gốc ghi Copyright 3Blue1Brown LLC 2018 và LICENSE.community ghi Manim Community Developers 2024, đều MIT. Chưa chạy test (tests/ có opengl, module...).

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `manim/utils/rate_functions.py`, `manim/animation/composition.py`, `manim/animation/animation.py`, `LICENSE`, `LICENSE.community`.

Nguồn ghim: [manim/utils/rate\_functions.py](<https://github.com/ManimCommunity/manim/blob/637c86fd63af247eee6adde55fb9280a8e2ac422/manim/utils/rate_functions.py>), [manim/animation/composition.py](<https://github.com/ManimCommunity/manim/blob/637c86fd63af247eee6adde55fb9280a8e2ac422/manim/animation/composition.py>), [manim/animation/animation.py](<https://github.com/ManimCommunity/manim/blob/637c86fd63af247eee6adde55fb9280a8e2ac422/manim/animation/animation.py>).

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

Nguồn ghim: [packages/motion-dom/src/animation/utils/default-transitions.ts](<https://github.com/motiondivision/motion/blob/95c12c662dafdc03a923567d930a132b33e585f4/packages/motion-dom/src/animation/utils/default-transitions.ts>), [packages/motion-dom/src/animation/generators/spring.ts](<https://github.com/motiondivision/motion/blob/95c12c662dafdc03a923567d930a132b33e585f4/packages/motion-dom/src/animation/generators/spring.ts>), [packages/motion-dom/src/animation/waapi/utils/accelerated-values.ts](<https://github.com/motiondivision/motion/blob/95c12c662dafdc03a923567d930a132b33e585f4/packages/motion-dom/src/animation/waapi/utils/accelerated-values.ts>), [packages/motion-dom/src/frameloop/batcher.ts](<https://github.com/motiondivision/motion/blob/95c12c662dafdc03a923567d930a132b33e585f4/packages/motion-dom/src/frameloop/batcher.ts>), [packages/motion-dom/src/render/VisualElement.ts](<https://github.com/motiondivision/motion/blob/95c12c662dafdc03a923567d930a132b33e585f4/packages/motion-dom/src/render/VisualElement.ts>), [packages/motion-dom/src/animation/interfaces/visual-element-target.ts](<https://github.com/motiondivision/motion/blob/95c12c662dafdc03a923567d930a132b33e585f4/packages/motion-dom/src/animation/interfaces/visual-element-target.ts>).

## lottie-web: vòng lặp rAF dùng chung, pool đối tượng và đăng ký renderer theo mô-đun (10/10)

**Là khuôn chuẩn cho:** Bộ phát hoạt ảnh vector đa renderer với một vòng rAF chung, pool tái sử dụng và build nhẹ theo renderer.

[liên kết](https://github.com/airbnb/lottie-web/blob/bede03d25d232826e0c9dca1733d542d8a7754fb/player/js/animation/AnimationManager.js) · `airbnb/lottie-web` · license: MIT (LICENSE.md đọc thật: The MIT License (MIT), Copyright 2015 Bodymovin) · ★ 33.141 (2026-12-18) · đọc mã tại `bede03d2`

Hồ sơ đầy đủ trong kho: [lottie-web](../22-motion-design-animation/README.md#ch-lottie-web).

**Vì sao hay:**

- AnimationManager.js dùng một `requestAnimationFrame(resume)` chung cho mọi animation; vòng chỉ tiếp tục khi `playingAnimationsNum && !_isFrozen`, ngược lại đặt `_stopped = true`; animation báo `_active`/`_idle` để đếm số đang chạy.
- `registerAnimation` trả lại animation cũ nếu cùng element (tránh trùng lặp); sự kiện 'destroy' gỡ khỏi danh sách.
- pool\_factory.js (44 dòng): pool đối tượng với `newElement`/`release`, tự nhân đôi (`pooling.double(pool)`) khi đầy, có callback `_release` dọn đối tượng.
- modules/svg\_light.js (25 dòng): bản build nhẹ chỉ đăng ký renderer 'svg' và 6 shape modifier qua `registerRenderer`/`registerModifier`, tách khỏi canvas/html.

**Học được:**

- Một vòng rAF chung, tự dừng khi không còn animation đang chạy.
- Tái sử dụng đối tượng nóng bằng pool tự mở rộng thay vì cấp phát mỗi khung.
- Cấu trúc đăng ký renderer/modifier theo mô-đun để cho phép build nhẹ.
- Dùng sự kiện nội bộ (\_active/\_idle/destroy) để quản lý đếm và dọn dẹp.

**Cách áp dụng:** Đọc AnimationManager.js, rồi pool\_factory.js, rồi modules/svg\_light.js. Học khi viết bộ phát hoạt ảnh/hiệu ứng tự lo vòng lặp khung hình.

**Tránh/giới hạn:** Mã kiểu ES5 cũ (var, IIFE) và nhiều file kế thừa theo nguyên mẫu; chỉ đọc 3 file chính, chưa đọc renderer/expressions/DataManager. Không sao chép file hoạt ảnh Lottie mẫu hay tên thương hiệu Airbnb. LICENSE ghi 'Copyright (c) 2015 Bodymovin'. Chưa chạy test hoạt ảnh (testAnimations.yml).

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `player/js/animation/AnimationManager.js`, `player/js/utils/pooling/pool_factory.js`, `player/js/modules/svg_light.js`, `LICENSE.md`.

Nguồn ghim: [player/js/animation/AnimationManager.js](<https://github.com/airbnb/lottie-web/blob/bede03d25d232826e0c9dca1733d542d8a7754fb/player/js/animation/AnimationManager.js>), [player/js/utils/pooling/pool\_factory.js](<https://github.com/airbnb/lottie-web/blob/bede03d25d232826e0c9dca1733d542d8a7754fb/player/js/utils/pooling/pool_factory.js>), [player/js/modules/svg\_light.js](<https://github.com/airbnb/lottie-web/blob/bede03d25d232826e0c9dca1733d542d8a7754fb/player/js/modules/svg_light.js>).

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

Nguồn ghim: [LICENSE](<https://github.com/pmndrs/react-spring/blob/40c3ce882117b05f8f597e00026ba385d218bc04/LICENSE>), [packages/core/src/constants.ts](<https://github.com/pmndrs/react-spring/blob/40c3ce882117b05f8f597e00026ba385d218bc04/packages/core/src/constants.ts>), [packages/core/src/SpringValue.ts](<https://github.com/pmndrs/react-spring/blob/40c3ce882117b05f8f597e00026ba385d218bc04/packages/core/src/SpringValue.ts>), [packages/core/src/AnimationConfig.ts](<https://github.com/pmndrs/react-spring/blob/40c3ce882117b05f8f597e00026ba385d218bc04/packages/core/src/AnimationConfig.ts>), [packages/rafz/src/index.ts](<https://github.com/pmndrs/react-spring/blob/40c3ce882117b05f8f597e00026ba385d218bc04/packages/rafz/src/index.ts>), [packages/shared/src/hooks/useReducedMotion.ts](<https://github.com/pmndrs/react-spring/blob/40c3ce882117b05f8f597e00026ba385d218bc04/packages/shared/src/hooks/useReducedMotion.ts>).

## Motion Canvas: luồng generator và all/join (10/10)

**Là khuôn chuẩn cho:** Khuôn mô hình hoạt ảnh theo mã bằng generator: đồng thời, chờ, và tiến thời gian theo khung hình.

[liên kết](https://github.com/motion-canvas/motion-canvas/blob/7b91435c301d530351dcf5ebb91dd139c002e405/packages/core/src/threading/threads.ts) · `motion-canvas/motion-canvas` · license: MIT (LICENSE thật, Copyright 2022 motion-canvas) · ★ 21.323 (2026-12-18) · đọc mã tại `7b91435c`

Hồ sơ đầy đủ trong kho: [motion-canvas](../22-motion-design-animation/README.md#ch-motion-canvas).

**Vì sao hay:**

- threads.ts (115 dòng): vòng lặp mỗi khung duyệt hàng đợi thread, thread nào trả generator con thì thành thread con, trả giá trị thì chờ, trả undefined thì kết thúc khung bằng yield; deltaTime lấy từ usePlayback().
- join.ts (77 dòng): chờ tất cả hoặc bất kỳ task, rồi đặt thời gian cha bằng max(thời gian bắt đầu, thời gian con): đồng bộ đồng hồ nhiều luồng.
- all.ts chỉ ~10 dòng thân hàm: yield từng task rồi yield\* join(...tasks): thành phần cao cấp dựng trên nguyên thủy thấp; flow/ có 13 file (all, any, chain, delay, loop, sequence...).
- Có test đi kèm cạnh mã: cancel.test.ts, join.test.ts (86 dòng), threads.test.ts (127 dòng), scheduling.test.ts; chú thích TSDoc có ví dụ chạy được và mốc thời gian.

**Học được:**

- Dùng generator làm đơn vị hoạt ảnh; 'yield' là ranh giới khung hình.
- Dựng all/any/chain/delay trên hai nguyên thủy spawn+join thay vì viết lại bộ lập lịch.
- Theo dõi thời gian từng luồng riêng và hợp nhất khi join, để kết quả tất định khi dựng video.
- Mỗi nguyên thủy điều khiển luồng có test cạnh file.

**Cách áp dụng:** Đọc packages/core/src/threading/threads.ts, join.ts rồi flow/all.ts và test cạnh đó. Áp dụng khi thiết kế DSL timeline/video lập trình được cần xuất khung tất định.

**Tránh/giới hạn:** Chưa đọc lớp Thread.ts và phần render 2d/ffmpeg. Chưa chạy test. Phụ thuộc mô hình generator của TypeScript; không phù hợp nếu cần chỉnh tay bằng GUI.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `packages/core/src/threading/threads.ts`, `packages/core/src/threading/join.ts`, `packages/core/src/flow/all.ts`, `packages/core/src/threading/threads.test.ts`.

Nguồn ghim: [packages/core/src/threading/threads.ts](<https://github.com/motion-canvas/motion-canvas/blob/7b91435c301d530351dcf5ebb91dd139c002e405/packages/core/src/threading/threads.ts>), [packages/core/src/threading/join.ts](<https://github.com/motion-canvas/motion-canvas/blob/7b91435c301d530351dcf5ebb91dd139c002e405/packages/core/src/threading/join.ts>), [packages/core/src/flow/all.ts](<https://github.com/motion-canvas/motion-canvas/blob/7b91435c301d530351dcf5ebb91dd139c002e405/packages/core/src/flow/all.ts>).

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

Nguồn ghim: [LICENSE](<https://github.com/animate-css/animate.css/blob/3f8ab233dbbd9d2fe577528d2296382954be3d1a/LICENSE>), [source/\_vars.css](<https://github.com/animate-css/animate.css/blob/3f8ab233dbbd9d2fe577528d2296382954be3d1a/source/_vars.css>), [source/\_base.css](<https://github.com/animate-css/animate.css/blob/3f8ab233dbbd9d2fe577528d2296382954be3d1a/source/_base.css>), [source/attention\_seekers/bounce.css](<https://github.com/animate-css/animate.css/blob/3f8ab233dbbd9d2fe577528d2296382954be3d1a/source/attention_seekers/bounce.css>), [source/fading\_entrances/fadeInUp.css](<https://github.com/animate-css/animate.css/blob/3f8ab233dbbd9d2fe577528d2296382954be3d1a/source/fading_entrances/fadeInUp.css>).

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

Nguồn ghim: [LICENSE.md](<https://github.com/remotion-dev/remotion/blob/cfb9e0643223e9bdd38e45196824fa9d744f92ac/LICENSE.md>), [packages/core/src/spring/index.ts](<https://github.com/remotion-dev/remotion/blob/cfb9e0643223e9bdd38e45196824fa9d744f92ac/packages/core/src/spring/index.ts>), [packages/core/src/spring/spring-utils.ts](<https://github.com/remotion-dev/remotion/blob/cfb9e0643223e9bdd38e45196824fa9d744f92ac/packages/core/src/spring/spring-utils.ts>), [packages/core/src/Composition.tsx](<https://github.com/remotion-dev/remotion/blob/cfb9e0643223e9bdd38e45196824fa9d744f92ac/packages/core/src/Composition.tsx>), [packages/core/src/Sequence.tsx](<https://github.com/remotion-dev/remotion/blob/cfb9e0643223e9bdd38e45196824fa9d744f92ac/packages/core/src/Sequence.tsx>), [packages/core/src/delay-render.ts](<https://github.com/remotion-dev/remotion/blob/cfb9e0643223e9bdd38e45196824fa9d744f92ac/packages/core/src/delay-render.ts>).

## PixiJS Ticker: ưu tiên cập nhật, danh sách liên kết và giới hạn delta khung hình (9/10)

**Là khuôn chuẩn cho:** Vòng lặp khung hình có ưu tiên callback, tách thời gian thô và thời gian đã chuẩn hoá.

[liên kết](https://github.com/pixijs/pixijs/blob/e2e81e34a2fc15c4dadc2c35261132a38ec8940d/src/ticker/Ticker.ts) · `pixijs/pixijs` · license: MIT (LICENSE đọc thật: The MIT License, Copyright 2013-2023 Mathew Groves, Chad Engler) · ★ 49.164 (2026-12-18) · đọc mã tại `e2e81e34`

Hồ sơ đầy đủ trong kho: [pixijs-pixijs](../22-motion-design-animation/README.md#anhkysuai-2026-11-23-pixijs-pixijs).

**Vì sao hay:**

- const.ts: enum `UPDATE_PRIORITY` với giá trị cụ thể (INTERACTION=50, HIGH=25, NORMAL=0, LOW=-25, UTILITY=-50) và comment nói rõ lớp nào dùng mức nào.
- TickerListener.ts (136 dòng): danh sách liên kết hai chiều sắp theo priority; `emit` lưu `next` trước khi chạy và có phân biệt soft/hard destroy ('Soft-destroying should remove...') để gỡ callback an toàn khi đang duyệt.
- Ticker.ts: `deltaMS` (đã giới hạn và nhân speed) và `elapsedMS` (thô) được tách và tài liệu hoá; `targetFPMS = 0.06`, `_maxElapsedMS = 100` chặn bước nhảy lớn sau khi tab bị tạm dừng; `speed` hỗ trợ chậm/nhanh.

**Học được:**

- Tách thời gian thô và thời gian đã chuẩn hoá (cap, speed) để hoạt ảnh không nhảy cóc.
- Dùng danh sách liên kết có priority để gỡ callback trong lúc emit mà không hỏng vòng lặp.
- Đặt tên mức ưu tiên bằng enum có comment người dùng.

**Cách áp dụng:** Đọc const.ts, rồi TickerListener.ts, rồi các phần deltaMS/maxFPS/minFPS của Ticker.ts. Dùng khi viết vòng lặp game/hoạt ảnh tuỳ biến.

**Tránh/giới hạn:** Ticker.ts dài 915 dòng nhưng chỉ đọc có chọn lọc (grep và một đoạn); chưa đọc kỹ phần `_tick` và `add`. Chưa chạy test. Chú ý repo dùng `public enum` (không phải kiểu Biome 'don't use enums' như ở nơi khác).

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/ticker/const.ts`, `src/ticker/TickerListener.ts`, `src/ticker/Ticker.ts`, `LICENSE`.

Nguồn ghim: [src/ticker/const.ts](<https://github.com/pixijs/pixijs/blob/e2e81e34a2fc15c4dadc2c35261132a38ec8940d/src/ticker/const.ts>), [src/ticker/TickerListener.ts](<https://github.com/pixijs/pixijs/blob/e2e81e34a2fc15c4dadc2c35261132a38ec8940d/src/ticker/TickerListener.ts>), [src/ticker/Ticker.ts](<https://github.com/pixijs/pixijs/blob/e2e81e34a2fc15c4dadc2c35261132a38ec8940d/src/ticker/Ticker.ts>).

## Magic UI: thành phần chuyển động đăng ký qua registry (marquee CSS, border-beam dùng motion) (9/10)

**Là khuôn chuẩn cho:** Thành phần React/Tailwind phân phối qua registry shadcn: chuyển động bằng CSS biến và bằng thư viện motion.

[liên kết](https://github.com/magicuidesign/magicui/blob/6874efdc42dec5d5d52005743abc69bf0e8c9fe7/apps/www/registry/magicui/marquee.tsx) · `magicuidesign/magicui` · license: MIT (LICENSE.md đọc thật: MIT License, Copyright Magic UI) · ★ 24.289 (2026-12-18) · đọc mã tại `6874efdc`

Hồ sơ đầy đủ trong kho: [magic-ui](../22-motion-design-animation/README.md#ch-magic-ui).

**Vì sao hay:**

- marquee.tsx (77 dòng): chạy bằng CSS (`animate-marquee`, `animate-marquee-vertical`), props có JSDoc và @default (`repeat = 4`, `reverse`, `pauseOnHover`, `vertical`), và có `motion-reduce:animate-none` cho người tắt hoạt ảnh.
- border-beam.tsx (107 dòng): dùng `motion/react` với `offsetPath`/`offsetDistance` và `repeat: Infinity, ease: 'linear'`; mọi tham số (size, duration, delay, colorFrom/colorTo) có mặc định và JSDoc; cho phép ghi đè `transition`.
- registry.json khai báo `cssVars.theme` cho marquee (`"animate-marquee": "marquee var(--duration) infinite linear"`) và dependencies `motion` cho border-beam: người dùng CLI nhận đúng biến và gói.
- AGENTS.md chỉ là bản Ultracite chung (a11y, TS, React), không đặc thù cho thành phần chuyển động.

**Học được:**

- Khai báo tốc độ/độ rộng bằng biến CSS (`--duration`, `--gap`) và cho người dùng ghi đè qua className.
- Cung cấp `motion-reduce` trong từng thành phần lặp vô hạn.
- Mô tả mỗi thành phần trong registry (files, cssVars, dependencies) để cài được bằng một lệnh.

**Cách áp dụng:** Đọc marquee.tsx, border-beam.tsx, rồi mục tương ứng trong registry.json. Dùng làm khuôn cho thư viện thành phần hoạt ảnh phân phối theo registry.

**Tránh/giới hạn:** border-beam.tsx không có xử lý reduced-motion (chỉ marquee có `motion-reduce`) nên cần tự thêm khi bắt chước. AGENTS.md là boilerplate Ultracite, đừng coi là chỉ dẫn riêng của dự án. Không sao chép logo/ảnh/nội dung thương hiệu Magic UI. Chưa chạy dự án.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `apps/www/registry/magicui/marquee.tsx`, `apps/www/registry/magicui/border-beam.tsx`, `registry.json`, `AGENTS.md`, `LICENSE.md`.

Nguồn ghim: [apps/www/registry/magicui/marquee.tsx](<https://github.com/magicuidesign/magicui/blob/6874efdc42dec5d5d52005743abc69bf0e8c9fe7/apps/www/registry/magicui/marquee.tsx>), [apps/www/registry/magicui/border-beam.tsx](<https://github.com/magicuidesign/magicui/blob/6874efdc42dec5d5d52005743abc69bf0e8c9fe7/apps/www/registry/magicui/border-beam.tsx>), [registry.json](<https://github.com/magicuidesign/magicui/blob/6874efdc42dec5d5d52005743abc69bf0e8c9fe7/registry.json>).

## Lenis: cuộn mượt (lerp/easing, reduced motion, dọn dẹp) (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho animation giá trị số dựa trên lerp độc lập tốc độ khung hình, có chế độ dự phòng cho reduced motion và huỷ sạch.

[liên kết](https://github.com/darkroomengineering/lenis) · `darkroomengineering/lenis` · license: MIT (LICENSE; API: MIT) · ★ 17.885 (2026-12-18) · đọc mã tại `8ad191a7`

Hồ sơ đầy đủ trong kho: [darkroomengineering-lenis](../22-motion-design-animation/README.md#ch-lenis).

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

Nguồn ghim: [LICENSE](<https://github.com/darkroomengineering/lenis/blob/8ad191a7ac511db8a93efc1864d03fcd88daafe3/LICENSE>), [packages/core/src/animate.ts](<https://github.com/darkroomengineering/lenis/blob/8ad191a7ac511db8a93efc1864d03fcd88daafe3/packages/core/src/animate.ts>), [packages/core/src/lenis.ts](<https://github.com/darkroomengineering/lenis/blob/8ad191a7ac511db8a93efc1864d03fcd88daafe3/packages/core/src/lenis.ts>), [packages/core/src/maths.ts](<https://github.com/darkroomengineering/lenis/blob/8ad191a7ac511db8a93efc1864d03fcd88daafe3/packages/core/src/maths.ts>).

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

Nguồn ghim: [LICENSE](<https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/LICENSE>), [src/index.ts](<https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/src/index.ts>), [tests/e2e/disable.spec.ts](<https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/tests/e2e/disable.spec.ts>), [tests/e2e/memory.spec.ts](<https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/tests/e2e/memory.spec.ts>), [.github/workflows/main.yml](<https://github.com/formkit/auto-animate/blob/cdaef5660220f562770f84fec6733a13b97438e8/.github/workflows/main.yml>).

## tween.js: AGENTS.md + NOTES.md + dev-docs đánh số (9/10)

**Là khuôn chuẩn cho:** Khuôn ghi nhớ quyết định/lỗi cho thư viện tween: AGENTS.md trỏ NOTES.md, mỗi bài điều tra là một dev-doc đánh số có trạng thái; kèm khuôn Group cập nhật theo lô.

[liên kết](https://github.com/tweenjs/tween.js/blob/09f2a635d7021d4f0c6be50a182ebc5be79ee2ba/AGENTS.md) · `tweenjs/tween.js` · license: MIT (LICENSE thật: MIT, bản quyền Tween.js authors; easing equations Copyright 2001 Robert Penner; probe ghi NOASSERTION) · ★ 10.183 (2026-12-18) · đọc mã tại `09f2a635`

Hồ sơ đầy đủ trong kho: [tweenjs-tween-js](../22-motion-design-animation/README.md#ch-tween).

**Vì sao hay:**

- AGENTS.md chỉ 16 dòng, ra lệnh một việc: đọc NOTES.md trước, rồi quy định mọi ghi chú mới vào dev-docs/ đánh số 01, 02...
- NOTES.md (59 dòng) là chỉ mục dẫn tới dev-docs và ghi quy ước; dev-docs có 9 file (01..10, thiếu 04), cả 9 kết thúc bằng dòng trạng thái '✅ Implemented'.
- dev-docs/01-timeline-update-scrub-detection.md có cấu trúc Problem / ví dụ cụ thể (target1 nhảy y=200 ở khung đầu) / Root cause: lỗi hoạt ảnh được ghi bằng ca tái hiện số liệu, kiểm được.
- src/Group.ts: update() chạy theo 'lô', tween thêm trong lúc update chờ lô kế; chú thích nêu rõ hành vi khi xóa giữa chừng, và add() gỡ tween khỏi nhóm cũ để một tween chỉ thuộc một nhóm.

**Học được:**

- Đặt AGENTS.md ngắn, một lệnh 'đọc NOTES.md trước', để tri thức dài ở file riêng có chỉ mục.
- Mỗi lần sửa lỗi thời gian/phát lại: viết dev-doc đánh số theo mẫu vấn đề, ví dụ số, nguyên nhân gốc, kết thúc bằng trạng thái.
- Vòng cập nhật hoạt ảnh nên tách lô để thêm/xóa trong lúc lặp không gây hành vi mơ hồ; ghi hợp đồng đó vào chú thích.

**Cách áp dụng:** Đọc AGENTS.md, NOTES.md rồi dev-docs/01 và 02, sau đó src/Group.ts. Bắt chước khuôn nhật ký quyết định đánh số cho thư viện chuyển động/timeline; bắt chước khuôn lô trong vòng update của bộ lập lịch hoạt ảnh.

**Tránh/giới hạn:** Không sao chép tên dự án hay ảnh trong assets/. Chưa chạy test (4112 dòng src/tests.ts, e2e Playwright) nên không xác nhận độ xanh. LICENSE đọc được là MIT kèm ghi chú bản quyền công thức easing của Robert Penner.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `NOTES.md`, `LICENSE`, `src/Group.ts`, `dev-docs/01-timeline-update-scrub-detection.md`, `dev-docs/08-timescaler.md`, `.github/workflows/tests.yml`.

Nguồn ghim: [AGENTS.md](<https://github.com/tweenjs/tween.js/blob/09f2a635d7021d4f0c6be50a182ebc5be79ee2ba/AGENTS.md>), [NOTES.md](<https://github.com/tweenjs/tween.js/blob/09f2a635d7021d4f0c6be50a182ebc5be79ee2ba/NOTES.md>), [src/Group.ts](<https://github.com/tweenjs/tween.js/blob/09f2a635d7021d4f0c6be50a182ebc5be79ee2ba/src/Group.ts>), [dev-docs/01-timeline-update-scrub-detection.md](<https://github.com/tweenjs/tween.js/blob/09f2a635d7021d4f0c6be50a182ebc5be79ee2ba/dev-docs/01-timeline-update-scrub-detection.md>), [LICENSE](<https://github.com/tweenjs/tween.js/blob/09f2a635d7021d4f0c6be50a182ebc5be79ee2ba/LICENSE>).

## swup: vòng đời hook + chờ animation CSS (9/10)

**Là khuôn chuẩn cho:** Khuôn chuyển trang: tập hook có tên theo vòng đời visit, và cách chờ transition/animation CSS kết thúc thay vì dùng timer cố định.

[liên kết](https://github.com/swup/swup/blob/7b1d4c597b41c5944d341b60b472fcea5c1de643/src/modules/awaitAnimations.ts) · `swup/swup` · license: MIT (LICENSE thật, Copyright 2017 Georgy Marchuk) · ★ 5.269 (2026-12-18) · đọc mã tại `7b1d4c59`

**Vì sao hay:**

- src/modules/Hooks.ts (595 dòng) khai báo kiểu cho từng sự kiện có tiền tố nhóm: animation:out:start/await/end, animation:in:\*, visit:start/transition/abort/end/fail, content:replace, page:load; 'animation:out:await' có payload { skip: boolean } để handler bỏ qua chờ.
- awaitAnimations.ts nghe sự kiện transitionend/animationend, bỏ qua sự kiện từ phần tử con và sự kiện có elapsedTime lớn hơn thời gian đã nghe (xảy ra trước khi lắng nghe): xử lý ca biên rõ ràng.
- Cho phép tắt hoàn toàn bằng animationSelector: false, cảnh báo console khi selector không khớp phần tử nào hoặc không có duration CSS, nhưng vẫn chạy tiếp (không chặn điều hướng).
- Mặc định animationSelector là '[class\*="transition-"]' trong Swup.ts: quy ước tên class thay cho cấu hình từng phần tử. AGENTS.md mô tả cấu trúc src/ và tests/ (21 spec functional Playwright, 14 unit Vitest).

**Học được:**

- Đặt tên hook theo vòng đời 'nhóm:giai đoạn:pha' và cho pha await có cờ skip.
- Chờ hoạt ảnh bằng sự kiện end của chính phần tử, lọc sự kiện nổi bọt từ con, không dùng setTimeout theo duration đoán trước.
- Thiếu cấu hình/không khớp thì cảnh báo và đi tiếp, không ném lỗi làm hỏng điều hướng.

**Cách áp dụng:** Đọc src/modules/Hooks.ts, awaitAnimations.ts rồi Swup.ts (options). Áp dụng cho thư viện chuyển trang hoặc router có hiệu ứng, khi cần điểm mở rộng plugin quanh pha animation.

**Tránh/giới hạn:** Chưa đọc kỹ navigate.ts/Visit.ts nên không khẳng định thứ tự hook đầy đủ. Chưa chạy test. Không chép nội dung docs hoặc nhãn hiệu swup.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `LICENSE`, `src/modules/Hooks.ts`, `src/modules/awaitAnimations.ts`, `src/modules/Cache.ts`, `src/Swup.ts`.

Nguồn ghim: [src/modules/Hooks.ts](<https://github.com/swup/swup/blob/7b1d4c597b41c5944d341b60b472fcea5c1de643/src/modules/Hooks.ts>), [src/modules/awaitAnimations.ts](<https://github.com/swup/swup/blob/7b1d4c597b41c5944d341b60b472fcea5c1de643/src/modules/awaitAnimations.ts>), [src/Swup.ts](<https://github.com/swup/swup/blob/7b1d4c597b41c5944d341b60b472fcea5c1de643/src/Swup.ts>), [AGENTS.md](<https://github.com/swup/swup/blob/7b1d4c597b41c5944d341b60b472fcea5c1de643/AGENTS.md>).

## Theatre.js core: nội suy keyframe bezier/hold và điều khiển phát theo range/direction (8/10)

**Là khuôn chuẩn cho:** Cách mô hình hoá timeline/keyframe thành giá trị phản ứng (prism) và điều khiển phát tách riêng.

[liên kết](https://github.com/theatre-js/theatre/blob/6ea82b938ea49609489f6377ded693ccc6ee8f5b/packages/core/src/sequences/interpolationTripleAtPosition.ts) · `theatre-js/theatre` · license: Apache-2.0 cho packages/core và dataverse; AGPL-3.0-only cho packages/studio (LICENSE gốc Apache-2.0, đọc thật từng LICENSE/package.json) · ★ 13.336 (2026-12-18) · đọc mã tại `6ea82b93`

Hồ sơ đầy đủ trong kho: [theatre-js-theatre](../22-motion-design-animation/README.md#ch-theatre).

**Vì sao hay:**

- interpolationTripleAtPosition.ts (246 dòng): trạng thái có khoảng hiệu lực `validFrom`/`validTo` và chỉ tính lại khi `time` ra khỏi khoảng; ba trạng thái `beforeFirstKeyframe`/`lastKeyframe`/`between`; keyframe kiểu bezier dùng `new UnitBezier(...)`, kiểu hold dùng `Math.floor(progression)`.
- DefaultPlaybackController.ts: giao diện `IPlaybackController` (play/pause/gotoPosition/playDynamicRange) tách khỏi cài đặt; xử lý đủ 4 hướng ('normal', 'reverse', 'alternate', 'alternateReverse') và vị trí ngoài range.
- TheatreSequence.ts: cảnh báo dev khi gọi `sequence.play()` trước khi project tải xong, có đoạn mã sửa và link tài liệu, bọc trong `process.env.NODE_ENV !== 'production'`.

**Học được:**

- Cache kết quả nội suy theo khoảng hiệu lực thay vì tính lại mỗi khung.
- Tách bộ điều khiển phát (interface) khỏi dữ liệu timeline để thay bằng bộ phát âm thanh.
- Thông báo cảnh báo dev nêu nguyên nhân + cách sửa + link, bỏ ở production.

**Cách áp dụng:** Đọc interpolationTripleAtPosition.ts, rồi DefaultPlaybackController.ts, rồi TheatreSequence.ts. Dùng để thiết kế timeline/keyframe engine; chỉ học phần packages/core và dataverse.

**Tránh/giới hạn:** Repo có license khác nhau theo gói: core và dataverse là Apache-2.0, nhưng packages/studio là AGPL-3.0-only (đã đọc package.json/LICENSE từng gói); nếu học/đưa phần studio vào dự án sẽ bị copyleft, nên rights = 1. Mã dùng thư viện reactive `@theatre/dataverse` (prism) có độ cong học cao; trong code có comment 'Bug here' và `while (true)` cần cẩn thận khi bắt chước. Chưa chạy test/benchmark.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `packages/core/src/sequences/interpolationTripleAtPosition.ts`, `packages/core/src/sequences/playbackControllers/DefaultPlaybackController.ts`, `packages/core/src/sequences/TheatreSequence.ts`, `packages/core/package.json`, `packages/studio/package.json`, `LICENSE`.

Nguồn ghim: [packages/core/src/sequences/interpolationTripleAtPosition.ts](<https://github.com/theatre-js/theatre/blob/6ea82b938ea49609489f6377ded693ccc6ee8f5b/packages/core/src/sequences/interpolationTripleAtPosition.ts>), [packages/core/src/sequences/playbackControllers/DefaultPlaybackController.ts](<https://github.com/theatre-js/theatre/blob/6ea82b938ea49609489f6377ded693ccc6ee8f5b/packages/core/src/sequences/playbackControllers/DefaultPlaybackController.ts>), [packages/core/src/sequences/TheatreSequence.ts](<https://github.com/theatre-js/theatre/blob/6ea82b938ea49609489f6377ded693ccc6ee8f5b/packages/core/src/sequences/TheatreSequence.ts>).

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

Nguồn ghim: [LICENCE.md](<https://github.com/ibelick/motion-primitives/blob/120f64f6ca60348e251f929e9c81f11ccbe45eda/LICENCE.md>), [components/core/magnetic.tsx](<https://github.com/ibelick/motion-primitives/blob/120f64f6ca60348e251f929e9c81f11ccbe45eda/components/core/magnetic.tsx>), [components/core/dock.tsx](<https://github.com/ibelick/motion-primitives/blob/120f64f6ca60348e251f929e9c81f11ccbe45eda/components/core/dock.tsx>), [components/core/animated-group.tsx](<https://github.com/ibelick/motion-primitives/blob/120f64f6ca60348e251f929e9c81f11ccbe45eda/components/core/animated-group.tsx>), [components/core/text-effect.tsx](<https://github.com/ibelick/motion-primitives/blob/120f64f6ca60348e251f929e9c81f11ccbe45eda/components/core/text-effect.tsx>), [components/core/in-view.tsx](<https://github.com/ibelick/motion-primitives/blob/120f64f6ca60348e251f929e9c81f11ccbe45eda/components/core/in-view.tsx>).

## rive-react: gộp bind trong cùng một tick và quản lý vòng đời canvas (8/10)

**Là khuôn chuẩn cho:** Bọc runtime hoạt ảnh bằng hook React: gộp lệnh bind, giải phóng canvas, cảnh báo cấu hình xung đột.

[liên kết](https://github.com/rive-app/rive-react/blob/fafafb7f192bd0fc2a7ff9a5fda452b41fad652b/src/hooks/useRive.tsx) · `rive-app/rive-react` · license: MIT (LICENSE đọc thật: MIT License, Copyright 2021 Rive) · ★ 1.201 (2026-12-18) · đọc mã tại `fafafb7f`

**Vì sao hay:**

- src/bindScheduler.ts (29 dòng): `WeakSet<Rive>` + `queueMicrotask` để gộp nhiều lời gọi `rive.bind()` trong một commit thành một lần; comment giải thích vì sao WeakSet (tự giải phóng khi GC).
- test/bindScheduler.test.tsx (48 dòng, 3 ca): gộp cùng tick (`toHaveBeenCalledTimes(1)`), độc lập từng instance, lên lịch lại sau flush.
- useRive.tsx xử lý ca biên có lý do trong comment: Safari giữ backing store canvas nên đặt width/height = 0; ref null không phải lúc nào cũng unmount (StrictMode) nên hoãn qua microtask và chỉ giải phóng nếu canvas không quay lại.
- Cùng file cảnh báo khi hai tuỳ chọn xung đột (GPU Canvas hoặc Inkbleed cùng `useOffscreenRenderer`) với thông báo nêu lý do và cách sửa.
- CI tests.yml chạy tuần tự `npm run types:check`, lint, test, build.

**Học được:**

- Dùng WeakSet + queueMicrotask để gộp thao tác lặp trong cùng tick mà không rò bộ nhớ.
- Xử lý StrictMode: ref về null không đồng nghĩa unmount; hoãn một microtask rồi so sánh.
- Giải phóng tài nguyên canvas tường minh (width=0/height=0) cho trình duyệt giữ bộ nhớ lâu.
- Cảnh báo cấu hình xung đột trong dev bằng thông báo có nguyên nhân và hướng sửa.

**Cách áp dụng:** Đọc bindScheduler.ts và test tương ứng trước, rồi useRive.tsx (phần setCanvasRef và useEffect cảnh báo), rồi useIntersectionObserver.ts. Áp dụng khi bọc thư viện canvas/WebGL hoặc runtime hoạt ảnh bằng hook React.

**Tránh/giới hạn:** Hoạt ảnh Rive (.riv), logo, nhãn hiệu không sao chép; phụ thuộc runtime `@rive-app/canvas`. Chỉ đọc 373 dòng useRive.tsx đầu 200 dòng. Chưa chạy test/CI. Workflow dùng actions/checkout@v2 (cũ).

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/bindScheduler.ts`, `test/bindScheduler.test.tsx`, `src/hooks/useRive.tsx`, `src/hooks/useIntersectionObserver.ts`, `.github/workflows/tests.yml`, `LICENSE`.

Nguồn ghim: [src/bindScheduler.ts](<https://github.com/rive-app/rive-react/blob/fafafb7f192bd0fc2a7ff9a5fda452b41fad652b/src/bindScheduler.ts>), [test/bindScheduler.test.tsx](<https://github.com/rive-app/rive-react/blob/fafafb7f192bd0fc2a7ff9a5fda452b41fad652b/test/bindScheduler.test.tsx>), [src/hooks/useRive.tsx](<https://github.com/rive-app/rive-react/blob/fafafb7f192bd0fc2a7ff9a5fda452b41fad652b/src/hooks/useRive.tsx>).
