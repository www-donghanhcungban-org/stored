"""Kiểm số học và trùng lặp của hóa đơn điện tử Việt Nam dạng XML trước khi tạo khoản phải trả.

Dùng: python3 soi_hoa_don.py [--mst-mua 0101234567] a.xml b.xml ...
      python3 soi_hoa_don.py --tu-kiem
Không kiểm chữ ký số, không tra trạng thái ở cơ quan thuế.
Mã thoát: 0 khớp hết, 1 có hóa đơn cần người xem, 2 không đọc được hoặc thiếu thẻ.
"""

import re
import sys
import xml.etree.ElementTree as ET
from decimal import Decimal, InvalidOperation

TRONG_SO = (31, 29, 23, 19, 17, 13, 7, 5, 3)


def mst_dung(ma):
    """Trả None nếu đúng, hoặc lời lỗi. 10 số có số kiểm; 13 số là chi nhánh; 12 số là định danh cá nhân."""
    gon = re.sub(r"[\s-]", "", ma or "")
    if not gon.isdigit() or len(gon) not in (10, 12, 13):
        return "mã số thuế phải có 10, 12 hoặc 13 chữ số"
    if len(gon) == 12:
        return None
    kiem = 10 - sum(int(a) * b for a, b in zip(gon, TRONG_SO, strict=False)) % 11
    return (
        None
        if kiem == int(gon[9])
        else "mã số thuế sai số kiểm tra (gõ nhầm hoặc đọc nhầm)"
    )


def so(chu):
    """Số trong XML dùng dấu chấm thập phân. Chuỗi kiểu 1.500.000 hoặc 1,5 là sai chuẩn: báo, không đoán."""
    if chu is None or not chu.strip():
        return None
    try:
        return Decimal(chu.strip())
    except InvalidOperation:
        raise ValueError(f"số không đúng chuẩn: {chu.strip()[:30]}") from None


def thue_suat(chu):
    """'10%', '10', '0.1' → 10. Không chịu thuế, không kê khai → None."""
    gon = (chu or "").strip()
    co_dau = gon.endswith("%")
    try:
        gia = Decimal(gon.rstrip("% "))
    except InvalidOperation:
        return None
    return gia * 100 if not co_dau and 0 < gia < 1 else gia


def bo_ten(cay):
    for nut in cay.iter():
        if isinstance(nut.tag, str):
            nut.tag = nut.tag.rsplit("}", 1)[-1]
    return cay


def soi(noi_dung, mst_mua=None):
    """Trả (khóa hóa đơn, danh sách điều cần xem). Ném ValueError khi không đọc được."""
    if b"<!DOCTYPE" in noi_dung or b"<!ENTITY" in noi_dung:
        raise ValueError("có DOCTYPE hoặc ENTITY: từ chối đọc")
    goc = bo_ten(ET.fromstring(noi_dung))
    chung, than = goc.find(".//TTChung"), goc.find(".//NDHDon")
    if chung is None or than is None:
        raise ValueError("không thấy TTChung hoặc NDHDon")
    lay = lambda nut, duong: (nut.findtext(duong) or "").strip()  # noqa: E731
    ban, mua = lay(than, "NBan/MST"), lay(than, "NMua/MST")
    khoa = (
        re.sub(r"\D", "", ban),
        lay(chung, "KHMSHDon"),
        lay(chung, "KHHDon"),
        lay(chung, "SHDon").lstrip("0"),
    )
    if not all(khoa):
        raise ValueError("thiếu mã số thuế bên bán, ký hiệu hoặc số hóa đơn")
    toan = than.find("TToan")
    tong = so(lay(toan, "TgTTTBSo")) if toan is not None else None
    if tong is None:
        raise ValueError("thiếu tổng tiền thanh toán TgTTTBSo")

    xem = []
    if loi := mst_dung(ban):
        xem.append(f"bên bán: {loi}")
    if mst_mua and re.sub(r"\D", "", mua) != re.sub(r"\D", "", mst_mua):
        xem.append("mã số thuế bên mua không phải của mình")
    if chung.find("TTHDLQuan") is not None:
        xem.append(
            "hóa đơn thay thế hoặc điều chỉnh: xử lý cùng hóa đơn gốc, đừng cộng thêm"
        )

    cong, so_dong = Decimal(0), 0
    for dong in than.iterfind("DSHHDVu/HHDVu"):
        tinh_chat, tien = lay(dong, "TChat"), so(lay(dong, "ThTien"))
        if tien is None or tinh_chat == "4":
            continue
        so_dong += 1
        cong += -abs(tien) if tinh_chat == "3" else tien
    if not so_dong:
        raise ValueError("không có dòng hàng nào đọc được")

    truoc, thue = so(lay(toan, "TgTCThue")), so(lay(toan, "TgTThue"))
    giam = so(lay(toan, "TTCKTMai")) or Decimal(0)
    phi = sum(
        (so(lay(p, "TPhi")) or Decimal(0) for p in toan.iterfind("DSLPhi/LPhi")),
        Decimal(0),
    )
    sai_so = max(1, so_dong)  # mỗi dòng được làm tròn một đơn vị tiền
    moc = truoc if truoc is not None else tong
    if min(abs(cong - moc), abs(cong - giam - moc)) > sai_so:
        xem.append(f"cộng các dòng {cong} khác tổng ghi {moc}")
    if truoc is not None:
        hop = truoc + (thue or 0) + phi
        if min(abs(hop - tong), abs(hop - giam - tong)) > sai_so:
            xem.append(f"trước thuế + thuế + phí {hop} khác tổng thanh toán {tong}")
    cong_thue = Decimal(0)
    for muc in toan.iterfind("THTTLTSuat/LTSuat"):
        ty_le, nen, ghi = (
            thue_suat(lay(muc, "TSuat")),
            so(lay(muc, "ThTien")),
            so(lay(muc, "TThue")),
        )
        cong_thue += ghi or 0
        if (
            ty_le is not None
            and nen is not None
            and ghi is not None
            and abs(nen * ty_le / 100 - ghi) > sai_so
        ):
            xem.append(
                f"thuế {ty_le}% của {nen} phải gần {nen * ty_le / 100}, tệp ghi {ghi}"
            )
    if (
        thue is not None
        and toan.find("THTTLTSuat/LTSuat") is not None
        and abs(cong_thue - thue) > sai_so
    ):
        xem.append(f"cộng thuế từng mức {cong_thue} khác tổng thuế {thue}")
    return khoa, xem


def mau(
    shd="00000012",
    dong="100000",
    truoc="100000",
    thue="8000",
    tong="108000",
    ban="0100109106",
    them="",
):
    return (
        f"<HDon><DLHDon xmlns='urn:x'><TTChung><KHMSHDon>1</KHMSHDon><KHHDon>C26TAA</KHHDon><SHDon>{shd}</SHDon>{them}"
        f"</TTChung><NDHDon><NBan><MST>{ban}</MST></NBan><NMua><MST>0101248141</MST></NMua><DSHHDVu>"
        f"<HHDVu><TChat>1</TChat><ThTien>{dong}</ThTien></HHDVu><HHDVu><TChat>4</TChat><ThTien>9</ThTien></HHDVu>"
        f"</DSHHDVu><TToan><THTTLTSuat><LTSuat><TSuat>8%</TSuat><ThTien>{truoc}</ThTien><TThue>{thue}</TThue></LTSuat>"
        f"</THTTLTSuat><TgTCThue>{truoc}</TgTCThue><TgTThue>{thue}</TgTThue><TgTTTBSo>{tong}</TgTTTBSo></TToan>"
        "</NDHDon></DLHDon></HDon>"
    ).encode()


def tu_kiem():
    assert mst_dung("0100109106") is None and mst_dung("0101248141") is None
    assert (
        mst_dung("0100109160")
        and mst_dung("010010910")
        and mst_dung("")
        and mst_dung("0100109106-001") is None
    )
    khoa, xem = soi(mau(), "0101248141")
    assert xem == [] and khoa == ("0100109106", "1", "C26TAA", "12"), xem
    assert soi(mau(shd="12"))[0] == khoa, "số có số 0 đầu là cùng một hóa đơn"
    assert "cộng các dòng" in soi(mau(dong="90000"))[1][0]
    assert any("phải gần" in x for x in soi(mau(thue="10000", tong="110000"))[1]), (
        "8% mà ghi như 10%"
    )
    assert any("tổng thanh toán" in x for x in soi(mau(tong="180000"))[1])
    assert any("không phải của mình" in x for x in soi(mau(), "0100109106")[1])
    assert any("thay thế" in x for x in soi(mau(them="<TTHDLQuan/>"))[1])
    assert thue_suat("0.08") == 8 and thue_suat("KCT") is None and thue_suat("0%") == 0
    for hong in (
        mau(tong=""),
        mau(tong="108.000.0"),
        mau(ban=""),
        b"<!DOCTYPE a><a/>",
        b"<a/>",
        b"khong phai xml",
    ):
        try:
            soi(hong)
        except (ValueError, ET.ParseError):
            continue
        raise AssertionError("phải báo không đọc được")
    print("Tự kiểm: đạt")


def main(doi):
    if doi == ["--tu-kiem"]:
        tu_kiem()
        return 0
    mst_mua = None
    if len(doi) > 1 and doi[0] == "--mst-mua":
        mst_mua, doi = doi[1], doi[2:]
    if not doi or doi[0].startswith("-"):
        print(__doc__)
        return 2
    ma, da_co = 0, {}
    for tep in doi:
        try:
            with open(tep, "rb") as f:
                khoa, xem = soi(f.read(), mst_mua)
        except (OSError, ValueError, ET.ParseError) as e:
            print(f"KHÔNG ĐỌC ĐƯỢC  {tep}: {e}")
            ma = 2
            continue
        if khoa in da_co:
            xem.append(f"trùng hóa đơn với {da_co[khoa]}")
        da_co.setdefault(khoa, tep)
        print(f"{'XEM' if xem else 'KHỚP'}  {tep}  {' · '.join(khoa)}")
        for dong in xem:
            print(f"  - {dong}")
        ma = max(ma, 1 if xem else 0)
    return ma


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
