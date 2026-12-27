# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Script tự viết, có tự kiểm; các bước còn lại chưa chạy trên dự án thật.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [mhfed/vn-law-check](https://github.com/mhfed/vn-law-check) `5f5f74e` | `SKILL.md`, `references/00-triage.md`, `sources/legal-references.md`, sổ xác minh 21/11/2026 | MIT | Cách dẫn luật thận trọng, phân mức trước khi rà, tình trạng văn bản |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) `6232af2` | `docs/ime-composition.md` | MIT | Enter khi đang soạn chữ, mã 229 trên Safari, ca thử tay |
| [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) `773a529` | `huggingface-tokenizers/references/pipeline.md` | MIT | Bước chuẩn hóa của tokenizer có thể xóa dấu |
| [ehmo/platform-design-skills](https://github.com/ehmo/platform-design-skills) `571fd52` | `skills/web`, mục quốc tế hóa | MIT | Định dạng bằng `Intl` thay cho tự ghép chuỗi |

- Định dạng `vi-VN` chạy thử ngày 27/12/2026 trên Node.js, dữ liệu CLDR 48.
- Dạng chuẩn Unicode: [UAX #15](https://www.unicode.org/reports/tr15/).
- Mở lại ngày 27/12/2026: trang thuộc tính trên Công báo của Luật 134/2025, Nghị định 142/2026, Nghị định 333/2026; README của [vietnamese-provinces-database](https://github.com/thanglequoc/vietnamese-provinces-database) (lịch sử phiên bản, đặc khu), [PhoBERT](https://github.com/VinAIResearch/PhoBERT) và [BamiBERT](https://huggingface.co/Qualcomm-AI-Research/BamiBERT) (giấy phép, độ dài ngữ cảnh). Chữ giống "Đ" đối chiếu với tệp luật `unaccent` của PostgreSQL 16.
- Phần tên, địa chỉ, model, giấy phép: trang [sản phẩm cho người Việt](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/16-viet-nam-chi-tiet.md) của kho.
- [jangtrinh/design-os-vietnamese](https://github.com/jangtrinh/design-os-vietnamese) có nhiều luật câu chữ theo ngành, nhưng giấy phép PolyForm Shield cấm làm sản phẩm cạnh tranh. Skill này **không lấy nội dung** từ đó; muốn dùng thì cài thẳng và đọc giấy phép.
- Cách hoạt động của từng bộ gõ, SMS và Excel là hiểu biết chung, chưa đối chiếu nguồn. Thử trên máy thật.
