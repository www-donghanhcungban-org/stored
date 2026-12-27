#!/usr/bin/env python3
"""Gợi ý kinh tuyến trục và múi chiếu của một cặp tọa độ phẳng ở Việt Nam.

Cho một cặp số chưa rõ hệ và vị trí gần đúng của hiện trường (đọc trên bản đồ),
script thử mọi kinh tuyến trục cách nhau 15 phút với múi 3 độ (hệ số 0,9999),
các múi UTM 6 độ (hệ số 0,9996), cả hai thứ tự cột, rồi xếp theo khoảng cách.

ĐÂY LÀ GỢI Ý, KHÔNG PHẢI BẰNG CHỨNG. Script bỏ qua phép dời gốc giữa VN-2000 và
WGS 84 (cỡ một, hai trăm mét) và không thử HN-72 (số HN-72 vẫn khớp nhầm thành
VN-2000, lệch vài trăm mét), nên không thay được việc hỏi người giao dữ liệu và
kiểm bằng điểm khống chế.

Dùng:
  python3 -I doan_he_toa_do.py --cap 1192000 603000 --kinh-do 106.70 --vi-do 10.78
  python3 -I doan_he_toa_do.py --tu-kiem

Số thập phân dùng dấu chấm: 1192480,25 viết là 1192480.25.
Mã thoát: 0 có ứng viên, 2 không có ứng viên trong bán kính, 1 đầu vào sai.
"""

import argparse
import contextlib
import io
import math
import sys

BAN_TRUC = 6378137.0  # elipxoit WGS 84, VN-2000 dùng cùng kích thước
DO_DET = 1 / 298.257223563
DICH_DONG = 500000.0
_N = DO_DET / (2 - DO_DET)
_E = math.sqrt(DO_DET * (2 - DO_DET))
_A = BAN_TRUC / (1 + _N) * (1 + _N**2 / 4 + _N**4 / 64)
_ALPHA = (
    _N / 2 - 2 * _N**2 / 3 + 5 * _N**3 / 16 + 41 * _N**4 / 180,
    13 * _N**2 / 48 - 3 * _N**3 / 5 + 557 * _N**4 / 1440,
    61 * _N**3 / 240 - 103 * _N**4 / 140,
    49561 * _N**4 / 161280,
)
_BETA = (
    _N / 2 - 2 * _N**2 / 3 + 37 * _N**3 / 96 - _N**4 / 360,
    _N**2 / 48 + _N**3 / 15 - 437 * _N**4 / 1440,
    17 * _N**3 / 480 - 37 * _N**4 / 840,
    4397 * _N**4 / 161280,
)


class BoDoc(argparse.ArgumentParser):
    """argparse thoát mã 2 khi tham số sai; ở đây 2 nghĩa là không có ứng viên."""

    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(
            1,
            f"lỗi: {message} (số thập phân dùng dấu chấm: 1192480,25 viết là 1192480.25)\n",
        )


def _tan_bao_giac(vi_do: float) -> float:
    s = math.sin(vi_do)
    return math.sinh(math.asinh(math.tan(vi_do)) - _E * math.atanh(_E * s))


def chieu(kinh, vi, truc, k0, dich_dong=DICH_DONG):
    """Độ sang (đông, bắc) theo Mercator ngang, chuỗi Krüger."""
    lam, phi = math.radians(kinh - truc), math.radians(vi)
    t = _tan_bao_giac(phi)
    xi = math.atan2(t, math.cos(lam))
    eta = math.asinh(math.sin(lam) / math.hypot(t, math.cos(lam)))
    x, y = eta, xi
    for j, a in enumerate(_ALPHA, 1):
        x += a * math.cos(2 * j * xi) * math.sinh(2 * j * eta)
        y += a * math.sin(2 * j * xi) * math.cosh(2 * j * eta)
    return dich_dong + k0 * _A * x, k0 * _A * y


def chieu_nguoc(dong, bac, truc, k0, dich_dong=DICH_DONG):
    """(đông, bắc) sang (kinh độ, vĩ độ), đơn vị độ."""
    xi0, eta0 = bac / (k0 * _A), (dong - dich_dong) / (k0 * _A)
    xi, eta = xi0, eta0
    for j, b in enumerate(_BETA, 1):
        xi -= b * math.sin(2 * j * xi0) * math.cosh(2 * j * eta0)
        eta -= b * math.cos(2 * j * xi0) * math.sinh(2 * j * eta0)
    chi = math.asin(math.sin(xi) / math.cosh(eta))
    lam = math.atan2(math.sinh(eta), math.cos(xi))
    phi = chi
    for _ in range(12):
        phi = math.asin(
            math.tanh(math.asinh(math.tan(chi)) + _E * math.atanh(_E * math.sin(phi)))
        )
    return truc + math.degrees(lam), math.degrees(phi)


def khoang_cach(kinh1, vi1, kinh2, vi2):
    """Khoảng cách trên mặt cầu, mét. Đủ dùng để xếp hạng ứng viên."""
    p1, p2 = math.radians(vi1), math.radians(vi2)
    dk = math.radians(kinh2 - kinh1)
    h = (
        math.sin((p2 - p1) / 2) ** 2
        + math.cos(p1) * math.cos(p2) * math.sin(dk / 2) ** 2
    )
    return 2 * 6371000 * math.asin(math.sqrt(h))


def cac_he():
    for phut in range(102 * 60, 110 * 60 + 1, 15):
        yield "múi 3 độ", phut / 60, 0.9999
    for truc in (99.0, 105.0, 111.0):
        yield f"UTM múi {int((truc + 183) / 6)}", truc, 0.9996


def doan(so1, so2, kinh, vi, ban_kinh):
    """Danh sách ứng viên (khoảng cách, tên, kinh tuyến trục, k0, thứ tự cột)."""
    ra = []
    for thu_tu, dong, bac in (
        ("cột 1 = Bắc, cột 2 = Đông", so2, so1),
        ("cột 1 = Đông, cột 2 = Bắc", so1, so2),
    ):
        if not (0 < dong < 1_000_000 and 500_000 < bac < 3_000_000):
            continue
        for ten, truc, k0 in cac_he():
            k, v = chieu_nguoc(dong, bac, truc, k0)
            d = khoang_cach(k, v, kinh, vi)
            if d <= ban_kinh:
                ra.append((d, ten, truc, k0, thu_tu))
    return sorted(ra)


def loi_nhac(ung_vien) -> list[str]:
    """Nói đúng lý do vì sao còn nhiều ứng viên."""
    he = {(truc, k0) for _, _, truc, k0, _ in ung_vien}
    truc = {t for t, _ in he}
    ra = []
    if len(truc) > 1:
        ra.append(
            "nhiều kinh tuyến trục: trục lệch 15 phút kéo vị trí đi khoảng 27 km; "
            "lấy vị trí hiện trường chính xác hơn rồi thu nhỏ --ban-kinh"
        )
    if len(he) > len(truc):
        ra.append(
            "cùng trục khác hệ số chiếu: chỉ lệch vài trăm mét, "
            "phải dùng điểm khống chế để phân định"
        )
    return ra


def do_phut(do: float) -> str:
    phut = round(do * 60)
    return f"{phut // 60}°{phut % 60:02d}'"


def tu_kiem() -> None:
    # Hai mốc độ dài cung kinh tuyến của elipxoit WGS 84.
    assert abs(chieu(105, 45, 105, 1, 0)[1] - 4984944.378) < 0.001
    assert abs(chieu(105, 90 - 1e-9, 105, 1, 0)[1] - 10001965.729) < 0.001
    # Trên kinh tuyến trục, tọa độ đông đúng bằng số dời.
    assert abs(chieu(105.75, 21, 105.75, 0.9999)[0] - 500000) < 1e-6
    # Đi rồi về, trong và ngoài múi, sai dưới 0,1 mm.
    for kinh, vi, truc in (
        (106.7, 10.78, 105.75),
        (103.0, 22.3, 105.0),
        (109.2, 12.2, 108.25),
    ):
        dong, bac = chieu(kinh, vi, truc, 0.9999)
        k, v = chieu_nguoc(dong, bac, truc, 0.9999)
        assert (
            khoang_cach(k, v, kinh, vi) < 1e-3
            and abs(v - vi) < 1e-9
            and abs(k - kinh) < 1e-9
        )
    # Bảo giác: tỷ lệ theo kinh tuyến và vĩ tuyến bằng nhau, hai hướng vuông góc.
    kinh, vi, h = 107.0, 16.0, 1e-4
    s = math.sin(math.radians(vi))
    w = math.sqrt(1 - (_E * s) ** 2)
    m, n = BAN_TRUC * (1 - _E**2) / w**3, BAN_TRUC / w
    e1, n1 = chieu(kinh, vi - h, 105, 1)
    e2, n2 = chieu(kinh, vi + h, 105, 1)
    e3, n3 = chieu(kinh - h, vi, 105, 1)
    e4, n4 = chieu(kinh + h, vi, 105, 1)
    r = 2 * math.radians(h)
    theo_vi = ((e2 - e1) / r / m, (n2 - n1) / r / m)
    theo_kinh = (
        (e4 - e3) / r / (n * math.cos(math.radians(vi))),
        (n4 - n3) / r / (n * math.cos(math.radians(vi))),
    )
    assert (
        abs(theo_vi[1] - theo_kinh[0]) < 1e-6 and abs(theo_vi[0] + theo_kinh[1]) < 1e-6
    )
    # Nhận lại đúng trục và đúng thứ tự cột, kể cả khi bị đảo cột.
    dong, bac = chieu(106.70, 10.78, 105.75, 0.9999)
    tot = doan(bac, dong, 106.70, 10.78, 5000)[0]
    assert tot[2] == 105.75 and tot[3] == 0.9999 and tot[4].startswith("cột 1 = Bắc")
    assert doan(dong, bac, 106.70, 10.78, 5000)[0][4].startswith("cột 1 = Đông")
    # Trục lệch 15 phút kéo vị trí đi khoảng 27 km: không được lọt vào bán kính 5 km.
    assert all(u[2] in (105.75,) for u in doan(bac, dong, 106.70, 10.78, 5000))
    # Vị trí sai hẳn thì không bịa ứng viên.
    assert doan(bac, dong, 105.85, 21.03, 5000) == []
    # Lời nhắc theo đúng loại nhầm: khác trục, hay cùng trục khác hệ số.
    khac_truc = loi_nhac(doan(1192480.25, 597310.60, 106.65, 10.8, 30000))
    assert len(khac_truc) == 1 and "nhiều kinh tuyến trục" in khac_truc[0]
    dong, bac = chieu(105.5, 21.0, 105.0, 0.9999)
    khac_he_so = loi_nhac(doan(bac, dong, 105.5, 21.0, 5000))
    assert len(khac_he_so) == 1 and "cùng trục khác hệ số" in khac_he_so[0]
    assert loi_nhac(doan(1192480.25, 597310.60, 106.65, 10.8, 5000)) == []
    # Đầu vào sai luôn là mã 1, không lẫn với mã 2 (không có ứng viên).
    noi = ("--kinh-do", "106.65", "--vi-do", "10.8")
    for ma, tham_so in (
        (0, ("--cap", "1192480.25", "597310.60", *noi)),
        (2, ("--cap", "1000", "2000", *noi)),
        (1, ("--cap", "1192480,25", "597310,60", *noi)),
        (1, ("--cap", "nan", "597310.60", *noi)),
        (1, ("--cap", "1192480.25", "597310.60", *noi, "--ban-kinh", "nan")),
        (1, ("--cap", "1192480.25", "597310.60", *noi, "--ban-kinh", "-5")),
        (
            1,
            ("--cap", "1192480.25", "597310.60", "--kinh-do", "nan", "--vi-do", "10.8"),
        ),
    ):
        ra = io.StringIO()
        with contextlib.redirect_stdout(ra), contextlib.redirect_stderr(ra):
            try:
                that = main(list(tham_so))
            except SystemExit as thoat:
                that = thoat.code
        assert that == ma, (tham_so, that, ra.getvalue())
        if ma == 2:
            assert "dấu ngăn nghìn" in ra.getvalue(), ra.getvalue()
    print("tự kiểm: đạt")


def main(argv=None) -> int:
    p = BoDoc(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument(
        "--cap",
        nargs=2,
        type=float,
        metavar=("COT1", "COT2"),
        help="hai số, đúng thứ tự trong tệp",
    )
    p.add_argument(
        "--kinh-do", type=float, help="kinh độ gần đúng của hiện trường, độ thập phân"
    )
    p.add_argument(
        "--vi-do", type=float, help="vĩ độ gần đúng của hiện trường, độ thập phân"
    )
    p.add_argument(
        "--ban-kinh",
        type=float,
        default=5000,
        help="bán kính chấp nhận, mét (đề xuất 5000)",
    )
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args(argv)
    if a.tu_kiem:
        tu_kiem()
        return 0
    if a.cap is None or a.kinh_do is None or a.vi_do is None:
        print("lỗi: cần --cap, --kinh-do, --vi-do", file=sys.stderr)
        return 1
    if not all(map(math.isfinite, (*a.cap, a.ban_kinh))) or a.ban_kinh <= 0:
        print("lỗi: --cap phải hữu hạn, --ban-kinh phải dương", file=sys.stderr)
        return 1
    if not (100 <= a.kinh_do <= 118 and 5 <= a.vi_do <= 25):
        print(
            "lỗi: hiện trường phải ở Việt Nam; kiểm có đảo kinh độ với vĩ độ không",
            file=sys.stderr,
        )
        return 1
    if max(abs(a.cap[0]), abs(a.cap[1])) <= 180:
        print("lỗi: hai số này là độ, không phải tọa độ phẳng", file=sys.stderr)
        return 1
    if max(a.cap) >= 10_000_000:
        print(
            "lỗi: số quá lớn; cột Đông có thể mang số múi ở đầu, bỏ phần đó rồi thử lại",
            file=sys.stderr,
        )
        return 1
    ung_vien = doan(*a.cap, a.kinh_do, a.vi_do, a.ban_kinh)
    if not ung_vien and max(a.cap) < 500_000:
        # Ở Việt Nam số Bắc luôn trên 0,9 triệu mét: 1192.480 thường là 1.192.480 hoặc km.
        print(
            "không có ứng viên: cả hai số quá nhỏ so với tọa độ nhà nước tính bằng mét; "
            "xem dấu chấm có phải dấu ngăn nghìn, đơn vị có phải km, hay là tọa độ giả định"
        )
        return 2
    if not ung_vien:
        print(
            "không có ứng viên trong bán kính: có thể là tọa độ giả định của công trường, hệ khác, hoặc sai vị trí"
        )
        return 2
    print("cách hiện trường · hệ · kinh tuyến trục · hệ số · thứ tự cột")
    for d, ten, truc, k0, thu_tu in ung_vien:
        print(f"{d:8.0f} m · {ten} · {do_phut(truc)} · {k0} · {thu_tu}")
    for dong in loi_nhac(ung_vien):
        print(dong)
    print("chỉ là gợi ý: hỏi người giao dữ liệu và kiểm bằng điểm đã biết tọa độ")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
