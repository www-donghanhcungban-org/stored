#!/usr/bin/env python3
"""Biểu đồ I-MR, luật Western Electric và năng lực quá trình, chỉ dùng thư viện chuẩn.

Dữ liệu: tệp văn bản, mỗi dòng một số theo THỨ TỰ THỜI GIAN (dấu chấm thập phân,
dòng trống và dòng bắt đầu bằng # được bỏ qua).

Dùng:
  python3 -I spc.py --du-lieu do.txt                          # dựng giới hạn và báo điểm lạ
  python3 -I spc.py --du-lieu moi.txt --tam 10.02 --sigma 0.031   # chấm theo giới hạn ĐÃ KHÓA
  python3 -I spc.py --du-lieu do.txt --lsl 9.9 --usl 10.1     # thêm năng lực quá trình
  python3 -I spc.py --du-lieu do.txt --luat 1                 # chỉ dùng luật vượt 3 sigma
  python3 -I spc.py --du-lieu do.txt --luat 1,2,3,4           # bật đủ bốn luật (mặc định 1,4)
  python3 -I spc.py --tu-kiem

Luật (điểm hiện tại phải tự nằm trong vùng thì mới báo tại điểm đó):
  1  một điểm vượt 3 sigma
  2  ít nhất 2 trong 3 điểm liên tiếp vượt 2 sigma, cùng một phía
  3  ít nhất 4 trong 5 điểm liên tiếp vượt 1 sigma, cùng một phía
  4  8 điểm liên tiếp cùng một phía đường tâm (điểm nằm đúng đường tâm cắt chuỗi)

Mã thoát tính cả hai biểu đồ: 0 không có điểm báo, 2 có điểm báo, 1 đầu vào sai.
Riêng biểu đồ khoảng di động (MR) đã báo nhầm khoảng 1% số điểm dù quá trình ổn định.
"""

import argparse
import contextlib
import io
import math
import random
import statistics
import sys
import tempfile
from pathlib import Path

D2 = 1.128  # khoảng di động hai điểm
D4 = 3.267


class BoDoc(argparse.ArgumentParser):
    """argparse thoát mã 2 khi tham số sai; ở đây 2 nghĩa là có điểm báo."""

    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(1, f"lỗi: {message} (số thập phân dùng dấu chấm)\n")


def gioi_han(x: list[float]) -> dict:
    """Tâm, sigma ngắn hạn (MR trung bình / d2) và giới hạn của hai biểu đồ."""
    if len(x) < 2:
        raise ValueError("cần ít nhất 2 điểm")
    mr = [abs(b - a) for a, b in zip(x, x[1:])]
    mr_tb = statistics.fmean(mr)
    if mr_tb == 0:
        raise ValueError(
            "mọi giá trị bằng nhau: dụng cụ đo quá thô hoặc số bị chép, không dựng được giới hạn"
        )
    return {
        "tam": statistics.fmean(x),
        "sigma": mr_tb / D2,
        "mr": mr,
        "mr_tb": mr_tb,
        "mr_tren": D4 * mr_tb,
    }


def luat_western_electric(x, tam, sigma, luat=(1, 2, 3, 4)) -> dict[int, list[int]]:
    """Trả {vị trí điểm (đếm từ 1): [luật vi phạm]}."""
    if not (math.isfinite(tam) and math.isfinite(sigma) and sigma > 0):
        raise ValueError("tâm và sigma phải hữu hạn, sigma phải dương")
    # Làm tròn để điểm nằm ĐÚNG giới hạn không bị báo do sai số dấu phẩy động.
    z = [round((v - tam) / sigma, 9) for v in x]
    ra: dict[int, list[int]] = {}

    def dem(i, cua_so, nguong, phia):
        """Số điểm vượt ngưỡng về một phía trong `cua_so` điểm kết thúc tại i."""
        return sum(1 for v in z[max(0, i - cua_so + 1) : i + 1] if phia * v > nguong)

    for i, v in enumerate(z):
        for phia in (1, -1):
            if 1 in luat and phia * v > 3:
                ra.setdefault(i + 1, []).append(1)
            if 2 in luat and phia * v > 2 and dem(i, 3, 2, phia) >= 2:
                ra.setdefault(i + 1, []).append(2)
            if 3 in luat and phia * v > 1 and dem(i, 5, 1, phia) >= 4:
                ra.setdefault(i + 1, []).append(3)
            if 4 in luat and dem(i, 8, 0, phia) == 8:
                ra.setdefault(i + 1, []).append(4)
    return ra


def nang_luc(x, sigma_ngan, lsl=None, usl=None) -> dict:
    """Cp, Cpk theo sigma ngắn hạn; Pp, Ppk theo độ lệch chuẩn của toàn bộ số liệu.

    Cận dưới 95% (một phía) của Ppk theo xấp xỉ chuẩn thường dùng, tính cho
    n điểm; chỉ hợp lý khi số liệu gần chuẩn và n không quá nhỏ.
    """
    if lsl is None and usl is None:
        raise ValueError("cần ít nhất một giới hạn quy cách")
    if lsl is not None and usl is not None and lsl >= usl:
        raise ValueError("--lsl phải nhỏ hơn --usl")
    if len(x) < 2:
        raise ValueError("cần ít nhất 2 điểm để tính năng lực")
    n, tb, s = len(x), statistics.fmean(x), statistics.stdev(x)
    if s == 0 or sigma_ngan <= 0:
        raise ValueError("không có dao động, không tính được năng lực")

    def chi_so(sigma):
        hai_ben = (
            (usl - lsl) / (6 * sigma) if lsl is not None and usl is not None else None
        )
        mot_ben = [(usl - tb) / (3 * sigma)] if usl is not None else []
        mot_ben += [(tb - lsl) / (3 * sigma)] if lsl is not None else []
        return hai_ben, min(mot_ben)

    cp, cpk = chi_so(sigma_ngan)
    pp, ppk = chi_so(s)
    z95 = statistics.NormalDist().inv_cdf(0.95)
    return {
        "n": n,
        "cp": cp,
        "cpk": cpk,
        "pp": pp,
        "ppk": ppk,
        "ppk_can_duoi": ppk - z95 * math.sqrt(1 / (9 * n) + ppk**2 / (2 * (n - 1))),
        "ngoai_quy_cach": sum(
            (lsl is not None and v < lsl) or (usl is not None and v > usl) for v in x
        ),
    }


def doc_so(duong_dan: str) -> list[float]:
    ra = []
    with open(duong_dan, encoding="utf-8-sig") as f:
        for so, dong in enumerate(f, 1):
            dong = dong.strip()
            if not dong or dong.startswith("#"):
                continue
            try:
                v = float(dong)
            except ValueError:
                raise ValueError(
                    f"dòng {so}: `{dong}` không phải số (dùng dấu chấm thập phân)"
                ) from None
            if not math.isfinite(v):
                raise ValueError(f"dòng {so}: giá trị không hữu hạn")
            ra.append(v)
    return ra


def chay(so_lieu: str, *tham_so: str) -> tuple[int, str]:
    """Chạy cả lệnh trên một tệp tạm, trả (mã thoát, mọi thứ đã in)."""
    ra = io.StringIO()
    with tempfile.TemporaryDirectory() as thu_muc:
        tep = Path(thu_muc) / "so.txt"
        tep.write_text(so_lieu, encoding="utf-8")
        with contextlib.redirect_stdout(ra), contextlib.redirect_stderr(ra):
            try:
                ma = main(["--du-lieu", str(tep), *tham_so])
            except SystemExit as thoat:
                ma = thoat.code
    return ma, ra.getvalue()


def tu_kiem() -> None:
    def bao(z, *luat):
        return luat_western_electric(z, 0, 1, luat)

    # Luật 1: đúng bằng 3 sigma thì chưa báo.
    assert (
        bao([3.0], 1) == {}
        and bao([3.001], 1) == {1: [1]}
        and bao([-3.001], 1) == {1: [1]}
    )
    assert luat_western_electric([10.06], 10.0, 0.02, (1,)) == {}
    # Luật 2: 1/3 không báo; 2/3 báo dù điểm giữa bình thường; khác phía không cộng; cách 3 không báo.
    assert bao([2.1, 0, 0], 2) == {}
    assert bao([2.1, 0, 2.1], 2) == {3: [2]}
    assert bao([2.1, 2.1], 2) == {2: [2]}
    assert bao([2.1, 0, -2.1], 2) == {}
    assert bao([2.1, 0, 0, 2.1], 2) == {}
    # Điểm hiện tại đã về trong vùng thì không báo tại điểm đó.
    assert bao([2.1, 2.1, 0], 2) == {2: [2]}
    # Luật 3: 3/5 không báo; 4/5 báo; bốn điểm rải trong sáu điểm thì không.
    assert bao([1.1, 1.1, 0, 0, 1.1], 3) == {}
    assert bao([1.1, 1.1, 0, 1.1, 1.1], 3) == {5: [3]}
    assert bao([1.1, 0, 1.1, 0, 1.1, 1.1], 3) == {}
    # Luật 4: 7 điểm chưa báo, 8 điểm báo; điểm đúng tâm hoặc đổi phía cắt chuỗi.
    assert bao([0.5] * 7, 4) == {}
    assert bao([0.5] * 8, 4) == {8: [4]} and bao([-0.5] * 9, 4) == {8: [4], 9: [4]}
    assert bao([0.5] * 7 + [0] + [0.5] * 7, 4) == {}
    assert bao([0.5] * 7 + [-0.5] + [0.5] * 7, 4) == {}
    # Đếm báo nhầm trên số ngẫu nhiên: 3 sigma khoảng 1/370; đủ bốn luật nhiều hơn hẳn.
    rng = random.Random(7)
    z = [rng.gauss(0, 1) for _ in range(200_000)]
    ty_le = len(bao(z, 1)) / len(z)
    assert 1 / 420 < ty_le < 1 / 330
    assert len(bao(z, 1, 2, 3, 4)) / len(z) > 3 * ty_le
    # Giới hạn tính tay: MR = 2, 1, 3 nên trung bình là 2.
    g = gioi_han([10, 12, 11, 14])
    assert (
        g["mr"] == [2, 1, 3]
        and abs(g["sigma"] - 2 / 1.128) < 1e-12
        and abs(g["tam"] - 11.75) < 1e-12
    )
    # Năng lực: sigma 1, tâm lệch 1 về phía trên, quy cách ±6.
    x = [0.0, 1.0, 2.0]
    k = nang_luc(x, 1.0, -6, 6)
    assert abs(k["cp"] - 2) < 1e-12 and abs(k["cpk"] - 5 / 3) < 1e-12
    assert abs(k["ppk"] - 5 / 3) < 1e-12 and k["ppk_can_duoi"] < k["ppk"]
    assert nang_luc(x, 1.0, usl=6)["cp"] is None  # quy cách một phía không có Cp
    # Quá trình trôi: ngắn hạn đẹp, dài hạn xấu.
    troi = [i * 0.1 + (0.1 if i % 2 else 0) for i in range(60)]
    k = nang_luc(troi, gioi_han(troi)["sigma"], -2, 8)
    assert k["cpk"] > 3 * k["ppk"]
    for hong in (
        lambda: gioi_han([5, 5, 5]),
        lambda: gioi_han([1]),
        lambda: nang_luc(x, 1.0, 6, -6),
        lambda: nang_luc([1.0], 1.0, 0, 2),
        lambda: luat_western_electric([1], 0, float("nan")),
    ):
        try:
            hong()
        except ValueError:
            continue
        raise AssertionError("phải báo lỗi với đầu vào không tính được")
    # Giới hạn đã khóa: một điểm, hay nhiều điểm bằng nhau, vẫn phải chấm được.
    khoa = ("--tam", "10.02", "--sigma", "0.031")
    for so_lieu in ("10.50", "10.50\n10.50\n10.50"):
        ma, chu = chay(so_lieu, *khoa)
        assert ma == 2 and "điểm 1 = 10.5: luật 1" in chu, chu
    ma, chu = chay("10.03", *khoa)
    assert ma == 0 and "MR: chưa có" in chu, chu
    # Chưa đủ số để tính năng lực thì vẫn không được nuốt điểm báo.
    ma, chu = chay("10.50", *khoa, "--usl", "10.1")
    assert ma == 2 and "chưa tính được năng lực" in chu, chu
    # Năng lực phải dùng đúng sigma đang in: 0,2 / (6 × 0,03) = 1,11.
    ma, chu = chay(
        "10.00\n10.01\n9.99",
        "--tam",
        "10",
        "--sigma",
        "0.03",
        "--lsl",
        "9.9",
        "--usl",
        "10.1",
    )
    assert ma == 0 and "(sigma 0.03, đã khóa): Cp 1.11" in chu, chu
    # Đầu vào sai luôn là mã 1, không lẫn với mã 2; nan không được thành "không có điểm báo".
    for sai in (
        ("--usl", "10,1"),
        ("--tam", "10", "--sigma", "nan"),
        ("--tam", "nan", "--sigma", "1"),
        ("--tam", "10", "--sigma", "0"),
        ("--lsl", "nan", "--usl", "10.1"),
        ("--usl", "inf"),
        (*khoa, "--lsl", "11", "--usl", "10"),
        ("--luat", "5"),
    ):
        ma, chu = chay("10.0\n10.1\n10.0", *sai)
        assert ma == 1 and "lỗi: " in chu, (sai, ma, chu)
    assert chay("", *khoa)[0] == 1 and chay("10.5")[0] == 1
    # Mặc định chỉ bật luật 1 và 4; luật đang dùng phải hiện ra.
    hai_tren_ba = "2.1\n0\n2.1"
    ma, chu = chay(hai_tren_ba, "--tam", "0", "--sigma", "1")
    assert ma == 0 and "luật 1, 4" in chu, chu
    ma, chu = chay(hai_tren_ba, "--tam", "0", "--sigma", "1", "--luat", "1,2,3,4")
    assert ma == 2 and "điểm 3 = 2.1: luật 2" in chu, chu
    # Chỉ khoảng di động vượt: vẫn báo, và nói rõ tỷ lệ báo nhầm của riêng nó.
    ma, chu = chay("-2\n2", "--tam", "0", "--sigma", "1")
    assert ma == 2 and "MR vượt giới hạn tại điểm 2 " in chu, chu
    assert "báo nhầm khoảng 1%" in chu, chu
    print("tự kiểm: đạt")


def main(argv=None) -> int:
    p = BoDoc(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--du-lieu", help="tệp số, mỗi dòng một giá trị")
    p.add_argument("--tam", type=float, help="đường tâm đã khóa")
    p.add_argument("--sigma", type=float, help="sigma ngắn hạn đã khóa")
    p.add_argument(
        "--luat", default="1,4", help="các luật dùng (mặc định 1,4; bật đủ: 1,2,3,4)"
    )
    p.add_argument("--lsl", type=float, help="giới hạn quy cách dưới")
    p.add_argument("--usl", type=float, help="giới hạn quy cách trên")
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args(argv)
    if a.tu_kiem:
        tu_kiem()
        return 0
    try:
        if not a.du_lieu:
            raise ValueError("cần --du-lieu")
        if (a.tam is None) != (a.sigma is None):
            raise ValueError("--tam và --sigma phải đi cùng nhau")
        for ten in ("tam", "sigma", "lsl", "usl"):
            v = getattr(a, ten)
            if v is not None and not math.isfinite(v):
                raise ValueError(f"--{ten} phải là số hữu hạn")
        if a.lsl is not None and a.usl is not None and a.lsl >= a.usl:
            raise ValueError("--lsl phải nhỏ hơn --usl")
        luat = tuple(sorted({int(v) for v in a.luat.split(",")}))
        if not set(luat) <= {1, 2, 3, 4}:
            raise ValueError("--luat chỉ nhận 1, 2, 3, 4")
        x = doc_so(a.du_lieu)
        if not x:
            raise ValueError("tệp không có số nào")
        khoa = a.tam is not None
        if khoa:
            # Chấm số mới: không dựng gì từ chính nó, nên một điểm cũng đủ.
            tam, sigma = a.tam, a.sigma
            mr = [abs(sau - truoc) for truoc, sau in zip(x, x[1:])]
        else:
            g = gioi_han(x)
            tam, sigma, mr = g["tam"], g["sigma"], g["mr"]
        mr_tren = D4 * D2 * sigma
        diem = luat_western_electric(x, tam, sigma, luat)
        k, vi_sao = None, None
        if a.lsl is not None or a.usl is not None:
            try:
                k = nang_luc(x, sigma, a.lsl, a.usl)
            except ValueError as loi:
                vi_sao = loi  # vẫn phải in điểm báo đã tìm thấy
    except (OSError, ValueError) as loi:
        print(f"lỗi: {loi}", file=sys.stderr)
        return 1

    print(
        f"{len(x)} điểm · giới hạn {'đã khóa' if khoa else 'dựng từ chính số liệu này'}"
        f" · luật {', '.join(map(str, luat))}"
    )
    print(
        f"I : tâm {tam:.6g} · dưới {tam - 3 * sigma:.6g} · trên {tam + 3 * sigma:.6g} · sigma ngắn hạn {sigma:.6g}"
    )
    if mr:
        print(f"MR: trung bình {statistics.fmean(mr):.6g} · trên {mr_tren:.6g}")
    else:
        print("MR: chưa có (mới một điểm)")
    for vi_tri, ds in diem.items():
        print(f"điểm {vi_tri} = {x[vi_tri - 1]:.6g}: luật {', '.join(map(str, ds))}")
    mr_ngoai = [i + 2 for i, v in enumerate(mr) if v > mr_tren * (1 + 1e-9)]
    if mr_ngoai:
        print(
            "MR vượt giới hạn tại điểm",
            ", ".join(map(str, mr_ngoai)),
            "(riêng MR báo nhầm khoảng 1% số điểm dù quá trình ổn định)",
        )
    on_dinh = not diem and not mr_ngoai
    print(
        "kết luận:",
        "không có điểm báo" if on_dinh else "CÓ điểm báo, tìm nguyên nhân trước",
    )
    if not khoa and len(x) < 20:
        print("cảnh báo: dưới 20 điểm, giới hạn chỉ là tạm", file=sys.stderr)
    if vi_sao:
        print(f"cảnh báo: chưa tính được năng lực: {vi_sao}", file=sys.stderr)
    if k:

        def so(v):
            return "không có" if v is None else f"{v:.2f}"

        print(
            f"ngắn hạn (sigma {sigma:.6g}{', đã khóa' if khoa else ''}):"
            f" Cp {so(k['cp'])} · Cpk {so(k['cpk'])}"
        )
        print(
            f"toàn bộ : Pp {so(k['pp'])} · Ppk {so(k['ppk'])} · cận dưới 95% của Ppk {k['ppk_can_duoi']:.2f}"
        )
        print(f"ngoài quy cách trong mẫu: {k['ngoai_quy_cach']}/{k['n']}")
        if not on_dinh:
            print(
                "cảnh báo: còn điểm báo; tìm nguyên nhân hoặc ghi 'chưa rõ' cho từng điểm "
                "trước khi dùng các chỉ số này để kết luận",
                file=sys.stderr,
            )
        if k["n"] < 50:
            print(
                "cảnh báo: dưới 50 điểm, khoảng tin cậy còn rất rộng", file=sys.stderr
            )
    return 0 if on_dinh else 2


if __name__ == "__main__":
    raise SystemExit(main())
