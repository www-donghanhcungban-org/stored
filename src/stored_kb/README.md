# stored-kb

Thư viện Python (chỉ dùng thư viện chuẩn, không mạng) để agent và con người tra **kho áp dụng** của kho `stored`: hồ sơ skill, công cụ, giao thức đã chấm 1-10, chỉ giữ từ 6 điểm. Điểm là chỉ số ưu tiên, không phải phán quyết chất lượng; xem thang điểm ở `adoption/RUBRIC.md` trong kho.

## Cài

```bash
pip install "git+https://github.com/www-donghanhcungban-org/stored.git"
```

Dữ liệu được đóng gói kèm thư viện và đúng với bản kho lúc cài; muốn dữ liệu mới thì cài lại.

## Dùng trong mã

```python
from stored_kb import load

lib = load()
for it in lib.search("memory", group="ai-agents", min_score=8, reuse="permissive", min_evidence=3, limit=5):
    print(it.score, it.id, it.name, it.profile_url)

print(lib.compare(["langgraph", "pydanticai"]))
print(lib.checklist("langgraph"))
```

- `search(query, group=, category=, min_score=6, reuse="any"|"open"|"permissive", min_evidence=0|3|4, exclude_flagged=False, limit=20)`: mọi từ khóa phải khớp; không phân biệt dấu tiếng Việt.
- `get(id)`, `groups()`, `categories(group=None)`, `compare(ids)`, `checklist(id)`.
- Mỗi mục có `score`, `breakdown` (applicability, evidence, rights, risk), `flags`, `license`, `verified_ref`, `profile_url`.

## Dòng lệnh

```bash
python -m stored_kb search "browser agent" --reuse permissive --min-evidence 3
python -m stored_kb show langgraph
python -m stored_kb --json compare langgraph pydanticai
python -m stored_kb checklist langgraph
```

## Giới hạn

- Chỉ chứa hồ sơ từ 6 điểm; hồ sơ thấp hơn vẫn nằm trong catalog của kho.
- `reuse` phân loại thô theo chuỗi license của hồ sơ; vẫn phải đọc LICENSE thật.
- Thư viện không tải, cài hay chạy mã của dự án được liệt kê.
