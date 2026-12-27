# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Các bước chưa được chạy lại trên dự án thật.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills) `80d5f7b` | Toàn bộ skill trong repo | Apache-2.0 | Đọc lỗi trước, một model chấm cho một kiểu lỗi, TPR và TNR, công thức sửa tỷ lệ đạt, dữ liệu giả hai bước, màn xem vết |
| [wshobson/agents](https://github.com/wshobson/agents) `6bd8827` | `eval-harness-first` (cả phần hiệu chỉnh model chấm), `llm-evaluation` | MIT | Điểm theo nhóm, không hạ mức, cổng đỏ khi dữ liệu rỗng hoặc lệch |
| [getsentry/skills](https://github.com/getsentry/skills) `6bc9c0e` | `prompt-optimizer` (SKILL và phần tham khảo) | Apache-2.0 | Vòng sửa, nhật ký thử, một luật một chỗ ở, bảng triệu chứng, phần riêng cho từng model |
| [nidhinjs/prompt-master](https://github.com/nidhinjs/prompt-master) `b9f82f6` | `SKILL.md` và phần tham khảo | MIT | Tối đa ba câu hỏi, không đòi suy nghĩ ẩn, không giả nhiều chuyên gia trong một lượt |
| [microsoft/SkillOpt](https://github.com/microsoft/SkillOpt) `0d4e5f1` | `README`, `docs/guide/training-loop.md`, `skill-document.md`, `docs/sleep/RESULTS.md` (nửa đầu), `evalkit.md` | MIT | Sửa có giới hạn, nhớ bản đã loại, số liệu khi bỏ cổng kiểm, so theo cặp |
| [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) `54511aa` | `README`, skill và phần tham khảo về ca thử | Apache-2.0 | Có và không có skill trên cùng ca, bốn nhóm kích hoạt, giấu đáp án |
| [muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) `0129d83` | `evaluation`, `advanced-evaluation` và phần tham khảo | MIT | Ca hỏng đi cặp ca gần đúng, bản sai có chủ ý, thử độ lệch, không kiểm được khác với đạt |
| [cursor/plugins](https://github.com/cursor/plugins) `3f7f415` | `pstack`, phần đánh giá | MIT, `LICENSE` riêng của plugin | Tên trung tính, bản đối chứng, tính cả lượt hỏng |

Chỗ các nguồn trái nhau và cách chọn:

- Model chấm có cùng họ với model bị chấm được không: evals-skills cho phép, wshobson bắt khác họ. Chọn theo số đo: qua TPR và TNR trên nhãn của người thì dùng, khác họ mà không đo vẫn không dùng.
- Mức cần đạt: evals-skills nhắm 0,9 và tối thiểu 0,8; wshobson 0,85. Script mặc định 0,9 và cho chỉnh, vì mức đúng tùy hậu quả.
- `llm-evaluation` của wshobson liệt kê BLEU, ROUGE, BERTScore và thang điểm; evals-skills bác cả hai cho nội dung sinh ra. Chọn đạt hay hỏng.
- SkillOpt nhận bản mới khi điểm cao hơn, dù chỉ một ca. Skill này đòi hơn ngoài mức dao động, vì bộ ca của người dùng thường chỉ vài chục.
- Khoảng tin cậy: cách bốc lại của evals-skills trộn chung nhãn và coi tỷ lệ máy chấm là chính xác. Script rút riêng TPR, TNR và tỷ lệ chạy thật từ phân phối Beta (Jeffreys), nên khoảng rộng hơn và không co lại khi đo được 30/30.

`scripts/do_giam_khao.py` và bảng số ca mới đúng, mới hỏng do kho tự làm. Phần còn lại từ trang [Prompt, đánh giá và theo dõi AI theo từng loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/06-danh-gia-chi-tiet.md).
