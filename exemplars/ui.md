<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Giao diện và hệ thiết kế (7 mẫu)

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
