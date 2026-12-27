#!/usr/bin/env python3
"""Kiểm và sinh lớp exemplars/ (mẫu hay, đẹp, nổi tiếng làm tham khảo cho agent) từ data/exemplars.json.

Nguồn sự thật là data/exemplars.json (viết tay, có bằng chứng). Script kiểm lược đồ và điểm, rồi sinh exemplars/*.md và bản
đóng gói src/stored_kb/data/exemplars.json cho thư viện. --check báo lỗi nếu dữ liệu sai lược đồ hoặc file đã sinh bị cũ.
"""

import argparse
from datetime import date
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SRC = "data/exemplars.json"
PKG = "src/stored_kb/data/exemplars.json"
THRESHOLD = 6
# Riêng loại `site`: repo không có LICENSE (rights 0) vẫn nhận từ 5 điểm làm mẫu
# "chỉ tham khảo bố cục"; mẫu đó bắt buộc ghi rõ trong `avoid` là không sao chép mã/asset.
THRESHOLD_REF = 5
TYPES = {
    "ui": (
        "Giao diện và hệ thiết kế",
        "hệ thiết kế, bộ thành phần và mẫu giao diện để agent dựng UI nhất quán",
    ),
    "prompt": (
        "Chỉ dẫn, skill và prompt cho agent",
        "AGENTS.md, SKILL.md và bộ chỉ dẫn viết tốt để agent học cách viết chỉ dẫn",
    ),
    "code": (
        "Mã và kiến trúc dự án",
        "repo khởi tạo, template và dự án mẫu có cấu trúc, cấu hình, test, CI chuẩn",
    ),
    "motion": (
        "Chuyển động, hoạt ảnh và video",
        "thư viện, preset và template chuyển động/video bằng mã có nguyên tắc rõ",
    ),
    "docs": (
        "Tài liệu và quy ước viết",
        "tài liệu, README, changelog, quy ước commit và khung viết để agent viết tài liệu tốt",
    ),
    "api": (
        "Thiết kế và đặc tả API",
        "hướng dẫn thiết kế API, đặc tả và bộ kiểm lint để agent thiết kế API nhất quán",
    ),
    "ops": (
        "CI/CD, phát hành và hạ tầng",
        "workflow CI, cấu hình phát hành, hạ tầng như mã và công cụ vận hành mẫu mực",
    ),
    "test": (
        "Chiến lược và mã kiểm thử",
        "khung test, bộ test và hướng dẫn kiểm thử để agent viết test có giá trị",
    ),
    "data": (
        "Dữ liệu, ML và biểu đồ",
        "mã dữ liệu, học máy và trực quan hoá viết gọn, đọc được, có thể học theo",
    ),
    "security": (
        "Bảo mật và chuỗi cung ứng",
        "hướng dẫn, tiêu chuẩn và công cụ bảo mật để agent viết và rà mã an toàn",
    ),
    "a11y": (
        "Khả năng truy cập",
        "mẫu ARIA, công cụ kiểm a11y và tài liệu để agent dựng giao diện truy cập được",
    ),
    "cli": (
        "Dòng lệnh và giao diện terminal",
        "nguyên tắc và mã mẫu cho công cụ dòng lệnh, TUI có trải nghiệm tốt",
    ),
    "db": (
        "Cơ sở dữ liệu và migration",
        "công cụ schema, migration, truy vấn có kiểu và quy ước làm việc với CSDL",
    ),
    "mobile": (
        "Ứng dụng di động",
        "dự án mẫu và kiến trúc cho Android, iOS, Flutter, React Native",
    ),
    "game": (
        "Trò chơi và engine",
        "dự án mẫu, kiến trúc ECS và ví dụ cho phát triển game",
    ),
    "obs": (
        "Quan sát hệ thống và i18n",
        "telemetry, quy ước đặt tên metric/trace, đa ngôn ngữ và email có khuôn rõ",
    ),
    "edu": (
        "Học tập và giáo trình",
        "giáo trình, bài tập thực hành có cấu trúc để agent dựng tài liệu học",
    ),
    "site": (
        "Website theo ngành",
        "website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng",
    ),
}
# Ngành của loại `site` (khóa `industry`): mỗi ngành sinh một file exemplars/site-<ngành>.md.
INDUSTRIES = {
    "fnb": "Ăn uống, nhà hàng, quán cà phê",
    "health": "Y tế, phòng khám, nha khoa",
    "edu": "Giáo dục, trường học, khoá học",
    "english": "Trung tâm tiếng Anh, ngoại ngữ",
    "realestate": "Bất động sản",
    "interior": "Nội thất, kiến trúc, xây dựng",
    "finance": "Luật, tài chính, ngân hàng, bảo hiểm",
    "ecom": "Thương mại điện tử, bán lẻ",
    "fashion": "Thời trang",
    "showcase": "Trưng bày sản phẩm",
    "company": "Giới thiệu công ty, doanh nghiệp",
    "travel": "Du lịch, khách sạn, lưu trú",
    "saas": "SaaS, startup, landing sản phẩm",
    "creative": "Portfolio, agency, nhiếp ảnh, thiết kế",
    "nonprofit": "Phi lợi nhuận, tổ chức, cộng đồng",
    "events": "Sự kiện, hội nghị, giải trí",
    "media": "Tin tức, blog, tạp chí, podcast",
    "gov": "Chính phủ, dịch vụ công",
    "religion": "Tôn giáo, đức tin",
    "sport": "Thể thao, fitness",
    "music": "Âm nhạc, nghệ sĩ",
    "game": "Trò chơi, esports",
    "agri": "Nông nghiệp, môi trường, năng lượng sạch",
    "logistics": "Vận tải, logistics, ô tô",
    "industry": "Sản xuất, công nghiệp, B2B",
    "beauty": "Làm đẹp, spa, salon, mỹ phẩm",
    "pets": "Thú cưng, thú y",
    "wedding": "Cưới hỏi, sự kiện cá nhân",
    "jobs": "Tuyển dụng, việc làm, CV",
    "science": "Khoa học, nghiên cứu, dược",
    "devdocs": "Tài liệu lập trình, dev tools, AI",
    "crypto": "Tiền mã hoá, web3",
    "culture": "Văn hoá, bảo tàng, thư viện",
    "local": "Dịch vụ địa phương, doanh nghiệp nhỏ",
    "marketplace": "Sàn giao dịch, đặt lịch, cộng đồng",
}
PARTS = {"fame": 3, "quality": 3, "transfer": 2, "rights": 2}
STR_KEYS = [
    "id",
    "type",
    "name",
    "url",
    "exemplar_of",
    "apply",
    "avoid",
    "license",
    "stars_date",
    "verification_level",
]
LEVEL_VI = {"code-read": "đọc mã", "docs-read": "đọc tài liệu"}
BAD_CHARS = re.compile("[\u202a-\u202e\u2066-\u2069\u200b-\u200f\ufeff]")
HEADER = "<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->\n\n"


def score(e):
    return sum(e["score_parts"][k] for k in PARTS)


def validate(data, catalog_ids):
    errs, seen = [], set()
    items = data.get("items")
    if not isinstance(items, list) or not items:
        return ["items phải là mảng không rỗng"]
    for n, e in enumerate(items):
        w = f"items[{n}] ({e.get('id', '?') if isinstance(e, dict) else '?'})"
        if not isinstance(e, dict):
            errs.append(f"{w}: không phải object")
            continue
        for k in STR_KEYS:
            if not isinstance(e.get(k), str) or not e[k].strip():
                errs.append(f"{w}: thiếu hoặc rỗng '{k}'")
        if e.get("id") in seen:
            errs.append(f"{w}: id trùng")
        seen.add(e.get("id"))
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(e.get("id", ""))):
            errs.append(f"{w}: id phải là slug chữ thường gạch ngang")
        if e.get("type") not in TYPES:
            errs.append(f"{w}: type phải thuộc {sorted(TYPES)}")
        if e.get("type") == "site":
            if e.get("industry") not in INDUSTRIES:
                errs.append(f"{w}: type site cần industry thuộc {sorted(INDUSTRIES)}")
        elif "industry" in e:
            errs.append(f"{w}: industry chỉ dùng cho type site")
        if e.get("verification_level") not in LEVEL_VI:
            errs.append(f"{w}: verification_level phải là code-read hoặc docs-read")
        if not str(e.get("url", "")).startswith("https://"):
            errs.append(f"{w}: url phải bắt đầu bằng https://")
        for k, lo, hi in (("why_good", 2, 5), ("learn", 2, 5)):
            v = e.get(k)
            if (
                not isinstance(v, list)
                or not lo <= len(v) <= hi
                or not all(isinstance(x, str) and x.strip() for x in v)
            ):
                errs.append(f"{w}: '{k}' phải là {lo}-{hi} chuỗi không rỗng")
        if not isinstance(e.get("files_read"), list) or not e["files_read"]:
            errs.append(f"{w}: files_read không được rỗng")
        srcs = e.get("sources")
        if (
            not isinstance(srcs, list)
            or not srcs
            or not all(isinstance(x, str) and x.startswith("https://") for x in srcs)
        ):
            errs.append(f"{w}: sources phải là mảng URL https")
        if type(e.get("stars")) is not int or e["stars"] < 0:
            errs.append(f"{w}: stars phải là số nguyên không âm")
        if not iso_date(e.get("stars_date")):
            errs.append(f"{w}: stars_date phải là ngày ISO")
        if e.get("repo") is not None:
            if not re.fullmatch(r"[\w.-]+/[\w.-]+", str(e["repo"])):
                errs.append(f"{w}: repo phải dạng owner/name hoặc null")
            if not re.fullmatch(r"[0-9a-f]{40}", str(e.get("verified_ref") or "")):
                errs.append(f"{w}: repo GitHub cần verified_ref 40 ký tự hex")
            goc = f"https://github.com/{e['repo']}/blob/{e.get('verified_ref')}/"
            for s in srcs if isinstance(srcs, list) else []:
                if not str(s).lower().startswith(goc.lower()):
                    errs.append(f"{w}: nguồn phải là tệp ghim đúng repo và verified_ref: {s}")
            moc = re.search(r"/(?:blob|tree)/([^/]+)", str(e.get("url", "")))
            if moc and moc[1] != e.get("verified_ref"):
                errs.append(f"{w}: url trỏ vào tệp thì phải ghim verified_ref: {e['url']}")
        cid = e.get("catalog_id")
        if cid is not None and cid not in catalog_ids:
            errs.append(f"{w}: catalog_id '{cid}' không có trong data/projects.json")
        sp = e.get("score_parts")
        if not isinstance(sp, dict) or set(sp) != set(PARTS):
            errs.append(f"{w}: score_parts phải có đúng khóa {sorted(PARTS)}")
        else:
            for k, hi in PARTS.items():
                if not isinstance(sp[k], int) or not 0 <= sp[k] <= hi:
                    errs.append(f"{w}: score_parts.{k} phải là số nguyên 0-{hi}")
            if not errs or all(not x.startswith(w) for x in errs):
                if e["verification_level"] == "docs-read" and sp["quality"] > 1:
                    errs.append(f"{w}: docs-read thì quality tối đa 1")
                if (
                    e["verification_level"] == "code-read"
                    and sp["quality"] == 3
                    and len(e["files_read"]) < 3
                ):
                    errs.append(f"{w}: quality 3 cần đọc ít nhất 3 file")
                ref_only = e.get("type") == "site" and sp["rights"] == 0
                thr = THRESHOLD_REF if ref_only else THRESHOLD
                if score(e) < thr:
                    errs.append(f"{w}: tổng điểm {score(e)} dưới ngưỡng {thr}")
                if ref_only and "sao chép" not in e.get("avoid", ""):
                    errs.append(
                        f"{w}: mẫu site không có quyền dùng (rights 0) phải ghi trong avoid là không sao chép"
                    )
        blob = json.dumps(e, ensure_ascii=False)
        if BAD_CHARS.search(blob):
            errs.append(f"{w}: chứa ký tự điều khiển/ẩn Unicode")
    return errs


def iso_date(value):
    try:
        return date.fromisoformat(value).isoformat() == value
    except (TypeError, ValueError):
        return False


def esc(text):
    """Thoát _ và * ngoài đoạn `mã` để Markdown không hiểu nhầm là nhấn mạnh."""
    parts = str(text).split("`")
    for i in range(0, len(parts), 2):
        parts[i] = (
            parts[i].replace("\\", "\\\\").replace("_", "\\_").replace("*", "\\*")
        )
    return "`".join(parts)


def cell(text):
    return (
        str(text)
        .replace("\\", "\\\\")
        .replace("*", "\\*")
        .replace("|", "\\|")
        .replace("\n", " ")
        .strip()
    )


def source_link(url, e):
    """Liên kết tới tệp gốc ở đúng commit đã đọc; nhãn là đường dẫn trong repo."""
    label = url.split(f"/blob/{e.get('verified_ref')}/", 1)[-1]
    label = re.sub(r"^https://", "", label).replace("[", "\\[").replace("]", "\\]")
    return f"[{esc(label)}](<{url}>)"


def render(data, catalog_pf):
    items = sorted(
        data["items"], key=lambda e: (-score(e), -e["stars"], e["name"].lower())
    )
    groups = []  # (khóa file, tiêu đề, mô tả, mẫu)
    for t, (title, desc) in TYPES.items():
        if t == "site":
            for ind, iname in INDUSTRIES.items():
                rows = [
                    e for e in items if e["type"] == "site" and e["industry"] == ind
                ]
                groups.append((f"site-{ind}", f"Website ngành {iname}", desc, rows))
        else:
            groups.append((t, title, desc, [e for e in items if e["type"] == t]))
    out = {}
    pkg = {
        "meta": {
            "threshold": THRESHOLD,
            "threshold_ref": THRESHOLD_REF,
            "count": len(items),
            "as_of": data["meta"]["as_of"],
        },
        "items": [dict(e, score=score(e)) for e in items],
    }
    out[PKG] = json.dumps(pkg, ensure_ascii=False, indent=2) + "\n"
    for t, title, desc, rows in groups:
        if not rows:
            continue
        lines = [
            HEADER + f"# Mẫu tham khảo: {title} ({len(rows)} mẫu)\n",
            f"Mẫu {desc}. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; "
            "đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.\n",
        ]
        for e in rows:
            link = catalog_pf.get(e.get("catalog_id") or "")
            sp = e["score_parts"]
            lines.append(f"## {e['name']} ({score(e)}/10)\n")
            lines.append(f"**Là khuôn chuẩn cho:** {esc(e['exemplar_of'])}\n")
            meta = [f"[liên kết]({e['url']})"]
            if e.get("repo"):
                meta.append(f"`{e['repo']}`")
            meta.append(f"license: {e['license']}")
            meta.append(f"★ {e['stars']:,}".replace(",", ".") + f" ({e['stars_date']})")
            meta.append(
                f"{LEVEL_VI[e['verification_level']]}"
                + (f" tại `{e['verified_ref'][:8]}`" if e.get("verified_ref") else "")
            )
            lines.append(" · ".join(meta) + "\n")
            if link:
                lines.append(
                    f"Hồ sơ đầy đủ trong kho: [{e['catalog_id']}](../{link}).\n"
                )
            lines.append("**Vì sao hay:**\n")
            lines += [f"- {esc(x)}" for x in e["why_good"]]
            lines.append("\n**Học được:**\n")
            lines += [f"- {esc(x)}" for x in e["learn"]]
            lines.append(f"\n**Cách áp dụng:** {esc(e['apply'])}\n")
            lines.append(f"**Tránh/giới hạn:** {esc(e['avoid'])}\n")
            lines.append(
                f"Điểm: nổi tiếng {sp['fame']}/3 · chất lượng {sp['quality']}/3 · áp dụng được {sp['transfer']}/2 · quyền dùng {sp['rights']}/2. "
                f"Đã đọc: {', '.join('`' + f + '`' for f in e['files_read'])}.\n"
            )
            lines.append(
                f"Nguồn ghim: {', '.join(source_link(s, e) for s in e['sources'])}.\n"
            )
        out[f"exemplars/{t}.md"] = "\n".join(lines)
    rows = "\n".join(
        f"| [{title}]({t}.md) | {len(r)} | {', '.join(cell(e['name']) for e in r[:4])} |"
        for t, title, _desc, r in groups
        if r
    )
    out["exemplars/README.md"] = (
        HEADER
        + f"""# Mẫu tham khảo: hay, đẹp, nổi tiếng

{len(items)} mẫu cụ thể để agent nhìn vào, học cách làm rồi áp dụng vào dự án của mình (khác với [adoption/](../adoption/README.md): đó là công cụ nên dùng, đây là khuôn nên bắt chước). Mỗi mẫu ghi vì sao hay (có bằng chứng từ file đã đọc), học được gì, cách áp dụng, và điều không được sao chép. Tra bằng thư viện: `stored-kb exemplars --type ui` hoặc `load().exemplars(type="ui")`.

| Loại | Số mẫu | Một số mẫu đầu |
|---|---|---|
{rows}

## Tiêu chí và điểm

Điểm 0-10 = **nổi tiếng** (0-3: sao và mức dùng; chỉ là chỉ báo) + **chất lượng đáng học** (0-3: đã đọc file thấy cách làm chặt chẽ; mục chỉ đọc tài liệu tối đa 1; 3 điểm cần đọc từ 3 file) + **áp dụng được** (0-2) + **quyền dùng** (0-2: license dễ dãi 2, có điều kiện 1, không 0). Chỉ giữ mẫu từ {THRESHOLD} điểm. Ngoại lệ riêng cho **website theo ngành**: repo không có LICENSE (quyền dùng 0) vẫn nhận từ {THRESHOLD_REF} điểm làm mẫu *chỉ tham khảo bố cục*, và mục **Tránh/giới hạn** của mẫu đó luôn ghi là không sao chép mã, nội dung hay asset (không có LICENSE nghĩa là mặc định mọi quyền được giữ). Lọc bằng `reuse="open"` hoặc `reuse="permissive"` trong thư viện để bỏ các mẫu này.

## Cách agent dùng

1. Chọn loại mẫu khớp việc, đọc phần **Học được** và **Cách áp dụng**, rồi mở liên kết ghim commit để xem file gốc.
2. Bắt chước quy tắc và cấu trúc, không chép nội dung: đọc mục **Tránh/giới hạn** về license, nhãn hiệu, asset trước khi dùng.
3. Kiểm phiên bản hiện tại của mẫu (đã đổi gì kể từ commit ghi ở đây) trước khi dựa vào chi tiết.

Dữ liệu nguồn: `data/exemplars.json`; kiểm bằng `python3 -I scripts/build_exemplars.py --check`.
"""
    )
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=ROOT)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    root = args.root.resolve()
    data = json.loads((root / SRC).read_text(encoding="utf-8"))
    cat = json.loads((root / "data/projects.json").read_text(encoding="utf-8"))[
        "projects"
    ]
    catalog_pf = {p["id"]: (p.get("profile_anchor") or p["profile_path"]) for p in cat}
    errs = validate(data, set(catalog_pf))
    if errs:
        print("LỖI exemplars:\n- " + "\n- ".join(errs))
        return 1
    files = render(data, catalog_pf)
    out = root / "exemplars"
    if args.check:
        bad = [
            rel
            for rel, text in files.items()
            if not (root / rel).exists()
            or (root / rel).read_text(encoding="utf-8") != text
        ]
        if out.exists():
            bad += [
                str(f.relative_to(root))
                for f in out.rglob("*")
                if f.is_file() and str(f.relative_to(root)) not in files
            ]
        if bad:
            print("LỖI: exemplars/ cũ hoặc thừa file: " + ", ".join(bad))
            return 1
        print(
            f"OK: {len(data['items'])} mẫu hợp lệ, exemplars/ khớp dữ liệu ({len(files)} file)."
        )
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
