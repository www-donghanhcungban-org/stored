# 04 · Dùng AI viết phần mềm theo từng loại việc

Hạng mục `harness-pack` cùng các hạng mục lân cận của nhóm (`coding-agent`, `agent-workspace`, `spec-driven`, `code-review`, `codebase-knowledge`, `context-optimization`, `plugin-marketplace`) tách thành 15 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung và câu giao việc nằm ở [trang nhóm 04](04-agent-viet-code.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Kho chưa so thực nghiệm các bộ skill với nhau.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Dựng chỗ làm | [1 Repo sẵn sàng cho agent](#1-làm-repo-sẵn-sàng-cho-agent) · [2 Tệp luật](#2-viết-tệp-luật) · [3 Skill](#3-viết-hoặc-chọn-skill) · [4 Hook và quyền](#4-hook-và-quyền) · [5 Agent phụ](#5-agent-phụ) |
| Giao việc | [6 Tính năng mới](#6-làm-tính-năng-mới) · [7 Sửa lỗi](#7-sửa-lỗi) · [8 Tái cấu trúc](#8-tái-cấu-trúc-và-nâng-cấp) · [9 Hiểu mã lạ](#9-hiểu-một-kho-mã-lạ) · [10 Làm giao diện](#10-làm-giao-diện) |
| Quy mô | [11 Nhiều agent song song](#11-chạy-nhiều-agent-song-song) · [12 Chạy dài không người](#12-chạy-dài-không-có-người-nhìn) |
| Kiểm | [13 Review](#13-review-mã-do-ai-viết) · [14 Đo skill, giảm chi phí](#14-đo-hiệu-quả-và-giảm-chi-phí) · [15 Skill cho nghiệp vụ](#15-dùng-agent-cho-nghiệp-vụ-ngoài-code) |

**Thứ tự khi mới bắt đầu:** 1 → 2 → 6 → 13 → 4. Chỉ thêm skill, agent phụ và chạy song song khi có vấn đề mà chúng giải quyết.

## Dựng chỗ làm

### 1. Làm repo sẵn sàng cho agent

1. **Chuẩn bị:** máy sạch, thử tự dựng dự án chỉ theo README.
2. **Bắt đầu từ:** một lệnh kiểm hết: định dạng, kiểu, lint, test, dựng. [Đưa cho agent thứ chạy được và trả về đạt hoặc trượt](https://code.claude.com/docs/en/best-practices).
3. **Làm:** lệnh chạy dưới 2 phút, lớn hơn thì tách bản nhanh → mã thoát đúng, lỗi in ngắn gọn → dữ liệu mẫu và dịch vụ giả chạy cục bộ → bỏ mã chết và tài liệu sai, vì agent tin chúng.
4. **Đạt khi:** phiên mới, không gợi ý thêm, chạy được dự án và lệnh kiểm; phá một chỗ thì lệnh kiểm đỏ.
5. **Bàn giao:** lệnh ghi ở một chỗ, CI dùng đúng lệnh đó.
6. **Theo dõi:** thời gian chạy, test chập chờn.

**Hay hỏng:** test cần khóa thật; lệnh in 5.000 dòng làm đầy ngữ cảnh; CI và máy chạy hai bộ luật khác nhau.

### 2. Viết tệp luật

1. **Chuẩn bị:** danh sách lỗi agent đã mắc ở chính repo này.
2. **Bắt đầu từ:** tệp trống, thêm từng dòng khi có lỗi thật. Dùng [`AGENTS.md`](https://agents.md/) làm nguồn chung cho nhiều công cụ.
3. **Làm:** chỉ ghi điều agent không tự thấy trong repo → câu cụ thể, kiểm được, kèm lý do → giữ dưới [200 dòng](https://code.claude.com/docs/en/best-practices) → nhấn mạnh mãi mà agent vẫn quên thì chuyển dòng đó thành hook → luật riêng của thư mục đặt trong thư mục đó.
4. **Đạt khi:** mỗi dòng chỉ ra được lỗi nó ngăn; thử bỏ ra thì lỗi quay lại.
5. **Bàn giao:** review như mã.
6. **Theo dõi:** mỗi tháng cắt dòng thừa và dòng mâu thuẫn.

**Hay hỏng:** "viết mã sạch"; chép nguyên bộ luật trên mạng; hai tệp luật nói ngược nhau.

### 3. Viết hoặc chọn skill

1. **Chuẩn bị:** việc lặp ít nhất 3 lần và có cách làm đúng ổn định; 5 ca thử.
2. **Bắt đầu từ:** chọn **một** bộ quy trình: [obra/superpowers](../20-claude-plugins-ecosystem/README.md#ch-superpowers), [addyosmani/agent-skills](../20-claude-plugins-ecosystem/README.md#3zc-kiểm-bài-5-repo-skill-đáng-lưu-matt-pocock-addy-osmani-cloudflare-obsidian-google-egm-bài-người-dùng-gửi-đọc-mã-16112026), [mattpocock/skills](../20-claude-plugins-ecosystem/README.md#3zc-kiểm-bài-5-repo-skill-đáng-lưu-matt-pocock-addy-osmani-cloudflare-obsidian-google-egm-bài-người-dùng-gửi-đọc-mã-16112026) hoặc pstack trong [cursor/plugins](../20-claude-plugins-ecosystem/README.md#ch-cursor-plugins-pstack) (nặng về kiểm chứng, tốn hơn). Tự viết theo [đặc tả Agent Skills](https://agentskills.io/specification).
3. **Làm:** mô tả nói rõ làm gì và **khi nào dùng** (1–1.024 ký tự) → thân dưới 500 dòng, dưới 5.000 token → phần sâu ở tệp riêng, chỉ một tầng → việc tính toán để script làm → nêu điều kiện dừng.
4. **Đạt khi:** tự bật ở 5 câu nên bật, im ở 5 câu na ná; kết quả hơn lúc không có skill.
5. **Bàn giao:** phiên bản, ca thử, giấy phép.
6. **Theo dõi:** bật nhầm, không bao giờ bật; đổi model thì thử lại.

**Hay hỏng:** mô tả "giúp làm việc tốt hơn"; dạy model điều nó đã biết; cài 60 skill, phần mô tả chiếm chỗ ở mọi phiên. Skill lạ: duyệt theo [bảo mật mục 15](09-bao-mat-chi-tiet.md#15-duyệt-skill-hook-mcp-và-model-lạ).

### 4. Hook và quyền

1. **Chuẩn bị:** hai danh sách: việc **luôn** phải xảy ra, việc **không bao giờ** được xảy ra.
2. **Bắt đầu từ:** hệ thống quyền của công cụ cho phần cấm; [hook](https://code.claude.com/docs/en/hooks-guide) cho phần luôn làm, vì hook chạy chắc chắn chứ không tùy model.
3. **Làm:** định dạng sau khi sửa → chặn kết thúc khi lệnh kiểm còn đỏ → chặn ghi vào tệp khóa, migration cũ → thông báo lỗi nói rõ phải làm gì → việc nguy hiểm thì thêm lớp ngoài: tài khoản quyền nhỏ, máy cách ly.
4. **Đạt khi:** có ca cố tình vi phạm cho mỗi hook và nó chặn thật; hook chạy dưới 1 giây.
5. **Bàn giao:** hook nằm trong repo, có test.
6. **Theo dõi:** số lần chặn nhầm; ai sửa cấu hình quyền.

**Hay hỏng:** coi hook so chuỗi là hàng rào bảo mật; hook lỗi nhưng bị nuốt; bật "cho phép tất cả" trên máy có khóa thật.

### 5. Agent phụ

1. **Chuẩn bị:** việc nào làm ngập ngữ cảnh chính bằng nhật ký, kết quả tìm, nội dung tệp.
2. **Bắt đầu từ:** agent phụ **chỉ đọc** để tìm và tóm, đúng trường hợp [tài liệu khuyên dùng](https://code.claude.com/docs/en/sub-agents).
3. **Làm:** giao mục tiêu, phạm vi, điều đã loại, định dạng trả về → yêu cầu dẫn `tệp:dòng` → tự kiểm lại kết luận quan trọng → việc cơ học dùng model nhẹ.
4. **Đạt khi:** kết quả dùng được mà không phải đọc lại từ đầu; ngữ cảnh chính ngắn hơn rõ.
5. **Bàn giao:** định nghĩa agent trong repo.
6. **Theo dõi:** chi phí, tỷ lệ phải làm lại.

**Hay hỏng:** giao kèm kết luận của mình rồi nhận lại đúng kết luận đó; chia nhỏ việc cần trao đổi qua lại; tin báo cáo mà không xem bằng chứng.

## Giao việc

### 6. Làm tính năng mới

1. **Chuẩn bị:** vấn đề của người dùng, 3–7 tiêu chí nghiệm thu, phần **không** làm.
2. **Bắt đầu từ:** cho agent hỏi ngược trước. Việc nhiều ngày thì viết đặc tả với [github/spec-kit](../13-dev-stack-devops/README.md#5a-hồ-sơ-githubspec-kit-từ-bộ-template-sdd-thành-khung-quy-trình-có-extension-preset-workflow-và-bundle-ảnh-trang-repo-người-dùng-gửi-đọc-mã-3112026) hoặc [Fission-AI/OpenSpec](../13-dev-stack-devops/README.md#ch-openspec); việc một buổi thì nửa trang là đủ.
3. **Làm:** agent đọc mã và đưa kế hoạch kèm tệp sẽ đụng → bạn duyệt → lát dọc nhỏ, mỗi lát chạy được → test hành vi trước phần logic → mỗi lát một PR. Google coi [khoảng 100 dòng là cỡ hợp lý, 1.000 dòng thường quá lớn](https://google.github.io/eng-practices/review/developer/small-cls.html).
4. **Đạt khi:** từng tiêu chí có test hoặc ảnh chụp; phần ngoài phạm vi không bị đổi.
5. **Bàn giao:** mô tả PR: vì sao, cách kiểm, phần chưa kiểm.
6. **Theo dõi:** lỗi sau phát hành quay về thành tiêu chí còn thiếu.

**Hay hỏng:** đặc tả 30 trang do AI viết mà không ai đọc; duyệt mã thay vì duyệt kế hoạch; tiện tay sửa thêm 12 tệp.

### 7. Sửa lỗi

1. **Chuẩn bị:** cách tái hiện, nhật ký, phiên bản, lần cuối còn đúng.
2. **Bắt đầu từ:** **test đỏ** tái hiện lỗi. Chưa có thì chưa sửa.
3. **Làm:** 3 giả thuyết, mỗi cái có cách bác bỏ → khoanh vùng bằng nhật ký hoặc `git bisect` → sửa nguyên nhân, không sửa triệu chứng → tìm chỗ khác có cùng lỗi.
4. **Đạt khi:** test đỏ thành xanh; hoàn tác bản sửa thì lại đỏ; cả bộ test xanh.
5. **Bàn giao:** một đoạn: nguyên nhân, vì sao lọt, hàng rào mới.
6. **Theo dõi:** lỗi quay lại; nhóm lỗi cùng loại.

**Hay hỏng:** bọc `try` rồi im; agent sửa test cho khớp mã sai; sửa hai lần chưa được vẫn tiếp tục trong ngữ cảnh đã rối thay vì mở phiên mới.

### 8. Tái cấu trúc và nâng cấp

1. **Chuẩn bị:** test phủ hành vi hiện tại, kể cả hành vi kỳ quặc đang có người dựa vào.
2. **Bắt đầu từ:** viết test chụp lại hành vi trước khi đụng; nâng cấp thì đọc hướng dẫn chuyển chính thức.
3. **Làm:** đổi cấu trúc và đổi hành vi ở **hai PR khác nhau** → sửa tay một mẫu, agent làm theo mẫu → lô nhỏ, mỗi lô xanh → sửa cơ học hàng loạt thì nhờ agent viết script, không sửa từng tệp.
4. **Đạt khi:** đầu ra trước và sau giống nhau trên dữ liệu thật; không test nào bị xóa hay nới.
5. **Bàn giao:** danh sách chỗ cố ý khác, cách lùi.
6. **Theo dõi:** hiệu năng và tỷ lệ lỗi sau khi gộp.

**Hay hỏng:** "viết lại cho đẹp" không có đích; PR 6.000 dòng; agent bỏ mất nhánh xử lý lạ vì tưởng thừa.

### 9. Hiểu một kho mã lạ

1. **Chuẩn bị:** câu hỏi cụ thể: "đăng nhập đi qua đâu", không phải "giải thích dự án".
2. **Bắt đầu từ:** chạy được dự án, rồi lần theo **một** yêu cầu thật từ đầu tới cuối.
3. **Làm:** agent trả lời kèm `tệp:dòng` → mở kiểm vài chỗ → vẽ một sơ đồ → repo lớn thì dựng chỉ mục bằng [oraios/serena](../03-agentic-patterns-loops/README.md#ch-serena) hoặc [colbymchenry/codegraph](../16-docs-tools/README.md#ch-codegraph); gói cả repo nhỏ thành một tệp: [yamadashy/repomix](../16-docs-tools/README.md#ch-repomix).
4. **Đạt khi:** đoán đúng tệp phải sửa cho một thay đổi nhỏ, rồi làm được.
5. **Bàn giao:** bản đồ một trang, thuật ngữ, chỗ nguy hiểm.
6. **Theo dõi:** bản đồ sai thì sửa trong cùng PR.

**Hay hỏng:** đọc tài liệu do AI sinh thay cho mã; gửi repo riêng lên dịch vụ ngoài; chỉ mục cũ hơn mã.

### 10. Làm giao diện

1. **Chuẩn bị:** `DESIGN.md`, 2–3 ảnh tham chiếu ghi rõ lấy gì, nội dung thật.
2. **Bắt đầu từ:** cho agent tự nhìn được kết quả: [microsoft/playwright-cli](../11-browser-computer-use-sandbox/README.md#ch-playwright-cli) hoặc [vercel-labs/agent-browser](../11-browser-computer-use-sandbox/README.md#ch-agent-browser) chụp màn hình.
3. **Làm:** hai hướng khác nhau → chọn → một màn cho đạt → chụp 320, 375, 1440 → so với tham chiếu và sửa → bắt lỗi quen bằng [pbakaus/impeccable](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026).
4. **Đạt khi:** đủ trạng thái, không cuộn ngang, đi hết bằng bàn phím, axe 0 lỗi; **người** duyệt thẩm mỹ.
5. **Bàn giao:** ảnh trước và sau, token mới.
6. **Theo dõi:** giá trị lẻ ngoài token.

**Hay hỏng:** "làm cho đẹp"; agent nói đã xem mà không có ảnh; ba skill thẩm mỹ kéo ba hướng. Chi tiết: [thiết kế giao diện theo loại việc](01-thiet-ke-chi-tiet.md).

## Quy mô

### 11. Chạy nhiều agent song song

1. **Chuẩn bị:** **một** agent đã tự kiểm được việc của nó; lỗi hay lặp đã thành lint hoặc test; các việc không chung tệp, mỗi việc có lệnh kiểm riêng.
2. **Bắt đầu từ:** hai agent, mỗi agent một [`git worktree`](https://git-scm.com/docs/git-worktree). Quản nhiều phiên: [smtg-ai/claude-squad](../01-ai-coding-agents/README.md#ch-claude-squad). [BloopAI/vibe-kanban](../01-ai-coding-agents/README.md#ch-vibe-kanban) [đang đóng dự án](https://github.com/BloopAI/vibe-kanban#readme), chỉ tham khảo thiết kế.
3. **Làm:** chốt giao diện chung trước → mỗi agent một nhánh, một cổng mạng, một CSDL thử → gộp tuần tự, kiểm lại sau mỗi lần gộp → giới hạn số việc bằng **sức review** của bạn.
4. **Đạt khi:** thời gian từ giao tới gộp giảm thật, không chỉ số dòng tăng.
5. **Bàn giao:** bảng việc: ai, nhánh, trạng thái.
6. **Theo dõi:** PR chờ review, xung đột, chi phí.

**Hay hỏng:** mười PR mở mà một người review; hai agent cùng sửa tệp khóa phiên bản; dùng chung một CSDL thử.

### 12. Chạy dài không có người nhìn

1. **Chuẩn bị:** việc có tiêu chí máy kiểm được, danh sách điều cấm, trần giờ và tiền.
2. **Bắt đầu từ:** tệp kế hoạch có từng việc và lệnh kiểm, tệp tiến độ để phiên sau đọc.
3. **Làm:** mỗi vòng: đọc tiến độ → một việc → kiểm → commit → ghi lại → vòng sau; máy cách ly, không khóa production → kẹt 3 lần thì bỏ qua và ghi lý do → dừng khi hết việc hoặc chạm trần.
4. **Đạt khi:** sáng ra đọc được đã làm gì, bằng chứng đâu, còn gì; lùi được từng bước.
5. **Bàn giao:** nhật ký, danh sách việc cần người.
6. **Theo dõi:** chi phí mỗi việc xong, tỷ lệ việc bị người trả lại.

**Hay hỏng:** "chạy tới khi hoàn hảo"; agent nới test để xanh; không có trần chi phí.

**Cần người quyết:** gộp vào nhánh chính, triển khai, chi tiền.

## Kiểm

### 13. Review mã do AI viết

1. **Chuẩn bị:** yêu cầu gốc và diff, **không** kèm lời giải thích của người viết.
2. **Bắt đầu từ:** đọc thay đổi trong thư mục test và cấu hình trước, vì đó là chỗ dễ bị nới.
3. **Làm:** máy lọc trước bằng lint, kiểu, quét → agent khác, ngữ cảnh mới; mỗi phát hiện có đầu vào gây lỗi → người đọc phần quyền, tiền, dữ liệu, thiết kế → hỏi "xóa được gì". Trả lời yêu cầu review [chậm nhất trong một ngày làm việc](https://google.github.io/eng-practices/review/reviewer/speed.html). Bot review: [The-PR-Agent/pr-agent](../13-dev-stack-devops/README.md#ch-qodo-merge).
4. **Đạt khi:** cài sẵn 3 lỗi vào PR thử thì quy trình bắt được; phát hiện nghiêm trọng đều đóng bằng sửa hoặc lý do.
5. **Bàn giao:** danh sách phát hiện và cách đóng.
6. **Theo dõi:** tỷ lệ báo nhầm; lỗi lọt.

**Hay hỏng:** cùng phiên vừa viết vừa tự khen; 40 góp ý vặt che một lỗi thật; người bấm duyệt vì bot đã duyệt.

### 14. Đo hiệu quả và giảm chi phí

1. **Chuẩn bị:** 10 việc thật đã có lời giải và lệnh kiểm.
2. **Bắt đầu từ:** đo mốc không có skill, mỗi việc chạy 3 lần.
3. **Làm:** bật **một** thay đổi → so tỷ lệ xong, thời gian, chi phí bằng [UiPath/coder_eval](../20-claude-plugins-ecosystem/README.md#ch-coder-eval) hoặc [mgechev/skillgrade](../20-claude-plugins-ecosystem/README.md#ch-skillgrade) → xem tiền đi đâu bằng [ccusage/ccusage](../07-eval-observability/README.md#n2-ccusage) → cắt đầu ra lệnh dài bằng [rtk-ai/rtk](../03-agentic-patterns-loops/README.md#ch-rtk) (một phần theo BUSL-1.1) hoặc tự sửa lệnh → model nhẹ cho việc cơ học.
4. **Đạt khi:** chênh lệch lớn hơn dao động giữa các lần chạy; chất lượng không giảm khi chi phí giảm.
5. **Bàn giao:** bảng có và không có, quyết định giữ hay bỏ.
6. **Theo dõi:** đo lại khi đổi model; gỡ thứ không còn ích.

**Hay hỏng:** đếm dòng mã và số PR; nén ngữ cảnh làm mất điều kiện quan trọng; kết luận từ một lần chạy.

### 15. Dùng agent cho nghiệp vụ ngoài code

1. **Chuẩn bị:** quy trình người giỏi đang làm, 10 đầu vào thật và kết quả đúng, ai chịu trách nhiệm cuối.
2. **Bắt đầu từ:** bộ skill theo ngành để **đọc và sửa**: tài chính [anthropics/financial-services](../20-claude-plugins-ecosystem/README.md#3zb-kiểm-ảnh-8-plugin-8-kỹ-năng-8-mcp-bộ-cài-sẵn-cho-claude-ảnh-phandonggiang-người-dùng-gửi-đọc-mã-8112026), pháp lý [anthropics/claude-for-legal](../20-claude-plugins-ecosystem/README.md#3zb-kiểm-ảnh-8-plugin-8-kỹ-năng-8-mcp-bộ-cài-sẵn-cho-claude-ảnh-phandonggiang-người-dùng-gửi-đọc-mã-8112026) và [Tiro-dev-NT/vn-legal-skills](../20-claude-plugins-ecosystem/README.md#n2-vn-legal-skills), nghiên cứu [Imbad0202/academic-research-skills](../20-claude-plugins-ecosystem/README.md#chuyen-academic-research-skills) (phi thương mại), tiếp thị [coreyhaines31/marketingskills](../20-claude-plugins-ecosystem/README.md#3zb-kiểm-ảnh-8-plugin-8-kỹ-năng-8-mcp-bộ-cài-sẵn-cho-claude-ảnh-phandonggiang-người-dùng-gửi-đọc-mã-8112026), SEO [AgriciDaniel/claude-seo](../20-claude-plugins-ecosystem/README.md#3z-hồ-sơ-agricidanielclaude-seo-claude-seo-plugin-audit-seo-và-geo-cho-claude-code-26-skill--19-agent--1077-test-ảnh-readme-người-dùng-gửi-đọc-mã-5112026), quản lý sản phẩm [phuryn/pm-skills](../20-claude-plugins-ecosystem/README.md#chuyen-pm-skills).
3. **Làm:** thay ví dụ nước ngoài bằng quy định và mẫu của bạn → bắt dẫn nguồn cho mỗi số → tính toán để script → đầu ra là **bản nháp** → người có chuyên môn ký.
4. **Đạt khi:** 10 đầu vào thật cho kết quả người giỏi chỉ sửa nhẹ; ca thiếu dữ liệu thì agent nói thiếu, không bịa.
5. **Bàn giao:** skill đã sửa, ca thử, ranh giới không làm.
6. **Theo dõi:** tỷ lệ phải sửa, luật và biểu mẫu thay đổi.

**Hay hỏng:** luật Mỹ áp vào hợp đồng Việt Nam; đăng bài tự động không ai duyệt; đưa dữ liệu khách hàng vào dịch vụ chưa được phép.

**Cần người quyết:** mọi thứ gửi ra ngoài, ký kết, khai thuế, tư vấn cho khách.

## Nguồn và giới hạn

Trang Claude Code, AGENTS.md, Agent Skills, Google và git đọc ngày 27/12/2026; các trang dài của Claude Code chỉ đọc nguyên văn phần đầu. Các mốc 2 phút, 3 lần, 10 việc là đề xuất. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo. Chi tiết công cụ: [mục 01](../01-ai-coding-agents/README.md), [mục 20](../20-claude-plugins-ecosystem/README.md).
