#!/usr/bin/env python3
"""Tính ngân sách lỗi và ngưỡng cảnh báo tốc độ đốt cho một SLO.

    python3 ngan_sach_loi.py --slo 99.9 --ngay 30 --yeu-cau-gio 500
    python3 ngan_sach_loi.py --tu-kiem

Báo ba chỗ hay sai khi chép ngưỡng mẫu: SLO thấp khiến cảnh báo không bao giờ
reo, lưu lượng ít khiến một lỗi đơn lẻ cũng gọi người dậy, và chu kỳ ngắn khiến
ngưỡng tụt dưới 1 nên reo cả khi đang tiêu trong mức cho phép.
"""

import argparse
import sys

# (phần ngân sách bị đốt, cửa sổ dài tính bằng giờ, cửa sổ ngắn, xử lý)
MUC = [
    (0.02, 1, "5 phút", "gọi ngay"),
    (0.05, 6, "30 phút", "gọi ngay"),
    (0.10, 72, "6 giờ", "tạo việc"),
]


def tinh(slo, ngay, yeu_cau_gio=None):
    if not 0 < slo < 100:
        raise ValueError("SLO phải nằm giữa 0 và 100; 100% không có ngân sách lỗi")
    if slo < 1:
        raise ValueError(f"SLO là phần trăm: gõ {slo * 100:g}, không phải {slo:g}")
    # viết xuôi để NaN và vô cực cũng bị chặn
    if not all(0 < x < 1e12 for x in (ngay, 1 if yeu_cau_gio is None else yeu_cau_gio)):
        raise ValueError("số ngày và số yêu cầu phải dương")
    cho_phep = round(1 - slo / 100, 12)
    hang = []
    for phan, gio, ngan, viec in MUC:
        nguong = phan * ngay * 24 / gio
        ty_le = nguong * cho_phep
        hang.append(
            {
                "gio": gio,
                "ngan": ngan,
                "viec": viec,
                "phan": phan,
                "nguong": nguong,
                "ty_le_loi": ty_le,
                "khong_bao_gio_reo": ty_le >= 1,
                "reo_oan": nguong < 1 - 1e-9,
                "gio_toi_da": phan * ngay * 24,
                "loi_de_reo": None
                if yeu_cau_gio is None
                else int(ty_le * yeu_cau_gio * gio) + 1,
            }
        )
    return {
        "phut_sap": cho_phep * ngay * 24 * 60,
        "loi_duoc_phep": None
        if yeu_cau_gio is None
        else cho_phep * yeu_cau_gio * 24 * ngay,
        "muc": hang,
    }


def in_ra(kq):
    print(f"Ngân sách: {kq['phut_sap']:.1f} phút sập hoàn toàn", end="")
    print(
        ""
        if kq["loi_duoc_phep"] is None
        else f", hoặc {kq['loi_duoc_phep']:.0f} yêu cầu lỗi"
    )
    for m in kq["muc"]:
        dong = (
            f"{m['gio']} giờ và {m['ngan']}: đốt > {m['nguong']:.4g} lần"
            f" (tỷ lệ lỗi > {100 * m['ty_le_loi']:.4g}%, hết {100 * m['phan']:.0f}% ngân sách), {m['viec']}"
        )
        if m["khong_bao_gio_reo"]:
            dong += "  <- KHÔNG BAO GIỜ REO: lỗi 100% vẫn dưới ngưỡng, hạ ngưỡng xuống"
        elif m["loi_de_reo"] is not None:
            dong += f"; reo khi có {m['loi_de_reo']} lỗi"
            if m["loi_de_reo"] < 10:
                dong += "  <- QUÁ NHẠY: đặt sàn số lỗi, gộp dịch vụ hoặc thêm phép thử giả lập"
        if m["reo_oan"]:
            dong += (
                "  <- NGƯỠNG DƯỚI 1: reo cả khi tiêu dưới mức cho phép; đặt ngưỡng 1,"
                f" hoặc rút cửa sổ dài còn tối đa {m['gio_toi_da']:.4g} giờ"
            )
        print(dong)


def tu_kiem():
    k = tinh(99.9, 30, 500)
    assert abs(k["phut_sap"] - 43.2) < 1e-6
    assert [round(m["nguong"], 6) for m in k["muc"]] == [14.4, 6.0, 1.0]
    assert abs(k["loi_duoc_phep"] - 360) < 1e-6
    assert k["muc"][0]["loi_de_reo"] == 8  # 1,44% của 500 là 7,2 nên cần lỗi thứ 8
    assert abs(tinh(99.9, 28)["muc"][0]["nguong"] - 13.44) < 1e-9
    assert tinh(90, 30)["muc"][0]["khong_bao_gio_reo"], "SLO 90%: đốt tối đa 10 lần"
    assert not tinh(95, 30)["muc"][0]["khong_bao_gio_reo"]
    assert not any(m["reo_oan"] for m in k["muc"]), "30 ngày: ngưỡng đúng bằng 1"
    ngan = tinh(99, 7)["muc"][2]
    assert ngan["reo_oan"] and abs(ngan["gio_toi_da"] - 16.8) < 1e-9
    assert tinh(99.9, 28)["muc"][2]["reo_oan"], "28 ngày: 0,933"
    for hong in (
        (0.999, 30, None),
        (100, 30, None),
        (0, 30, None),
        (99, 0, None),
        (99, float("nan"), None),
        (99, 30, 0),
    ):
        try:
            tinh(*hong)
        except ValueError:
            continue
        raise AssertionError(f"phải từ chối {hong}")
    print("tự kiểm đạt")


def main():
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    p.add_argument("--slo", type=float, help="phần trăm, ví dụ 99.9")
    p.add_argument("--ngay", type=float, default=30)
    p.add_argument("--yeu-cau-gio", type=float, help="số yêu cầu mỗi giờ lúc vắng nhất")
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args()
    if a.tu_kiem:
        tu_kiem()
        return 0
    if a.slo is None:
        p.error("cần --slo")
    try:
        in_ra(tinh(a.slo, a.ngay, a.yeu_cau_gio))
    except ValueError as loi:
        print(f"Sai đầu vào: {loi}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
