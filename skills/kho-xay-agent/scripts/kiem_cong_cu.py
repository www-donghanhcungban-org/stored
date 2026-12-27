#!/usr/bin/env python3
"""Soi định nghĩa công cụ của agent hoặc máy chủ MCP: tên trùng, mô tả thiếu, tham số không giải thích.

Đọc JSON: mảng công cụ, {"tools": [...]} hoặc nguyên trả lời tools/list. Nhận cả ba cách gọi
schema đầu vào: inputSchema, input_schema, parameters.

Dùng:
  python3 kiem_cong_cu.py cong-cu.json
  python3 kiem_cong_cu.py --tu-kiem

Mã thoát: 0 không có LỖI (vẫn có thể có NHẮC), 1 có LỖI, 2 không đọc được.
Script chỉ soi định nghĩa. Model có chọn đúng công cụ hay không phải đo bằng bộ ca.
"""

import argparse
import difflib
import json
import re
import sys

TEN = re.compile(r"[A-Za-z0-9_.-]{1,128}")  # đặc tả MCP 2026-07-28
TEN_HEP = re.compile(r"[A-Za-z0-9_-]{1,64}")


def tu_khoa(cac_tu):
    """Khớp trọn từ trong tên đã tách, ví dụ delete trong delete_user hoặc user.delete."""
    return re.compile(rf"(?:^|(?<=[_.-]))({cac_tu})(?=[_.-]|$)", re.I)


# động từ ghi mà tên công cụ đọc cũng hay chứa như danh từ: get_post, refund_status, tim_chuyen_bay
GHI_DANH_TU = tu_khoa(
    "post|book|pay|refund|deploy|cancel|charge|transfer|approve|buy|purchase|reply|invite"
    "|huy|chuyen|hoan_tien|thanh_toan|duyet|mua"
)
GHI_RO = tu_khoa(
    "create|add|send|update|set|delete|remove|publish|write|insert|upsert|edit|modify|patch|withdraw|submit"
    "|upload|grant|revoke|reset|mark|drop|rename|move|archive|tao|gui|sua|xoa|dat|them|cap_nhat|luu|rut_tien|nap_tien|tra_tien"
)
DOC_RO = tu_khoa(
    "get|fetch|read|check|count|view|show|describe|preview|estimate|validate|xem|lay|dem|kiem_tra|liet_ke"
)
DOC_DANH_TU = tu_khoa("list|search|find|query|tim|doc|status|trang_thai")
NOI = tu_khoa("and|or|va|hoac")
LIET_KE = tu_khoa("list|search|find|query|tim|liet_ke")
KHOA_TRUNG = re.compile(
    r"idempot|operation_?id|request_?id|khoa_trung|ma_thao_tac", re.I
)
# không nhận trang_thai (bộ lọc trạng thái) và page_id (mã một trang)
TRANG = re.compile(
    r"limit|cursor|offset|max_results|top_k|so_luong|so_trang|gioi_han|con_tro"
    r"|(^|_)page(?!_?(id|url|name))|(^|_)trang($|_(so|hien_tai|ke|sau|truoc))",
    re.I,
)
RONG = re.compile(r"^(sql|cmd|command|shell|script|code|url)$", re.I)


def tach_tu(ten):
    """deleteUser thành delete_User, HTTPDelete thành HTTP_Delete."""
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", "_", ten)


def la_ghi(ten):
    """Đoán từ tên, nghiêng về "ghi" khi không chắc: bỏ sót thao tác ghi đắt hơn nhắc thừa."""
    ro, danh_tu = GHI_RO.search(ten), GHI_DANH_TU.search(ten)
    if not (ro or danh_tu):
        return False
    if NOI.search(ten):  # get_or_create_user, find_and_update
        return True
    doc_ro = DOC_RO.search(ten)
    if doc_ro and doc_ro.start() < min(m.start() for m in (ro, danh_tu) if m):
        return False
    if re.match(r"trang_thai([_.-]|$)", ten, re.I):
        return False
    return bool(ro) or not (doc_ro or DOC_DANH_TU.search(ten))


def lay_cong_cu(du_lieu):
    if isinstance(du_lieu, dict):
        du_lieu = du_lieu.get("result", du_lieu)
    if isinstance(du_lieu, dict):
        if du_lieu.get("nextCursor"):
            raise ValueError("còn trang sau (nextCursor), gộp đủ các trang rồi soi")
        du_lieu = du_lieu.get("tools")
    if not isinstance(du_lieu, list) or not all(isinstance(t, dict) for t in du_lieu):
        raise ValueError("không thấy danh sách công cụ")
    ra = []
    for t in du_lieu:
        t = t.get("function", t)
        if not isinstance(t, dict):
            raise ValueError("function phải là đối tượng")
        ten = t.get("name")
        so_do = (
            t.get("inputSchema") or t.get("input_schema") or t.get("parameters") or {}
        )
        ghi_chu = t.get("annotations") or {}
        if not isinstance(so_do, dict) or not isinstance(ghi_chu, dict):
            raise ValueError(f"{ten}: schema đầu vào và annotations phải là đối tượng")
        if not isinstance(so_do.get("properties") or {}, dict):
            raise ValueError(f"{ten}: properties phải là đối tượng")
        bat_buoc = so_do.get("required") or []
        if not (
            isinstance(bat_buoc, list) and all(isinstance(p, str) for p in bat_buoc)
        ):
            raise ValueError(f"{ten}: required phải là mảng tên tham số")
        ra.append(
            {
                "ten": str(t.get("name", "")),
                "mo_ta": str(t.get("description") or "").strip(),
                "so_do": so_do,
                "ghi_chu": ghi_chu,
            }
        )
    return ra


def soi(ds):
    ra = []

    def them(muc, ten, noi_dung):
        ra.append((muc, ten or "(không tên)", noi_dung))

    if not ds:
        them("LỖI", "-", "danh sách rỗng")
    if len(ds) > 20:
        them(
            "NHẮC",
            "-",
            f"{len(ds)} công cụ, đo xem model còn chọn đúng không; bớt hoặc chia nhóm",
        )
    thay = set()
    for t in ds:
        ten, tham_so = t["ten"], t["so_do"].get("properties") or {}
        tach = tach_tu(ten)
        if not TEN.fullmatch(ten):
            them("LỖI", ten, "tên phải là chữ, số, dấu _ - . và tối đa 128 ký tự")
        elif not TEN_HEP.fullmatch(ten):
            them(
                "NHẮC",
                ten,
                "hợp lệ theo MCP nhưng vài API model chỉ nhận chữ, số, _, - và tối đa 64 ký tự;"
                " xem ứng dụng gọi trước khi đổi tên",
            )
        if ten in thay:
            them("LỖI", ten, "trùng tên")
        thay.add(ten)
        if not t["mo_ta"]:
            them("LỖI", ten, "không có mô tả")
        elif len(t["mo_ta"]) < 40:
            them(
                "NHẮC",
                ten,
                "mô tả quá ngắn: nêu khi nào dùng, trả về gì, khi nào dùng công cụ khác",
            )
        for p, s in tham_so.items():
            if not (isinstance(s, dict) and s.get("description")):
                them("LỖI", ten, f"tham số {p} không có mô tả")
            if RONG.match(p):
                them(
                    "NHẮC",
                    ten,
                    f"tham số {p} mở quyền rất rộng, thay bằng thao tác hẹp hoặc chạy trong môi trường cách ly",
                )
        for p in t["so_do"].get("required") or []:
            if p not in tham_so:
                them("LỖI", ten, f"required có {p} nhưng properties không có")
        if tham_so and t["so_do"].get("additionalProperties") is not False:
            them(
                "NHẮC",
                ten,
                "nhận cả tham số lạ; đặt additionalProperties: false để bắt tham số bịa",
            )
        ghi = la_ghi(tach)
        if ghi and t["ghi_chu"].get("readOnlyHint") is True:
            them("LỖI", ten, "tên là thao tác ghi nhưng khai readOnlyHint: true")
        if ghi and not any(KHOA_TRUNG.search(p) for p in tham_so):
            them(
                "NHẮC",
                ten,
                "thao tác ghi không có khóa chống trùng; gọi lại sau khi mất hồi đáp sẽ làm hai lần",
            )
        if LIET_KE.search(tach) and not any(TRANG.search(tach_tu(p)) for p in tham_so):
            them("NHẮC", ten, "liệt kê mà không có giới hạn hoặc phân trang")
    for i, a in enumerate(ds):
        for b in ds[i + 1 :]:
            if (
                a["mo_ta"]
                and difflib.SequenceMatcher(None, a["mo_ta"], b["mo_ta"]).ratio() > 0.85
            ):
                them(
                    "NHẮC",
                    f"{a['ten']} / {b['ten']}",
                    "mô tả gần giống nhau, model dễ chọn nhầm",
                )
    return ra


def tu_kiem():
    def cc(
        ten="orders_get",
        mo_ta="Get one order by ID. Use orders_search to find IDs first.",
        **k,
    ):
        so_do = {
            "type": "object",
            "additionalProperties": False,
            "properties": {
                "order_id": {"type": "string", "description": "Order ID, e.g. O5"}
            },
        }
        return {"name": ten, "description": mo_ta, "inputSchema": so_do, **k}

    def loi(*ds):
        return [x[2] for x in soi(lay_cong_cu(list(ds))) if x[0] == "LỖI"]

    def nhac(*ds):
        return " | ".join(x[2] for x in soi(lay_cong_cu(list(ds))) if x[0] == "NHẮC")

    assert soi(lay_cong_cu([cc()])) == []
    assert soi(lay_cong_cu({"result": {"tools": [cc()]}})) == []
    c = cc()
    assert (
        soi(
            lay_cong_cu(
                [
                    {
                        "type": "function",
                        "function": {
                            "name": c["name"],
                            "description": c["description"],
                            "parameters": c["inputSchema"],
                        },
                    }
                ]
            )
        )
        == []
    )
    assert (
        soi(lay_cong_cu([{"name": "ping", "description": c["description"]}])) == []
    )  # không tham số
    assert loi() == ["danh sách rỗng"]
    assert loi(cc(), cc()) == ["trùng tên"]
    assert loi(cc(ten="lấy đơn")) and loi(cc(mo_ta="")) == ["không có mô tả"]
    assert loi(cc(ten="orders_get\n")) and loi(cc(ten="a" * 129))
    for ten in ("admin.tools.list", "a" * 65):  # hợp lệ theo MCP, chỉ nhắc
        assert not loi(cc(ten=ten)) and "đổi tên" in nhac(cc(ten=ten))
    assert loi(cc(inputSchema={"properties": {"id": {}}, "required": ["ma"]})) == [
        "tham số id không có mô tả",
        "required có ma nhưng properties không có",
    ]
    assert loi(cc(ten="orders_delete", annotations={"readOnlyHint": True}))
    assert "chống trùng" in nhac(cc(ten="email_send"))
    assert "chống trùng" not in nhac(cc(ten="address_get"))  # 'add' nằm trong từ khác
    assert "phân trang" in nhac(cc(ten="orders_list"))
    for ten in (
        "deleteUser sendEmail HTTPDelete user.delete orders_cancel chargeCard transfer_money"
        " hoan_tien chuyen_tien cap_nhat_trang_thai update_status setStatus huy_don dat_lich"
        " drop_table renameFile check_and_update create_view get_or_create_user find_and_update saved_search_delete list_create doc_xoa mark_as_read"
    ).split():
        assert la_ghi(tach_tu(ten)), ten
        assert loi(cc(ten=ten, annotations={"readOnlyHint": True})), ten
        assert "chống trùng" in nhac(cc(ten=ten)), ten
    for ten in (
        "get_post getPost posts_get refund_status refundStatus trang_thai_hoan_tien trang_thai_dat_ban"
        " crm_get_last_update xem_don_huy khohang_xem_them tim_chuyen_bay book_search list_refund"
        " getAddress settings_get offset_report lay_don_da_huy lay_lich_dat kiem_tra_hoan_tien"
        " check_refund preview_transfer describe_update count_cancel"
    ).split():
        assert not la_ghi(tach_tu(ten)), ten

    def loc(*tham_so):
        return cc(
            ten="orders_list",
            inputSchema={"properties": {p: {"description": "x"} for p in tham_so}},
        )

    for p in ("trang_thai", "page_id", "order_id"):
        assert "phân trang" in nhac(loc(p)), p
    for p in (
        "trang",
        "so_trang",
        "page",
        "pageSize",
        "perPage",
        "limit",
        "maxResults",
    ):
        assert "phân trang" not in nhac(loc("trang_thai", p)), p
    assert "chọn nhầm" in nhac(cc(), cc(ten="orders_fetch"))
    for hong in (
        "x",
        {"a": 1},
        [1],
        {"result": {"tools": [cc()], "nextCursor": "abc"}},
        [cc(inputSchema={"properties": ["x"]})],
        [cc(inputSchema={"properties": {}, "required": "id"})],
        [cc(inputSchema={"properties": {}, "required": [{}]})],
        [cc(inputSchema="x")],
        [cc(annotations=["x"])],
        [{"function": "x"}],
    ):
        try:
            lay_cong_cu(hong)
        except ValueError:
            continue
        raise AssertionError("dữ liệu hỏng mà không báo")
    print("tự kiểm: OK")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("tep", nargs="?")
    ap.add_argument("--tu-kiem", action="store_true")
    a = ap.parse_args()
    if a.tu_kiem:
        return tu_kiem()
    if not a.tep:
        ap.error("cần tệp JSON định nghĩa công cụ")
    try:
        with open(a.tep, encoding="utf-8-sig") as f:
            ds = lay_cong_cu(json.load(f))
    except (OSError, ValueError) as e:
        print(f"không đọc được: {e}", file=sys.stderr)
        return 2
    ra = soi(ds)
    for muc, ten, noi_dung in ra:
        print(f"{muc}\t{ten}\t{noi_dung}")
    so_loi = sum(1 for x in ra if x[0] == "LỖI")
    print(f"{len(ds)} công cụ, {so_loi} lỗi, {len(ra) - so_loi} nhắc")
    return 1 if so_loi else 0


if __name__ == "__main__":
    sys.exit(main())
