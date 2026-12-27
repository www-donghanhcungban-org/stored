#!/usr/bin/env python3
"""So thư mục gốc với bản đã khôi phục bằng SHA-256. Chỉ đọc, không sửa, không xóa.

  python3 so_thu_muc.py GOC KHOI_PHUC [--bo-qua .DS_Store] [--bo-qua node_modules]
  python3 so_thu_muc.py --tu-kiem

Mã thoát: 0 nội dung mọi tệp khớp · 1 có khác biệt · 2 không so được (đường dẫn sai, tệp không đọc được, thư mục gốc rỗng).
Liên kết tượng trưng được so theo đích, không đi theo. Tên tệp so sau khi chuẩn hóa NFC.
Không so: thư mục rỗng, quyền tệp, chủ sở hữu, ngày giờ. Khóa SSH và script thì kiểm quyền riêng.
"""

import argparse
import contextlib
import hashlib
import io
import os
import sys
import tempfile
import unicodedata


def bam(duong):
    h = hashlib.sha256()
    with open(duong, "rb") as f:
        for khoi in iter(lambda: f.read(1 << 20), b""):
            h.update(khoi)
    return h.hexdigest()


def quet(goc, bo_qua):
    """Trả (bảng tên -> dấu vân tay, danh sách không đọc được)."""
    bang, loi = {}, []

    def ghi(ten_that, van):
        ten = unicodedata.normalize("NFC", os.path.relpath(ten_that, goc))
        if ten in bang:
            loi.append(f"{ten}: hai tệp trùng tên sau chuẩn hóa")
        bang[ten] = van

    for thu_muc, con, tep in os.walk(goc, onerror=lambda e: loi.append(str(e))):
        con[:] = sorted(c for c in con if c not in bo_qua)
        for t in [c for c in con if os.path.islink(os.path.join(thu_muc, c))] + sorted(
            tep
        ):
            if t in bo_qua:
                continue
            p = os.path.join(thu_muc, t)
            try:
                if os.path.islink(p):
                    ghi(p, "lien-ket:" + os.readlink(p))
                elif os.path.isfile(p):
                    ghi(p, bam(p))
                else:
                    loi.append(f"{p}: không phải tệp thường")
            except OSError as e:
                loi.append(f"{p}: {e.strerror}")
    return bang, loi


def so(goc, khoi_phuc, bo_qua=()):
    a, loi_a = quet(goc, set(bo_qua))
    b, loi_b = quet(khoi_phuc, set(bo_qua))
    return {
        "thieu": sorted(set(a) - set(b)),
        "thua": sorted(set(b) - set(a)),
        "khac": sorted(t for t in set(a) & set(b) if a[t] != b[t]),
        "loi": loi_a + loi_b,
        "so_tep": len(a),
    }


def ma_thoat(kq):
    if kq["loi"] or not kq["so_tep"]:
        return 2
    return 1 if kq["thieu"] or kq["thua"] or kq["khac"] else 0


def tu_kiem():
    with tempfile.TemporaryDirectory() as t:
        a, b = os.path.join(t, "a"), os.path.join(t, "b")
        for g in (a, b):
            os.makedirs(os.path.join(g, "con"))
        assert ma_thoat(so(a, b)) == 2, "gốc rỗng không được tính là đạt"

        def ghi(g, ten, nd):
            with open(os.path.join(g, ten), "wb") as f:
                f.write(nd)

        ghi(a, "x.txt", b"1")
        ghi(b, "x.txt", b"1")
        ghi(a, unicodedata.normalize("NFD", "ảnh.txt"), b"")
        ghi(b, unicodedata.normalize("NFC", "ảnh.txt"), b"")
        assert ma_thoat(so(a, b)) == 0
        ghi(b, "x.txt", b"2")
        ghi(a, "con/y", b"y")
        ghi(b, ".DS_Store", b"z")
        kq = so(a, b, [".DS_Store"])
        assert (
            kq["khac"] == ["x.txt"]
            and kq["thieu"] == [os.path.join("con", "y")]
            and not kq["thua"]
        )
        assert ma_thoat(kq) == 1 and so(a, b)["thua"] == [".DS_Store"]
        try:
            os.symlink("x.txt", os.path.join(a, "lk"))
        except OSError:
            pass
        else:
            assert "lk" in so(a, b)["thieu"]
        ghi(a, "thiếu.txt", b"1")
        try:  # tên tệp cũ không phải UTF-8 cũng không được làm sập lúc in
            ghi(a, os.fsdecode(b"\xe1.txt"), b"1")
        except (OSError, UnicodeError):
            pass
        ra = io.TextIOWrapper(io.BytesIO(), encoding="cp1252")
        with contextlib.redirect_stdout(ra):
            assert main([a, b]) == 1
        ra.flush()
        chu = ra.buffer.getvalue().decode("utf-8")
        assert "THIẾU\tthiếu.txt" in chu and "tệp gốc" in chu.splitlines()[-1]
    print("tự kiểm: đạt")


def main(argv=None):
    for luong in (sys.stdout, sys.stderr):  # Windows: ống dẫn dùng bảng mã ANSI
        luong.reconfigure(encoding="utf-8", errors="backslashreplace")
    p = argparse.ArgumentParser(
        description="So thư mục gốc với bản khôi phục bằng SHA-256."
    )
    p.add_argument("goc", nargs="?")
    p.add_argument("khoi_phuc", nargs="?")
    p.add_argument("--bo-qua", action="append", default=[], metavar="TÊN")
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args(argv)
    if a.tu_kiem:
        tu_kiem()
        return 0
    if not a.goc or not a.khoi_phuc:
        p.error("cần hai thư mục")
    for d in (a.goc, a.khoi_phuc):
        if not os.path.isdir(d):
            print(f"không phải thư mục: {d}", file=sys.stderr)
            return 2
    if os.path.realpath(a.goc) == os.path.realpath(a.khoi_phuc):
        print(
            "hai đường dẫn là một thư mục, so như vậy không chứng minh gì",
            file=sys.stderr,
        )
        return 2
    kq = so(a.goc, a.khoi_phuc, a.bo_qua)
    for khoa, nhan in (
        ("thieu", "THIẾU"),
        ("khac", "KHÁC"),
        ("thua", "THỪA"),
        ("loi", "LỖI"),
    ):
        for t in kq[khoa][:50]:
            print(f"{nhan}\t{t}")
        if len(kq[khoa]) > 50:
            print(f"{nhan}\t… còn {len(kq[khoa]) - 50} mục")
    print(
        f"{kq['so_tep']} tệp gốc · thiếu {len(kq['thieu'])} · khác {len(kq['khac'])} · "
        f"thừa {len(kq['thua'])} · lỗi {len(kq['loi'])}"
    )
    return ma_thoat(kq)


if __name__ == "__main__":
    sys.exit(main())
