#!/usr/bin/env python3
"""Kiểm thư viện native 64-bit có căn trang 16 KB không: can_16kb.py app.apk|app.aab|libx.so

Hai điều kiện độc lập: đoạn LOAD trong ELF căn từ 16384, và trong APK thì .so
không nén phải nằm ở vị trí chia hết 16384. Mã thoát: 0 đạt, 1 lệch, 2 không kiểm được.
"""

from __future__ import annotations

import io
import struct
import sys
import zipfile

TRANG = 16384
ABI = ("arm64-v8a", "x86_64")


def can_elf(b: bytes) -> int | None:
    """Mức căn nhỏ nhất của các đoạn LOAD; None nếu không phải ELF 64-bit đọc được."""
    if len(b) < 64 or b[:4] != b"\x7fELF" or b[4] != 2 or b[5] != 1:
        return None
    (phoff,) = struct.unpack_from("<Q", b, 32)
    kich, so = struct.unpack_from("<HH", b, 54)
    muc = []
    for i in range(so):
        o = phoff + i * kich
        if kich < 56 or o + 56 > len(b):
            return None
        if struct.unpack_from("<I", b, o)[0] == 1:
            muc.append(struct.unpack_from("<Q", b, o + 48)[0])
    return min(muc) if muc else None


def vi_tri(tho: bytes, z: zipfile.ZipInfo) -> int:
    """Vị trí dữ liệu thật: đọc đầu mục cục bộ vì phần đệm có thể khác thư mục trung tâm."""
    ten, them = struct.unpack_from("<HH", tho, z.header_offset + 26)
    return z.header_offset + 30 + ten + them


def kiem(ten: str, tho: bytes) -> tuple[int, list[str]]:
    """Trả về mã thoát và các dòng báo cáo."""
    if ten.endswith(".so"):
        a = can_elf(tho)
        if a is None:
            return 2, [f"KHÔNG ĐỌC ĐƯỢC  {ten}: không phải ELF 64-bit"]
        return int(a < TRANG), [f"{'LỆCH' if a < TRANG else 'ĐẠT'}  {ten}: ELF {a}"]
    if not zipfile.is_zipfile(io.BytesIO(tho)):
        return 2, [f"KHÔNG ĐỌC ĐƯỢC  {ten}: không phải APK, AAB hay .so"]
    la_apk, dong, ma = ten.endswith(".apk"), [], 0
    with zipfile.ZipFile(io.BytesIO(tho)) as goi:
        cac = [
            z
            for z in goi.infolist()
            if z.filename.endswith(".so") and set(ABI) & set(z.filename.split("/"))
        ]
        for z in cac:
            a, loi = can_elf(goi.read(z)), []
            if a is None:
                ma = max(ma, 2)
                dong.append(f"KHÔNG ĐỌC ĐƯỢC  {z.filename}")
                continue
            if a < TRANG:
                loi.append(f"ELF {a}, phải dựng lại thư viện")
            if (
                la_apk
                and z.compress_type == zipfile.ZIP_STORED
                and vi_tri(tho, z) % TRANG
            ):
                loi.append("vị trí trong APK lệch, phải đóng gói lại")
            ma = max(ma, int(bool(loi)))
            dong.append(
                f"{'LỆCH' if loi else 'ĐẠT'}  {z.filename}: {'; '.join(loi) or f'ELF {a}'}"
            )
    if not cac:
        dong.append("Không có .so 64-bit: không có gì phải căn.")
    elif not la_apk:
        dong.append(
            "AAB: mới kiểm ELF. Vị trí trong gói phải kiểm trên APK do bundletool sinh ra."
        )
    return ma, dong


def _elf(muc: int) -> bytes:
    dau = bytearray(64)
    dau[:6] = b"\x7fELF\x02\x01"
    struct.pack_into("<Q", dau, 32, 64)
    struct.pack_into("<HH", dau, 54, 56, 1)
    ph = bytearray(56)
    struct.pack_into("<I", ph, 0, 1)
    struct.pack_into("<Q", ph, 48, muc)
    return bytes(dau + ph)


def _zip(ten: str, noi: bytes, dem: int = 0, nen: int = zipfile.ZIP_STORED) -> bytes:
    f = io.BytesIO()
    with zipfile.ZipFile(f, "w") as goi:
        z = zipfile.ZipInfo(ten)
        z.compress_type = nen
        z.extra = b"\0" * dem
        goi.writestr(z, noi)
    return f.getvalue()


def tu_kiem() -> None:
    """Ca biên: 4 KB, 16 KB, 32-bit, nén, AAB, tệp hỏng."""
    so = "lib/arm64-v8a/liba.so"
    dem = TRANG - 30 - len(so)
    assert can_elf(_elf(4096)) == 4096
    assert can_elf(b"\x7fELF\x01\x01" + b"\0" * 80) is None
    assert kiem("a.apk", _zip(so, _elf(TRANG), dem))[0] == 0
    assert kiem("a.apk", _zip(so, _elf(TRANG)))[0] == 1, "vị trí lệch"
    assert kiem("a.apk", _zip(so, _elf(4096), dem))[0] == 1, "ELF lệch"
    assert kiem("a.apk", _zip(so, _elf(65536), 0, zipfile.ZIP_DEFLATED))[0] == 0
    assert kiem("a.aab", _zip("base/" + so, _elf(TRANG)))[0] == 0
    assert kiem("a.apk", _zip("lib/armeabi-v7a/liba.so", b"x"))[0] == 0
    assert kiem("a.apk", _zip(so, b"x"))[0] == 2
    assert kiem("a.apk", b"hong")[0] == 2
    assert kiem("liba.so", _elf(4096))[0] == 1
    print("tự kiểm: đạt")


if __name__ == "__main__":
    if sys.argv[1:] == ["--tu-kiem"]:
        tu_kiem()
        sys.exit(0)
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        print(__doc__)
        sys.exit(2)
    try:
        with open(sys.argv[1], "rb") as tep:
            du_lieu = tep.read()
        ma_thoat, bao = kiem(sys.argv[1], du_lieu)
    except (OSError, zipfile.BadZipFile, RuntimeError, struct.error) as x:
        ma_thoat, bao = 2, [f"KHÔNG ĐỌC ĐƯỢC  {x}"]
    print("\n".join(bao))
    sys.exit(ma_thoat)
