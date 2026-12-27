#!/usr/bin/env python3
"""Đối soát hai tệp CSV (nguồn và đích) theo khóa, từng dòng và từng lát.

Tổng khớp chưa đủ: một dòng thừa 5 và một dòng thiếu 5 vẫn cho tổng đúng.

    python3 doi_soat.py nguon.csv dich.csv --khoa ma_don --cot tien,thue --lat ngay
    python3 doi_soat.py --tu-kiem

Mã thoát: 0 khớp, 1 có lệch, 2 không đọc được đầu vào.
"""

import argparse
import csv
import io
import sys
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation


class LoiDauVao(Exception):
    """Đầu vào thiếu cột hoặc rỗng."""


def doc(tep, can):
    dong = csv.DictReader(tep)
    thieu = [c for c in can if c not in (dong.fieldnames or [])]
    if thieu:
        raise LoiDauVao(f"thiếu cột {thieu}; tệp có {dong.fieldnames}")
    return list(dong)


def so(chu):
    """Số thập phân đúng tuyệt đối; None nếu trống; giữ chuỗi nếu không phải số."""
    chu = (chu or "").strip()
    if not chu:
        return None
    try:
        gia_tri = Decimal(chu)
    except InvalidOperation:
        return chu
    return gia_tri if gia_tri.is_finite() else chu


def tong(dong, cot):
    return sum((v for d in dong if isinstance(v := so(d[cot]), Decimal)), Decimal(0))


def kieu_lech(a, b, dung_sai):
    """Trả None nếu bằng nhau, ngược lại là tên kiểu lệch."""
    if a == b:
        return None
    if a is None or b is None:
        return "một bên trống"
    if isinstance(a, Decimal) and isinstance(b, Decimal):
        if abs(a - b) <= dung_sai:
            return None
        return "ngược dấu" if a == -b else "khác số"
    if str(a).casefold() == str(b).casefold():
        return "khác hoa thường"
    return "khác chữ hoặc kiểu"


def doi_soat(nguon, dich, khoa, cot, lat=None, dung_sai=Decimal(0)):
    lay = lambda d: tuple((d[k] or "").strip() for k in khoa)  # noqa: E731
    kq = {"dong": (len(nguon), len(dich)), "loi": [], "lat": {}, "vi_du": []}
    bang = []
    for ten, ds in (("nguồn", nguon), ("đích", dich)):
        dem = Counter(map(lay, ds))
        trung = {k: n for k, n in dem.items() if n > 1}
        rong = sum(n for k, n in dem.items() if not all(k))
        if trung:
            kq["loi"].append(
                f"{ten}: {len(trung)} khóa trùng, ví dụ {next(iter(trung))}"
            )
        if rong:
            kq["loi"].append(f"{ten}: {rong} dòng có khóa trống")
        bang.append({lay(d): d for d in ds})
    a, b = bang
    thieu, thua = [k for k in a if k not in b], [k for k in b if k not in a]
    if thieu:
        kq["loi"].append(f"đích thiếu {len(thieu)} khóa, ví dụ {thieu[0]}")
    if thua:
        kq["loi"].append(f"đích thừa {len(thua)} khóa, ví dụ {thua[0]}")

    theo_lat = defaultdict(int)
    for k in thieu:
        theo_lat[a[k][lat] if lat else ""] += 1
    for k in thua:
        theo_lat[b[k][lat] if lat else ""] += 1

    for c in cot:
        kieu = Counter()
        for k in a.keys() & b.keys():
            x, y = so(a[k][c]), so(b[k][c])
            ten = kieu_lech(x, y, dung_sai)
            if ten:
                kieu[ten] += 1
                theo_lat[a[k][lat] if lat else ""] += 1
                if len(kq["vi_du"]) < 5:
                    kq["vi_du"].append(f"{k} {c}: {a[k][c]!r} -> {b[k][c]!r}")
        ta, tb = tong(nguon, c), tong(dich, c)
        chi_tiet = ", ".join(f"{n} dòng {t}" for t, n in kieu.most_common())
        if ta != tb and abs(ta - tb) > dung_sai:
            kq["loi"].append(
                f"{c}: tổng {ta} -> {tb}, lệch {tb - ta}; {chi_tiet or 'do dòng thừa, thiếu hoặc sai số cộng dồn'}"
            )
        elif kieu:
            kq["loi"].append(f"{c}: TỔNG KHỚP ({ta}) nhưng {chi_tiet}")
    if lat:
        kq["lat"] = dict(sorted(theo_lat.items(), key=lambda x: -x[1]))
    return kq


def in_ra(kq):
    print(f"Số dòng: nguồn {kq['dong'][0]}, đích {kq['dong'][1]}")
    for loi in kq["loi"]:
        print("LỆCH:", loi)
    for vd in kq["vi_du"]:
        print("  ví dụ", vd)
    if kq["lat"]:
        print(
            "Lát lệch nhiều nhất:",
            ", ".join(f"{k}={n}" for k, n in list(kq["lat"].items())[:8]),
        )
    if not kq["loi"]:
        print("KHỚP")


def tu_kiem():
    def d(chu, can=("id", "tien")):
        return doc(io.StringIO(chu), can)

    goc = d("id,ngay,tien\n1,a,10\n2,a,20\n3,b,0.1\n4,b,\n")
    chay = lambda x, **k: " | ".join(doi_soat(goc, d(x), ["id"], ["tien"], **k)["loi"])  # noqa: E731
    assert chay("id,ngay,tien\n1,a,10.00\n2,a,20\n3,b,0.10\n4,b,\n") == ""
    assert "TỔNG KHỚP" in chay("id,ngay,tien\n1,a,15\n2,a,15\n3,b,0.1\n4,b,\n")
    assert "một bên trống" in chay("id,ngay,tien\n1,a,10\n2,a,20\n3,b,0.1\n4,b,0\n")
    assert "thiếu 1 khóa" in chay("id,ngay,tien\n1,a,10\n2,a,20\n3,b,0.1\n")
    assert "khóa trùng" in chay("id,ngay,tien\n1,a,10\n1,a,10\n2,a,20\n3,b,0.1\n4,b,\n")
    assert "ngược dấu" in chay("id,ngay,tien\n1,a,-10\n2,a,20\n3,b,0.1\n4,b,\n")
    assert (
        chay(
            "id,ngay,tien\n1,a,10.004\n2,a,20\n3,b,0.1\n4,b,\n",
            dung_sai=Decimal("0.01"),
        )
        == ""
    )
    lat = doi_soat(
        goc, d("id,ngay,tien\n1,a,10\n2,a,20\n"), ["id"], ["tien"], lat="ngay"
    )["lat"]
    assert lat == {"b": 2}, lat
    try:
        d("ma,tien\n1,2\n")
    except LoiDauVao:
        pass
    else:
        raise AssertionError("phải báo thiếu cột")
    print("tự kiểm đạt")


def main():
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    p.add_argument("nguon", nargs="?")
    p.add_argument("dich", nargs="?")
    p.add_argument("--khoa", help="cột khóa, cách nhau dấu phẩy")
    p.add_argument("--cot", default="", help="cột cần so giá trị")
    p.add_argument("--lat", help="cột chia lát, ví dụ ngày")
    p.add_argument("--dung-sai", type=Decimal, default=Decimal(0))
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args()
    if a.tu_kiem:
        tu_kiem()
        return 0
    if not (a.nguon and a.dich and a.khoa):
        p.error("cần hai tệp và --khoa")
    khoa = [k.strip() for k in a.khoa.split(",") if k.strip()]
    cot = [c.strip() for c in a.cot.split(",") if c.strip()]
    can = khoa + cot + ([a.lat] if a.lat else [])
    try:
        ds = []
        for ten in (a.nguon, a.dich):
            with open(ten, encoding="utf-8-sig", newline="") as f:
                ds.append(doc(f, can))
    except (OSError, UnicodeDecodeError, LoiDauVao) as loi:
        print(f"Không đọc được: {loi}", file=sys.stderr)
        return 2
    kq = doi_soat(ds[0], ds[1], khoa, cot, a.lat, a.dung_sai)
    in_ra(kq)
    return 1 if kq["loi"] else 0


if __name__ == "__main__":
    sys.exit(main())
