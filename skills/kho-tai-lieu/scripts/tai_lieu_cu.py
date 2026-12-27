#!/usr/bin/env python3
"""Báo tài liệu cũ hơn mã nó mô tả, dựa vào lịch sử git.

Bảng: mỗi dòng "tài-liệu.md <- mã/một.py, mã/hai/"; dòng bắt đầu bằng # là chú thích.
Kết quả: mới | cũ | không biết. "không biết" không có nghĩa là mới; "mới" chỉ nói tài liệu
được chạm sau mã, không nói nội dung đúng. Commit chỉ dời hoặc đổi tên tài liệu không được tính.
Thoát 1 nếu có dòng cũ, 2 nếu chạy sai. Chỉ có dòng "không biết" vẫn thoát 0: đọc danh sách,
đừng chỉ xem mã thoát. Chạy thử: python3 tai_lieu_cu.py --tu-kiem
"""

import argparse
import contextlib
import io
import os
import subprocess
import sys
import tempfile
from pathlib import Path


def moi_truong():
    """Bỏ GIT_DIR, GIT_INDEX_FILE…: git hook đặt sẵn, để lại thì lệnh chạy nhầm sang repo khác."""
    return {
        k: v
        for k, v in os.environ.items()
        if not k.startswith("GIT_") or k.startswith("GIT_CONFIG")
    }


def git(repo, *lenh):
    """Chạy git, trả (mã thoát, chữ in ra)."""
    r = subprocess.run(
        ["git", "-C", str(repo), *lenh],
        capture_output=True,
        encoding="utf-8",
        errors="surrogateescape",
        env=moi_truong(),
    )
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
    if not Path(repo, tai_lieu).is_file():
        return "không biết", "không có tệp tài liệu ở đường dẫn này, sửa lại bảng"
    # -M100% + AM: bỏ commit chỉ dời hoặc đổi tên y nguyên, vì nội dung không được xem lại;
    # commit vừa dời vừa sửa vẫn được tính.
    loc = ("--follow", "-M100%", "--diff-filter=AM")
    _, d = git(repo, "log", *loc, "-1", "--format=%H", "--", tai_lieu)
    if not d:
        return "không biết", "không có commit nào chạm tài liệu"
    for m in ma_nguon:  # từng đường dẫn: gộp lại thì đường gõ sai bị bỏ qua lặng lẽ
        if not (
            git(repo, "log", "-1", "--format=%H", "--", m)[1]
            or git(repo, "status", "--porcelain", "--", m)[1]
        ):
            return "không biết", f"đường dẫn mã không có trong lịch sử: {m}"
    _, c = git(repo, "log", "-1", "--format=%H", "--", *ma_nguon)
    if {d, c} & ranh_gioi_nong(repo):
        return "không biết", "chạm ranh giới clone nông, cần git fetch --unshallow"
    if git(repo, "status", "--porcelain", "--", *ma_nguon)[1]:
        return "cũ", f"mã có thay đổi chưa commit; tài liệu sửa lần cuối ở {d[:12]}"
    if d != c and git(repo, "merge-base", "--is-ancestor", d, c)[0] == 0:
        n = git(repo, "rev-list", "--count", f"{d}..{c}", "--", *ma_nguon)[1]
        return "cũ", f"mã đổi thêm {n} commit sau tài liệu ({d[:12]})"
    for m in ma_nguon:  # mã đã dời đi thì lần đổi sau của nó không còn được theo dõi
        if not git(repo, "ls-files", "--", m)[1]:
            return "không biết", f"mã không còn ở {m}, sửa lại bảng"
    if d == c:
        return "mới", "đổi cùng một commit"
    if git(repo, "merge-base", "--is-ancestor", c, d)[0] == 0:
        return "mới", "tài liệu đổi sau mã"
    return "không biết", "hai commit nằm trên hai nhánh rời nhau"


def doc_bang(tep):
    """Đọc bảng ghép, bỏ dòng trống và dòng chú thích."""
    for i, ln in enumerate(Path(tep).read_text(encoding="utf-8-sig").splitlines(), 1):
        if not ln.strip() or ln.lstrip().startswith("#"):
            continue
        tai_lieu, _, ma = ln.partition("<-")
        ma_nguon = [x.strip() for x in ma.split(",") if x.strip()]
        if not tai_lieu.strip() or not ma_nguon:
            raise ValueError(f"dòng {i} phải có dạng 'tài liệu <- mã'")
        yield tai_lieu.strip(), ma_nguon


def tu_kiem():
    """Dựng repo tạm và kiểm từng kết luận."""
    with tempfile.TemporaryDirectory() as t:
        goc = Path(t, "goc")
        goc.mkdir()
        git(goc, "init", "-q")

        def ghi(noi_dung, *ten):
            for x in ten:
                Path(goc, x).write_text(noi_dung, encoding="utf-8")
            luu()

        def luu():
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

        # chạy trong git hook: GIT_DIR trỏ repo khác thì không được đọc hay ghi repo đó
        khac, cu = Path(t, "khac"), os.environ.get("GIT_DIR")
        khac.mkdir()
        git(khac, "init", "-q")
        os.environ["GIT_DIR"] = str(khac / ".git")
        try:
            ghi("1", "a.py", "a.md")
            assert xet(goc, "a.md", ["a.py"])[0] == "mới"
        finally:
            del os.environ["GIT_DIR"]
            if cu is not None:
                os.environ["GIT_DIR"] = cu
        assert not git(khac, "rev-list", "--all")[1], "đã ghi nhầm repo khác"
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
            env=moi_truong(),
        )
        assert xet(nong, "a.md", ["a.py"])[0] == "không biết"
        luu()

        # đường dẫn mã gõ sai không được lẫn vào đường dẫn đúng
        ghi("4", "a.md")
        assert xet(goc, "a.md", ["a.py", "sai.py"])[0] == "không biết"
        Path(goc, "moi.py").write_text("1", encoding="utf-8")
        assert xet(goc, "a.md", ["a.py", "moi.py"])[0] == "cũ"
        luu()

        # chỉ đổi tên tài liệu thì vẫn cũ; bảng còn tên cũ thì không biết; dời kèm sửa thì mới
        dai = "".join(f"dòng {i}\n" for i in range(30))
        ghi(dai, "a.md")
        ghi("5", "a.py")
        git(goc, "mv", "a.md", "b.md")
        luu()
        kl, ly_do = xet(goc, "b.md", ["a.py"])
        # commit in ra là lần sửa nội dung cuối, không phải lần đổi tên (HEAD)
        goc_so = git(goc, "rev-parse", "HEAD~2")[1][:12]
        assert kl == "cũ" and goc_so in ly_do, ly_do
        assert xet(goc, "a.md", ["a.py"])[0] == "không biết"
        git(goc, "mv", "b.md", "c.md")
        ghi(dai + "sửa thật\n", "c.md")
        assert xet(goc, "c.md", ["a.py"])[0] == "mới"

        # mã dời đi: cũ cho tới khi tài liệu được sửa, rồi đòi sửa bảng
        git(goc, "mv", "a.py", "z.py")
        luu()
        assert xet(goc, "c.md", ["a.py"])[0] == "cũ"
        ghi(dai + "sửa nữa\n", "c.md")
        assert xet(goc, "c.md", ["a.py"])[0] == "không biết"
        assert xet(goc, "c.md", ["z.py"])[0] == "mới"

        bang = Path(t, "bang.txt")

        def chay(noi_dung, repo):
            bang.write_text(noi_dung, encoding="utf-8")
            ra = io.TextIOWrapper(io.BytesIO(), encoding="cp1252")
            with contextlib.redirect_stdout(ra), contextlib.redirect_stderr(ra):
                ma = main([str(bang), "--repo", str(repo)])
            ra.flush()
            return ma, ra.buffer.getvalue().decode("utf-8")

        assert chay("\ufeffc.md <- z.py\n", goc)[0] == 0
        ghi("6", "z.py")
        assert chay("\ufeffc.md <- z.py\n", goc)[0] == 1
        assert chay("# chỉ có chú thích\n", goc)[0] == 2
        ma, chu = chay("c.md <- z.py\n", Path(t, "khong-co"))
        assert ma == 2 and "không phải repo git" in chu
    print("tự kiểm: đạt")


def main(argv=None):
    """Điểm vào dòng lệnh."""
    for luong in (sys.stdout, sys.stderr):  # Windows: ống dẫn dùng bảng mã ANSI
        luong.reconfigure(encoding="utf-8", errors="backslashreplace")
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    p.add_argument("bang", nargs="?")
    p.add_argument("--repo", default=".")
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args(argv)
    if a.tu_kiem:
        tu_kiem()
        return 0
    if not a.bang:
        p.error("cần đường dẫn bảng ghép")
    try:
        if git(a.repo, "rev-parse", "--is-inside-work-tree")[1] != "true":
            raise ValueError(
                f"không phải repo git, hoặc git từ chối vì thư mục thuộc "
                f"người dùng khác (safe.directory): {a.repo}"
            )
        ds = [(d, *xet(a.repo, d, m)) for d, m in doc_bang(a.bang)]
        if not ds:
            raise ValueError("bảng không có dòng nào")
    except (OSError, ValueError) as e:
        print(f"lỗi: {e}", file=sys.stderr)
        return 2
    for d, kl, ly_do in ds:
        print(f"{kl}\t{d}\t{ly_do}")
    return 1 if any(kl == "cũ" for _, kl, _ in ds) else 0


if __name__ == "__main__":
    raise SystemExit(main())
