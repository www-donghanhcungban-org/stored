"""Dòng lệnh: python -m stored_kb {search,show,compare,checklist,groups,categories}."""

from __future__ import annotations

import argparse
import json
import sys

from .core import load


def _line(it) -> str:
    r = it.raw
    return f"{r['score']:>2}  {r['id']:<34} {r['category']:<20} {r['name']}  [{r['license'] or '—'}]"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        prog="stored_kb",
        description="Tra kho áp dụng (hồ sơ từ 6 điểm trong kho stored).",
    )
    ap.add_argument("--json", action="store_true", help="in JSON thay vì văn bản")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="tìm theo từ khóa/tác vụ và lọc")
    s.add_argument("query", nargs="*")
    s.add_argument("--group", action="append")
    s.add_argument("--category", action="append")
    s.add_argument("--min-score", type=int, default=6)
    s.add_argument("--reuse", choices=["permissive", "open", "any"], default="any")
    s.add_argument(
        "--min-evidence", type=int, default=0, help="3 = đã đọc mã, 4 = đã chạy kiểm"
    )
    s.add_argument("--exclude-flagged", action="store_true")
    s.add_argument("--limit", type=int, default=20)
    sh = sub.add_parser("show", help="chi tiết một hồ sơ")
    sh.add_argument("id")
    c = sub.add_parser("compare", help="so sánh nhiều hồ sơ")
    c.add_argument("ids", nargs="+")
    k = sub.add_parser("checklist", help="việc cần làm trước khi áp dụng")
    k.add_argument("id")
    sub.add_parser("groups")
    cat = sub.add_parser("categories")
    cat.add_argument("--group")
    a = ap.parse_args(argv)
    lib = load()
    try:
        if a.cmd == "search":
            res = lib.search(
                " ".join(a.query),
                group=a.group,
                category=a.category,
                min_score=a.min_score,
                reuse=a.reuse,
                min_evidence=a.min_evidence,
                exclude_flagged=a.exclude_flagged,
                limit=a.limit,
            )
            out = (
                [i.raw for i in res]
                if a.json
                else "\n".join(_line(i) for i in res) or "(không có kết quả)"
            )
        elif a.cmd == "show":
            it = lib.get(a.id)
            out = (
                it.raw if a.json else "\n".join(f"{k}: {v}" for k, v in it.raw.items())
            )
        elif a.cmd == "compare":
            rows = lib.compare(a.ids)
            out = (
                rows
                if a.json
                else "\n\n".join(
                    "\n".join(f"{k}: {v}" for k, v in r.items()) for r in rows
                )
            )
        elif a.cmd == "checklist":
            lst = lib.checklist(a.id)
            out = lst if a.json else "\n".join(f"- {x}" for x in lst)
        elif a.cmd == "groups":
            out = (
                lib.groups()
                if a.json
                else "\n".join(f"{n:>4}  {g}" for g, n in lib.groups().items())
            )
        else:
            cs = lib.categories(a.group)
            out = cs if a.json else "\n".join(f"{n:>4}  {c}" for c, n in cs.items())
    except KeyError as e:
        print(f"lỗi: {e.args[0]}", file=sys.stderr)
        return 2
    print(json.dumps(out, ensure_ascii=False, indent=2) if a.json else out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
