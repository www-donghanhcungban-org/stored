#!/usr/bin/env python3
"""Kiểm liên kết nội bộ và neo trong mọi tệp .md của kho: python3 -I scripts/check_links.py

Không gọi mạng. Bỏ qua .xtemplates/ và .claude/ (bản cài của khung, sửa ở nguồn). Liên kết tới
chính kho trên GitHub (nhánh main) cũng được kiểm theo cây hiện tại.
"""

from __future__ import annotations

import re
import subprocess
import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
KHO = "https://github.com/www-donghanhcungban-org/stored/blob/main/"
KHO_URL = re.compile(r"https://github\.com/www-donghanhcungban-org/stored(?:/(?:blob|tree)/main)?/?(?=$|#)|"
                     r"https://github\.com/www-donghanhcungban-org/stored/(?:blob|tree)/main/", re.I)
BO_QUA = (".xtemplates/", ".claude/")
# Hàng rào đóng được phép dài hơn hàng rào mở.
KHOI = re.compile(r"^[ >]*((`|~)\2{2,})[^\n]*\n.*?^[ >]*\1\2*[ ]*$", re.M | re.S)
LINK = re.compile(
    r"\[(?:[^\[\]]|\[[^\]]*\])*\]\(\s*(?:<([^<>\n]+)>|((?:[^()\s<>]|\([^()\s]*\))+))"
    r"(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^()]*\)))?\s*\)"
)
KHAI = re.compile(r"^ {0,3}\[[^\]^][^\]]*\]:\s*(?:<([^<>\n]+)>|(\S+))", re.M)
HTML = re.compile(r"<(?:a|img|source)\b[^>]*?\s(?:href|src)=(?:\"([^\"]*)\"|'([^']*)')", re.I)


def bo_ma(text: str) -> str:
    """Bỏ khối mã và mã trong dòng, để ví dụ không bị tính là liên kết."""
    return re.sub(r"(`+)(?!`).+?(?<!`)\1(?!`)", "", KHOI.sub("", text))


@lru_cache(maxsize=None)
def neo(tep: Path) -> frozenset[str]:
    """Neo GitHub sinh từ tiêu đề, cộng id và name khai tay."""
    text = tep.read_text(encoding="utf-8")
    ra, dem = set(re.findall(r"<[^>]+\b(?:id|name)=\"([^\"]+)\"", text)), Counter()
    for t in re.findall(r"^#{1,6}\s+(.+?)\s*#*$", KHOI.sub("", text), re.M):
        t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", t)
        t = re.sub(r"<[^>]+>", "", t)
        goc = re.sub(r"[^\w\- ]", "", t.strip().lower()).replace(" ", "-")
        ra.add(f"{goc}-{dem[goc]}" if dem[goc] else goc)
        dem[goc] += 1
    return frozenset(ra)


def dich_den(text: str) -> list[str]:
    """Mọi đích: liên kết trong dòng, khai báo tham chiếu, thẻ a, img, source."""
    return [a or b for mau in (LINK, KHAI, HTML) for a, b in mau.findall(text) if a or b]


def kiem_tep(tep: Path, goc: Path) -> list[str]:
    """Trả về lỗi của một tệp."""
    loi = []
    for u in dich_den(bo_ma(tep.read_text(encoding="utf-8"))):
        kho = KHO_URL.match(u)
        if kho:
            duong, _, n = u[kho.end() :].partition("#")
            dich = goc / unquote(duong)
        elif re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", u):
            continue
        else:
            duong, _, n = u.partition("#")
            dich = tep.parent / unquote(duong) if duong else tep
        ten = tep.relative_to(goc)
        if not dich.exists():
            loi.append(f"{ten}: không có tệp: {u}")
        elif n and dich.suffix == ".md" and unquote(n) not in neo(dich.resolve()):
            loi.append(f"{ten}: không có neo: {u}")
    return loi


def danh_sach(goc: Path) -> list[Path]:
    """Tệp .md đang theo dõi và tệp mới chưa bị ignore."""
    r = subprocess.run(
        ["git", "-C", str(goc), "ls-files", "-z", "-co", "--exclude-standard", "*.md"],
        capture_output=True,
        text=True,
        check=True,
    )
    ten = sorted({t for t in r.stdout.split("\0") if t and not t.startswith(BO_QUA)})
    return [goc / t for t in ten if (goc / t).is_file()]


def main() -> int:
    """Thoát 1 khi có liên kết hỏng, hoặc khi không quét được tệp nào."""
    ds = danh_sach(ROOT)
    loi = [x for t in ds for x in kiem_tep(t, ROOT)]
    print("\n".join(loi) or f"OK: liên kết nội bộ của {len(ds)} tệp Markdown.")
    if not ds:
        print("LỖI: không thấy tệp nào để kiểm")
    return 1 if loi or not ds else 0


if __name__ == "__main__":
    sys.exit(main())
