#!/usr/bin/env python3
"""Hàm nhỏ cho dữ liệu tiếng Việt: chuẩn hóa, bỏ dấu, xếp hạng khớp, số thành chữ, đọc số nhập.

Chỉ dùng thư viện chuẩn. Dùng như thư viện (import) hoặc dòng lệnh:
  python3 tieng_viet.py bo-dau "Đặng Thị Ánh"
  python3 tieng_viet.py khoa "hoà"
  python3 tieng_viet.py xep "bán" "bạn bè" "mua bán" "ban ngày"
  python3 tieng_viet.py chu 1000005
  python3 tieng_viet.py doc-so "1.500"
  python3 tieng_viet.py --tu-kiem
"""

import contextlib
import io
import re
import sys
import unicodedata
from decimal import Decimal

# Năm dấu thanh ở dạng tách; mũ, trăng, móc là một phần của nguyên âm nên không nằm ở đây.
THANH = {"\u0300", "\u0301", "\u0303", "\u0309", "\u0323"}
# Ð ð (U+00D0, U+00F0) và Ɖ ɖ (U+0189, U+0256) nhìn như Đ đ nhưng là chữ khác.
GIONG_D = str.maketrans("\u00d0\u00f0\u0189\u0256", "ĐđĐđ")


def chuan(s, nhieu_dong=False):
    """NFC và gộp khoảng trắng. Không đổi kiểu đặt dấu, không đổi hoa thường.

    Ghi chú, địa chỉ, tin nhắn nhiều dòng: đặt nhieu_dong=True, nếu không sẽ mất xuống dòng.
    """
    s = unicodedata.normalize("NFC", s)
    if nhieu_dong:
        return "\n".join(
            re.sub(r"\s+", " ", d).strip() for d in re.split(r"\r\n|\r|\n", s)
        ).strip()
    return re.sub(r"\s+", " ", s).strip()


def bo_dau(s):
    """Bỏ mọi dấu; đ/Đ phải đổi riêng vì NFD không tách được."""
    tach = unicodedata.normalize("NFD", s.translate(GIONG_D))
    khong = "".join(c for c in tach if not unicodedata.combining(c))
    return khong.replace("đ", "d").replace("Đ", "D")


def khoa(s):
    """Khóa so khớp có dấu, coi "hoà" và "hòa" là một: dời dấu thanh ra cuối từng tiếng."""
    ra = []
    s = unicodedata.normalize("NFC", s.translate(GIONG_D)).casefold()
    for tieng in re.findall(r"\w+", s):
        chu, thanh = [], ""
        for c in unicodedata.normalize("NFD", tieng):
            if c in THANH:
                thanh += c
            else:
                chu.append(c)
        ra.append(unicodedata.normalize("NFC", "".join(chu)) + thanh)
    return ra


def diem_khop(truy_van, van_ban):
    """0 = thiếu một tiếng. Tiếng đúng dấu 3 điểm; không gõ dấu 2 điểm; lệch dấu 1 điểm."""
    q = khoa(truy_van)
    if not q:
        return 0
    v = khoa(van_ban)
    v_dau, v_tron = set(v), {bo_dau(t) for t in v}
    tong = 0
    for t in q:
        tron = bo_dau(t)
        if t in v_dau:
            tong += 3
        elif tron in v_tron:
            tong += 2 if t == tron else 1
        else:
            return 0
    return tong


def xep(truy_van, ds):
    co = [(diem_khop(truy_van, d), i, d) for i, d in enumerate(ds)]
    return [d for p, i, d in sorted(co, key=lambda x: (-x[0], x[1])) if p]


SO = "không một hai ba bốn năm sáu bảy tám chín".split()


def _ba(n, day_du):
    """Đọc nhóm ba chữ số. day_du: đọc cả "không trăm" khi phía trước đã có số."""
    tram, chuc, dv = n // 100, n // 10 % 10, n % 10
    ra = []
    if tram or day_du:
        ra += [SO[tram], "trăm"]
    if chuc == 0:
        if dv:
            ra += (["linh"] if ra else []) + [SO[dv]]
        return ra
    ra += ["mười"] if chuc == 1 else [SO[chuc], "mươi"]
    if dv == 1 and chuc > 1:
        ra.append("mốt")
    elif dv == 5:
        ra.append("lăm")
    elif dv:
        ra.append(SO[dv])
    return ra


def so_thanh_chu(n):
    """Số nguyên thành chữ. Miền Nam thường nói "lẻ", "ngàn" thay cho "linh", "nghìn"."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("chỉ nhận số nguyên; tiền đồng lưu bằng số nguyên")
    if n == 0:
        return "không"
    if n < 0:
        return "âm " + so_thanh_chu(-n)
    return " ".join(_nhom(n, False))


def _nhom(n, sau):
    if n >= 10**9:
        dau, cuoi = divmod(n, 10**9)
        return _nhom(dau, sau) + ["tỷ"] + (_nhom(cuoi, True) if cuoi else [])
    ra = []
    for don_vi, ten in ((10**6, "triệu"), (1000, "nghìn"), (1, "")):
        g = n // don_vi % 1000
        if g:
            ra += _ba(g, sau or bool(ra)) + ([ten] if ten else [])
    return ra


def doc_so(s):
    """Đọc số người dùng gõ theo kiểu Việt. Trả (giá trị, cần_xác_nhận).

    Mơ hồ như "1,500" (Việt: 1,5; Mỹ: 1500) thì vẫn trả cách hiểu Việt và đặt cờ True.
    Không phải một số thì ValueError. "10 000 20 000" bị từ chối, nhưng "10 000 200 000"
    vẫn đọc là một số vì đủ nhóm ba: luôn hiện lại cho người dùng xem.
    """
    if re.search(
        r"[\t\n\v\f\r]", s.strip()
    ):  # dán hai ô hay hai dòng: không ghép thành một số
        raise ValueError(f"không đọc được số: {s!r}")
    t = chuan(s).translate(GIONG_D).casefold()
    t = re.sub(r"^(-?) ?(?:₫|vnđ|vnd|đ)? ?", r"\1", t)
    t = re.sub(r" ?(?:₫|đồng|vnđ|vnd|đ)$", "", t)
    if " " in t:  # khoảng trắng chỉ được ngăn các nhóm ba số
        if not re.fullmatch(r"-?[1-9]\d{0,2}( \d{3})+(,\d+)?", t):
            raise ValueError(f"không đọc được số: {s!r}")
        t = t.replace(" ", "")
    if re.fullmatch(r"-?\d+", t):
        return Decimal(t), False
    # 1.234.567,5. Nhóm đầu không bắt đầu bằng 0: "0.500" là 0,5 kiểu Mỹ, không phải 500.
    if re.fullmatch(r"-?[1-9]\d{0,2}(\.\d{3})+(,\d+)?", t):
        return Decimal(t.replace(".", "").replace(",", ".")), False
    if re.fullmatch(r"-?[1-9]\d{0,2}(,\d{3}){2,}(\.\d+)?", t) or re.fullmatch(
        r"-?[1-9]\d{0,2},\d{3}\.\d+", t
    ):
        return Decimal(t.replace(",", "")), True  # kiểu Mỹ rõ ràng
    if re.fullmatch(r"-?\d+,\d+", t):
        return Decimal(t.replace(",", ".")), bool(
            re.fullmatch(r"-?[1-9]\d{0,2},\d{3}", t)
        )
    if re.fullmatch(r"-?\d+\.\d+", t):  # 1.5: không phải nhóm ba số
        return Decimal(t), True
    raise ValueError(f"không đọc được số: {s!r}")


def tien(n):
    """1500000 -> "1.500.000 ₫", có khoảng trắng không ngắt như Intl vi-VN."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("tiền đồng là số nguyên")
    return f"{n:,}".replace(",", ".") + "\u00a0₫"


def tu_kiem():
    nfd = unicodedata.normalize("NFD", "Nguyễn")
    assert nfd != "Nguyễn" and chuan(nfd) == "Nguyễn"
    assert chuan("  a \u00a0 b ") == "a b" and chuan("") == ""
    assert (
        chuan("Số 5 \r\n Phường  A\n\nGiờ", nhieu_dong=True) == "Số 5\nPhường A\n\nGiờ"
    )
    assert chuan("a\nb") == "a b" and chuan(" \n", nhieu_dong=True) == ""
    assert bo_dau("Đặng Thị Ánh đứng") == "Dang Thi Anh dung"
    assert bo_dau(unicodedata.normalize("NFD", "ƯỜNG ớ")) == "UONG o"
    for d in "\u00d0\u00f0\u0189\u0256":  # chữ giống Đ trong dữ liệu chuyển mã cũ
        assert bo_dau(d + "ặng").lower() == "dang" and khoa(d + "ặng") == khoa("Đặng")
        assert xep("Đặng", [d + "ặng Văn A"]) and xep("dang", [d + "ặng Văn A"])
    assert khoa("hoà") == khoa("hòa") == khoa("HÒA") and khoa("hoà") != khoa("hoá")
    assert khoa("tuý") == khoa("túy") and khoa("ma") != khoa("mơ")
    assert khoa("Đằng") != khoa("Đặng")
    assert xep("dang", ["Đặng Văn A", "Trần B", "Đằng C"]) == ["Đặng Văn A", "Đằng C"]
    assert xep("Đặng", ["Đằng C", "Đặng Văn A", "Dang D"])[0] == "Đặng Văn A"
    assert xep("bán", ["bạn bè", "mua bán"]) == ["mua bán", "bạn bè"]
    assert diem_khop("", "abc") == 0 and xep("nhà x", ["nhà"]) == []
    for n, chu in {
        0: "không",
        5: "năm",
        10: "mười",
        11: "mười một",
        15: "mười lăm",
        21: "hai mươi mốt",
        25: "hai mươi lăm",
        101: "một trăm linh một",
        110: "một trăm mười",
        1000: "một nghìn",
        1005: "một nghìn không trăm linh năm",
        1000005: "một triệu không trăm linh năm",
        1500000: "một triệu năm trăm nghìn",
        10**9: "một tỷ",
        2000000015: "hai tỷ không trăm mười lăm",
        10**12: "một nghìn tỷ",
        10**18: "một tỷ tỷ",
        -7: "âm bảy",
    }.items():
        assert so_thanh_chu(n) == chu, (n, so_thanh_chu(n))
    for sai in (1.5, True, "5"):
        try:
            so_thanh_chu(sai)
        except TypeError:
            continue
        raise AssertionError(f"phải từ chối {sai!r}")
    ca = {
        "1.500": ("1500", False),
        "1.234.567,5": ("1234567.5", False),
        "1500": ("1500", False),
        "1.500.000 ₫": ("1500000", False),
        "1 500 000 đ": ("1500000", False),
        "0,5": ("0.5", False),
        "0,125": ("0.125", False),
        "1,5": ("1.5", False),
        "1,500": ("1.5", True),
        "1.5": ("1.5", True),
        "1,234,567.89": ("1234567.89", True),
        "-2.000": ("-2000", False),
        "0.500": ("0.5", True),
        "0.125": ("0.125", True),
        "-0.250": ("-0.25", True),
        "10.500": ("10500", False),
        "₫1.500": ("1500", False),
        "VND 1.500.000": ("1500000", False),
        "1.500 VNĐ": ("1500", False),
        "1.500 VN\u00d0": ("1500", False),
        "1.500 đồng": ("1500", False),
        "1\u202f500\u00a0₫": ("1500", False),
        "1 500,5": ("1500.5", False),
        " 1.500\r\n": ("1500", False),
    }
    for s, (v, co) in ca.items():
        assert doc_so(s) == (Decimal(v), co), (s, doc_so(s))
    for s in (
        *("", "đ", "abc", "1.2.3", "12,34,56", "0.500.000", "0,500,000"),
        *("1 5", "10 000 20 000", "2 đồng 5", "1.500 000", "5\t500", "5\n500"),
    ):
        try:
            doc_so(s)
        except ValueError:
            continue
        raise AssertionError(f"phải từ chối {s!r}")
    assert (
        tien(1500000) == "1.500.000\u00a0₫"
        and tien(-500) == "-500\u00a0₫"
        and tien(0) == "0\u00a0₫"
    )
    ra = io.TextIOWrapper(io.BytesIO(), encoding="cp1252")
    with contextlib.redirect_stdout(ra):
        assert main(["chu", "1005"]) == 0
    ra.flush()
    assert "một nghìn" in ra.buffer.getvalue().decode("utf-8")
    print("tự kiểm: đạt")


def main(a):
    for luong in (sys.stdout, sys.stderr):  # Windows: ống dẫn dùng bảng mã ANSI
        luong.reconfigure(encoding="utf-8", errors="backslashreplace")
    if a == ["--tu-kiem"]:
        tu_kiem()
        return 0
    lenh = {
        "bo-dau": lambda x: bo_dau(x[0]),
        "chuan": lambda x: chuan(x[0]),
        "khoa": lambda x: " ".join(khoa(x[0])),
        "xep": lambda x: "\n".join(xep(x[0], x[1:])),
        "chu": lambda x: so_thanh_chu(int(x[0])),
        "tien": lambda x: tien(int(x[0])),
        "doc-so": lambda x: "{} | cần xác nhận: {}".format(
            *(lambda k: (k[0], "có" if k[1] else "không"))(doc_so(x[0]))
        ),
    }
    if len(a) < 2 or a[0] not in lenh:
        print(__doc__)
        return 2
    try:
        print(lenh[a[0]](a[1:]))
    except (ValueError, TypeError) as loi:
        print(f"lỗi: {loi}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
