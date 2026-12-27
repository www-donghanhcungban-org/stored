#!/usr/bin/env python3
"""Đo model chấm có khớp người không, và suy tỷ lệ đạt thật từ điểm nó chấm.

TPR: người bảo đạt, máy cũng bảo đạt. TNR: người bảo hỏng, máy cũng bảo hỏng.
Tỷ lệ đạt đã sửa = (tỷ lệ máy chấm đạt + TNR - 1) / (TPR + TNR - 1), chặn trong [0, 1].

Dữ liệu là JSONL. Tệp nhãn: {"id": "a1", "nguoi": true, "may": false}
Tệp chạy thật (tùy chọn): {"id": "b7", "may": true}. Nhãn nhận true/false hoặc "đạt"/"hỏng", "pass"/"fail".

Dùng:
  python3 do_giam_khao.py nhan.jsonl
  python3 do_giam_khao.py nhan.jsonl --chay-that ket-qua.jsonl --muc 0.9
  python3 do_giam_khao.py --tu-kiem

Mã thoát: 0 đạt mức ở cả hai tỷ lệ; 1 chưa đạt, hoặc có phía dưới 30 ca; 2 dữ liệu không dùng được.
Phép sửa giả định ca chạy thật khó dễ tương tự ca đã gắn nhãn. Khác nhiều thì phải gắn nhãn lại.
"""

import argparse
import json
import math
import random
import sys
import unicodedata

DUNG, SAI = {"true", "đạt", "dat", "pass", "1"}, {"false", "hỏng", "hong", "fail", "0"}
IT_NHAT = 30


def nhan(v):
    s = unicodedata.normalize("NFC", str(v)).strip().lower()
    if s in DUNG:
        return True
    if s in SAI:
        return False
    raise ValueError(
        f"nhãn lạ: {v!r}. Ca máy không kết luận được thì đừng xóa dòng:"
        " chạy hai lần, một lần ghi mọi ca đó là hỏng, một lần ghi là đạt"
    )


def doc(duong_dan, cac_cot):
    """Trả danh sách (id, nhãn...) theo thứ tự cột."""
    ra, da_thay = [], set()
    with open(duong_dan, encoding="utf-8-sig") as f:
        for i, dong in enumerate(f, 1):
            if not dong.strip():
                continue
            try:
                d = json.loads(dong)
                ma = str(d["id"])
                gia_tri = tuple(nhan(d[c]) for c in cac_cot)
            except (KeyError, TypeError, ValueError) as e:
                raise ValueError(f"{duong_dan} dòng {i}: {e}") from None
            if ma in da_thay:
                raise ValueError(f"{duong_dan} dòng {i}: trùng id {ma}")
            da_thay.add(ma)
            ra.append((ma, *gia_tri))
    if not ra:
        raise ValueError(f"{duong_dan}: không có ca nào")
    return ra


def wilson(k, n, z=1.96):
    """Khoảng tin cậy 95% của một tỷ lệ; dùng được cả khi k = 0 hoặc k = n."""
    p, m = k / n, 1 + z * z / n
    giua, ria = (
        p + z * z / (2 * n),
        z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)),
    )
    return max(0.0, (giua - ria) / m), min(1.0, (giua + ria) / m)


def dem(dong):
    dat = [m for _, n, m in dong if n]
    hong = [m for _, n, m in dong if not n]
    if not dat or not hong:
        raise ValueError("cần cả ca người chấm đạt lẫn ca người chấm hỏng")
    return dat, hong


def sua(p, tpr, tnr):
    mau = tpr + tnr - 1
    if mau <= 0.05:
        raise ValueError(
            "TPR + TNR gần 1: model chấm không hơn tung đồng xu, sửa lời nhắc chấm trước"
        )
    return min(1.0, max(0.0, (p + tnr - 1) / mau))


def khoang_sua(dat, hong, that, lan=4000, hat=7):
    """Rút TPR, TNR và tỷ lệ chạy thật từ phân phối Beta (Jeffreys), để 30/30 vẫn có sai số.

    Hỏng quá 2,5% số lượt thì trả [0, 1].
    """
    r, ra, hu = random.Random(hat), [], 0
    td, th, tt = sum(dat), len(hong) - sum(hong), sum(that)
    for _ in range(lan):
        tpr = r.betavariate(td + 0.5, len(dat) - td + 0.5)
        tnr = r.betavariate(th + 0.5, len(hong) - th + 0.5)
        p = r.betavariate(tt + 0.5, len(that) - tt + 0.5)
        try:
            ra.append(sua(p, tpr, tnr))
        except ValueError:
            hu += 1
    if hu > lan * 0.025:
        return 0.0, 1.0
    ra.sort()
    return ra[int(0.025 * len(ra))], ra[min(len(ra) - 1, int(0.975 * len(ra)))]


def bao_cao(dong, that, muc):
    dat, hong = dem(dong)
    tp, tn = sum(dat), len(hong) - sum(hong)
    tpr, tnr = tp / len(dat), tn / len(hong)
    a, b = wilson(tp, len(dat)), wilson(tn, len(hong))
    print(
        f"TPR {tpr:.3f} [{a[0]:.3f}, {a[1]:.3f}]  {tp}/{len(dat)} ca đạt được chấm đạt"
    )
    print(f"TNR {tnr:.3f} [{b[0]:.3f}, {b[1]:.3f}]  {tn}/{len(hong)} ca hỏng bị bắt")
    print(f"khớp chung {(tp + tn) / len(dong):.3f} (đừng dùng số này để quyết)")
    print(
        "đạt oan, người hỏng máy đạt:",
        ", ".join(i for i, n, m in dong if m and not n) or "không",
    )
    print(
        "trượt oan, người đạt máy hỏng:",
        ", ".join(i for i, n, m in dong if n and not m) or "không",
    )
    if that:
        p = sum(that) / len(that)
        try:
            t = sua(p, tpr, tnr)
            lo, hi = khoang_sua(dat, hong, that)
            print(
                f"máy chấm đạt {p:.3f} trên {len(that)} ca; tỷ lệ đạt đã sửa {t:.3f} [{lo:.3f}, {hi:.3f}]"
            )
        except ValueError as e:
            print(f"không sửa được tỷ lệ đạt: {e}")
    if min(tpr, tnr) < muc:
        print(f"CHƯA ĐẠT mức {muc}: chỉ dùng để gợi ý, không dùng làm cổng")
        return 1
    if min(len(dat), len(hong)) < IT_NHAT:
        print(
            f"CHƯA KẾT LUẬN: số đo qua mức nhưng có phía dưới {IT_NHAT} ca, cần thêm nhãn"
        )
        return 1
    if min(a[0], b[0]) < muc:
        print(f"ĐẠT mức {muc} theo số đo; cận dưới còn thấp hơn mức, thêm nhãn để chắc")
    else:
        print(f"ĐẠT mức {muc}, cả cận dưới")
    return 0


def tu_kiem():
    import contextlib
    import io
    import os
    import tempfile

    def chay(nhom, that=(), muc=0.9):
        dong = [(f"c{i}", n, m) for i, (n, m) in enumerate(nhom)]
        with contextlib.redirect_stdout(io.StringIO()) as ra:
            ma = bao_cao(dong, list(that), muc)
        return ma, ra.getvalue()

    dat_dung, dat_truot, hong_dung, hong_lot = (
        (True, True),
        (True, False),
        (False, False),
        (False, True),
    )
    assert abs(sua(0.80, 0.92, 0.88) - 0.85) < 1e-9
    assert sua(1.0, 0.9, 0.9) == 1.0 and sua(0.0, 0.9, 0.9) == 0.0  # chặn biên
    # luôn chấm đạt: khớp chung 95% nhưng TNR bằng 0
    ma, chu = chay([dat_dung] * 95 + [hong_lot] * 5, [True] * 50)
    assert (
        ma == 1
        and "khớp chung 0.950" in chu
        and "TNR 0.000" in chu
        and "không sửa được" in chu
    )
    ma, chu = chay([dat_dung] * 200 + [hong_dung] * 200)
    assert ma == 0 and "cả cận dưới" in chu
    ma, chu = chay([dat_dung] * 10 + [hong_dung] * 10)
    assert ma == 1 and "CHƯA KẾT LUẬN" in chu
    ma, chu = chay([dat_dung] * 47 + [dat_truot] + [hong_dung] * 47 + [hong_lot])
    assert (
        ma == 0
        and "thêm nhãn" in chu
        and "máy đạt: c95" in chu
        and "máy hỏng: c47" in chu
    )
    lo, hi = khoang_sua(
        [True] * 46 + [False] * 4,
        [False] * 44 + [True] * 6,
        [True] * 400 + [False] * 100,
    )
    assert lo < 0.85 < hi and hi - lo > 0.05
    # đo được 30/30 không có nghĩa là hết sai số
    lo, hi = khoang_sua([True] * 30, [False] * 30, [True] * 800 + [False] * 200)
    assert lo < 0.80 and hi > 0.85
    lo, hi = wilson(0, 20)
    assert lo == 0 and 0.1 < hi < 0.2
    assert (
        nhan("Đạt")
        and nhan(unicodedata.normalize("NFD", "đạt"))
        and nhan(True)
        and not nhan("fail")
        and not nhan(0)
    )
    mot_phia = [("a", True, True)]
    for hong in (
        lambda: dem(mot_phia),
        lambda: nhan(None),
        lambda: nhan(""),
        lambda: sua(0.5, 0.5, 0.5),
    ):
        try:
            hong()
        except ValueError:
            continue
        raise AssertionError("dữ liệu hỏng mà không báo")
    try:
        nhan("khong_du_can_cu")
    except ValueError as e:
        assert "chạy hai lần" in str(e)
    else:
        raise AssertionError("ca không đủ căn cứ mà nhận làm nhãn")
    with tempfile.TemporaryDirectory() as thu_muc:
        rong = os.path.join(thu_muc, "rong.jsonl")
        with open(rong, "w", encoding="utf-8") as f:
            f.write("\n")
        try:
            doc(rong, ("may",))
        except ValueError:
            pass
        else:
            raise AssertionError("tệp rỗng mà không báo")
    print("tự kiểm: OK")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("nhan", nargs="?")
    ap.add_argument("--chay-that", help="JSONL các ca chạy thật chỉ có nhãn của máy")
    ap.add_argument(
        "--muc", type=float, default=0.9, help="mức tối thiểu cho cả TPR và TNR"
    )
    ap.add_argument("--tu-kiem", action="store_true")
    a = ap.parse_args()
    if a.tu_kiem:
        return tu_kiem()
    if not a.nhan:
        ap.error("cần tệp nhãn JSONL")
    if not 0.5 < a.muc < 1:
        ap.error("--muc nằm giữa 0.5 và 1, ví dụ 0.9")
    try:
        dong = doc(a.nhan, ("nguoi", "may"))
        that = [m for _, m in doc(a.chay_that, ("may",))] if a.chay_that else []
        return bao_cao(dong, that, a.muc)
    except (OSError, ValueError) as e:
        print(f"không đo được: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
