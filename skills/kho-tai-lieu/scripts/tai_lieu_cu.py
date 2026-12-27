#!/usr/bin/env python3
"""Báo tài liệu cũ hơn mã nó mô tả, dựa vào lịch sử git.

Bảng: mỗi dòng "tài-liệu.md <- mã/một.py, mã/hai/"; dòng bắt đầu bằng # là chú thích.
Kết quả: mới | cũ | không biết. "không biết" không có nghĩa là mới.
Thoát 1 nếu có dòng cũ, 2 nếu chạy sai. Chạy thử: python3 tai_lieu_cu.py --tu-kiem
"""

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path


def git(repo, *lenh):
    """Chạy git, trả (mã thoát, chữ in ra)."""
    r = subprocess.run(["git", "-C", str(repo), *lenh], capture_output=True, text=True)
    return r.returncode, r.stdout.strip()


def ranh_gioi_nong(repo):
    """Tập commit ở ranh giới của clone nông."""
    ma, duong = git(repo, "rev-parse", "--git-path", "shallow")
    tep = Path(repo, duong)
    return (
        set(tep.read_text().split()) if ma == 0 and duong and tep.is_file() else set()
    )


def xet(repo, tai_lieu, ma_nguon):
    """Trả (kết luận, lý do) cho một cặp tài liệu và các đường dẫn mã."""
    _, d = git(repo, "log", "-1", "--format=%H", "--", tai_lieu)
    _, c = git(repo, "log", "-1", "--format=%H", "--", *ma_nguon)
    if not d or not c:
        return "không biết", f"không có commit nào chạm {'tài liệu' if not d else 'mã'}"
    if {d, c} & ranh_gioi_nong(repo):
        return "không biết", "chạm ranh giới clone nông, cần git fetch --unshallow"
    if git(repo, "status", "--porcelain", "--", *ma_nguon)[1]:
        return "cũ", "mã có thay đổi chưa commit"
    if d == c:
        return "mới", "đổi cùng một commit"
    if git(repo, "merge-base", "--is-ancestor", d, c)[0] == 0:
        n = git(repo, "rev-list", "--count", f"{d}..{c}", "--", *ma_nguon)[1]
        return "cũ", f"mã đổi thêm {n} commit sau tài liệu"
    if git(repo, "merge-base", "--is-ancestor", c, d)[0] == 0:
        return "mới", "tài liệu đổi sau mã"
    return "không biết", "hai commit nằm trên hai nhánh rời nhau"


def doc_bang(tep):
    """Đọc bảng ghép, bỏ dòng trống và dòng chú thích."""
    for i, ln in enumerate(Path(tep).read_text(encoding="utf-8").splitlines(), 1):
        if not ln.strip() or ln.startswith("#"):
            continue
        tai_lieu, _, ma = ln.partition("<-")
        ma_nguon = [x.strip() for x in ma.split(",") if x.strip()]
        if not tai_lieu.strip() or not ma_nguon:
            raise ValueError(f"dòng {i} phải có dạng 'tài liệu <- mã'")
        yield tai_lieu.strip(), ma_nguon


def tu_kiem():
    """Dựng repo tạm và kiểm đủ bốn kết luận."""
    with tempfile.TemporaryDirectory() as t:
        goc = Path(t, "goc")
        goc.mkdir()
        git(goc, "init", "-q")

        def ghi(noi_dung, *ten):
            for x in ten:
                Path(goc, x).write_text(noi_dung, encoding="utf-8")
            git(goc, "add", "-A")
            ma, _ = git(
                goc,
                "-c",
                "user.name=t",
                "-c",
                "user.email=t@example.com",
                "-c",
                "commit.gpgsign=false",
                "commit",
                "-qm",
                "x",
            )
            assert ma == 0, "không tạo được commit thử"

        ghi("1", "a.py", "a.md")
        assert xet(goc, "a.md", ["a.py"])[0] == "mới"
        ghi("2", "a.py")
        assert xet(goc, "a.md", ["a.py"])[0] == "cũ"
        ghi("3", "a.md")
        assert xet(goc, "a.md", ["a.py"])[0] == "mới"
        assert xet(goc, "khong-co.md", ["a.py"])[0] == "không biết"
        Path(goc, "a.py").write_text("chưa commit", encoding="utf-8")
        assert xet(goc, "a.md", ["a.py"])[0] == "cũ"
        nong = Path(t, "nong")
        subprocess.run(
            ["git", "clone", "-q", "--depth", "1", goc.as_uri(), str(nong)],
            check=True,
            capture_output=True,
        )
        assert xet(nong, "a.md", ["a.py"])[0] == "không biết"
    print("tự kiểm: đạt")


def main():
    """Điểm vào dòng lệnh."""
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    p.add_argument("bang", nargs="?")
    p.add_argument("--repo", default=".")
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args()
    if a.tu_kiem:
        tu_kiem()
        return 0
    if not a.bang:
        p.error("cần đường dẫn bảng ghép")
    try:
        ds = [(d, *xet(a.repo, d, m)) for d, m in doc_bang(a.bang)]
    except (OSError, ValueError) as e:
        print(f"lỗi: {e}", file=sys.stderr)
        return 2
    for d, kl, ly_do in ds:
        print(f"{kl}\t{d}\t{ly_do}")
    return 1 if any(kl == "cũ" for _, kl, _ in ds) else 0


if __name__ == "__main__":
    raise SystemExit(main())
