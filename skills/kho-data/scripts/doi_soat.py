#!/usr/bin/env python3
"""Đối soát hai tệp CSV (nguồn và đích) theo khóa, từng dòng và từng lát.

Tổng khớp chưa đủ: một dòng thừa 5 và một dòng thiếu 5 vẫn cho tổng đúng.

    python3 doi_soat.py nguon.csv dich.csv --khoa ma_don --cot tien,thue --lat ngay
    python3 doi_soat.py nguon.csv dich.csv --khoa ma_khach --cot-chu dien_thoai,ma_so_thue
    python3 doi_soat.py --tu-kiem

--cot: ô viết dạng số thường (10, -3.50) so theo giá trị nên 10 bằng 10.00; ô có số 0 đầu,
dạng mũ (12E3) hoặc có chữ thì so nguyên văn. --cot-chu: luôn so nguyên văn, dùng cho mã.
Mã thoát: 0 khớp, 1 có lệch, 2 không đọc được đầu vào hoặc tham số sai.
"""

import argparse
import csv
import io
import re
import sys
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation, getcontext

SO_THUONG = re.compile(r"-?(?:(?:0|[1-9][0-9]*)(?:\.[0-9]*)?|\.[0-9]+)")
NGAN_NGHIN = re.compile(r"-?[1-9][0-9]{0,2}\.[0-9]{3}")
getcontext().prec = 100  # mặc định 28 chữ số làm tròn tổng của số dài rồi báo khớp giả


class LoiDauVao(Exception):
    """Đầu vào thiếu cột, lệch ô hoặc rỗng."""


def doc(tep, can):
    dong = csv.DictReader(tep)
    ten = dong.fieldnames or []
    thieu = [c for c in can if c not in ten]
    if thieu:
        raise LoiDauVao(f"thiếu cột {thieu}; tệp có {dong.fieldnames}")
    trung = [c for c in can if ten.count(c) > 1]
    if trung:
        raise LoiDauVao(f"tiêu đề có cột trùng tên {trung}")
    ds = []
    for d in dong:
        if None in d or None in d.values():
            raise LoiDauVao(
                f"dòng {dong.line_num}: số ô khác tiêu đề ({len(ten)} cột); "
                "kiểm dấu phẩy thập phân chưa bọc nháy"
            )
        ds.append(d)
    if not ds:
        raise LoiDauVao("không có dòng dữ liệu nào; kiểm lại bộ lọc lúc xuất")
    return ds


def chu_thuong(o):
    """Nguyên văn bỏ khoảng trắng hai đầu; None nếu trống."""
    return (o or "").strip() or None


def so(o):
    """Số thập phân đúng tuyệt đối; None nếu trống; giữ chuỗi nếu không phải số viết thường."""
    o = chu_thuong(o)
    return Decimal(o) if o and SO_THUONG.fullmatch(o) else o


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
    x, y = str(a), str(b)
    if x.casefold() == y.casefold():
        return "khác hoa thường"
    if x.lstrip("0") == y.lstrip("0"):
        return "khác số 0 đầu"
    try:
        if Decimal(x) == Decimal(y):
            return "cùng giá trị nhưng khác cách ghi số"
    except InvalidOperation:
        pass
    return "khác chữ hoặc kiểu"


def doi_soat(nguon, dich, khoa, cot, lat=None, dung_sai=Decimal(0), cot_chu=()):
    lay = lambda d: tuple((d[k] or "").strip() for k in khoa)  # noqa: E731
    kq = {
        "dong": (len(nguon), len(dich)),
        "loi": [],
        "lat": {},
        "vi_du": [],
        "chu_y": [],
        "chi_khoa": not (cot or cot_chu),
    }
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

    for c, doi in [(c, so) for c in cot] + [(c, chu_thuong) for c in cot_chu]:
        kieu, mo_ho = Counter(), 0
        for k in a.keys() & b.keys():
            x, y = chu_thuong(a[k][c]), chu_thuong(b[k][c])
            ten = kieu_lech(doi(x), doi(y), dung_sai)
            if not ten and x and y:
                mo_ho += bool(NGAN_NGHIN.fullmatch(x)) != bool(NGAN_NGHIN.fullmatch(y))
            if ten:
                kieu[ten] += 1
                theo_lat[a[k][lat] if lat else ""] += 1
                if len(kq["vi_du"]) < 5:
                    kq["vi_du"].append(f"{k} {c}: {a[k][c]!r} -> {b[k][c]!r}")
        if mo_ho:
            kq["chu_y"].append(
                f"{c}: {mo_ho} ô viết kiểu 1.500 ở một bên được coi là 1,5 nên khớp. Nếu dấu chấm là ngăn nghìn "
                "kiểu Việt Nam thì bên kia đã đọc sai 1.000 lần; xem lại bằng --cot-chu"
            )
        chi_tiet = ", ".join(f"{n} dòng {t}" for t, n in kieu.most_common())
        o = [[doi(d[c]) for d in ds] for ds in (nguon, dich)]
        if any(isinstance(v, str) for ds in o for v in ds):
            # Có ô không phải số thì "tổng" bỏ sót chúng, nêu ra chỉ gây hiểu nhầm.
            if kieu:
                kq["loi"].append(f"{c}: {chi_tiet} (cột có chữ nên không so tổng)")
            continue
        ta, tb = (sum((v for v in ds if v is not None), Decimal(0)) for ds in o)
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
    for chu_y in kq["chu_y"]:
        print("CHÚ Ý:", chu_y)
    if kq["lat"]:
        print(
            "Lát lệch nhiều nhất:",
            ", ".join(f"{k}={n}" for k, n in list(kq["lat"].items())[:8]),
        )
    if not kq["loi"]:
        print(
            "KHỚP KHÓA, chưa so giá trị cột nào (thiếu --cot hoặc --cot-chu)"
            if kq["chi_khoa"]
            else "KHỚP"
        )


def dung_sai(chu):
    """Đọc --dung-sai; sai thì argparse thoát mã 2, không lẫn với mã 1 'có lệch'."""
    if not re.fullmatch(r"[0-9]+(\.[0-9]+)?", chu):
        raise argparse.ArgumentTypeError(
            f"{chu!r} không hợp lệ; cần số không âm, dấu thập phân là dấu chấm, ví dụ 0.01"
        )
    return Decimal(chu)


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

    def cap(x, y, **k):
        n, m = d(f"id,tien\n1,{x}\n"), d(f"id,tien\n1,{y}\n")
        return " | ".join(doi_soat(n, m, ["id"], **(k or {"cot": ["tien"]}))["loi"])

    # Mã không được quy về số: số 0 đầu, dạng mũ, dấu gạch dưới, dấu cộng.
    assert "khác số 0 đầu" in cap("0912345678", "912345678")
    for x, y in (("12E3", "12000"), ("1_000", "1000"), ("+84912", "84912")):
        assert "khác cách ghi số" in cap(x, y), (x, y)
    for x, y in (("-0.50", "-.5"), ("0", "0.00"), ("0912", "0912"), ("1e-05", "1e-05")):
        assert cap(x, y) == "", (x, y)
    assert cap("1.10", "1.1") == ""
    assert "khác cách ghi số" in cap("1.10", "1.1", cot=[], cot_chu=["tien"])
    assert doi_soat(goc, goc, ["id"], [])["chi_khoa"]
    dai = "12345678901234567890123456789012"
    assert "TỔNG KHỚP" not in cap(dai, dai[:-1] + "3")
    for x, y, so_chu_y in (
        ("1.500", "1.5", 1),
        ("1.500", "1.500", 0),
        ("10", "10.0", 0),
    ):
        n, m = d(f"id,tien\n1,{x}\n"), d(f"id,tien\n1,{y}\n")
        kq = doi_soat(n, m, ["id"], ["tien"])
        assert not kq["loi"] and len(kq["chu_y"]) == so_chu_y, (x, y)

    for hong in (
        "ma,tien\n1,2\n",
        "id,tien\n1,10,5\n",
        "id,tien\n1\n",
        "id,tien\n",
        "",
        "id,tien,tien\n1,2,3\n",
    ):
        try:
            d(hong)
        except LoiDauVao:
            continue
        raise AssertionError(f"phải từ chối {hong!r}")
    assert dung_sai("0.01") == Decimal("0.01")
    for hong in ("0,01", "abc", "nan", "-1", "inf"):
        try:
            dung_sai(hong)
        except argparse.ArgumentTypeError:
            continue
        raise AssertionError(f"phải từ chối dung sai {hong!r}")
    print("tự kiểm đạt")


def main():
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    p.add_argument("nguon", nargs="?")
    p.add_argument("dich", nargs="?")
    p.add_argument("--khoa", default="", help="cột khóa, cách nhau dấu phẩy")
    p.add_argument("--cot", default="", help="cột số hoặc chữ cần so giá trị")
    p.add_argument(
        "--cot-chu",
        default="",
        help="cột mã, số điện thoại, mã số thuế: so nguyên văn",
    )
    p.add_argument("--lat", help="cột chia lát, ví dụ ngày")
    p.add_argument("--dung-sai", type=dung_sai, default=Decimal(0))
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args()
    if a.tu_kiem:
        tu_kiem()
        return 0
    khoa, cot, cot_chu = (
        [c.strip() for c in ds.split(",") if c.strip()]
        for ds in (a.khoa, a.cot, a.cot_chu)
    )
    if not (a.nguon and a.dich and khoa):
        p.error("cần hai tệp và --khoa")
    can = khoa + cot + cot_chu + ([a.lat] if a.lat else [])
    ds = []
    for ten in (a.nguon, a.dich):
        try:
            with open(ten, encoding="utf-8-sig", newline="") as f:
                ds.append(doc(f, can))
        except (OSError, UnicodeDecodeError, csv.Error, LoiDauVao) as loi:
            print(f"Không đọc được {ten}: {loi}", file=sys.stderr)
            return 2
    kq = doi_soat(ds[0], ds[1], khoa, cot, a.lat, a.dung_sai, cot_chu)
    in_ra(kq)
    return 1 if kq["loi"] else 0


if __name__ == "__main__":
    sys.exit(main())
