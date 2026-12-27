#!/usr/bin/env python3
"""So tệp dịch JSON với bản gốc: kiem_ban_dich.py en.json ru.json --ngon-ngu ru [--kieu icu|i18next]

Bắt: khóa thiếu, thừa, rỗng; biến lệch, kể cả chỉ ở một nhánh; thẻ lệch hoặc thiếu cặp;
ngoặc ICU hỏng; thiếu dạng số nhiều; nhánh mất số đếm; nhãn select bị dịch; chữ chưa NFC;
giống hệt bản gốc. Mã thoát: 0 không có LỖI, 1 có LỖI, 2 không đọc được.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import dataclass, field

# Dạng số theo CLDR, đối chiếu Intl.PluralRules (Node 22, ICU 78). Đuôi "=": dạng chỉ gồm
# đúng một số nên được viết bằng chữ; đuôi "0": gồm 0 và 1; không đuôi: gồm nhiều số.
SO_DEM = {
    "vi ja ko zh th id ms lo km my": "other",
    "en de nl sv da nb no nn fi tr hu el bg gl eu et az ka kk ky uz sq af ur ta te ml mr sw mn ne": "one= other",
    "hi fa bn hy gu pa si am": "one0 other",
    "es it pt-pt ca": "one= many other",
    "fr pt": "one0 many other",
    "ru uk be lt": "one few many other",
    "pl cs sk": "one= few many other",
    "ro": "one= few other",
    "hr sr bs": "one few other",
    "mk is fil": "one other",
    "he": "one= two= other",
    "sl": "one two few other",
    "lv": "zero one other",
    "ar": "zero= one= two= few many other",
    "cy": "zero= one= two= few= many= other",
    "ga mt": "one= two= few many other",
}
# Số thứ tự; tiếng có trong SO_DEM mà vắng ở đây chỉ có "other"
THU_TU = {
    "vi ms lo fr ro hy fil ga": "one= other",
    "en": "one two few other",
    "sv ne hu": "one other",
    "it kk": "many other",
    "hi gu": "one= two few= many= other",
    "bn": "one two few= many= other",
    "mr": "one= two few= other",
    "ca": "one two= few= other",
    "uk be": "few other",
    "mk": "one two many other",
    "az": "one few many other",
    "ka sq": "one= many other",
    "cy": "zero one= two= few many other",
}
# "many" ở các tiếng này chỉ dành cho số triệu tròn hoặc số lẻ thập phân
IT_GAP = {"es", "fr", "it", "pt", "pt-pt", "ca", "cs", "sk", "lt"}
CAC_DANG = ("zero", "one", "two", "few", "many", "other")
DUOI = re.compile(r"^(.+?)(_ordinal)?_(zero|one|two|few|many|other)$")
THE = re.compile(r"<(/?)([A-Za-z0-9][\w.-]*)[^<>]*?(/?)>")
THE_DON = {"br", "hr", "img", "input", "wbr"}
PHAN_TRAM = re.compile(r"%(?:\d+\$)?(?:[sd@]|\.\d+f)")
KHOI_ICU = re.compile(r"(?<!\{)\{\s*[^{},\s]+\s*,\s*(?:plural|select)")


def ma_goc(ngon_ngu: str) -> str:
    """'pt-PT' giữ nguyên vì có luật riêng; còn lại bỏ phần vùng: 'ru-RU' thành 'ru'."""
    ma = ngon_ngu.replace("_", "-").lower()
    return ma if any(ma in k.split() for k in SO_DEM) else ma.split("-")[0]


def cac_dang(ngon_ngu: str, thu_tu: bool = False) -> dict[str, str]:
    """Các dạng ngôn ngữ đó cần, kèm đuôi '=', '0' hoặc rỗng."""
    ma = ma_goc(ngon_ngu)
    bang = THU_TU if thu_tu else SO_DEM
    dong = next((v for k, v in bang.items() if ma in k.split()), "other")
    return {d.rstrip("=0"): d[len(d.rstrip("=0")) :] for d in dong.split()}


def doan_kieu(a: dict[str, str]) -> str:
    """Nhánh ICU mở đầu bằng biến cũng có '{{', nên tìm khối plural, select trước."""
    if any(KHOI_ICU.search(v) for v in a.values()):
        return "icu"
    return "i18next" if any("{{" in v for v in a.values()) else "icu"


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


@dataclass
class Doan:
    """Một mức chữ: cả câu, hoặc một nhánh plural, select."""

    co: set[str] = field(default_factory=set)  # biến và thẻ hiện ngay ở mức này
    khoi: list[tuple[str, str, dict[str, Doan]]] = field(default_factory=list)
    co_so: bool = False  # có dấu # của khối số nhiều bao ngay ngoài
    lech_the: bool = False

    def chac(self) -> set[str]:
        """Thứ luôn hiện, dù rơi vào nhánh nào."""
        ra = set(self.co)
        for _, _, nhanh in self.khoi:
            if nhanh:
                ra |= set.intersection(*(d.chac() for d in nhanh.values()))
        return ra

    def moi(self) -> set[str]:
        """Mọi biến và thẻ, gồm biến điều khiển khối."""
        ra = set(self.co)
        for ten, _, nhanh in self.khoi:
            ra.add(ten)
            ra = ra.union(*(d.moi() for d in nhanh.values()))
        return ra

    def moi_khoi(self) -> list[tuple[str, str, dict[str, Doan]]]:
        """Các khối ở mọi độ sâu."""
        ra = list(self.khoi)
        for _, _, nhanh in self.khoi:
            for d in nhanh.values():
                ra += d.moi_khoi()
        return ra

    def hong_the(self) -> bool:
        return self.lech_the or any(
            d.hong_the() for _, _, n in self.khoi for d in n.values()
        )


def lech_cap(the: list[re.Match[str]]) -> bool:
    """Thẻ mở và thẻ đóng thiếu cặp hoặc sai thứ tự."""
    ngan: list[str] = []
    for m in the:
        if m[3] or m[2].lower() in THE_DON:
            continue
        if not m[1]:
            ngan.append(m[2])
        elif not ngan or ngan.pop() != m[2]:
            return True
    return bool(ngan)


def doc_icu(s: str) -> Doan:
    """Đọc câu ICU. Ném ValueError khi ngoặc hỏng."""

    def den(i: int, dung: str) -> int:
        while i < len(s) and s[i] not in dung:
            i += 1
        if i >= len(s):
            raise ValueError("thiếu ngoặc đóng")
        return i

    def chu(i: int, trong: bool, so_nhieu: bool = False) -> tuple[Doan, int]:
        d, the = Doan(), []
        while i < len(s):
            if s[i] == "'" and s[i + 1 : i + 2] == "'":
                i += 2
            elif s[i] == "'" and (
                s[i + 1 : i + 2] in ("{", "}", "<", ">")
                or (so_nhieu and s[i + 1 : i + 2] == "#")
            ):
                # ICU: nháy đơn đứng trước ký tự cú pháp biến cả đoạn thành chữ thường,
                # tới nháy đơn kế tiếp; hai nháy liền nhau vẫn chỉ là một dấu nháy
                i += 1
                while i < len(s) and not (s[i] == "'" and s[i + 1 : i + 2] != "'"):
                    i += 2 if s[i] == "'" else 1
                i += 1
            elif s[i] == "{":
                i = bien(i + 1, d)
            elif s[i] == "}":
                if not trong:
                    raise ValueError("thừa ngoặc đóng")
                d.lech_the = lech_cap(the)
                return d, i + 1
            elif m := THE.match(s, i):
                the.append(m)
                d.co.add(f"<{m[2]}>")
                i = m.end(2)  # đọc tiếp phần thuộc tính vì có thể chứa biến
            else:
                d.co_so |= so_nhieu and s[i] == "#"
                i += 1
        if trong:
            raise ValueError("thiếu ngoặc đóng")
        d.lech_the = lech_cap(the)
        return d, i

    def bien(i: int, d: Doan) -> int:
        j = den(i, ",}")
        ten = "{" + s[i:j].strip() + "}"
        if s[j] == "}":
            d.co.add(ten)
            return j + 1
        i = den(j + 1, ",}")
        kieu = s[j + 1 : i].strip()
        if s[i] == "}" or kieu not in ("plural", "select", "selectordinal"):
            d.co.add(ten)
            return den(i, "}") + 1
        nhanh: dict[str, Doan] = {}
        i += 1
        while True:
            j = den(i, "{}")
            if s[j] == "}":
                d.khoi.append((ten, kieu, nhanh))
                return j + 1
            nhan = (s[i:j].split() or [""])[-1]
            nhanh[nhan], i = chu(j + 1, True, kieu != "select")

    return chu(0, False)[0]


def dau_vet(s: str, kieu: str) -> set[str]:
    """Những thứ phải còn nguyên sau khi dịch."""
    if kieu == "i18next":
        ten = {"{{" + b + "}}" for b in re.findall(r"\{\{-?\s*([^},\s]+)", s)}
        ten |= {f"$t({b})" for b in re.findall(r"\$t\(([^),]+)", s)}
        ten |= {f"<{m[2]}>" for m in THE.finditer(s)}
    else:
        ten = doc_icu(s).moi()
    return ten | set(PHAN_TRAM.findall(s))


def hong_the(s: str, kieu: str) -> bool:
    return doc_icu(s).hong_the() if kieu == "icu" else lech_cap([*THE.finditer(s)])


def muc_mat_so(dang: dict[str, str], nhan: str, co_nhanh_0: bool) -> str:
    """Nhánh không hiện số đếm: '' là được phép, còn lại là mức báo."""
    if nhan not in dang or dang[nhan] == "=":
        return ""
    return "XEM" if dang[nhan] == "0" and co_nhanh_0 else "LỖI"


def gop_goc(g: Doan) -> dict[tuple[str, str], dict[str, Doan]]:
    """Gộp các khối cùng biến của bản gốc ("{g, select, male {He} …} … {g, select, male {his} …}").

    Nhãn: hợp của mọi khối. Biến bắt buộc: có ở mọi khối mang nhãn đó. Số đếm: đòi khi mức
    chữ nào cũng có ít nhất một khối hiện số (ghi ở co_so của "other").
    """
    kho: dict[tuple[str, str], list[list[dict[str, Doan]]]] = {}

    def di(d: Doan) -> None:
        cung_muc: dict[tuple[str, str], list[dict[str, Doan]]] = {}
        for ten, loai, nhanh in d.khoi:
            cung_muc.setdefault((ten, loai), []).append(nhanh)
            for con in nhanh.values():
                di(con)
        for khoa, ds in cung_muc.items():
            kho.setdefault(khoa, []).append(ds)

    di(g)
    ra: dict[tuple[str, str], dict[str, Doan]] = {}
    for (ten, loai), cac_muc in kho.items():
        tat = [n for ds in cac_muc for n in ds]
        ra[ten, loai] = {
            nhan: Doan(set.intersection(*(n[nhan].chac() for n in tat if nhan in n)))
            for nhan in {x for n in tat for x in n}
        }
        if "other" in ra[ten, loai]:
            ra[ten, loai]["other"].co_so = all(
                any(
                    n["other"].co_so or ten in n["other"].chac()
                    for n in ds
                    if "other" in n
                )
                for ds in cac_muc
            )
    return ra


def soat_nhanh(g: Doan, d: Doan, ngon_ngu: str) -> list[tuple[str, str]]:
    """Đi hết các nhánh của bản dịch, so với nhánh tương ứng ở bản gốc."""
    ra: list[tuple[str, str]] = []
    khoi_goc = gop_goc(g)
    khoi_dich = {(ten, loai) for ten, loai, _ in d.moi_khoi()}
    for ten, loai in khoi_goc:
        if (ten, loai) in khoi_dich or ten not in d.moi():
            continue
        if loai == "select":
            ra.append(("LỖI", f"bỏ khối {{{ten[1:-1]}, select}}, giá trị thô bị in ra"))
        elif len(cac_dang(ngon_ngu, loai == "selectordinal")) > 1:
            ra.append(("LỖI", f"bỏ khối {{{ten[1:-1]}, {loai}}}"))

    def du_so(ten: str, loai: str, nhanh: dict[str, Doan]) -> bool:
        dang = cac_dang(ngon_ngu, loai == "selectordinal")
        return loai != "select" and all(
            con.co_so or ten in con.moi() or not muc_mat_so(dang, nhan, "=0" in nhanh)
            for nhan, con in nhanh.items()
        )

    def di(doan: Doan, co: set[str], can: set[str], duong: str) -> None:
        co = co | doan.chac()
        # Hai khối cùng biến ("{n, plural, one {is} …} {n, plural, one {# file} …}"):
        # một khối đã hiện số ở mọi nhánh cần số thì khối kia được bỏ #.
        co |= {ten for ten, loai, nhanh in doan.khoi if du_so(ten, loai, nhanh)}
        for ten, loai, nhanh in doan.khoi:
            goc = khoi_goc.get((ten, loai), {})
            dang = cac_dang(ngon_ngu, loai == "selectordinal")
            dau = {x for n in nhanh.values() for x in n.moi()}
            for nhan, con in nhanh.items():
                cho = f"{duong}{nhan}"
                nhan_la = (
                    nhan not in goc
                    if loai == "select" and goc
                    else loai != "select"
                    and nhan not in CAC_DANG
                    and not re.fullmatch(r"=\d+", nhan)
                )
                if nhan_la:
                    ra.append(
                        ("LỖI", f"nhánh lạ '{cho}' trong {{{ten[1:-1]}, {loai}}}")
                    )
                chung = goc.get("other") or Doan()
                # Dạng gồm nhiều số ("one" tiếng Nga) phải theo mẫu "other" của bản gốc,
                # vì "one {A file}" tiếng Anh chỉ nói về đúng số 1.
                nhieu_so = loai != "select" and dang.get(nhan) == ""
                mau = chung if nhieu_so else goc.get(nhan) or chung
                co_day = co | ({ten} if con.co_so else set())
                can_day = can & dau
                can_day |= mau.chac() - ({ten} if loai != "select" else set())
                mat = can_day - co_day - con.moi()
                muc = "XEM" if nhan[:1] == "=" and nhan not in goc else "LỖI"
                for x in sorted(mat):
                    ra.append((muc, f"nhánh {cho} mất {x}"))
                if loai != "select" and chung.co_so and ten not in co_day | con.moi():
                    muc = muc_mat_so(dang, nhan, "=0" in nhanh)
                    if muc:
                        ra.append((muc, f"nhánh {cho} mất # (dạng này gồm nhiều số)"))
                di(con, co_day, can_day - mat, f"{cho}/")

    di(d, set(), g.chac(), "")
    return ra


def kiem(
    goc: dict, dich: dict, ngon_ngu: str, kieu: str = ""
) -> list[tuple[str, str, str]]:
    """Trả về danh sách (mức, khóa, lời nhắn)."""
    a, b, ra = trai(goc), trai(dich), []
    kieu = kieu or doan_kieu(a)
    ma = ma_goc(ngon_ngu)
    if not any(ma in k.split() for k in SO_DEM):
        tin = f"chưa có bảng số nhiều cho '{ngon_ngu}', kiểm bằng Intl.PluralRules"
        ra.append(("XEM", "*", tin))

    def thieu_dang(k: str, co: set[str], thu_tu: bool = False) -> None:
        for d in sorted(set(cac_dang(ngon_ngu, thu_tu)) - co):
            muc = "XEM" if d == "many" and ma in IT_GAP and not thu_tu else "LỖI"
            loai = "số thứ tự" if thu_tu else "số nhiều"
            ra.append((muc, k, f"thiếu dạng {loai} '{d}'"))

    mau = dict(a)
    if kieu == "i18next":
        for k in a:
            m = DUOI.match(k)
            if not m or m[3] != "other":
                continue
            nhom, thu_tu = m[1] + (m[2] or ""), bool(m[2])
            if (
                not thu_tu
                and f"{nhom}_one" not in a
                and "{{count}}" not in a[k].replace(" ", "")
            ):
                continue
            co = {d for d in CAC_DANG if f"{nhom}_{d}" in b}
            for d in CAC_DANG:
                mau.pop(f"{nhom}_{d}", None)
            for d in co:
                mau[f"{nhom}_{d}"] = a[k]
            thieu_dang(nhom, co, thu_tu)
            for d in sorted(co - set(cac_dang(ngon_ngu, thu_tu)) - {"zero"}):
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
        mat = vg - vd
        m = DUOI.match(k)
        if kieu == "i18next" and m and "{{count}}" in mat:
            dang = cac_dang(ngon_ngu, bool(m[2]))
            muc = muc_mat_so(dang, m[3], f"{m[1]}{m[2] or ''}_zero" in b)
            if muc != "LỖI":
                mat.discard("{{count}}")
            if muc == "XEM":
                ra.append(("XEM", k, "không hiện số đếm, dạng này gồm cả số lẻ"))
        if mat:
            ra.append(("LỖI", k, "mất " + ", ".join(sorted(mat))))
        if vd - vg:
            ra.append(("LỖI", k, "lạ " + ", ".join(sorted(vd - vg))))
        if hong_the(d, kieu) and not hong_the(g, kieu):
            ra.append(("LỖI", k, "thẻ thiếu cặp hoặc sai thứ tự"))
        if kieu == "icu":
            dd = doc_icu(d)
            ra += [(muc, k, tin) for muc, tin in soat_nhanh(doc_icu(g), dd, ngon_ngu)]
            for ten, loai, nhanh in dd.moi_khoi():
                if "other" not in nhanh:
                    ra.append(("LỖI", k, f"{{{ten[1:-1]}, {loai}}} thiếu nhánh other"))
                elif loai != "select":
                    # "=1" thay được "one" chỉ ở tiếng mà "one" đúng là số 1
                    thu_tu = loai == "selectordinal"
                    dang = cac_dang(ngon_ngu, thu_tu)
                    mot = {"one"} if "=1" in nhanh and dang.get("one") == "=" else set()
                    thieu_dang(k, set(nhanh) | mot, thu_tu)
    return list(dict.fromkeys(ra))


def tu_kiem() -> None:
    """Ca biên của cú pháp và số nhiều."""

    def loi(g: str, d: str, nn: str = "vi", kieu: str = "") -> list[str]:
        return [t for m, _, t in kiem({"a": g}, {"a": d}, nn, kieu) if m == "LỖI"]

    def loi_tep(g: dict, d: dict, nn: str) -> list[str]:
        return [f"{k}: {t}" for m, k, t in kiem(g, d, nn) if m == "LỖI"]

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
    assert len(kiem(g, {"x_other": "{{count}} b"}, "pl")) == 3
    assert kiem({"tab_other": "Other"}, {"tab_other": "Khác"}, "ru", "i18next") == []
    assert kiem({"a": {"b": "x"}}, {}, "vi") == [("LỖI", "a.b", "thiếu khóa")]

    # Một nhánh mở đầu bằng biến không được biến cả tệp thành i18next.
    lan = {
        "a": "{c, plural, one {{name} has #} other {{name} has #}}",
        "b": "Hi {user}",
    }
    assert loi_tep(
        lan, {"a": "{c, plural, other {{name} có #}}", "b": "Chào {ten}"}, "vi"
    ) == ["b: mất {user}", "b: lạ {ten}"]
    assert doan_kieu({"a": "{{count, number}} x"}) == "i18next"

    # Thẻ: thiếu đóng, đảo thứ tự, vắt qua nhánh; <br> và thẻ tự đóng không cần cặp.
    the = "Read <link>terms</link> now"
    assert loi(the, "Đọc <link>điều khoản ngay") == ["thẻ thiếu cặp hoặc sai thứ tự"]
    assert loi(the, "Đọc </link>điều khoản<link>") == ["thẻ thiếu cặp hoặc sai thứ tự"]
    assert loi(the + " {{x}}", "Đọc <link>điều khoản {{x}}") == [
        "thẻ thiếu cặp hoặc sai thứ tự"
    ]
    assert not loi("a<br>b <0/> <b>c</b>", "x<br>y <0/> <b>z</b>")
    assert loi('<a href="{url}">x</a>', "<a>y</a>") == ["mất {url}"]

    # Dạng "one" gồm nhiều số thì phải hiện số; gồm đúng số 1 thì viết chữ được.
    ru = {"x_few": "{{count}} b", "x_many": "{{count}} b", "x_other": "{{count}} b"}
    assert loi_tep(g, {"x_one": "1 товар", **ru}, "ru") == ["x_one: mất {{count}}"]
    assert loi_tep(g, {"x_one": "Un", "x_other": "{{count}} b"}, "fr")
    assert not loi_tep(
        g, {"x_zero": "Rien", "x_one": "Un", "x_other": "{{count}} b"}, "fr"
    )
    assert not kiem(g, {"x_one": "Ein b", "x_other": "{{count}} b"}, "de")
    ru_icu = "{{n, plural, one {{{}}} few {{# a}} many {{# a}} other {{# a}}}}"
    assert len(loi(en, ru_icu.format("1 товар"), "ru")) == 1
    assert not loi(en, ru_icu.format("# товар"), "ru")
    assert not loi(en, "{n, plural, one {eine Datei} other {# Dateien}}", "de")
    chu = "{n, plural, one {A file} other {# files}}"
    assert loi(chu, ru_icu.format("файл"), "ru"), "gốc viết chữ ở one vẫn phải bắt"
    assert not loi(chu, "{n, plural, one {eine Datei} other {# Dateien}}", "de")
    bang_ten = "{n, plural, one {{n} file} other {{n} files}}"
    assert not loi(bang_ten, "{n, plural, other {# tệp}}"), "# và {n} là một"
    assert not loi(bang_ten, "{n, plural, one {eine Datei} other {# Dateien}}", "de")
    assert loi(bang_ten, "{n, plural, other {tệp}}")
    assert loi(en, "{n, plural, other {tệp}}") and loi(en, "{n, plural, other {'#'}}")

    # Bảng ngôn ngữ: có trong bảng thì đòi đủ dạng, ngoài bảng thì phải nói ra.
    assert len(loi_tep(g, {"x_other": "{{count}} b"}, "hr")) == 2
    assert len(loi_tep(g, {"x_other": "{{count}} b"}, "no")) == 1
    assert cac_dang("pt-PT")["one"] == "=" and cac_dang("pt-BR")["one"] == "0"
    assert kiem({"a": "x"}, {"a": "y"}, "zz")[0][:2] == ("XEM", "*")

    # Số thứ tự: tiếng Việt chỉ có one và other.
    tt = {f"p_ordinal_{d}": "{{count}}." for d in ("one", "two", "few", "other")}
    vi = {"p_ordinal_one": "thứ nhất", "p_ordinal_other": "thứ {{count}}"}
    assert not kiem(tt, vi, "vi")
    assert loi_tep(tt, {"p_ordinal_one": "thứ nhất"}, "vi") == [
        "p_ordinal: thiếu dạng số thứ tự 'other'"
    ]

    # Biến mất ở riêng một nhánh; đưa biến ra ngoài khối thì không phải lỗi.
    ten = "{c, plural, one {# of {name}} other {# of {name}}}"
    ba = "{c, plural, one {# a {name}} few {# a {name}} many {# a} other {# a {name}}}"
    assert loi(ten, ba, "ru") == ["nhánh many mất {name}"]
    assert not loi(ten, "{name}: {c, plural, other {# đơn}}")
    assert not loi(ten, "{c, plural, =0 {Chưa có đơn} other {# đơn của {name}}}")
    dua_vao = "{n, plural, =0 {Rỗng} other {{name}: # tệp}}"
    assert kiem({"a": "{name}: " + en}, {"a": dua_vao}, "vi") == [
        ("XEM", "a", "nhánh =0 mất {name}")
    ]
    long = "{a, plural, one {# f in {b, plural, one {# d} other {# d}}} other {# f in {b, plural, one {# d} other {# d}}}}"
    assert not loi(
        long, "{a, plural, other {# tệp trong {b, plural, other {# thư mục}}}}"
    )
    chon = "{g, select, male {He left} other {They left}}"
    assert loi(chon, "{g, select, nam {Anh ấy đi} other {Họ đi}}")
    assert not loi(chon, "{g, select, other {Họ đi}}")
    # Hai khối cùng biến, nhãn khác nhau: nhãn hợp lệ là hợp của cả hai.
    hai_chon = "{g, select, male {He} female {She} other {They}} left {g, select, male {his} other {their}} car"
    assert not loi(hai_chon, hai_chon, "de")
    assert loi(hai_chon, hai_chon.replace("female", "weiblich"), "de")
    khac = "{g, select, a {{n, plural, one {a thing} other {things}}} other {{n, plural, one {# f} other {# f}}}}"
    assert not loi(khac, khac, "de"), "gốc có nhánh vốn không hiện số"
    hai = "{n, plural, one {is} other {are}} {n, plural, one {# file} other {# files}}"
    assert not loi(hai, hai, "de"), "hai khối cùng biến, một khối hiện số"
    assert not loi("{n, plural, one {# f} other {# f}} " + hai, hai, "de")
    assert loi(hai, "{n, plural, other {có}} {n, plural, other {tệp}}")
    assert loi(en, "{n} файлов", "ru") == ["bỏ khối {n, plural}"]
    assert not loi(en, "{n} tệp")

    # Hai nháy liền nhau trong đoạn trích là một dấu nháy.
    assert not loi("x '{isn''t}' {b}", "y '{isn''t}' {b}")
    assert loi("'{a}' {b}", "'{a}' z") == ["mất {b}"]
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
            du_lieu = json.load(f1), json.load(f2)
        if not isinstance(du_lieu[0], (dict, list)) or not trai(du_lieu[0]):
            raise ValueError(f"{ts.goc}: không có chuỗi nào để soát")
        kieu_dung = ts.kieu or doan_kieu(trai(du_lieu[0]))
        ket = kiem(*du_lieu, ts.ngon_ngu, kieu_dung)
    except (OSError, ValueError) as x:
        print(f"không đọc được: {x}")
        sys.exit(2)
    for muc, khoa, tin in sorted(ket):
        print(f"{muc}  {khoa}: {tin}")
    n = sum(m == "LỖI" for m, _, _ in ket)
    print(f"{n} lỗi, {len(ket) - n} chỗ cần xem (soát theo {kieu_dung})")
    sys.exit(int(n > 0))
