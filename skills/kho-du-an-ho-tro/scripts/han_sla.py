#!/usr/bin/env python3
"""Tính hạn cam kết theo giờ làm việc, trừ nghỉ trưa, cuối tuần, ngày lễ, lúc chờ khách.

  python3 han_sla.py --nhan 2026-12-31T16:30 --gio 4 --nghi 2027-01-01
  python3 han_sla.py --nhan 2026-12-25T09:00 --gio 8 --dung 2026-12-25T10:00/2026-12-25T14:00
  python3 han_sla.py --nhan 2026-12-26T20:00 --gio 24 --ca 00:00-24:00 --thu 2,3,4,5,6,7,8
  python3 han_sla.py --tu-kiem

--ca    các ca trong ngày, mặc định 08:00-12:00,13:00-17:00; không được chồng nhau.
        Ca đêm tách làm hai (22:00-24:00,00:00-06:00). Nửa sau thuộc thứ hôm sau
--thu   thứ làm việc, 2 tới 8 (8 là Chủ nhật), mặc định 2,3,4,5,6
--nghi  ngày nghỉ lễ, cách nhau dấu phẩy. Kho không kèm lịch lễ: lấy lịch của công ty
--dung  khoảng chờ khách, đầu/cuối; ghi nhiều lần được

Mọi giờ là giờ địa phương của đội trực, không tự đổi múi giờ; giờ có Z hay +07:00
bị từ chối, phải đổi trước.
"""

from __future__ import annotations

import argparse
import sys
from datetime import date, datetime, time, timedelta

Khoang = tuple[datetime, datetime]
TRAN_NGAY = 730
HET_NGAY = time(0)  # giờ cuối 24:00


def tru(khoang: list[Khoang], bo: list[Khoang]) -> list[Khoang]:
    for b1, b2 in bo:
        moi = []
        for a1, a2 in khoang:
            if b2 <= a1 or b1 >= a2:
                moi.append((a1, a2))
                continue
            if a1 < b1:
                moi.append((a1, b1))
            if b2 < a2:
                moi.append((b2, a2))
        khoang = moi
    return khoang


def tinh_han(
    nhan: datetime,
    gio: float,
    ca: list[tuple[time, time]],
    thu: set[int],
    nghi: set[date],
    dung: list[Khoang],
) -> datetime:
    con = timedelta(hours=gio)
    for i in range(TRAN_NGAY):
        ngay = nhan.date() + timedelta(days=i)
        if ngay.weekday() + 2 not in thu or ngay in nghi:
            continue
        khoang = [
            (
                datetime.combine(ngay, a),
                datetime.combine(ngay + timedelta(days=b == HET_NGAY), b),
            )
            for a, b in ca
        ]
        for a, b in tru(khoang, dung):
            a = max(a, nhan)
            if a >= b:
                continue
            if con <= b - a:
                return a + con
            con -= b - a
    raise ValueError(f"không tới hạn trong {TRAN_NGAY} ngày, xem lại ca và thứ")


def doc_ca(chu: str) -> list[tuple[time, time]]:
    ca = []
    for doan in chu.split(","):
        hai = [x.strip() for x in doan.split("-")]
        try:
            if len(hai) != 2:
                raise ValueError
            dau = datetime.strptime(hai[0], "%H:%M").time()
            het = hai[1] == "24:00"
            cuoi = HET_NGAY if het else datetime.strptime(hai[1], "%H:%M").time()
        except ValueError:
            raise ValueError(f"ca {doan!r} không đúng dạng HH:MM-HH:MM") from None
        if dau >= cuoi and not het:
            raise ValueError(
                f"ca {doan} có giờ cuối không sau giờ đầu; ca qua đêm tách làm hai, "
                "ví dụ 22:00-24:00,00:00-06:00"
            )
        ca.append((dau, cuoi))
    ca.sort()
    for (_, truoc), (sau, _) in zip(ca, ca[1:]):
        if truoc == HET_NGAY or sau < truoc:
            raise ValueError("các ca chồng nhau, gộp lại trước")
    return ca


def doc_gio(chu: str) -> datetime:
    chu = chu.strip()
    try:
        # Chỉ có ngày thì fromisoformat hiểu là 00:00, hạn ra sai mà không báo.
        if ":" not in chu:
            raise ValueError
        gio = datetime.fromisoformat(chu)
    except ValueError:
        raise ValueError(f"{chu!r} không đúng dạng YYYY-MM-DDTHH:MM") from None
    if gio.tzinfo:
        raise ValueError(
            f"{chu} có múi giờ: đổi sang giờ địa phương của đội rồi bỏ phần múi giờ"
        )
    return gio


def doc_thu(chu: str) -> set[int]:
    if not all(x.strip() in set("2345678") for x in chu.split(",")):
        raise ValueError("--thu chỉ nhận 2 tới 8 (8 là Chủ nhật), cách nhau dấu phẩy")
    return {int(x) for x in chu.split(",")}


def doc_nghi(chu: str) -> set[date]:
    try:
        return {date.fromisoformat(x.strip()) for x in chu.split(",") if x.strip()}
    except ValueError:
        raise ValueError(f"--nghi {chu!r}: cần các ngày YYYY-MM-DD") from None


def doc_dung(chu: str) -> Khoang:
    if chu.count("/") != 1:
        raise ValueError(f"khoảng dừng {chu!r} cần dạng đầu/cuối")
    dau, cuoi = (doc_gio(x) for x in chu.split("/"))
    if dau > cuoi:
        raise ValueError(f"khoảng dừng {chu} bị ngược")
    return dau, cuoi


def tu_kiem() -> int:
    ca, thu = doc_ca("08:00-12:00,13:00-17:00"), {2, 3, 4, 5, 6}
    t = datetime.fromisoformat

    def han(
        nhan: str, gio: float, nghi: set[date] | None = None, dung: list | None = None
    ):
        return tinh_han(t(nhan), gio, ca, thu, nghi or set(), dung or [])

    assert han("2026-12-28T09:00", 1) == t("2026-12-28T10:00")
    assert han("2026-12-28T11:30", 1) == t("2026-12-28T13:30")  # qua nghỉ trưa
    assert han("2026-12-28T13:00", 4) == t("2026-12-28T17:00")  # vừa hết ca
    assert han("2026-12-25T16:30", 1) == t("2026-12-28T08:30")  # thứ Sáu sang thứ Hai
    assert han("2026-12-26T20:00", 2) == t("2026-12-28T10:00")  # nhận ngày nghỉ
    assert han("2026-12-31T16:30", 4, {date(2027, 1, 1)}) == t("2027-01-04T11:30")
    cho = [(t("2026-12-25T10:00"), t("2026-12-25T14:00"))]
    assert han("2026-12-25T09:00", 8, None, cho) == t("2026-12-28T12:00")
    # Hai khoảng chờ chồng nhau không được trừ hai lần.
    chong = cho + [(t("2026-12-25T11:00"), t("2026-12-25T14:00"))]
    assert han("2026-12-25T09:00", 8, None, chong) == t("2026-12-28T12:00")
    # Giờ đồng hồ: 24 giờ phải rơi đúng cùng giờ hôm sau, kể cả qua cuối tuần.
    assert tinh_han(
        t("2026-12-26T20:00"),
        24,
        doc_ca("00:00 - 24:00"),
        doc_thu("2,3,4,5,6,7,8"),
        set(),
        [],
    ) == t("2026-12-27T20:00")
    assert tinh_han(
        t("2026-12-28T23:00"), 2, doc_ca("22:00-24:00,00:00-06:00"), thu, set(), []
    ) == t("2026-12-29T01:00")
    for doc, chu in (
        (doc_ca, "08:00-12:00,11:00-17:00"),
        (doc_ca, "08:00-12:00,08:00-12:00"),
        (doc_ca, "00:00-24:00,08:00-12:00"),
        (doc_ca, "22:00-06:00"),
        (doc_ca, "24:00-24:00"),
        (doc_ca, "08:00"),
        (doc_thu, "9,2"),
        (doc_thu, ""),
        (doc_gio, "2026-12-28T08:00Z"),
        (doc_gio, "2026-12-28"),
        (doc_gio, "28/12/2026 08:00"),
        (doc_nghi, "01/01/2027"),
        (doc_dung, "2026-12-28T09:00"),
        (doc_dung, "2026-12-28T09:00+07:00/2026-12-28T10:00+07:00"),
    ):
        try:
            doc(chu)
        except ValueError:
            continue
        raise AssertionError(chu)
    print("tự kiểm: đạt")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawTextHelpFormatter
    )
    p.add_argument("--nhan", help="lúc nhận, YYYY-MM-DDTHH:MM")
    p.add_argument("--gio", type=float, help="số giờ làm việc đã cam kết")
    p.add_argument("--ca", default="08:00-12:00,13:00-17:00")
    p.add_argument("--thu", default="2,3,4,5,6")
    p.add_argument("--nghi", default="")
    p.add_argument("--dung", action="append", default=[])
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args()
    if a.tu_kiem:
        return tu_kiem()
    if not a.nhan or not a.gio or not 0 < a.gio <= 24 * TRAN_NGAY:
        p.error(f"cần --nhan, và --gio lớn hơn 0, tối đa {24 * TRAN_NGAY}")
    try:
        nghi = doc_nghi(a.nghi)
        han = tinh_han(
            doc_gio(a.nhan),
            a.gio,
            doc_ca(a.ca),
            doc_thu(a.thu),
            nghi,
            [doc_dung(x) for x in a.dung],
        )
    except ValueError as e:
        print("LỖI:", e)
        return 2
    print(
        f"Hạn: {han:%Y-%m-%d %H:%M} (thứ {han.weekday() + 2 if han.weekday() < 6 else 'CN'})"
    )
    if not nghi:
        print("Chưa khai ngày lễ nào (--nghi).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
