<!-- File sinh tự động bởi scripts/build_catalog_views.py; sửa data/projects.json hoặc data/taxonomy.json rồi chạy lại. -->

# pattern-loop — AI agent, skill & điều phối

[← Mục lục catalog](../README.md) · 15 hồ sơ.

| Dự án | Repo | License | ★ | Bằng chứng | Mục | Tóm tắt |
|---|---|---|---|---|---|---|
| [autoresearch](../../08-awesome-lists-learning/README.md#6c-kho-repo-của-phan-đông-giang-phandonggiangcomkho-repo-694-repo-32-nhóm-và-24-repo-aiagent-đọc-mã-bảng-người-dùng-dán-kiểm-18112026) | `karpathy/autoresearch` | MIT (chỉ ghi trong README) | 102.912 | đọc tài liệu 2026-11-18 | 08 | Bộ huấn luyện LLM nhỏ trên một GPU (rút gọn từ nanochat) để agent tự thử nghiệm qua đêm: sửa train.py, huấn luyện 5 phút, đo val_bpb, giữ hoặc bỏ thay đổi rồi lặp lại; |
| [Ralph Wiggum loop (plugin)](../../03-agentic-patterns-loops/README.md#ch-ralph-wiggum-loop-plugin) | `anthropics/claude-plugins-official` | Apache-2.0 | 50.577 | đọc mã 2026-11-23 | 03 | Plugin Claude Code dùng Stop hook nạp lại cùng một prompt để agent lặp tới khi báo hoàn thành hoặc hết số vòng cho phép. |
| [planning-with-files](../../03-agentic-patterns-loops/README.md#core-context-contracts) | `OthmanAdi/planning-with-files` | MIT | 28.790 | đọc mã 2026-11-02 | 03 | Kế hoạch 3 file trên đĩa + hook mỗi lượt; |
| [Ralph (snarktank)](../../03-agentic-patterns-loops/README.md#ch-ralph-snarktank) | `snarktank/ralph` | MIT | 22.516 | đọc tài liệu 2026-11-23 | 03 | Ralph loop tối giản (ralph.sh 113 dòng + prd.json); |
| [ARIS (Auto Research in Sleep)](../../21-autonomous-workflows/README.md#ch-aris-auto-research-in-sleep) | `wanshuiyin/Auto-claude-code-research-in-sleep` | MIT | 21.307 | đọc tài liệu 2026-11-23 | 21 | Bộ skill cho agent tự chạy vòng nghiên cứu học máy qua đêm, có bước phản biện và giới hạn số vòng lặp. |
| [Loop Engineering](../../03-agentic-patterns-loops/README.md#ch-loop-engineering) | `cobusgreyling/loop-engineering` | MIT | 11.959 | đọc tài liệu 2026-11-23 | 03 | Bộ mẫu vận hành agent lặp quanh một repo, có mức tự chủ, ngân sách và nút dừng, kèm CLI khởi tạo và kiểm tra cấu hình. |
| [ralph-claude-code](../../03-agentic-patterns-loops/README.md#ch-ralph-claude-code) | `frankbria/ralph-claude-code` | MIT | 9.753 | đọc tài liệu 2026-11-23 | 03 | Công cụ dòng lệnh chạy Claude Code lặp lại tự động tới khi xong việc, có phát hiện điểm dừng, giới hạn tần suất và ngắt mạch. |
| [Tree of Thoughts (mã gốc)](../../03-agentic-patterns-loops/README.md#ch-tree-of-thoughts-ma-goc) | `princeton-nlp/tree-of-thought-llm` | MIT | 6.104 | đọc mã 2026-11-23 | 03 | Bản chính thức ToT NeurIPS 2023, ba trục generate/evaluate/select, chỉ có BFS; |
| [ReAct (mã gốc)](../../03-agentic-patterns-loops/README.md#ch-react-ma-goc) | `ysymyth/ReAct` | MIT | 4.337 | đọc tài liệu 2026-11-23 | 03 | Prompt + notebook gốc ICLR 2023; |
| [Reflexion (mã gốc)](../../03-agentic-patterns-loops/README.md#ch-reflexion-ma-goc) | `noahshinn/reflexion` | MIT | 3.474 | đọc mã 2026-11-23 | 03 | Mã gốc của bài báo Reflexion, cho agent tự rút kinh nghiệm bằng lời sau mỗi lần thử sai để làm tốt hơn ở lần sau. |
| [LATS (mã gốc)](../../03-agentic-patterns-loops/README.md#ch-lats-ma-goc) | `andyz245/LanguageAgentTreeSearch` | MIT | 872 | đọc tài liệu 2026-11-23 | 03 | ICML 2024: MCTS + reflection + UCT, phản hồi từ test thực thi; |
| [StarCi harness](../../03-agentic-patterns-loops/README.md#8n-hồ-sơ-starci183starci-harness-hợp-đồng-kiểm-máy-verify-trên-checkout-sạch-agent-làm-không-tự-chấm-link-người-dùng-gửi-đọc-mã-18112026) | `starci183/starci-harness` | MIT | 19 | đọc mã 2026-11-18 | 03 | CLI starci (npm starci-harness@alpha) điều phối AI coding agent theo hợp đồng task: phạm vi đường dẫn, đầu vào, khoá đầu ra, kiểm máy, ngân sách; |
| [Anthropic AI-native SDLC playbook](../../21-autonomous-workflows/README.md#ch-anthropic-ai-native-sdlc-playbook) |  | — | — | đọc tài liệu 2026-11-23 | 21 | Hướng dẫn Applied AI (21/8/2026, PDF 54 trang): 6 stage, mỗi stage commit một artifact (intent.md→spec.md→plan.md→diff→PR→incident); |
| [Claude Advisor Tool](../../03-agentic-patterns-loops/README.md#ch-claude-advisor-tool) |  | proprietary | — | đọc tài liệu 2026-11-23 | 03 | Executor (vd Sonnet) tự gọi advisor mạnh hơn (vd Opus) ở điểm quyết định; |
| [Claude Code Agent Teams](../../03-agentic-patterns-loops/README.md#ch-claude-code-agent-teams) |  | proprietary | — | đọc tài liệu 2026-11-23 | 03 | Experimental (CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1): lead + teammate là phiên Claude Code riêng, context riêng, nhắn tin theo tên (mailbox ~/.claude/teams), task list… |
