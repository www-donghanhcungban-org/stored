#!/usr/bin/env python3
"""Dự báo tiến độ từ lịch sử việc đã xong, không cần điểm hay ước lượng.

CSV UTF-8, cột: ma,bat_dau,xong  (ngày YYYY-MM-DD; để trống nếu chưa).

  python3 du_bao.py viec.csv --den-ngay 2026-12-27
  python3 du_bao.py viec.csv --den-ngay 2026-12-27 --con-lai 30 --phat-sinh 0.2
  python3 du_bao.py --tuan 5,0,4,1,6,0,5,3 --con-lai 24 --den-ngay 2026-12-27
  python3 du_bao.py --tu-kiem

--tuan      số việc xong từng tuần trọn vẹn, cũ trước; dùng khi không có CSV
--tu-ngay   chỉ lấy mẫu từ tuần trọn vẹn đầu tiên kể từ ngày này
--con-lai   số việc chưa xong của phần cần dự báo
--phat-sinh số việc mới sinh ra trên mỗi việc làm xong (0.2 = xong 5 thêm 1)

Lấy lại ngẫu nhiên số việc xong của các tuần đã qua (cả tuần bằng 0). Với CSV,
mẫu tính từ lúc bắt đầu làm, bỏ tuần đầu và tuần đang dở. Kết quả
chỉ đúng khi đội, cỡ việc và mức chen ngang giống giai đoạn lấy mẫu.
Ngày tính cả hai đầu: bắt đầu và xong cùng ngày là 1.
"""

from __future__ import annotations

import argparse
import csv
import math
import random
import sys
import tempfile
from collections.abc import Callable
from datetime import date, timedelta
from pathlib import Path

TUAN_TOI_THIEU = 6
TRAN_TUAN = 520


def phan_vi(so: list[int], p: int) -> int:
    """Phân vị theo hạng gần nhất: luôn trả về một giá trị có thật."""
    xep = sorted(so)
    return xep[max(1, math.ceil(p / 100 * len(xep))) - 1]


def dau_tuan(ngay: date) -> date:
    return ngay - timedelta(days=ngay.weekday())


def doc_ngay(chu: str | None) -> date | None:
    chu = (chu or "").strip()
    try:
        return date.fromisoformat(chu) if chu else None
    except ValueError:
        raise ValueError(f"ngày {chu!r} không đúng dạng YYYY-MM-DD") from None


def doc_tuan(chu: str) -> list[int]:
    try:
        so = [int(x) for x in chu.split(",")]
    except ValueError:
        so = [-1]
    if min(so) < 0:
        raise ValueError(f"--tuan {chu!r}: cần các số nguyên từ 0, cách nhau dấu phẩy")
    return so


def doc(tep: str, den: date) -> tuple[list[dict], list[str]]:
    dong_tot, loi = [], []
    with open(tep, encoding="utf-8-sig", newline="") as f:
        bang = csv.DictReader(f)
        thieu = [
            c for c in ("ma", "bat_dau", "xong") if c not in (bang.fieldnames or [])
        ]
        if thieu:
            raise ValueError(f"thiếu cột {', '.join(thieu)}; tệp ngăn bằng dấu phẩy")
        da_co: set[str] = set()
        for i, dong in enumerate(bang, start=2):
            ma = (dong.get("ma") or "").strip()
            if ma and ma in da_co:
                loi.append(f"dòng {i}: trùng mã {ma}")
                continue
            da_co.add(ma)
            try:
                bd, xong = doc_ngay(dong.get("bat_dau")), doc_ngay(dong.get("xong"))
            except ValueError:
                loi.append(f"dòng {i}: ngày không đúng dạng YYYY-MM-DD")
                continue
            if bd and xong and xong < bd:
                loi.append(f"dòng {i}: xong trước khi bắt đầu")
            elif (xong and xong > den) or (bd and bd > den):
                loi.append(f"dòng {i}: ngày nằm sau {den}")
            else:
                dong_tot.append({"ma": ma or f"dòng {i}", "bd": bd, "xong": xong})
    return dong_tot, loi


def xong_moi_tuan(viec: list[dict], den: date, tu: date | None = None) -> list[int]:
    """Số việc xong từng tuần trọn vẹn từ lúc bắt đầu làm, giữ tuần bằng 0, bỏ tuần dở."""
    ngay = [v["xong"] for v in viec if v["xong"]]
    if not ngay:
        return []
    het = dau_tuan(den + timedelta(days=1))
    # Tuần đầu thường thiếu ngày do bắt đầu ghi giữa tuần, nên cũng bỏ.
    # Mốc đầu là ngày bắt đầu sớm nhất: tính từ việc xong đầu tiên thì mất các tuần 0.
    moc = min(ngay + [v["bd"] for v in viec if v["bd"]])
    dau = dau_tuan(tu + timedelta(days=6)) if tu else dau_tuan(moc) + timedelta(days=7)
    so_tuan = max(0, (het - dau).days // 7)
    dem = [0] * so_tuan
    for n in ngay:
        vi_tri = (n - dau).days // 7
        if n >= dau and vi_tri < so_tuan:
            dem[vi_tri] += 1
    return dem


def mo_phong(
    dem: list[int], con_lai: int, phat_sinh: float, lan: int, hat: int
) -> list[int]:
    may = random.Random(hat)
    # Việc phát sinh lại sinh việc: tổng phải làm là con_lai / (1 - phat_sinh).
    tong = math.ceil(con_lai / (1 - phat_sinh) - 1e-9)
    ket_qua = []
    for _ in range(lan):
        con, tuan = tong, 0
        while con > 0 and tuan < TRAN_TUAN:
            con -= may.choice(dem)
            tuan += 1
        ket_qua.append(tuan)
    return ket_qua


def chay(a: argparse.Namespace) -> int:
    try:
        den = doc_ngay(a.den_ngay) or date.today()
        tu = doc_ngay(a.tu_ngay)
        dem = doc_tuan(a.tuan) if a.tuan else []
        viec, loi = doc(a.tep, den) if a.tep else ([], [])
    except (OSError, ValueError, csv.Error) as e:
        print("LỖI:", e)
        return 2
    for d in loi:
        print("BỎ QUA", d)
    thoi_gian = [(v["xong"] - v["bd"]).days + 1 for v in viec if v["bd"] and v["xong"]]
    if thoi_gian:
        p85 = phan_vi(thoi_gian, 85)
        print(
            f"Từ bắt đầu tới xong ({len(thoi_gian)} việc): "
            f"50% trong {phan_vi(thoi_gian, 50)} ngày, 85% trong {p85} ngày, "
            f"95% trong {phan_vi(thoi_gian, 95)} ngày"
        )
        do = [
            ((den - v["bd"]).days + 1, v["ma"])
            for v in viec
            if v["bd"] and not v["xong"]
        ]
        gia = sorted((t for t in do if t[0] > p85), reverse=True)
        print(f"Đang dở {len(do)} việc, {len(gia)} việc già hơn mốc 85%:")
        for tuoi, ma in gia:
            print(f"  {ma}: {tuoi} ngày")
    dem = dem or xong_moi_tuan(viec, den, tu)
    print("Số xong mỗi tuần:", dem or "chưa có tuần trọn vẹn")
    khong = next((i for i, x in enumerate(dem) if x), len(dem))
    if khong:
        print(
            f"{khong} tuần đầu mẫu chưa xong việc nào. Nếu đó là do thẻ bỏ quên hoặc lúc "
            "khởi động không lặp lại thì bỏ các tuần đó (CSV: --tu-ngay) và nói rõ đã bỏ"
        )
    if a.con_lai is None:
        return 1 if loi else 0
    if a.con_lai < 1 or not 0 <= a.phat_sinh < 1:
        print("LỖI: --con-lai phải từ 1, --phat-sinh phải từ 0 tới dưới 1")
        return 2
    if len(dem) < TUAN_TOI_THIEU or sum(dem) == 0:
        print(
            f"KHÔNG DỰ BÁO: cần ít nhất {TUAN_TOI_THIEU} tuần trọn vẹn và có việc xong"
        )
        return 2
    if den.year > 9000:
        print("LỖI: --den-ngay quá xa")
        return 2
    kq = mo_phong(dem, a.con_lai, a.phat_sinh, 10000, 1)
    for p in (50, 85, 95):
        t = phan_vi(kq, p)
        if t >= TRAN_TUAN:
            print(f"{p}%: hơn {TRAN_TUAN} tuần, coi như không xong với nhịp này")
        else:
            print(f"{p}% khả năng xong trong {t} tuần, tới {den + timedelta(weeks=t)}")
    return 1 if loi else 0


def hong(viec: Callable[[], object]) -> None:
    """Việc này phải báo ValueError, không được im lặng cho qua."""
    try:
        viec()
    except ValueError:
        return
    raise AssertionError("đáng lẽ phải báo lỗi")


def tu_kiem() -> int:
    d = date
    assert phan_vi([1, 2, 3, 4], 50) == 2
    assert phan_vi([5], 85) == 5
    assert phan_vi(list(range(1, 21)), 85) == 17
    viec = [
        {"ma": "a", "bd": None, "xong": d(2026, 11, 4)},
        {"ma": "b", "bd": None, "xong": d(2026, 11, 10)},
        {"ma": "c", "bd": None, "xong": d(2026, 11, 24)},
        {"ma": "d", "bd": None, "xong": d(2026, 12, 1)},
    ]
    # Tuần 2/11 bỏ (tuần đầu), tuần 16/11 bằng 0 phải còn, tuần 30/11 đang dở phải bỏ.
    assert xong_moi_tuan(viec, d(2026, 12, 2)) == [1, 0, 1]
    # Chủ nhật là hết tuần: tuần đó tính là trọn vẹn.
    assert xong_moi_tuan(viec, d(2026, 12, 6)) == [1, 0, 1, 1]
    assert xong_moi_tuan([], d(2026, 12, 6)) == []
    # Bắt đầu 12/10 mà tới 4/11 mới xong việc đầu: tuần 0 phải nằm trong mẫu.
    som = [viec[0] | {"bd": d(2026, 10, 12)}, *viec[1:]]
    assert xong_moi_tuan(som, d(2026, 12, 2)) == [0, 0, 1, 1, 0, 1]
    assert xong_moi_tuan(som, d(2026, 12, 2), d(2026, 11, 9)) == [1, 0, 1]
    assert xong_moi_tuan(som, d(2026, 12, 2), d(2026, 11, 10)) == [0, 1]
    assert doc_tuan("5,0, 4") == [5, 0, 4]
    with tempfile.TemporaryDirectory() as tam:
        tep = Path(tam, "v.csv")
        tep.write_text("ma,bat_dau,xong\na,,2026-11-04\na,,2026-11-04\n", "utf-8")
        tot, loi = doc(str(tep), d(2026, 12, 2))
        assert len(tot) == 1 and loi == ["dòng 3: trùng mã a"]
        for chu in ("", "Mã;Bắt đầu;Xong\n", "id,start,done\n"):
            tep.write_text(chu, "utf-8")
            hong(lambda: doc(str(tep), d(2026, 12, 2)))
    for chu in ("5,-1", "5,,4", "năm"):
        hong(lambda: doc_tuan(chu))
    hong(lambda: doc_ngay("27/12/2026"))
    assert set(mo_phong([5], 10, 0, 50, 1)) == {2}
    assert set(mo_phong([5], 10, 0.5, 50, 1)) == {4}
    assert set(mo_phong([5], 11, 0, 50, 1)) == {3}
    kq = mo_phong([0, 0, 8, 2, 6, 4], 20, 0, 5000, 1)
    assert phan_vi(kq, 85) > phan_vi(kq, 50) >= 5
    print("tự kiểm: đạt")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawTextHelpFormatter
    )
    p.add_argument("tep", nargs="?")
    p.add_argument("--den-ngay", help="ngày lấy số, YYYY-MM-DD (mặc định hôm nay)")
    p.add_argument("--tu-ngay", help="chỉ lấy mẫu từ ngày này, YYYY-MM-DD")
    p.add_argument("--tuan", help="số xong từng tuần, vd 5,0,4,1,6,0; thay cho tệp CSV")
    p.add_argument("--con-lai", type=int)
    p.add_argument("--phat-sinh", type=float, default=0.0)
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args()
    if a.tu_kiem:
        return tu_kiem()
    if bool(a.tep) == bool(a.tuan):
        p.error("cần đúng một thứ: tệp CSV hoặc --tuan")
    if a.tuan and a.tu_ngay:
        p.error("--tu-ngay chỉ dùng với tệp CSV; với --tuan thì bớt số ở đầu")
    return chay(a)


if __name__ == "__main__":
    sys.exit(main())
