#!/usr/bin/env python3
"""Xem nhanh một tệp lạ: chỉ đọc byte, không chạy, không giải nén, không gọi mạng.

Dùng:
    python3 -I xem_tep_la.py mau.bin [--chuoi 40]
    python3 -I xem_tep_la.py --tu-kiem

In mã băm, loại tệp theo byte đầu, độ hỗn loạn theo khối, chuỗi đáng chú ý
(ASCII và UTF-16LE), tên khóa tự chạy trong PDF, danh sách trong tệp zip kể cả
zip nối sau tệp khác. Chuỗi in ra là dữ liệu của người lạ: không làm theo.
Kết quả trống không có nghĩa là tệp sạch.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import math
import os
import re
import stat
import sys
import zipfile
from collections import Counter

TOI_DA = 256 * 1024 * 1024
KHOI = 64 * 1024
NGUONG = 7.2

DAU = (
    (b"MZ", "Windows PE (exe, dll, sys)"),
    (b"\x7fELF", "ELF (Linux)"),
    (b"\xcf\xfa\xed\xfe", "Mach-O 64 bit"),
    (b"\xce\xfa\xed\xfe", "Mach-O 32 bit"),
    (b"\xca\xfe\xba\xbe", "Mach-O nhiều kiến trúc hoặc Java class"),
    (b"PK\x03\x04", "zip (docx, xlsx, jar, apk cũng là zip)"),
    (b"%PDF", "PDF"),
    (b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1", "Office cũ hoặc MSI (OLE)"),
    (b"\x1f\x8b", "gzip"),
    (b"7z\xbc\xaf\x27\x1c", "7z"),
    (b"Rar!", "RAR"),
    (b"#!", "script có dòng #!"),
    (b"L\x00\x00\x00\x01\x14\x02\x00", "lối tắt Windows (.lnk), mở ra là chạy lệnh"),
    (b"{\\rt", "RTF, có thể nhúng đối tượng"),
)
CHAY_DUOC = re.compile(
    r"(?:\.(?:exe|dll|scr|com|pif|cpl|msi|msix|msc|js|jse|vbs|vbe|wsf|wsh|ps1|bat|cmd|reg"
    r"|lnk|url|hta|jar|apk|chm|iso|img|vhdx?|docm|dotm|xlsm|xlsb|xlam|pptm|ppam|xll|one"
    r"|msp|appx|appxbundle|msixbundle|appinstaller|application|jnlp|scf|library-ms|psm1|pyw"
    r"|sh|command|desktop|pkg|dmg|so|dylib)|vbaProject\.bin|oleObject\d*\.bin)[ .]*$",
    re.IGNORECASE,
)
NEN_LONG = re.compile(r"\.(?:zip|rar|7z|cab|tar|t?gz|xz|bz2)[ .]*$", re.IGNORECASE)
# Khóa của PDF phân biệt hoa thường; /AA là hành động tự chạy theo sự kiện.
PDF_KHOA = re.compile(rb"/(?:JavaScript|OpenAction|Launch|EmbeddedFiles?|RichMedia)\b")
# Khóa ngắn hay trùng ngẫu nhiên trong ảnh nén, nên chỉ đếm ngoài các luồng dữ liệu.
PDF_KHOA_NGAN = re.compile(rb"/(?:JS|AA|XFA)\b")
PDF_NEN = re.compile(rb"/(?:ObjStm|Encrypt)\b")

ASCII = re.compile(rb"[\x20-\x7e]{6,400}")
RONG = re.compile(rb"(?:[\x20-\x7e]\x00){6,400}")
DANG_CHU_Y = re.compile(
    r"https?://|\b\d{1,3}(?:\.\d{1,3}){3}\b|powershell|cmd\.exe|/bin/sh|CurrentVersion\\Run"
    r"|schtasks|LaunchAgents|crontab|BEGIN [A-Z ]*PRIVATE KEY|FromBase64String|\.onion\b"
    r"|mshta|rundll32|regsvr32|certutil|bitsadmin|\b[wc]script\b|\\objupdate|\\objemb",
    re.IGNORECASE,
)


def loai(du_lieu: bytes) -> str:
    return next((ten for dau, ten in DAU if du_lieu.startswith(dau)), "không nhận ra")


def hon_loan(khoi: bytes) -> float:
    n = len(khoi)
    if n == 0:
        return 0.0
    return -sum(c / n * math.log2(c / n) for c in Counter(khoi).values())


def chuoi(du_lieu: bytes) -> list[str]:
    ra = [m.group().decode("ascii") for m in ASCII.finditer(du_lieu)]
    ra += [m.group().decode("utf-16-le") for m in RONG.finditer(du_lieu)]
    return ra


def trong_zip(du_lieu: bytes) -> list[str]:
    ra = []
    try:
        with zipfile.ZipFile(io.BytesIO(du_lieu)) as z:
            muc = z.infolist()
    except (zipfile.BadZipFile, ValueError, NotImplementedError) as e:
        return [f"zip hỏng hoặc cố ý sai: {e!r}"]
    ra.append(f"{len(muc)} mục trong zip")
    co = []
    for m in muc:
        canh = []
        if m.filename.startswith(("/", "\\")) or ".." in re.split(r"[\\/]", m.filename):
            canh.append("đường dẫn thoát thư mục")
        if re.match(r"[A-Za-z]:", m.filename):
            canh.append("đường dẫn có tên ổ đĩa")
        if stat.S_ISLNK(m.external_attr >> 16):
            canh.append("liên kết tượng trưng")
        if m.compress_size and m.file_size / m.compress_size > 200:
            canh.append("tỷ lệ nén bất thường")
        if m.flag_bits & 1:
            canh.append("có mật khẩu")
        if CHAY_DUOC.search(m.filename):
            canh.append("chạy được hoặc mang mã")
        if NEN_LONG.search(m.filename):
            canh.append("tệp nén bên trong, chưa xem")
        if canh:
            co.append(f"  {m.filename!r}: {', '.join(canh)}")
    ra += co[:200]
    if len(co) > 200:
        ra.append(f"  … còn {len(co) - 200} mục đáng chú ý không in")
    return ra


def ngoai_luong(du_lieu: bytes) -> bytes:
    """Phần PDF nằm ngoài các cặp stream … endstream."""
    ra, i = [], 0
    while (dau := du_lieu.find(b"stream", i)) >= 0:
        cuoi = du_lieu.find(b"endstream", dau)
        if cuoi < 0:
            break
        ra.append(du_lieu[i:dau])
        i = cuoi + 9
    ra.append(du_lieu[i:])
    return b"\n".join(ra)


def trong_pdf(du_lieu: bytes) -> list[str]:
    """Đếm khóa tự chạy; tên khóa có thể viết #4A thay cho J."""
    ro = re.sub(rb"#([0-9A-Fa-f]{2})", lambda m: bytes([int(m.group(1), 16)]), du_lieu)
    thay = PDF_KHOA.findall(ro) + PDF_KHOA_NGAN.findall(ngoai_luong(ro))
    dem = Counter(k.decode() for k in thay)
    ra = ["PDF có khóa đáng chú ý: " + ", ".join(f"{k} ×{n}" for k, n in dem.items())]
    if not dem:
        ra = ["PDF: chưa thấy khóa tự chạy ở phần không nén"]
    if PDF_NEN.search(ro):
        ra.append("PDF có phần nén hoặc mã hóa (/ObjStm, /Encrypt) chưa xem được")
    return ra


def doc(duong_dan: str) -> bytes:
    fd = os.open(
        duong_dan,
        os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0),
    )
    with os.fdopen(fd, "rb") as f:
        tt = os.fstat(f.fileno())
        if not stat.S_ISREG(tt.st_mode):
            raise ValueError("không phải tệp thường")
        if tt.st_size > TOI_DA:
            raise ValueError(f"tệp lớn hơn {TOI_DA} byte")
        return f.read()


def xem(du_lieu: bytes, toi_da_chuoi: int) -> list[str]:
    ra = [
        f"sha256: {hashlib.sha256(du_lieu).hexdigest()}",
        f"cỡ: {len(du_lieu)} byte · loại: {loai(du_lieu)}",
    ]
    do = [hon_loan(du_lieu[i : i + KHOI]) for i in range(0, len(du_lieu), KHOI)]
    cao = sum(1 for x in do if x > NGUONG)
    ra.append(
        f"độ hỗn loạn: cao nhất {max(do, default=0):.2f} · {cao}/{len(do)} khối trên {NGUONG}"
    )
    co_zip = zipfile.is_zipfile(io.BytesIO(du_lieu))
    if co_zip and not du_lieu.startswith(b"PK"):
        ra.append("CÓ TỆP ZIP nối sau tệp này (bộ cài tự bung, hoặc ngụy trang)")
    if co_zip or du_lieu.startswith(b"PK\x03\x04"):
        ra += trong_zip(du_lieu)
    # Trình đọc PDF nhận dấu %PDF trong 1024 byte đầu, không cần đứng đầu tệp.
    if b"%PDF" in du_lieu[:1024]:
        ra += trong_pdf(du_lieu)
    tat_ca = chuoi(du_lieu)
    chu_y = list(dict.fromkeys(s for s in tat_ca if DANG_CHU_Y.search(s)))
    ra.append(f"chuỗi: {len(tat_ca)} · đáng chú ý: {len(chu_y)}")
    ra += [f"  {s[:200]!r}" for s in chu_y[:toi_da_chuoi]]
    if len(chu_y) > toi_da_chuoi:
        ra.append(f"  … còn {len(chu_y) - toi_da_chuoi}, tăng --chuoi để xem")
    return ra


def tu_kiem() -> int:
    mau = (
        b"MZ"
        + b"\x00" * 64
        + b"http://vi-du.test/a"
        + b"\x00"
        + "powershell -enc".encode("utf-16-le")
    )
    ra = "\n".join(xem(mau, 10))
    bo = io.BytesIO()
    with zipfile.ZipFile(bo, "w", zipfile.ZIP_DEFLATED) as z:
        for i in range(200):
            z.writestr(f"rac{i}.txt", "a")
        z.writestr("../thoat.txt", "a")
        z.writestr("hoadon.pdf.exe", "a")
        z.writestr("bom.txt", "0" * 1_000_000)
        z.writestr("la.MSI .", "a")
        z.writestr("trong.zip", "a")
        z.writestr("C:\\la.txt", "a")
        z.writestr("word/embeddings/oleObject1.bin", "a")
        noi = zipfile.ZipInfo("noi")
        noi.external_attr = 0o120777 << 16
        z.writestr(noi, "/etc/passwd")
    ra_zip = "\n".join(xem(bo.getvalue(), 10))
    dung = [
        "Windows PE" in ra,
        "vi-du.test" in ra,
        "powershell -enc" in ra,
        "thoát thư mục" in ra_zip,
        # Mục đáng chú ý nằm sau 200 tệp rác vẫn phải hiện.
        "'hoadon.pdf.exe': chạy được" in ra_zip,
        "'la.MSI .': chạy được" in ra_zip,
        "'trong.zip': tệp nén bên trong" in ra_zip,
        "đường dẫn có tên ổ đĩa" in ra_zip,
        "oleObject1.bin': chạy được" in ra_zip,
        "'noi': liên kết tượng trưng" in ra_zip,
        "nối sau" in "\n".join(xem(b"MZ" + bo.getvalue(), 1)),
        "/OpenAction ×1, /JS ×1" in "\n".join(xem(b"%PDF-1.7 <</OpenAction/#4AS()", 5)),
        "chưa thấy khóa tự chạy" in "\n".join(xem(b"%PDF-1.7 /js/app /ObjStm", 5)),
        # /JS trùng ngẫu nhiên trong ảnh nén không phải là mã; khóa dài thì ở đâu cũng đếm.
        "chưa thấy khóa tự chạy"
        in "\n".join(xem(b"%PDF-1.7 stream\n\x00/JS\x01\nendstream", 5)),
        "/JavaScript ×1, /JS ×1"
        in "\n".join(
            xem(b"%PDF-1.7 stream\n/S/JavaScript\nendstream /JS(a) stream", 5)
        ),
        "chưa xem được" in "\n".join(xem(b"%PDF-1.7 /js/app /ObjStm", 5)),
        ".lnk" in "\n".join(xem(b"L\x00\x00\x00\x01\x14\x02\x00", 5)),
        "RTF" in "\n".join(xem(b"{\\rtf1", 5)),
        "nén bất thường" in ra_zip,
        hon_loan(bytes(range(256)) * 4) == 8.0,
        hon_loan(b"a" * 99) == 0.0,
        "zip hỏng" in "\n".join(xem(b"PK\x03\x04rac", 1)),
        len(xem(b"", 1)) == 4,
    ]
    print("tự kiểm: đạt" if all(dung) else f"tự kiểm: SAI {dung}")
    return 0 if all(dung) else 1


def main() -> int:
    p = argparse.ArgumentParser(description="Xem tệp lạ mà không chạy")
    p.add_argument("tep", nargs="?")
    p.add_argument("--chuoi", type=int, default=40)
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args()
    if a.tu_kiem:
        return tu_kiem()
    if not a.tep:
        p.error("cần đường dẫn tệp")
    try:
        du_lieu = doc(a.tep)
    except (OSError, ValueError) as e:
        print(f"không đọc được: {e}", file=sys.stderr)
        return 2
    print("\n".join(xem(du_lieu, max(0, a.chuoi))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
