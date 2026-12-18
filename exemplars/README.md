<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: hay, đẹp, nổi tiếng

30 mẫu cụ thể để agent nhìn vào, học cách làm rồi áp dụng vào dự án của mình (khác với [adoption/](../adoption/README.md): đó là công cụ nên dùng, đây là khuôn nên bắt chước). Mỗi mẫu ghi vì sao hay (có bằng chứng từ file đã đọc), học được gì, cách áp dụng, và điều không được sao chép. Tra bằng thư viện: `stored-kb exemplars --type ui` hoặc `load().exemplars(type="ui")`.

| Loại | Số mẫu | Một số mẫu đầu |
|---|---|---|
| [Giao diện và hệ thiết kế](ui.md) | 7 | shadcn/ui: token ngữ nghĩa + Button cva, Mantine: biến CSS sinh tự động, Button module CSS, focus và giảm chuyển động, shadcn/ui: skill luật UI cho agent (Incorrect/Correct), daisyUI 5: theme bằng biến màu ngữ nghĩa OKLCH + skill cho agent |
| [Chỉ dẫn, skill và prompt cho agent](prompt.md) | 11 | AGENTS.md của mattpocock/skills (hợp đồng bảo trì bộ skill), Skill `writing-for-agents` (viết tài liệu cho agent) của mattpocock, Superpowers: skill test-driven-development và verification-before-completion, AGENTS.md lồng theo thư mục trong openai/codex (sandbox_integrity, ui_tree, rollout-trace, bottom_pane) |
| [Mã và kiến trúc dự án](code.md) | 5 | create-vite (packages/create-vite/template-\*), fastapi/full-stack-fastapi-template, alan2207/bulletproof-react, t3-oss/create-t3-app |
| [Chuyển động, hoạt ảnh và video](motion.md) | 7 | Motion (ex Framer Motion): cơ chế animation (spring/tween mặc định, frameloop, reduced motion), react-spring: vật lý spring, preset cấu hình, rafz, Animate.css: thư viện keyframe CSS thuần và biến thời lượng, Remotion: video lập trình bằng React (composition theo khung hình) |

## Tiêu chí và điểm

Điểm 0-10 = **nổi tiếng** (0-3: sao và mức dùng; chỉ là chỉ báo) + **chất lượng đáng học** (0-3: đã đọc file thấy cách làm chặt chẽ; mục chỉ đọc tài liệu tối đa 1; 3 điểm cần đọc từ 3 file) + **áp dụng được** (0-2) + **quyền dùng** (0-2: license dễ dãi 2, có điều kiện 1, không 0). Chỉ giữ mẫu từ 6 điểm.

## Cách agent dùng

1. Chọn loại mẫu khớp việc, đọc phần **Học được** và **Cách áp dụng**, rồi mở liên kết ghim commit để xem file gốc.
2. Bắt chước quy tắc và cấu trúc, không chép nội dung: đọc mục **Tránh/giới hạn** về license, nhãn hiệu, asset trước khi dùng.
3. Kiểm phiên bản hiện tại của mẫu (đã đổi gì kể từ commit ghi ở đây) trước khi dựa vào chi tiết.

Dữ liệu nguồn: `data/exemplars.json`; kiểm bằng `python3 -I scripts/build_exemplars.py --check`.
