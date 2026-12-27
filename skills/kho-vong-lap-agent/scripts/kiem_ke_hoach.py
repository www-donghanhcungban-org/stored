#!/usr/bin/env python3
"""Kiểm tệp kế hoạch của vòng lặp agent và xếp đợt chạy song song.

Mỗi việc là một dòng ô đánh dấu, theo sau là các dòng thụt vào:
  - [ ] T2 Khóa trùng đơn
    chờ: T1
    tệp: src/don/**, src/khoa.ts
    kiểm: pnpm vitest run src/don
  - [x] T1 Tạo bảng
    ...
    bằng chứng: a1b2c3d, 12 test xanh

Dùng:
  python3 kiem_ke_hoach.py KE-HOACH.md
  python3 kiem_ke_hoach.py KE-HOACH.md --goc ban-dau.md   báo việc bị xóa hoặc bị đổi lệnh kiểm
  python3 kiem_ke_hoach.py --tu-kiem

Mã thoát: 0 dùng được, 1 kế hoạch có lỗi, 2 không đọc được tệp.
Script chỉ đọc lệnh ở "kiểm:", không chạy.
"""

import argparse
import posixpath
import re
import sys
import unicodedata

VIEC = re.compile(r"^[-*] \[([ xX])\] ([A-Za-z]+[\w.-]*\d[\w.-]*)[:.]?\s+(.*)$")
# ô đánh dấu mà VIEC không nhận: thụt vào, đánh số, thiếu mã, dấu lạ như [~]. Phải báo, không lờ đi
O_LA = re.compile(r"^[\s>]*([-*+]|\d+[.)])\s*\[\s*[^\]\s\d]?\s*\](?!\()")
TRUONG = re.compile(r"^\s+(?:[-*+]\s+)?(chờ|tệp|kiểm|bằng chứng):\s*(.*)$", re.I)
TRONG = {"", "-", "–", "—", "không", "không có", "chưa", "chưa có"}


def tach_tep(gt):
    """Tách danh sách tệp, nghiêng về khai thừa: có khoảng trắng thì giữ cả cụm lẫn từng phần,
    để "src/a.ts (mới)" hay "src/a.ts và src/b.ts" vẫn đụng với src/a.ts."""
    ra = []
    # dấu phẩy trong src/{a,b}.ts không ngăn hai tệp
    for x in re.split(r"[,;](?![^{}]*\})", gt):
        x = x.strip().strip("`")
        if x.lower() not in TRONG:
            phan = [p.strip("`") for p in x.split()]
            ra += [x, *(p for p in phan if p)] if len(phan) > 1 else [x]
    return ra


def doc(text):
    ds, loi, nay, do_dang = {}, [], None, None
    for i, d in enumerate(unicodedata.normalize("NFC", text).splitlines(), 1):
        # danh sách trải nhiều dòng mà lờ đi thì mất một việc phải chờ hoặc một tệp bị đụng
        if do_dang and d.strip():
            khoa, het_phay = do_dang
            tiep = re.match(r"\s+" if het_phay else r"\s+[-*+]\s", d)
            if tiep and not TRUONG.match(d):
                loi.append(
                    f"dòng {i}: danh sách '{khoa}' phải nằm trên một dòng, ngăn bằng dấu phẩy"
                )
            do_dang = None
        m = VIEC.match(d)
        if m:
            nay = {
                "xong": m[1] != " ",
                "ten": m[3].strip(),
                "chờ": [],
                "tệp": [],
                "kiểm": "",
                "bằng chứng": "",
            }
            if m[2] in ds:
                loi.append(f"dòng {i}: trùng mã {m[2]}")
            ds[m[2]] = nay
            continue
        if O_LA.match(d):
            loi.append(
                f"dòng {i}: việc không đọc được, viết sát lề dạng '- [ ] T1 tên việc'"
            )
            nay = None
        m = TRUONG.match(d)
        if m and nay is not None:
            khoa, gt = m[1].lower(), m[2].strip().strip("`")
            if khoa in ("chờ", "tệp"):
                if not gt or gt.endswith(","):
                    do_dang = (khoa, bool(gt))
                # cộng thêm chứ không ghi đè: khai hai dòng "tệp:" thì tính cả hai
                nay[khoa] += (
                    tach_tep(gt)
                    if khoa == "tệp"
                    else [
                        x.strip().strip("`")
                        for x in gt.split(",")
                        if x.strip().strip("`").lower() not in TRONG
                    ]
                )
            else:
                nay[khoa] = "" if gt.lower() in TRONG else gt
        elif d.startswith("#"):
            nay = None
    return ds, loi


def dau_co_dinh(mau):
    """Phần đường dẫn trước ký tự đại diện đầu tiên, và có ký tự đại diện hay không."""
    mau = mau.replace("\\", "/")
    # "/src/a.ts" trong kế hoạch là tính từ gốc repo
    p = posixpath.normpath(mau.lstrip("/") or ".")
    if p == ".":
        return "", True
    m = re.search(r"[*?\[{]|[@!+]\(", p)
    if m:
        return p[: m.start()], True
    return (p + "/", True) if mau.endswith("/") else (p, False)


def giao_nhau(a, b):
    """Thận trọng: hai mẫu có thể trùng tệp thì coi là trùng."""
    (pa, wa), (pb, wb) = dau_co_dinh(a), dau_co_dinh(b)
    if not wa and not wb:
        return pa == pb or pa.startswith(pb + "/") or pb.startswith(pa + "/")
    if wa and wb:
        return pa.startswith(pb) or pb.startswith(pa)
    dau, thuong = (pa, pb) if wa else (pb, pa)
    # vế sau: "src" trần có thể là cả thư mục, nên đụng với "src/**"
    return thuong.startswith(dau) or dau.startswith(thuong + "/")


def dung_nhau(x, y):
    # không khai tệp thì không biết, coi như đụng
    if not x["tệp"] or not y["tệp"]:
        return True
    return any(giao_nhau(a, b) for a in x["tệp"] for b in y["tệp"])


def xep_dot(ds):
    """Chia việc chưa xong thành đợt: đủ điều kiện chờ và không đụng tệp nhau. Trả (đợt, việc mắc kẹt)."""
    xong = {k for k, v in ds.items() if v["xong"]}
    con = [k for k in ds if k not in xong]
    dot = []
    while con:
        lay = []
        for k in con:
            if set(ds[k]["chờ"]) <= xong and not any(
                dung_nhau(ds[k], ds[j]) for j in lay
            ):
                lay.append(k)
        if not lay:
            return dot, con
        dot.append(lay)
        xong |= set(lay)
        con = [k for k in con if k not in lay]
    return dot, []


def kiem(text, goc=None):
    ds, loi = doc(text)
    if not ds:
        return [*loi, "không thấy việc nào dạng '- [ ] T1 …'"], []
    for k, v in ds.items():
        if not v["kiểm"]:
            loi.append(f"{k}: thiếu lệnh kiểm")
        for c in v["chờ"]:
            if c not in ds:
                loi.append(f"{k}: chờ {c} không tồn tại")
            elif v["xong"] and not ds[c]["xong"]:
                loi.append(f"{k}: đánh dấu xong khi {c} chưa xong")
        if v["xong"] and not v["bằng chứng"]:
            loi.append(f"{k}: đánh dấu xong nhưng không có bằng chứng")
    dot, ket = xep_dot(ds)
    if ket:
        loi.append(
            "không bao giờ chạy được (vòng chờ hoặc chờ việc không có): "
            + ", ".join(ket)
        )
    if goc is not None:
        viec_goc, loi_goc = doc(goc)
        loi += [f"bản gốc, {x}" for x in loi_goc]
        if not viec_goc:
            loi.append("bản gốc không có việc nào, chưa so được")
        for k, v in viec_goc.items():
            if k not in ds:
                loi.append(f"{k}: bị xóa khỏi kế hoạch")
            elif v["kiểm"] and ds[k]["kiểm"] and v["kiểm"] != ds[k]["kiểm"]:
                loi.append(f"{k}: lệnh kiểm đã bị đổi")
    return loi, dot


def tu_kiem():
    def viec(ma, cho="-", tep="", lenh="make t", xong=False, bc=""):
        return (
            f"- [{'x' if xong else ' '}] {ma} việc\n  chờ: {cho}\n  tệp: {tep}\n  kiểm: {lenh}\n"
            + (f"  bằng chứng: {bc}\n" if bc else "")
        )

    assert kiem("")[0]
    assert kiem(viec("T1", tep="a.ts") + viec("T2", tep="b.ts")) == ([], [["T1", "T2"]])
    assert kiem(viec("T1", tep="src/**") + viec("T2", tep="src/b.ts")) == (
        [],
        [["T1"], ["T2"]],
    )
    assert kiem(viec("T1", tep="src") + viec("T2", tep="src/b.ts"))[1] == [
        ["T1"],
        ["T2"],
    ]
    assert kiem(viec("T1", tep="src/a.ts") + viec("T2", tep="src/ab.ts"))[1] == [
        ["T1", "T2"]
    ]
    assert kiem(viec("T1") + viec("T2", tep="b.ts"))[1] == [
        ["T1"],
        ["T2"],
    ]  # không khai tệp
    assert kiem(viec("T1", "T2", "a") + viec("T2", "-", "b"))[1] == [["T2"], ["T1"]]
    assert "vòng chờ" in kiem(viec("T1", "T2", "a") + viec("T2", "T1", "b"))[0][0]
    assert kiem(viec("T1", "T9", "a"))[0][0] == "T1: chờ T9 không tồn tại"
    assert kiem(viec("T1", tep="a", xong=True))[0] == [
        "T1: đánh dấu xong nhưng không có bằng chứng"
    ]
    assert kiem(viec("T1", tep="a", xong=True, bc="a1b2c3d")) == ([], [])
    assert kiem(viec("T1", tep="a", lenh=""))[0] == ["T1: thiếu lệnh kiểm"]
    assert any("trùng mã" in x for x in kiem(viec("T1", tep="a") * 2)[0])
    # ô đánh dấu nào cũng phải được nhận hoặc bị báo, không biến mất im lặng
    xong = viec("T1", tep="a", xong=True, bc="abc")
    for d in (
        "- [ ] làm gì đó",
        "  - [ ] T1.1 việc con",
        "+ [ ] T2 việc",
        "1. [ ] T3 việc",
        "- [~] T4 đang làm",
        "- [] T5 việc",
        "- [ x] T6 việc",
        "- [  ] T7 việc",
    ):
        assert any("không đọc được" in x for x in kiem(xong + d + "\n")[0]), d
    for d in ("- [x](a.md) là liên kết", "- [1] chú thích nguồn"):
        assert kiem(xong + d + "\n") == ([], []), d
    # danh sách trải nhiều dòng phải bị báo, kẻo mất phụ thuộc
    for d in ("chờ:\n    - T2", "tệp: a,\n    b"):
        assert any(
            "một dòng" in x for x in kiem(f"- [ ] T1 việc\n  {d}\n  kiểm: t\n")[0]
        ), d
    assert kiem("- [ ] T1 việc\n  chờ:\n  tệp: b\n  tệp: a\n  kiểm: t\n") == (
        [],
        [["T1"]],
    )
    hai_dong = "- [ ] T1 việc\n  tệp: b\n  tệp: a\n  kiểm: t\n"
    assert len(kiem(hai_dong + viec("T2", tep="b"))[1]) == 2
    # mẫu có thể trùng tệp thì phải ra hai đợt
    for a, b in (
        ("src/**", "src"),
        ("./", "src/a.ts"),
        (".", "src/a.ts"),
        ("src/{a,b}.ts", "src/b.ts"),
        ("src/x/../b.ts", "src/b.ts"),
        ("src/", "src"),
        ("/src/a.ts", "src/a.ts"),
        ("src\\a.ts", "src/a.ts"),
        ("src/a.ts (mới)", "src/a.ts"),
        ("src/a.ts; src/b.ts", "src/b.ts"),
        ("`src/a.ts` và `src/b.ts`", "src/b.ts"),
    ):
        for x, y in ((a, b), (b, a)):
            assert len(kiem(viec("T1", tep=x) + viec("T2", tep=y))[1]) == 2, (x, y)
    # dấu "-" nghĩa là không có, kể cả ở lệnh kiểm và bằng chứng
    assert kiem(viec("T1", tep="a", lenh="-", xong=True, bc="-"))[0] == [
        "T1: thiếu lệnh kiểm",
        "T1: đánh dấu xong nhưng không có bằng chứng",
    ]
    nfd = unicodedata.normalize("NFD", viec("T1", tep="a"))
    assert kiem(nfd) == ([], [["T1"]])
    assert any("chưa so được" in x for x in kiem(viec("T1", tep="a"), "# rỗng\n")[0])
    hai = viec("T1", tep="a") + viec("T2", tep="b")
    assert kiem(viec("T1", tep="a", lenh="true"), hai)[0] == [
        "T1: lệnh kiểm đã bị đổi",
        "T2: bị xóa khỏi kế hoạch",
    ]
    print("tự kiểm: OK")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("tep", nargs="?")
    ap.add_argument("--goc", help="bản kế hoạch ban đầu để so")
    ap.add_argument("--tu-kiem", action="store_true")
    a = ap.parse_args()
    if a.tu_kiem:
        return tu_kiem()
    if not a.tep:
        ap.error("cần đường dẫn tệp kế hoạch")
    try:
        with open(a.tep, encoding="utf-8-sig") as f:
            text = f.read()
        goc = None
        if a.goc:
            with open(a.goc, encoding="utf-8-sig") as f:
                goc = f.read()
    except (OSError, UnicodeDecodeError) as e:
        print(f"không đọc được: {e}", file=sys.stderr)
        return 2
    loi, dot = kiem(text, goc)
    for x in loi:
        print("LỖI " + x)
    for i, d in enumerate(dot, 1):
        print(f"đợt {i}: {', '.join(d)}")
    if not dot and not loi:
        print("mọi việc đã xong và có bằng chứng")
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main())
