#!/usr/bin/env python3
"""Đo test chập chờn từ nhiều báo cáo JUnit và tính số lần chạy cần để tin.

Dùng:
    python3 chap_chon.py junit lan-1.xml lan-2.xml ...
    python3 chap_chon.py so-lan --ty-le 0.05 [--tin 0.95]
    python3 chap_chon.py --tu-kiem

Mỗi tệp XML là một lần chạy trên CÙNG một commit. Test vừa có lần đỏ vừa có
lần xanh là chập chờn. Thoát 1 khi có test chập chờn, test luôn đỏ, hoặc một
lần chạy không có test nào; 2 khi không đọc được tệp.
"""

from __future__ import annotations

import argparse
import math
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path


def so_lan_can(ty_le: float, tin: float) -> int:
    """Số lần xanh liên tiếp để bác bỏ tỷ lệ hỏng >= ty_le với độ tin đã cho."""
    return math.ceil(math.log(1 - tin) / math.log(1 - ty_le))


def tran_hong(so_lan_xanh: int, tin: float = 0.95) -> float:
    """Tỷ lệ hỏng lớn nhất còn hợp với chuỗi xanh liên tiếp."""
    return 1 - (1 - tin) ** (1 / so_lan_xanh)


def doc_junit(noi_dung: str) -> dict[str, str]:
    if "<!DOCTYPE" in noi_dung or "<!ENTITY" in noi_dung:
        raise ValueError("tệp có DOCTYPE hoặc ENTITY, không đọc")
    ket_qua: dict[str, str] = {}
    for ca in ET.fromstring(noi_dung).iter("testcase"):
        ten = " > ".join(x for x in (ca.get("classname"), ca.get("name")) if x)
        if ca.find("failure") is not None or ca.find("error") is not None:
            tt = "do"
        elif ca.find("skipped") is not None:
            tt = "bo-qua"
        elif ca.find("flakyFailure") is not None or ca.find("flakyError") is not None:
            tt = "do-roi-xanh"
        else:
            tt = "xanh"
        if ten in ket_qua and ket_qua[ten] != tt:
            tt = "do-roi-xanh" if "bo-qua" not in (tt, ket_qua[ten]) else tt
        ket_qua[ten] = tt
    return ket_qua


def tong_hop(
    cac_lan: list[dict[str, str]],
) -> tuple[list[tuple[str, int, int]], list[str]]:
    theo_test: dict[str, list[str]] = defaultdict(list)
    for lan in cac_lan:
        for ten, tt in lan.items():
            if tt != "bo-qua":
                theo_test[ten].append(tt)
    chap_chon, luon_do = [], []
    for ten, ds in theo_test.items():
        hong = sum(1 for x in ds if x != "xanh")
        if hong == len(ds) and "do-roi-xanh" not in ds:
            luon_do.append(ten)
        elif hong:
            chap_chon.append((ten, hong, len(ds)))
    return sorted(chap_chon, key=lambda x: -x[1] / x[2]), sorted(luon_do)


def tu_kiem() -> int:
    a = doc_junit(
        '<testsuites><testsuite><testcase classname="c" name="on"/>'
        '<testcase classname="c" name="chap"><failure/></testcase>'
        '<testcase classname="c" name="hong"><error/></testcase>'
        '<testcase classname="c" name="bo"><skipped/></testcase>'
        '<testcase classname="c" name="lai"><failure/></testcase>'
        '<testcase classname="c" name="lai"/></testsuite></testsuites>'
    )
    b = doc_junit(
        '<testsuite><testcase classname="c" name="on"/><testcase classname="c" name="chap"/>'
        '<testcase classname="c" name="hong"><failure/></testcase></testsuite>'
    )
    chap, do = tong_hop([a, b])
    try:
        doc_junit("<!DOCTYPE x><testsuite/>")
        chan = False
    except ValueError:
        chan = True
    dung = [
        {t for t, _, _ in chap} == {"c > chap", "c > lai"},
        do == ["c > hong"],
        so_lan_can(0.05, 0.95) == 59,
        so_lan_can(0.01, 0.95) == 299,
        round(tran_hong(20), 2) == 0.14,
        round(tran_hong(10), 2) == 0.26,
        doc_junit("<testsuite/>") == {},
        chan,
    ]
    print("tự kiểm: đạt" if all(dung) else f"tự kiểm: SAI {dung} {chap} {do}")
    return 0 if all(dung) else 1


def ty_le_hop_le(chu: str) -> float:
    so = float(chu)
    if not 0 < so < 1:
        raise argparse.ArgumentTypeError("phải lớn hơn 0 và nhỏ hơn 1")
    return so


def main() -> int:
    p = argparse.ArgumentParser(description="Đo test chập chờn")
    p.add_argument("--tu-kiem", action="store_true")
    con = p.add_subparsers(dest="lenh")
    j = con.add_parser("junit")
    j.add_argument("tep", nargs="+", type=Path)
    s = con.add_parser("so-lan")
    s.add_argument("--ty-le", type=ty_le_hop_le, required=True)
    s.add_argument("--tin", type=ty_le_hop_le, default=0.95)
    a = p.parse_args()
    if a.tu_kiem:
        return tu_kiem()
    if a.lenh == "so-lan":
        n = so_lan_can(a.ty_le, a.tin)
        print(
            f"cần {n} lần xanh liên tiếp để tin {a.tin:.0%} rằng tỷ lệ hỏng dưới {a.ty_le:.2%}"
        )
        return 0
    if a.lenh != "junit":
        p.error("chọn lệnh junit hoặc so-lan")

    cac_lan, rong = [], []
    for tep in a.tep:
        try:
            lan = doc_junit(tep.read_text(encoding="utf-8"))
        except (OSError, ValueError, ET.ParseError) as e:
            print(f"không đọc được {tep}: {e}", file=sys.stderr)
            return 2
        if all(tt == "bo-qua" for tt in lan.values()):
            rong.append(tep.name)
        cac_lan.append(lan)

    chap, do = tong_hop(cac_lan)
    print(
        f"{len(cac_lan)} lần chạy · {len(set().union(*cac_lan))} test · {len(chap)} chập chờn · {len(do)} luôn đỏ"
    )
    for ten in rong:
        print(f"KHÔNG CÓ TEST NÀO CHẠY: {ten}")
    for ten, hong, tong in chap:
        can = so_lan_can(min(hong / tong, 0.99), 0.95)
        print(
            f"  {hong}/{tong}  {ten}  (sửa xong cần ít nhất {can} lần xanh ở cùng điều kiện)"
        )
    for ten in do:
        print(f"  luôn đỏ  {ten}")
    if not chap and not do and not rong:
        print(
            f"chưa thấy chập chờn; {len(cac_lan)} lần chạy vẫn hợp với tỷ lệ hỏng tới {tran_hong(len(cac_lan)):.0%}"
        )
    return 1 if chap or do or rong else 0


if __name__ == "__main__":
    sys.exit(main())
