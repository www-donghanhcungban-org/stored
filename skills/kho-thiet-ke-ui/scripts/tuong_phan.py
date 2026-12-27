#!/usr/bin/env python3
"""Tính tỷ lệ tương phản WCAG 2 cho từng cặp chữ và nền.

Dùng:
  python3 tuong_phan.py "#6B7280 on #F9FAFB" "#fff on #16A34A:lon"
  python3 tuong_phan.py "rgb(0 0 0 / 60%) on #1D4ED8" "oklch(0.55 0.2 260) on #fff"
  python3 tuong_phan.py --tep cap-mau.txt      # mỗi dòng một cặp, # đứng một mình là chú thích
  python3 tuong_phan.py --tu-kiem

Hậu tố: `:thuong` (mặc định, ngưỡng 4,5), `:lon` (3), `:vien` (viền, biểu tượng, focus: 3).
Chữ có alpha được trộn lên nền trước khi tính. Nền có alpha thì phải nêu lớp dưới:
  "#fff on rgb(0 0 0 / 50%) on #F59E0B".
Chữ của điều khiển đang tắt được WCAG miễn: đo riêng, đừng gộp vào lượt cần đạt.
Thoát mã 1 khi có cặp không đạt, 2 khi không đọc được màu hoặc tệp.
"""

import argparse
import math
import re
import sys
import tempfile
from pathlib import Path

NGUONG = {"thuong": 4.5, "lon": 3.0, "vien": 3.0}


def _so(chu, toan_phan=1.0):
    return float(chu[:-1]) / 100 * toan_phan if chu.endswith("%") else float(chu)


def _oklch(sang, chroma, goc):
    rad = math.radians(goc)
    a, b = chroma * math.cos(rad), chroma * math.sin(rad)
    lms = (
        (sang + 0.3963377774 * a + 0.2158037573 * b) ** 3,
        (sang - 0.1055613458 * a - 0.0638541728 * b) ** 3,
        (sang - 0.0894841775 * a - 1.2914855480 * b) ** 3,
    )
    he_so = (
        (4.0767416621, -3.3077115913, 0.2309699292),
        (-1.2684380046, 2.6097574011, -0.3413193965),
        (-0.0041960863, -0.7034186147, 1.7076147010),
    )
    tuyen_tinh = [sum(h * v for h, v in zip(hang, lms, strict=True)) for hang in he_so]
    ngoai = any(v < -0.001 or v > 1.001 for v in tuyen_tinh)
    kep = [min(1.0, max(0.0, v)) for v in tuyen_tinh]
    rgb = tuple(
        12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055 for v in kep
    )
    return rgb, ngoai


def doc_mau(chu):
    """Trả về (r, g, b, alpha) trong 0..1 và cờ nằm ngoài sRGB."""
    chu = chu.strip().lower()
    if re.fullmatch(r"#([0-9a-f]{3,4}|[0-9a-f]{6}|[0-9a-f]{8})", chu):
        ma = chu[1:]
        if len(ma) <= 4:
            ma = "".join(k * 2 for k in ma)
        kenh = [int(ma[i : i + 2], 16) / 255 for i in range(0, len(ma), 2)]
        return (*kenh[:3], kenh[3] if len(kenh) == 4 else 1.0), False
    khop = re.fullmatch(r"(rgba?|oklch)\(([^()]*)\)", chu)
    if not khop:
        raise ValueError(f"không đọc được màu: {chu!r}")
    phan = re.split(r"[\s,/]+", khop[2].strip())
    if len(phan) not in (3, 4):
        raise ValueError(f"cần 3 kênh và tùy chọn alpha: {chu!r}")
    alpha = _so(phan[3]) if len(phan) == 4 else 1.0
    if not 0 <= alpha <= 1:
        raise ValueError(f"alpha phải trong 0..1 hoặc 0%..100%: {chu!r}")
    if khop[1] == "oklch":
        sang, chroma = _so(phan[0]), _so(phan[1], 0.4)
        goc = float(phan[2].removesuffix("deg"))
        if not (0 <= sang <= 1 and 0 <= chroma <= 1 and math.isfinite(goc)):
            raise ValueError(f"oklch cần độ sáng 0..1 (hoặc %), độ màu 0..1: {chu!r}")
        rgb, ngoai = _oklch(sang, chroma, goc)
        return (*rgb, alpha), ngoai
    # CSS kẹp giá trị ngoài khoảng; ở đây báo lỗi vì gần như luôn là gõ nhầm.
    kenh = [_so(p, 255) / 255 for p in phan[:3]]
    if not all(0 <= k <= 1 for k in kenh):
        raise ValueError(f"kênh màu phải trong 0..255: {chu!r}")
    return (*kenh, alpha), False


def tron(tren, duoi):
    a = tren[3]
    return tuple(t * a + d * (1 - a) for t, d in zip(tren[:3], duoi[:3], strict=True))


def do_sang(rgb):
    tt = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb]
    return 0.2126 * tt[0] + 0.7152 * tt[1] + 0.0722 * tt[2]


def tuong_phan(chu, nen):
    cao, thap = sorted((do_sang(chu), do_sang(nen)), reverse=True)
    return (cao + 0.05) / (thap + 0.05)


def xet(cap):
    """Trả về (tỷ lệ, ngưỡng, cờ ngoài sRGB) cho 'chữ on nền[ on lớp dưới][:loại]'."""
    loai = "thuong"
    if khop := re.fullmatch(r"(.*):\s*(\w+)\s*", cap):
        cap, loai = khop[1], khop[2]
    if loai not in NGUONG:
        raise ValueError(f"loại phải là {', '.join(NGUONG)}: {loai!r}")
    lop = re.split(r"\s+on\s+", cap.strip())
    if len(lop) < 2:
        raise ValueError(f"cần dạng 'chữ on nền': {cap!r}")
    mau = [doc_mau(m) for m in lop]
    day = mau[-1][0]
    if day[3] < 1:
        raise ValueError(f"lớp dưới cùng còn alpha, nêu thêm nền phía sau: {cap!r}")
    nen = day[:3]
    for rgba, _ in reversed(mau[1:-1]):
        nen = tron(rgba, nen)
    return tuong_phan(tron(mau[0][0], nen), nen), NGUONG[loai], any(n for _, n in mau)


def doc_tep(tep):
    """Mỗi dòng một cặp; bỏ dòng trống, dòng chú thích và dấu BOM đầu tệp."""
    dong = [d.strip() for d in Path(tep).read_text(encoding="utf-8-sig").splitlines()]
    return [d for d in dong if d and d != "#" and not d.startswith("# ")]


def tu_kiem():
    assert abs(xet("#000 on #fff")[0] - 21) < 1e-9
    assert abs(xet("#fff on #ffffff")[0] - 1) < 1e-9
    assert xet("#767676 on #fff")[0] >= 4.5 > xet("#777 on #fff")[0]
    # Trộn alpha: đen 50% trên trắng là xám 50%, không phải đen.
    assert (
        abs(xet("rgb(0 0 0 / 50%) on #fff")[0] - xet("rgb(50% 50% 50%) on #fff")[0])
        < 1e-6
    )
    assert xet("#00000080 on #fff")[0] < 5
    # Nền mờ phải trộn với lớp dưới.
    assert xet("#fff on rgb(0,0,0,0) on #fff")[0] == 1
    assert xet("#fff on #16a34a:lon")[1] == 3.0
    assert abs(xet("oklch(1 0 0) on #000")[0] - 21) < 0.01
    do = doc_mau("oklch(0.62796 0.25768 29.234)")[0]
    assert all(abs(a - b) < 0.01 for a, b in zip(do, (1, 0, 0, 1), strict=True))
    assert xet("oklch(0.7 0.4 150) on #fff")[2] is True
    for hong in (
        "#12 on #fff",
        "#fff",
        "#fff on #0008",
        "#000 on #fff:to",
        # Quên dấu %, kênh ngoài khoảng, nan, oklch viết độ sáng thiếu %.
        "rgb(255 255 255 / 60) on #2563EB",
        "rgb(300 0 0) on #fff",
        "rgb(nan 0 0) on #fff",
        "rgb(0 0 0 / nan) on #fff",
        "oklch(55 0.1 200) on #fff",
        "oklch(0.5 0.1 nan) on #fff",
    ):
        try:
            xet(hong)
        except ValueError:
            continue
        raise AssertionError(f"phải báo lỗi: {hong}")
    with tempfile.TemporaryDirectory() as thu:
        tep = Path(thu, "cap.txt")
        tep.write_bytes("\ufeff#000 on #fff\n# ghi chú\n#\n\n".encode())
        assert doc_tep(tep) == ["#000 on #fff"], "tệp có BOM và chú thích"
    print("tự kiểm: đạt")


def main():
    doi = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    doi.add_argument("cap", nargs="*", help="'chữ on nền[:loại]'")
    doi.add_argument("--tep", help="tệp mỗi dòng một cặp")
    doi.add_argument("--tu-kiem", action="store_true")
    ts = doi.parse_args()
    if ts.tu_kiem:
        tu_kiem()
        return 0
    cap = list(ts.cap)
    if ts.tep:
        try:
            cap += doc_tep(ts.tep)
        except (OSError, ValueError) as loi:
            print(f"lỗi: {loi}", file=sys.stderr)
            return 2
    if not cap:
        doi.error("chưa có cặp màu nào")
    truot = 0
    for c in cap:
        try:
            ty_le, nguong, ngoai = xet(c)
        except ValueError as loi:
            print(f"lỗi: {loi}", file=sys.stderr)
            return 2
        dat = ty_le >= nguong
        truot += not dat
        # Cắt xuống chứ không làm tròn: 4,496 không phải là 4,5.
        hien = math.floor(ty_le * 100) / 100
        them = "  (ngoài sRGB, trình duyệt có thể hiện khác)" if ngoai else ""
        print(f"{'đạt  ' if dat else 'TRƯỢT'} {hien:5.2f} / {nguong}  {c}{them}")
    return 1 if truot else 0


if __name__ == "__main__":
    sys.exit(main())
