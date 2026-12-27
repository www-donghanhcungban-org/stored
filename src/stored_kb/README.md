# stored-kb

Thư viện Python (chỉ dùng thư viện chuẩn, không mạng) để agent và con người tra **kho áp dụng** của kho `stored`: hồ sơ skill, công cụ, giao thức đã chấm 1-10, chỉ giữ từ 6 điểm. Điểm là chỉ số ưu tiên, không phải phán quyết chất lượng; xem thang điểm ở `adoption/RUBRIC.md` trong kho.

## Cài

```bash
pip install "git+https://github.com/www-donghanhcungban-org/stored.git"
```

Dữ liệu được đóng gói kèm thư viện và đúng với bản kho lúc cài; muốn dữ liệu mới thì cài lại.

Thư viện có hai lớp dữ liệu: **hồ sơ nên dùng** (`search`, chấm từ 6 điểm) và **mẫu hay, đẹp, nổi tiếng để bắt chước** (`exemplars`: 17 hạng mục như giao diện, chỉ dẫn/skill cho agent, mã dự án, chuyển động, tài liệu, API, CI/CD, test, dữ liệu, bảo mật, a11y, CLI, CSDL, mobile, game, quan sát, giáo trình, cùng website đẹp theo ngành nghề lọc bằng `industry`; mỗi mẫu có vì sao hay, học được gì, cách áp dụng và điều không được sao chép).

## Dùng trong mã

```python
from stored_kb import load

lib = load()
for it in lib.search("memory", group="ai-agents", min_score=8, reuse="permissive", min_evidence=3, limit=5):
    print(it.score, it.id, it.name, it.profile_url)

print(lib.compare(["langgraph", "pydanticai"]))
print(lib.checklist("langgraph"))

# mẫu để bắt chước; type: ui, prompt, code, motion, docs, api, ops, test, data, security, a11y, cli, db, mobile, game, obs, edu, site
for e in lib.exemplars("spring", type="motion", reuse="permissive"):
    print(e["score"], e["name"], e["learn"][0])
```

- `search(query, group=, category=, min_score=6, reuse="any"|"open"|"permissive", min_evidence=0|3|4, exclude_flagged=False, limit=20)`: mọi từ khóa phải khớp từ đầu từ; ở tên và id thì khớp cuối từ cũng được (từ 3 chữ cái), giữa từ cũng được nhưng xếp sau (từ 4 chữ cái); không phân biệt dấu tiếng Việt.
- `exemplars(query="", type=None, industry=None, min_score=None, reuse="any", limit=20)`: mẫu tham khảo; `min_score=None` là ngưỡng của kho (6, riêng website chỉ tham khảo bố cục là 5) (dict có `why_good`, `learn`, `apply`, `avoid`, `license`, `verified_ref`, `sources`, `score`); `reuse="permissive"` loại mẫu có license riêng hoặc có điều kiện.
- Tên nhóm, danh mục, loại, ngành gõ sai thì báo `ValueError` (CLI thoát mã 2) kèm danh sách tên đúng, không trả danh sách rỗng. Danh mục đúng tên mà chưa có hồ sơ từ 6 điểm thì trả danh sách rỗng.
- `get(id)`, `groups()`, `categories(group=None)`, `compare(ids)`, `checklist(id)`.
- Mỗi mục có `score`, `breakdown` (applicability, evidence, rights, risk), `flags`, `license`, `verified_ref`, `profile_url`.

## Dòng lệnh

```bash
python -m stored_kb search "browser agent" --reuse permissive --min-evidence 3
python -m stored_kb show langgraph
python -m stored_kb --json compare langgraph pydanticai
python -m stored_kb checklist langgraph
python -m stored_kb exemplars --type motion --reuse permissive
python -m stored_kb exemplar react-spring-physics
```

## Giới hạn

- Chỉ chứa hồ sơ từ 6 điểm; hồ sơ thấp hơn vẫn nằm trong catalog của kho.
- `reuse` phân loại thô theo chuỗi license của hồ sơ; vẫn phải đọc LICENSE thật.
- Thư viện không tải, cài hay chạy mã của dự án được liệt kê.
