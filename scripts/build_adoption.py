#!/usr/bin/env python3
"""Sinh kho áp dụng adoption/ từ data/projects.json: chấm điểm 1-10 theo RUBRIC, chỉ giữ hồ sơ từ 6 điểm.

Điểm là chỉ số ưu tiên đọc/áp dụng tính từ dữ liệu ĐÃ có trong catalog (bằng chứng, license, cờ rủi ro, khả năng tích hợp),
không phải đánh giá chất lượng và không thay cho việc agent tự kiểm lại trước khi dùng. --check báo lỗi nếu file đã sinh bị cũ.
"""

import argparse
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_catalog_views import cell, summary  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
THRESHOLD = 6
DATA_PATH = "src/stored_kb/data/adoption.json"
REPO_BLOB = "https://github.com/www-donghanhcungban-org/stored/blob/main/"
RUBRIC_VERSION = "v2"
HEADER = "<!-- File sinh tự động bởi scripts/build_adoption.py; sửa data/projects.json rồi chạy lại. -->\n\n"
LEVEL_VI = {
    "code-read": "đọc mã",
    "docs-read": "đọc tài liệu",
    "checks-run": "đã chạy kiểm",
    "reproduced": "tái lập",
}
LEVEL_PTS = {"reproduced": 4, "checks-run": 4, "code-read": 3, "docs-read": 0}

# Hạng khả năng áp dụng trực tiếp vào dự án của agent: A = skill/harness/giao thức/cổng chất lượng dùng được ngay (2 điểm),
# B = công cụ/thư viện tích hợp được (1 điểm), C = tài liệu tham khảo, miền chuyên biệt hoặc cần việc lớn để áp dụng (0 điểm).
TIER_A = {
    "harness-pack",
    "plugin-marketplace",
    "reasoning-skill",
    "context-optimization",
    "agent-memory",
    "spec-driven",
    "code-review",
    "pattern-loop",
    "quality-gate",
    "policy-as-code",
    "protocol",
    "sandbox",
    "browser-agent",
    "codebase-knowledge",
    "eval-observability",
    "security",
    "design-skill",
    "prompt",
    "coding-agent",
    "agent-framework",
    "llm-gateway",
    "workflow-automation",
    "durable-execution",
}
TIER_C = {
    "learning",
    "awesome-list",
    "vietnam",
    "own-repo",
    "cad-bim",
    "geospatial",
    "simulation",
    "quality-mgmt",
    "manufacturing",
    "desktop-utility",
    "reverse-engineering",
    "remote-access",
    "app-launcher",
    "autonomous-agent-history",
    "coding-tool-commercial",
    "design-tool",
    "model-training",
    "product-research",
}

USE_FOR = {
    "coding-agent": "chọn/so sánh agent viết code cho đội",
    "coding-tool-commercial": "tham chiếu công cụ trả phí (không tự host)",
    "agent-framework": "dựng agent/đa agent có điều phối",
    "agent-workspace": "không gian làm việc, giám sát nhiều agent",
    "personal-agent": "trợ lý cá nhân chạy dài",
    "autonomous-agent-history": "bài học lịch sử agent tự trị",
    "pattern-loop": "vòng lặp/mẫu điều phối agent có cổng",
    "reasoning-skill": "skill suy luận, lập kế hoạch",
    "context-optimization": "giảm token, nén ngữ cảnh",
    "agent-memory": "nhớ giữa các phiên/agent",
    "harness-pack": "bộ skill/hook/lệnh cho harness (Claude Code, Codex…)",
    "plugin-marketplace": "phân phối, ghim, thu hồi plugin/skill",
    "protocol": "MCP/A2A/AG-UI và chuẩn tích hợp agent-công cụ",
    "llm-gateway": "cổng/định tuyến/quota nhiều model",
    "prompt": "thư viện và kỹ thuật prompt",
    "browser-agent": "agent điều khiển trình duyệt/máy",
    "sandbox": "cô lập thực thi mã của agent",
    "remote-access": "truy cập từ xa tới môi trường agent",
    "agentic-ui": "giao diện cho agent/generative UI",
    "codebase-knowledge": "hiểu repo lớn, đồ thị mã",
    "spec-driven": "quy trình spec → kế hoạch → mã",
    "code-review": "review mã tự động",
    "workflow-automation": "tự động hóa quy trình, tích hợp dịch vụ",
    "durable-execution": "tác vụ dài, retry, phục hồi",
    "low-code": "nền tảng low-code cho LLM",
    "scheduling": "lập lịch, tác vụ định kỳ",
    "project-management": "quản lý dự án/backlog",
    "eval-observability": "đo, eval và quan sát agent/LLM",
    "security": "bảo mật mã, bí mật, tấn công thử",
    "policy-as-code": "chính sách và phân quyền dưới dạng mã",
    "quality-gate": "cổng chất lượng, lint, kiểm tự động",
    "checklist": "checklist kỹ thuật dùng lại",
    "inference": "chạy model cục bộ/suy luận",
    "rag": "truy hồi tăng cường (RAG)",
    "vector-db": "cơ sở dữ liệu vector",
    "model-training": "huấn luyện/tinh chỉnh model",
    "data-curation": "chuẩn bị, làm sạch dữ liệu",
    "data": "xử lý, phân tích dữ liệu",
    "document-intelligence": "OCR, trích xuất tài liệu",
    "computer-vision": "thị giác máy tính",
    "image-gen": "sinh ảnh",
    "speech": "giọng nói, ASR/TTS",
    "ui-library": "thư viện thành phần giao diện",
    "design-tool": "công cụ thiết kế",
    "design-skill": "skill thiết kế UI/UX cho agent",
    "layout-template": "mẫu bố cục/giao diện",
    "ai-ui-generator": "sinh giao diện bằng AI",
    "animation-library": "thư viện hoạt ảnh",
    "motion-design": "thiết kế chuyển động",
    "video-engine": "dựng video bằng mã",
    "agentic-video": "video do agent tạo",
    "frontend": "xây giao diện web",
    "backend": "dịch vụ phía máy chủ, dữ liệu, danh tính",
    "mobile": "ứng dụng di động",
    "devops": "hạ tầng, CI/CD, phát hành",
    "localization": "đa ngôn ngữ",
    "reverse-engineering": "dịch ngược, phân tích nhị phân",
    "app-launcher": "trình chạy ứng dụng",
    "feature-management": "cờ tính năng, thử nghiệm",
    "product-analytics": "phân tích sản phẩm",
    "product-research": "khám phá sản phẩm",
    "learning": "tài liệu học",
    "awesome-list": "danh sách tuyển chọn để tra cứu",
    "docs": "công cụ tài liệu, trang docs",
    "vietnam": "cộng đồng/tài nguyên tiếng Việt",
    "own-repo": "bài học từ repo của chính chủ dự án",
    "cad-bim": "CAD/BIM, kỹ thuật công trình",
    "geospatial": "dữ liệu không gian địa lý",
    "simulation": "mô phỏng",
    "quality-mgmt": "quản lý chất lượng công nghiệp",
    "manufacturing": "sản xuất",
    "desktop-utility": "tiện ích máy tính cá nhân",
}

INTEGRATION = re.compile(
    r"SKILL\.md|\bMCP\b|\bCLI\b|\bhook\b|plugin|\bSDK\b|\bAPI\b|docker|\bnpm\b|\bpip\b|\bcargo\b",
    re.I,
)
# "GitHub API" trong ghi chú là nơi lấy số sao, không phải bề mặt tích hợp của dự án.
SOURCE_API = re.compile(r"GitHub (search |REST )?API|API (của )?GitHub", re.I)
# Trạng thái bảo trì là trường `maintenance` do người điền; không suy từ câu chữ của ghi chú
# (chữ "deprecated" hay nói về một thành phần cũ, và nhiều câu là phủ định).
MAINTENANCE = {
    "archived": "đã lưu trữ (archived)",
    "unmaintained": "ngừng bảo trì",
}
UNVERIFIED = re.compile(r"chưa xác minh", re.I)

# Giấy phép xét theo phần đứng đầu chuỗi (phần lõi), rồi mới xét điều kiện đi kèm.
PREFIX = re.compile(r"^(the |song giấy phép |giấy phép kép |kép |chủ yếu |mã )", re.I)
PERMISSIVE = re.compile(
    r"^(mit|apache|bsd|isc|unlicense|cc0|0bsd|wtfpl|zlib|bsl-1\.0|boost|postgresql|psf|python-2|sil open font|ofl|"
    r"ms-pl|mulanpsl|blueoak|ncsa|ruby license)\b",
    re.I,
)
COPYLEFT = re.compile(
    r"^((gnu )?(affero |lesser )?general public|gnu |[al]?gpl|mpl|mozilla public|epl|eclipse public|eupl|osl-|afl-|cecill|osmc-pl|"
    r"cc[- ]by(?![- ](nc|nd))|creative commons (attribution|by)(?!.{0,20}(non|nc|nd)))",
    re.I,
)
# Điều khoản phủ lên cả phần lõi: không còn là quyền tái dùng tự do.
WHOLE = re.compile(r"commons clause|chỉ dùng cá nhân|chỉ phi thương mại", re.I)
MIXED = re.compile(
    r"gpl|enterprise|commercial|thương mại|source[- ]available|polyform|busl|bsl-1\.1|business source|sspl|\bfsl|elastic|"
    r"openrail|proprietary|độc quyền|đóng nguồn|\bđóng\b(?! góp)|\bee\b|\bn[cd]\b|riêng|sửa đổi|modified|điều kiện|điều khoản bổ sung|chưa rõ|không có license|"
    r"mpl|model (open source )?license|(?<!specification )community license|license agreement|timescale|tailwind ui|bpmn\.io|©|không phải nguồn mở",
    re.I,
)
# Người dùng được chọn một trong các giấy phép.
CHOICE = re.compile(r"\bhoặc\b|\bOR\b|tu[ỳỷ] chọn|tùy chọn|chọn một")


# Tên, logo là nhãn hiệu: không làm hẹp quyền dùng mã.
BRAND = re.compile(r"(tài sản thương hiệu|tên và logo)[^;,)]*", re.I)


def mixed(lic):
    """Lõi dễ dãi nhưng có phần theo giấy phép khác. Quyền chọn giấy phép chỉ miễn cho chính phần được chọn."""
    lic = BRAND.sub("", PREFIX.sub("", lic.strip()))
    first = re.split(r"[;,(+]", lic, maxsplit=1)[0]
    rest = lic[len(first) :] if CHOICE.search(first) else lic
    return bool(PERMISSIVE.match(lic) and MIXED.search(rest))


def rights(p):
    lic = PREFIX.sub("", (p.get("license") or "").strip())
    if not p.get("open_source") or not lic or WHOLE.search(lic):
        return 0
    if PERMISSIVE.match(lic):
        return 1 if mixed(lic) else 2
    return 1 if COPYLEFT.match(lic) else 0


def flags_of(p, rt):
    """Cờ rủi ro: (khóa, nhãn)."""
    lic = p.get("license") or ""
    out = []
    if p.get("maintenance") in MAINTENANCE:
        out.append((p["maintenance"], MAINTENANCE[p["maintenance"]]))
    if UNVERIFIED.search(f"{p.get('notes') or ''} {lic}"):
        out.append(("unverified", "có điểm ghi (chưa xác minh)"))
    if mixed(lic) or re.search(r"license riêng|giấy phép riêng|license tùy chỉnh", lic, re.I):
        out.append(("own-license", "có phần mang license riêng"))
    if rt == 0 and (
        not lic or re.search(r"không có|chưa thấy|không rõ|chưa rõ", lic, re.I)
    ):
        out.append(("no-license", "không có license rõ"))
    return out


def tier(category):
    return 2 if category in TIER_A else 0 if category in TIER_C else 1


def score(p):
    notes = p.get("notes") or ""
    surface = p.get("integration") or INTEGRATION.search(SOURCE_API.sub("", notes))
    applic = min(3, tier(p["category"]) + bool(surface))
    evidence = LEVEL_PTS.get(p.get("verification_level") or "", 0)
    rt = rights(p)
    flags = flags_of(p, rt)
    risk = 0 if flags else 1
    total = applic + evidence + rt + risk
    caps = []
    if any(k in MAINTENANCE for k, _ in flags) and total > 5:
        total = 5
        caps.append("đã lưu trữ hoặc ngừng bảo trì → tối đa 5")
    if rt == 0 and total > 7:
        total = 7
        caps.append("không có quyền tái dùng rõ → tối đa 7")
    return {
        "score": max(1, min(10, total)),
        "breakdown": {
            "applicability": applic,
            "evidence": evidence,
            "rights": rt,
            "risk": risk,
        },
        "flags": [label for _, label in flags],
        "caps": caps,
    }


def build(root):
    data = json.loads((root / "data/projects.json").read_text(encoding="utf-8"))
    tax = json.loads((root / "data/taxonomy.json").read_text(encoding="utf-8"))
    group_of = {c: g for g, gv in tax["groups"].items() for c in gv["categories"]}
    label = {g: gv["label"] for g, gv in tax["groups"].items()}
    items, dist = [], {}
    for p in data["projects"]:
        s = score(p)
        dist[s["score"]] = dist.get(s["score"], 0) + 1
        if s["score"] < THRESHOLD:
            continue
        items.append(
            {
                "id": p["id"],
                "name": p["name"],
                "repo": p.get("repo"),
                "url": p.get("url"),
                "group": group_of.get(p["category"], "other"),
                "category": p["category"],
                "use_for": USE_FOR.get(p["category"], ""),
                "score": s["score"],
                "breakdown": s["breakdown"],
                "flags": s["flags"],
                "caps": s["caps"],
                "license": p.get("license"),
                "verification_level": p.get("verification_level"),
                "verified_ref": p.get("verified_ref"),
                "last_verified_at": p.get("last_verified_at"),
                "profile": p.get("profile_anchor") or p.get("profile_path"),
                "profile_url": REPO_BLOB
                + (p.get("profile_anchor") or p.get("profile_path")),
                "summary": summary(p, 150),
            }
        )
    items.sort(
        key=lambda i: (-i["score"], i["group"], i["category"], i["name"].lower())
    )
    files = {}
    meta = {
        "rubric_version": RUBRIC_VERSION,
        "threshold": THRESHOLD,
        "source_count": len(data["projects"]),
        "source_snapshot_date": data["meta"]["snapshot_date"],
        "kept": len(items),
        "taxonomy": {g: sorted(gv["categories"]) for g, gv in sorted(tax["groups"].items())},
        "score_distribution": {str(k): dist[k] for k in sorted(dist, reverse=True)},
    }
    files[DATA_PATH] = (
        json.dumps({"meta": meta, "items": items}, ensure_ascii=False, indent=2) + "\n"
    )

    def table(rows, depth):
        out = [
            "| Điểm | Dự án | Dùng cho | License | Bằng chứng | Cờ | Tóm tắt |",
            "|---|---|---|---|---|---|---|",
        ]
        for i in rows:
            name = f"[{cell(i['name'])}]({'../' * depth}{i['profile']})"
            ev = f"{LEVEL_VI.get(i['verification_level'], '—')} {i['last_verified_at'] or ''}".strip()
            out.append(
                f"| {i['score']} | {name} | {cell(i['use_for'])} | {cell(i['license'] or '—')} | {ev} | "
                f"{cell('; '.join(i['flags']) or '—')} | {cell(i['summary'])} |"
            )
        return "\n".join(out) + "\n"

    by_group = {}
    for i in items:
        by_group.setdefault(i["group"], []).append(i)
    for g, rows in by_group.items():
        cats = {}
        for i in rows:
            cats[i["category"]] = cats.get(i["category"], 0) + 1
        body = [
            HEADER
            + f"# Kho áp dụng: {label.get(g, g)} ({len(rows)} hồ sơ, từ {THRESHOLD} điểm)\n",
            "Sắp xếp theo điểm giảm dần. Điểm là chỉ số ưu tiên theo [RUBRIC](../RUBRIC.md), không phải phán quyết chất lượng; "
            "đọc hồ sơ gốc và làm [danh sách kiểm trước khi áp dụng](../README.md#kiểm-trước-khi-áp-dụng) trước khi dùng.\n",
            "Danh mục: "
            + ", ".join(
                f"`{c}` ({n})" for c, n in sorted(cats.items(), key=lambda x: -x[1])
            )
            + "\n",
            table(rows, 2),
        ]
        files[f"adoption/by-group/{g}.md"] = "\n".join(body)

    top = [i for i in items if i["score"] >= 8]
    gl = "\n".join(
        f"| [{label.get(g, g)}](by-group/{g}.md) | {len(r)} | {sum(1 for i in r if i['score'] >= 8)} |"
        for g, r in sorted(by_group.items(), key=lambda x: -len(x[1]))
    )
    dl = "\n".join(f"| {k} | {dist[k]} |" for k in sorted(dist, reverse=True))
    total = len(data["projects"])
    files["adoption/README.md"] = (
        HEADER
        + f"""# Kho áp dụng: hồ sơ đáng mang sang dự án (từ {THRESHOLD} điểm)

Lớp chắt lọc trên [catalog](../catalog/README.md): chấm {total} hồ sơ theo thang 1-10 ([RUBRIC](RUBRIC.md)), **chỉ giữ {len(items)} hồ sơ từ {THRESHOLD} điểm** (trong đó {len(top)} hồ sơ từ 8 điểm). Dành cho agent đang cần tìm skill, công cụ, giao thức hay mẫu để áp dụng vào dự án của mình. Đọc kèm [PLAYBOOK.md](../PLAYBOOK.md) (mục đã viết cách áp dụng chi tiết) và [GUIDES.md](../GUIDES.md).

Điểm tính tự động từ dữ liệu đã kiểm trong catalog (khả năng áp dụng, mức bằng chứng, quyền tái dùng, cờ rủi ro), không đọc lại mã nguồn. Hồ sơ dưới {THRESHOLD} điểm không bị loại khỏi catalog; chúng chỉ không nằm trong lớp này. Chỉ số này **không phải phán quyết chất lượng**: nó có thể xếp thấp một công cụ tốt nhưng mới chỉ đọc tài liệu, hoặc xếp cao một công cụ chưa hợp bối cảnh của bạn.

## Cách agent dùng

1. Dùng thư viện Python [`stored_kb`](../README.md#thư-viện-stored_kb) (`python -m stored_kb search "tác vụ"`) hoặc lọc trực tiếp `src/stored_kb/data/adoption.json` theo `group`, `category` hoặc `use_for` khớp tác vụ; sắp theo `score`. Mỗi mục có `profile` dẫn về hồ sơ gốc (bằng chứng, giới hạn, phương án thay thế) và `verified_ref` để ghim đúng bản đã đọc.
2. Chọn 2-3 ứng viên cùng loại, đọc hồ sơ gốc, so sánh theo bối cảnh dự án của bạn (stack, license, dữ liệu rời máy).
3. Làm danh sách kiểm bên dưới, thử ở phạm vi nhỏ và có đường gỡ.
4. Gặp sai lệch so với hồ sơ (bản mới, license đổi, mô tả không khớp): ghi nhận theo [CONTRIBUTING.md](../CONTRIBUTING.md) thay vì sửa lặng lẽ.

## Kiểm trước khi áp dụng

- Ghim phiên bản (tag/SHA); so với `verified_ref` của hồ sơ để biết mã đã đổi bao nhiêu kể từ lần đọc.
- Đọc LICENSE thật. Cột `rights` trong dữ liệu chỉ là phân loại thô theo chuỗi license của hồ sơ; code, model, dữ liệu, font có thể khác nhau.
- Ghi lại dữ liệu rời máy (telemetry, API bên thứ ba) và quyền tool/hook mà mục đó đòi.
- Với skill/plugin/hook: cài ở phạm vi dự án, chạy trong sandbox hoặc nhánh riêng, có phép đo trước/sau và đường gỡ.
- Điểm `evidence` bằng 0 nghĩa là mới đọc tài liệu: coi các tuyên bố hiệu năng là chưa kiểm.

## Phân bố

| Nhóm | Từ {THRESHOLD} điểm | Từ 8 điểm |
|---|---|---|
{gl}

| Điểm | Số hồ sơ (toàn catalog) |
|---|---|
{dl}

Xem [TOP.md](TOP.md) cho các mục từ 8 điểm. Dữ liệu máy đọc: [adoption.json](../src/stored_kb/data/adoption.json); thư viện truy vấn: [stored_kb](../README.md#thư-viện-stored_kb).
"""
    )
    files["adoption/TOP.md"] = (
        HEADER
        + f"# Kho áp dụng: {len(top)} hồ sơ từ 8 điểm\n\nSắp xếp theo điểm giảm dần. Xem [RUBRIC](RUBRIC.md) để hiểu điểm và giới hạn của nó.\n\n"
        + table(top, 1)
    )
    files["adoption/RUBRIC.md"] = (
        HEADER
        + f"""# Thang điểm {RUBRIC_VERSION}: 1-10, giữ từ {THRESHOLD}

Điểm = **khả năng áp dụng** (0-3) + **bằng chứng** (0-4) + **quyền tái dùng** (0-2) + **không có cờ rủi ro** (0-1), rồi áp trần. Tất cả đọc từ trường có sẵn của `data/projects.json`; tính lại bằng `python3 -I scripts/build_adoption.py`.

| Tiêu chí | Điểm | Cách tính |
|---|---|---|
| Khả năng áp dụng | 0-3 | Hạng danh mục: A = 2 (skill, harness, giao thức, cổng chất lượng, bộ nhớ, sandbox, eval, bảo mật, agent, quy trình), B = 1 (công cụ/thư viện tích hợp được), C = 0 (tài liệu học, danh sách tuyển chọn, miền chuyên biệt, công cụ đóng, huấn luyện model). Cộng 1 nếu trường `integration` hoặc ghi chú nêu bề mặt tích hợp (SKILL.md, MCP, CLI, hook, plugin, SDK, API, docker, npm, pip); chữ “GitHub API” ghi nguồn số sao không tính. Tối đa 3 |
| Bằng chứng | 0-4 | `docs-read` 0 (mới đọc tài liệu, chưa đủ để áp dụng), `code-read` 3, `checks-run`/`reproduced` 4 |
| Quyền tái dùng | 0-2 | Xét phần lõi đứng đầu chuỗi license: dễ dãi (MIT, Apache, BSD, ISC, CC0, Unlicense…) hoặc được chọn một giấy phép dễ dãi 2; copyleft, hay lõi dễ dãi nhưng có thư mục hoặc phần theo giấy phép khác (enterprise, thương mại, GPL, model, bị sửa đổi) 1; không license, độc quyền, phi thương mại, source-available 0 |
| Không có cờ rủi ro | 0-1 | 1 nếu không có cờ nào: trường `maintenance` là `archived` hoặc `unmaintained`, ghi chú hoặc license có "(chưa xác minh)", lõi dễ dãi nhưng có phần theo giấy phép khác, không có license rõ |

**Trần:** hồ sơ đã lưu trữ hoặc ngừng bảo trì tối đa 5; không có quyền tái dùng rõ (0 điểm quyền) tối đa 7. Mọi điểm nằm trong khoảng 1-10.

**Giới hạn đã biết**

- Hồ sơ chỉ `docs-read` tối đa 6 điểm (cần hạng A, có bề mặt tích hợp, license dễ dãi, không cờ rủi ro); điểm 10 đòi hỏi bằng chứng đã chạy kiểm (hiện gần như chưa có). Muốn nâng một mục: đọc mã và ghi `code-read` theo [CONTRIBUTING.md](../CONTRIBUTING.md).
- Số sao không được tính (catalog ghi rõ sao không đại diện chất lượng).
- Hồ sơ cũ mới ở mức `docs-read` có điểm bằng chứng thấp hơn mã đã đọc; đọc mã thêm sẽ nâng điểm, đây là chủ ý để ưu tiên việc đọc lại.
- Hạng danh mục là xấp xỉ: một công cụ hạng C có thể rất hợp một dự án cụ thể. Tra catalog đầy đủ khi tác vụ của bạn không có trong lớp này.
- `maintenance` lấy từ trạng thái archived của GitHub ở ngày `meta.maintenance_checked_at` và từ câu của chính tác giả; repo ngừng sau ngày đó hoặc ngừng mà không nói thì chưa có cờ.
- Bề mặt tích hợp ưu tiên trường `integration`; hồ sơ chưa có trường thì dò chữ trong ghi chú, nên vài mục được cộng nhầm vì ghi chú nhắc tên tệp như `Cargo.toml`. Mọi hồ sơ từ 5 điểm mà ghi chú không nhắc bề mặt nào đã được đọc README để điền trường (27/12/2026).
- Chuỗi license và ghi chú là văn bản tự do; phân loại bằng mẫu chuỗi có thể sai ở ca lạ. Sai lệch thì sửa hồ sơ gốc, không sửa điểm bằng tay.
"""
    )
    return files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=ROOT)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    root = args.root.resolve()
    files = build(root)
    out = root / "adoption"
    if args.check:
        bad = []
        for rel, text in files.items():
            f = root / rel
            if not f.exists() or f.read_text(encoding="utf-8") != text:
                bad.append(rel)
        if out.exists():
            bad += [
                str(f.relative_to(root))
                for f in out.rglob("*")
                if f.is_file() and str(f.relative_to(root)) not in files
            ]
        if bad:
            print(
                "LỖI: adoption/ cũ hoặc thừa file: "
                + ", ".join(bad[:10])
                + ("…" if len(bad) > 10 else "")
            )
            return 1
        print(f"OK: adoption/ khớp dữ liệu ({len(files)} file).")
        return 0
    removed = 0
    if out.exists():
        for f in out.rglob("*"):
            if f.is_file() and str(f.relative_to(root)) not in files:
                f.unlink()
                removed += 1
    for rel, text in files.items():
        f = root / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text, encoding="utf-8")
    print(f"Đã ghi {len(files)} file, xóa {removed} file thừa.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
