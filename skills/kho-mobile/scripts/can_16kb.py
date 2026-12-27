#!/usr/bin/env python3
"""Kiểm thư viện native 64-bit có chạy được với trang 16 KB không:
can_16kb.py app.apk|app.apks|app.xapk|app.aab|libx.so

Ba điều kiện độc lập: đoạn LOAD trong ELF căn từ 16384; cuối GNU_RELRO chia hết 16384
khi ngay sau nó còn dữ liệu ghi được; trong APK thì .so không nén phải nằm ở vị trí chia
hết 16384. Mã thoát: 0 đạt, 1 có thư viện lệch, 2 không kiểm được hết.
"""

from __future__ import annotations

import io
import struct
import sys
import zipfile
import zlib

TRANG = 16384
ABI = ("arm64-v8a", "x86_64")
LOAD, RELRO = 1, 0x6474E552
LOI_DOC = (
    OSError,
    EOFError,
    RuntimeError,
    zipfile.BadZipFile,
    struct.error,
    zlib.error,
)


def doc_elf(b: bytes) -> list[tuple[int, ...]] | None:
    """Bảng program header; None nếu không phải ELF 64-bit đọc được."""
    if len(b) < 64 or b[:4] != b"\x7fELF" or b[4] != 2 or b[5] != 1:
        return None
    (phoff,) = struct.unpack_from("<Q", b, 32)
    kich, so = struct.unpack_from("<HH", b, 54)
    if kich < 56 or phoff + so * kich > len(b):
        return None
    # Mỗi mục: type, flags, offset, vaddr, paddr, filesz, memsz, align
    ph = [struct.unpack_from("<IIQQQQQQ", b, phoff + i * kich) for i in range(so)]
    return ph if any(p[0] == LOAD for p in ph) else None


def relro_lech(ph: list[tuple[int, ...]]) -> bool:
    """Cuối GNU_RELRO lệch 16 KB mà cùng đoạn LOAD còn dữ liệu phía sau: ghi vào đó là sập."""
    return any(
        r[0] == RELRO
        and (r[3] + r[6]) % TRANG
        and t[0] == LOAD
        and t[3] <= r[3] < t[3] + t[6]
        and t[3] + t[6] > r[3] + r[6]
        for r in ph
        for t in ph
    )


def loi_elf(ph: list[tuple[int, ...]]) -> list[str]:
    """Các lỗi nằm trong chính tệp .so; đóng gói lại không chữa được."""
    can, loi = min(p[7] for p in ph if p[0] == LOAD), []
    if can < TRANG:
        loi.append(f"đoạn LOAD căn {can}, phải dựng lại thư viện")
    if relro_lech(ph):
        loi.append(
            "cuối GNU_RELRO lệch, dựng lại bằng NDK r28 trở lên hoặc thêm cờ"
            " -Wl,-z,max-page-size=16384 -Wl,-z,common-page-size=16384"
        )
    return loi


def vi_tri(tho: bytes, z: zipfile.ZipInfo) -> int:
    """Vị trí dữ liệu thật: đọc đầu mục cục bộ vì phần đệm có thể khác thư mục trung tâm."""
    ten, them = struct.unpack_from("<HH", tho, z.header_offset + 26)
    return z.header_offset + 30 + ten + them


def gop(cac_ma: list[int]) -> int:
    """Đã thấy lệch thì là 1, dù còn tệp không đọc được."""
    return 1 if 1 in cac_ma else max(cac_ma, default=0)


def kiem(ten: str, tho: bytes) -> tuple[int, list[str]]:
    """Trả về mã thoát và các dòng báo cáo."""
    duoi = ten.lower().rpartition(".")[2]
    if duoi == "so":
        ph = doc_elf(tho)
        if ph is None:
            return 2, [f"KHÔNG ĐỌC ĐƯỢC  {ten}: không phải ELF 64-bit"]
        loi = loi_elf(ph)
        return int(bool(loi)), [
            f"{'LỆCH' if loi else 'ĐẠT'}  {ten}: {'; '.join(loi) or 'ELF căn 16 KB'}"
        ]
    if not zipfile.is_zipfile(io.BytesIO(tho)):
        return 2, [f"KHÔNG ĐỌC ĐƯỢC  {ten}: không phải APK, AAB hay .so"]
    ma, dong = [], []
    with zipfile.ZipFile(io.BytesIO(tho)) as goi:
        # .apks của bundletool, .xapk: gói chứa nhiều APK, phải kiểm từng APK bên trong
        con = [z for z in goi.infolist() if z.filename.lower().endswith(".apk")]
        if con and duoi not in ("apk", "aab"):
            for z in con:
                try:
                    m, ds = kiem(z.filename, goi.read(z))
                except LOI_DOC as x:
                    m, ds = 2, [f"KHÔNG ĐỌC ĐƯỢC  {z.filename}: {x}"]
                ma.append(m)
                dong += [f"{z.filename} | {d}" for d in ds]
            return gop(ma), dong
        cac = [
            z
            for z in goi.infolist()
            if z.filename.lower().endswith(".so")
            and set(ABI) & set(z.filename.split("/"))
        ]
        for z in cac:
            try:
                ph = doc_elf(goi.read(z))
                lech = z.compress_type == zipfile.ZIP_STORED and vi_tri(tho, z) % TRANG
            except LOI_DOC:
                ph = None
            if ph is None:
                ma.append(2)
                dong.append(f"KHÔNG ĐỌC ĐƯỢC  {z.filename}")
                continue
            loi = loi_elf(ph)
            if duoi == "apk" and lech:
                loi.append("vị trí trong APK lệch, đóng gói lại bằng AGP 8.5.1 trở lên")
            ma.append(int(bool(loi)))
            dong.append(
                f"{'LỆCH' if loi else 'ĐẠT'}  {z.filename}: {'; '.join(loi) or 'ELF căn 16 KB'}"
            )
    if not cac:
        dong.append("Không có .so 64-bit: không có gì phải căn.")
    elif duoi != "apk":
        dong.append(
            "AAB: mới kiểm ELF. Vị trí trong gói phải kiểm trên APK do bundletool sinh ra."
        )
    return gop(ma), dong


def _elf(muc: int, *them: tuple[int, int, int]) -> bytes:
    """ELF tối thiểu; `them` là các mục (type, vaddr, memsz)."""
    ph = [(LOAD, 0, 0, 0, 0, 0, 0, muc)]
    ph += [(loai, 6, 0, vaddr, 0, 0, memsz, muc) for loai, vaddr, memsz in them]
    dau = bytearray(64)
    dau[:6] = b"\x7fELF\x02\x01"
    struct.pack_into("<Q", dau, 32, 64)
    struct.pack_into("<HH", dau, 54, 56, len(ph))
    return bytes(dau) + b"".join(struct.pack("<IIQQQQQQ", *p) for p in ph)


def _zip(ten: str, noi: bytes, dem: int = 0, nen: int = zipfile.ZIP_STORED) -> bytes:
    f = io.BytesIO()
    with zipfile.ZipFile(f, "w") as goi:
        z = zipfile.ZipInfo(ten)
        z.compress_type = nen
        z.extra = b"\0" * dem
        goi.writestr(z, noi)
    return f.getvalue()


def tu_kiem() -> None:
    """Ca biên: 4 KB, 16 KB, RELRO, 32-bit, nén, AAB, gói nhiều APK, tệp hỏng."""
    so = "lib/arm64-v8a/liba.so"
    dem = TRANG - 30 - len(so)
    assert loi_elf(doc_elf(_elf(4096)) or []) and not loi_elf(
        doc_elf(_elf(TRANG)) or []
    )
    assert doc_elf(b"\x7fELF\x01\x01" + b"\0" * 80) is None
    assert doc_elf(_elf(TRANG)[:-1]) is None, "bảng program header bị cụt"
    # Ví dụ 1 và 2 trong tài liệu trang nhớ 16 KB của Android, rồi ca RELRO chiếm hết đoạn.
    xau = _elf(TRANG, (LOAD, 0xDFAF0, 0x4510), (RELRO, 0xDFAF0, 0x1510))
    tot = _elf(TRANG, (LOAD, 0xDFAF0, 0x3510), (RELRO, 0xDFAF0, 0x510))
    het = _elf(TRANG, (LOAD, 0xDFAF0, 0x1510), (RELRO, 0xDFAF0, 0x1510))
    assert [kiem("a.so", x)[0] for x in (xau, tot, het)] == [1, 0, 0]
    assert kiem("a.apk", _zip(so, xau, dem))[0] == 1, "RELRO trong gói"
    assert kiem("a.apk", _zip(so, _elf(TRANG), dem))[0] == 0
    assert kiem("a.apk", _zip(so, _elf(TRANG)))[0] == 1, "vị trí lệch"
    assert kiem("a.apk", _zip(so, _elf(4096), dem))[0] == 1, "ELF lệch"
    assert kiem("a.apk", _zip(so, _elf(65536), 0, zipfile.ZIP_DEFLATED))[0] == 0
    assert kiem("a.aab", _zip("base/" + so, _elf(TRANG)))[0] == 0
    assert kiem("a.apk", _zip("lib/armeabi-v7a/liba.so", b"x"))[0] == 0
    assert kiem("a.apk", _zip(so, b"x"))[0] == 2
    assert kiem("a.apk", b"hong")[0] == 2
    assert kiem("liba.so", _elf(4096))[0] == 1
    assert kiem("A.APK", _zip(so, _elf(TRANG)))[0] == 1, "đuôi viết hoa vẫn là APK"
    for ten in ("a.apks", "a.xapk"):
        assert kiem(ten, _zip("splits/b.apk", _zip(so, _elf(4096), dem)))[0] == 1
        assert kiem(ten, _zip("splits/b.apk", _zip(so, _elf(TRANG), dem)))[0] == 0
        assert kiem(ten, _zip("splits/b.apk", b"hong"))[0] == 2
    kep = io.BytesIO(_zip("base/" + so, _elf(4096)))
    with zipfile.ZipFile(kep, "a") as goi:
        goi.writestr("base/assets/b.apk", b"x")
    assert kiem("a.aab", kep.getvalue())[0] == 1, "APK nằm trong assets của AAB"
    assert gop([1, 2]) == 1 and gop([0, 2]) == 2 and gop([]) == 0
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
    except LOI_DOC as x:
        ma_thoat, bao = 2, [f"KHÔNG ĐỌC ĐƯỢC  {x}"]
    print("\n".join(bao))
    sys.exit(ma_thoat)
