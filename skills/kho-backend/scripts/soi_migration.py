#!/usr/bin/env python3
"""Soi tệp migration PostgreSQL, chỉ ra lệnh khóa bảng, ghi lại bảng hoặc làm hỏng bản mã cũ.

    python3 soi_migration.py 0042_them_cot.sql
    python3 soi_migration.py --boc-giao-dich migrations/*.sql   # công cụ tự bọc mỗi tệp trong một giao dịch
    python3 soi_migration.py --tu-kiem

LỖI: đừng chạy như vậy trên bảng đang phục vụ. XEM: cần người đọc thêm. Có LỖI thì mã thoát 1.
Đây là phép soi theo mẫu chữ, không thay cho chạy thử trên bản sao dữ liệu cỡ thật.
Không đọc được bên trong khối DO và hàm ($$…$$).
Bảng tạo ngay trong tệp được miễn vì chưa ai dùng; CREATE TABLE IF NOT EXISTS thì không được miễn,
vì bảng có thể đã tồn tại.
"""

import argparse
import re
import sys

COT = r'(?:[\w$]+|"[^"]+")'
TEN = rf"{COT}(?:\.{COT})?"
NGAU_NHIEN = r"gen_random_uuid|uuid_generate_v\d\w*|uuidv[47]|random\s*\(|clock_timestamp|nextval|timeofday"
# Dấu vết của MySQL: gặp là script không soi được, đừng để im lặng thành "sạch".
MYSQL = r"`|\b(?:algorithm|engine)\s*="


def che(sql):
    """Thay chú thích, chuỗi và thân $$…$$ bằng khoảng trắng, giữ nguyên số dòng.

    Riêng giá trị của lock_timeout, statement_timeout được giữ lại (bỏ nháy) để biết '0' là tắt.
    Dòng lệnh của psql (bắt đầu bằng gạch chéo ngược) thành dấu ; để không dính vào câu sau.
    """
    mau = (
        r"--[^\n]*|/\*.*?\*/|\$(\w*)\$.*?\$\1\$"
        r"|(?<![\w$])[eE]'(?:[^'\\]|\\.|'')*'|'(?:[^']|'')*'|\"[^\"]*\"|^[ \t]*\\[^\n]*"
    )

    def thay(m):
        if m[0][0] == '"':
            return m[0]
        if m[0].lstrip(" \t")[0] == "\\":
            return ";"
        truoc = sql[max(0, m.start() - 80) : m.start()]
        if m[0][0] == "'" and re.search(r"_timeout\s*(=|\bto)\s*\Z", truoc, re.I):
            return f" {m[0][1:-1]} "
        return re.sub(r"[^\n]", " ", m[0])

    return re.sub(mau, thay, sql, flags=re.S | re.M)


def tach(sql):
    """Sinh (số dòng, câu lệnh gộp khoảng trắng)."""
    dau = 0
    for m in re.finditer(r";|\Z", sql):
        tho = sql[dau : m.start()]
        if tho.strip():
            dong = sql.count("\n", 0, dau + len(tho) - len(tho.lstrip())) + 1
            yield dong, " ".join(tho.split())
        dau = m.end()


def tach_phay(s):
    """Tách theo dấu phẩy ngoài ngoặc."""
    ra, sau, cau = [], 0, ""
    for c in s:
        sau += (c == "(") - (c == ")")
        if c == "," and sau == 0:
            ra.append(cau.strip())
            cau = ""
        else:
            cau += c
    return ra + [cau.strip()]


def ngoai_ngoac(s):
    """Bỏ mọi thứ trong ngoặc, để WHERE của truy vấn con không bị tính là WHERE của câu ngoài."""
    while (ngan := re.sub(r"\([^()]*\)", " ", s)) != s:
        s = ngan
    return " ".join(s.split())


def chuan(ten):
    """Tên bảng, cột, ràng buộc về một dạng để so."""
    return ten.lower().replace('"', "").removeprefix("public.")


def cot_khac_null(viec):
    """Các cột mà CHECK chứng minh là không NULL; mệnh đề có OR thì không chứng minh được gì."""
    m = re.search(r"\bcheck\s*(\(.*\))", viec, re.I)
    ve = [v.strip("() ") for v in re.split(r"\s+and\s+", m[1], flags=re.I)] if m else []
    khop = [re.fullmatch(rf"({COT}) is not null", v, re.I) for v in ve]
    return {chuan(k[1]) for k in khop} if all(khop) else set()


def soi_doi_kieu(kieu):
    """Soi phần sau chữ TYPE."""
    de = re.match(
        r"(text|varchar|character varying|numeric|decimal)\b(?!\s*(\([^)]*\))?\s*\[)",
        kieu,
        re.I,
    )
    tinh = re.search(r"\busing (.+)$", kieu, re.I)
    giu_nguyen = not tinh or re.fullmatch(
        rf"\(?{COT}\)?(::[\w ]+(\([\d, ]+\))?)?", tinh[1]
    )
    if de and giu_nguyen:
        return (
            "XEM",
            "chỉ an toàn khi varchar nới rộng, varchar sang text, hoặc numeric tăng số chữ số giữ phần lẻ; "
            "từ kiểu khác hay thu hẹp thì ghi lại cả bảng",
        )
    return (
        "LỖI",
        "đổi kiểu ghi lại cả bảng khi khóa đọc lẫn ghi; thêm cột mới, ghi cả hai, chép theo lô",
    )


def soi_alter(viec, bang, kiem):
    """Soi một hành động của ALTER TABLE."""
    viec = re.sub(r"^alter column ", "alter ", viec, flags=re.I)

    def co(mau):
        return re.search(mau, viec, re.I)

    if co(r"^add constraint if not exists"):
        yield (
            "LỖI",
            "PostgreSQL không có ADD CONSTRAINT IF NOT EXISTS; kiểm pg_constraint trong khối DO",
        )
    elif co(r"^add (constraint|check|foreign|unique|primary|exclude)\b"):
        if co(rf"^add (constraint {COT} )?exclude\b"):
            yield (
                "LỖI",
                "EXCLUDE dựng chỉ mục khi khóa bảng và không có đường CONCURRENTLY hay NOT VALID; "
                "cần cửa sổ bảo trì hoặc bảng mới",
            )
        elif co(r"\b(unique|primary key)\b") and not co(r"using index"):
            yield (
                "LỖI",
                "dựng chỉ mục khi đang khóa bảng; tạo UNIQUE INDEX CONCURRENTLY rồi gắn bằng USING INDEX",
            )
        elif co(r"\bprimary key\b"):
            yield (
                "XEM",
                "PRIMARY KEY USING INDEX quét cả bảng khi giữ khóa nếu cột chưa NOT NULL; "
                "đặt NOT NULL trước qua CHECK đã VALIDATE",
            )
        elif co(r"\b(foreign key|check)\b") and not co(r"not valid"):
            yield (
                "LỖI",
                "quét cả bảng khi giữ khóa; thêm NOT VALID, rồi VALIDATE CONSTRAINT ở giao dịch khác",
            )
    elif co(r"^add\b"):
        if co(
            rf"default .*({NGAU_NHIEN})|\b(big|small)?serial\b|generated .* as identity"
        ):
            yield (
                "LỖI",
                "giá trị khác nhau từng dòng nên ghi lại cả bảng; thêm cột trống, đặt DEFAULT, chép theo lô, rồi NOT NULL",
            )
        if co(r"generated always as .*\bstored\b"):
            yield (
                "LỖI",
                "cột sinh sẵn STORED ghi lại cả bảng; dùng chỉ mục biểu thức CONCURRENTLY, "
                "hoặc cột thường có trigger rồi chép theo lô",
            )
        if co(r"\b(unique|primary key)\b|\bcheck\s*\(") or (
            co(r"\breferences\b") and co(r"\bdefault (?!null\b)")
        ):
            yield (
                "LỖI",
                "ràng buộc viết liền cột dựng chỉ mục hoặc quét bảng khi giữ khóa; "
                "thêm cột trước, ràng buộc sau bằng USING INDEX hoặc NOT VALID",
            )
        elif co(r"\bnot null\b") and not co(r"\bdefault\b|\bgenerated\b|serial\b"):
            yield "LỖI", "NOT NULL không có DEFAULT sẽ hỏng ngay khi bảng đã có dòng"
    elif m := co(rf"^alter {COT} (?:set data )?type (.+)"):
        yield soi_doi_kieu(m[1])
    elif m := co(rf"^alter ({COT}) set not null"):
        if not any(
            b == bang and chuan(m[1]) in cot
            for (b, _), (cot, xong) in kiem.items()
            if xong
        ):
            yield (
                "XEM",
                "SET NOT NULL quét cả bảng nếu bảng này chưa có CHECK (cột IS NOT NULL) đã VALIDATE",
            )
    elif co(r"^set (logged|unlogged|tablespace|access method)\b"):
        yield "LỖI", "ghi lại hoặc chép cả bảng khi khóa đọc lẫn ghi"
    elif co(r"^rename\b"):
        yield (
            "LỖI",
            "đổi tên làm hỏng bản mã cũ đang chạy; thêm cái mới, ghi cả hai, bỏ cái cũ ở lần phát hành sau",
        )
    elif co(r"^drop (?!constraint|default|not null|expression|identity)"):
        yield (
            "XEM",
            "bỏ cột: bản mã đang chạy phải hết đọc và ghi cột này từ lần phát hành trước",
        )


def ghi_nho_check(viec, bang, kiem):
    """Theo dõi CHECK (cột IS NOT NULL) nào đã được kiểm trên bảng nào."""
    if m := re.match(rf"drop constraint (?:if exists )?({COT})", viec, re.I):
        kiem.pop((bang, chuan(m[1])), None)
    elif m := re.match(rf"validate constraint ({COT})", viec, re.I):
        if (bang, chuan(m[1])) in kiem:
            kiem[bang, chuan(m[1])][1] = True
    elif re.match(r"add (constraint|check)\b", viec, re.I) and (
        cot := cot_khac_null(viec)
    ):
        m = re.match(rf"add constraint ({COT})", viec, re.I)
        ten = chuan(m[1]) if m else f"({len(kiem)})"
        kiem[bang, ten] = [cot, not re.search(r"not valid", viec, re.I)]


class ThoiHan:
    """Thời hạn đang có hiệu lực: SET theo phiên, SET LOCAL mất khi hết giao dịch."""

    def __init__(self):
        self.phien, self.gd, self.luu = {}, {}, {}

    def dat(self, ten, bat, cuc_bo):
        if cuc_bo:
            self.gd[ten] = bat
        else:
            self.phien[ten] = bat
            self.gd.pop(ten, None)

    def mo(self):
        self.luu = dict(self.phien)

    def dong(self, bo):
        self.phien = dict(self.luu) if bo else self.phien
        self.gd = {}
        self.mo()

    def co(self, ten):
        return self.gd.get(ten, self.phien.get(ten, False))


def soi(sql, boc=False):
    """Trả về danh sách (dòng, mức, thông báo)."""
    ra, moi, kiem, not_valid = [], set(), {}, False
    trong_gd, han, da_bao_cho = boc, ThoiHan(), False
    sql = che(sql)
    if m := re.search(MYSQL, sql, re.I):
        tb = "có cú pháp MySQL; script chỉ soi được PostgreSQL, tệp này CHƯA được soi"
        return [(sql.count("\n", 0, m.start()) + 1, "LỖI", tb)]
    for dong, cau in tach(sql):

        def ghi(muc, tb, vi_tri=dong):
            ra.append((vi_tri, muc, tb))

        thap = cau.lower()
        if re.match(r"(begin|start transaction)\b", thap):
            if not trong_gd:
                trong_gd, not_valid = True, False
                han.mo()
            continue
        if re.match(r"rollback (work |transaction )?to\b", thap):
            continue
        if m := re.match(r"(commit|end|rollback|abort)\b", thap):
            han.dong(bo=m[1] in ("rollback", "abort"))
            chuoi = re.search(r"(?<!no )\bchain\b", thap)
            trong_gd, not_valid = bool(boc or chuoi), False
            continue
        if m := re.match(
            r"set (local |session )?(lock_timeout|statement_timeout) ?(?:=|to\b) ?(.*)",
            thap,
        ):
            cuc_bo = m[1] == "local "
            if cuc_bo and not trong_gd:
                ghi("XEM", "SET LOCAL ngoài giao dịch không có tác dụng; dùng SET")
                continue
            tat = re.fullmatch(r"default|0+(\.0+)? ?[a-z]*", m[3].strip())
            han.dat(m[2], not tat, cuc_bo)
            continue
        if m := re.match(
            r"(?:reset|discard) (all|lock_timeout|statement_timeout)\b", thap
        ):
            for t in ("lock_timeout", "statement_timeout"):
                if m[1] in ("all", t):
                    han.dat(t, False, False)
            continue
        if m := re.match(
            r"create (?:(?:global |local )?temp(?:orary)? |unlogged )?table "
            rf"(if not exists )?({TEN})",
            thap,
        ):
            if m[1]:
                ghi(
                    "XEM",
                    "IF NOT EXISTS: bảng có thể đã tồn tại với cột khác, nên các lệnh sau được soi như trên "
                    "bảng đang phục vụ; bảng chắc chắn mới thì bỏ IF NOT EXISTS",
                )
            else:
                moi.add(chuan(m[2]))
            if " partition of " not in thap:
                continue
        if re.match(r"do\b", thap):
            ghi("XEM", "không soi được bên trong khối DO; tự đọc các lệnh trong đó")
            continue

        # CREATE TABLE … PARTITION OF khóa hết bảng cha nên cũng cần thời hạn chờ.
        bang, viec, can_cho = (
            None,
            [],
            thap.startswith("create ") and (" partition of " in thap),
        )
        ngoai = ngoai_ngoac(thap)
        cung_luc = bool(re.search(r"\bconcurrently\b", thap))
        chi_muc = False
        if m := re.match(
            rf"alter table (?:if exists )?(?:only )?({TEN}) (.*)", cau, re.I
        ):
            bang, viec = chuan(m[1]), tach_phay(m[2])
            can_cho = True
        elif m := re.match(
            rf"create (?:unique )?index (?:concurrently )?(if not exists )?(?:{TEN} )?on (?:only )?({TEN})",
            thap,
        ):
            bang, chi_muc = chuan(m[2]), True
            if cung_luc and m[1]:
                ghi(
                    "XEM",
                    "IF NOT EXISTS vẫn báo thành công khi chỉ mục cũ đang INVALID; kiểm pg_index.indisvalid",
                )
            if not cung_luc and bang not in moi:
                if " on only " in thap:
                    ghi(
                        "XEM",
                        "ON ONLY chỉ nhẹ khi đây là bảng cha chia phân vùng; bảng thường thì chặn ghi suốt lúc dựng",
                    )
                else:
                    ghi("LỖI", "CREATE INDEX chặn ghi suốt lúc dựng; dùng CONCURRENTLY")
        elif re.match(r"drop index\b", thap):
            chi_muc = True
            if not cung_luc:
                ghi(
                    "LỖI",
                    "DROP INDEX khóa cả đọc lẫn ghi trên bảng; dùng CONCURRENTLY",
                )
            ghi("XEM", "xóa index cần người duyệt; xem cả lượt dùng ở bản sao")
        elif m := re.match(
            rf"reindex (?:\([^)]*\) )?(?:index|table|schema|database|system) (?:concurrently )?({TEN})?",
            thap,
        ):
            if m[1] and chuan(m[1]) in moi:
                continue
            chi_muc = True
            if not cung_luc:
                ghi(
                    "LỖI",
                    "REINDEX chặn ghi và gần như mọi truy vấn đọc bảng suốt lúc dựng; dùng CONCURRENTLY",
                )
        elif re.match(r"(vacuum full|vacuum \(.*full|cluster)\b", thap):
            ghi("LỖI", "ghi lại cả bảng khi khóa đọc lẫn ghi")
            can_cho = True
        elif m := re.match(
            r"(?:with (?:(?!\b(?:insert|merge|select)\b).)*?)?\b(?:update|delete from) "
            rf"(?:only )?({TEN})",
            ngoai,
        ):
            if chuan(m[1]) not in moi and not re.search(r"\bwhere\b", ngoai):
                ghi(
                    "LỖI",
                    "sửa cả bảng trong một câu; chia lô nhỏ, mỗi lô một giao dịch",
                )
        elif m := re.match(
            r"(?:drop (?:table|schema|database|materialized view)|truncate(?: table)?)"
            r"(?: if exists)?(?: only)? (.+?)(?: cascade| restrict| (?:restart|continue) identity)*$",
            thap,
        ):
            if all(chuan(t) in moi for t in tach_phay(m[1])):
                continue
            ghi("XEM", "mất dữ liệu, không lùi được bằng migration; cần người duyệt")
            can_cho = True

        if chi_muc and cung_luc:
            if trong_gd:
                ghi("LỖI", "CONCURRENTLY không chạy được trong giao dịch")
            elif han.co("lock_timeout") or han.co("statement_timeout"):
                ghi(
                    "XEM",
                    "CONCURRENTLY chờ mọi giao dịch cũ xong; hết hạn giữa chừng để lại chỉ mục INVALID. "
                    "SET lock_timeout = 0 và SET statement_timeout = 0 trước lệnh này",
                )
            continue
        if bang in moi:
            continue
        # PostgreSQL làm mọi DROP trước các hành động khác trong cùng câu.
        viec.sort(key=lambda v: not v.lower().startswith("drop "))
        for v in viec:
            for muc, tb in soi_alter(v, bang, kiem):
                ghi(muc, tb)
            ghi_nho_check(v, bang, kiem)
            nv = bool(re.search(r"not valid", v, re.I))
            if re.match(r"validate constraint", v, re.I):
                if not_valid and trong_gd or "not valid" in thap:
                    ghi(
                        "LỖI",
                        "VALIDATE cùng giao dịch với NOT VALID: khóa của bước trước giữ tới hết lần quét",
                    )
                elif han.co("statement_timeout"):
                    ghi("XEM", "VALIDATE quét cả bảng; SET statement_timeout = 0 trước")
            not_valid = not_valid or nv
        if (can_cho or chi_muc) and not han.co("lock_timeout") and not da_bao_cho:
            ghi(
                "LỖI",
                "chưa đặt lock_timeout: lệnh nhanh vẫn có thể xếp hàng và chặn mọi truy vấn sau nó",
            )
            da_bao_cho = True  # báo một lần mỗi tệp
    return ra


def tu_kiem():
    """Ca biên: mỗi mẫu xấu phải bị bắt, bản đúng phải im."""
    cho = "SET lock_timeout = '3s';\n"

    def loi(sql, boc=False):
        return [tb for _, muc, tb in soi(sql, boc) if muc == "LỖI"]

    def xem(sql, boc=False):
        return [tb for _, muc, tb in soi(sql, boc) if muc == "XEM"]

    assert "lock_timeout" in loi("ALTER TABLE a ADD COLUMN x text;")[0]
    assert not loi(cho + "ALTER TABLE a ADD COLUMN x timestamptz DEFAULT now();")
    assert (
        "ghi lại" in loi(cho + "ALTER TABLE a ADD x uuid DEFAULT gen_random_uuid();")[0]
    )
    assert "NOT NULL" in loi(cho + "ALTER TABLE a ADD COLUMN x int NOT NULL;")[0]
    assert "CONCURRENTLY" in loi(cho + "CREATE INDEX i ON a (x);")[0]
    assert not soi("CREATE INDEX CONCURRENTLY i ON a (x);")
    assert "giao dịch" in loi("CREATE INDEX CONCURRENTLY i ON a (x);", boc=True)[0]
    assert not loi(cho + "CREATE TABLE b (id int); CREATE INDEX i ON b (id);")
    khoa = "ALTER TABLE a ADD CONSTRAINT f FOREIGN KEY (x, y) REFERENCES b (x, y)"
    assert "NOT VALID" in loi(cho + khoa + ";")[0]
    hai = khoa + " NOT VALID; ALTER TABLE a VALIDATE CONSTRAINT f;"
    assert not loi(cho + hai)
    assert "cùng giao dịch" in loi(cho + "BEGIN;" + hai + "COMMIT;")[0]
    assert "cùng giao dịch" in loi(cho + khoa + " NOT VALID, VALIDATE CONSTRAINT f;")[0]
    assert "đổi tên" in loi(cho + "ALTER TABLE a RENAME COLUMN x TO y;")[0]
    assert "một câu" in loi("UPDATE a SET x = 1;")[0]
    khoi = "-- UPDATE a SET x = 1;\nDO $$ BEGIN UPDATE a SET x = 1; END $$;"
    assert not loi(khoi) and "khối DO" in xem(khoi)[0]
    assert soi("\n\nUPDATE a SET x = 1;")[0][0] == 3
    assert "một câu" in loi(r"SELECT E'it\'s'; UPDATE a SET x = 1;")[0]

    # WHERE của truy vấn con không giới hạn câu ngoài; bảng vừa tạo thì miễn.
    con = "UPDATE a SET x = (SELECT y FROM b WHERE b.id = 1)"
    assert "một câu" in loi(con + ";")[0] and not soi(con + " WHERE a.id = 1;")
    assert "một câu" in loi("WITH m AS (SELECT 1 WHERE true) DELETE FROM a;")[0]
    assert not soi("WITH m AS (SELECT 1) UPDATE a SET x = 1 FROM m WHERE (a.id = 1);")
    chen = "INSERT INTO a SELECT * FROM m ON CONFLICT (id) DO UPDATE SET x = 1;"
    assert not soi("WITH m AS (SELECT 1) " + chen)
    assert not soi("CREATE TABLE b (id int); UPDATE b SET id = 1;")

    # Thứ script không hiểu thì phải nói ra, không được im.
    psql = "\\set ON_ERROR_STOP on\n" + cho + "ALTER TABLE a ALTER x TYPE bigint;"
    assert "đổi kiểu" in loi(psql)[0] and soi(psql)[0][0] == 3
    for my in ("ALTER TABLE `a` ADD x int;", "ALTER TABLE a ADD x int, ALGORITHM=COPY"):
        assert "MySQL" in loi(my)[0], my
    assert not soi("-- `x`\nSELECT '`';")

    # Đổi kiểu: chỉ LỖI khi chắc chắn ghi lại; cột tên "type" không phải đổi kiểu.
    doi = cho + "ALTER TABLE a ALTER COLUMN "
    for kieu in ("bigint", "text[]", "text USING upper(x)", "timestamptz", "char(5)"):
        assert "đổi kiểu" in loi(f"{doi}x TYPE {kieu};")[0], kieu
    assert (
        "đổi kiểu"
        in loi(cho + "ALTER TABLE a ADD z int, ALTER COLUMN x TYPE bigint;")[0]
    )
    for kieu in ("text", "varchar(50)", "numeric(12, 2)", "text USING x::text"):
        assert not loi(f"{doi}x TYPE {kieu};") and xem(f"{doi}x TYPE {kieu};"), kieu
    assert not soi(doi + "type SET DEFAULT 'x';")
    assert "đổi kiểu" in loi(doi + "type SET DATA TYPE bigint;")[0]

    # Thêm cột ghi lại hoặc quét bảng.
    them = cho + "ALTER TABLE a ADD COLUMN "
    sinh = "t tsvector GENERATED ALWAYS AS (to_tsvector('simple', ten)) STORED;"
    assert "STORED" in loi(them + sinh)[0]
    for xau in (
        "x int UNIQUE",
        "x int DEFAULT 1 CHECK (x > 0)",
        "x int PRIMARY KEY",
        "x int DEFAULT 1 REFERENCES b (id)",
    ):
        assert "viết liền cột" in loi(f"{them}{xau};")[0], xau
    assert not soi(them + "x int REFERENCES b (id);")
    assert not soi(them + "unique_code text;")
    assert "ghi lại" in loi(cho + "ALTER TABLE a SET LOGGED;")[0]
    loai = cho + "ALTER TABLE a ADD CONSTRAINT e EXCLUDE USING gist (k WITH &&);"
    assert "EXCLUDE" in loi(loai)[0]

    khoa_chinh = "ALTER TABLE a ADD CONSTRAINT k PRIMARY KEY USING INDEX i;"
    assert "NOT NULL" in xem(cho + khoa_chinh)[0] and not loi(cho + khoa_chinh)
    phan = "CREATE TABLE p1 PARTITION OF p FOR VALUES FROM (1) TO (9);"
    assert "lock_timeout" in loi(phan)[0] and not soi(cho + phan)
    assert not loi(cho + "CREATE INDEX i ON ONLY p (x);")

    # SET LOCAL mất khi hết giao dịch; '0' là tắt.
    sua = "ALTER TABLE a ADD COLUMN x int;"
    trong = f"BEGIN; SET LOCAL lock_timeout = '3s'; {sua}"
    assert not soi(trong + "COMMIT;")
    assert "lock_timeout" in loi(f"{trong} COMMIT; {sua}")[0]
    assert "lock_timeout" in loi(f"SET LOCAL lock_timeout = '3s'; {sua}")[0]
    assert not soi(f"SET LOCAL lock_timeout = '3s'; {sua}", boc=True)
    for tat in ("= '0'", "TO '0ms'", "= 0", "TO DEFAULT"):
        assert "lock_timeout" in loi(f"{cho}SET lock_timeout {tat}; {sua}")[0], tat
    assert "lock_timeout" in loi(f"{cho}RESET ALL; {sua}")[0]
    assert "lock_timeout" in loi(f"BEGIN; {cho} ROLLBACK; {sua}")[0]
    assert not loi(f"BEGIN; {cho} SAVEPOINT s; ROLLBACK TO s; COMMIT; {sua}")

    # CONCURRENTLY thì ngược lại: có thời hạn là để lại chỉ mục hỏng.
    dung = "CREATE INDEX CONCURRENTLY i ON a (x);"
    assert "INVALID" in xem(cho + dung)[0]
    assert "INVALID" in xem("SET statement_timeout = '30s';" + dung)[0]
    assert not soi(f"{cho}SET lock_timeout = 0; {dung}")

    # CHECK chỉ có giá trị khi đã VALIDATE, đúng bảng, chưa bị bỏ, không có OR.
    them_c = "ALTER TABLE a ADD CONSTRAINT c CHECK (x IS NOT NULL) NOT VALID;"
    kiem_c = "ALTER TABLE a VALIDATE CONSTRAINT c;"
    dat = "ALTER TABLE a ALTER COLUMN x SET NOT NULL"
    assert not soi(f"{cho}{them_c}{kiem_c}{dat};")
    for thieu in (
        f"{dat};",
        f"{them_c}{dat};",
        f"{them_c}{kiem_c}{dat.replace('TABLE a', 'TABLE b')};",
        f"{them_c}{kiem_c}{dat}, DROP CONSTRAINT c;",
        f"{them_c.replace('NULL)', 'NULL OR y > 0)')}{kiem_c}{dat};",
    ):
        assert "SET NOT NULL" in xem(cho + thieu)[0], thieu
    assert soi(cho + dat + ";")[0][1] == "XEM"

    # Xóa, dựng lại chỉ mục và xóa lớn.
    assert "DROP INDEX" in loi(cho + "DROP INDEX i;")[0] and xem(cho + "DROP INDEX i;")
    assert not loi("DROP INDEX CONCURRENTLY i;")
    assert "giao dịch" in loi("DROP INDEX CONCURRENTLY i;", boc=True)[0]
    assert "REINDEX" in loi(cho + "REINDEX TABLE a;")[0]
    assert not soi("REINDEX (VERBOSE) TABLE CONCURRENTLY a;")
    xoa = "DROP TABLE a; DROP SCHEMA s CASCADE; DROP DATABASE d; TRUNCATE a, b;"
    assert len(xem(cho + xoa)) == 4
    assert not soi("CREATE TEMP TABLE t (id int); DROP TABLE IF EXISTS t;")

    # IF NOT EXISTS không chứng minh bảng còn mới.
    ine = "CREATE TABLE IF NOT EXISTS a (id int); ALTER TABLE a ALTER x TYPE bigint;"
    assert "đổi kiểu" in loi(cho + ine)[0]
    print("tự kiểm: đạt")


def main():
    """Điểm vào dòng lệnh."""
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    p.add_argument("tep", nargs="*")
    p.add_argument(
        "--boc-giao-dich",
        action="store_true",
        help="công cụ migration tự bọc mỗi tệp trong BEGIN…COMMIT",
    )
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args()
    if a.tu_kiem:
        tu_kiem()
        return 0
    if not a.tep:
        p.error("cần ít nhất một tệp .sql")
    hong = 0
    for t in a.tep:
        try:
            # utf-8-sig: tệp xuất từ Windows có BOM, để nguyên thì câu đầu không khớp mẫu nào
            with open(t, encoding="utf-8-sig") as f:
                sql = f.read()
        except (OSError, UnicodeDecodeError) as e:
            print(f"{t}: không đọc được: {e}", file=sys.stderr)
            return 2
        kq = soi(sql, a.boc_giao_dich)
        for dong, muc, tb in kq:
            print(f"{t}:{dong}: {muc}: {tb}")
            hong += muc == "LỖI"
        if not kq:
            co_lenh = next(tach(che(sql)), None)
            print(
                f"{t}: {'không thấy mẫu nguy hiểm' if co_lenh else 'TỆP RỖNG, không có câu lệnh nào để soi'}"
            )
    return 1 if hong else 0


if __name__ == "__main__":
    raise SystemExit(main())
