#!/usr/bin/env python3
"""Ba phép tính của thử nghiệm A/B hay bị làm sai: cỡ mẫu, lệch tỷ lệ chia, đọc kết quả.

  co-mau   cần bao nhiêu người mỗi nhánh, chạy mấy tuần; hoặc với lượng người đang có
           thì thấy được mức thay đổi nhỏ nhất là bao nhiêu
  srm      số người vào hai nhánh có khớp tỷ lệ đã đặt không (chi bình phương)
  doc      chênh lệch kèm khoảng tin cậy, chỉ sau khi SRM đạt; từ ba nhánh thì thêm --nhanh
           đúng như lúc tính cỡ mẫu để khoảng rộng ra theo số phép so

Chỉ dùng cho chỉ số dạng tỷ lệ, mỗi người tính một lần, cỡ mẫu chốt trước, đọc một lần.
Doanh thu, số lần, tỷ số có mẫu số thay đổi, hoặc xem giữa chừng: cần phép khác.

Mã thoát: 0 đạt, 1 có cảnh báo chặn (SRM, chạy quá 8 tuần), 2 đầu vào sai.
Chạy thử: python3 thi_nghiem.py --tu-kiem
"""

import argparse
import math
import sys
from statistics import NormalDist

CHUAN = NormalDist()
NGUONG_SRM = 0.001


def ty_le(chu):
    """Nhận 3%, 3, hoặc 0.03. Số từ 1 trở lên hiểu là phần trăm."""
    chu = str(chu).strip().replace(",", ".")
    gia_tri = float(chu.rstrip("%"))
    if chu.endswith("%") or gia_tri >= 1:
        gia_tri /= 100
    if not 0 < gia_tri < 1:
        raise argparse.ArgumentTypeError(f"{chu} phải nằm giữa 0 và 100%")
    return gia_tri


def muc_tang(chu):
    """Mức tăng tương đối: đọc như ty_le nhưng nhận cả từ 100% trở lên."""
    chu = str(chu).strip().replace(",", ".")
    gia_tri = float(chu.rstrip("%"))
    if chu.endswith("%") or gia_tri >= 1:
        gia_tri /= 100
    if not 0 < gia_tri < math.inf:
        raise argparse.ArgumentTypeError(f"{chu} phải lớn hơn 0")
    return gia_tri


def chia_alpha(alpha, nhanh):
    """Alpha cho mỗi phép so với bản gốc; dùng chung cho lúc tính cỡ mẫu và lúc đọc."""
    if nhanh < 2:
        raise ValueError("cần ít nhất hai nhánh, tính cả bản gốc")
    if not 0 < alpha < 1:
        raise ValueError(f"--alpha {alpha} phải nằm giữa 0 và 1, ví dụ 0.05")
    return alpha / (nhanh - 1)


def so_tuan(nguoi, moi_ngay):
    """Số tuần trọn; đủ người sớm vẫn chạy ít nhất 2 tuần (references/thi-nghiem.md)."""
    return max(2, math.ceil(nguoi / moi_ngay / 7))


def co_mau(goc, moi, alpha=0.05, suc_manh=0.8, nhanh=2):
    """Số người mỗi nhánh, hai phía. Nhiều nhánh thì chia alpha cho số phép so với gốc."""
    if not 0 < moi < 1 or goc == moi:
        raise ValueError(f"tỷ lệ đích {moi:.4f} không hợp lệ hoặc bằng tỷ lệ gốc")
    za = CHUAN.inv_cdf(1 - chia_alpha(alpha, nhanh) / 2)
    zb = CHUAN.inv_cdf(suc_manh)
    giua = (goc + moi) / 2
    tu = za * math.sqrt(2 * giua * (1 - giua))
    tu += zb * math.sqrt(goc * (1 - goc) + moi * (1 - moi))
    return math.ceil((tu / (moi - goc)) ** 2)


def muc_nho_nhat(goc, n, alpha=0.05, suc_manh=0.8, nhanh=2):
    """Mức tăng tương đối nhỏ nhất thấy được với n người mỗi nhánh; None nếu không thể."""
    thap, cao = 1e-6, 1 / goc - 1 - 1e-9
    if co_mau(goc, goc * (1 + cao), alpha, suc_manh, nhanh) > n:
        return None
    for _ in range(80):
        giua = (thap + cao) / 2
        if co_mau(goc, goc * (1 + giua), alpha, suc_manh, nhanh) > n:
            thap = giua
        else:
            cao = giua
    return cao


def duoi_chi2(x, bac):
    """Xác suất chi bình phương lớn hơn x, bậc tự do nguyên dương."""
    if x <= 0:
        return 1.0
    nua = x / 2
    if bac % 2:
        p, hang, a = (
            math.erfc(math.sqrt(nua)),
            math.sqrt(nua / math.pi) * 2 * math.exp(-nua),
            1.5,
        )
    else:
        p, hang, a = math.exp(-nua), nua * math.exp(-nua), 2.0
    for _ in range((bac - 1) // 2):
        p += hang
        hang *= nua / a
        a += 1
    return min(p, 1.0)


def srm(dem, phan):
    """Trả về xác suất gặp lệch cỡ này nếu bộ chia đúng."""
    if (
        len(dem) != len(phan)
        or len(dem) < 2
        or min(phan) <= 0
        or min(dem) < 0
        or sum(dem) == 0
    ):
        raise ValueError(
            "số nhánh và tỷ lệ phải khớp, từ hai nhánh, tỷ lệ dương, có người"
        )
    tong, tong_phan = sum(dem), sum(phan)
    mong = [tong * p / tong_phan for p in phan]
    return duoi_chi2(sum((d - m) ** 2 / m for d, m in zip(dem, mong)), len(dem) - 1)


def khoang_wilson(x, n, z):
    """Khoảng Wilson, dùng được cả khi 0 lượt chuyển đổi."""
    p, m = x / n, 1 + z * z / n
    tam = (p + z * z / (2 * n)) / m
    nua = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / m
    return max(0.0, tam - nua), min(1.0, tam + nua)


def doc_ket_qua(xa, na, xb, nb, alpha=0.05):
    """Chênh lệch tuyệt đối B trừ A và khoảng tin cậy Newcombe."""
    if not (0 <= xa <= na and 0 <= xb <= nb and na and nb):
        raise ValueError("số chuyển đổi phải từ 0 tới số người, và mỗi nhánh có người")
    z = CHUAN.inv_cdf(1 - alpha / 2)
    pa, pb = xa / na, xb / nb
    la, ua = khoang_wilson(xa, na, z)
    lb, ub = khoang_wilson(xb, nb, z)
    lech = pb - pa
    thap = lech - math.sqrt((pb - lb) ** 2 + (ua - pa) ** 2)
    cao = lech + math.sqrt((ub - pb) ** 2 + (pa - la) ** 2)
    return pa, pb, lech, thap, cao


def lenh_co_mau(a):
    """In cỡ mẫu và thời gian, hoặc mức nhỏ nhất thấy được."""
    chia_alpha(a.alpha, a.nhanh)
    for ten, gia_tri in (("--moi-ngay", a.moi_ngay), ("--tuan", a.tuan)):
        if gia_tri is not None and not 0 < gia_tri < math.inf:
            raise ValueError(f"{ten} phải là số lớn hơn 0")
    if a.tang is not None and a.goc * (1 + a.tang) >= 1:
        raise ValueError(
            f"tăng {a.tang:.1%} từ {a.goc:.2%} thì chạm hoặc vượt 100%, không thể đạt"
        )
    ra = 0
    if a.nhanh > 2:
        print(
            f"{a.nhanh - 1} phép so với bản gốc: đã chia alpha {a.alpha} cho {a.nhanh - 1}."
        )
    if a.tang is not None:
        print(f"Tỷ lệ gốc {a.goc:.2%}, sức mạnh {a.suc_manh:.0%}, hai phía")
        for he_so in (0.5, 1, 2):
            tang = a.tang * he_so
            if a.goc * (1 + tang) >= 1:
                continue
            n = co_mau(a.goc, a.goc * (1 + tang), a.alpha, a.suc_manh, a.nhanh)
            dong = f"  tăng {tang:.1%} ({a.goc:.2%} → {a.goc * (1 + tang):.2%}): {n:,} người mỗi nhánh"
            if a.moi_ngay:
                tuan = so_tuan(n * a.nhanh, a.moi_ngay)
                dong += f", {tuan} tuần trọn"
                if he_so == 1 and tuan > 8:
                    ra = 1
            print(dong + ("   ← mức đã chọn" if he_so == 1 else ""))
        if ra:
            print(
                "Quá 8 tuần: chọn chỉ số gần hơn, thay đổi mạnh hơn, hoặc quyết bằng cách khác."
            )
    elif a.moi_ngay and a.tuan:
        n = int(a.moi_ngay * 7 * a.tuan / a.nhanh)
        muc = muc_nho_nhat(a.goc, n, a.alpha, a.suc_manh, a.nhanh)
        if muc is None:
            print(
                f"{n:,} người mỗi nhánh sau {a.tuan} tuần: không thấy được mức tăng nào."
            )
            return 1
        print(
            f"{n:,} người mỗi nhánh sau {a.tuan} tuần: nhỏ nhất thấy được là tăng {muc:.1%}"
        )
        print(
            f"  tức {a.goc:.2%} → {a.goc * (1 + muc):.2%}. Thay đổi yếu hơn thì đừng thử."
        )
        if a.tuan < 2:
            print(
                "  Dưới 2 tuần: chưa qua đủ hai vòng ngày trong tuần; chạy ít nhất 2 tuần."
            )
    else:
        raise ValueError("cần --tang, hoặc --moi-ngay cùng --tuan")
    return ra


def lenh_srm(dem, phan):
    """In kết luận lệch tỷ lệ chia."""
    phan = phan or [1] * len(dem)
    p = srm(dem, phan)
    chia = " / ".join(f"{d:,} ({d / sum(dem):.2%})" for d in dem)
    print(f"Chia thật: {chia}; xác suất gặp lệch cỡ này nếu bộ chia đúng: {p:.2g}")
    if p < NGUONG_SRM:
        print(
            f"LỆCH (dưới {NGUONG_SRM}): không đọc kết quả. Tìm chỗ ghi nhận bị mất người trước."
        )
        return 1
    print("Không thấy lệch.")
    return 0


def lenh_doc(a):
    """Kiểm SRM rồi mới in chênh lệch."""
    alpha = chia_alpha(a.alpha, a.nhanh)
    if lenh_srm([a.a[1], a.b[1]], a.ty_le):
        return 1
    if a.nhanh > 2:
        print(
            f"{a.nhanh - 1} phép so với bản gốc: đã chia alpha {a.alpha} cho {a.nhanh - 1}. "
            "SRM ở trên mới xét hai nhánh; chạy srm với mọi nhánh."
        )
    pa, pb, lech, thap, cao = doc_ket_qua(*a.a, *a.b, alpha)
    print(f"A {pa:.3%}, B {pb:.3%}, chênh {lech * 100:+.3f} điểm %")
    print(
        f"  khoảng tin cậy {1 - alpha:.1%}: {thap * 100:+.3f} tới {cao * 100:+.3f} điểm %"
    )
    if thap > 0 or cao < 0:
        print(
            f"  B {'cao' if thap > 0 else 'thấp'} hơn A. So đầu khoảng gần 0 với mức đáng làm đã ghi trước."
        )
    else:
        print(
            "  Chưa phân biệt được với 0. Đây KHÔNG phải bằng chứng là không có tác động:"
        )
        print(
            "  khoảng trên cho biết còn có thể lợi hoặc hại tới đâu. Đừng chạy thêm cho tới khi có ý nghĩa."
        )
    return 0


def tu_kiem():
    """Các ca dễ sai."""
    assert ty_le("3%") == ty_le("3") == ty_le("0.03") == ty_le("0,03")
    assert co_mau(0.03, 0.036) == 13914
    assert co_mau(0.03, 0.036, suc_manh=0.5) < 0.52 * co_mau(0.03, 0.036)
    assert co_mau(0.03, 0.036, nhanh=3) > co_mau(0.03, 0.036)
    muc = muc_nho_nhat(0.03, 13914)
    assert muc and abs(muc - 0.2) < 1e-3
    assert muc_nho_nhat(0.5, 2) is None
    assert abs(duoi_chi2(3.841459, 1) - 0.05) < 1e-6
    assert abs(duoi_chi2(5.991465, 2) - 0.05) < 1e-6
    assert abs(duoi_chi2(7.814728, 3) - 0.05) < 1e-6
    assert srm([110, 90], [1, 1]) > 0.05
    assert srm([101_000, 99_000], [50, 50]) < NGUONG_SRM
    assert srm([9_000, 1_000], [90, 10]) == 1.0
    _, _, lech, thap, cao = doc_ket_qua(0, 200, 0, 200)
    assert lech == 0 and thap < 0 < cao
    _, _, _, thap, _ = doc_ket_qua(300, 10_000, 400, 10_000)
    assert thap > 0
    # cùng số liệu: hai nhánh thì B thắng, bốn nhánh thì chưa phân biệt được
    kq = (300, 10_000, 355, 10_000)
    assert doc_ket_qua(*kq)[3] > 0 > doc_ket_qua(*kq, chia_alpha(0.05, 4))[3]
    assert muc_tang("100%") == muc_tang("100") == 1 and muc_tang("0,1") == 0.1
    assert so_tuan(5036, 5000) == 2 and so_tuan(107_000, 800) == 20
    dung = argparse.Namespace(
        goc=0.02, tang=0.1, moi_ngay=400, tuan=None, nhanh=2, alpha=0.05, suc_manh=0.8
    )
    for doi in (
        {"moi_ngay": -400},
        {"moi_ngay": 0},
        {"tang": None, "tuan": -2},
        {"goc": 0.6, "tang": 0.7},
        {"nhanh": 1},
        {"tang": None, "tuan": math.inf},
    ):
        try:
            lenh_co_mau(argparse.Namespace(**{**vars(dung), **doi}))
        except ValueError:
            continue
        raise AssertionError(f"đáng lẽ phải báo lỗi: {doi}")
    for sai in (
        lambda: chia_alpha(0.05, 1),
        lambda: chia_alpha(5, 2),
        lambda: srm([1], [1]),
        lambda: doc_ket_qua(5, 3, 1, 3),
        lambda: co_mau(0.9, 1.1),
    ):
        try:
            sai()
        except ValueError:
            continue
        raise AssertionError("đáng lẽ phải báo lỗi")
    print("tự kiểm: đạt")


def main():
    p = argparse.ArgumentParser(description="Cỡ mẫu, SRM và đọc kết quả A/B.")
    p.add_argument("--tu-kiem", action="store_true", help="chạy các ca kiểm có sẵn")
    con = p.add_subparsers(dest="lenh")
    c = con.add_parser("co-mau", help="cỡ mẫu và thời gian chạy")
    c.add_argument("--goc", type=ty_le, required=True, help="tỷ lệ hiện tại, ví dụ 3%%")
    c.add_argument(
        "--tang",
        type=muc_tang,
        help="mức tăng TƯƠNG ĐỐI nhỏ nhất đáng làm, ví dụ 10%%; được từ 100%% trở lên",
    )
    c.add_argument(
        "--moi-ngay", type=float, help="số NGƯỜI MỚI vào thử nghiệm mỗi ngày, mọi nhánh"
    )
    c.add_argument("--tuan", type=float, help="số tuần chạy được, dùng khi bỏ --tang")
    c.add_argument("--nhanh", type=int, default=2, help="số nhánh, tính cả bản gốc")
    c.add_argument("--alpha", type=float, default=0.05)
    c.add_argument("--suc-manh", type=ty_le, default=0.8)
    s = con.add_parser("srm", help="kiểm lệch tỷ lệ chia")
    s.add_argument("dem", type=int, nargs="+", help="số người mỗi nhánh")
    s.add_argument("--ty-le", type=float, nargs="+", help="tỷ lệ đã đặt, ví dụ 90 10")
    d = con.add_parser("doc", help="đọc kết quả một lần khi đủ mẫu")
    d.add_argument("--a", type=int, nargs=2, required=True, metavar=("CHUYEN", "NGUOI"))
    d.add_argument("--b", type=int, nargs=2, required=True, metavar=("CHUYEN", "NGUOI"))
    d.add_argument("--ty-le", type=float, nargs=2)
    d.add_argument(
        "--nhanh",
        type=int,
        default=2,
        help="tổng số nhánh của thử nghiệm, tính cả bản gốc; như lúc chạy co-mau",
    )
    d.add_argument("--alpha", type=float, default=0.05, help="như lúc chạy co-mau")
    a = p.parse_args()
    if a.tu_kiem:
        tu_kiem()
        return 0
    try:
        if a.lenh == "co-mau":
            return lenh_co_mau(a)
        if a.lenh == "srm":
            return lenh_srm(a.dem, a.ty_le)
        if a.lenh == "doc":
            return lenh_doc(a)
    except (ValueError, ZeroDivisionError) as loi:
        print(f"Đầu vào sai: {loi}", file=sys.stderr)
        return 2
    p.error("chọn co-mau, srm, doc hoặc --tu-kiem")


if __name__ == "__main__":
    sys.exit(main())
