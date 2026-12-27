"""Soi tệp luồng n8n đã xuất (JSON) để tìm chỗ hỏng mà n8n vẫn báo xanh.

Dùng: python3 soi_n8n.py luong.json [luong2.json ...]
      python3 soi_n8n.py --tu-kiem
Không in giá trị khóa. Mã thoát: 0 không có gì, 1 có điều phải xem, 2 không đọc được tệp.
"""

import json
import re
import sys

MANG = {
    "httpRequest",
    "postgres",
    "mySql",
    "slack",
    "gmail",
    "emailSend",
    "googleSheets",
    "telegram",
    "microsoftOutlook",
    "notion",
    "airtable",
    "hubspot",
    "stripe",
    "supabase",
    "redis",
}
GUI_DI = {"slack", "gmail", "emailSend", "telegram", "microsoftOutlook", "stripe"}
KHOA = re.compile(
    r"Bearer\s+[A-Za-z0-9._\-]{16,}|\bsk[-_][A-Za-z0-9_\-]{16,}|\bxox[abp]-[A-Za-z0-9\-]{10,}"
    r"|\bAKIA[A-Z0-9]{16}\b|\bgh[pousr]_[A-Za-z0-9]{20,}"
)


def loai(nut):
    return str(nut.get("type", "")).rsplit(".", 1)[-1]


def so_nguyen(gia_tri, mac_dinh):
    """Tham số có thể là biểu thức '={{ … }}': khi đó dùng mặc định."""
    return gia_tri if isinstance(gia_tri, int) and gia_tri > 0 else mac_dinh


def chuoi(gia_tri):
    if isinstance(gia_tri, str):
        yield gia_tri
    elif isinstance(gia_tri, dict):
        for con in gia_tri.values():
            yield from chuoi(con)
    elif isinstance(gia_tri, list):
        for con in gia_tri:
            yield from chuoi(con)


def so_dau_ra(nut):
    """Số đầu ra thường; đầu ra lỗi nằm ngay sau chúng."""
    ten, p = loai(nut), nut.get("parameters") or {}
    if ten in ("if", "splitInBatches"):
        return 2
    if ten == "switch":
        if p.get("mode") == "expression":
            return so_nguyen(p.get("numberOutputs"), 4)
        luat = (p.get("rules") or {}).get("values") or []
        return len(luat) + ((p.get("options") or {}).get("fallbackOutput") == "extra")
    return 1


def soi(luong):
    nut = {n.get("name"): n for n in luong.get("nodes") or [] if not n.get("disabled")}
    noi = {}
    vao = {}
    for nguon, cac_loai in (luong.get("connections") or {}).items():
        khe = [
            [d for d in (k or []) if d.get("node") in nut]
            for k in (cac_loai or {}).get("main") or []
        ]
        noi[nguon] = khe
        for k in khe if nguon in nut else []:
            for d in k:
                vao.setdefault(d["node"], set()).add(d.get("index", 0))

    def toi(ten, khe):
        """Mọi nút đi tới được từ một đầu ra."""
        cho = [d["node"] for d in (noi.get(ten, [])[khe : khe + 1] or [[]])[0]]
        thay = set()
        while cho:
            x = cho.pop()
            if x not in thay:
                thay.add(x)
                cho += [d["node"] for k in noi.get(x, []) for d in k]
        return thay

    ra = []
    them = lambda muc, ten, loi: ra.append((muc, ten, loi))  # noqa: E731
    cai = luong.get("settings") or {}
    cac_loai = {loai(n) for n in nut.values()}

    for ten, n in nut.items():
        t, p = loai(n), n.get("parameters") or {}
        tuy = p.get("options") or {}
        khe_loi = so_dau_ra(n)
        day = noi.get(ten, [])
        da_noi = len(day) > khe_loi and bool(day[khe_loi])
        loi = n.get("onError")
        if loi == "continueErrorOutput" and not da_noi:
            them(
                "SỬA",
                ten,
                "bật đầu ra lỗi nhưng không nối: mục lỗi biến mất, lần chạy vẫn báo thành công",
            )
        if loi != "continueErrorOutput" and da_noi and t in MANG:
            them(
                "SỬA",
                ten,
                "có nối nhánh lỗi nhưng chưa đặt onError: nhánh đó không bao giờ chạy",
            )
        if loi == "continueRegularOutput" or n.get("continueOnFail"):
            them(
                "SỬA",
                ten,
                "lỗi đi chung đường với dữ liệu tốt: nút sau xử lý thông báo lỗi như dữ liệu",
            )
        if loi == "continueErrorOutput" and da_noi:
            for x in sorted(toi(ten, khe_loi)):
                if loai(nut[x]) == "respondToWebhook":
                    ma = (
                        (nut[x].get("parameters") or {})
                        .get("options", {})
                        .get("responseCode", 200)
                    )
                    if isinstance(ma, int) and ma < 400:
                        them(
                            "SỬA",
                            x,
                            f"nằm trên nhánh lỗi của '{ten}' mà trả mã {ma}: bên gọi tưởng thành công",
                        )
        if (
            t == "switch"
            and p.get("mode") != "expression"
            and tuy.get("fallbackOutput") in (None, "none")
        ):
            them(
                "SỬA",
                ten,
                "không có nhánh còn lại: mục không khớp luật nào bị bỏ, không báo",
            )
        if t == "merge" and p.get("mode") != "combine" and vao.get(ten):
            can, co = max(vao[ten]) + 1, so_nguyen(p.get("numberInputs"), 2)
            if can > co:
                them(
                    "SỬA",
                    ten,
                    f"nối {can} nguồn nhưng numberInputs là {co}: nguồn thừa bị bỏ",
                )
        if (
            isinstance(p.get("query"), str)
            and "{{" in p["query"]
            and t in ("postgres", "mySql", "microsoftSql")
        ):
            them(
                "SỬA",
                ten,
                "ghép biểu thức vào câu SQL: tiêm lệnh được. Dùng $1 và queryReplacement",
            )
        if t == "webhook" and p.get("authentication") in (None, "none"):
            them(
                "XEM",
                ten,
                "không xác thực: cần chữ ký, khóa ở tiêu đề, hoặc lý do để mở",
            )
        if t == "scheduleTrigger" and not cai.get("timezone"):
            them("XEM", ten, "luồng không ghi múi giờ: giờ chạy theo máy chủ")
        if any(KHOA.search(s) for s in chuoi(p)):
            them(
                "SỬA",
                ten,
                "có chuỗi giống khóa trong tham số: chuyển sang credential rồi đổi khóa",
            )
        ghi = t in GUI_DI or (
            t == "httpRequest" and str(p.get("method", "GET")).upper() == "POST"
        )
        doc = (t == "httpRequest" and str(p.get("method", "GET")).upper() == "GET") or (
            t in MANG
            and re.match(
                r"=?\s*(select|get|search|read)",
                str(p.get("query") or p.get("operation") or ""),
                re.I,
            )
        )
        co_khoa = any("idempotency" in s.lower() for s in chuoi(p))
        if ghi and n.get("retryOnFail") and not co_khoa:
            them(
                "XEM",
                ten,
                "tự thử lại một thao tác gửi hoặc tạo mà không thấy khóa chống trùng: có thể gửi hai lần",
            )
        if doc and not n.get("retryOnFail"):
            them(
                "XEM",
                ten,
                "đọc qua mạng mà không thử lại: một lần nghẽn là hỏng cả lần chạy",
            )

    if cac_loai & {"scheduleTrigger", "webhook", "cron"} and not cai.get(
        "errorWorkflow"
    ):
        them("SỬA", "(cả luồng)", "chạy không người trông mà chưa gán luồng xử lý lỗi")
    return sorted(set(ra))


def tu_kiem():
    def n(ten, t, **k):
        return {"name": ten, "type": f"n8n-nodes-base.{t}", **k}

    d = lambda *x: [{"node": y, "type": "main", "index": 0} for y in x]  # noqa: E731
    xau = {
        "nodes": [
            n("Nhan", "webhook", parameters={}),
            n("Goi", "httpRequest", onError="continueErrorOutput", parameters={}),
            n("Chia", "switch", parameters={"rules": {"values": [1, 2]}}),
            n("Ghi", "postgres", parameters={"query": "=select '{{ $json.a }}'"}),
            n("Gop", "merge", parameters={"numberInputs": "={{ 2 }}"}),
            n(
                "Tien",
                "httpRequest",
                retryOnFail=True,
                parameters={"method": "POST", "h": "Bearer " + "a" * 20},
            ),
            n(
                "Doc",
                "httpRequest",
                onError="continueErrorOutput",
                retryOnFail=True,
                parameters={},
            ),
            n("Tra", "respondToWebhook", parameters={}),
        ],
        "connections": {
            "Goi": {"main": [d("Chia")]},
            "Doc": {"main": [[], d("Tra")]},
            "Ghi": {"main": [[{"node": "Gop", "type": "main", "index": 2}]]},
        },
    }
    kq = soi(xau)
    chu = " | ".join(f"{a}:{b}" for _, a, b in kq)
    for mau in (
        "Goi:bật đầu ra lỗi",
        "Chia:không có nhánh",
        "Ghi:ghép biểu thức",
        "Gop:nối 3 nguồn",
        "Tien:có chuỗi giống khóa",
        "Tien:tự thử lại",
        "Tra:nằm trên nhánh lỗi",
        "Nhan:không xác thực",
        "(cả luồng):",
    ):
        assert mau in chu, mau
    assert "a" * 20 not in chu, "không được in khóa"

    # Nút IF: main[1] là nhánh sai, không phải đầu ra lỗi.
    tot = {
        "nodes": [
            n("Lich", "scheduleTrigger", parameters={}),
            n("Neu", "if", parameters={}),
            n(
                "Doc",
                "httpRequest",
                retryOnFail=True,
                onError="continueErrorOutput",
                parameters={},
            ),
            n("Bao", "noOp", parameters={}),
            n("Tat", "webhook", disabled=True, parameters={}),
        ],
        "connections": {
            "Neu": {"main": [d("Doc"), d("Bao")]},
            "Doc": {"main": [d("Bao"), d("Bao")]},
        },
        "settings": {"timezone": "Asia/Ho_Chi_Minh", "errorWorkflow": "x"},
    }
    assert soi(tot) == [], soi(tot)
    assert soi({"nodes": [], "connections": {}}) == []
    print("Tự kiểm: đạt")


def main(doi):
    if doi == ["--tu-kiem"]:
        tu_kiem()
        return 0
    if not doi or doi[0].startswith("-"):
        print(__doc__)
        return 2
    ma = 0
    for tep in doi:
        try:
            with open(tep, encoding="utf-8") as f:
                noi_dung = json.load(f)
        except (OSError, ValueError) as e:
            print(f"{tep}: không đọc được ({type(e).__name__})")
            return 2
        for luong in noi_dung if isinstance(noi_dung, list) else [noi_dung]:
            if not isinstance(luong, dict) or not luong.get("nodes"):
                print(f"{tep}: không phải luồng n8n đã xuất, hoặc luồng rỗng")
                return 2
            kq = soi(luong)
            print(f"{tep} · {luong.get('name', '(không tên)')}: {len(kq)} điều")
            for muc, ten, loi in kq:
                print(f"  {muc}  {ten}: {loi}")
            ma = max(ma, 1 if kq else 0)
    return ma


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
