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

TEN = re.compile(r"^[A-Za-z0-9_-]{1,64}$")
GHI = re.compile(
    r"(^|[_-])(create|add|send|update|set|delete|remove|pay|refund|cancel|book|publish|deploy|write|post"
    r"|tao|gui|sua|xoa|huy|dat)([_-]|$)",
    re.I,
)
LIET_KE = re.compile(r"(^|[_-])(list|search|find|query|tim|liet_ke)([_-]|$)", re.I)
KHOA_TRUNG = re.compile(
    r"idempot|operation_?id|request_?id|khoa_trung|ma_thao_tac", re.I
)
TRANG = re.compile(r"limit|cursor|page|offset|so_luong|trang", re.I)
RONG = re.compile(r"^(sql|cmd|command|shell|script|code|url)$", re.I)


def lay_cong_cu(du_lieu):
    if isinstance(du_lieu, dict):
        du_lieu = du_lieu.get("result", du_lieu)
    if isinstance(du_lieu, dict):
        du_lieu = du_lieu.get("tools")
    if not isinstance(du_lieu, list) or not all(isinstance(t, dict) for t in du_lieu):
        raise ValueError("không thấy danh sách công cụ")
    ra = []
    for t in du_lieu:
        t = t.get("function", t)
        so_do = (
            t.get("inputSchema") or t.get("input_schema") or t.get("parameters") or {}
        )
        ra.append(
            {
                "ten": str(t.get("name", "")),
                "mo_ta": str(t.get("description") or "").strip(),
                "so_do": so_do if isinstance(so_do, dict) else {},
                "ghi_chu": t.get("annotations") or {},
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
        if not TEN.match(ten):
            them("LỖI", ten, "tên phải là chữ, số, _ hoặc -, tối đa 64 ký tự")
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
        la_ghi = bool(GHI.search(ten))
        if la_ghi and t["ghi_chu"].get("readOnlyHint") is True:
            them("LỖI", ten, "tên là thao tác ghi nhưng khai readOnlyHint: true")
        if la_ghi and not any(KHOA_TRUNG.search(p) for p in tham_so):
            them(
                "NHẮC",
                ten,
                "thao tác ghi không có khóa chống trùng; gọi lại sau khi mất hồi đáp sẽ làm hai lần",
            )
        if LIET_KE.search(ten) and not any(TRANG.search(p) for p in tham_so):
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
    assert loi(cc(inputSchema={"properties": {"id": {}}, "required": ["ma"]})) == [
        "tham số id không có mô tả",
        "required có ma nhưng properties không có",
    ]
    assert loi(cc(ten="orders_delete", annotations={"readOnlyHint": True}))
    assert "chống trùng" in nhac(cc(ten="email_send"))
    assert "chống trùng" not in nhac(cc(ten="address_get"))  # 'add' nằm trong từ khác
    assert "phân trang" in nhac(cc(ten="orders_list"))
    assert "chọn nhầm" in nhac(cc(), cc(ten="orders_fetch"))
    for hong in ("x", {"a": 1}, [1]):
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
        with open(a.tep, encoding="utf-8") as f:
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
