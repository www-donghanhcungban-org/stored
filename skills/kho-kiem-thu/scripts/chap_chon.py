#!/usr/bin/env python3
"""Đo test chập chờn từ nhiều báo cáo JUnit và tính số lần chạy cần để tin.

Dùng:
    python3 chap_chon.py junit lan-1.xml lan-2.xml ...
    python3 chap_chon.py so-lan --ty-le 0.05 [--tin 0.95]
    python3 chap_chon.py --tu-kiem

Mỗi tệp XML là một lần chạy trên CÙNG một commit. Test vừa có lần đỏ vừa có
lần xanh là chập chờn. Đừng trộn tệp của hai project hay hai trình duyệt nếu
tên test không mang tên project. Runner tự chạy lại mà không ghi lần đỏ
(Playwright thiếu includeRetries) thì kết quả sạch không dùng được.

Thoát 1 khi có test chập chờn, test luôn đỏ, hoặc một lần chạy không có test
nào; 2 khi không đọc được tệp.
"""

from __future__ import annotations

import argparse
import math
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

Lan = dict[str, dict[str, str]]


def so_lan_can(ty_le: float, tin: float) -> int:
    """Số lần xanh liên tiếp để bác bỏ tỷ lệ hỏng >= ty_le với độ tin đã cho."""
    return math.ceil(math.log1p(-tin) / math.log1p(-ty_le))


def tran_hong(so_lan_xanh: int, tin: float = 0.95) -> float:
    """Tỷ lệ hỏng lớn nhất còn hợp với chuỗi xanh liên tiếp."""
    return 1 - (1 - tin) ** (1 / so_lan_xanh)


def lan_xanh_sau_sua(hong: int, tong: int) -> int:
    """Số lần xanh nên có sau khi sửa.

    Đo ít lần thì tỷ lệ ước rất lệch (đỏ 1/1 không có nghĩa là hỏng 100%), nên lấy sàn 10.
    """
    return max(10, so_lan_can(min(hong / tong, 0.99), 0.95))


class KhongDoctype(ET.TreeBuilder):
    """Chỉ chặn khai báo DOCTYPE thật; chữ <!DOCTYPE html> trong thông báo lỗi thì đọc được."""

    def doctype(self, *_: object) -> None:
        raise ValueError("tệp có DOCTYPE hoặc ENTITY, không đọc")


def trang_thai(ca: ET.Element) -> str:
    if ca.find("failure") is not None or ca.find("error") is not None:
        return "do"
    if ca.find("skipped") is not None:
        return "bo-qua"
    if ca.find("flakyFailure") is not None or ca.find("flakyError") is not None:
        return "do-roi-xanh"
    return "xanh"


def doc_junit(noi_dung: str) -> Lan:
    """Tên test -> hostname của testsuite -> trạng thái. Playwright ghi tên project ở hostname."""
    goc = ET.fromstring(noi_dung, parser=ET.XMLParser(target=KhongDoctype()))
    ket_qua: Lan = {}
    for bo in goc.iter():
        for ca in bo.findall("testcase"):
            ten = " > ".join(x for x in (ca.get("classname"), ca.get("name")) if x)
            noi, tt = bo.get("hostname") or "", trang_thai(ca)
            may = ket_qua.setdefault(ten, {})
            cu = may.get(noi, "bo-qua")
            if cu == "bo-qua":
                may[noi] = tt
            elif tt not in ("bo-qua", cu):
                may[noi] = "do-roi-xanh"
    return ket_qua


def dat_ten(cac_lan: list[Lan]) -> list[dict[str, str]]:
    """Gắn hostname vào tên khi có tệp chứa cùng test ở nhiều hostname (nhiều project).

    pytest và surefire ghi hostname là tên máy, đổi theo từng lần chạy, nên không gắn mặc định.
    """
    nhieu = {ten for lan in cac_lan for ten, may in lan.items() if len(may) > 1}
    return [
        {
            (f"[{noi}] {ten}" if noi and ten in nhieu else ten): tt
            for ten, may in lan.items()
            for noi, tt in may.items()
        }
        for lan in cac_lan
    ]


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
    chap, do = tong_hop(dat_ten([a, b]))
    # Hai project trong một tệp: đỏ ở firefox, xanh ở chromium là hai test, không phải chập chờn.
    # Đỏ ở project này, bỏ qua ở project kia thì lần đỏ không được mất.
    c = doc_junit(
        '<testsuites><testsuite hostname="chromium"><testcase classname="c" name="x"/>'
        '<testcase classname="c" name="y"><failure><![CDATA[<!DOCTYPE html>]]></failure>'
        '</testcase></testsuite><testsuite hostname="firefox"><testcase classname="c" '
        'name="x"><failure/></testcase><testcase classname="c" name="y"><skipped/>'
        "</testcase></testsuite></testsuites>"
    )
    # Lần sau chỉ chạy firefox và x xanh: phải ghép đúng với [firefox] x của lần trước.
    mot = doc_junit(
        '<testsuite hostname="firefox"><testcase classname="c" name="x"/></testsuite>'
    )
    # pytest: hostname là tên máy, khác nhau giữa hai lần chạy, vẫn là một test.
    may = [
        doc_junit(
            f'<testsuite hostname="m{i}"><testcase classname="t" name="a">{tt}</testcase></testsuite>'
        )
        for i, tt in enumerate(("", "<failure/>"))
    ]
    dai = doc_junit(
        '<testsuite><testcase name="n"><flakyFailure/></testcase></testsuite>'
    )
    try:
        doc_junit("<?a <!-- ?><!DOCTYPE x><testsuite/>")
        chan = False
    except ValueError:
        chan = True
    dung = [
        {t for t, _, _ in chap} == {"c > chap", "c > lai"},
        do == ["c > hong"],
        tong_hop(dat_ten([c, c])) == ([], ["[chromium] c > y", "[firefox] c > x"]),
        tong_hop(dat_ten([c, mot]))[0] == [("[firefox] c > x", 1, 2)],
        tong_hop(dat_ten(may)) == ([("t > a", 1, 2)], []),
        tong_hop(dat_ten([dai])) == ([("n", 1, 1)], []),
        so_lan_can(0.05, 0.95) == 59,
        so_lan_can(0.01, 0.95) == 299,
        lan_xanh_sau_sua(1, 1) == 10,
        lan_xanh_sau_sua(1, 20) == 59,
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
        if all(tt == "bo-qua" for may in lan.values() for tt in may.values()):
            rong.append(tep.name)
        cac_lan.append(lan)

    ket_qua = dat_ten(cac_lan)
    chap, do = tong_hop(ket_qua)
    print(
        f"{len(cac_lan)} lần chạy · {len(set().union(*ket_qua))} test · {len(chap)} chập chờn · {len(do)} luôn đỏ"
    )
    for ten in rong:
        print(f"KHÔNG CÓ TEST NÀO CHẠY: {ten}")
    for ten, hong, tong in chap:
        can = lan_xanh_sau_sua(hong, tong)
        print(
            f"  {hong}/{tong}  {ten}  (sửa xong cần ít nhất {can} lần xanh ở cùng điều kiện)"
        )
    for ten in do:
        print(f"  luôn đỏ  {ten}")
    if not chap and not do and not rong:
        print(
            f"chưa thấy chập chờn; {len(cac_lan)} lần chạy vẫn hợp với tỷ lệ hỏng tới {tran_hong(len(cac_lan)):.0%}"
        )
        print(
            "Runner có tự chạy lại mà báo cáo không ghi lần đỏ thì kết quả này không dùng "
            "được. Playwright: chạy --retries=0 hoặc bật includeRetries."
        )
    return 1 if chap or do or rong else 0


if __name__ == "__main__":
    sys.exit(main())
