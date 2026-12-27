#!/usr/bin/env python3
"""Kiểm bảng chấm theo chuẩn: ô trống, đạt không bằng chứng, trượt không chủ, quá hạn.

Dùng:
    python3 kiem_bang.py bang.csv [--ngay 2027-01-15] [--mau 5]
    python3 kiem_bang.py --tu-kiem

CSV cần các cột: ma, trang_thai, bang_chung, nguoi, han, ly_do; ô có dấu phẩy phải
đặt trong ngoặc kép. Bằng chứng của mục đạt phải trỏ tới chỗ xem lại được: tệp:dòng,
đường dẫn, lệnh kèm số liệu, hoặc hồ sơ có ngày.
Thoát 0 khi bảng hợp lệ, 1 khi có lỗi, 2 khi không đọc được tệp.
Bảng hợp lệ chỉ nghĩa là đủ ô, không nghĩa là hệ thống đạt chuẩn.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import random
import re
import sys
import unicodedata
from collections import Counter

COT = ("ma", "trang_thai", "bang_chung", "nguoi", "han", "ly_do")
TRANG_THAI = ("dat", "truot", "chua-kiem", "khong-ap-dung")
LOI_NOI = {
    "ok",
    "oke",
    "đạt",
    "dat",
    "có",
    "co",
    "yes",
    "done",
    "x",
    "đã kiểm",
    "da kiem",
    "n/a",
    "none",
    "không",
    "không có",
    "chưa",
    "chưa có",
    "chưa kiểm",
    "chua kiem",
}
# Chữ số, dấu của đường dẫn, tệp:dòng, lệnh, liên kết
DAU_VET = re.compile(r"[\d/\\:`=]|\w\.\w")


def thieu_bang_chung(chu: str) -> bool:
    """Trống, quá ngắn, hoặc chỉ là lời nói; chữ dán từ macOS hay ở dạng NFD."""
    gon = unicodedata.normalize("NFC", chu).lower().strip(" .,;!-–—?…")
    return len(gon) < 4 or gon in LOI_NOI


def khong_dau_vet(chu: str) -> bool:
    """Có chữ nhưng không trỏ tới đâu: "đã xem rồi", "Lan bảo ổn"."""
    return not DAU_VET.search(chu)


def kiem(hang: list[dict[str, str]], hom_nay: dt.date) -> list[str]:
    loi: list[str] = []
    da_co: set[str] = set()
    for so, dong in enumerate(hang, start=2):
        o = {cot: (dong.get(cot) or "").strip() for cot in COT}
        ten = o["ma"] or f"dòng {so}"
        if None in dong or any(dong.get(cot) is None for cot in COT):
            loi.append(f"{ten}: lệch số cột, ô có dấu phẩy phải đặt trong ngoặc kép")
            continue
        if not o["ma"]:
            loi.append(f"{ten}: thiếu mã mục")
        elif o["ma"] in da_co:
            loi.append(f"{ten}: trùng mã")
        da_co.add(o["ma"])

        if o["trang_thai"] not in TRANG_THAI:
            loi.append(f"{ten}: trạng thái {o['trang_thai']!r} không hợp lệ")
            continue
        if o["trang_thai"] == "dat":
            if thieu_bang_chung(o["bang_chung"]):
                loi.append(f"{ten}: đạt nhưng không có bằng chứng")
            elif khong_dau_vet(o["bang_chung"]):
                loi.append(
                    f"{ten}: đạt nhưng bằng chứng không trỏ tới đâu, "
                    "cần tệp:dòng, lệnh kèm số liệu hoặc hồ sơ có ngày"
                )
        elif o["trang_thai"] == "truot":
            if thieu_bang_chung(o["bang_chung"]):
                loi.append(f"{ten}: trượt nhưng không ghi thấy gì")
            if not o["nguoi"]:
                loi.append(f"{ten}: trượt chưa có người nhận")
            try:
                if dt.date.fromisoformat(o["han"]) < hom_nay:
                    loi.append(f"{ten}: quá hạn {o['han']}")
            except ValueError:
                loi.append(f"{ten}: hạn {o['han']!r} không phải ngày YYYY-MM-DD")
        elif not o["ly_do"]:
            loi.append(f"{ten}: {o['trang_thai']} nhưng thiếu lý do")
        elif o["trang_thai"] == "khong-ap-dung" and not o["nguoi"]:
            loi.append(f"{ten}: không áp dụng nhưng chưa có người duyệt")
    return loi


def tu_kiem() -> int:
    nay = dt.date(2027, 1, 10)

    def d(*o: str) -> dict[str, str]:
        return dict(zip(COT, o, strict=True))

    tot = [
        d("a", "dat", "tests/t.py::t1", "lan", "", ""),
        d("a2", "dat", "biên bản diễn tập khôi phục 2027-01-05", "", "", ""),
        d("b", "truot", "không thấy giới hạn số lần", "minh", "2027-01-10", ""),
        d("c", "chua-kiem", "", "", "", "chưa có quyền"),
        d("d", "khong-ap-dung", "", "lan", "", "không dùng OAuth"),
    ]
    xau = [
        d("a", "dat", "OK", "", "", ""),
        d("a", "dat", "x.py:1", "", "", ""),
        d("b", "", "", "", "", ""),
        d("c", "truot", "x.py:4", "minh", "2027-01-09", ""),
        d("e", "truot", "x.py:4", "minh", "", ""),
        d("f", "khong-ap-dung", "", "", "", "không dùng"),
        d("g", "chua-kiem", "", "", "", ""),
        d("h", "dat", unicodedata.normalize("NFD", "đạt"), "", "", ""),
        d("i", "dat", "n/a", "", "", ""),
        d("k", "dat", "Chưa kiểm.", "", "", ""),
        d("m", "dat", "-", "", "", ""),
        d("n", "dat", "đã xem rồi, ổn.", "", "", ""),
        d("p", "truot", "không", "minh", "2027-01-10", ""),
        # Dấu phẩy không bọc ngoặc: DictReader dồn phần thừa vào khóa None.
        d("l", "dat", "x.py:1", "", "", "") | {None: ["y.py:2"]},
        # Dòng thiếu ô: DictReader để None.
        {"ma": "q", "trang_thai": "dat", "bang_chung": "x.py:1"},
    ]
    if kiem(tot, nay):
        print("tự kiểm: SAI, bảng tốt bị báo lỗi", kiem(tot, nay))
        return 1
    if len(kiem(xau, nay)) != 15:
        print("tự kiểm: SAI, cần 15 lỗi, ra", kiem(xau, nay))
        return 1
    print("tự kiểm: đạt")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description="Kiểm bảng chấm theo chuẩn")
    p.add_argument("tep", nargs="?")
    p.add_argument("--ngay", type=dt.date.fromisoformat, default=None)
    p.add_argument("--mau", type=int, default=5, help="số mục đạt rút ra để kiểm lại")
    p.add_argument(
        "--hat", type=int, default=None, help="hạt ngẫu nhiên để rút lại đúng mẫu cũ"
    )
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args()
    if a.tu_kiem:
        return tu_kiem()
    if not a.tep:
        p.error("cần tệp CSV")
    try:
        with open(a.tep, encoding="utf-8-sig", newline="") as f:
            doc = csv.DictReader(f)
            thieu = [c for c in COT if c not in (doc.fieldnames or [])]
            hang = list(doc)
    except (OSError, UnicodeDecodeError, csv.Error) as e:
        print(f"không đọc được: {e}", file=sys.stderr)
        return 2
    if thieu or not hang:
        print(
            f"bảng rỗng hoặc thiếu cột: {', '.join(thieu) or 'không có dòng nào'}"
            " (tệp phải ngăn bằng dấu phẩy)",
            file=sys.stderr,
        )
        return 2

    loi = kiem(hang, a.ngay or dt.date.today())
    dem = Counter((h.get("trang_thai") or "").strip() or "(trống)" for h in hang)
    print(
        " · ".join(f"{k}: {v}" for k, v in sorted(dem.items())), f"· tổng: {len(hang)}"
    )
    dat = [
        h.get("ma") or "(thiếu mã)"
        for h in hang
        if (h.get("trang_thai") or "").strip() == "dat"
    ]
    if dat:
        hat = a.hat if a.hat is not None else random.SystemRandom().randrange(10**6)
        rut = random.Random(hat).sample(dat, max(0, min(a.mau, len(dat))))
        print(f"kiểm lại (hạt {hat}): {', '.join(rut)}")
    for dong in loi:
        print("LỖI", dong)
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main())
