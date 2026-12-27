#!/usr/bin/env python3
"""Soi tệp migration PostgreSQL, chỉ ra lệnh khóa bảng, ghi lại bảng hoặc làm hỏng bản mã cũ.

    python3 soi_migration.py 0042_them_cot.sql
    python3 soi_migration.py --boc-giao-dich migrations/*.sql   # công cụ tự bọc mỗi tệp trong một giao dịch
    python3 soi_migration.py --tu-kiem

LỖI: đừng chạy như vậy trên bảng đang phục vụ. XEM: cần người đọc thêm. Có LỖI thì mã thoát 1.
Đây là phép soi theo mẫu chữ, không thay cho chạy thử trên bản sao dữ liệu cỡ thật.
Bảng được tạo ngay trong tệp được miễn, vì còn rỗng.
"""

import argparse
import re
import sys

TEN = r'(?:[\w$]+|"[^"]+")(?:\.(?:[\w$]+|"[^"]+"))?'
NGAU_NHIEN = r"gen_random_uuid|uuid_generate_v\d\w*|uuidv[47]|random\s*\(|clock_timestamp|nextval|timeofday"


def che(sql):
    """Thay chú thích, chuỗi và thân $$…$$ bằng khoảng trắng, giữ nguyên số dòng."""
    mau = r"--[^\n]*|/\*.*?\*/|\$(\w*)\$.*?\$\1\$|'(?:[^']|'')*'"
    return re.sub(mau, lambda m: re.sub(r"[^\n]", " ", m[0]), sql, flags=re.S)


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


def soi_alter(viec, da_kiem):
    """Soi một hành động của ALTER TABLE."""

    def co(mau):
        return re.search(mau, viec, re.I)

    if co(r"^add constraint if not exists"):
        yield (
            "LỖI",
            "PostgreSQL không có ADD CONSTRAINT IF NOT EXISTS; kiểm pg_constraint trong khối DO",
        )
    elif co(r"^add (constraint|check|foreign|unique|primary|exclude)\b"):
        if co(r"\b(unique|primary key)\b") and not co(r"using index"):
            yield (
                "LỖI",
                "dựng chỉ mục khi đang khóa bảng; tạo UNIQUE INDEX CONCURRENTLY rồi gắn bằng USING INDEX",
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
                "giá trị khác nhau từng dòng nên ghi lại cả bảng; thêm cột trống, chép theo lô, rồi đặt DEFAULT",
            )
        elif co(r"not null") and not co(r"default|generated"):
            yield "LỖI", "NOT NULL không có DEFAULT sẽ hỏng ngay khi bảng đã có dòng"
    elif co(r"^alter .*\btype\b"):
        yield (
            "LỖI",
            "đổi kiểu thường ghi lại cả bảng; chỉ nới varchar hoặc đổi sang text là an toàn, còn lại dùng cột mới",
        )
    elif m := co(r'^alter (?:column )?([\w$]+|"[^"]+") set not null'):
        if m[1].lower() not in da_kiem:
            yield (
                "XEM",
                "SET NOT NULL quét cả bảng nếu chưa có CHECK (cột IS NOT NULL) đã VALIDATE",
            )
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


def soi(sql, boc=False):
    """Trả về danh sách (dòng, mức, thông báo)."""
    ra, moi, da_kiem, not_valid = [], set(), set(), False
    trong_gd, co_cho = boc, False
    for dong, cau in tach(che(sql)):

        def ghi(muc, tb, vi_tri=dong):
            ra.append((vi_tri, muc, tb))

        thap = cau.lower()
        if re.match(r"(begin|start transaction)\b", thap):
            trong_gd, not_valid = True, False
            continue
        if re.match(r"(commit|end|rollback)\b", thap):
            trong_gd, not_valid = boc, False
            continue
        if re.match(r"set (local |session )?lock_timeout\b", thap):
            co_cho = not re.search(r"(=|to)\s*(0|default)\b", thap)
            continue
        if m := re.match(
            rf"create (?:unlogged )?table (?:if not exists )?({TEN})", thap
        ):
            moi.add(m[1])
            continue
        bang, viec = None, []
        if m := re.match(
            rf"alter table (?:if exists )?(?:only )?({TEN}) (.*)", cau, re.I
        ):
            bang, viec = m[1].lower(), tach_phay(m[2])
        elif m := re.match(
            rf"create (?:unique )?index (concurrently )?(if not exists )?(?:{TEN} )?on (?:only )?({TEN})",
            thap,
        ):
            bang = m[3]
            if m[1] and m[2]:
                ghi(
                    "XEM",
                    "IF NOT EXISTS vẫn báo thành công khi chỉ mục cũ đang INVALID; kiểm pg_index.indisvalid",
                )
            if m[1] and trong_gd:
                ghi("LỖI", "CONCURRENTLY không chạy được trong giao dịch")
            if not m[1] and bang not in moi:
                ghi("LỖI", "CREATE INDEX chặn ghi suốt lúc dựng; dùng CONCURRENTLY")
            if m[1]:
                continue
        elif re.match(r"(vacuum full|vacuum \(.*full|cluster)\b", thap):
            ghi("LỖI", "ghi lại cả bảng khi khóa đọc lẫn ghi")
        elif re.match(r"(update|delete from)\b", thap) and " where " not in thap:
            ghi("LỖI", "sửa cả bảng trong một câu; chia lô nhỏ, mỗi lô một giao dịch")
        elif re.match(r"(drop table|truncate)\b", thap):
            ghi("XEM", "mất dữ liệu, không lùi được bằng migration; cần người duyệt")
        if bang is None or bang in moi:
            continue
        for v in viec:
            for muc, tb in soi_alter(v, da_kiem):
                ghi(muc, tb)
            if m := re.search(r"check \(\s*\(?([\w$]+) is not null", v, re.I):
                da_kiem.add(m[1].lower())
            if re.match(r"validate constraint", v, re.I) and not_valid and trong_gd:
                ghi(
                    "LỖI",
                    "VALIDATE cùng giao dịch với NOT VALID: khóa của bước trước giữ tới hết lần quét",
                )
            not_valid = not_valid or bool(re.search(r"not valid", v, re.I))
        if not co_cho:
            ghi(
                "LỖI",
                "chưa đặt lock_timeout: lệnh nhanh vẫn có thể xếp hàng và chặn mọi truy vấn sau nó",
            )
            co_cho = True  # báo một lần mỗi tệp
    return ra


def tu_kiem():
    """Ca biên: mỗi mẫu xấu phải bị bắt, bản đúng phải im."""
    cho = "SET lock_timeout = '3s';\n"

    def loi(sql, boc=False):
        return [tb for _, muc, tb in soi(sql, boc) if muc == "LỖI"]

    assert "lock_timeout" in loi("ALTER TABLE a ADD COLUMN x text;")[0]
    assert not loi(cho + "ALTER TABLE a ADD COLUMN x timestamptz DEFAULT now();")
    assert (
        "ghi lại" in loi(cho + "ALTER TABLE a ADD x uuid DEFAULT gen_random_uuid();")[0]
    )
    assert "NOT NULL" in loi(cho + "ALTER TABLE a ADD COLUMN x int NOT NULL;")[0]
    assert "CONCURRENTLY" in loi(cho + "CREATE INDEX i ON a (x);")[0]
    assert not loi("CREATE INDEX CONCURRENTLY i ON a (x);")
    assert "giao dịch" in loi("CREATE INDEX CONCURRENTLY i ON a (x);", boc=True)[0]
    assert not loi(cho + "CREATE TABLE b (id int); CREATE INDEX i ON b (id);")
    khoa = "ALTER TABLE a ADD CONSTRAINT f FOREIGN KEY (x, y) REFERENCES b (x, y)"
    assert "NOT VALID" in loi(cho + khoa + ";")[0]
    hai = khoa + " NOT VALID; ALTER TABLE a VALIDATE CONSTRAINT f;"
    assert not loi(cho + hai)
    assert "cùng giao dịch" in loi(cho + "BEGIN;" + hai + "COMMIT;")[0]
    assert "đổi tên" in loi(cho + "ALTER TABLE a RENAME COLUMN x TO y;")[0]
    assert (
        "đổi kiểu"
        in loi(cho + "ALTER TABLE a ADD z int, ALTER COLUMN x TYPE bigint;")[0]
    )
    assert "một câu" in loi("UPDATE a SET x = 1;")[0]
    assert not loi("-- UPDATE a SET x = 1;\nDO $$ BEGIN UPDATE a SET x = 1; END $$;")
    kiem = "ALTER TABLE a ADD CONSTRAINT c CHECK (x IS NOT NULL) NOT VALID; ALTER TABLE a VALIDATE CONSTRAINT c;"
    assert not soi(cho + kiem + "ALTER TABLE a ALTER COLUMN x SET NOT NULL;")
    assert soi(cho + "ALTER TABLE a ALTER COLUMN x SET NOT NULL;")[0][1] == "XEM"
    assert soi("\n\nUPDATE a SET x = 1;")[0][0] == 3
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
            with open(t, encoding="utf-8") as f:
                kq = soi(f.read(), a.boc_giao_dich)
        except (OSError, UnicodeDecodeError) as e:
            print(f"{t}: không đọc được: {e}", file=sys.stderr)
            return 2
        for dong, muc, tb in kq:
            print(f"{t}:{dong}: {muc}: {tb}")
            hong += muc == "LỖI"
        if not kq:
            print(f"{t}: không thấy mẫu nguy hiểm")
    return 1 if hong else 0


if __name__ == "__main__":
    raise SystemExit(main())
