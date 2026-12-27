"""Kiểm số học và trùng lặp của hóa đơn điện tử Việt Nam dạng XML trước khi tạo khoản phải trả.

Dùng: python3 soi_hoa_don.py [--mst-mua 0101234567] a.xml b.xml ...
      python3 soi_hoa_don.py --tu-kiem
Một tệp có thể chứa nhiều hóa đơn hoặc bọc trong thông điệp TDiep: mỗi hóa đơn một dòng kết quả.
Không kiểm chữ ký số, không tra trạng thái ở cơ quan thuế.
Mã thoát: 0 khớp hết, 1 có hóa đơn cần người xem, 2 không đọc được hoặc thiếu thẻ.
"""

import contextlib
import io
import re
import sys
import tempfile
import xml.etree.ElementTree as ET
from decimal import Decimal, InvalidOperation
from pathlib import Path

TRONG_SO = (31, 29, 23, 19, 17, 13, 7, 5, 3)
THE_TIEN = {"ThTien", "TThue", "TPhi", "TgTCThue", "TgTThue", "TTCKTMai", "TgTTTBSo"}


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


def nghi_ngan_nghin(chu):
    """'108.000' là số hợp lệ (108) nhưng gần như chắc là một trăm lẻ tám nghìn. '0.500' thì không phải."""
    return bool(re.fullmatch(r"[+-]?(?!0+\.)[0-9]{1,3}(\.[0-9]{3})+", chu))


def so(chu, la_vnd=True):
    """Số trong XML dùng dấu chấm thập phân. Dấu ngăn nghìn, dấu phẩy, NaN: báo, không đoán."""
    chu = (chu or "").strip()
    if not chu:
        return None
    if la_vnd and nghi_ngan_nghin(chu):
        raise ValueError(f"có thể là dấu ngăn nghìn, không đoán: {chu[:30]}")
    if not re.fullmatch(r"[+-]?([0-9]+(\.[0-9]*)?|\.[0-9]+)", chu):
        raise ValueError(f"số không đúng chuẩn: {chu[:30]}")
    return Decimal(chu)


def thue_suat(chu):
    """'10%', '10', '0.1', '8,0%' → số phần trăm. Chữ (không chịu thuế, không kê khai) → None."""
    gon = (chu or "").strip().replace(",", ".")
    co_dau = gon.endswith("%")
    try:
        gia = Decimal(gon.rstrip("% "))
    except InvalidOperation:
        return None
    if not gia.is_finite():
        return None
    return gia * 100 if not co_dau and 0 < gia < 1 else gia


def bo_ten(cay):
    for nut in cay.iter():
        if isinstance(nut.tag, str):
            nut.tag = nut.tag.rsplit("}", 1)[-1]
    return cay


def tach(noi_dung):
    """Trả mọi hóa đơn (nút DLHDon) trong tệp. Ném ValueError khi không đọc được."""
    # UTF-16 chèn byte 0 giữa các chữ, phải bỏ đi mới thấy DOCTYPE
    tho = noi_dung.replace(b"\0", b"")
    if b"<!DOCTYPE" in tho or b"<!ENTITY" in tho:
        raise ValueError("có DOCTYPE hoặc ENTITY: từ chối đọc")
    cac = list(bo_ten(ET.fromstring(noi_dung)).iter("DLHDon"))
    if not cac:
        raise ValueError("không thấy hóa đơn nào (thẻ DLHDon)")
    return cac


def soi_mot(hoa_don, mst_mua=None):
    """Soi một nút DLHDon. Trả (khóa hóa đơn, danh sách điều cần xem). Ném ValueError khi thiếu thẻ."""
    chung, than = hoa_don.find("TTChung"), hoa_don.find("NDHDon")
    if chung is None or than is None:
        raise ValueError("không thấy TTChung hoặc NDHDon")
    lay = lambda nut, duong: (nut.findtext(duong) or "").strip()  # noqa: E731
    tien_te = lay(chung, "DVTTe").upper() or "VND"
    la_vnd = tien_te in ("VND", "VNĐ")
    so_tien = lambda nut, duong: so(lay(nut, duong), la_vnd)  # noqa: E731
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
    tong = so_tien(toan, "TgTTTBSo") if toan is not None else None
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
    if not la_vnd:
        ty_gia = lay(chung, "TGia") or "không ghi"
        xem.append(f"ngoại tệ {tien_te}, tỷ giá {ty_gia}: kiểm quy đổi ra VND")
        nghi = [n.text.strip() for n in than.iter() if n.tag in THE_TIEN and n.text]
        if nghi := [x for x in nghi if nghi_ngan_nghin(x)]:
            xem.append(f"{nghi[0]} có thể là dấu ngăn nghìn")

    cong, so_dong = Decimal(0), 0
    for dong in than.iterfind("DSHHDVu/HHDVu"):
        tinh_chat, tien = lay(dong, "TChat"), so_tien(dong, "ThTien")
        if tien is None or tinh_chat == "4":
            continue
        so_dong += 1
        cong += -abs(tien) if tinh_chat == "3" else tien
    if not so_dong:
        raise ValueError("không có dòng hàng nào đọc được")

    truoc, thue = so_tien(toan, "TgTCThue"), so_tien(toan, "TgTThue")
    giam = so_tien(toan, "TTCKTMai") or Decimal(0)
    phi = sum(
        (so_tien(p, "TPhi") or Decimal(0) for p in toan.iterfind("DSLPhi/LPhi")),
        Decimal(0),
    )
    # mỗi dòng được làm tròn một đơn vị nhỏ nhất: 1 đồng, hoặc 0,01 với ngoại tệ
    sai_so = max(1, so_dong) * (Decimal(1) if la_vnd else Decimal("0.01"))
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
            so_tien(muc, "ThTien"),
            so_tien(muc, "TThue"),
        )
        cong_thue += ghi or 0
        if ty_le is None and ghi:
            xem.append(
                f"có thuế {ghi} mà thuế suất ghi '{lay(muc, 'TSuat')[:20]}': không kiểm được"
            )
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
    soi = lambda noi_dung, mst=None: soi_mot(tach(noi_dung)[0], mst)  # noqa: E731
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
    assert soi(mau(dong="100000.000", truoc="100000.000"))[1] == [], "ba số lẻ vẫn đọc"
    assert so("0.000") == 0 and so("0.500") == Decimal("0.5")
    assert thue_suat("8,0%") == 8
    la = mau().replace(b"8%", b"tam phan tram")
    assert any("không kiểm được" in x for x in soi(la)[1])
    usd = "<DVTTe>USD</DVTTe><TGia>26000</TGia>"
    xem = soi(mau(dong="10.00", truoc="10.00", thue="0.80", tong="10.80", them=usd))[1]
    assert len(xem) == 1 and "ngoại tệ USD, tỷ giá 26000" in xem[0], xem
    xem = soi(mau(dong="10.00", truoc="10.00", thue="1.80", tong="11.80", them=usd))[1]
    assert any("phải gần" in x for x in xem), "sai số của USD là 0,01 chứ không phải 1"
    xem = soi(mau(dong="1.000", truoc="1.000", thue="0.08", tong="1.08", them=usd))[1]
    assert any("ngăn nghìn" in x for x in xem)

    tdiep = lambda *x: (  # noqa: E731
        b"<TDiep><TTChung><PBan>2.0.1</PBan></TTChung><DLieu>"
        + b"".join(x)
        + b"</DLieu></TDiep>"
    )
    assert soi(tdiep(mau()))[0] == khoa, "TTChung của thông điệp không phải của hóa đơn"

    def chay(**tep):
        with (
            tempfile.TemporaryDirectory() as d,
            contextlib.redirect_stdout(io.StringIO()) as ra,
        ):
            for ten, noi_dung in tep.items():
                (Path(d) / ten).write_bytes(noi_dung)
            ma = main([str(Path(d) / ten) for ten in tep])
        return ma, ra.getvalue()

    ma, chu = chay(a=tdiep(mau(), mau(shd="13", tong="999999"), mau()))
    assert ma == 1 and chu.count("KHỚP") == 1 and "C26TAA · 13" in chu, chu
    assert "trùng hóa đơn" in chu, "trùng trong cùng một tệp"
    ma, chu = chay(a=tdiep(mau(ban=""), mau()))
    assert ma == 2 and "KHỚP" in chu, "một tờ hỏng không che các tờ sau"
    ma, chu = chay(
        a=mau(dong="NaN"), b=b'<?xml version="1.0" encoding="foo-8"?><a/>', c=mau()
    )
    assert ma == 2 and chu.count("KHÔNG ĐỌC ĐƯỢC") == 2 and "KHỚP" in chu, chu
    with contextlib.redirect_stdout(io.StringIO()):
        assert main(["--mst-mua", "", "khong-co.xml"]) == 2
    for hong in (
        mau(tong=""),
        mau(dong="+100.000"),
        mau(tong="108.000.0"),
        mau(dong="100.000", truoc="100.000", thue="8.000", tong="108.000"),
        mau(tong="108,000"),
        mau(tong="1_080"),
        mau(tong="NaN"),
        "<!DOCTYPE a><a/>".encode("utf-16"),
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
        if loi := mst_dung(mst_mua):  # biến môi trường rỗng không được tắt phép kiểm
            print(f"--mst-mua: {loi}")
            return 2
    if not doi or doi[0].startswith("-"):
        print(__doc__)
        return 2
    ma, da_co = 0, {}
    # LookupError: bảng mã lạ; ArithmeticError: phép tính trên số hỏng
    loi_doc = (OSError, ValueError, LookupError, ArithmeticError, ET.ParseError)
    for tep in doi:
        try:
            cac = tach(Path(tep).read_bytes())
        except loi_doc as e:
            print(f"KHÔNG ĐỌC ĐƯỢC  {tep}: {e}")
            ma = 2
            continue
        for thu, hoa_don in enumerate(cac, 1):
            cho = f"{tep} (tờ {thu}/{len(cac)})" if len(cac) > 1 else tep
            try:
                khoa, xem = soi_mot(hoa_don, mst_mua)
            except loi_doc as e:
                print(f"KHÔNG ĐỌC ĐƯỢC  {cho}: {e}")
                ma = 2
                continue
            if khoa in da_co:
                xem.append(f"trùng hóa đơn với {da_co[khoa]}")
            da_co.setdefault(khoa, cho)
            print(f"{'XEM' if xem else 'KHỚP'}  {cho}  {' · '.join(khoa)}")
            for dong in xem:
                print(f"  - {dong}")
            ma = max(ma, 1 if xem else 0)
    return ma


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
