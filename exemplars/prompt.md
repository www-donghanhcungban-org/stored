<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Chỉ dẫn, skill và prompt cho agent (24 mẫu)

Mẫu AGENTS.md, SKILL.md và bộ chỉ dẫn viết tốt để agent học cách viết chỉ dẫn. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## AGENTS.md của mattpocock/skills (hợp đồng bảo trì bộ skill) (10/10)

**Là khuôn chuẩn cho:** AGENTS.md 33 dòng nêu các bất biến cấu trúc của một repo skill và những nơi phải cập nhật đồng bộ khi thêm hay đổi skill.

[liên kết](https://github.com/mattpocock/skills/blob/349eb107553f051004ac8fb48323ba4e0e804193/AGENTS.md) · `mattpocock/skills` · license: MIT (LICENSE ở gốc repo, 'Copyright (c) 2026 Matt Pocock'; khớp API) · ★ 351.631 (2026-12-18) · đọc mã tại `349eb107`

Hồ sơ đầy đủ trong kho: [mattpocock-skills](../20-claude-plugins-ecosystem/README.md#3zc-kiểm-bài-5-repo-skill-đáng-lưu-matt-pocock-addy-osmani-cloudflare-obsidian-google-egm-bài-người-dùng-gửi-đọc-mã-16112026).

**Vì sao hay:**

- Mỗi đoạn là một bất biến kiểm được: skill ở thư mục promoted phải có tham chiếu trong README gốc và mục trong plugin.json; skill ở misc/in-progress/deprecated thì không. Cho biết cả lệnh kiểm (`claude plugin validate . --strict`).
- Có quy tắc đồng bộ ('router nói dối'): khi thêm, đổi tên hay bỏ skill, phải đọc lại ask-matt/SKILL.md và cập nhật, kèm lý do.
- Ghi quy ước cụ thể, kiểm được bằng grep: không dùng dấu gạch dài; skill gọi subagent phải nói bắt đầu bằng ngữ cảnh mới (vì Codex mặc định fork ngữ cảnh cha).
- Đi cùng SCOPE.md (35 dòng) đặt hai điều kiện để giữ issue: có thất bại quan sát được và hợp triết lý. Các quyết định đã loại nằm trong .out-of-scope/. Tức là phạm vi có tài liệu.

**Học được:**

- Liệt kê các bất biến cấu trúc và nơi cần cập nhật cùng lúc, kèm lệnh kiểm.
- Ghi quy ước dựa trên hành vi thực tế của harness (fork ngữ cảnh) thay vì lý thuyết.
- Tách SCOPE.md và .out-of-scope/ để từ chối đề xuất bằng tiêu chí đã ghi.
- Trỏ tới docs phụ (.agents/\*.md) bằng liên kết thay vì chép nội dung vào AGENTS.md.

**Cách áp dụng:** Đọc AGENTS.md rồi SCOPE.md; áp dụng khuôn 'danh mục thư mục, bất biến, nơi cần đồng bộ, lệnh kiểm' cho repo có nhiều tài sản cùng loại (skill, plugin, template).

**Tránh/giới hạn:** Đặc thù cho repo skill và plugin Claude Code của một tác giả (tên ask-matt, aihero.dev). Quy tắc 'không gạch dài' là sở thích cá nhân. Một số tham chiếu tới .agents/ (install-block, invocation, writing-docs, adr) tôi chưa đọc. Tên và nhãn hiệu cá nhân của tác giả không được dùng.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `SCOPE.md`, `skills/engineering/tdd/SKILL.md`, `skills/productivity/writing-for-agents/SKILL.md`, `LICENSE`.

Nguồn ghim: [AGENTS.md](<https://github.com/mattpocock/skills/blob/349eb107553f051004ac8fb48323ba4e0e804193/AGENTS.md>), [SCOPE.md](<https://github.com/mattpocock/skills/blob/349eb107553f051004ac8fb48323ba4e0e804193/SCOPE.md>), [skills/engineering/tdd/SKILL.md](<https://github.com/mattpocock/skills/blob/349eb107553f051004ac8fb48323ba4e0e804193/skills/engineering/tdd/SKILL.md>).

## Skill `writing-for-agents` (viết tài liệu cho agent) của mattpocock (10/10)

**Là khuôn chuẩn cho:** Tài liệu tham chiếu về cách viết skill, AGENTS.md và CLAUDE.md: con trỏ ngữ cảnh, tầng thông tin, tiêu chí hoàn thành, từ dẫn, cắt tỉa.

[liên kết](https://github.com/mattpocock/skills/blob/349eb107553f051004ac8fb48323ba4e0e804193/skills/productivity/writing-for-agents/SKILL.md) · `mattpocock/skills` · license: MIT (LICENSE ở gốc repo; khớp API) · ★ 351.631 (2026-12-18) · đọc mã tại `349eb107`

Hồ sơ đầy đủ trong kho: [mattpocock-skills](../20-claude-plugins-ecosystem/README.md#3zc-kiểm-bài-5-repo-skill-đáng-lưu-matt-pocock-addy-osmani-cloudflare-obsidian-google-egm-bài-người-dùng-gửi-đọc-mã-16112026).

**Vì sao hay:**

- Description một câu (viết tài liệu cho agent; dùng khi tạo/sửa skill, AGENTS.md, CLAUDE.md) đủ để kích hoạt đúng, và phần đặc thù skill được tách sang SKILL-MECHANICS.md (22 dòng) nạp theo điều kiện.
- Định nghĩa 'con trỏ ngữ cảnh': một dòng trong AGENTS.md hay description đều là điều kiện để nạp tài liệu; chính cách diễn đạt con trỏ quyết định độ tin cậy. Nên làm rõ con trỏ trước khi nhét nội dung vào file chính.
- Có hai khoản chi phí (ngữ cảnh cho agent, nhận thức cho người) và thang thông tin: bước trong file, tham chiếu trong file, tham chiếu tách riêng. Ghi tiêu chí hoàn thành cho mỗi bước: rõ và đòi hỏi đủ ('mỗi model đã sửa đều được tính' tốt hơn 'tạo danh sách thay đổi').
- Mục cắt tỉa: nguồn sự thật duy nhất, môi trường (package.json, config) cũng là nguồn sự thật nên tài liệu chỉ nên ghi thứ agent không tra cứu được, và xóa câu 'no-op' (agent vốn đã làm). Mục về phủ định: nêu hành vi đích thay vì cấm.

**Học được:**

- Tầng thông tin: bước chính trong file, tham chiếu theo nhánh tách ra file con, trỏ tới bằng điều kiện.
- Mỗi bước kết thúc bằng tiêu chí hoàn thành kiểm được và đòi hỏi đủ.
- Không lặp lại thứ môi trường đã nói; chỉ ghi quy ước ngầm, lý do và bẫy.
- Ưu tiên diễn đạt tích cực; chỉ dùng cấm cứng khi không phát biểu được tích cực.

**Cách áp dụng:** Đọc SKILL.md (81 dòng) trước khi viết hay rà AGENTS.md/CLAUDE.md/skill của dự án. Dùng nó làm checklist rà soát: mỗi dòng luôn nạp có phải con trỏ có điều kiện rõ không, có lặp thứ môi trường đã chứa không, có câu no-op không.

**Tránh/giới hạn:** Nhiều khái niệm trừu tượng (leading word, sprawl, sediment) và các lập luận về hành vi mô hình là quan điểm tác giả, chưa có số đo trong repo; không coi là chuẩn. Chưa đọc SKILL-MECHANICS.md. Không chép nguyên văn.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `skills/productivity/writing-for-agents/SKILL.md`, `skills/engineering/tdd/SKILL.md`, `AGENTS.md`, `SCOPE.md`.

Nguồn ghim: [skills/productivity/writing-for-agents/SKILL.md](<https://github.com/mattpocock/skills/blob/349eb107553f051004ac8fb48323ba4e0e804193/skills/productivity/writing-for-agents/SKILL.md>), [skills/engineering/tdd/SKILL.md](<https://github.com/mattpocock/skills/blob/349eb107553f051004ac8fb48323ba4e0e804193/skills/engineering/tdd/SKILL.md>), [AGENTS.md](<https://github.com/mattpocock/skills/blob/349eb107553f051004ac8fb48323ba4e0e804193/AGENTS.md>).

## Superpowers: skill test-driven-development và verification-before-completion (10/10)

**Là khuôn chuẩn cho:** Skill kỷ luật: một luật bất di bất dịch, quy trình có cổng, bảng 'lý do bào chữa và thực tế', danh sách dấu hiệu dừng.

[liên kết](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/SKILL.md) · `obra/superpowers` · license: MIT (LICENSE ở gốc repo, 21 dòng; khớp API) · ★ 340.192 (2026-12-18) · đọc mã tại `522986da`

Hồ sơ đầy đủ trong kho: [superpowers](../20-claude-plugins-ecosystem/README.md#ch-superpowers).

**Vì sao hay:**

- Description rất ngắn nhưng chỉ nêu điều kiện kích hoạt (khi triển khai tính năng hoặc sửa lỗi, trước khi viết code), không tóm tắt quy trình.
- TDD (330 dòng): có sơ đồ red-green-refactor, ví dụ Good/Bad song song cho cả test và code, checklist cuối, bảng 'khi bí', và tham chiếu writing-good-tests.md chỉ nạp khi viết hay sửa test.
- Bảng 'Common Rationalizations' và 'Red Flags' chặn các cách lách phổ biến (test sau, giữ code cũ làm tham chiếu, 'chỉ lần này'). Có điều khoản rằng chạy xong test của mình chưa đủ, phải chạy cả bộ test dự án và báo mọi lỗi đã thấy.
- verification-before-completion (120 dòng) đặt cổng 5 bước: xác định lệnh chứng minh, chạy đủ, đọc exit code và số lỗi, so với tuyên bố, rồi mới nói. Bảng 'tuyên bố | cần có | không đủ' (vd linter xanh không chứng minh build đạt).

**Học được:**

- Viết một 'Iron Law' một dòng, rồi bảng lý do bào chữa và phản biện để chặn agent tự thuyết phục mình bỏ qua bước.
- Mỗi bước kiểm có lệnh, điều cần quan sát và hành động nếu sai (test lỗi hay chỉ fail sai lý do).
- Với tuyên bố 'xong/xanh' phải có bằng chứng từ lần chạy mới trong cùng lượt.
- Đẩy ví dụ chuyên sâu sang file riêng, trỏ tới bằng điều kiện.

**Cách áp dụng:** Đọc test-driven-development/SKILL.md và verification-before-completion/SKILL.md; lấy bảng 'tuyên bố, bằng chứng cần có' và 'Red Flags' làm khuôn cho cổng hoàn thành của dự án. Điều chỉnh giọng điệu cho hợp văn hóa dự án.

**Tránh/giới hạn:** Giọng văn rất cưỡng chế (nhắc 'human partner', 'no exceptions', 'delete means delete'); AGENTS.md của repo cấm sửa lại danh sách Red Flags và rationalization nếu không có eval. Nên dùng như mẫu cấu trúc, không dán nguyên văn. Hiệu quả tuyên bố trong tests/ chưa tự đo. Tài sản nhận diện (assets/) và tên 'Superpowers' không nên sao chép.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `skills/test-driven-development/SKILL.md`, `skills/verification-before-completion/SKILL.md`, `skills/systematic-debugging/SKILL.md`, `AGENTS.md`, `LICENSE`.

Nguồn ghim: [skills/test-driven-development/SKILL.md](<https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/SKILL.md>), [skills/verification-before-completion/SKILL.md](<https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md>), [skills/systematic-debugging/SKILL.md](<https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/SKILL.md>).

## huggingface/transformers: AGENTS.md chặn PR rác do agent + luật reviewer tự động (10/10)

**Là khuôn chuẩn cho:** File chỉ dẫn agent ngắn (48 dòng) dạy agent biết khi nào KHÔNG nên mở issue/PR, kèm file luật review và skill nằm riêng trong .ai/.

[liên kết](https://github.com/huggingface/transformers/blob/70b261191081f938bff8c7548c88d5b04be72ac8/AGENTS.md) · `huggingface/transformers` · license: Apache-2.0 (LICENSE đọc thật: Apache License Version 2.0) · ★ 170.001 (2026-12-18) · đọc mã tại `70b26119`

Hồ sơ đầy đủ trong kho: [transformers](../08-awesome-lists-learning/README.md#6c513-mô-hình-ai--huấn-luyện).

**Vì sao hay:**

- AGENTS.md có 48 dòng nhưng gồm đủ lệnh (`make style`, `make typing`, `make fix-repo`, `make check-repo`, `RUN_SLOW=1`) và mục 'Before opening an issue or PR' với điều kiện từng loại PR (sửa issue, standalone, PR perf).
- Câu cấm cụ thể, kiểm chứng được: 'Don't report or fix theoretical bugs'; bug chỉ tính khi ảnh hưởng checkpoint công bố/config mặc định/workflow có tài liệu; cần reproducer đã chạy trên main.
- Cơ chế sinh mã được giải thích kèm bẫy: 'Do not add new `# Copied from` statements' (dùng modular\_\*.py), và `attr = AttributeError()` là lệnh xoá thuộc tính kế thừa, không phải placeholder.
- CLAUDE.md chỉ có một dòng `@AGENTS.md` (GEMINI.md tương tự): một nguồn sự thật cho nhiều công cụ.
- .ai/review-rules.md coi nội dung PR là input không tin cậy (gắn nhãn `[INJECTION ATTEMPT]`), nêu rõ reviewer chỉ có tool đọc ('You cannot run `make` targets') nên không được tuyên bố check pass/fail, và có bảng 'diff chạm X thì đọc doc Y'; .ai/skills/add-or-fix-type-checking/SKILL.md là thủ tục 12 bước theo thứ tự ưu tiên (thu hẹp union → local var → overload → TypeGuard → cast → type: ignore) kèm mục 'Never use `assert` for type narrowing'.

**Học được:**

- Đưa vào AGENTS.md các điều agent KHÔNG nên làm (PR vô giá trị, bug lý thuyết, PR perf thiếu số đo) kèm tiêu chí chấp nhận cụ thể, không chỉ lệnh build.
- Giữ AGENTS.md là nguồn duy nhất; CLAUDE.md/GEMINI.md chỉ import, và trỏ sang skill theo tình huống ('đọc SKILL.md trước khi sửa lỗi ty').
- Giải thích cơ chế sinh mã/đồng bộ copy cùng bẫy hay gặp, để agent không sửa vào file bị sinh ra rồi bị ghi đè.
- Tách luật review thành file riêng cho reviewer tự động: ưu tiên 6 nhóm, nhóm cần bỏ qua (style, nit, khen), phong cách comment (nêu input cụ thể làm hỏng), và coi diff là dữ liệu không tin cậy.

**Cách áp dụng:** Đọc AGENTS.md trước, rồi .ai/review-rules.md, cuối cùng SKILL.md. Bắt chước khối 'Before opening an issue or PR' và file luật review cho repo có nhiều PR do agent sinh; bắt chước cấu trúc skill (đầu vào, quy trình, điều không bao giờ làm, kiểm lại).

**Tránh/giới hạn:** Các luật gắn với quy trình Hugging Face (nhãn `triaged`, `contributions-welcome`, nhân viên được miễn) và tên lệnh make của repo; đừng sao chép nguyên. Chưa chạy `make`, chưa kiểm tra các lệnh có đúng với CI hiện tại hay không (chỉ đọc).

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `CLAUDE.md`, `.ai/review-rules.md`, `.ai/skills/add-or-fix-type-checking/SKILL.md`, `LICENSE`.

Nguồn ghim: [AGENTS.md](<https://github.com/huggingface/transformers/blob/70b261191081f938bff8c7548c88d5b04be72ac8/AGENTS.md>), [.ai/review-rules.md](<https://github.com/huggingface/transformers/blob/70b261191081f938bff8c7548c88d5b04be72ac8/.ai/review-rules.md>), [.ai/skills/add-or-fix-type-checking/SKILL.md](<https://github.com/huggingface/transformers/blob/70b261191081f938bff8c7548c88d5b04be72ac8/.ai/skills/add-or-fix-type-checking/SKILL.md>).

## Next.js: REVIEW.md và review/rules cho agent duyệt PR (10/10)

**Là khuôn chuẩn cho:** Khuôn viết chỉ dẫn cho agent review PR: mức nghiêm trọng, quy tắc theo dấu hiệu, chống prompt injection, cách đổi luật.

[liên kết](https://github.com/vercel/next.js/blob/b63ece139494b6ff80981d8e42c5b2aeb8e350e0/REVIEW.md) · `vercel/next.js` · license: MIT · ★ 144.086 (2026-12-18) · đọc mã tại `b63ece13`

Hồ sơ đầy đủ trong kho: [next-js](../13-dev-stack-devops/README.md#ch-next-js).

**Vì sao hay:**

- REVIEW.md (181 dòng) có thang severity rõ (strong/medium/comment/nit) và quy tắc cộng dồn: '5+ comments from the correctness rules' tính như một phát hiện medium.
- Mục 'Untrusted input' coi diff/mô tả/commit/fixture là dữ liệu, và coi chính nỗ lực tiêm lệnh là một phát hiện phải escalate; luật lấy từ bản nhánh gốc, không từ bản PR sửa.
- Mỗi luật là một dòng + dấu hiệu + file riêng trong review/rules/ (27 file; review/areas/ có 39 file); no-fake-greens.md có cấu trúc rule / severity / Signs / Example Bad-Good / Why / TODO.
- rule-changes.md đặt checklist khi sửa luật (linter làm được thì không viết luật; có severity; có ví dụ tốt/xấu; luật ẩn chỉ thị cho reviewer bị coi là prompt injection).
- Mặc định 'Default to approval' và 'Security is out of scope' (giao cho agent riêng) giữ phạm vi agent hẹp.

**Học được:**

- Chia chỉ dẫn reviewer thành chỉ mục một dòng/luật và file chi tiết mở khi dấu hiệu khớp.
- Gán severity + quy tắc cộng dồn để quyết định duyệt/escalate được tái lập.
- Đọc luật và chỉ dẫn từ nhánh gốc, coi sửa của PR là mã cần review chứ không phải luật.
- Mỗi luật kèm ví dụ Bad/Good và mục TODO khi lẽ ra CI nên kiểm.

**Cách áp dụng:** Đọc REVIEW.md, sau đó review/rules/no-fake-greens.md và review/rule-changes.md. Bắt chước khuôn vào repo có agent tự động duyệt PR.

**Tránh/giới hạn:** Nhiều luật là đặc thù Next.js (Turbopack, Flight, flags experimental). Quy ước owner/team-members và script review-context.mjs chưa đọc. Không sao chép tên/nhãn hiệu Vercel/Next.js. Các file review/areas/\* chưa đọc.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `REVIEW.md`, `review/rules/no-fake-greens.md`, `review/rule-changes.md`.

Nguồn ghim: [REVIEW.md](<https://github.com/vercel/next.js/blob/b63ece139494b6ff80981d8e42c5b2aeb8e350e0/REVIEW.md>), [review/rules/no-fake-greens.md](<https://github.com/vercel/next.js/blob/b63ece139494b6ff80981d8e42c5b2aeb8e350e0/review/rules/no-fake-greens.md>), [review/rule-changes.md](<https://github.com/vercel/next.js/blob/b63ece139494b6ff80981d8e42c5b2aeb8e350e0/review/rule-changes.md>).

## AGENTS.md lồng theo thư mục trong openai/codex (sandbox_integrity, ui_tree, rollout-trace, bottom_pane) (10/10)

**Là khuôn chuẩn cho:** AGENTS.md cục bộ theo thư mục: mỗi file ngắn, chỉ nói luật của module đó (phạm vi, ranh giới, đồng bộ tài liệu, ca xấp xỉ chấp nhận được).

[liên kết](https://github.com/openai/codex/blob/137c8858bf9db9b120d68c4b96ac8f54fa4eb2b2/codex-rs/exec-server/src/sandbox_integrity/AGENTS.md) · `openai/codex` · license: Apache-2.0 (LICENSE ở gốc repo; khớp API) · ★ 139.041 (2026-12-18) · đọc mã tại `137c8858`

Hồ sơ đầy đủ trong kho: [openai-codex-cli](../01-ai-coding-agents/README.md#factory-coding-policy-2026-11-04).

**Vì sao hay:**

- sandbox\_integrity/AGENTS.md (48 dòng) tách rõ: phạm vi và trạng thái (kiểm tra tạm dừng ở điểm vào runner, khi bật chỉ phát telemetry), trách nhiệm (backend, runner, telemetry), 'xấp xỉ có chủ ý' và điều kiện loại trừ. Dặn người review dựa trên phạm vi này, không phải miễn trừ chung.
- ui\_tree/AGENTS.md (28 dòng) viết luật kiểm thử kiểm được: không dùng sleep hay timeout để đồng bộ, fixture sinh lại phải chạy các bất biến độc lập trước khi ghi, mỗi lỗi render phải kiểm bộ kiểm tra chung có bắt được khi bỏ fixture hồi quy. Có lệnh chạy cụ thể và đường dẫn fixture.
- rollout-trace/AGENTS.md (16 dòng) và bottom\_pane/AGENTS.md (12 dòng) mỗi file chỉ một ràng buộc: khi đổi sự kiện thô thì sửa writer, reducer và fixture cùng lúc, bump REDUCED\_TRACE\_SCHEMA\_VERSION khi đổi state.json; sửa máy trạng thái thì giữ doc module đồng bộ với code.
- Repo có ít nhất 5 AGENTS.md lồng (code-mode-host chỉ 3 dòng về test), chứng tỏ khuôn dùng ở quy mô lớn (11367 file).

**Học được:**

- Đặt AGENTS.md con cạnh code, mỗi file chỉ chứa luật riêng của thư mục, không lặp luật gốc.
- Với module có phạm vi giới hạn, ghi 'xấp xỉ có chủ ý' để reviewer không bắt lỗi ngoài phạm vi.
- Ghi ràng buộc đồng bộ (đổi A thì sửa B, bump phiên bản schema) ở chỗ người sửa sẽ thấy.
- Viết luật kiểm thử theo hướng quan sát được: chờ tín hiệu rõ, không sleep.

**Cách áp dụng:** Đọc sandbox\_integrity/AGENTS.md và ui\_tree/AGENTS.md để lấy khuôn luật cục bộ; với dự án lớn, thêm AGENTS.md con ở các module có bất biến riêng. Giữ mỗi file dưới khoảng 50 dòng.

**Tránh/giới hạn:** Không có AGENTS.md ở gốc repo tại SHA này (chỉ có docs/agents\_md.md trỏ sang tài liệu ngoài; chưa kiểm URL đó). Các file lồng gắn chặt với codebase Rust của Codex nên khó dùng nguyên; ui\_tree/AGENTS.md rất dày và khó đọc. Có NOTICE ghi mã dẫn xuất từ Ratatui (MIT); LICENSE chính Apache-2.0. Tên và nhãn hiệu OpenAI không dùng lại. Không chạy lệnh nào trong repo.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `codex-rs/exec-server/src/sandbox_integrity/AGENTS.md`, `codex-rs/tui/src/ui_tree/AGENTS.md`, `codex-rs/rollout-trace/AGENTS.md`, `codex-rs/tui/src/bottom_pane/AGENTS.md`, `codex-rs/code-mode-host/AGENTS.md`, `docs/agents_md.md`, `LICENSE`, `NOTICE`.

Nguồn ghim: [codex-rs/exec-server/src/sandbox\_integrity/AGENTS.md](<https://github.com/openai/codex/blob/137c8858bf9db9b120d68c4b96ac8f54fa4eb2b2/codex-rs/exec-server/src/sandbox_integrity/AGENTS.md>), [codex-rs/tui/src/ui\_tree/AGENTS.md](<https://github.com/openai/codex/blob/137c8858bf9db9b120d68c4b96ac8f54fa4eb2b2/codex-rs/tui/src/ui_tree/AGENTS.md>), [codex-rs/rollout-trace/AGENTS.md](<https://github.com/openai/codex/blob/137c8858bf9db9b120d68c4b96ac8f54fa4eb2b2/codex-rs/rollout-trace/AGENTS.md>), [codex-rs/tui/src/bottom\_pane/AGENTS.md](<https://github.com/openai/codex/blob/137c8858bf9db9b120d68c4b96ac8f54fa4eb2b2/codex-rs/tui/src/bottom_pane/AGENTS.md>).

## agent-skills: SKILL.md có Rationalizations/Red Flags + tài liệu skill-anatomy (10/10)

**Là khuôn chuẩn cho:** Khuôn một skill quy trình: Overview, When to Use, Process, Common Rationalizations, Red Flags, Verification; cùng quy tắc giải thích phân tầng skill/persona/command.

[liên kết](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/test-driven-development/SKILL.md) · `addyosmani/agent-skills` · license: MIT · ★ 125.580 (2026-12-18) · đọc mã tại `57d90c8b`

Hồ sơ đầy đủ trong kho: [agent-skills-addyosmani](../20-claude-plugins-ecosystem/README.md#3zc-kiểm-bài-5-repo-skill-đáng-lưu-matt-pocock-addy-osmani-cloudflare-obsidian-google-egm-bài-người-dùng-gửi-đọc-mã-16112026).

**Vì sao hay:**

- skills/test-driven-development/SKILL.md (400 dòng) có đủ khuôn: các mục `## Common Rationalizations` (bảng lời biện hộ → thực tế), `## Red Flags`, `## Verification` (checklist).
- Bắt agent 'Discover the Stack First' trước khi test: cấm giả định mặc định `npm test`, ưu tiên wrapper có trong repo.
- docs/skill-anatomy.md (203 dòng) đặt luật có thể kiểm: description tối đa 1024 ký tự, name khớp thư mục, 'The validator rejects any other top-level key'.
- AGENTS.md (93 dòng) tách 3 lớp: skills (how), personas (who), slash commands (when), với luật 'Personas do not invoke other personas' và một mẫu fan-out duy nhất.

**Học được:**

- Mỗi skill gồm bảng Rationalizations và Red Flags để chặn các lý lẽ bỏ qua bước.
- Mô tả skill = cái gì + khi nào dùng; tuân thủ giới hạn frontmatter theo spec.
- Phân lớp skill/persona/command và cấm persona gọi persona.
- Kết thúc skill bằng checklist Verification có bằng chứng.

**Cách áp dụng:** Đọc skill-anatomy.md rồi test-driven-development/SKILL.md; dùng khuôn section cho skill của dự án khác. Dùng phần phân lớp của AGENTS.md khi thiết kế bộ agent nhiều vai.

**Tránh/giới hạn:** Skill nặng văn bản; description của chính TDD SKILL dài, ngược với lời khuyên ngắn trong skill-anatomy. Chỉ đọc 1/26 skill. Số eval/hook (thư mục evals/, hooks/) chưa kiểm; validator chưa chạy. AGENTS.md tự ghi chỉ áp dụng cho chính repo, không sao chép nguyên. Không sao chép tên tác giả. Trùng chủ đề với mẫu anthropics/skills, mattpocock/skills đã có; mẫu này khác ở khuôn Rationalizations/Red Flags.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `docs/skill-anatomy.md`, `skills/test-driven-development/SKILL.md`.

Nguồn ghim: [AGENTS.md](<https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/AGENTS.md>), [docs/skill-anatomy.md](<https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/docs/skill-anatomy.md>), [skills/test-driven-development/SKILL.md](<https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/test-driven-development/SKILL.md>).

## Pydantic AI: AGENTS.md gốc + AGENTS.md lồng theo thư mục (10/10)

**Là khuôn chuẩn cho:** Bộ chỉ dẫn agent phân tầng: file gốc nêu nguyên tắc và quy trình, mỗi thư mục con có AGENTS.md riêng chứa luật cục bộ.

[liên kết](https://github.com/pydantic/pydantic-ai/blob/a5f762af146fd87e2b72269d11d7a5ed0a0d63f7/AGENTS.md) · `pydantic/pydantic-ai` · license: MIT · ★ 21.771 (2026-12-18) · đọc mã tại `a5f762af`

Hồ sơ đầy đủ trong kho: [pydanticai](../02-agent-frameworks/README.md#core-framework-semantics).

**Vì sao hay:**

- AGENTS.md gốc (180 dòng) có mục 'Coding Guidelines' liệt kê tường minh các AGENTS.md con bắt buộc đọc; glob thấy 27 file AGENTS.md trong repo (docs/, models/, tests/, toolsets/...).
- Luật phạm vi vá lỗi cụ thể và kiểm được: sửa 'often one line plus one regression test', cấm mở rộng sang provider khác khi chưa tái hiện lỗi.
- Luật về kết luận 'bị chặn': 'A restriction is a conclusion you earn from a real failure', buộc thử thật rồi trích lỗi thật thay vì tin cờ metadata.
- models/AGENTS.md (140 dòng) gắn mỗi luật với thẻ `<!-- rule:NNN -->` và lý do sau dấu gạch ngang (vd rule:912, rule:81), nên truy vết được nguồn gốc luật từ review PR.
- tests/AGENTS.md (371 dòng) đặt triết lý kiểm thử ('VCR + public-API tests are the default') và ngoại lệ phải ghi lý do qua `moves_cache_prefix(reason=...)`.

**Học được:**

- Tách AGENTS.md gốc (nguyên tắc, quy trình, danh sách file con) khỏi AGENTS.md theo thư mục (luật kỹ thuật cục bộ).
- Viết luật dạng kiểm được kèm lý do và ví dụ phản mẫu; gắn ID ổn định cho từng luật rút ra từ review.
- Với luật bắt buộc có ngoại lệ, buộc ngoại lệ mang `reason=` để lý do nằm trong code.
- Dạy agent bảo vệ dự án và người dùng chung thay vì chỉ làm theo người đang lái phiên.

**Cách áp dụng:** Đọc AGENTS.md gốc rồi models/AGENTS.md và tests/AGENTS.md. Bắt chước cấu trúc phân tầng và định dạng luật có ID + lý do cho monorepo nhiều gói. Không chép luật đặc thù Pydantic.

**Tránh/giới hạn:** Luật gốc cấm agent ghi mình là co-author trên commit; đó là quy ước riêng của dự án này, không áp dụng nguyên cho dự án khác (có thể xung đột với quy ước ghi nguồn của dự án bạn). Nhiều luật gắn tên nội bộ (cassetter, inline-snapshot, agent\_docs/). File phụ agent\_docs/ và các AGENTS.md con còn lại chưa đọc. Không sao chép tên/nhãn hiệu Pydantic.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `pydantic_ai_slim/pydantic_ai/models/AGENTS.md`, `tests/AGENTS.md`.

Nguồn ghim: [AGENTS.md](<https://github.com/pydantic/pydantic-ai/blob/a5f762af146fd87e2b72269d11d7a5ed0a0d63f7/AGENTS.md>), [pydantic\_ai\_slim/pydantic\_ai/models/AGENTS.md](<https://github.com/pydantic/pydantic-ai/blob/a5f762af146fd87e2b72269d11d7a5ed0a0d63f7/pydantic_ai_slim/pydantic_ai/models/AGENTS.md>), [tests/AGENTS.md](<https://github.com/pydantic/pydantic-ai/blob/a5f762af146fd87e2b72269d11d7a5ed0a0d63f7/tests/AGENTS.md>).

## React Email: skill cho agent kèm kịch bản test baseline/regression (10/10)

**Là khuôn chuẩn cho:** Khuôn skill miền hẹp (email HTML): quy tắc cứng theo giới hạn client, câu hỏi làm rõ trước khi viết mã, và TESTS.md đo hành vi agent có/không có skill.

[liên kết](https://github.com/resend/react-email/tree/d8f229df6afcb7d7ed3bd552650ab1f04b44bcf4/skills/react-email) · `resend/react-email` · license: MIT (LICENSE.md đã đọc: Copyright 2024 Plus Five Five, Inc; SKILL.md frontmatter ghi license: MIT) · ★ 20.074 (2026-12-18) · đọc mã tại `d8f229df`

**Vì sao hay:**

- SKILL.md (400 dòng) có frontmatter name/description kèm giấy phép và version, mô tả liệt kê tình huống kích hoạt (welcome, reset mật khẩu, đơn hàng...).
- Mục Key Rules ghi luật cứng có lý do: Tailwind kèm pixelBasedPreset (client không hỗ trợ rem), không flexbox/grid, tránh media query, bảng 'Required Classes' (Button cần box-border, border cần border-solid).
- Mục Before Writing Code bắt agent hỏi trước 4 thứ: màu thương hiệu, logo (PNG/JPG), phong cách, URL production, rồi không hardcode localhost.
- TESTS.md (936 dòng, 29 mục `### Test`) chạy kịch bản không có skill để lấy baseline rồi có skill để kiểm, ghi kết quả baseline/verified/regression kèm ngày và tiêu chí đạt.
- Tách tham chiếu sâu ra references/ (COMPONENTS, STYLING, I18N, PATTERNS, SENDING, EDITOR); AGENTS.md ngắn (36 dòng) yêu cầu changeset một dòng dưới 250 ký tự.

**Học được:**

- Viết giới hạn của môi trường đích thành quy tắc cứng kèm lý do.
- Skill nên có bước hỏi làm rõ trước khi sinh mã.
- Giữ file test hành vi cho skill: baseline không skill, kết quả có skill, tiêu chí đạt.
- SKILL.md ngắn, chi tiết chuyển sang references/.

**Cách áp dụng:** Đọc SKILL.md (Key Rules, Required Classes, Before Writing Code), rồi TESTS.md vài mục đầu, rồi AGENTS.md. Bắt chước cấu trúc khi viết skill cho miền có ràng buộc môi trường chặt (email, PDF, in ấn).

**Tránh/giới hạn:** Skill gắn thương hiệu Resend (metadata, link tài liệu, gửi qua Resend): không sao chép phần thương hiệu và tên sản phẩm. Số tuyên bố 'pass' trong TESTS.md chưa tự đo: tuyên bố → chưa tự đo.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `skills/react-email/SKILL.md`, `skills/react-email/TESTS.md`, `skills/react-email/references/STYLING.md`, `skills/react-email/README.md`, `AGENTS.md`.

Nguồn ghim: [skills/react-email/SKILL.md](<https://github.com/resend/react-email/blob/d8f229df6afcb7d7ed3bd552650ab1f04b44bcf4/skills/react-email/SKILL.md>), [skills/react-email/TESTS.md](<https://github.com/resend/react-email/blob/d8f229df6afcb7d7ed3bd552650ab1f04b44bcf4/skills/react-email/TESTS.md>), [skills/react-email/references/STYLING.md](<https://github.com/resend/react-email/blob/d8f229df6afcb7d7ed3bd552650ab1f04b44bcf4/skills/react-email/references/STYLING.md>), [skills/react-email/README.md](<https://github.com/resend/react-email/blob/d8f229df6afcb7d7ed3bd552650ab1f04b44bcf4/skills/react-email/README.md>), [AGENTS.md](<https://github.com/resend/react-email/blob/d8f229df6afcb7d7ed3bd552650ab1f04b44bcf4/AGENTS.md>).

## AGENTS.md của Superpowers (cổng đóng góp dành cho agent) (9/10)

**Là khuôn chuẩn cho:** AGENTS.md viết cho agent đóng góp: nói thẳng agent phải làm gì trước khi mở PR, và danh sách tường minh những gì không nhận.

[liên kết](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/AGENTS.md) · `obra/superpowers` · license: MIT (LICENSE ở gốc repo; khớp API) · ★ 340.192 (2026-12-18) · đọc mã tại `522986da`

Hồ sơ đầy đủ trong kho: [superpowers](../20-claude-plugins-ecosystem/README.md#ch-superpowers).

**Vì sao hay:**

- Mở đầu bằng mục 'If You Are an AI Agent' với 6 việc BẮT BUỘC trước khi mở PR (đọc mẫu PR, tìm PR trùng cả đang mở và đã đóng, xác nhận vấn đề có thật, xác nhận thuộc core, khai báo model/harness/plugin, cho người xem toàn bộ diff). Có điều kiện dừng: một việc thất bại thì không mở PR.
- Mục 'What We Will Not Accept' liệt kê 10 loại cụ thể (phụ thuộc bên thứ ba, sửa theo kiểu 'tuân thủ', cấu hình riêng, sửa issue của người khác, PR hàng loạt, sửa suy đoán, kỹ năng chuyên ngành, fork, nội dung bịa, gộp nhiều thay đổi).
- Có bài kiểm chấp nhận cụ thể cho harness mới (gửi đúng một câu và xem skill brainstorming có tự kích hoạt không), liệt kê những gì không tính là tích hợp thật.
- Chỉ ra nhánh đích (dev, không phải main), chỗ chạy eval (evals/, tests/) và tài liệu phát hành (docs/releasing.md).

**Học được:**

- Với repo nhận PR từ agent, viết tiền điều kiện thành danh sách có thể kiểm, kèm lệnh 'dừng và báo người'.
- Danh sách 'không nhận' nên cụ thể để agent tự loại việc trước khi làm.
- Đặt bài kiểm chấp nhận có thể lặp lại (một prompt, một hành vi mong đợi).
- Khai báo môi trường tạo ra đóng góp (model, harness, plugin) để người duyệt cân nhắc.

**Cách áp dụng:** Đọc AGENTS.md nguyên file (122 dòng) rồi bắt chước phần 'agent phải làm gì trước khi mở PR' và 'không nhận gì' cho repo của bạn. Giữ ít, đúng thực tế của dự án.

**Tránh/giới hạn:** Giọng điệu dọa nạt và số '94% bị từ chối' là tự công bố, chưa xác minh; đừng chép. Quy định 'human partner' và quyền 'bị đóng ngay' đặc thù cho dự án này. Một số điều (khai báo plugin cài sẵn) có thể không phù hợp dự án khác.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `skills/test-driven-development/SKILL.md`, `skills/verification-before-completion/SKILL.md`, `LICENSE`.

Nguồn ghim: [AGENTS.md](<https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/AGENTS.md>), [LICENSE](<https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/LICENSE>).

## Skill `frontend-design` của Anthropic (chỉ dẫn thiết kế giao diện có chủ đích) (9/10)

**Là khuôn chuẩn cho:** Chỉ dẫn thiết kế (không phải quy trình kỹ thuật) giúp agent tránh giao diện máy móc: một file 71 dòng, có quy trình hai lượt và danh sách dấu hiệu mặc định cần né.

[liên kết](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/SKILL.md) · `anthropics/skills` · license: Apache-2.0 (skills/frontend-design/LICENSE.txt; repo gốc không có LICENSE) · ★ 209.279 (2026-12-18) · đọc mã tại `c82f95bc`

Hồ sơ đầy đủ trong kho: [anthropics-skills](../22-motion-design-animation/README.md#ch-anthropics-skills).

**Vì sao hay:**

- Quy trình có cổng: lập kế hoạch token (4-6 màu hex, vai trò font, ý tưởng bố cục kèm wireframe ASCII), rồi tự đối chiếu với brief và sửa phần giống mặc định, sau đó mới viết code.
- Liệt kê 5 cụm mẫu mặc định mà AI hay sinh ra (nền kem + serif, nền đen + một màu nhấn, kiểu báo, bộ thẻ SaaS đồng dạng, chrome nhãn viết hoa) để agent tự kiểm. Có luật ưu tiên: brief của người dùng luôn thắng.
- Có sàn chất lượng ngắn gọn: responsive, focus bàn phím, giảm chuyển động, màu hài hòa; kèm mục viết nội dung giao diện (nút nói đúng việc xảy ra, lỗi nêu cách sửa).
- Description tuy ngắn nhưng nêu đúng phạm vi: UI mới hoặc cải tạo UI, hướng thẩm mỹ, kiểu chữ.

**Học được:**

- Với việc mang tính sáng tạo, đưa ra danh sách 'mặc định cần né' thay vì danh sách bắt buộc, kèm quy tắc cho phép dùng lại nếu brief yêu cầu.
- Buộc bước kế hoạch ngắn và tự phản biện trước khi viết code.
- Chỉ tiêu 'sự táo bạo' ở một điểm và giữ phần còn lại tiết chế.
- Coi nội dung chữ trong giao diện là một phần thiết kế.

**Cách áp dụng:** Đọc SKILL.md nguyên file (71 dòng) rồi lấy khung 'kế hoạch token, tự đối chiếu, code, tự phê bình' làm bước đầu cho tác vụ UI. Thay danh sách dấu hiệu mặc định bằng danh sách riêng của thương hiệu hay dự án.

**Tránh/giới hạn:** Không có references/ hay script kiểm tự động: các tiêu chí chất lượng chỉ là lời hướng dẫn, không có kiểm đo được. Có nhắc màu cụ thể của thương hiệu Anthropic làm ví dụ về 'dấu hiệu mặc định': không dùng như palette. Trường license chỉ trỏ LICENSE.txt (Apache-2.0).

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `skills/frontend-design/SKILL.md`, `skills/frontend-design/LICENSE.txt`, `skills/pdf/SKILL.md`.

Nguồn ghim: [skills/frontend-design/SKILL.md](<https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/SKILL.md>), [skills/frontend-design/LICENSE.txt](<https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/LICENSE.txt>).

## Skill `pdf` của Anthropic (SKILL.md + REFERENCE.md + FORMS.md) (9/10)

**Là khuôn chuẩn cho:** Skill theo miền việc cụ thể: description liệt kê đủ tình huống kích hoạt, thân ngắn cho việc thường gặp, việc phức tạp tách sang file tham chiếu.

[liên kết](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pdf/SKILL.md) · `anthropics/skills` · license: Apache-2.0 (skills/pdf/LICENSE.txt; repo gốc không có LICENSE, API trả null) · ★ 209.279 (2026-12-18) · đọc mã tại `c82f95bc`

Hồ sơ đầy đủ trong kho: [anthropics-skills](../22-motion-design-animation/README.md#ch-anthropics-skills).

**Vì sao hay:**

- Frontmatter chỉ có name, description, license. Description liệt kê các thao tác cụ thể (gộp, tách, xoay, watermark, điền form, mã hóa, OCR) và kết bằng điều kiện 'nhắc tới file .pdf hoặc muốn tạo PDF'. Đủ để kích hoạt đúng mà không cần thân file.
- SKILL.md dài 314 dòng, dưới ngưỡng 500 dòng mà skill-creator khuyên. Phần sâu nằm ở REFERENCE.md và FORMS.md, được trỏ tới ở đầu và cuối file kèm điều kiện (chỉ đọc FORMS.md khi điền form). Thư mục có scripts/ với các script như fill\_fillable\_fields.py và extract\_form\_structure.py, chạy được mà không cần nạp vào ngữ cảnh.
- Có bảng Quick Reference (tác vụ | công cụ | lệnh), và một cảnh báo IMPORTANT cụ thể kèm cách thay thế: không dùng ký tự chỉ số trên/dưới Unicode trong ReportLab vì ra ô đen, dùng thẻ sub/super.
- Kết thúc bằng mục Next Steps ghi rõ 'cần X thì đọc file nào'.

**Học được:**

- Viết description kiểu 'dùng skill này bất cứ khi nào người dùng muốn ...' và liệt kê các động từ nghiệp vụ cùng đuôi file làm tín hiệu kích hoạt.
- Giữ thân SKILL.md cho đường đi thường gặp. Tách tình huống hiếm (form, API nâng cao) sang file riêng và nêu điều kiện đọc.
- Đặt script xác định (trích trường form, kiểm bounding box) vào scripts/ để thực thi thay vì viết lại mã trong prompt.
- Ghi các bẫy thực tế (glyph thiếu font) cùng cách thay thế.

**Cách áp dụng:** Đọc SKILL.md, rồi nhìn thư mục pdf/ (REFERENCE.md, FORMS.md, scripts/) để bắt chước bố cục. Khi viết skill cho một loại file hay công cụ, copy khuôn: description nhiều tình huống, thân ngắn, tham chiếu nạp theo điều kiện, scripts cho phần xác định.

**Tránh/giới hạn:** Repo gốc không có LICENSE (API: license null), chỉ có LICENSE.txt trong từng thư mục skill. Tôi đã đọc LICENSE.txt của pdf, docx, pptx, xlsx, mcp-builder, skill-creator, frontend-design: tất cả là Apache-2.0 ở SHA này (grep -L 'Apache License' không trả về file nào). Chỉ khuyên học skill có LICENSE.txt Apache-2.0 và hãy kiểm lại từng skill khi dùng. Không chép code ví dụ dài. Chưa đọc FORMS.md, REFERENCE.md hay scripts/ (không chạy). SKILL.md giả định cài pypdf, pdfplumber, reportlab, poppler, qpdf, tesseract: cần sandbox khi chạy lại.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `skills/pdf/SKILL.md`, `skills/pdf/LICENSE.txt`, `skills/skill-creator/SKILL.md`.

Nguồn ghim: [skills/pdf/SKILL.md](<https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pdf/SKILL.md>), [skills/pdf/LICENSE.txt](<https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pdf/LICENSE.txt>).

## Skill `skill-creator` của Anthropic (hướng dẫn viết và đo skill) (9/10)

**Là khuôn chuẩn cho:** Meta-skill mô tả quy trình tạo skill: lấy ý định, viết, thử bằng prompt mẫu, đo, lặp, rồi tối ưu description.

[liên kết](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/SKILL.md) · `anthropics/skills` · license: Apache-2.0 (skills/skill-creator/LICENSE.txt; repo gốc không có LICENSE) · ★ 209.279 (2026-12-18) · đọc mã tại `c82f95bc`

Hồ sơ đầy đủ trong kho: [anthropics-skills](../22-motion-design-animation/README.md#ch-anthropics-skills).

**Vì sao hay:**

- Giải thích rõ cơ chế nạp 3 tầng: metadata luôn có trong ngữ cảnh (khoảng 100 từ), thân SKILL.md khi kích hoạt (dưới 500 dòng), tài nguyên đi kèm nạp khi cần. Cho sơ đồ thư mục skill (SKILL.md, scripts/, references/, assets/).
- Đặt toàn bộ thông tin 'khi nào dùng' vào description và khuyên viết hơi 'pushy' để chống undertrigger, kèm ví dụ trước/sau.
- Quy trình có vòng đo: soạn prompt thử, chạy có và không có skill, xem kết quả bằng eval-viewer/generate\_review.py, rồi viết lại. Thư mục có agents/, assets/, eval-viewer/, references/schemas.md và scripts/, tức quy trình được hậu thuẫn bằng công cụ.
- Có mục 'Principle of Lack of Surprise' chặn skill độc hại hoặc gây hiểu nhầm.

**Học được:**

- Tách ý định (ai/khi nào/đầu ra) trước khi viết. Skill có đầu ra kiểm chứng được thì kèm test prompt.
- Với skill nhiều biến thể, tổ chức theo biến thể: SKILL.md chỉ chứa luồng và cách chọn, mỗi biến thể một file trong references/ (aws.md, gcp.md...).
- File tham chiếu trên 300 dòng thì thêm mục lục.
- Tối ưu description bằng đo, không bằng cảm tính.

**Cách áp dụng:** Đọc phần 'Skill Writing Guide' và 'Progressive Disclosure' trước (khoảng dòng 62 đến 120). Dùng nó làm checklist khi tự viết SKILL.md; chỉ chạy phần eval khi có sandbox.

**Tránh/giới hạn:** Chỉ đọc 120 trên 485 dòng của SKILL.md; phần eval, benchmark và tối ưu description chưa đọc, và script (generate\_review.py...) không được chạy. Giọng văn hơi thân mật và gắn với hệ sinh thái Claude Code. Các 'tuyên bố' về hiệu quả chưa tự đo. Không chép nguyên văn.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `skills/skill-creator/SKILL.md`, `skills/skill-creator/LICENSE.txt`, `template/SKILL.md`.

Nguồn ghim: [skills/skill-creator/SKILL.md](<https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/SKILL.md>), [skills/skill-creator/LICENSE.txt](<https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/LICENSE.txt>).

## LangChain: AGENTS.md cho monorepo Python nhiều gói (9/10)

**Là khuôn chuẩn cho:** Chỉ dẫn agent cho monorepo không có workspace gốc: lệnh theo gói, quy ước tiêu đề/nhánh/mô tả PR, giữ ổn định API công khai.

[liên kết](https://github.com/langchain-ai/langchain/blob/849d7189db394b0287395d54f295448929a2f0b3/AGENTS.md) · `langchain-ai/langchain` · license: MIT · ★ 150.942 (2026-12-18) · đọc mã tại `849d7189`

Hồ sơ đầy đủ trong kho: [langchain](../02-agent-frameworks/README.md#ch-langchain).

**Vì sao hay:**

- Nói rõ 'There is no workspace-level pyproject.toml or Makefile at the repo root', buộc agent cd vào đúng gói trước khi chạy lệnh (mục Key config files).
- Mục 'Maintain stable public interfaces' có câu hỏi kiểm 'Would this change break someone's code if they used it last week?' và quy tắc tham số mới là keyword-only.
- Mục 'PR descriptions' cụ thể: dòng Closes ở đầu, bỏ header Summary, cấm trích số dòng, có mục Release note cho thay đổi hành vi.
- Có mục Environment: dùng uv cho mọi thao tác, không gọi pip/poetry/conda, thêm phụ thuộc phải biện minh.

**Học được:**

- Viết rõ cấu trúc 'không có gốc workspace' và thư mục chạy lệnh để agent không chạy sai chỗ.
- Đặt quy tắc tiêu đề commit + tên nhánh theo `<user>/<scope>/<mô tả>` kèm ví dụ.
- Mã hóa bài kiểm tương thích ngược thành câu hỏi và quy tắc chữ ký hàm cụ thể.
- Quy định cách viết mô tả PR hướng tới người đọc ngoài nhóm, không dùng số dòng dễ lỗi thời.

**Cách áp dụng:** Đọc AGENTS.md (đã đọc 260/376 dòng đầu). Bắt chước phần cấu trúc monorepo, PR/nhánh và nguyên tắc API ổn định cho monorepo Python/uv khác.

**Tránh/giới hạn:** Chỉ đọc nửa đầu + một phần giữa (~260 dòng trên 376), một file duy nhất nên quality ≤2; phần CI/CD, release, LangSmith chưa đọc. Có quy tắc riêng (tên scope, partner) không dùng chung. Mục yêu cầu ghi chú AI-involvement trong PR: tuỳ quy ước dự án.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`.

Nguồn ghim: [AGENTS.md](<https://github.com/langchain-ai/langchain/blob/849d7189db394b0287395d54f295448929a2f0b3/AGENTS.md>).

## modelcontextprotocol/servers: AGENTS.md phân tách luật (luôn nạp) và thủ tục (skill nạp theo nhu cầu) (9/10)

**Là khuôn chuẩn cho:** AGENTS.md dài (851 dòng) có kỷ luật: chỉ chứa luật cần có mặt mọi phiên, còn quy trình nhiều bước chuyển sang skill.

[liên kết](https://github.com/modelcontextprotocol/servers/blob/27190e142ff46b7795382ebdb54bff916d751726/AGENTS.md) · `modelcontextprotocol/servers` · license: Chuyển tiếp MIT → Apache-2.0 (LICENSE gốc: Apache-2.0 cho code mới, MIT cho đóng góp chưa xin chuyển, tài liệu ngoài đặc tả CC-BY-4.0); probe NOASSERTION · ★ 92.993 (2026-12-18) · đọc mã tại `27190e14`

Hồ sơ đầy đủ trong kho: [mcp-servers-reference](../04-protocols-standards/README.md#ch-mcp-servers-reference).

**Vì sao hay:**

- Đoạn mở đầu nói rõ nguyên tắc: file này giữ 'rules', thủ tục có lệnh và ID nằm trong `.claude/skills/`; 'a rule that must never silently drop out of context goes here'. Có bảng Skills index 11 skill (board-ops, pre-push-gate, release...) và luật cập nhật bảng cùng PR thêm skill.
- Có mục 'Maintaining the skills' với 4 luật kiểm được: `verify:skills` phải pass, mọi skill khai báo `disable-model-invocation` rõ ràng, skill model-invoked phải có evals.json (≥5 ca dương, ≥1 ca âm), listing nằm trong ngân sách.
- Cổng trước khi push là một lệnh duy nhất (`npm run local:gate`), kèm luật 'Judge the gate by its exit code'; tách `local:gate:draft` cho PR nháp; luật 'No test may retry' (do `verify:no-test-retries` cưỡng chế).
- Ngưỡng coverage cụ thể: mỗi file TS ≥ 90 trên cả 4 chiều, Python ≥ 90 dòng và nhánh, kèm cách ghi chú nhánh không thể chạm tới có lý do.
- Luật chờ việc dài: 'arm a notifier and stop. Never spend turns polling'; luật nhịp GitHub (1 s giữa các request, dưới 80/phút); luật nested: AGENTS.md con của src/everything chỉ chứa riêng server đó, và file gốc nói 'a rule that applies repo-wide goes in this file, never only in a nested one' vì file con chỉ nạp khi đọc file trong thư mục đó.

**Học được:**

- Chia nội dung theo tần suất cần: luật bất biến vào AGENTS.md; quy trình nhiều bước, ID, lệnh vào skill; luật nào không được rơi khỏi ngữ cảnh thì giữ ở file gốc.
- Mỗi luật nên có cơ chế cưỡng chế được nêu tên (tên script verify:\*, tên job CI) thay vì chỉ câu khuyên.
- Giữ một bảng chỉ mục skill đồng bộ với thư mục và đặt luật 'thêm skill thì thêm hàng'.
- Với tác vụ đợi lâu, ghi luật cụ thể cho agent (notifier thay vì polling, nhịp gọi API).

**Cách áp dụng:** Đọc AGENTS.md (bảng Skills index, 'Before pushing', 'Maintaining the skills', 'Waiting on long-running work'), rồi `src/everything/AGENTS.md` làm mẫu file lồng, rồi một SKILL.md như pre-push-gate. Áp dụng cho monorepo có nhiều gói và nhiều quy trình lặp lại.

**Tránh/giới hạn:** Dài 851 dòng nên nạp mỗi phiên tốn ngữ cảnh; nhiều luật gắn với quy trình board/DCO/`v2/main` của dự án này. License: LICENSE gốc ghi dự án đang chuyển từ MIT sang Apache-2.0 (code mới Apache-2.0, đóng góp chưa đồng ý chuyển vẫn MIT, tài liệu không phải đặc tả CC-BY-4.0) nên điều kiện không đồng nhất; probe API ghi NOASSERTION; rights chỉ 1. Chưa chạy `npm run local:gate` hay verify:skills.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `AGENTS.md`, `src/everything/AGENTS.md`, `LICENSE`, `.claude/skills/pre-push-gate/SKILL.md`.

Nguồn ghim: [AGENTS.md](<https://github.com/modelcontextprotocol/servers/blob/27190e142ff46b7795382ebdb54bff916d751726/AGENTS.md>), [src/everything/AGENTS.md](<https://github.com/modelcontextprotocol/servers/blob/27190e142ff46b7795382ebdb54bff916d751726/src/everything/AGENTS.md>), [.claude/skills/pre-push-gate/SKILL.md](<https://github.com/modelcontextprotocol/servers/blob/27190e142ff46b7795382ebdb54bff916d751726/.claude/skills/pre-push-gate/SKILL.md>), [LICENSE](<https://github.com/modelcontextprotocol/servers/blob/27190e142ff46b7795382ebdb54bff916d751726/LICENSE>).

## Prompt-Engineering-Guide: các thành phần prompt, mẹo thiết kế, chuỗi prompt (9/10)

**Là khuôn chuẩn cho:** Tài liệu giảng dạy prompt theo kiểu 'khái niệm, Prompt, Output' có ví dụ so sánh tốt/xấu.

[liên kết](https://github.com/dair-ai/Prompt-Engineering-Guide/blob/57673726396dd94acb23bdb1e67f27c78ee85a8e/pages/introduction/tips.en.mdx) · `dair-ai/Prompt-Engineering-Guide` · license: MIT (LICENSE.md đọc thật: MIT License, Copyright 2022 DAIR.AI) · ★ 80.902 (2026-12-18) · đọc mã tại `57673726`

Hồ sơ đầy đủ trong kho: [prompt-engineering-guide](../17-prompt-engineering/README.md#ch-prompt-engineering-guide).

**Vì sao hay:**

- elements.en.mdx định nghĩa 4 thành phần prompt (Instruction, Context, Input Data, Output Indicator) và gắn vào một ví dụ phân loại cảm xúc cụ thể.
- tips.en.mdx có mục 'To do or not to do?' với ví dụ chatbot phim: viết 'DO NOT ASK...' thất bại, viết lại thành hành vi mong muốn + câu trả lời dự phòng thì đạt; có mục 'Avoid Impreciseness' đối chiếu 'vài câu' với '2-3 câu cho học sinh trung học'.
- prompt\_chaining.en.mdx minh hoạ tách tác vụ QA tài liệu thành 2 prompt: trích dẫn trong thẻ `<quotes>` (với câu mặc định 'No relevant quotes found!') rồi trả lời từ trích dẫn; dùng dấu phân tách `####`.
- fewshot.en.mdx có cả mục 'Limitations of Few-shot Prompting' với phản ví dụ (cộng số lẻ) chứ không chỉ khen kỹ thuật.

**Học được:**

- Cấu trúc prompt: chỉ dẫn, ngữ cảnh, dữ liệu vào, chỉ báo định dạng đầu ra.
- Nói điều cần làm kèm hành vi dự phòng thay vì chỉ liệt kê điều cấm.
- Chia tác vụ dài thành chuỗi prompt, mỗi bước có thẻ/dấu phân cách và đầu ra có cấu trúc.
- Mỗi kỹ thuật có phần giới hạn kèm ví dụ thất bại.

**Cách áp dụng:** Đọc elements.en.mdx, tips.en.mdx, rồi prompt\_chaining.en.mdx và fewshot.en.mdx. Dùng làm khuôn cho tài liệu hướng dẫn prompt nội bộ hoặc phần hướng dẫn trong skill.

**Tránh/giới hạn:** Nội dung viết cho mô hình đời cũ (ví dụ gpt-4-1106-preview), kết luận về few-shot ngẫu nhiên nhãn có thể đã lỗi thời; nhiều trang dựa trên bài báo bên thứ ba và ảnh/iframe video, không sao chép ảnh, video, nội dung khoá học. Mỗi trang gắn CourseCard/CoursePromo với mã khuyến mãi `PROMPTING20` (quảng bá, bỏ khi học). Chưa kiểm các trang kỹ thuật nâng cao (cot, react, rag...).

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `pages/introduction/elements.en.mdx`, `pages/introduction/tips.en.mdx`, `pages/techniques/prompt_chaining.en.mdx`, `pages/techniques/fewshot.en.mdx`, `LICENSE.md`.

Nguồn ghim: [pages/introduction/elements.en.mdx](<https://github.com/dair-ai/Prompt-Engineering-Guide/blob/57673726396dd94acb23bdb1e67f27c78ee85a8e/pages/introduction/elements.en.mdx>), [pages/introduction/tips.en.mdx](<https://github.com/dair-ai/Prompt-Engineering-Guide/blob/57673726396dd94acb23bdb1e67f27c78ee85a8e/pages/introduction/tips.en.mdx>), [pages/techniques/prompt\_chaining.en.mdx](<https://github.com/dair-ai/Prompt-Engineering-Guide/blob/57673726396dd94acb23bdb1e67f27c78ee85a8e/pages/techniques/prompt_chaining.en.mdx>), [pages/techniques/fewshot.en.mdx](<https://github.com/dair-ai/Prompt-Engineering-Guide/blob/57673726396dd94acb23bdb1e67f27c78ee85a8e/pages/techniques/fewshot.en.mdx>).

## CLAUDE.md của anthropics/claude-cookbooks (9/10)

**Là khuôn chuẩn cho:** CLAUDE.md 113 dòng cho repo notebook Python: khởi động, lệnh phát triển, style, Git, luật cứng đánh số, slash command và cấu trúc thư mục.

[liên kết](https://github.com/anthropics/claude-cookbooks/blob/6456e20168a6041444f863c702f8b742497b27a1/CLAUDE.md) · `anthropics/claude-cookbooks` · license: MIT (LICENSE ở gốc repo, 'Copyright (c) 2023 Anthropic'; khớp API) · ★ 56.458 (2026-12-18) · đọc mã tại `6456e201`

Hồ sơ đầy đủ trong kho: [claude-cookbooks](../17-prompt-engineering/README.md#ch-claude-cookbooks).

**Vì sao hay:**

- Bắt đầu bằng khối 'Quick Start' với lệnh thật (uv sync, pre-commit install, sao chép .env.example) và bảng lệnh make (format, lint, check, fix, test) khớp với Makefile trong repo.
- Mục 'Key Rules' đánh số 5 luật cứng cụ thể: không commit .env, thêm phụ thuộc bằng `uv add` chứ không sửa tay pyproject.toml, dùng bí danh mô hình không gắn ngày, giữ output notebook có chủ đích, chạy make check trước commit.
- Liệt kê slash command (/notebook-review, /model-check, /link-review) khớp thư mục .claude/commands/ (7 file) và có .claude/agents/code-reviewer.md, .claude/skills/cookbook-audit.
- Có quy trình thêm một cookbook: tạo notebook, thêm mục vào registry.yaml, thêm tác giả vào authors.yaml, chạy kiểm chất lượng.

**Học được:**

- Đặt khối lệnh bắt đầu và lệnh kiểm ở đầu file, ưu tiên bảng make/uv hơn mô tả dài.
- Biến quy ước dễ sai (bí danh mô hình, cách thêm phụ thuộc) thành luật đánh số kèm ví dụ đúng/sai.
- Liệt kê slash command và subagent của dự án để agent biết công cụ sẵn có.
- Kèm bước 'thêm một mục mới' dạng danh sách đánh số.

**Cách áp dụng:** Đọc CLAUDE.md cùng Makefile và thư mục .claude/ để thấy cách luật khớp với hạ tầng. Với dự án Python dùng uv và ruff, viết CLAUDE.md theo khuôn: lệnh, style, Git, luật cứng, slash command, cấu trúc.

**Tránh/giới hạn:** Bảng ID mô hình và Bedrock trong file có thể lỗi thời rất nhanh và chưa tự kiểm với tài liệu chính thức; đừng sao chép giá trị. Chưa đọc Makefile, registry.yaml và nội dung .claude/commands/. Không chạy make hay hooks. Thư mục repo có tên fable\_5\_fallback\_billing: chưa xem. Dùng file này làm khuôn cấu trúc, không làm nguồn ID mô hình.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `CLAUDE.md`, `LICENSE`.

Nguồn ghim: [CLAUDE.md](<https://github.com/anthropics/claude-cookbooks/blob/6456e20168a6041444f863c702f8b742497b27a1/CLAUDE.md>), [LICENSE](<https://github.com/anthropics/claude-cookbooks/blob/6456e20168a6041444f863c702f8b742497b27a1/LICENSE>).

## AGENTS.md của github/awesome-copilot (hợp đồng đóng góp theo loại tài sản) (9/10)

**Là khuôn chuẩn cho:** AGENTS.md cho repo kho cộng đồng: cấu trúc thư mục, lệnh cài/build/validate, và yêu cầu metadata từng loại tài sản (agent, instruction, skill, hook, workflow, plugin).

[liên kết](https://github.com/github/awesome-copilot/blob/b90a917abab5938d6769ccc57ac4d4ef5dfc1172/AGENTS.md) · `github/awesome-copilot` · license: MIT (LICENSE ở gốc repo, 'Copyright GitHub, Inc.'; khớp API) · ★ 42.248 (2026-12-18) · đọc mã tại `b90a917a`

Hồ sơ đầy đủ trong kho: [awesome-github-copilot](../08-awesome-lists-learning/README.md#ch-awesome-github-copilot).

**Vì sao hay:**

- Sơ đồ cây thư mục chú thích từng thư mục (agents/, instructions/, skills/, hooks/, workflows/, plugins/...) và khối 'Setup Commands' có lệnh thật (npm ci, npm run build, skill:validate, plugin:validate).
- Mỗi loại tài sản có các điều kiện metadata kiểm được (skill: name khớp tên thư mục, tối đa 64 ký tự, description 10-1024 ký tự, file đi kèm dưới 5MB), và cuối file có checklist tương ứng cho từng loại để rà trước khi commit.
- Tham chiếu validator chung làm nguồn sự thật duy nhất cho dữ liệu plugin ngoài, thay vì nhân bản luật.
- Repo có 477 thư mục skill, 225 file agents, 196 file instructions trong cây: khuôn này đã được dùng ở quy mô lớn.

**Học được:**

- Với repo kho (nhiều tài sản cùng loại), khai báo metadata bắt buộc từng loại và checklist trước khi commit.
- Chỉ lệnh validate/build thật, kèm quy ước đặt tên (chữ thường, gạch nối).
- Dẫn tới validator là nguồn sự thật thay vì mô tả lại luật.

**Cách áp dụng:** Đọc AGENTS.md để lấy khung 'tổng quan, cấu trúc, lệnh, quy tắc theo loại, checklist'. Khi dự án có nhiều tài sản chuẩn hóa (skill, template), viết bảng ràng buộc metadata và một lệnh validate.

**Tránh/giới hạn:** File dài (352 dòng); tôi chưa đọc dòng 130-200 (phần quy trình plugin ngoài). Có đoạn hướng dẫn CRLF/LF quá dài và nhiều chi tiết quy trình nội bộ (nhãn issue, lệnh /approve), không nên sao chép. Chuẩn skill dựa vào agentskills.io và schema agent-plugins.org: chưa kiểm các URL đó. Chưa chạy validate. Tài sản cộng đồng trong repo có tác giả khác; license MIT ở gốc, chưa kiểm từng skill.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `LICENSE`.

Nguồn ghim: [AGENTS.md](<https://github.com/github/awesome-copilot/blob/b90a917abab5938d6769ccc57ac4d4ef5dfc1172/AGENTS.md>), [LICENSE](<https://github.com/github/awesome-copilot/blob/b90a917abab5938d6769ccc57ac4d4ef5dfc1172/LICENSE>).

## awesome-cursorrules: luật kiến trúc FastAPI nhiều lớp có GOOD/BAD và anti-pattern (9/10)

**Là khuôn chuẩn cho:** Một file rules cho agent mã hoá kiến trúc router/service/repository bằng luật import cấm, ngưỡng cỡ file và ví dụ GOOD/BAD.

[liên kết](https://github.com/PatrickJS/awesome-cursorrules/blob/b044f956f021b6e8877f16781bcfc466a6a120e9/rules/fastapi-production-architecture-cursorrules-prompt-file.mdc) · `PatrickJS/awesome-cursorrules` · license: CC0-1.0 (LICENSE đọc thật: CC0 1.0 Universal) · ★ 41.254 (2026-12-18) · đọc mã tại `b044f956`

Hồ sơ đầy đủ trong kho: [patrickjs-awesome-cursorrules](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-patrickjs-awesome-cursorrules).

**Vì sao hay:**

- Luật theo lớp có cặp cho phép/cấm import cụ thể (router cấm sqlalchemy, httpx, app.repositories.\*; service cấm HTTPException) và giới hạn 'Handlers are THIN: ≤10 lines of executable code'.
- Bảng cỡ file theo ngưỡng 0–399 xanh, 400–599 vàng, 600+ đỏ ('BLOCK merge') kèm quy trình chia file 5 bước an toàn.
- Mục 'ANTI-PATTERNS — REJECT ON SIGHT' liệt kê 10 mẫu sai đánh số, có thể dùng làm checklist review; kèm lệnh grep để kiểm 'single-writer'.

**Học được:**

- Mã hoá ranh giới kiến trúc thành luật import cho phép/cấm theo thư mục, để agent và reviewer kiểm được bằng grep.
- Dùng ví dụ GOOD/BAD cặp đôi cho mỗi luật chính.
- Đặt ngưỡng số cụ thể và hành động theo mức (xanh/vàng/đỏ) thay vì 'giữ file nhỏ'.

**Cách áp dụng:** Đọc file .mdc, rồi so với contributing.md để nắm định dạng. Dùng làm khuôn cho file rules của một dịch vụ Python/FastAPI có lớp rõ ràng; thay tên thư mục và provider.

**Tránh/giới hạn:** Luật mang tính tuyên bố của một tác giả cộng đồng, chưa kiểm có codebase thật tương ứng; một số luật rất cứng (không dùng DI container). Chưa chạy các ví dụ code. Đừng sao chép tên dịch vụ (FAL, OpenAI) và số ngưỡng mà không xét dự án.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `rules/fastapi-production-architecture-cursorrules-prompt-file.mdc`, `rules/anti-overengineering.mdc`, `contributing.md`, `LICENSE`.

Nguồn ghim: [rules/fastapi-production-architecture-cursorrules-prompt-file.mdc](<https://github.com/PatrickJS/awesome-cursorrules/blob/b044f956f021b6e8877f16781bcfc466a6a120e9/rules/fastapi-production-architecture-cursorrules-prompt-file.mdc>), [contributing.md](<https://github.com/PatrickJS/awesome-cursorrules/blob/b044f956f021b6e8877f16781bcfc466a6a120e9/contributing.md>).

## awesome-cursorrules: luật kỷ luật phạm vi và trung thực (anti-overengineering, anti-sycophancy) (9/10)

**Là khuôn chuẩn cho:** Hai file .mdc ngắn, không gắn stack, dạy agent giữ đúng phạm vi và báo cáo trung thực.

[liên kết](https://github.com/PatrickJS/awesome-cursorrules/blob/b044f956f021b6e8877f16781bcfc466a6a120e9/rules/anti-sycophancy-code-discipline-cursorrules-prompt-file.mdc) · `PatrickJS/awesome-cursorrules` · license: CC0-1.0 (LICENSE đọc thật: CC0 1.0 Universal) · ★ 41.254 (2026-12-18) · đọc mã tại `b044f956`

Hồ sơ đầy đủ trong kho: [patrickjs-awesome-cursorrules](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-patrickjs-awesome-cursorrules).

**Vì sao hay:**

- anti-overengineering.mdc chỉ 12 dòng: một câu chủ đạo ('Only change what was asked. Simplest solution first'), danh sách cấm cụ thể và checklist trước khi giao.
- anti-sycophancy-...mdc có 17 luật đánh số, mỗi luật là hành vi kiểm được: 'Honest Status Reporting' (trả lời theo cái đã verify, không theo cái đã thử), 'Resist Manufactured Urgency' (nêu đánh đổi một lần rồi làm, không lặp), 'Enumerate Edge Cases Before Validating' (liệt kê ≥3 kiểu lỗi).
- Frontmatter đúng định dạng Cursor Project Rules (`description`, `globs`, `alwaysApply: false`), khớp yêu cầu trong contributing.md ('one `.mdc` file under `rules/`').

**Học được:**

- Viết luật hành vi dưới dạng danh sách đánh số, mỗi mục một hành động quan sát được, kèm ngoại lệ ngắn (vd chỉ cảnh báo một lần).
- Có mục 'Honest Status Reporting' tách biệt: phân biệt 'đã viết' với 'đã chạy test'.
- Ghi `description` đủ rõ để công cụ chọn luật theo ngữ cảnh khi `alwaysApply: false`.

**Cách áp dụng:** Đọc anti-overengineering.mdc rồi anti-sycophancy-...mdc, rồi mục 'Rule format' ở contributing.md. Lấy ý tưởng cho phần 'Quy tắc làm việc' của AGENTS.md ở mọi dự án.

**Tránh/giới hạn:** Đây là bộ sưu tập cộng đồng, chất lượng từng file rất khác nhau (chỉ đọc 4 file); luật 'refuse to validate' có thể quá cứng với tác vụ nhỏ. Không có cơ chế cưỡng chế tự động. Repo chứa logo/ảnh nhãn hiệu (cr\_logo.png, cursor-ai-logo.png, Unblocked): không sao chép.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `rules/anti-overengineering.mdc`, `rules/anti-sycophancy-code-discipline-cursorrules-prompt-file.mdc`, `contributing.md`, `LICENSE`.

Nguồn ghim: [rules/anti-overengineering.mdc](<https://github.com/PatrickJS/awesome-cursorrules/blob/b044f956f021b6e8877f16781bcfc466a6a120e9/rules/anti-overengineering.mdc>), [rules/anti-sycophancy-code-discipline-cursorrules-prompt-file.mdc](<https://github.com/PatrickJS/awesome-cursorrules/blob/b044f956f021b6e8877f16781bcfc466a6a120e9/rules/anti-sycophancy-code-discipline-cursorrules-prompt-file.mdc>), [contributing.md](<https://github.com/PatrickJS/awesome-cursorrules/blob/b044f956f021b6e8877f16781bcfc466a6a120e9/contributing.md>).

## AGENTS.md của chính repo agents.md (hướng dẫn dev server Next.js) (9/10)

**Là khuôn chuẩn cho:** Một AGENTS.md ngắn (43 dòng) nêu lệnh nên dùng, lệnh cấm trong phiên agent và lý do kỹ thuật, kèm bảng lệnh tóm tắt.

[liên kết](https://github.com/agentsmd/agents.md/blob/d001185d792eb6402a58e4cbef1c228b309ec25d/AGENTS.md) · `agentsmd/agents.md` · license: MIT (LICENSE ở gốc repo; khớp API) · ★ 26.104 (2026-12-18) · đọc mã tại `d001185d`

Hồ sơ đầy đủ trong kho: [agents-md](../04-protocols-standards/README.md#ch-agents-md).

**Vì sao hay:**

- AGENTS.md có 4 mục đánh số: dùng dev server, đồng bộ phụ thuộc, quy ước code, bảng lệnh. Mỗi quy tắc đi kèm lý do cụ thể (build production làm đổi thư mục .next và hỏng HMR).
- Điều cấm được ghi rõ ở hai nơi: mục 1 và dòng `npm run build` trong bảng lệnh được gắn nhãn không chạy trong phiên agent. Agent khó bỏ sót.
- Bảng cuối map lệnh sang mục đích. Các lệnh dev/lint/build khớp scripts trong package.json (đã đối chiếu), nên agent chạy được ngay.
- Mặt trái: bảng liệt kê `npm run test` kèm ghi chú 'nếu có', nhưng package.json chỉ có dev/build/lint (không có script test). Mẫu này đúng ở chỗ dùng điều kiện, nhưng nên bỏ hàng không tồn tại.

**Học được:**

- Nêu lệnh cấm kèm hậu quả cụ thể (cái gì hỏng) thay vì chỉ ghi 'đừng làm'.
- Kết bằng bảng lệnh | mục đích, và chỉ liệt kê script có thật trong manifest.
- Mỗi mục là một quy tắc nhỏ có thứ tự (khi thêm phụ thuộc: cập nhật lockfile rồi khởi động lại server).
- Thêm một câu 'khi nghi ngờ thì làm gì' (ở đây: restart dev server, không build) làm mặc định an toàn.

**Cách áp dụng:** Đọc AGENTS.md rồi package.json để thấy cách đối chiếu lệnh với manifest. Với dự án web, viết AGENTS.md theo khung: lệnh nên dùng, lệnh cấm trong phiên tương tác kèm lý do, quy ước ngôn ngữ, bảng lệnh. Chỉ giữ lệnh có thật.

**Tránh/giới hạn:** Chỉ cho một stack Next.js. README còn có logo và trang web (public/og.png), là tài sản thương hiệu của dự án, không sao chép. Bỏ dòng `npm run test` vì không có script tương ứng. Không có phần PR hay bảo mật, nên chỉ làm mẫu cho phần dev loop. Không file nào trong repo chứa lệnh nhắm vào agent đọc.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `README.md`, `package.json`.

Nguồn ghim: [AGENTS.md](<https://github.com/agentsmd/agents.md/blob/d001185d792eb6402a58e4cbef1c228b309ec25d/AGENTS.md>), [README.md](<https://github.com/agentsmd/agents.md/blob/d001185d792eb6402a58e4cbef1c228b309ec25d/README.md>), [package.json](<https://github.com/agentsmd/agents.md/blob/d001185d792eb6402a58e4cbef1c228b309ec25d/package.json>).

## Gemini CLI: GEMINI.md ngữ cảnh dự án ngắn gọn (8/10)

**Là khuôn chuẩn cho:** File ngữ cảnh agent ngắn (96 dòng): kiến trúc monorepo, lệnh build/test, chỉ rõ khi nào chạy kiểm tra nặng.

[liên kết](https://github.com/google-gemini/gemini-cli/blob/d2cc59adf56107c77deb2bf633a1d4e4886e954a/GEMINI.md) · `google-gemini/gemini-cli` · license: Apache-2.0 · ★ 110.056 (2026-12-18) · đọc mã tại `d2cc59ad`

Hồ sơ đầy đủ trong kho: [gemini-cli](../01-ai-coding-agents/README.md#ch-gemini-cli).

**Vì sao hay:**

- Mục Architecture liệt kê từng package workspace với vai trò một dòng (cli, core, a2e... a2a-server, sdk, devtools, test-utils, vscode-ide-companion).
- Hướng dẫn thứ tự kiểm: preflight 'only run this at the very end', dùng lệnh nhắm đích khi lặp, bỏ qua preflight cho thay đổi chỉ tài liệu/prompt.
- Cú pháp test theo workspace có ghi chú đường dẫn tương đối gốc workspace kèm ví dụ cụ thể (`-w @google/gemini-cli-core -- src/routing/modelRouterService.test.ts`).
- Quy ước test env bằng `vi.stubEnv('NAME', 'value')` + `vi.unstubAllEnvs()` để tránh rò rỉ giữa test; trỏ agent sang skill `pr-creator`/`docs-writer` thay vì lặp luật.

**Học được:**

- Giữ file ngữ cảnh ngắn; chỉ ghi kiến trúc, lệnh, quy ước và trỏ sang skill cho quy trình dài.
- Nói rõ lệnh nặng chạy khi nào và lệnh nhẹ nào dùng để lặp.
- Ghi ví dụ lệnh chạy một test trong workspace để agent khỏi đoán đường dẫn.

**Cách áp dụng:** Đọc GEMINI.md (một file) làm mẫu cho dự án npm workspaces/TypeScript cần file ngữ cảnh gọn. Bắt chước phân vai package và hướng dẫn thứ tự kiểm.

**Tránh/giới hạn:** Chỉ đọc một file nên quality ≤2. Prompt hệ thống thật nằm trong packages/core, chưa đọc. Tên 'Gemini', 'Google CLA' là nhãn hiệu/quy ước riêng; không sao chép. Có yêu cầu header license Apache năm hiện tại, chỉ hợp lệ nếu dự án bạn cũng Apache-2.0.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `GEMINI.md`.

Nguồn ghim: [GEMINI.md](<https://github.com/google-gemini/gemini-cli/blob/d2cc59adf56107c77deb2bf633a1d4e4886e954a/GEMINI.md>).

## openai-cookbook: AGENTS.md cho kho ví dụ có registry và kiểm notebook (8/10)

**Là khuôn chuẩn cho:** AGENTS.md 50 dòng cho kho ví dụ/notebook: cấu trúc, lệnh kiểm, metadata bắt buộc, mục 'Recent Learnings'.

[liên kết](https://github.com/openai/openai-cookbook/blob/e072c7cf5ba84d0a63ca509ecb797e194715c4e9/AGENTS.md) · `openai/openai-cookbook` · license: MIT (LICENSE đọc thật: MIT License, Copyright 2025 OpenAI) · ★ 78.443 (2026-12-18) · đọc mã tại `e072c7cf`

Hồ sơ đầy đủ trong kho: [openai-cookbook](../17-prompt-engineering/README.md#ch-openai-cookbook).

**Vì sao hay:**

- AGENTS.md (50 dòng) chia mục rõ: cấu trúc thư mục, lệnh, quy ước đặt tên (kèm ví dụ), kiểm thử, PR, metadata, 'Review Guidelines' (định nghĩa 'priority 0 issues'), và 'Recent Learnings'.
- Quy tắc đồng bộ metadata: 'Update `registry.yaml` whenever you add content', và .github/registry\_schema.json bắt buộc title/path/slug/tags/authors với `"additionalProperties": false`.
- Có script kiểm notebook (.github/scripts/check\_notebooks.py: lấy danh sách .ipynb đổi so với origin/main, đọc bằng `nbformat.read`, thoát 1 nếu lỗi).
- 'Recent Learnings' dùng định dạng ba phần 'triệu chứng -> cách sửa -> lý do' cho bài học vận hành.

**Học được:**

- Ghi quy tắc 'thêm nội dung thì cập nhật chỉ mục/registry' và cưỡng chế bằng JSON Schema nghiêm.
- Có mục bài học rút ra theo mẫu triệu chứng → cách sửa → lý do để agent tránh lỗi lặp.
- Đặt tiêu chí review mức P0 riêng cho repo (tên, link, secrets, đồng bộ metadata).

**Cách áp dụng:** Đọc AGENTS.md, rồi registry\_schema.json và check\_notebooks.py. Dùng cho kho ví dụ/tài liệu có chỉ mục; chỉ lấy phần hướng dẫn AGENTS, bỏ phần notebook cụ thể.

**Tránh/giới hạn:** Chưa đọc các notebook prompt (Prompt\_migration\_guide, Optimize\_Prompts), nên không đánh giá nội dung prompt; mục 'Recent Learnings' chủ yếu về realtime evals và rất đặc thù. Chỉ chạy bằng đọc, chưa chạy check\_notebooks.py. Hình ảnh/nhãn hiệu OpenAI không sao chép.

Điểm: nổi tiếng 3/3 · chất lượng 2/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `.github/registry_schema.json`, `.github/scripts/check_notebooks.py`, `LICENSE`.

Nguồn ghim: [AGENTS.md](<https://github.com/openai/openai-cookbook/blob/e072c7cf5ba84d0a63ca509ecb797e194715c4e9/AGENTS.md>), [.github/registry\_schema.json](<https://github.com/openai/openai-cookbook/blob/e072c7cf5ba84d0a63ca509ecb797e194715c4e9/.github/registry_schema.json>), [.github/scripts/check\_notebooks.py](<https://github.com/openai/openai-cookbook/blob/e072c7cf5ba84d0a63ca509ecb797e194715c4e9/.github/scripts/check_notebooks.py>).

## FormatJS: AGENTS.md + knowledge-base theo tầng phụ thuộc (8/10)

**Là khuôn chuẩn cho:** Khuôn AGENTS.md cho monorepo đa ngôn ngữ (TS/Rust/Python/C++) trỏ vào knowledge-base đánh số, luật ranh giới package và luật giữ tương đương giữa các bản cài đặt.

[liên kết](https://github.com/formatjs/formatjs/blob/010ef07ce7f64ceeb6bcf15d4c5dee9576b2199a/AGENTS.md) · `formatjs/formatjs` · license: Không có LICENSE gốc; theo package: MIT (packages/cli/LICENSE.md, đã đọc), BSD-3-Clause (packages/react-intl/package.json); chưa kiểm các package còn lại · ★ 14.770 (2026-12-18) · đọc mã tại `010ef07c`

Hồ sơ đầy đủ trong kho: [formatjs](../13-dev-stack-devops/README.md#anhkysuai-2026-11-23-formatjs).

**Vì sao hay:**

- AGENTS.md (251 dòng) mở đầu bằng 'Start With The Knowledge Base' trỏ tới các trang đánh số (001-repo-layout, 002, 003, 010, 011, 012...); knowledge-base có 37 mục.
- Mục Hard Rules cụ thể, kiểm được: không chạy `bazel clean`, mọi build/test qua Bazel, chạy `bazel run //:gazelle` sau khi đổi đồ thị import.
- knowledge-base/002 chia package thành Layer 0-4 với quy tắc 'mỗi tầng chỉ phụ thuộc tầng dưới'; AGENTS.md cấm barrel index.ts cho package nội bộ, chỉ cho package công khai.
- Luật tương đương: `eslint-plugin-formatjs` và `crates/formatjs_linter` là cặp cài đặt; đổi một bên phải cập nhật cả hai và chạy bộ conformance (lệnh bazel test ghi sẵn).
- knowledge-base/010-script-conventions.md quy định mẫu script (Args kiểu hoá, main(args), không parse XML bằng regex), và CLAUDE.md (82 dòng) lặp lại luật gốc bằng @-import.

**Học được:**

- Tách luật cứng (AGENTS.md) khỏi tri thức kiến trúc (knowledge-base đánh số), AGENTS.md chỉ trỏ.
- Ghi tầng phụ thuộc và cấm phụ thuộc ngược.
- Khi có hai bản cài đặt của cùng hành vi, ghi luật song song bắt buộc kèm lệnh test.
- Coi tài liệu migrations/ là kế hoạch lịch sử, đối chiếu với BUILD thật.

**Cách áp dụng:** Đọc AGENTS.md mục Hard Rules, Imports And Package Boundaries và Linter Parity, rồi knowledge-base/002. Bắt chước cho monorepo có nhiều ngôn ngữ hoặc nhiều tầng package.

**Tránh/giới hạn:** Gắn chặt với Bazel (không phải dự án nào cũng hợp). Repo không có LICENSE ở gốc: license theo từng package (packages/cli/LICENSE.md là MIT; packages/react-intl/package.json ghi BSD-3-Clause); chưa kiểm hết các package. CLAUDE.md và AGENTS.md có lặp nội dung, khuôn tốt hơn là chỉ import.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `AGENTS.md`, `CLAUDE.md`, `knowledge-base/002-ts-package-dependency-hierarchy.md`, `knowledge-base/010-script-conventions.md`, `packages/cli/LICENSE.md`.

Nguồn ghim: [AGENTS.md](<https://github.com/formatjs/formatjs/blob/010ef07ce7f64ceeb6bcf15d4c5dee9576b2199a/AGENTS.md>), [CLAUDE.md](<https://github.com/formatjs/formatjs/blob/010ef07ce7f64ceeb6bcf15d4c5dee9576b2199a/CLAUDE.md>), [knowledge-base/002-ts-package-dependency-hierarchy.md](<https://github.com/formatjs/formatjs/blob/010ef07ce7f64ceeb6bcf15d4c5dee9576b2199a/knowledge-base/002-ts-package-dependency-hierarchy.md>), [knowledge-base/010-script-conventions.md](<https://github.com/formatjs/formatjs/blob/010ef07ce7f64ceeb6bcf15d4c5dee9576b2199a/knowledge-base/010-script-conventions.md>).
