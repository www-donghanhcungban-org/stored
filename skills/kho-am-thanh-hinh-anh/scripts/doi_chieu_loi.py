#!/usr/bin/env python3
"""Đối chiếu chữ máy nghe được với chữ đúng, cho tiếng Việt.

Dùng cho hai việc: chấm model chép lời, và kiểm giọng đọc bằng cách chép lời ngược.
Vào: tệp CSV có cột id, chuan, may, và cột nhom nếu muốn chia vùng giọng, mức ồn, giọng đọc.
Ra: tỷ lệ lỗi từ của từng nhóm, tỷ lệ đúng riêng cho cụm số và tên riêng,
chữ máy bịa trên đoạn im lặng, các câu tệ nhất.

Trước khi so, hai bên được đưa về cùng một dạng để không đếm khác biệt chính tả là lỗi nghe:
Unicode NFC, chữ thường, bỏ dấu câu, "hoà" thành "hòa", "1.500.000đ" thành chữ,
"500k" thành "500 nghìn", "1tr5" thành "1 triệu 5", ngàn/nghìn, lẻ/linh, bẩy/bảy.
Cụm số là: số viết bằng chữ số, hoặc từ hai từ chỉ số đứng liền nhau.
Cụm số chỉ đúng khi máy không thêm từ chỉ số vào sát hai đầu: 15 nghìn thành 115 nghìn là sai.
Số điện thoại viết rời được đọc từng số khi bắt đầu bằng 0 và có 10–11 số; 1900 và +84 thì chưa.
"Một triệu rưỡi" chưa được coi là một với 1.500.000: câu này bị báo sai thì xem lại bằng tay.

Mã thoát: 0 đạt, 1 vượt ngưỡng đặt bằng --nguong hoặc sai số, sai tên khi bật --nghiem,
2 không đọc được, hoặc đặt --nguong mà cả tệp không có chữ đúng để so.
Chạy thử: python3 doi_chieu_loi.py --tu-kiem
"""

import argparse
import contextlib
import csv
import io
import re
import sys
import unicodedata

CHU_SO = ["không", "một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín"]
TU_SO = set(CHU_SO) | set(
    "mười mươi mốt lăm tư chục trăm nghìn vạn triệu tỷ linh phẩy rưỡi".split()
)
DONG_NGHIA = {"ngàn": "nghìn", "lẻ": "linh", "bẩy": "bảy", "tỉ": "tỷ", "nhăm": "lăm"}
DAU_CU = {}
for goc, bang in (("oa", "òóỏõọ|àáảãạ"), ("oe", "òóỏõọ|èéẻẽẹ"), ("uy", "ùúủũụ|ỳýỷỹỵ")):
    dau_truoc, dau_sau = bang.split("|")
    for truoc, sau in zip(dau_truoc, dau_sau):
        DAU_CU[goc[0] + sau] = truoc + goc[1]
KIEU_CU = re.compile(r"(?<!q)(" + "|".join(DAU_CU) + r")\b")
SO = re.compile(r"\d+(?:\.\d{3})+(?:,\d+)?|\d+(?:[.,]\d+)?")
# "1,500,000" kiểu Anh, và số điện thoại viết rời cùng một dấu ngăn
SO_KIEU_ANH = re.compile(r"(?<![\d.,])\d{1,3}(?:,\d{3}){2,}(?![\d,])")
SO_GOI = re.compile(r"(?<![\d.,])0\d{1,3}([ .-])\d{2,4}(?:\1\d{2,4}){1,3}(?![.,]?\d)")
TOI_DA = 25_000_000


def doc_ba_so(n, du_tram):
    """Đọc số 0–999; du_tram bắt đọc cả "không trăm"."""
    tram, chuc, le = n // 100, n // 10 % 10, n % 10
    ra = [CHU_SO[tram], "trăm"] if tram or du_tram else []
    if chuc == 0:
        if le:
            ra += (["linh"] if ra else []) + [CHU_SO[le]]
        return ra
    ra += ["mười"] if chuc == 1 else [CHU_SO[chuc], "mươi"]
    if le == 1 and chuc > 1:
        ra.append("mốt")
    elif le == 5:
        ra.append("lăm")
    elif le:
        ra.append(CHU_SO[le])
    return ra


def doc_so(chu):
    """Đổi một số viết bằng chữ số thành danh sách từ. Mã và số điện thoại đọc từng số."""
    thap_phan = ""
    if re.fullmatch(r"\d+(?:\.\d{3})+(?:,\d+)?", chu):
        chu = chu.replace(".", "")
    if "," in chu or "." in chu:
        chu, thap_phan = re.split(r"[.,]", chu)
    if (len(chu) > 1 and chu[0] == "0") or len(chu) > 12:
        ra = [CHU_SO[int(c)] for c in chu]
    elif int(chu) == 0:
        ra = ["không"]
    else:
        n, nhom = int(chu), []
        while n:
            nhom.append(n % 1000)
            n //= 1000
        ra = []
        for i in range(len(nhom) - 1, -1, -1):
            if nhom[i]:
                ra += doc_ba_so(nhom[i], bool(ra))
                ra += [["nghìn"], ["triệu"], ["tỷ"]][i - 1] if i else []
    if thap_phan:
        ra += ["phẩy"] + [CHU_SO[int(c)] for c in thap_phan]
    return ra


def gop_so_goi(m):
    """Gộp các nhóm đầu đủ 10–11 số thành một dãy; không đủ thì để nguyên."""
    nhom = m.group().split(m[1])
    for k in range(len(nhom), 2, -1):
        so = "".join(nhom[:k])
        if len(so) in (10, 11):
            return " ".join([so, *nhom[k:]])
    return m.group()


def tach(van_ban):
    """Trả về (danh sách từ đã chuẩn hóa, danh sách khoảng [đầu, cuối) của các cụm số)."""
    van_ban = unicodedata.normalize("NFC", van_ban or "").lower()
    van_ban = SO_KIEU_ANH.sub(lambda m: m.group().replace(",", "."), van_ban)
    van_ban = SO_GOI.sub(gop_so_goi, van_ban)
    van_ban = re.sub(r"(?<=\d)k\b", " nghìn ", van_ban)
    van_ban = re.sub(r"(?<=\d)tr(?=\d|\b)", " triệu ", van_ban)
    van_ban = re.sub(r"(?<=\d)\s*(?:đ|₫|vnđ|vnd)\b", " đồng ", van_ban)
    van_ban = van_ban.replace("₫", " đồng ").replace("%", " phần trăm ")
    van_ban = KIEU_CU.sub(lambda m: DAU_CU[m.group(1)], van_ban)
    tu, cum = [], []
    cuoi = 0
    for m in SO.finditer(van_ban):
        tu += re.findall(r"[^\W_]+", van_ban[cuoi : m.start()])
        doc = doc_so(m.group())
        cum.append((len(tu), len(tu) + len(doc)))
        tu += doc
        cuoi = m.end()
    tu += re.findall(r"[^\W_]+", van_ban[cuoi:])
    tu = [DONG_NGHIA.get(t, t) for t in tu]
    i = 0
    while i < len(tu):
        j = i
        while j < len(tu) and tu[j] in TU_SO:
            j += 1
        if j - i >= 2:
            cum = [c for c in cum if c[1] <= i or c[0] >= j] + [(i, j)]
        i = max(j, i + 1)
    return tu, sorted(cum)


def can_hang(chuan, may):
    """Căn hai chuỗi từ. Trả về danh sách (thao tác, vị trí chuẩn, vị trí máy): = S D I."""
    n, m = len(chuan), len(may)
    if n * m > TOI_DA:
        raise ValueError(
            f"đoạn quá dài ({n} × {m} từ), cắt thành từng câu hoặc từng phút"
        )
    bang = [list(range(m + 1))]
    for i in range(1, n + 1):
        hang = [i] + [0] * m
        tren = bang[-1]
        for j in range(1, m + 1):
            khac = chuan[i - 1] != may[j - 1]
            hang[j] = min(tren[j - 1] + khac, tren[j] + 1, hang[j - 1] + 1)
        bang.append(hang)
    ra, i, j = [], n, m
    while i or j:
        khac = i and j and chuan[i - 1] != may[j - 1]
        if i and j and bang[i][j] == bang[i - 1][j - 1] + khac:
            ra.append(("S" if khac else "=", i - 1, j - 1))
            i, j = i - 1, j - 1
        elif i and bang[i][j] == bang[i - 1][j] + 1:
            ra.append(("D", i - 1, j))
            i -= 1
        else:
            ra.append(("I", i, j - 1))
            j -= 1
    return ra[::-1]


def cum_dung(thao_tac, dau, cuoi, may=None):
    """Cụm đúng khi mọi từ khớp và không có từ lạ chen vào giữa.

    Truyền may cho cụm số: từ chỉ số dính vào sát mép (thêm hay thay) cũng là sai,
    vì nó đổi giá trị của số.
    """
    trong = [
        t
        for t, i, _ in thao_tac
        if (t == "I" and dau < i < cuoi) or (t != "I" and dau <= i < cuoi)
    ]
    if not all(t == "=" for t in trong):
        return False
    khop = [j for t, i, j in thao_tac if t == "=" and dau <= i < cuoi]
    if may is None or not khop:
        return True
    mep = may[max(khop[0] - 1, 0) : khop[0]] + may[khop[-1] + 1 : khop[-1] + 2]
    return not TU_SO.intersection(mep)


def cham(dong, ten):
    """Chấm một câu."""
    chuan, cum_so = tach(dong["chuan"])
    may, _ = tach(dong["may"])
    buoc = can_hang(chuan, may)
    cum_ten = []
    for t in ten:
        tu_ten = tach(t)[0]
        for i in range(len(chuan) - len(tu_ten) + 1 if tu_ten else 0):
            if chuan[i : i + len(tu_ten)] == tu_ten:
                cum_ten.append((i, i + len(tu_ten)))
    dem = {k: sum(b[0] == k for b in buoc) for k in "SDI"}
    so_sai = [c for c in cum_so if not cum_dung(buoc, *c, may)]
    ten_sai = [c for c in cum_ten if not cum_dung(buoc, *c)]
    sai = [" ".join(chuan[a:b]) for a, b in so_sai + ten_sai]
    return {
        "id": dong.get("id") or "?",
        "nhom": (dong.get("nhom") or "").strip() or "(không chia)",
        "tu": len(chuan),
        "loi": sum(dem.values()),
        **dem,
        "so": len(cum_so),
        "so_dung": len(cum_so) - len(so_sai),
        "ten": len(cum_ten),
        "ten_dung": len(cum_ten) - len(ten_sai),
        "sai": sai,
        "bia": len(may) if not chuan else 0,
    }


def phan_tram(tu, mau):
    """Tỷ lệ phần trăm; mẫu rỗng thì trả gạch ngang, không trả 0 hay 100."""
    return f"{100 * tu / mau:.1f}%" if mau else "-"


def bao_cao(kq, nguong, nghiem):
    """In bảng và trả mã thoát."""
    nhom = {}
    for k in kq:
        nhom.setdefault(k["nhom"], []).append(k)
    hong = False
    print(
        "nhóm | câu | từ | lỗi từ | thay/mất/thừa | cụm số đúng | tên đúng | từ bịa lúc im lặng"
    )
    for ten_nhom, ds in sorted(nhom.items()) + (
        [("TẤT CẢ", kq)] if len(nhom) > 1 else []
    ):
        tong = {
            k: sum(d[k] for d in ds)
            for k in ("tu", "S", "D", "I", "so", "so_dung", "ten", "ten_dung", "bia")
        }
        loi = tong["S"] + tong["D"] + tong["I"] - tong["bia"]
        print(
            f"{ten_nhom} | {len(ds)} | {tong['tu']} | {phan_tram(loi, tong['tu'])} | "
            f"{tong['S']}/{tong['D']}/{tong['I'] - tong['bia']} | "
            f"{phan_tram(tong['so_dung'], tong['so'])} của {tong['so']} | "
            f"{phan_tram(tong['ten_dung'], tong['ten'])} của {tong['ten']} | {tong['bia']}"
        )
        if nguong is not None and tong["tu"] and 100 * loi / tong["tu"] > nguong:
            hong = True
        if nghiem and (
            tong["so_dung"] < tong["so"]
            or tong["ten_dung"] < tong["ten"]
            or tong["bia"]
        ):
            hong = True
    te = sorted((k for k in kq if k["loi"]), key=lambda k: -k["loi"] / max(k["tu"], 1))[
        :10
    ]
    for k in te:
        them = f"; sai: {', '.join(k['sai'])}" if k["sai"] else ""
        them += "; đoạn im lặng mà máy ra chữ" if k["bia"] else ""
        print(f"  câu {k['id']}: {k['loi']} lỗi trên {k['tu']} từ{them}")
    if not any(k["tu"] for k in kq):
        print("Chú ý: không có câu nào có chữ đúng để so.")
        if nguong is not None:
            return 2  # không đo được lỗi từ thì không được coi là đạt ngưỡng
    return 1 if hong else 0


def doc_csv(duong_dan):
    """Đọc CSV, đòi cột chuan và may."""
    with open(duong_dan, encoding="utf-8-sig", newline="") as f:
        doc = csv.DictReader(f)
        thieu = {"chuan", "may"} - set(doc.fieldnames or [])
        if thieu:
            raise ValueError(f"thiếu cột {', '.join(sorted(thieu))}")
        return list(doc)


def tu_kiem():
    """Các ca dễ sai."""
    doc = lambda s: " ".join(tach(s)[0])
    assert doc("1.500.000đ") == "một triệu năm trăm nghìn đồng"
    assert (
        doc("2.005.021")
        == "hai triệu không trăm linh năm nghìn không trăm hai mươi mốt"
    )
    assert doc("115") == "một trăm mười lăm" and doc("0") == "không"
    assert (
        doc("0912") == "không chín một hai" and doc("3,5%") == "ba phẩy năm phần trăm"
    )
    assert (
        doc("hoà thuỷ khoẻ") == doc("hòa thủy khỏe") and doc("quý toàn") == "quý toàn"
    )
    assert doc(unicodedata.normalize("NFD", "Đường Huế.")) == "đường huế"
    kq = cham(
        {
            "chuan": "chuyển 1.500.000đ cho Nguyễn Hoà",
            "may": "chuyển một triệu năm trăm ngàn đồng cho nguyễn hòa",
        },
        ["Nguyễn Hòa"],
    )
    assert (kq["loi"], kq["so"], kq["so_dung"], kq["ten"], kq["ten_dung"]) == (
        0,
        1,
        1,
        1,
        1,
    )
    kq = cham({"chuan": "giá 15 nghìn", "may": "giá năm mươi nghìn"}, [])
    assert kq["so"] == 1 and kq["so_dung"] == 0
    for c, m in (
        ("giá 15 nghìn", "giá 115 nghìn"),
        ("giảm 500", "giảm 500 nghìn"),
        ("giảm 500", "giảm 500k"),
        ("giảm 500 đồng", "giảm 500 nghìn"),
        ("trả 200.000đ", "trả 1.200.000đ"),
    ):
        assert cham({"chuan": c, "may": m}, [])["so_dung"] == 0, (c, m)
    for c, m in (
        ("phòng 5 có 3 người", "phòng năm có ba người"),
        ("giảm 50% cho 2 khách", "giảm năm mươi phần trăm cho hai khách"),
        ("giá 500k", "giá năm trăm ngàn"),
        ("giá 1tr5", "giá một triệu năm"),
    ):
        kq = cham({"chuan": c, "may": m}, [])
        assert kq["loi"] == 0 and kq["so_dung"] == kq["so"] > 0, (c, m)
    goi = "không chín một hai ba bốn năm sáu bảy tám"
    for s in ("0912 345 678", "0912.345.678", "0912-34-56-78", "0912345678"):
        assert doc(s) == goi, s
    assert doc("0912 345 678 50 cái") == goi + " năm mươi cái"
    assert doc("05-10-2026 14 giờ").startswith("không năm mười hai nghìn")
    assert doc("1,500,000 đồng") == doc("1.500.000đ")
    kq = cham({"chuan": "", "may": "cảm ơn các bạn đã theo dõi"}, [])
    assert kq["bia"] == 7 and kq["tu"] == 0
    kq = cham({"chuan": "Trần An Bình", "may": "trần thị an bình"}, ["Trần An Bình"])
    assert kq["ten_dung"] == 0 and kq["loi"] == 1
    assert cham({"chuan": "một hai", "may": ""}, [])["D"] == 2
    assert phan_tram(0, 0) == "-"
    trong = [cham({"chuan": "", "may": ""}, [])]
    with contextlib.redirect_stdout(io.StringIO()):
        assert bao_cao(trong, 5, False) == 2 and bao_cao(trong, None, True) == 0
    print("tự kiểm: đạt")


def main():
    p = argparse.ArgumentParser(
        description="Đối chiếu chữ máy nghe được với chữ đúng, tiếng Việt."
    )
    p.add_argument("csv", nargs="?", help="CSV có cột chuan, may, tùy chọn id, nhom")
    p.add_argument("--ten", help="tệp chữ, mỗi dòng một tên riêng cần đúng")
    p.add_argument("--nguong", type=float, help="phần trăm lỗi từ tối đa cho từng nhóm")
    p.add_argument(
        "--nghiem",
        action="store_true",
        help="báo hỏng khi sai bất kỳ cụm số, tên, hoặc có chữ bịa",
    )
    p.add_argument("--tu-kiem", action="store_true", help="chạy các ca kiểm có sẵn")
    a = p.parse_args()
    if a.tu_kiem:
        tu_kiem()
        return 0
    if not a.csv:
        p.error("cần tệp CSV hoặc --tu-kiem")
    try:
        dong = doc_csv(a.csv)
        ten = []
        if a.ten:
            with open(a.ten, encoding="utf-8-sig") as f:
                ten = [d.strip() for d in f if d.strip()]
        if not dong:
            raise ValueError("tệp không có dòng nào")
        kq = [cham(d, ten) for d in dong]
    except (OSError, UnicodeError, csv.Error, ValueError) as loi:
        print(f"Không đọc được: {loi}", file=sys.stderr)
        return 2
    return bao_cao(kq, a.nguong, a.nghiem)


if __name__ == "__main__":
    sys.exit(main())
