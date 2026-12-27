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
import re
import sys

VIEC = re.compile(r"^[-*] \[([ xX])\] ([A-Za-z]+[\w.-]*\d[\w.-]*)[:.]?\s+(.*)$")
TRUONG = re.compile(r"^\s+(chờ|tệp|kiểm|bằng chứng):\s*(.*)$", re.I)


def doc(text):
    ds, loi, nay = {}, [], None
    for i, d in enumerate(text.splitlines(), 1):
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
        if re.match(r"^[-*] \[[ xX]\]", d):
            loi.append(f"dòng {i}: việc thiếu mã, ví dụ T1")
            nay = None
        m = TRUONG.match(d)
        if m and nay is not None:
            khoa, gt = m[1].lower(), m[2].strip().strip("`")
            if khoa in ("chờ", "tệp"):
                nay[khoa] = [
                    x.strip().strip("`")
                    for x in gt.split(",")
                    if x.strip() not in ("", "-", "không")
                ]
            else:
                nay[khoa] = gt
        elif d.startswith("#"):
            nay = None
    return ds, loi


def dau_co_dinh(mau):
    """Phần đường dẫn trước ký tự đại diện đầu tiên, và có ký tự đại diện hay không."""
    m = re.search(r"[*?\[]", mau)
    p = mau[: m.start()] if m else mau
    p = p[2:] if p.startswith("./") else p
    return p, bool(m) or p.endswith("/")


def giao_nhau(a, b):
    """Thận trọng: hai mẫu có thể trùng tệp thì coi là trùng."""
    (pa, wa), (pb, wb) = dau_co_dinh(a), dau_co_dinh(b)
    if not wa and not wb:
        return pa == pb or pa.startswith(pb + "/") or pb.startswith(pa + "/")
    if wa and wb:
        return pa.startswith(pb) or pb.startswith(pa)
    return pb.startswith(pa) if wa else pa.startswith(pb)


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
        for k, v in doc(goc)[0].items():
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
    assert any(
        "thiếu mã" in x for x in kiem(viec("T1", tep="a") + "- [ ] làm gì đó\n")[0]
    )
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
        with open(a.tep, encoding="utf-8") as f:
            text = f.read()
        goc = None
        if a.goc:
            with open(a.goc, encoding="utf-8") as f:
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
