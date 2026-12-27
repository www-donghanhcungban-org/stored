#!/usr/bin/env python3
"""Kiểm tệp phụ đề SRT hoặc VTT: độ dài dòng, tốc độ đọc, thời gian hiện, chồng nhau, tên bị ngắt.

Mặc định theo mức tiếng Việt: 42 ký tự mỗi dòng, 2 dòng, 17 ký tự mỗi giây, hiện 0,833–7 giây.
Mã thoát: 0 đạt, 1 có lỗi, 2 không đọc được tệp.
Chạy thử: python3 kiem_phu_de.py --tu-kiem
"""

import argparse
import re
import sys
import unicodedata

GIO = re.compile(
    r"(?:(\d+):)?(\d{1,2}):(\d{2})[.,](\d{3})\s*-->\s*(?:(\d+):)?(\d{1,2}):(\d{2})[.,](\d{3})"
)
THE = re.compile(r"<[^>]*>|\{\\[^}]*\}")


def giay(gio, phut, giay_, mili):
    """Đổi các phần của mốc giờ ra giây."""
    return int(gio or 0) * 3600 + int(phut) * 60 + int(giay_) + int(mili) / 1000


def doc(text):
    """Trả về danh sách (bắt đầu, kết thúc, [dòng chữ])."""
    cue = []
    text = text.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n")
    for khoi in re.split(r"\n\s*\n", text):
        dong = khoi.strip("\n").split("\n")
        i = next((n for n, d in enumerate(dong) if GIO.search(d)), None)
        if i is None:
            if any("-->" in d for d in dong):
                raise ValueError(f"mốc giờ sai khuôn: {khoi.strip()[:60]!r}")
            continue
        p = GIO.search(dong[i]).groups()
        chu = [THE.sub("", d).strip() for d in dong[i + 1 :]]
        cue.append((giay(*p[:4]), giay(*p[4:]), [c for c in chu if c]))
    return cue


def ten_bi_ngat(dong):
    """Dòng trên kết bằng từ viết hoa, dòng dưới mở bằng từ viết hoa."""
    for tren, duoi in zip(dong, dong[1:]):
        cuoi, dau = tren.split()[-1], duoi.split()[0]
        if cuoi[:1].isupper() and cuoi[-1].isalnum() and dau[:1].isupper():
            return f"{cuoi} / {dau}"
    return ""


def kiem(cue, dong_toi_da, so_dong, cps, ngan, lau, dai_video=None):
    """Trả về danh sách (mức, số thứ tự, lời báo)."""
    ra = []
    truoc = None
    for n, (a, b, dong) in enumerate(cue, 1):
        if b <= a:
            ra.append(("LỖI", n, f"giờ kết thúc {b:.3f} không sau giờ bắt đầu {a:.3f}"))
            continue
        if not dong:
            ra.append(("LỖI", n, "không có chữ"))
            continue
        dong = [unicodedata.normalize("NFC", d) for d in dong]
        so_chu, dai = sum(map(len, dong)), b - a
        if len(dong) > so_dong:
            ra.append(("LỖI", n, f"{len(dong)} dòng, tối đa {so_dong}"))
        for d in dong:
            if len(d) > dong_toi_da:
                ra.append(("LỖI", n, f"dòng {len(d)} ký tự, tối đa {dong_toi_da}: {d}"))
        if so_chu / dai > cps + 1e-6:
            can = so_chu / cps
            ra.append(
                (
                    "LỖI",
                    n,
                    f"{so_chu / dai:.1f} ký tự/giây, tối đa {cps}; cần {can:.2f} giây",
                )
            )
        if dai < ngan - 1e-6:
            ra.append(("LỖI", n, f"hiện {dai:.2f} giây, tối thiểu {ngan}"))
        if dai > lau + 1e-6:
            ra.append(("LỖI", n, f"hiện {dai:.2f} giây, tối đa {lau}"))
        if truoc is not None and a < truoc - 1e-6:
            ra.append(
                ("LỖI", n, f"bắt đầu trước khi câu trên tắt {truoc - a:.3f} giây")
            )
        if dai_video is not None and b > dai_video + 1e-6:
            ra.append(("LỖI", n, f"kết thúc {b:.3f} sau khi video hết {dai_video}"))
        ten = ten_bi_ngat(dong)
        if ten:
            ra.append(("XEM", n, f"có thể ngắt đôi tên riêng: {ten}"))
        truoc = b
    return ra


def tu_kiem():
    """Kiểm các ca biên."""
    m = (42, 2, 17, 0.833, 7)

    def loi(text, dai=None):
        return kiem(doc(text), *m, dai)

    tot = "1\n00:00:01,000 --> 00:00:03,000\nHà Nội mưa phùn\n"
    assert loi(tot) == []
    assert loi("WEBVTT\n\n00:01.000 --> 00:03.000 line:80%\n<i>Hà Nội</i>\n") == []
    assert loi("\ufeff" + tot.replace("\n", "\r\n")) == []
    assert "ký tự/giây" in loi(tot.replace("03,000", "01,850"))[0][2]
    assert "tối thiểu" in loi("1\n00:00:01,000 --> 00:00:01,500\nVâng\n")[0][2]
    assert "không sau" in loi(tot.replace("03,000", "01,000"))[0][2]
    chong = tot + "\n2\n00:00:02,900 --> 00:00:05,000\nđường ướt\n"
    assert "trước khi" in loi(chong)[0][2]
    lien = tot + "\n2\n00:00:03,000 --> 00:00:05,000\nđường ướt\n"
    assert loi(lien) == []
    assert "video hết" in loi(tot, 2.5)[0][2]
    ten = "1\n00:00:01,000 --> 00:00:04,000\nChuyến bay đi Hà\nNội bị hoãn\n"
    assert loi(ten)[0][0] == "XEM"
    cau = "1\n00:00:01,000 --> 00:00:04,000\nTới Huế.\nMưa rồi\n"
    assert loi(cau) == []
    dung = "1\n00:00:01,000 --> 00:00:04,000\n" + "ạ" * 42 + "\n"
    assert loi(dung) == []
    roi = unicodedata.normalize("NFD", dung)
    assert loi(roi) == [], "dấu tổ hợp không được tính thành ký tự thừa"
    try:
        doc("1\n00:00:1 --> 00:00:03\nhỏng\n")
    except ValueError:
        pass
    else:
        raise AssertionError("mốc giờ sai phải báo lỗi")
    print("tự kiểm: đạt")


def main():
    """Điểm vào dòng lệnh."""
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    p.add_argument("tep", nargs="?")
    p.add_argument("--ky-tu-dong", type=int, default=42)
    p.add_argument("--so-dong", type=int, default=2)
    p.add_argument("--cps", type=float, default=17)
    p.add_argument("--ngan-nhat", type=float, default=0.833)
    p.add_argument("--lau-nhat", type=float, default=7)
    p.add_argument("--dai-video", type=float, help="số giây của video, lấy từ ffprobe")
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args()
    if a.tu_kiem:
        tu_kiem()
        return 0
    if not a.tep:
        p.error("cần đường dẫn tệp SRT hoặc VTT")
    try:
        with open(a.tep, encoding="utf-8") as f:
            cue = doc(f.read())
    except (OSError, ValueError) as e:
        print(f"lỗi: {e}", file=sys.stderr)
        return 2
    if not cue:
        print("lỗi: tệp không có câu phụ đề nào", file=sys.stderr)
        return 2
    ra = kiem(cue, a.ky_tu_dong, a.so_dong, a.cps, a.ngan_nhat, a.lau_nhat, a.dai_video)
    for muc, n, loi in ra:
        print(f"{muc} câu {n}: {loi}")
    so_loi = sum(muc == "LỖI" for muc, _, _ in ra)
    print(f"{len(cue)} câu, {so_loi} lỗi, {len(ra) - so_loi} chỗ cần xem")
    return 1 if so_loi else 0


if __name__ == "__main__":
    raise SystemExit(main())
