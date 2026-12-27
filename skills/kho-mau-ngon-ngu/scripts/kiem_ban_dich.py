#!/usr/bin/env python3
"""So tệp dịch JSON với bản gốc: kiem_ban_dich.py en.json ru.json --ngon-ngu ru [--kieu icu|i18next]

Bắt: khóa thiếu, thừa, rỗng; biến và thẻ lệch; ngoặc ICU hỏng; thiếu dạng số nhiều;
chữ chưa NFC; giống hệt bản gốc. Mã thoát: 0 không có LỖI, 1 có LỖI, 2 không đọc được.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata

# Dạng số đếm theo CLDR (Intl.PluralRules, ICU 78). Ngôn ngữ ngoài bảng: chỉ đòi "other".
DANG = {
    "vi ja ko zh th id ms lo km": "other",
    "en de nl sv da nb fi tr hu el bg hi": "one other",
    "es fr it pt ca": "one many other",
    "ru uk pl lt": "one few many other",
    "cs sk": "one few many other",
    "ro": "one few other",
    "he": "one two other",
    "sl": "one two few other",
    "lv": "zero one other",
    "ar": "zero one two few many other",
}
# "many" ở các tiếng này chỉ dành cho số triệu tròn hoặc số lẻ thập phân
IT_GAP = set("es fr it pt ca cs sk lt".split())
DUOI = re.compile(r"^(.+)_(zero|one|two|few|many|other)$")
THE = re.compile(r"</?([A-Za-z0-9][\w.-]*)[^<>]*>")
PHAN_TRAM = re.compile(r"%(?:\d+\$)?(?:[sd@]|\.\d+f)")


def cac_dang(ngon_ngu: str) -> set[str]:
    """Các dạng số nhiều ngôn ngữ đó cần."""
    goc = re.split("[-_]", ngon_ngu)[0].lower()
    return next(
        (set(v.split()) for k, v in DANG.items() if goc in k.split()), {"other"}
    )


def trai(o: object, truoc: str = "") -> dict[str, str]:
    """Trải JSON lồng nhau thành khóa chấm; nhận cả dạng {id: {defaultMessage}}."""
    if isinstance(o, dict) and isinstance(o.get("defaultMessage"), str):
        return {truoc: o["defaultMessage"]}
    if isinstance(o, (dict, list)):
        cap = o.items() if isinstance(o, dict) else enumerate(o)
        ra: dict[str, str] = {}
        for k, v in cap:
            ra.update(trai(v, f"{truoc}.{k}" if truoc else str(k)))
        return ra
    return {truoc: "" if o is None else str(o)}


def doc_icu(s: str) -> tuple[set[str], list[tuple[str, str, set[str]]]]:
    """Tên biến và các khối plural, select. Ném ValueError khi ngoặc hỏng."""
    ten: set[str] = set()
    khoi: list[tuple[str, str, set[str]]] = []

    def den(i: int, dung: str) -> int:
        while i < len(s) and s[i] not in dung:
            i += 1
        if i >= len(s):
            raise ValueError("thiếu ngoặc đóng")
        return i

    def chu(i: int, trong: bool) -> int:
        while i < len(s):
            if s[i] == "'" and s[i + 1 : i + 2] == "'":
                i += 2
            elif s[i] == "'" and s[i + 1 : i + 2] in ("{", "}"):
                # ICU: nháy đơn đứng trước ngoặc biến cả đoạn thành chữ thường
                j = s.find("'", i + 1)
                i = len(s) if j < 0 else j + 1
            elif s[i] == "{":
                i = bien(i + 1)
            elif s[i] == "}":
                if trong:
                    return i + 1
                raise ValueError("thừa ngoặc đóng")
            else:
                i += 1
        if trong:
            raise ValueError("thiếu ngoặc đóng")
        return i

    def bien(i: int) -> int:
        j = den(i, ",}")
        t = s[i:j].strip()
        ten.add(t)
        if s[j] == "}":
            return j + 1
        i = den(j + 1, ",}")
        kieu = s[j + 1 : i].strip()
        if s[i] == "}":
            return i + 1
        if kieu not in ("plural", "select", "selectordinal"):
            return den(i, "}") + 1
        nhanh: set[str] = set()
        i += 1
        while True:
            j = den(i, "{}")
            if s[j] == "}":
                khoi.append((t, kieu, nhanh))
                return j + 1
            nhanh.add(s[i:j].split()[-1] if s[i:j].split() else "")
            i = chu(j + 1, True)

    chu(0, False)
    return ten, khoi


def dau_vet(s: str, kieu: str) -> set[str]:
    """Những thứ phải còn nguyên sau khi dịch."""
    if kieu == "i18next":
        ten = {"{{" + b + "}}" for b in re.findall(r"\{\{-?\s*([^},\s]+)", s)}
        ten |= {f"$t({b})" for b in re.findall(r"\$t\(([^),]+)", s)}
    else:
        ten = {"{" + b + "}" for b in doc_icu(s)[0]}
    return ten | {f"<{t}>" for t in THE.findall(s)} | set(PHAN_TRAM.findall(s))


def kiem(
    goc: dict, dich: dict, ngon_ngu: str, kieu: str = ""
) -> list[tuple[str, str, str]]:
    """Trả về danh sách (mức, khóa, lời nhắn)."""
    a, b, ra = trai(goc), trai(dich), []
    kieu = kieu or ("i18next" if any("{{" in v for v in a.values()) else "icu")
    can = cac_dang(ngon_ngu)
    it_gap = {"many"} if re.split("[-_]", ngon_ngu)[0].lower() in IT_GAP else set()

    def thieu_dang(k: str, co: set[str]) -> None:
        for d in sorted(can - co):
            ra.append(
                ("XEM" if d in it_gap else "LỖI", k, f"thiếu dạng số nhiều '{d}'")
            )

    mau = dict(a)
    if kieu == "i18next":
        for k in a:
            m = DUOI.match(k)
            if not m or m[2] != "other" or "_ordinal" in k:
                continue
            nhom = m[1]
            if f"{nhom}_one" not in a and "{{count}}" not in a[k].replace(" ", ""):
                continue
            co = {
                d
                for d in ("zero", "one", "two", "few", "many", "other")
                if f"{nhom}_{d}" in b
            }
            for d in ("zero", "one", "two", "few", "many", "other"):
                mau.pop(f"{nhom}_{d}", None)
            for d in co:
                mau[f"{nhom}_{d}"] = a[k]
            thieu_dang(nhom, co)
            for d in sorted(co - can - {"zero"}):
                ra.append(
                    ("XEM", f"{nhom}_{d}", f"ngôn ngữ '{ngon_ngu}' không dùng dạng này")
                )

    ra += [("LỖI", k, "thiếu khóa") for k in mau if k not in b]
    ra += [("XEM", k, "khóa không có ở bản gốc") for k in b if k not in mau]
    for k, g in mau.items():
        if k not in b:
            continue
        d = b[k]
        if not d.strip():
            if g.strip():
                ra.append(("LỖI", k, "bản dịch rỗng"))
            continue
        if unicodedata.normalize("NFC", d) != d:
            ra.append(("LỖI", k, "chưa chuẩn hóa NFC"))
        if d == g and re.search(r"[^\W\d_]{4,}\s+[^\W\d_]{2,}", THE.sub("", g)):
            ra.append(("XEM", k, "giống hệt bản gốc, có thể chưa dịch"))
        try:
            vg = dau_vet(g, kieu)
        except ValueError as x:
            ra.append(("LỖI", k, f"bản GỐC hỏng cú pháp: {x}"))
            continue
        try:
            vd = dau_vet(d, kieu)
        except ValueError as x:
            ra.append(("LỖI", k, f"cú pháp ICU hỏng: {x}"))
            continue
        m = DUOI.match(k)
        bo = (
            {"{{count}}"}
            if kieu == "i18next" and m and m[2] in ("zero", "one", "two")
            else set()
        )
        if vg - vd - bo:
            ra.append(("LỖI", k, "mất " + ", ".join(sorted(vg - vd - bo))))
        if vd - vg:
            ra.append(("LỖI", k, "lạ " + ", ".join(sorted(vd - vg))))
        if kieu == "icu":
            for ten, loai, nhanh in doc_icu(d)[1]:
                if "other" not in nhanh:
                    ra.append(("LỖI", k, f"{{{ten}, {loai}}} thiếu nhánh other"))
                elif loai == "plural":
                    # "=1" thay được "one" chỉ ở tiếng mà "one" đúng là số 1
                    mot = (
                        {"one"} if "=1" in nhanh and can == {"one", "other"} else set()
                    )
                    thieu_dang(k, nhanh | mot)
    return ra


def tu_kiem() -> None:
    """Ca biên của cú pháp và số nhiều."""

    def loi(g: str, d: str, nn: str = "vi", kieu: str = "") -> list[str]:
        return [t for m, _, t in kiem({"a": g}, {"a": d}, nn, kieu) if m == "LỖI"]

    en = "{n, plural, one {# file} other {# files}}"
    assert not loi("Hi {name}", "Chào {name}")
    assert loi("Hi {name}", "Chào {ten}") == ["mất {name}", "lạ {ten}"]
    assert not loi(en, "{n, plural, other {# tệp}}"), "tiếng Việt một dạng"
    assert len(loi(en, "{n, plural, one {# файл} other {# файлов}}", "ru")) == 2
    assert loi(en, "{n, plural, one {# tệp}}") == ["{n, plural} thiếu nhánh other"]
    assert not loi(en, "{n, plural, =1 {# Datei} other {# Dateien}}", "de")
    assert loi(en, "{n, plural, =1 {# f} other {# f}}", "fr"), (
        "tiếng Pháp: 0 cũng là one"
    )
    assert "hỏng" in loi(en, "{n, plural, other {# tệp}")[0]
    assert loi("Of {name}", "L'{name}", "fr") == ["mất {name}"], (
        "nháy đơn nuốt biến ở ICU"
    )
    assert not loi("Of {{name}}", "L'{{name}}", "fr")
    assert loi("<b>Save</b>", "Lưu") == ["mất <b>"]
    assert loi("Save", unicodedata.normalize("NFD", "Lưu lại")) == [
        "chưa chuẩn hóa NFC"
    ]
    assert loi("Save", "") == ["bản dịch rỗng"]
    g = {"x_one": "{{count}} item", "x_other": "{{count}} items"}
    assert not kiem(g, {"x_other": "{{count}} món"}, "vi")
    assert not [
        r
        for r in kiem(g, {"x_one": "Un", "x_other": "{{count}} b"}, "fr")
        if r[0] == "LỖI"
    ]
    assert len(kiem(g, {"x_other": "{{count}} b"}, "pl")) == 3
    assert kiem({"tab_other": "Other"}, {"tab_other": "Khác"}, "ru", "i18next") == []
    assert kiem({"a": {"b": "x"}}, {}, "vi") == [("LỖI", "a.b", "thiếu khóa")]
    print("tự kiểm: đạt")


if __name__ == "__main__":
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawTextHelpFormatter
    )
    p.add_argument("goc", nargs="?")
    p.add_argument("dich", nargs="?")
    p.add_argument("--ngon-ngu", default="vi")
    p.add_argument("--kieu", choices=["icu", "i18next"], default="")
    p.add_argument("--tu-kiem", action="store_true")
    ts = p.parse_args()
    if ts.tu_kiem:
        tu_kiem()
        sys.exit(0)
    if not ts.dich:
        p.error("cần hai tệp: bản gốc và bản dịch")
    try:
        with (
            open(ts.goc, encoding="utf-8-sig") as f1,
            open(ts.dich, encoding="utf-8-sig") as f2,
        ):
            ket = kiem(json.load(f1), json.load(f2), ts.ngon_ngu, ts.kieu)
    except (OSError, ValueError) as x:
        print(f"không đọc được: {x}")
        sys.exit(2)
    for muc, khoa, tin in sorted(ket):
        print(f"{muc}  {khoa}: {tin}")
    n = sum(m == "LỖI" for m, _, _ in ket)
    print(f"{n} lỗi, {len(ket) - n} chỗ cần xem")
    sys.exit(int(n > 0))
