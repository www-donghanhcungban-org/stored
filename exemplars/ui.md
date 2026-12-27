<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Giao diện và hệ thiết kế (19 mẫu)

Mẫu hệ thiết kế, bộ thành phần và mẫu giao diện để agent dựng UI nhất quán. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## shadcn/ui: token ngữ nghĩa + Button cva (10/10)

**Là khuôn chuẩn cho:** Khuôn token màu ngữ nghĩa (cặp nền/chữ) cho light/dark bằng CSS variable + Tailwind @theme, và component có biến thể khai báo bằng cva.

[liên kết](https://github.com/shadcn-ui/ui/tree/b19754fa65a9b47d361d1c4c3d4167505fdaf41c/apps/v4) · `shadcn-ui/ui` · license: MIT (LICENSE.md, Copyright (c) 2023 shadcn) · ★ 130.947 (2026-12-18) · đọc mã tại `b19754fa`

Hồ sơ đầy đủ trong kho: [shadcn-ui](../06-ui-ux-design/README.md#ch-shadcn-ui).

**Vì sao hay:**

- apps/v4/app/globals.css: mỗi vai màu là cặp --X/--X-foreground (card, popover, primary, secondary, muted, accent, destructive, sidebar), giá trị OKLCH ở :root và ghi đè trong .dark; khối @theme inline ánh xạ sang --color-\* và suy bán kính từ một --radius (calc 0.6/0.8/1.4...).
- apps/v4/registry/new-york-v4/ui/button.tsx: cva khai báo variant (default/destructive/outline/secondary/ghost/link) và size (xs..lg, icon-\*); có focus-visible với vòng ring 3px mờ 50%, disabled:pointer-events-none, aria-invalid, hover theo token; gắn data-slot/data-variant/data-size để style từ ngoài.
- Không có giá trị màu thô trong component: toàn bộ dùng bg-primary, text-muted-foreground... nên đổi theme chỉ sửa biến.

**Học được:**

- Đặt token theo vai trò (background/foreground, primary/primary-foreground), không theo màu; luôn đi theo cặp để giữ tương phản.
- Dark mode = ghi đè cùng tên biến dưới .dark, component không viết dark: cho màu nền tảng.
- Biến thể và kích cỡ của component khai báo một chỗ bằng cva với defaultVariants; thêm data-slot/data-variant làm điểm bám.
- Bán kính suy từ một biến gốc --radius để đổi độ bo toàn hệ thống một lần.
- Trạng thái tương tác: focus-visible (không phải focus), disabled loại pointer-events, aria-invalid có style riêng.

**Cách áp dụng:** Đọc apps/v4/app/globals.css trước để chép bộ tên biến và cấu trúc :root/.dark/@theme, rồi đọc button.tsx để bắt chước cách khai báo variant. Giữ tên token, thay giá trị theo thương hiệu và kiểm tương phản từng cặp.

**Tránh/giới hạn:** Mã MIT, dùng được; nhưng giá trị OKLCH và tên preset (luma, maia, vega...) là lựa chọn thiết kế của họ, không phải chuẩn. Tương phản của cặp muted-foreground trên nền cần tự đo, chưa chạy đo. Mã phụ thuộc radix-ui/class-variance-authority/tw-animate-css.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `apps/v4/app/globals.css`, `apps/v4/registry/new-york-v4/ui/button.tsx`, `LICENSE.md`.

Nguồn ghim: [apps/v4/app/globals.css](<https://github.com/shadcn-ui/ui/blob/b19754fa65a9b47d361d1c4c3d4167505fdaf41c/apps/v4/app/globals.css>), [apps/v4/registry/new-york-v4/ui/button.tsx](<https://github.com/shadcn-ui/ui/blob/b19754fa65a9b47d361d1c4c3d4167505fdaf41c/apps/v4/registry/new-york-v4/ui/button.tsx>), [LICENSE.md](<https://github.com/shadcn-ui/ui/blob/b19754fa65a9b47d361d1c4c3d4167505fdaf41c/LICENSE.md>).

## Ant Design: seed token, thuật toán dẫn xuất (default/dark/compact) và token theo thành phần (10/10)

**Là khuôn chuẩn cho:** Khuôn theme 3 tầng: seed token -> map token do hàm thuật toán sinh ra -> token riêng từng thành phần; đổi dark/compact bằng cách thay thuật toán, không sửa thành phần.

[liên kết](https://github.com/ant-design/ant-design/tree/91577df9e828e076122cba89bccd28ee2dda8635/components/theme) · `ant-design/ant-design` · license: MIT (LICENSE: 'MIT LICENSE', Copyright (c) 2015-present Ant UED) · ★ 100.653 (2026-12-18) · đọc mã tại `91577df9`

Hồ sơ đầy đủ trong kho: [ant-design](../06-ui-ux-design/README.md#ch-ant-design).

**Vì sao hay:**

- themes/seed.ts chỉ giữ một nhóm nhỏ giá trị gốc (colorPrimary '#1677ff', fontSize 14, sizeUnit 4, sizeStep 4, borderRadius 6, controlHeight 32, motionUnit 0.1); mọi giá trị khác là dẫn xuất.
- themes/dark/index.ts và themes/compact/index.ts cùng chữ ký DerivativeFunc<SeedToken, MapToken>: nhận (token, mapToken), mở đầu bằng `mapToken ?? defaultAlgorithm(token)` nên các thuật toán xếp chồng được (vd dark + compact); compact chỉ đổi fontSize về fontSizeSM và controlHeight trừ 4.
- themes/shared/genSizeMapToken.ts sinh thang kích thước bằng công thức từ sizeUnit và sizeStep (sizeXXL = sizeUnit\*(sizeStep+8) ... sizeXXS = sizeUnit\*(sizeStep-3)), chú thích giá trị kết quả (48, 32, 24, 20, 16, 12, 8, 4) cạnh từng dòng.
- themes/shared/genFontSizes.ts tính 10 cỡ chữ theo hàm mũ `base * Math.E ** (i / 5)`, ép về số chẵn, lineHeight = (size+8)/size: thang chữ có công thức kiểm được thay vì bảng gõ tay.
- interface/components.ts gom ComponentToken của từng thành phần (alert, button, card, ...) từ file style/ của chính thành phần đó thành một kiểu chung, nên token tuỳ biến theo thành phần có kiểu rõ ràng.

**Học được:**

- Tách seed (ít, do người chọn) khỏi map (nhiều, do hàm sinh) và khỏi component token (ghi đè hẹp); chỉ seed là API công khai chính.
- Biến thể giao diện (dark, compact) là hàm thuần cùng chữ ký, nhận kết quả của hàm trước làm đầu vào để kết hợp.
- Sinh thang cỡ chữ/khoảng cách từ một đơn vị gốc bằng công thức và ghi chú giá trị kết quả cạnh công thức.
- Mỗi thành phần tự khai báo kiểu ComponentToken ở thư mục style của mình rồi được gom vào một interface trung tâm.

**Cách áp dụng:** Đọc components/theme/themes/seed.ts, rồi themes/default/index.ts, dark/index.ts, compact/index.ts và themes/shared/genSizeMapToken.ts. Bắt chước khuôn seed -> thuật toán -> component token khi làm hệ thiết kế React có chế độ sáng/tối/gọn, hoặc khi thiết kế bộ token cho một thư viện UI mới.

**Tránh/giới hạn:** Không sao chép bảng màu preset hay tên thương hiệu Ant. Hệ thống cssinjs (@ant-design/cssinjs) là gói ngoài chưa đọc. Không có chạy thử; chỉ đọc mã. Cấu trúc gắn chặt với CSS-in-JS nên áp sang CSS thuần/Tailwind cần chuyển đổi.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `components/theme/themes/seed.ts`, `components/theme/themes/default/theme.ts`, `components/theme/themes/dark/index.ts`, `components/theme/themes/compact/index.ts`, `components/theme/themes/shared/genFontSizes.ts`, `components/theme/themes/shared/genSizeMapToken.ts`, `components/theme/interface/components.ts`, `components/theme/index.tsx`, `LICENSE`.

Nguồn ghim: [components/theme/themes/seed.ts](<https://github.com/ant-design/ant-design/blob/91577df9e828e076122cba89bccd28ee2dda8635/components/theme/themes/seed.ts>), [components/theme/themes/dark/index.ts](<https://github.com/ant-design/ant-design/blob/91577df9e828e076122cba89bccd28ee2dda8635/components/theme/themes/dark/index.ts>), [components/theme/themes/compact/index.ts](<https://github.com/ant-design/ant-design/blob/91577df9e828e076122cba89bccd28ee2dda8635/components/theme/themes/compact/index.ts>), [components/theme/themes/shared/genSizeMapToken.ts](<https://github.com/ant-design/ant-design/blob/91577df9e828e076122cba89bccd28ee2dda8635/components/theme/themes/shared/genSizeMapToken.ts>), [components/theme/themes/shared/genFontSizes.ts](<https://github.com/ant-design/ant-design/blob/91577df9e828e076122cba89bccd28ee2dda8635/components/theme/themes/shared/genFontSizes.ts>), [components/theme/interface/components.ts](<https://github.com/ant-design/ant-design/blob/91577df9e828e076122cba89bccd28ee2dda8635/components/theme/interface/components.ts>).

## Vuetify: theme composable, defaults theo cây thành phần và biến Sass !default của VBtn (10/10)

**Là khuôn chuẩn cho:** Khuôn hệ thiết kế Vue: theme sinh CSS variable từ bảng màu, ghi đè mặc định prop theo cây thành phần, và biến Sass !default cho từng thành phần.

[liên kết](https://github.com/vuetifyjs/vuetify/tree/c61165868763ea356bd8d300163ae8854142ca7e/packages/vuetify/src/composables) · `vuetifyjs/vuetify` · license: MIT (packages/vuetify/LICENSE.md: 'The MIT License (MIT)', Copyright (c) 2016-now Vuetify, LLC; probe/API ghi NOASSERTION vì không có LICENSE ở gốc) · ★ 41.061 (2026-12-18) · đọc mã tại `c6116586`

Hồ sơ đầy đủ trong kho: [vuetify](../06-ui-ux-design/README.md#ch-vuetify).

**Vì sao hay:**

- composables/theme.ts có genDefaults() với hai theme light/dark, mỗi theme có `colors` (primary '#1867C0' ở light) và `variables` độ mờ theo trạng thái (disabled-opacity 0.38 sáng, 0.50 tối; hover-opacity 0.04; focus-opacity 0.12).
- genCssVariables xuất `--v-theme-<key>` dưới dạng 'r,g,b' để dùng với rgba(); genOnColors tự tính màu chữ on-\* bằng hasLightForeground, và hệ số overlay theo độ sáng (`getLuma(value) > 0.18`).
- composables/defaults.ts: defaults theo tên thành phần cộng với `global`, tìm theo thứ tự prop truyền vào > mặc định thành phần > global > prop gốc (internalUseDefaults, Proxy); provideDefaults hỗ trợ scoped/reset/root để chặn kế thừa.
- components/VBtn/\_variables.scss: mọi biến kết thúc bằng `!default` (vd `$button-height: 36px`) và density là map ('default': 0, 'comfortable': -2, 'compact': -3), người dùng ghi đè khi biên dịch Sass.
- theme có tuỳ chọn scope, cspNonce, stylesheetId, transition: tính đến CSP và theme cục bộ.

**Học được:**

- Màu theme xuất thành CSS variable dạng bộ ba rgb để kết hợp độ mờ trạng thái.
- Tự tính màu chữ tương phản (on-\*) từ độ sáng thay vì bắt người dùng khai.
- Ưu tiên tầng mặc định rõ: prop > mặc định thành phần > global > mặc định gốc.
- Sass biến !default + map density cho phép ghi đè tại thời điểm build.

**Cách áp dụng:** Đọc packages/vuetify/src/composables/theme.ts (genDefaults, genCssVariables, genOnColors), rồi defaults.ts, rồi components/VBtn/\_variables.scss. Dùng khi dựng hệ theme/preset cho thư viện thành phần Vue hay khi cần sinh màu chữ tương phản tự động.

**Tránh/giới hạn:** Không đọc phần sau dòng 330 của theme.ts (createTheme, đồng bộ head, chuyển theme) và VBtn.tsx/VBtn.sass nên chưa nêu về chúng. Không sao chép bảng màu, tên Vuetify hay logo. Repo gốc không có LICENSE ở thư mục gốc; LICENSE.md nằm ở packages/vuetify (Vuetify, LLC, MIT); API ghi NOASSERTION. Chưa chạy test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/vuetify/src/composables/theme.ts`, `packages/vuetify/src/composables/defaults.ts`, `packages/vuetify/src/components/VBtn/_variables.scss`, `packages/vuetify/LICENSE.md`.

Nguồn ghim: [packages/vuetify/src/composables/theme.ts](<https://github.com/vuetifyjs/vuetify/blob/c61165868763ea356bd8d300163ae8854142ca7e/packages/vuetify/src/composables/theme.ts>), [packages/vuetify/src/composables/defaults.ts](<https://github.com/vuetifyjs/vuetify/blob/c61165868763ea356bd8d300163ae8854142ca7e/packages/vuetify/src/composables/defaults.ts>), [packages/vuetify/src/components/VBtn/\_variables.scss](<https://github.com/vuetifyjs/vuetify/blob/c61165868763ea356bd8d300163ae8854142ca7e/packages/vuetify/src/components/VBtn/_variables.scss>), [packages/vuetify/LICENSE.md](<https://github.com/vuetifyjs/vuetify/blob/c61165868763ea356bd8d300163ae8854142ca7e/packages/vuetify/LICENSE.md>).

## Mantine: biến CSS sinh tự động, Button module CSS, focus và giảm chuyển động (10/10)

**Là khuôn chuẩn cho:** Thư viện React có theme object sinh ra biến CSS, component dùng CSS Modules với biến cục bộ theo cỡ, và tiện ích focus/giảm chuyển động dùng chung.

[liên kết](https://github.com/mantinedev/mantine/tree/37ed02841d90d949e612dabf3413c03c16dd1223/packages/@mantine/core/src) · `mantinedev/mantine` · license: MIT (LICENSE, Copyright (c) 2021 Vitaly Rtishchev) · ★ 32.126 (2026-12-18) · đọc mã tại `37ed0284`

Hồ sơ đầy đủ trong kho: [mantine](../06-ui-ux-design/README.md#ch-mantine).

**Vì sao hay:**

- core/MantineProvider/default-css-variables.css (file sinh, có ghi chú không sửa tay): thang z-index (app 100, modal 200, popover 300, overlay 400), --mantine-scale nhân vào radius/spacing/font-size, spacing xs..xl (0.625 đến 2rem) và line-height theo cỡ.
- components/Button/Button.module.css: khai báo --button-height-xs..xl (30/36/42/50/60px) và biến compact, padding theo cỡ; trạng thái disabled/data-disabled dùng not-allowed và màu --mantine-color-disabled; cỡ lấy từ data-attribute.
- core/MantineProvider/global.css: lớp .mantine-focus-auto (focus-visible, outline 2px offset 2px), -always, -never; khối [data-respect-reduced-motion] tắt transition/animation trong prefers-reduced-motion: reduce.
- color-functions/ có get-contrast-color, luminance, get-auto-contrast-value: chọn màu chữ theo độ sáng nền; AGENTS.md nêu lệnh kiểm (typecheck, oxlint, stylelint, jest) trước khi chốt.

**Học được:**

- Sinh biến CSS từ theme, đánh dấu file sinh là không sửa tay.
- Component dùng biến cục bộ --button-\* với giá trị mặc định theo cỡ, ghi đè qua prop/style.
- Ba lớp tiện ích focus (auto/always/never) và opt-in giảm chuyển động bằng data-attribute.
- Tính màu chữ tự động theo luminance nền (autoContrast) thay vì chọn tay.

**Cách áp dụng:** Đọc Button.module.css và default-css-variables.css để chép khuôn biến theo cỡ và thang z-index; đọc global.css để lấy các lớp focus. Chép ý tưởng autoContrast cho theme có màu tuỳ chỉnh.

**Tránh/giới hạn:** MIT (Copyright Vitaly Rtishchev). Chưa đọc được CONTEXT.md (file thiếu nội dung trong clone). Nhiều màu và biến thể trong file sinh; không chép hàng loạt. Cần postcss-preset-mantine để dùng mixin (@mixin light/dark, rem()).

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `packages/@mantine/core/src/components/Button/Button.module.css`, `packages/@mantine/core/src/core/MantineProvider/default-css-variables.css`, `packages/@mantine/core/src/core/MantineProvider/global.css`, `packages/@mantine/core/src/core/MantineProvider/color-functions/get-auto-contrast-value/get-auto-contrast-value.ts`, `LICENSE`.

Nguồn ghim: [packages/@mantine/core/src/components/Button/Button.module.css](<https://github.com/mantinedev/mantine/blob/37ed02841d90d949e612dabf3413c03c16dd1223/packages/@mantine/core/src/components/Button/Button.module.css>), [packages/@mantine/core/src/core/MantineProvider/default-css-variables.css](<https://github.com/mantinedev/mantine/blob/37ed02841d90d949e612dabf3413c03c16dd1223/packages/@mantine/core/src/core/MantineProvider/default-css-variables.css>), [packages/@mantine/core/src/core/MantineProvider/global.css](<https://github.com/mantinedev/mantine/blob/37ed02841d90d949e612dabf3413c03c16dd1223/packages/@mantine/core/src/core/MantineProvider/global.css>), [AGENTS.md](<https://github.com/mantinedev/mantine/blob/37ed02841d90d949e612dabf3413c03c16dd1223/AGENTS.md>).

## Fluent UI v9 react-button: tách hook state, slot, style hook Griffel dùng token (10/10)

**Là khuôn chuẩn cho:** Khuôn một thành phần Fluent v9: Button.tsx mỏng ghép hook state, hook style và hàm render; style dùng design token và xử lý reduced-motion/forced-colors.

[liên kết](https://github.com/microsoft/fluentui/tree/ec1e636931db09cf6e2138af77e8f6835ce9bc2e/packages/react-components/react-button/library/src/components/Button) · `microsoft/fluentui` · license: MIT (LICENSE gốc: 'MIT License', Copyright (c) Microsoft Corporation; probe ghi NOASSERTION; đã đọc đầu LICENSE, không đọc license từng gói con) · ★ 20.473 (2026-12-18) · đọc mã tại `ec1e6369`

Hồ sơ đầy đủ trong kho: [fluent-ui](../06-ui-ux-design/README.md#ch-fluent-ui).

**Vì sao hay:**

- Button.tsx chỉ 4 bước: useButton\_unstable(props, ref) -> useButtonStyles\_unstable(state) -> useCustomStyleHook\_unstable('useButtonStyles\_unstable')(state) -> renderButton\_unstable(state); phần còn lại ở file riêng.
- useButton.ts đặt mặc định appearance 'secondary', shape 'rounded', size lấy từ context hoặc 'medium'; useButtonBase\_unstable dựng slot root/icon, tính iconOnly, và type='button' trừ khi as='a'.
- useButtonStyles.styles.ts dùng token (tokens.colorNeutralBackground1, borderRadiusMedium, durationFaster) thay vì giá trị tay; có `@media screen and (prefers-reduced-motion: reduce)` đặt transitionDuration '0.01ms' và khối `forced-colors: active` dùng màu hệ thống (ButtonText, Highlight).
- Lớp tên cố định (`root: 'fui-Button'`, `icon: 'fui-Button__icon'`) xuất ra qua buttonClassNames để người dùng đích danh style; có workaround Firefox kèm Bugzilla ID 1857642.
- Có sẵn Button.test.tsx và useButton.test.tsx ngay cạnh thành phần.

**Học được:**

- Chia thành phần thành state-hook / style-hook / render, kèm hook tuỳ biến theo ngữ cảnh.
- Style chỉ lấy từ token; luôn xử lý reduced-motion và forced-colors.
- Xuất bảng tên lớp ổn định cho từng slot.
- Workaround trình duyệt ghi kèm số bug.

**Cách áp dụng:** Đọc Button.tsx, useButton.ts rồi useButtonStyles.styles.ts trong react-button/library/src/components/Button. Bắt chước cách chia hook và cách viết style có tiếp cận cao khi dựng bộ thành phần nội bộ; chọn gói nhỏ này làm khuôn thay vì cả react-components.

**Tránh/giới hạn:** Mới đọc 130 dòng đầu của file style, phần biến thể size/appearance chưa đọc. Không sao chép logo, icon (react-icons là gói riêng), tên Fluent hay token thương hiệu Microsoft. Mỗi gói con có file LICENSE riêng (đã thấy hàng trăm file) nhưng chỉ đọc LICENSE gốc; probe/API ghi NOASSERTION. Griffel là phụ thuộc ngoài. Chưa chạy test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/react-components/react-button/library/src/components/Button/Button.tsx`, `packages/react-components/react-button/library/src/components/Button/useButton.ts`, `packages/react-components/react-button/library/src/components/Button/useButtonStyles.styles.ts`, `LICENSE`.

Nguồn ghim: [packages/react-components/react-button/library/src/components/Button/Button.tsx](<https://github.com/microsoft/fluentui/blob/ec1e636931db09cf6e2138af77e8f6835ce9bc2e/packages/react-components/react-button/library/src/components/Button/Button.tsx>), [packages/react-components/react-button/library/src/components/Button/useButton.ts](<https://github.com/microsoft/fluentui/blob/ec1e636931db09cf6e2138af77e8f6835ce9bc2e/packages/react-components/react-button/library/src/components/Button/useButton.ts>), [packages/react-components/react-button/library/src/components/Button/useButtonStyles.styles.ts](<https://github.com/microsoft/fluentui/blob/ec1e636931db09cf6e2138af77e8f6835ce9bc2e/packages/react-components/react-button/library/src/components/Button/useButtonStyles.styles.ts>), [LICENSE](<https://github.com/microsoft/fluentui/blob/ec1e636931db09cf6e2138af77e8f6835ce9bc2e/LICENSE>).

## shadcn/ui: skill luật UI cho agent (Incorrect/Correct) (9/10)

**Là khuôn chuẩn cho:** Cách viết luật dựng UI cho AI agent: nguyên tắc ngắn, luật cứng có cặp ví dụ sai/đúng, tách theo chủ đề.

[liên kết](https://github.com/shadcn-ui/ui/tree/b19754fa65a9b47d361d1c4c3d4167505fdaf41c/skills/shadcn) · `shadcn-ui/ui` · license: MIT (LICENSE.md, Copyright (c) 2023 shadcn) · ★ 130.947 (2026-12-18) · đọc mã tại `b19754fa`

Hồ sơ đầy đủ trong kho: [shadcn-ui](../06-ui-ux-design/README.md#ch-shadcn-ui).

**Vì sao hay:**

- skills/shadcn/SKILL.md: có phần Principles (4 ý: dùng component sẵn, ghép thay vì viết lại, biến thể dựng sẵn trước, màu ngữ nghĩa) và Critical Rules chia theo Styling, Forms, Component Structure, mỗi nhóm trỏ tới file chi tiết.
- skills/shadcn/rules/styling.md: luật đủ cụ thể kiểm được (không space-x/y, dùng size-\* khi rộng bằng cao, không dark: ghi đè màu thủ công, không z-index tay cho lớp phủ), mỗi luật có khối Incorrect/Correct.
- SKILL.md nêu luật a11y trong cấu trúc: Dialog/Sheet/Drawer bắt buộc có Title, Avatar bắt buộc có Fallback, validate dùng data-invalid cùng aria-invalid; skills/shadcn/design-system.md có quy trình 7 bước từ DESIGN.md sang token rồi biến thể.

**Học được:**

- Viết luật cho agent dạng mệnh lệnh ngắn kèm cặp sai/đúng và tách file theo chủ đề (styling, forms, composition, icons).
- Cấm giá trị thô ở tầng giao diện: chỉ dùng token ngữ nghĩa, kể cả màu trạng thái.
- Ghi luật a11y thành điều kiện cấu trúc (bắt buộc Title, Fallback, aria-invalid) thay vì lời khuyên.
- Quy trình từ DESIGN.md: ánh xạ token trước, ánh xạ công thức component sang biến thể sau, rồi dựng trang kiểm.

**Cách áp dụng:** Khi viết AGENTS.md hay skill UI cho dự án, chép bố cục SKILL.md (Principles, Critical Rules, trỏ file rules/\*.md) và dạng Incorrect/Correct. Thay tên component bằng thư viện của dự án.

**Tránh/giới hạn:** Skill gắn với CLI `npx shadcn@latest` và allowed-tools Bash; không chép nguyên văn. Luật chỉ đúng với Tailwind + shadcn. Chưa chạy thử skill.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `skills/shadcn/SKILL.md`, `skills/shadcn/rules/styling.md`, `skills/shadcn/design-system.md`.

Nguồn ghim: [skills/shadcn/SKILL.md](<https://github.com/shadcn-ui/ui/blob/b19754fa65a9b47d361d1c4c3d4167505fdaf41c/skills/shadcn/SKILL.md>), [skills/shadcn/rules/styling.md](<https://github.com/shadcn-ui/ui/blob/b19754fa65a9b47d361d1c4c3d4167505fdaf41c/skills/shadcn/rules/styling.md>), [skills/shadcn/design-system.md](<https://github.com/shadcn-ui/ui/blob/b19754fa65a9b47d361d1c4c3d4167505fdaf41c/skills/shadcn/design-system.md>).

## daisyUI 5: theme bằng biến màu ngữ nghĩa OKLCH + skill cho agent (9/10)

**Là khuôn chuẩn cho:** Thư viện class-name trên Tailwind: một theme là một khối biến CSS, nhiều theme đổi được bằng thuộc tính, kèm skill hướng dẫn agent dùng class.

[liên kết](https://github.com/saadeghi/daisyui/tree/6b542047b900ec4c5a864c8397afc7486883b8be) · `saadeghi/daisyui` · license: MIT (LICENSE, Copyright (c) 2020 Pouya Saadeghi) · ★ 43.219 (2026-12-18) · đọc mã tại `6b542047`

Hồ sơ đầy đủ trong kho: [daisyui](../06-ui-ux-design/README.md#ch-daisyui).

**Vì sao hay:**

- packages/daisyui/src/themes/light.css và dark.css: mỗi theme gồm base-100/200/300 + base-content, primary/secondary/accent/neutral/info/success/warning/error, mỗi màu có cặp -content, giá trị OKLCH; thêm --radius-selector/field/box, --size-\*, --border, --depth, --noise.
- packages/daisyui/src/components/button.css: nút nhận --btn-color qua modifier, tính viền bằng color-mix theo --depth, bóng nhiều lớp, transition 0.2s với cubic-bezier; có :focus-visible và khối disabled gộp .btn-disabled, :disabled, [disabled], [aria-disabled=true]; bọc trong @layer daisyui.
- skills/daisyui/SKILL.md: bảng 'Tác vụ, Hướng dẫn' ép đọc usage, colors, component guide trước khi viết class; skills/ có thư mục con theo components, colors, config, install.

**Học được:**

- Theme = tập biến ngữ nghĩa có cặp -content; đổi theme chỉ đổi giá trị.
- Dùng vài núm toàn cục (--depth, --noise, --radius-\*, --border) để biến đổi phong cách mà không viết lại component.
- Đặt CSS thư viện vào @layer để dễ ghi đè bằng tiện ích Tailwind.
- Skill dạng chỉ mục: bảng việc cần làm trỏ tới hướng dẫn con và danh sách component.

**Cách áp dụng:** Đọc light.css và dark.css rồi button.css; chép cách đặt tên cặp màu và các núm toàn cục. Với agent, dùng cấu trúc SKILL.md (chỉ mục + guide con) cho bộ hướng dẫn UI của dự án.

**Tránh/giới hạn:** MIT (Copyright Pouya Saadeghi). Class-name kiểu 'btn-primary' dựa vào Tailwind 4; không phù hợp stack không có Tailwind. Chưa đo tương phản của từng theme (có 30+ theme, một số màu nhạt khả nghi); chưa đọc phần focus của nút đến hết. Skill tự ghi 'phải dùng mọi lúc' là tuyên bố của tác giả.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/daisyui/src/themes/light.css`, `packages/daisyui/src/themes/dark.css`, `packages/daisyui/src/components/button.css`, `skills/daisyui/SKILL.md`, `LICENSE`.

Nguồn ghim: [packages/daisyui/src/themes/light.css](<https://github.com/saadeghi/daisyui/blob/6b542047b900ec4c5a864c8397afc7486883b8be/packages/daisyui/src/themes/light.css>), [packages/daisyui/src/themes/dark.css](<https://github.com/saadeghi/daisyui/blob/6b542047b900ec4c5a864c8397afc7486883b8be/packages/daisyui/src/themes/dark.css>), [packages/daisyui/src/components/button.css](<https://github.com/saadeghi/daisyui/blob/6b542047b900ec4c5a864c8397afc7486883b8be/packages/daisyui/src/components/button.css>), [skills/daisyui/SKILL.md](<https://github.com/saadeghi/daisyui/blob/6b542047b900ec4c5a864c8397afc7486883b8be/skills/daisyui/SKILL.md>).

## Chakra UI v3: recipe component và semantic token sáng/tối (9/10)

**Là khuôn chuẩn cho:** Khuôn style component bằng recipe (base, variants size/variant, defaultVariants) cộng semantic token theo chế độ sáng/tối.

[liên kết](https://github.com/chakra-ui/chakra-ui/tree/11e18676a3588c8292f0b59c8048c01ef0867102/packages/react/src/theme) · `chakra-ui/chakra-ui` · license: MIT (LICENSE, Copyright 2019 Chakra Systems Inc.) · ★ 40.809 (2026-12-18) · đọc mã tại `11e18676`

Hồ sơ đầy đủ trong kho: [chakra-ui](../06-ui-ux-design/README.md#ch-chakra-ui).

**Vì sao hay:**

- recipes/button.ts (188 dòng) dùng defineRecipe với className, base, variants theo size (2xs, xs, sm, md, lg...) và variant, kèm defaultVariants; mọi giá trị là token (h, px, textStyle) thay vì số cứng.
- Variant màu dùng colorPalette.\* (vd color: "colorPalette.contrast"), nên một recipe phục vụ mọi bảng màu.
- base có focusVisibleRing: "outside" và \_disabled dùng layerStyle, tức quy tắc focus và disabled tập trung một chỗ.
- semantic-tokens/colors.ts định nghĩa token ngữ nghĩa (bg, fg...) dạng { \_light, \_dark } trỏ tới token gốc, vd bg DEFAULT = {colors.white} sáng và {colors.black} tối; thư mục recipes có 79 file.

**Học được:**

- Component = recipe khai báo: base + variants + defaultVariants, giá trị là token.
- Dùng colorPalette làm biến để đổi bảng màu không viết lại recipe.
- Chế độ tối qua semantic token cặp \_light/\_dark, không viết điều kiện trong component.
- Quy tắc dùng chung (focus ring, disabled) thành token/style có tên.

**Cách áp dụng:** Đọc packages/react/src/theme/recipes/button.ts rồi semantic-tokens/colors.ts. Bắt chước khi định nghĩa style component dựa trên token ở design system.

**Tránh/giới hạn:** Gắn với hệ styled-system riêng của Chakra; chỉ đọc 2 file nên quality là 2. Không sao chép logo/nhãn hiệu Chakra. Chưa chạy test.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/react/src/theme/recipes/button.ts`, `packages/react/src/theme/semantic-tokens/colors.ts`, `LICENSE`.

Nguồn ghim: [packages/react/src/theme/recipes/button.ts](<https://github.com/chakra-ui/chakra-ui/blob/11e18676a3588c8292f0b59c8048c01ef0867102/packages/react/src/theme/recipes/button.ts>), [packages/react/src/theme/semantic-tokens/colors.ts](<https://github.com/chakra-ui/chakra-ui/blob/11e18676a3588c8292f0b59c8048c01ef0867102/packages/react/src/theme/semantic-tokens/colors.ts>).

## Radix Primitives: state controlled/uncontrolled và context có phạm vi (9/10)

**Là khuôn chuẩn cho:** Khuôn viết primitive headless: hook useControllableState, createContextScope và ghép nhiều primitive nhỏ thành Dialog.

[liên kết](https://github.com/radix-ui/primitives/tree/72b4895e768dd6d54ba7e737413b0e48baad43a3/packages/react) · `radix-ui/primitives` · license: MIT (LICENSE, Copyright 2022 WorkOS) · ★ 19.834 (2026-12-18) · đọc mã tại `72b4895e`

Hồ sơ đầy đủ trong kho: [radix-ui](../06-ui-ux-design/README.md#ch-radix-ui).

**Vì sao hay:**

- use-controllable-state.tsx gộp hai chế độ qua prop/defaultProp/onChange, chỉ gọi onChange khi giá trị khác (if (value !== prop)), và ở môi trường dev cảnh báo khi component đổi từ controlled sang uncontrolled hoặc ngược lại.
- dialog.tsx (706 dòng) dùng createContextScope(DIALOG\_NAME) và kiểu ScopedProps với \_\_scopeDialog, cho phép lồng và ghép Dialog mà context không đụng nhau.
- dialog.tsx ghép các gói nhỏ riêng (focus-scope, dismissable-layer, presence, portal, focus-guards, slot) thay vì viết một khối; có dialog.test.tsx.
- Repo có hơn 50 gói react nhỏ cho từng việc (compose-refs, id, use-previous, roving-focus...), 808 file.

**Học được:**

- Mọi component hỗ trợ cả open/defaultOpen/onOpenChange qua một hook dùng chung.
- Cảnh báo đổi chế độ controlled/uncontrolled trong dev, bỏ khỏi bản production.
- Dùng context scope để component lồng nhau không xung đột.
- Tách hành vi (focus, dismiss, presence) thành gói nhỏ tái sử dụng.

**Cách áp dụng:** Đọc use-controllable-state.tsx rồi dialog.tsx. Bắt chước API state kép và context có phạm vi khi viết thư viện component headless.

**Tránh/giới hạn:** Primitive không có style; phải tự thêm. Gắn chặt với React và vài gói bên thứ ba (react-remove-scroll). Chưa chạy test. Không sao chép logo/thương hiệu Radix/WorkOS.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/react/use-controllable-state/src/use-controllable-state.tsx`, `packages/react/dialog/src/dialog.tsx`, `packages/react/context/src/create-context.tsx`, `LICENSE`.

Nguồn ghim: [packages/react/use-controllable-state/src/use-controllable-state.tsx](<https://github.com/radix-ui/primitives/blob/72b4895e768dd6d54ba7e737413b0e48baad43a3/packages/react/use-controllable-state/src/use-controllable-state.tsx>), [packages/react/dialog/src/dialog.tsx](<https://github.com/radix-ui/primitives/blob/72b4895e768dd6d54ba7e737413b0e48baad43a3/packages/react/dialog/src/dialog.tsx>), [packages/react/context/src/create-context.tsx](<https://github.com/radix-ui/primitives/blob/72b4895e768dd6d54ba7e737413b0e48baad43a3/packages/react/context/src/create-context.tsx>).

## React Aria: hook hành vi và a11y (useButton, useDialog) cùng lớp i18n/locale (9/10)

**Là khuôn chuẩn cho:** Khuôn hook không kiểu dáng: trả về props ARIA/sự kiện cho phần tử do người dùng tự render, kèm i18n và hướng chữ (RTL) từ một provider.

[liên kết](https://github.com/adobe/react-spectrum/tree/70a6e8fd83da6b29c052e84f14d8a1e55eca0b71/packages/react-aria/src) · `adobe/react-spectrum` · license: Apache-2.0 (LICENSE gốc; mỗi file có header Copyright Adobe) · ★ 16.145 (2026-12-18) · đọc mã tại `70a6e8fd`

Hồ sơ đầy đủ trong kho: [react-spectrum-react-aria](../06-ui-ux-design/README.md#ch-react-spectrum-react-aria).

**Vì sao hay:**

- react-aria/src/button/useButton.ts khai báo nhiều overload theo elementType ('button','a','div','input','span') và comment 'Order with overrides is important: button should be default' - kiểu trả về đổi theo phần tử thật.
- preventFocusOnPress có chú thích cảnh báo rõ có thể làm nút không truy cập được và chỉ nên dùng khi có tương tác bàn phím thay thế (MenuTrigger của ComboBox, tăng/giảm NumberField).
- react-aria/src/dialog/useDialog.ts: không dùng aria-modal vì lỗi Safari (có link bug WebKit 211934), thay bằng ẩn các phần tử ngoài; chờ 500 ms rồi blur/focus lại để VoiceOver iOS đọc hộp thoại; cảnh báo console ở dev nếu thiếu aria-label/aria-labelledby.
- react-aria/src/i18n/I18nProvider.tsx tách hai thành phần (có locale / mặc định) để tránh gọi useDefaultLocale gây re-render; direction suy ra bằng `isRTL(locale) ? 'rtl' : 'ltr'`.
- @react-aria/button/src/index.ts và @react-aria/i18n/src/index.ts chỉ re-export từ react-aria/\*: giữ gói cũ tương thích trong khi mã thật gom về một gói.

**Học được:**

- Tách hành vi/a11y thành hook trả props; phần nhìn do người dùng quyết.
- Mỗi hack tương thích trình duyệt/trình đọc màn hình phải kèm comment nêu lỗi và link bug.
- Cảnh báo dev-only cho lỗi a11y thường gặp (dialog không có tên).
- Locale và hướng chữ đến từ một provider và một hook (useLocale), dùng chung cho định dạng ngày/số/danh sách (useDateFormatter, useNumberFormatter, useListFormatter, useCollator, useFilter).
- Khi gom gói, giữ gói cũ làm lớp re-export mỏng.

**Cách áp dụng:** Đọc packages/react-aria/src/dialog/useDialog.ts, button/useButton.ts, rồi i18n/I18nProvider.tsx. Bắt chước khi viết thành phần tự dựng cần chuẩn ARIA (dialog, button, popover) hoặc khi thêm hỗ trợ RTL/locale cho app.

**Tránh/giới hạn:** Không sao chép nguyên mã Adobe vào dự án khác mà không giữ header Apache-2.0 và thông báo NOTICE nếu có. Không dùng tên/logo Spectrum. Mới đọc 3 hook và 2 index; useOverlayFocusContain, usePress, chuỗi localized chưa đọc. Chưa chạy test.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/react-aria/src/button/useButton.ts`, `packages/react-aria/src/dialog/useDialog.ts`, `packages/react-aria/src/i18n/I18nProvider.tsx`, `packages/@react-aria/button/src/index.ts`, `packages/@react-aria/i18n/src/index.ts`, `LICENSE`.

Nguồn ghim: [packages/react-aria/src/button/useButton.ts](<https://github.com/adobe/react-spectrum/blob/70a6e8fd83da6b29c052e84f14d8a1e55eca0b71/packages/react-aria/src/button/useButton.ts>), [packages/react-aria/src/dialog/useDialog.ts](<https://github.com/adobe/react-spectrum/blob/70a6e8fd83da6b29c052e84f14d8a1e55eca0b71/packages/react-aria/src/dialog/useDialog.ts>), [packages/react-aria/src/i18n/I18nProvider.tsx](<https://github.com/adobe/react-spectrum/blob/70a6e8fd83da6b29c052e84f14d8a1e55eca0b71/packages/react-aria/src/i18n/I18nProvider.tsx>), [packages/@react-aria/i18n/src/index.ts](<https://github.com/adobe/react-spectrum/blob/70a6e8fd83da6b29c052e84f14d8a1e55eca0b71/packages/@react-aria/i18n/src/index.ts>), [packages/@react-aria/button/src/index.ts](<https://github.com/adobe/react-spectrum/blob/70a6e8fd83da6b29c052e84f14d8a1e55eca0b71/packages/@react-aria/button/src/index.ts>).

## Material Web: thành phần Lit với token component có danh sách cho phép (9/10)

**Là khuôn chuẩn cho:** Khuôn web component dùng token theo từng component, mixin theme kiểm token hợp lệ và biến CSS riêng tư ở :host.

[liên kết](https://github.com/material-components/material-web/tree/86a9ab8b346eb38c333f1fa81d870ef52587fc12/button) · `material-components/material-web` · license: Apache-2.0 (LICENSE) · ★ 11.552 (2026-12-18) · đọc mã tại `86a9ab8b`

Hồ sơ đầy đủ trong kho: [material-web](../06-ui-ux-design/README.md#ch-material-web).

**Vì sao hay:**

- tokens/\_md-comp-filled-button.scss (143 dòng) khai báo danh sách $supported-tokens (vd 'container-shape-start-start', 'disabled-container-opacity') thành hợp đồng công khai của component.
- button/internal/\_filled-button.scss: mixin theme báo @error 'is not a supported token' nếu token không thuộc danh sách, và chỉ xuất biến --md-filled-button-\* cho giá trị có thật.
- Mixin styles đổ token vào biến riêng tư --\_ ở :host, tách tầng token công khai khỏi nội bộ.
- button/internal/button.ts (213 dòng) là lớp trừu tượng dùng chung, shadowRootOptions delegatesFocus: true, thuộc tính softDisabled (soft-disabled) có dẫn chiếu APG; md-filled-button chỉ ghép các stylesheet; mỗi biến thể có file \_test.ts.

**Học được:**

- Mỗi component có tập token được liệt kê tường minh; build lỗi khi dùng token ngoài danh sách.
- Phân tầng biến CSS: công khai (--md-filled-button-\*) → riêng tư (--\_\*) trong :host.
- Tách lớp nội bộ trừu tượng khỏi lớp @customElement mỏng.
- Cân nhắc trạng thái disabled còn focus được (soft-disabled) cho khả năng truy cập.

**Cách áp dụng:** Đọc tokens/\_md-comp-filled-button.scss, rồi button/internal/\_filled-button.scss và button/internal/button.ts. Bắt chước cách chốt hợp đồng token và kiểm tra bằng mixin khi làm thư viện web component hoặc theme hoá.

**Tránh/giới hạn:** README ghi dự án ở chế độ bảo trì chờ người nhận (maintenance mode), nên cần cân nhắc độ cập nhật. Không sao chép biểu tượng, nhãn hiệu Material/Google hay icon font. Chưa chạy build/test.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `README.md`, `tokens/_md-comp-filled-button.scss`, `button/internal/_filled-button.scss`, `button/internal/button.ts`, `button/filled-button.ts`, `LICENSE`.

Nguồn ghim: [tokens/\_md-comp-filled-button.scss](<https://github.com/material-components/material-web/blob/86a9ab8b346eb38c333f1fa81d870ef52587fc12/tokens/_md-comp-filled-button.scss>), [button/internal/\_filled-button.scss](<https://github.com/material-components/material-web/blob/86a9ab8b346eb38c333f1fa81d870ef52587fc12/button/internal/_filled-button.scss>), [button/internal/button.ts](<https://github.com/material-components/material-web/blob/86a9ab8b346eb38c333f1fa81d870ef52587fc12/button/internal/button.ts>), [README.md](<https://github.com/material-components/material-web/blob/86a9ab8b346eb38c333f1fa81d870ef52587fc12/README.md>).

## Carbon: token theme chuẩn DTCG, resolver và kiểm tương phản (9/10)

**Là khuôn chuẩn cho:** Khuôn quản lý token theme nhiều chủ đề: nguồn DTCG, resolver liệt kê file, build bằng Style Dictionary, validator đo tương phản.

[liên kết](https://github.com/carbon-design-system/carbon/tree/23c90a80e56f998024917035c56843825e703f37/packages/themes) · `carbon-design-system/carbon` · license: Apache-2.0 (LICENSE) · ★ 9.706 (2026-12-18) · đọc mã tại `23c90a80`

Hồ sơ đầy đủ trong kho: [carbon](../06-ui-ux-design/README.md#ch-carbon).

**Vì sao hay:**

- packages/themes/tokens/README.md nêu nguồn sự thật là định dạng DTCG 2025.10, mỗi token bắt buộc $type, $value, $description; khoá token chính là tên biến Sass/CSS (vd background-hover → --cds-background-hover).
- themes.resolver.json khai báo palette làm set và 'theme' làm modifier với 4 context (white, g10, g90, g100), mỗi context là danh sách file .tokens.json; token trong theme tham chiếu palette bằng alias {gray.80} hoặc JSON Pointer ($ref) khi cần alpha riêng (white/theme.tokens.json).
- style-dictionary/sd.config.js chạy mỗi theme một lượt resolve, gỡ $schema/$description gốc để va chạm token thật làm hỏng build, dùng namespace extension com.ibm.carbon.
- src/theme-generator/validate-theme.ts (571 dòng) gắn ngưỡng cụ thể: text-on-color 4.5, border-interactive 3 (WCAG 1.4.11), có phân loại lỗi và cảnh báo.

**Học được:**

- Nguồn token là JSON chuẩn DTCG, mọi định dạng đầu ra sinh từ đó.
- Dùng resolver/modifier để mô tả nhiều chủ đề chung một palette.
- Metadata riêng nằm trong $extensions với namespace tên tổ chức, công cụ bỏ qua vẫn đọc đúng giá trị.
- Kiểm tương phản bằng mã với ngưỡng tên rõ ràng trong validator.

**Cách áp dụng:** Đọc packages/themes/tokens/README.md, themes.resolver.json, rồi style-dictionary/sd.config.js và validate-theme.ts. Bắt chước khi thiết kế bộ token đa theme (sáng/tối) có kiểm tương phản tự động.

**Tránh/giới hạn:** Monorepo rất lớn (hơn 8 GB), chỉ đọc packages/themes. Không sao chép phông IBM Plex, icon, pictogram hay nhận diện IBM/Carbon. Phần 'next' (V12) thử nghiệm, chưa đọc. Chưa chạy build/test.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/themes/tokens/README.md`, `packages/themes/tokens/themes.resolver.json`, `packages/themes/tokens/themes/white/theme.tokens.json`, `packages/themes/style-dictionary/sd.config.js`, `packages/themes/src/theme-generator/validate-theme.ts`, `packages/styles/AGENTS.md`, `LICENSE`.

Nguồn ghim: [packages/themes/tokens/README.md](<https://github.com/carbon-design-system/carbon/blob/23c90a80e56f998024917035c56843825e703f37/packages/themes/tokens/README.md>), [packages/themes/tokens/themes.resolver.json](<https://github.com/carbon-design-system/carbon/blob/23c90a80e56f998024917035c56843825e703f37/packages/themes/tokens/themes.resolver.json>), [packages/themes/tokens/themes/white/theme.tokens.json](<https://github.com/carbon-design-system/carbon/blob/23c90a80e56f998024917035c56843825e703f37/packages/themes/tokens/themes/white/theme.tokens.json>), [packages/themes/style-dictionary/sd.config.js](<https://github.com/carbon-design-system/carbon/blob/23c90a80e56f998024917035c56843825e703f37/packages/themes/style-dictionary/sd.config.js>), [packages/themes/src/theme-generator/validate-theme.ts](<https://github.com/carbon-design-system/carbon/blob/23c90a80e56f998024917035c56843825e703f37/packages/themes/src/theme-generator/validate-theme.ts>).

## Radix Themes: token CSS có thang tỉ lệ, bóng 6 bậc, trạng thái nút (9/10)

**Là khuôn chuẩn cho:** Khuôn thư viện CSS thuần: token khoảng cách/bóng/màu tách file, component dùng :where để hạ độ ưu tiên, trạng thái nút đầy đủ.

[liên kết](https://github.com/radix-ui/themes/tree/1faff10ac26ae17f09944d418c6949b93fc6b566/packages/radix-ui-themes/src) · `radix-ui/themes` · license: MIT (LICENSE, Copyright (c) 2023 WorkOS) · ★ 8.937 (2026-12-18) · đọc mã tại `1faff10a`

**Vì sao hay:**

- styles/tokens/space.css: 9 bậc --space-1..9 (4px đến 64px) đều nhân với --scaling; scaling.css đổi tỉ lệ 90% đến 110% qua thuộc tính data-scaling.
- styles/tokens/shadow.css: --shadow-1..6 xếp lớp (viền 1px bằng gray-a3, bóng ngắn, bóng mờ rộng), có nhánh @supports color-mix; color.css có --color-background/panel/overlay/surface đổi riêng cho .dark và đặt color-scheme theo class light/dark.
- components/\_internal/base-button.css: focus-visible vẽ outline 2px var(--focus-8) offset 2px; hover bọc trong @media (hover: hover); [data-disabled] đặt màu gray-a8, bỏ bóng, outline none; có nhánh pointer: coarse.
- components/tooltip.css: hoạt ảnh chỉ bật trong @media (prefers-reduced-motion: no-preference). AGENTS.md ở gốc mô tả cấu trúc monorepo cho agent.

**Học được:**

- Tách token theo file (space, radius, shadow, typography, color) và nhân mọi cỡ với một biến scaling.
- Bọc selector component trong :where để người dùng ghi đè dễ, trạng thái qua data-attribute (data-disabled, data-state).
- Chỉ gắn hover trong @media (hover: hover) và hoạt ảnh trong prefers-reduced-motion: no-preference.
- Bóng nhiều lớp: một viền 1px bằng alpha + bóng đổ mềm, dùng biến alpha của thang xám.

**Cách áp dụng:** Đọc space.css, shadow.css và base-button.css; chép cấu trúc thang bậc và mẫu trạng thái nút. Dùng no-preference làm mặc định cho mọi animation mới.

**Tránh/giới hạn:** MIT (Copyright WorkOS). Màu lấy từ gói @radix-ui/colors (import ngoài, chưa đọc license gói đó). Repo đẩy lần cuối 2026-04-11, ít cập nhật hơn nhóm khác. Không chép thương hiệu Radix/WorkOS.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/radix-ui-themes/src/styles/tokens/space.css`, `packages/radix-ui-themes/src/styles/tokens/scaling.css`, `packages/radix-ui-themes/src/styles/tokens/shadow.css`, `packages/radix-ui-themes/src/styles/tokens/color.css`, `packages/radix-ui-themes/src/components/button.css`, `packages/radix-ui-themes/src/components/_internal/base-button.css`, `packages/radix-ui-themes/src/components/tooltip.css`, `AGENTS.md`, `LICENSE`.

Nguồn ghim: [packages/radix-ui-themes/src/styles/tokens/space.css](<https://github.com/radix-ui/themes/blob/1faff10ac26ae17f09944d418c6949b93fc6b566/packages/radix-ui-themes/src/styles/tokens/space.css>), [packages/radix-ui-themes/src/styles/tokens/shadow.css](<https://github.com/radix-ui/themes/blob/1faff10ac26ae17f09944d418c6949b93fc6b566/packages/radix-ui-themes/src/styles/tokens/shadow.css>), [packages/radix-ui-themes/src/components/\_internal/base-button.css](<https://github.com/radix-ui/themes/blob/1faff10ac26ae17f09944d418c6949b93fc6b566/packages/radix-ui-themes/src/components/_internal/base-button.css>), [packages/radix-ui-themes/src/components/tooltip.css](<https://github.com/radix-ui/themes/blob/1faff10ac26ae17f09944d418c6949b93fc6b566/packages/radix-ui-themes/src/components/tooltip.css>).

## Style Dictionary: đường ống token đa nền tảng (9/10)

**Là khuôn chuẩn cho:** Khuôn biến một nguồn design token thành đầu ra nhiều nền tảng qua transform, transformGroup và format đăng ký được.

[liên kết](https://github.com/style-dictionary/style-dictionary/tree/539ed7f8f28d01fede11122966646a3d6011f1fe/lib) · `style-dictionary/style-dictionary` · license: Apache-2.0 (LICENSE; có thêm file NOTICE) · ★ 4.948 (2026-12-18) · đọc mã tại `539ed7f8`

Hồ sơ đầy đủ trong kho: [style-dictionary](../06-ui-ux-design/README.md#ch-style-dictionary).

**Vì sao hay:**

- lib/enums/transformTypes.js chỉ có 3 loại transform (attribute, name, value), nên khái niệm gọn và dễ mở rộng.
- lib/common/transformGroups.js gom transform thành nhóm theo nền tảng, ví dụ nhóm web = [attributeCti, nameKebab, sizePx, colorCss]; lib/common/transforms.js (1687 dòng) có mỗi transform gắn filter (vd colorHex chỉ áp cho token màu).
- examples/advanced/multi-brand-multi-platform/build.js sinh cấu hình động cho 3 thương hiệu và 3 nền tảng (web, android, ios) từ cùng một bộ nguồn tách brands/globals/platforms.
- Có 20 ví dụ trong examples/advanced; .github/workflows/verify.yml chạy lint, test node, test trình duyệt, test hiệu năng trên ma trận node 22.0 và lts, ubuntu và windows.

**Học được:**

- Tách nguồn token theo chiều: globals, brands, platforms; ghép bằng glob theo cấu hình sinh động.
- Mỗi transform = {type, filter, transform}; filter quyết định áp cho token nào, nhóm transform đặt tên theo nền tảng.
- Đầu ra là format đăng ký riêng; thêm nền tảng không đụng nguồn.
- Có test hiệu năng và snapshot cho đầu ra build.

**Cách áp dụng:** Đọc lib/common/transformGroups.js rồi transforms.js, sau đó examples/advanced/multi-brand-multi-platform/build.js. Dùng khi dựng pipeline token cho nhiều thương hiệu hoặc nền tảng, hoặc khi thiết kế transform tuỳ biến.

**Tránh/giới hạn:** Cấu hình mặc định thiên về cấu trúc CTI nên dễ lệch khi dùng DTCG; chưa kiểm khả năng tương thích DTCG ở bản này. Chưa chạy build hay test.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `lib/enums/transformTypes.js`, `lib/common/transformGroups.js`, `lib/common/transforms.js`, `examples/advanced/multi-brand-multi-platform/build.js`, `.github/workflows/verify.yml`, `LICENSE`.

Nguồn ghim: [lib/common/transformGroups.js](<https://github.com/style-dictionary/style-dictionary/blob/539ed7f8f28d01fede11122966646a3d6011f1fe/lib/common/transformGroups.js>), [lib/common/transforms.js](<https://github.com/style-dictionary/style-dictionary/blob/539ed7f8f28d01fede11122966646a3d6011f1fe/lib/common/transforms.js>), [examples/advanced/multi-brand-multi-platform/build.js](<https://github.com/style-dictionary/style-dictionary/blob/539ed7f8f28d01fede11122966646a3d6011f1fe/examples/advanced/multi-brand-multi-platform/build.js>), [.github/workflows/verify.yml](<https://github.com/style-dictionary/style-dictionary/blob/539ed7f8f28d01fede11122966646a3d6011f1fe/.github/workflows/verify.yml>).

## Primer React: quy ước CSS Modules, data-attribute biến thể và API nội dung thành phần (9/10)

**Là khuôn chuẩn cho:** Bộ quy ước viết thành phần React có kiểu dáng bằng CSS Modules, biến thể qua data-attribute và quyết định API children-hay-data, ghi thành tài liệu cho người đóng góp.

[liên kết](https://github.com/primer/react/tree/812664d2de7be7423523f15c5a1cfa4e13ee56a7/contributor-docs) · `primer/react` · license: MIT (LICENSE: Copyright (c) 2018 GitHub, Inc.) · ★ 3.958 (2026-12-18) · đọc mã tại `812664d2`

Hồ sơ đầy đủ trong kho: [primer-react](../06-ui-ux-design/README.md#ch-primer-react).

**Vì sao hay:**

- contributor-docs/authoring-css.md quy định lớp được biên dịch thành `prc-{folder}-{local}-` cộng hash, nên tên lớp nội bộ đặt chung chung bằng PascalCase; trạng thái dùng pseudo-class (`.Button:disabled`) thay vì lớp `ButtonDisabled`.
- Cùng file: biến thể dùng data-attribute (data-size, data-variant, data-loading) bọc trong `:where(...)` để specificity bằng 0; ButtonBase.module.css thực tế có 28 chỗ dùng ba thuộc tính này.
- Cùng file: chỉ cho className ở phần tử gốc, thuộc tính cần tuỳ biến ở lớp dưới thì mở biến CSS; không thêm fallback cho biến primitives; ưu tiên CSS không mới hơn Baseline 2022, mới hơn thì dùng @supports.
- component-contents-api-patterns.md so sánh nội dung truyền bằng children và bằng data (`items={[...]}`) với ví dụ cùng một List và nêu tiêu chí chọn.
- principles.md ngắn, có hành vi kiểm được (ví dụ 'Engineer just enough of a solution', 'strong opinions, weakly held').

**Học được:**

- Đặt tên lớp CSS theo ý định, để công cụ thêm tiền tố và hash tránh va chạm.
- Biến thể = data-attribute + :where(); trạng thái = pseudo-class; không dùng lớp modifier.
- Một className ở gốc; mở biến CSS thay vì nhiều className con.
- Viết tài liệu quyết định API (children hay data) kèm cả hai phương án và tiêu chí chọn.

**Cách áp dụng:** Đọc contributor-docs/authoring-css.md trước, rồi principles.md và component-contents-api-patterns.md; đối chiếu packages/react/src/Button/ButtonBase.module.css. Dùng khi đặt quy ước CSS cho thư viện thành phần React trong monorepo.

**Tránh/giới hạn:** Đọc docs và một file CSS; mã TSX của Button/ActionList chưa đọc kỹ nên chưa nêu thông tin về nó. Tên, logo và token màu của Primer/GitHub là nhãn hiệu/tài sản thương hiệu: không sao chép. Chưa chạy lint hay test. Primer primitives đã có mẫu riêng.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `contributor-docs/authoring-css.md`, `contributor-docs/principles.md`, `contributor-docs/component-contents-api-patterns.md`, `packages/react/src/Button/ButtonBase.module.css`, `LICENSE`.

Nguồn ghim: [contributor-docs/authoring-css.md](<https://github.com/primer/react/blob/812664d2de7be7423523f15c5a1cfa4e13ee56a7/contributor-docs/authoring-css.md>), [contributor-docs/principles.md](<https://github.com/primer/react/blob/812664d2de7be7423523f15c5a1cfa4e13ee56a7/contributor-docs/principles.md>), [contributor-docs/component-contents-api-patterns.md](<https://github.com/primer/react/blob/812664d2de7be7423523f15c5a1cfa4e13ee56a7/contributor-docs/component-contents-api-patterns.md>), [packages/react/src/Button/ButtonBase.module.css](<https://github.com/primer/react/blob/812664d2de7be7423523f15c5a1cfa4e13ee56a7/packages/react/src/Button/ButtonBase.module.css>).

## Ariakit: Button/Disclosure bằng hook + store tách lõi và lớp React (8/10)

**Là khuôn chuẩn cho:** Khuôn thành phần truy cập được: hook trả props, thành phần chỉ render, trạng thái nằm trong store tách khỏi framework (lõi dùng chung cho React và Solid).

[liên kết](https://github.com/ariakit/ariakit/tree/aa06b6704d4524d5fdc8e5dd6e5fda07cd4ce6cc/packages/ariakit-react-components/src) · `ariakit/ariakit` · license: MIT theo từng gói (packages/ariakit-store/license: Copyright (c) 2025-present Ariakit FZ-LLC; package.json các gói liên quan: MIT); không có LICENSE ở gốc repo; ariakit-ui/ariakit-scripts không khai license · ★ 8.688 (2026-12-18) · đọc mã tại `aa06b670`

**Vì sao hay:**

- button/button.tsx: useButton chỉ thêm role='button' khi phần tử không phải button gốc và không phải thẻ a (`role: !isNativeButton && tagName !== "a" ? "button" : undefined`), rồi chuyển cho useCommand; có ví dụ @example trong JSDoc.
- button/utils.ts: withDefaultButtonType chỉ thêm type='button' khi không có `render` và `type` chưa đặt - tránh nút vô tình submit form.
- disclosure/disclosure-store.ts bọc lõi `@ariakit/components/disclosure/disclosure-store` bằng useStore/useStoreProps cho 'open'/'setOpen', 'mounted'/'setMounted', 'animated': trạng thái vừa kiểm soát được vừa không kiểm soát được.
- Cấu trúc packages/ có ariakit-components (lõi), ariakit-react-components, ariakit-solid-components, ariakit-store, ariakit-react-store: cùng lõi hai framework.

**Học được:**

- Hook trả props + createElement/forwardRef; thành phần không giữ logic.
- Phần tử không phải thẻ gốc thì hook tự thêm role/thuộc tính truy cập.
- Trạng thái thành phần nằm ở store, hỗ trợ cả kiểm soát từ ngoài (open/setOpen) lẫn nội bộ.
- Tách lõi độc lập framework khỏi lớp binding.

**Cách áp dụng:** Đọc button/button.tsx và button/utils.ts, rồi disclosure/disclosure-store.ts trong packages/ariakit-react-components/src. Bắt chước khuôn hook + store khi cần thành phần truy cập được dùng cho nhiều framework.

**Tránh/giới hạn:** RIGHTS: repo không có LICENSE ở gốc (API ghi null); đã đọc license ở cấp gói: packages/ariakit-store/license là MIT, Copyright (c) 2025-present Ariakit FZ-LLC, và package.json các gói ariakit-components, ariakit-react-components, ariakit-react, ariakit-store... ghi "license": "MIT"; nhưng packages/ariakit-ui và ariakit-scripts không có trường license/tệp license, và thư mục website/app/templates chưa kiểm - nên chỉ học khuôn từ các gói MIT và rights=1. Không sao chép nội dung website hay thành phần ngoài các gói MIT. Chưa đọc lõi @ariakit/components. Chưa chạy test.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `packages/ariakit-react-components/src/button/button.tsx`, `packages/ariakit-react-components/src/button/utils.ts`, `packages/ariakit-react-components/src/disclosure/disclosure-store.ts`, `packages/ariakit-store/license`, `packages/ariakit-react-components/package.json`.

Nguồn ghim: [packages/ariakit-react-components/src/button/button.tsx](<https://github.com/ariakit/ariakit/blob/aa06b6704d4524d5fdc8e5dd6e5fda07cd4ce6cc/packages/ariakit-react-components/src/button/button.tsx>), [packages/ariakit-react-components/src/button/utils.ts](<https://github.com/ariakit/ariakit/blob/aa06b6704d4524d5fdc8e5dd6e5fda07cd4ce6cc/packages/ariakit-react-components/src/button/utils.ts>), [packages/ariakit-react-components/src/disclosure/disclosure-store.ts](<https://github.com/ariakit/ariakit/blob/aa06b6704d4524d5fdc8e5dd6e5fda07cd4ce6cc/packages/ariakit-react-components/src/disclosure/disclosure-store.ts>), [packages/ariakit-store/license](<https://github.com/ariakit/ariakit/blob/aa06b6704d4524d5fdc8e5dd6e5fda07cd4ce6cc/packages/ariakit-store/license>).

## USWDS: token màu/đơn vị theo thang số + skill truy cập cho agent (8/10)

**Là khuôn chuẩn cho:** Hệ thiết kế chính phủ lấy khả năng truy cập làm điều kiện cứng: thang màu có số cấp, mixin trạng thái nút, hỗ trợ forced-colors, và skill a11y cho agent.

[liên kết](https://github.com/uswds/uswds/tree/5775d507a62a81bfa28015746bcdce17bd083f8a) · `uswds/uswds` · license: LICENSE.md mô tả nhiều lớp: sửa đổi của GSA phát hành CC0 (công cộng); thành phần bên thứ ba Apache-2.0, SIL OFL-1.1, MIT, CC0 (probe/API: NOASSERTION) · ★ 7.263 (2026-12-18) · đọc mã tại `5775d507`

Hồ sơ đầy đủ trong kho: [uswds](../06-ui-ux-design/README.md#ch-uswds).

**Vì sao hay:**

- packages/uswds-core/src/styles/tokens/color/\_blue.scss: thang xám-xanh đánh số 5..90 và nhánh 'vivid'; đặt tên số cho phép suy cặp tương phản theo hiệu số cấp.
- packages/usa-button/src/styles/\_usa-button.scss: hover/active đổi cấp (primary, primary-dark, primary-darker) qua mixin set-text-and-bg; disabled dùng cả :disabled lẫn [aria-disabled=true]; focus offset; khối @media (forced-colors: active) đặt viền cho chế độ tương phản cao.
- packages/uswds-core/src/styles/settings/\_settings-general.scss: $theme-focus-color blue-40v, width 0.5 đơn vị, style solid; cấu hình qua biến !default.
- .agents/skills/uswds-accessibility/SKILL.md: ngưỡng WCAG 2.1 AA, 4.5:1 chữ và 3:1 thành phần UI, mục tiêu chạm 24x24 CSS px, tôn trọng prefers-reduced-motion/forced-colors/zoom 400%; lỗi Axe trong test:a11y là chặn. AGENTS.md nêu CI chạy Playwright + Axe.

**Học được:**

- Đặt tên màu theo thang số để suy tương phản, và cấu hình theme bằng biến !default.
- Kiểu disabled gộp thuộc tính disabled và aria-disabled; luôn có nhánh forced-colors.
- Viết 'bất khả xâm phạm' a11y thành danh sách đánh số trong skill của agent, kèm tiêu chí WCAG cụ thể.
- Kiểm a11y bằng máy (Axe) là cổng chặn nhưng không thay kiểm thủ công với trình đọc màn hình.

**Cách áp dụng:** Đọc SKILL.md a11y và \_usa-button.scss; chép danh sách bất biến a11y vào luật của dự án và mẫu trạng thái nút (hover/active/disabled/forced-colors). Dùng thang màu có số cho palette.

**Tránh/giới hạn:** Giấy phép nhiều lớp (LICENSE.md): phần phần mềm GSA là CC0/công cộng, nhưng icon Material (Apache-2.0), font Source Sans/Merriweather/Public Sans (SIL OFL 1.1), Roboto Mono (Apache-2.0), normalize (MIT/CC0) có điều kiện riêng. API báo NOASSERTION. Dấu hiệu, logo và cờ chính phủ Mỹ không được dùng lại. Sass + Gulp, đã đọc 2 file SCSS nhưng chưa đọc test.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `AGENTS.md`, `packages/usa-button/src/styles/_usa-button.scss`, `packages/uswds-core/src/styles/tokens/color/_blue.scss`, `packages/uswds-core/src/styles/settings/_settings-general.scss`, `.agents/skills/uswds-accessibility/SKILL.md`, `LICENSE.md`.

Nguồn ghim: [packages/usa-button/src/styles/\_usa-button.scss](<https://github.com/uswds/uswds/blob/5775d507a62a81bfa28015746bcdce17bd083f8a/packages/usa-button/src/styles/_usa-button.scss>), [packages/uswds-core/src/styles/tokens/color/\_blue.scss](<https://github.com/uswds/uswds/blob/5775d507a62a81bfa28015746bcdce17bd083f8a/packages/uswds-core/src/styles/tokens/color/_blue.scss>), [.agents/skills/uswds-accessibility/SKILL.md](<https://github.com/uswds/uswds/blob/5775d507a62a81bfa28015746bcdce17bd083f8a/.agents/skills/uswds-accessibility/SKILL.md>), [LICENSE.md](<https://github.com/uswds/uswds/blob/5775d507a62a81bfa28015746bcdce17bd083f8a/LICENSE.md>).

## Primer Primitives: token JSON5 có metadata cho LLM và cổng tương phản (8/10)

**Là khuôn chuẩn cho:** Cách quản trị token thiết kế: định dạng W3C, tầng base/functional, ghi đè theo chủ đề, kèm luật cho LLM và kiểm tương phản bằng cấu hình.

[liên kết](https://github.com/primer/primitives/tree/98abf5c5801d7bc3c4f0b5fd8479dfc91eaa350f) · `primer/primitives` · license: MIT (LICENSE, Copyright (c) 2018 GitHub Inc.) · ★ 429 (2026-12-18) · đọc mã tại `98abf5c5`

**Vì sao hay:**

- src/tokens/functional/color/fgColor.json5: mỗi token có $value, $type, $description, org.primer.overrides (dark, dark-dimmed, các bản high-contrast, tritanopia...) và org.primer.llm với usage + rules (vd muted không dùng cho nội dung chính).
- DESIGN\_TOKENS\_GUIDE.md: bảng cặp nền/chữ (emphasis phải đi với onEmphasis, bgColor-muted không đi với fgColor-muted), ngưỡng 4.5:1 chữ và 3:1 UI, quy tắc 'không dùng giá trị thô'.
- scripts/colorContrast.config.ts: danh sách cặp (fg, bg) phải đạt contrast.text 4.5 / contrast.border 3, bản high-contrast 7 / 4.5; contributor-docs/agents/token-authoring.md hướng dẫn thêm cặp vào cấu hình thay vì viết test rời.
- src/tokens/functional/motion/motion.json5: duration micro/short/medium kèm rule 'giữ tương tác UI ≤300ms, không quá 500ms'. AGENTS.md ép chạy lint, format, test, build sau mỗi thay đổi.

**Học được:**

- Ghi quy tắc dùng token ngay trong token (usage, rules) để agent đọc được thay vì chỉ đặt tên.
- Mỗi chủ đề (dark, dimmed, high-contrast) chỉ khai báo phần ghi đè trên token chuẩn.
- Biến tương phản thành dữ liệu kiểm được: danh sách cặp + ngưỡng + script chạy trong CI.
- Tách tầng base (thang thô) và functional (vai trò), component dùng tầng functional.
- Đặt trần thời lượng chuyển động thành token kèm luật.

**Cách áp dụng:** Đọc DESIGN\_TOKENS\_GUIDE.md, rồi fgColor.json5 và colorContrast.config.ts. Dùng cùng khuôn: token có description + rules, bảng cặp màu bắt buộc, và cổng tương phản do máy chạy.

**Tránh/giới hạn:** MIT (Copyright GitHub Inc.) cho mã/token; tên GitHub/Primer, logo và hình readme-\*.png là nhãn hiệu/asset, không dùng lại. Bộ build là Style Dictionary, chưa chạy (chỉ đọc). Sao thấp (429) nhưng là nguồn token của GitHub.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `DESIGN_TOKENS_GUIDE.md`, `src/tokens/functional/color/fgColor.json5`, `src/tokens/functional/motion/motion.json5`, `scripts/colorContrast.config.ts`, `contributor-docs/agents/token-authoring.md`, `LICENSE`.

Nguồn ghim: [DESIGN\_TOKENS\_GUIDE.md](<https://github.com/primer/primitives/blob/98abf5c5801d7bc3c4f0b5fd8479dfc91eaa350f/DESIGN_TOKENS_GUIDE.md>), [src/tokens/functional/color/fgColor.json5](<https://github.com/primer/primitives/blob/98abf5c5801d7bc3c4f0b5fd8479dfc91eaa350f/src/tokens/functional/color/fgColor.json5>), [scripts/colorContrast.config.ts](<https://github.com/primer/primitives/blob/98abf5c5801d7bc3c4f0b5fd8479dfc91eaa350f/scripts/colorContrast.config.ts>), [src/tokens/functional/motion/motion.json5](<https://github.com/primer/primitives/blob/98abf5c5801d7bc3c4f0b5fd8479dfc91eaa350f/src/tokens/functional/motion/motion.json5>).

## GOV.UK Frontend: khuôn một component (nút) (7/10)

**Là khuôn chuẩn cho:** Khuôn đóng gói một component HTML/Sass/JS gồm template Nunjucks, spec tham số bằng YAML, JS tăng cường tiến bộ, test jsdom và puppeteer.

[liên kết](https://github.com/alphagov/govuk-frontend/tree/61255fb8246e039e51d571f3997f785a09c96710/packages/govuk-frontend/src/govuk/components/button) · `alphagov/govuk-frontend` · license: MIT (LICENSE.txt, Copyright Crown Copyright / Government Digital Service) · ★ 1.491 (2026-12-18) · đọc mã tại `61255fb8`

Hồ sơ đầy đủ trong kho: [gov-uk-frontend](../06-ui-ux-design/README.md#ch-gov-uk-frontend).

**Vì sao hay:**

- button.yaml liệt kê từng tham số (text, html, type, href, isStartButton, preventDoubleClick...) kèm required và mô tả, và có mục examples (default, hover, focus, disabled, link, start) làm nguồn chung cho tài liệu và test.
- template.njk xuất ra thẻ a có role="button" khi có href, ngược lại xuất thẻ button, và đặt data-prevent-double-click chỉ khi tham số được truyền (so sánh với undefined), nên HTML có thể kiểm bằng test.
- button.mjs là JS tăng cường: hằng DEBOUNCE\_TIMEOUT\_IN\_SECONDS = 1, xử lý phím cách cho phần tử role=button, chống bấm đúp, và template vẫn dùng được khi không có JS.
- \_settings.scss khai báo biến công khai $govuk-button-background-colour với !default để người dùng ghi đè; thư mục có 2 file test (template.jsdom.test.js 165 dòng, button.puppeteer.test.js 385 dòng) và accessibility.puppeteer.test.mjs.

**Học được:**

- Mỗi component một thư mục: template, macro, spec YAML, \_settings (biến !default), \_mixin, JS, test; không đặt rải rác.
- Viết spec tham số dạng dữ liệu (YAML) rồi sinh tài liệu và ví dụ test từ đó.
- Hành vi JS chỉ là tăng cường trên HTML đã đúng; dùng data-module và data-\* để bật hành vi.
- Test chia tầng: kết xuất template (jsdom), hành vi trình duyệt, kiểm truy cập.

**Cách áp dụng:** Đọc button.yaml và template.njk trước, rồi button.mjs và \_settings.scss. Bắt chước cấu trúc thư mục và spec tham số khi dựng thư viện component server-rendered hoặc design system cho dịch vụ công.

**Tránh/giới hạn:** Không sao chép nhận diện GOV.UK (logo Crown, huy hiệu, phông Transport, màu thương hiệu): thương hiệu và Crown Copyright có điều kiện riêng. Template phụ thuộc Nunjucks. Chưa chạy test.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `packages/govuk-frontend/src/govuk/components/button/button.yaml`, `packages/govuk-frontend/src/govuk/components/button/template.njk`, `packages/govuk-frontend/src/govuk/components/button/button.mjs`, `packages/govuk-frontend/src/govuk/components/button/_settings.scss`, `packages/govuk-frontend/src/govuk/components/button/_mixin.scss`, `packages/govuk-frontend/src/govuk/components/button/template.jsdom.test.js`, `LICENSE.txt`.

Nguồn ghim: [packages/govuk-frontend/src/govuk/components/button/button.yaml](<https://github.com/alphagov/govuk-frontend/blob/61255fb8246e039e51d571f3997f785a09c96710/packages/govuk-frontend/src/govuk/components/button/button.yaml>), [packages/govuk-frontend/src/govuk/components/button/template.njk](<https://github.com/alphagov/govuk-frontend/blob/61255fb8246e039e51d571f3997f785a09c96710/packages/govuk-frontend/src/govuk/components/button/template.njk>), [packages/govuk-frontend/src/govuk/components/button/button.mjs](<https://github.com/alphagov/govuk-frontend/blob/61255fb8246e039e51d571f3997f785a09c96710/packages/govuk-frontend/src/govuk/components/button/button.mjs>), [packages/govuk-frontend/src/govuk/components/button/\_settings.scss](<https://github.com/alphagov/govuk-frontend/blob/61255fb8246e039e51d571f3997f785a09c96710/packages/govuk-frontend/src/govuk/components/button/_settings.scss>).
