<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Chỉ dẫn, skill và prompt cho agent (11 mẫu)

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
