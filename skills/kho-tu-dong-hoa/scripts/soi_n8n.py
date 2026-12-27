"""Soi tệp luồng n8n đã xuất (JSON) để tìm chỗ hỏng mà n8n vẫn báo xanh.

Dùng: python3 soi_n8n.py luong.json [luong2.json ...]
      python3 soi_n8n.py --tu-kiem
Chỉ nhận ra khóa có dạng quen (Bearer, sk-, ghp_, AIza…): không thấy không có nghĩa là không có.
Không in giá trị khóa. Mã thoát: 0 không có gì, 1 có điều phải xem, 2 không đọc được tệp.
"""

import contextlib
import io
import json
import re
import sys
import tempfile
from pathlib import Path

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
# Thao tác chạy hai lần thì ra hai bản ghi. Thiếu operation ở nút SQL là "insert" (mặc định của n8n).
TAO = {"append", "insert", "create", "send", "add", "push", "publish"}
SQL = {"postgres", "mySql", "microsoftSql"}
# Người bấm chạy hoặc luồng khác gọi: lỗi có nơi nhìn thấy. Mọi trigger còn lại là tự chạy.
KHONG_TU_CHAY = {
    "manualTrigger",
    "errorTrigger",
    "executeWorkflowTrigger",
    "evaluationTrigger",
}
TU_CHAY = {"webhook", "cron", "interval", "emailReadImap"}
KHOA = re.compile(
    r"Bearer\s+[A-Za-z0-9._\-]{16,}|\b[sr]k[-_][A-Za-z0-9_\-]{16,}|\bxox[abeprs]-[A-Za-z0-9\-]{10,}"
    r"|\bxapp-[A-Za-z0-9\-]{10,}|\bAKIA[A-Z0-9]{16}\b|\bgh[pousr]_[A-Za-z0-9]{20,}"
    r"|\bgithub_pat_[A-Za-z0-9_]{20,}|\bglpat-[A-Za-z0-9_\-]{20,}|\bAIza[A-Za-z0-9_\-]{30,}"
    r"|\bwhsec_[A-Za-z0-9+/=]{16,}|hooks\.slack\.com/services/T\w+/B\w+/\w+"
    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----"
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


def tao_moi(t, p):
    """Nút này chạy lại thì có thể gửi hoặc tạo thêm một bản nữa."""
    viec = str(p.get("operation") or "").lower()
    if t == "httpRequest":
        return str(p.get("method") or "GET").upper() == "POST"
    if t in SQL:
        cau = str(p.get("query") or "").lower()
        if cau:
            return bool(re.search(r"\binsert\s+into\b", cau)) and not re.search(
                r"on\s+conflict|on\s+duplicate\s+key", cau
            )
        bo_qua = (p.get("options") or {}).get("skipOnConflict")
        return (viec or "insert") == "insert" and not bo_qua
    return t in GUI_DI or (t in MANG and viec in TAO)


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

    # Nút đã tắt và dữ liệu ghim vẫn nằm trong tệp đưa vào git, nên soi khóa ở mọi nút.
    for n in luong.get("nodes") or []:
        if any(KHOA.search(s) for s in chuoi(n)):
            them(
                "SỬA",
                str(n.get("name")),
                "có chuỗi giống khóa"
                + (" (nút đã tắt vẫn nằm trong tệp)" if n.get("disabled") else "")
                + ": chuyển sang credential rồi đổi khóa",
            )
    if ghim := luong.get("pinData"):
        them(
            "XEM",
            "(dữ liệu ghim)",
            "tệp kèm dữ liệu ghim, có thể chứa thông tin khách: gỡ trước khi đưa vào git",
        )
        if any(KHOA.search(s) for s in chuoi(ghim)):
            them("SỬA", "(dữ liệu ghim)", "có chuỗi giống khóa: gỡ ra rồi đổi khóa")

    con_lai = {k: v for k, v in luong.items() if k not in ("nodes", "pinData")}
    if any(KHOA.search(s) for s in chuoi(con_lai)):
        them(
            "SỬA",
            "(ngoài các nút)",
            "có chuỗi giống khóa, ví dụ ở staticData: gỡ ra rồi đổi khóa",
        )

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
                    tra = (nut[x].get("parameters") or {}).get("options") or {}
                    ma = tra.get("responseCode", 200)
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
        if t == "merge" and vao.get(ten):
            # Trong kiểu combine chỉ combineByPosition có numberInputs; hai kiểu kia luôn nhận 2.
            chi_hai = p.get("mode") == "combine" and (
                p.get("combineBy") != "combineByPosition"
            )
            can = max(vao[ten]) + 1
            co = 2 if chi_hai else so_nguyen(p.get("numberInputs"), 2)
            if can > co:
                them(
                    "SỬA",
                    ten,
                    f"nối {can} nguồn nhưng "
                    + (
                        "kiểu gộp này chỉ nhận 2: nguồn thừa bị bỏ. Nối hai nút Merge liên tiếp"
                        if chi_hai
                        else f"numberInputs là {co}: nguồn thừa bị bỏ"
                    ),
                )
        if isinstance(p.get("query"), str) and "{{" in p["query"] and t in SQL:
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
        doc = (t == "httpRequest" and str(p.get("method", "GET")).upper() == "GET") or (
            t in MANG
            and re.match(
                r"=?\s*(select|get|search|read)",
                str(p.get("query") or p.get("operation") or ""),
                re.I,
            )
        )
        co_khoa = any("idempotency" in s.lower() for s in chuoi(p))
        if tao_moi(t, p) and not doc and n.get("retryOnFail") and not co_khoa:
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

    tu_chay = any(
        t in TU_CHAY or (t.endswith("Trigger") and t not in KHONG_TU_CHAY)
        for t in cac_loai
    )
    if tu_chay and not cai.get("errorWorkflow"):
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

    mot = lambda *nut, **k: " | ".join(  # noqa: E731
        f"{m}:{a}:{b}" for m, a, b in soi({"nodes": [*nut], **k})
    )
    ba = {x: {"main": [[{"node": "Gop", "index": i}]]} for i, x in enumerate("ABC")}
    for p, bao in (
        ({"mode": "combine", "combineBy": "combineByPosition"}, True),
        (
            {"mode": "combine", "combineBy": "combineByPosition", "numberInputs": 3},
            False,
        ),
        ({"mode": "combine"}, True),
        ({"mode": "combine", "combineBy": "combineAll", "numberInputs": 3}, True),
        ({"mode": "combineBySql", "numberInputs": 3}, False),
        ({}, True),
    ):
        nut = [n(x, "set") for x in "ABC"] + [n("Gop", "merge", parameters=p)]
        assert ("Gop:nối 3 nguồn" in mot(*nut, connections=ba)) is bao, p

    for t, bao in (
        ("gmailTrigger", True),
        ("emailReadImap", True),
        ("formTrigger", True),
        ("cron", True),
        ("manualTrigger", False),
        ("executeWorkflowTrigger", False),
        ("errorTrigger", False),
    ):
        assert ("chưa gán luồng xử lý lỗi" in mot(n("A", t))) is bao, t

    khoa = "Bearer " + "b" * 20
    tat = mot(n("Cu", "httpRequest", disabled=True, parameters={"h": khoa}))
    assert "SỬA:Cu:có chuỗi giống khóa (nút đã tắt" in tat
    ghim = mot(n("A", "set"), pinData={"A": [{"json": {"t": khoa}}]})
    assert "SỬA:(dữ liệu ghim)" in ghim and "XEM:(dữ liệu ghim)" in ghim
    assert "b" * 20 not in tat + ghim
    assert mot(n("A", "set"), pinData={}) == ""
    assert "SỬA:(ngoài các nút)" in mot(n("A", "set"), staticData={"t": khoa})
    for k in ("github_pat_" + "a" * 30, "AIza" + "a" * 35, "xapp-1-" + "A" * 12):
        assert "giống khóa" in mot(n("A", "set", parameters={"x": k})), k
    assert mot(n("A", "set", parameters={"x": "=Bearer {{ $json.token }}"})) == ""

    for t, p, bao in (
        ("googleSheets", {"operation": "append"}, True),
        ("googleSheets", {"operation": "appendOrUpdate"}, False),
        ("notion", {"operation": "create"}, True),
        ("postgres", {"operation": "insert"}, True),
        ("postgres", {}, True),
        ("mySql", {"options": {"skipOnConflict": True}}, False),
        ("postgres", {"operation": "upsert"}, False),
        ("postgres", {"query": "INSERT INTO t VALUES ($1)"}, True),
        (
            "postgres",
            {"query": "insert into t values ($1) ON CONFLICT DO NOTHING"},
            False,
        ),
        ("gmail", {"operation": "getAll"}, False),
        ("gmail", {}, True),
    ):
        co = "tự thử lại" in mot(n("A", t, retryOnFail=True, parameters=p))
        assert co is bao, (t, p)

    with (
        tempfile.TemporaryDirectory() as d,
        contextlib.redirect_stdout(io.StringIO()) as chu,
    ):
        hong, bom = Path(d) / "hong.json", Path(d) / "bom.json"
        hong.write_text("{", encoding="utf-8")
        bom.write_text(json.dumps({"nodes": [n("A", "set")]}), encoding="utf-8-sig")
        assert main([str(bom)]) == 0, "tệp có BOM vẫn đọc được"
        assert main([str(hong), str(bom)]) == 2
        for la in ([], None, {"nodes": ["x"]}, {"nodes": {"a": 1}}):
            hong.write_text(json.dumps(la), encoding="utf-8")
            assert main([str(hong)]) == 2, la
    assert chu.getvalue().count("0 điều") == 2, "tệp hỏng không chặn tệp sau"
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
            with open(tep, encoding="utf-8-sig") as f:
                noi_dung = json.load(f)
        except (OSError, ValueError) as e:
            print(f"{tep}: không đọc được ({type(e).__name__})")
            ma = 2
            continue
        # tệp chứa [] cũng phải báo, không được lặng lẽ trả 0
        cac = noi_dung if isinstance(noi_dung, list) and noi_dung else [noi_dung]
        for luong in cac:
            if not isinstance(luong, dict) or not luong.get("nodes"):
                print(f"{tep}: không phải luồng n8n đã xuất, hoặc luồng rỗng")
                ma = 2
                continue
            try:
                kq = soi(luong)
            except (AttributeError, TypeError, KeyError, ValueError) as e:
                print(f"{tep}: sai cấu trúc luồng n8n ({type(e).__name__})")
                ma = 2
                continue
            print(f"{tep} · {luong.get('name', '(không tên)')}: {len(kq)} điều")
            for muc, ten, loi in kq:
                print(f"  {muc}  {ten}: {loi}")
            ma = max(ma, 1 if kq else 0)
    return ma


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
