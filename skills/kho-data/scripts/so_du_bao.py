#!/usr/bin/env python3
"""So hai lần dự báo chỉ trên các điểm mà cả hai cùng có.

Mỗi tệp CSV một dòng một dự báo, cột: chuoi,diem_cat,do_xa,thuc_te,du_bao
(tùy chọn: thap,cao là hai đầu khoảng). Tệp B thường là mốc "bằng cùng kỳ".

    python3 so_du_bao.py model.csv moc.csv [--khoang 80]
    python3 so_du_bao.py --tu-kiem

Mã thoát: 0 so được, 1 dữ liệu không so được, 2 không đọc được tệp.
"""

import argparse
import csv
import io
import math
import sys
from collections import defaultdict


class KhongSoDuoc(Exception):
    """Dữ liệu trùng khóa, không hữu hạn hoặc hai bên khác giá trị thật."""


def doc(tep, ten):
    kq = {}
    bang = csv.DictReader(tep)
    cot = bang.fieldnames or []
    if len(set(cot)) != len(cot):
        raise KhongSoDuoc(f"{ten}: tiêu đề có cột trùng tên {cot}")
    for d in bang:
        i = bang.line_num
        if None in d or None in d.values():
            raise KhongSoDuoc(
                f"{ten} dòng {i}: số ô khác tiêu đề ({len(cot)} cột); "
                "kiểm dấu phẩy thập phân chưa bọc nháy"
            )
        try:
            khoa = (d["chuoi"], d["diem_cat"], int(d["do_xa"]))
            y, f = float(d["thuc_te"]), float(d["du_bao"])
            khoang = (
                (float(d["thap"]), float(d["cao"]))
                if d.get("thap") and d.get("cao")
                else None
            )
        except KeyError as loi:
            raise KhongSoDuoc(f"{ten}: thiếu cột {loi}") from loi
        except (TypeError, ValueError) as loi:
            raise KhongSoDuoc(f"{ten} dòng {i}: {loi}") from loi
        if not all(map(math.isfinite, (y, f, *(khoang or ())))):
            raise KhongSoDuoc(f"{ten} dòng {i}: có NaN hoặc vô cực")
        if khoa in kq:
            raise KhongSoDuoc(f"{ten} dòng {i}: trùng {khoa}")
        kq[khoa] = (y, f, khoang)
    if not kq:
        raise KhongSoDuoc(f"{ten}: rỗng")
    return kq


def mae(bang, khoa):
    khoa = list(khoa)
    return sum(abs(bang[k][1] - bang[k][0]) for k in khoa) / len(khoa) if khoa else None


def so_sanh(a, b):
    chung = a.keys() & b.keys()
    if not chung:
        raise KhongSoDuoc("hai tệp không có điểm nào chung")
    khac = [
        k
        for k in chung
        if not math.isclose(a[k][0], b[k][0], rel_tol=1e-9, abs_tol=1e-9)
    ]
    if khac:
        raise KhongSoDuoc(
            f"{len(khac)} điểm có giá trị thật khác nhau, ví dụ {khac[0]}"
        )
    theo_xa, theo_cat = defaultdict(list), defaultdict(list)
    for k in chung:
        theo_xa[k[2]].append(k)
        theo_cat[k[1]].append(k)
    tong_y = sum(abs(a[k][0]) for k in chung)
    co_khoang = [k for k in chung if a[k][2]]
    return {
        "chung": len(chung),
        "chi_a": len(a.keys() - b.keys()),
        "chi_b": len(b.keys() - a.keys()),
        "rieng": (mae(a, a), mae(b, b)),
        "cap": (mae(a, chung), mae(b, chung)),
        "wape": tuple(
            sum(abs(t[k][1] - t[k][0]) for k in chung) / tong_y if tong_y else None
            for t in (a, b)
        ),
        "lech": tuple(
            sum(t[k][1] - t[k][0] for k in chung) / len(chung) for t in (a, b)
        ),
        "xa": {
            h: (len(ks), mae(a, ks), mae(b, ks)) for h, ks in sorted(theo_xa.items())
        },
        "thang": sum(mae(a, ks) < mae(b, ks) for ks in theo_cat.values()),
        "so_cat": len(theo_cat),
        "phu": sum(a[k][2][0] <= a[k][0] <= a[k][2][1] for k in co_khoang)
        / len(co_khoang)
        if co_khoang
        else None,
    }


def in_ra(r, khoang):
    f = lambda x: "không tính được" if x is None else f"{x:.4g}"  # noqa: E731
    print(f"Điểm chung {r['chung']}; chỉ A có {r['chi_a']}; chỉ B có {r['chi_b']}")
    print(f"MAE trên điểm chung: A {f(r['cap'][0])}, B {f(r['cap'][1])}")
    if r["chi_a"] or r["chi_b"]:
        print(
            f"MAE tính riêng (KHÔNG dùng để kết luận): A {f(r['rieng'][0])}, B {f(r['rieng'][1])}"
        )
    print(
        f"WAPE: A {f(r['wape'][0])}, B {f(r['wape'][1])}; lệch trung bình: A {f(r['lech'][0])}, B {f(r['lech'][1])}"
    )
    print(f"A thắng B ở {r['thang']}/{r['so_cat']} điểm cắt")
    for h, (n, x, y) in r["xa"].items():
        print(f"  độ xa {h}: n={n}, A {f(x)}, B {f(y)}")
    if r["phu"] is not None:
        print(f"Khoảng {khoang}% của A phủ thật {100 * r['phu']:.0f}%")


def tu_kiem():
    dau = "chuoi,diem_cat,do_xa,thuc_te,du_bao\n"
    a = doc(io.StringIO(dau + "x,t1,1,10,12\nx,t2,1,10,12\n"), "A")
    b = doc(io.StringIO(dau + "x,t1,1,10,11\nx,t2,1,10,11\nx,t0,1,10,30\n"), "B")
    r = so_sanh(a, b)
    # Tính riêng thì A (2) trông hơn B (7,33); trên điểm chung B mới tốt hơn.
    assert r["rieng"][0] < r["rieng"][1] and r["cap"] == (2.0, 1.0), r
    assert (r["chung"], r["chi_a"], r["chi_b"], r["thang"]) == (2, 0, 1, 0)
    k = doc(
        io.StringIO(
            "chuoi,diem_cat,do_xa,thuc_te,du_bao,thap,cao\nx,t,1,0,1,-1,2\nx,t,2,9,1,-1,2\n"
        ),
        "A",
    )
    r = so_sanh(k, k)
    assert r["phu"] == 0.5 and r["wape"][0] == 1.0
    khong = doc(io.StringIO(dau + "x,t,1,0,1\n"), "A")
    assert so_sanh(khong, khong)["wape"][0] is None
    for hong in (
        "x,t,1,10,nan\n",
        "x,t,1,1,1\nx,t,1,1,1\n",
        "x,t,1,,1\n",
        "",
        "x,t,1,10,5,11,2\n",  # 10,5 và 11,2 viết dấu phẩy, không bọc nháy
        "x,t,1,10\n",
    ):
        try:
            doc(io.StringIO(dau + hong), "A")
        except KhongSoDuoc:
            continue
        raise AssertionError(f"phải từ chối {hong!r}")
    try:
        so_sanh(a, doc(io.StringIO(dau + "x,t1,1,99,11\n"), "B"))
    except KhongSoDuoc:
        pass
    else:
        raise AssertionError("phải từ chối khi giá trị thật khác nhau")
    print("tự kiểm đạt")


def main():
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    p.add_argument("a", nargs="?")
    p.add_argument("b", nargs="?")
    p.add_argument(
        "--khoang", type=int, default=80, help="mức danh nghĩa của khoảng thap-cao"
    )
    p.add_argument("--tu-kiem", action="store_true")
    n = p.parse_args()
    if n.tu_kiem:
        tu_kiem()
        return 0
    if not (n.a and n.b):
        p.error("cần hai tệp")
    try:
        bang = []
        for ten in (n.a, n.b):
            with open(ten, encoding="utf-8-sig", newline="") as f:
                bang.append(doc(f, ten))
        in_ra(so_sanh(*bang), n.khoang)
    except KhongSoDuoc as loi:
        print(f"Không so được: {loi}", file=sys.stderr)
        return 1
    except (OSError, UnicodeDecodeError, csv.Error) as loi:
        print(f"Không đọc được: {loi}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
