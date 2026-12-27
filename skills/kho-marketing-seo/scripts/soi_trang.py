"""Soi HTML đã lưu và robots.txt: lỗi lập chỉ mục, canonical, hreflang, JSON-LD, câu cần bằng chứng.

Chạy ngoại tuyến, chỉ dùng thư viện chuẩn, không tải gì về.

    python3 soi_trang.py trang.html=https://vidu.vn/trang [en.html=https://vidu.vn/en/trang] \
        [--robots robots.txt]
    python3 soi_trang.py --tu-kiem

Mã thoát: 0 không có lỗi hay cảnh báo, 1 có, 2 không đọc được đầu vào.
Dòng CHỨNG MINH liệt kê câu khẳng định cần tài liệu, không làm đổi mã thoát.
"""

import argparse
import json
import re
import sys
import unicodedata
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

BOT = (
    ("Googlebot", "Google Search, AI Overviews"),
    ("bingbot", "Bing, Copilot"),
    ("OAI-SearchBot", "tìm kiếm trong ChatGPT"),
    ("Claude-SearchBot", "tìm kiếm trong Claude"),
    ("PerplexityBot", "tìm kiếm Perplexity"),
    ("GPTBot", "huấn luyện, OpenAI"),
    ("ClaudeBot", "huấn luyện, Anthropic"),
    ("Google-Extended", "huấn luyện và grounding Gemini, không phải Search"),
)
BO_QUA = {"script", "style", "noscript", "template", "svg", "head", "title"}
KHOI = {
    "p",
    "div",
    "li",
    "br",
    "h1",
    "h2",
    "h3",
    "h4",
    "td",
    "th",
    "tr",
    "section",
    "button",
    "a",
}
IT_CHU = (
    50  # đề xuất của kho: dưới mức này thì nghi nội dung chỉ có sau khi chạy JavaScript
)
SAI_MA = {
    "vn": "vi",
    "jp": "ja",
    "cn": "zh",
    "kr": "ko",
    "en-uk": "en-GB",
    "vi-vi": "vi-VN",
    "ja-ja": "ja-JP",
}
KHANG_DINH = re.compile(
    r"số\s*(?:1|một)\b(?!\s*(?:trong|của|vài|lần|ít|số))"
    r"|\b(?:tốt|rẻ|nhanh|uy tín|chất lượng|lớn|hiệu quả|an toàn)\s+nhất\b"
    r"|\bduy nhất\b|\bhàng đầu\b|\bcam kết\b"
    r"|\d[\d.,]*\s*(?:\+|%|k\b)"
    r"|\d[\d.,]*\s*(?:khách|người dùng|đánh giá|doanh nghiệp|cửa hàng|học viên)",
    re.IGNORECASE,
)


class Doc(HTMLParser):
    """Gom những phần máy tìm kiếm đọc được khi không chạy JavaScript."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self.h1, self.robots = [], 0, []
        self.canonical, self.hreflang, self.jsonld, self.chu = [], [], [], []
        self.mo_ta = []
        self._bo, self._svg = 0, 0
        self._trong_title = self._trong_ld = False

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "svg":
            self._svg += 1
        if tag == "title" and not self._svg:
            self._trong_title = True
            self.title.append("")
        if tag == "body":
            self._bo = 0
        elif tag in BO_QUA:
            self._bo += 1
        if tag in KHOI:
            self.chu.append("\n")
        if tag == "h1":
            self.h1 += 1
        if tag == "meta":
            ten = a.get("name", "").lower()
            if ten in ("robots", "googlebot"):
                self.robots.append(a.get("content", "").lower())
            if ten == "description":
                self.mo_ta.append(a.get("content", "").strip())
        if tag == "link":
            rel = a.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canonical.append(a.get("href", "").strip())
            if "alternate" in rel and a.get("hreflang"):
                self.hreflang.append((a["hreflang"].strip(), a.get("href", "").strip()))
        if tag == "script" and a.get("type", "").lower() == "application/ld+json":
            self._trong_ld = True
            self.jsonld.append("")

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in ("meta", "link", "br"):
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag == "svg" and self._svg:
            self._svg -= 1
        if tag == "title":
            self._trong_title = False
        if tag == "script":
            self._trong_ld = False
        if tag in BO_QUA and self._bo:
            self._bo -= 1
        if tag in KHOI:
            self.chu.append("\n")

    def handle_data(self, data):
        if self._trong_title:
            self.title[-1] += data
        elif self._trong_ld:
            self.jsonld[-1] += data
        elif not self._bo:
            self.chu.append(data)

    def van_ban(self):
        return unicodedata.normalize("NFC", "".join(self.chu))


def doc_html(noi_dung):
    d = Doc()
    d.feed(noi_dung)
    d.close()
    return d


def chuan_url(url):
    p = urlsplit(url)
    return f"{p.scheme.lower()}://{p.netloc.lower()}{p.path or '/'}" + (
        f"?{p.query}" if p.query else ""
    )


def doc_robots(chu):
    """Trả danh sách nhóm (tập tên bot, danh sách luật) theo RFC 9309."""
    nhom, ten, luat, dang_ten = [], set(), [], False
    for dong in chu.lstrip("\ufeff").splitlines():
        dong = dong.split("#", 1)[0].strip()
        if ":" not in dong:
            continue
        khoa, gia_tri = (x.strip() for x in dong.split(":", 1))
        khoa = khoa.lower()
        if khoa == "user-agent":
            if not dang_ten and ten:
                nhom.append((ten, luat))
                ten, luat = set(), []
            ten.add(gia_tri.lower())
            dang_ten = True
        elif khoa in ("allow", "disallow"):
            dang_ten = False
            if ten and gia_tri:
                luat.append((khoa == "allow", gia_tri))
    if ten:
        nhom.append((ten, luat))
    return nhom


def duoc_vao(nhom, bot, url):
    """Nhóm nêu đích danh thay hẳn nhóm *; luật dài nhất thắng, bằng nhau thì allow."""
    rieng = [g for g in nhom if bot.lower() in g[0]]
    chon = rieng or [g for g in nhom if "*" in g[0]]
    p = urlsplit(url)
    duong = unquote(p.path or "/") + (f"?{p.query}" if p.query else "")
    tot = (-1, True)
    for _, luat in chon:
        for cho, mau in luat:
            mau = unquote(mau)
            cuoi = mau.endswith("$")
            than = ".*".join(re.escape(x) for x in mau.removesuffix("$").split("*"))
            if re.match(than + ("$" if cuoi else ""), duong):
                tot = max(tot, (len(mau), cho))
    return tot[1], bool(rieng)


def gon_so(chu):
    """1.500.000 và 1500000 thành một; 4,8 và 4.8 thành một."""
    chu = re.sub(r"(?<=\d)[.,\s\u00a0](?=\d{3}(?!\d))", "", chu)
    return re.sub(r"(?<=\d),(?=\d)", ".", chu)


def so_trong_ld(nut, duong=""):
    """Lấy các con số mà người đọc phải thấy được trên trang."""
    if isinstance(nut, list):
        for x in nut:
            yield from so_trong_ld(x, duong)
    elif isinstance(nut, dict):
        for k, v in nut.items():
            if k in (
                "ratingValue",
                "reviewCount",
                "ratingCount",
                "price",
            ) and isinstance(v, (str, int, float)):
                yield k, str(v)
            else:
                yield from so_trong_ld(v, k)


def co_so(so, van_ban):
    so = gon_so(so.strip())
    so = re.sub(r"\.0+$", "", so)
    return bool(re.search(rf"(?<![\d.]){re.escape(so)}(?:\.0+)?(?![\d]|\.\d)", van_ban))


def soi(d, url=None, nhom=None):
    """Trả danh sách (mức, lời)."""
    ra = []
    loi = lambda s: ra.append(("LỖI", s))  # noqa: E731
    canh = lambda s: ra.append(("CẢNH BÁO", s))  # noqa: E731
    van_ban = d.van_ban()

    ten = [" ".join(t.split()) for t in d.title]
    if not ten or not ten[0]:
        loi("không có <title>")
    elif len(ten) > 1:
        loi(f"có {len(ten)} thẻ <title>")
    if not d.mo_ta or not d.mo_ta[0]:
        canh("không có meta description")
    if d.h1 == 0:
        canh("không có h1 trong HTML máy chủ trả về")

    cam = any(re.search(r"\b(noindex|none)\b", r) for r in d.robots)
    if cam:
        canh("trang đặt noindex: đúng ý thì bỏ qua, và bỏ trang khỏi sitemap")
    if url and nhom is not None:
        vao, _ = duoc_vao(nhom, "Googlebot", url)
        if not vao and cam:
            loi(
                "robots.txt chặn Googlebot nên noindex không được đọc, trang vẫn có thể hiện"
            )
        elif not vao:
            loi("robots.txt chặn Googlebot")

    if not d.canonical:
        canh("không có canonical")
    elif len(set(d.canonical)) > 1:
        loi(f"nhiều canonical khác nhau: {', '.join(d.canonical)}")
    else:
        c = d.canonical[0]
        if not urlsplit(c).scheme:
            loi(f"canonical không tuyệt đối: {c}")
        elif url and chuan_url(c) not in (
            chuan_url(url),
            chuan_url(url.split("?", 1)[0]),
        ):
            canh(f"canonical trỏ sang trang khác: {c}")

    if d.hreflang:
        for ma, dich in d.hreflang:
            if ma.lower() in SAI_MA:
                loi(f"hreflang sai mã: {ma}, đúng ra {SAI_MA[ma.lower()]}")
            elif ma.lower() != "x-default" and not re.fullmatch(
                r"[a-z]{2,3}(-[a-z]{4})?(-[a-z]{2})?", ma, re.I
            ):
                loi(f"hreflang sai mã: {ma}")
            if not urlsplit(dich).scheme:
                loi(f"hreflang {ma} không tuyệt đối: {dich}")
        if url and chuan_url(url) not in {chuan_url(x) for _, x in d.hreflang}:
            loi("bộ hreflang thiếu chính trang này")

    gon = gon_so(van_ban)
    for i, khoi in enumerate(d.jsonld, 1):
        try:
            du_lieu = json.loads(khoi)
        except ValueError as e:
            loi(f"JSON-LD thứ {i} hỏng: {e}")
            continue
        for khoa, so in so_trong_ld(du_lieu):
            if not co_so(so, gon):
                loi(
                    f"JSON-LD thứ {i} ghi {khoa}={so} nhưng chữ trên trang không có số này"
                )

    so_chu = len(van_ban.split())
    if so_chu < IT_CHU:
        canh(
            f"HTML chỉ có {so_chu} chữ: nội dung có thể chỉ hiện sau khi chạy JavaScript"
        )

    thay = set()
    for doan in ten + d.mo_ta + re.split(r"\n+|(?<=[.!?])\s+", van_ban):
        doan = " ".join(doan.split())
        if doan and doan not in thay and KHANG_DINH.search(doan):
            thay.add(doan)
            ra.append(("CHỨNG MINH", doan[:160]))
    return ra


def doi_chieu(trang):
    """So các trang đưa vào với nhau: title trùng, hreflang không trỏ lại."""
    ra, theo_ten = [], {}
    for ten, (_, d) in trang.items():
        t = " ".join(d.title[0].split()) if d.title else ""
        if t:
            theo_ten.setdefault(t.casefold(), []).append(ten)
    for ds in theo_ten.values():
        if len(ds) > 1:
            ra.append(("CẢNH BÁO", f"trùng title: {', '.join(ds)}"))
    theo_url = {chuan_url(u): (ten, d) for ten, (u, d) in trang.items() if u}
    for u, (ten, d) in theo_url.items():
        for ma, dich in d.hreflang:
            kia = theo_url.get(chuan_url(dich)) if urlsplit(dich).scheme else None
            if (
                kia
                and kia[0] != ten
                and u not in {chuan_url(x) for _, x in kia[1].hreflang}
            ):
                ra.append(
                    ("LỖI", f"{ten} trỏ {ma} sang {kia[0]} nhưng không được trỏ lại")
                )
    return ra


def tu_kiem():
    dai = "<p>" + "chữ " * 60 + "</p>"
    dau = (
        "<html><head><title>Sửa máy lạnh</title><meta name=description content='Mô tả'>"
    )

    def loi(html, url=None, robots=None):
        return [s for m, s in soi(doc_html(html), url, robots) if m == "LỖI"]

    u = "https://vidu.vn/a"
    sach = (
        dau
        + f"<link rel=canonical href='{u}'></head><body><svg><title>x</title></svg><h1>A</h1>{dai}"
    )
    assert soi(doc_html(sach), u, doc_robots("")) == []  # title trong svg không bị tính
    assert soi(doc_html(sach), u + "?utm_source=x", []) == []
    assert loi(sach.replace(u, "/a"), u) == ["canonical không tuyệt đối: /a"]
    assert loi("<body>" + dai) == ["không có <title>"]

    chan = doc_robots("User-agent: *\nDisallow: /a\n")
    kin = sach.replace("</head>", "<meta name=robots content='NoIndex, follow'></head>")
    assert "noindex không được đọc" in loi(kin, u, chan)[0]
    assert loi(kin, u, []) == []

    r = doc_robots(
        "User-agent: *\nDisallow: /rieng/\n\n"
        "User-agent: GPTBot\nUser-agent: OAI-SearchBot\nDisallow: /blog\nAllow: /blog/mo$\n"
        "User-agent: PerplexityBot\nDisallow:\n"
    )
    goc = "https://vidu.vn"
    assert duoc_vao(r, "Googlebot", goc + "/rieng/x") == (False, False)
    # nhóm đích danh thay hẳn nhóm *: OAI-SearchBot lại vào được /rieng/
    assert duoc_vao(r, "OAI-SearchBot", goc + "/rieng/x") == (True, True)
    assert duoc_vao(r, "gptbot", goc + "/blog/khac")[0] is False
    assert duoc_vao(r, "GPTBot", goc + "/blog/mo")[0] is True
    assert duoc_vao(r, "GPTBot", goc + "/blog/mo?x=1")[0] is False
    assert duoc_vao(r, "PerplexityBot", goc + "/rieng/x")[0] is True
    assert duoc_vao([], "Googlebot", goc)[0] is True
    bang = doc_robots("User-agent: *\nDisallow: /*.pdf\nAllow: /tai/*.pdf\n")
    assert duoc_vao(bang, "bingbot", goc + "/tai/a.pdf")[0] is True
    assert duoc_vao(bang, "bingbot", goc + "/a.pdf")[0] is False

    def ld(js, chu):
        return loi(
            sach + f"<script type='application/ld+json'>{js}</script><p>{chu}</p>", u
        )

    assert ld('{"offers":{"price":"1500000"}}', "Giá 1.500.000 đ") == []
    assert ld('{"offers":{"price":1500000.00}}', "Giá 1 500 000 đ") == []
    assert ld('{"aggregateRating":{"ratingValue":4.8}}', "4,8 trên 5") == []
    assert "reviewCount=312" in ld('{"aggregateRating":{"reviewCount":312}}', "hay")[0]
    assert ld('{"offers":{"price":50}}', "150 và 500")  # không khớp nửa số
    assert "hỏng" in ld("{sai", "")[0]

    en = "https://vidu.vn/en/a"
    hai = f"<link rel=alternate hreflang=vi href='{u}'><link rel=alternate hreflang=en href='{en}'>"
    vi = doc_html(sach.replace("</head>", hai + "</head>"))
    ta = doc_html(sach.replace(u, en))
    assert not [s for m, s in soi(vi, u) if m == "LỖI"]
    kq = doi_chieu({"vi": (u, vi), "en": (en, ta)})
    assert [m for m, _ in kq] == ["CẢNH BÁO", "LỖI"]
    sai = doc_html(
        sach.replace("</head>", f"<link rel=alternate hreflang=vn href='{u}'></head>")
    )
    assert "đúng ra vi" in [s for m, s in soi(sai, u) if m == "LỖI"][0]

    cau = soi(
        doc_html(
            sach
            + "<p>Uy tín nhất Hà Nội.</p><p>Hơn 10.000 khách tin dùng</p><p>ít nhất hai buổi</p>"
        )
    )
    assert [s for m, s in cau if m == "CHỨNG MINH"] == [
        "Uy tín nhất Hà Nội.",
        "Hơn 10.000 khách tin dùng",
    ]
    assert any(
        "JavaScript" in s for _, s in soi(doc_html(dau + "<body><div id=root></div>"))
    )
    print("tự kiểm: đạt")


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("trang", nargs="*", help="tệp.html hoặc tệp.html=https://url-thật")
    p.add_argument("--robots", help="tệp robots.txt đã lưu")
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args()
    if a.tu_kiem:
        tu_kiem()
        return 0
    if not a.trang:
        p.error("cần ít nhất một tệp HTML")
    trang = {}
    try:
        nhom = doc_robots(Path(a.robots).read_text("utf-8")) if a.robots else None
        for muc in a.trang:
            tep, _, url = muc.partition("=")
            if url and not urlsplit(url).scheme:
                raise ValueError(f"URL phải tuyệt đối: {url}")
            trang[tep] = (url or None, doc_html(Path(tep).read_text("utf-8")))
    except (OSError, ValueError) as e:
        print(f"không đọc được: {e}", file=sys.stderr)
        return 2
    xau = False
    for tep, (url, d) in trang.items():
        print(
            f"== {tep} {url or '(không có URL: bỏ qua kiểm canonical, robots, hreflang)'}"
        )
        for muc, loi in soi(d, url, nhom):
            print(f"{muc}: {loi}")
            xau = xau or muc != "CHỨNG MINH"
        if url and nhom is not None:
            for bot, viec in BOT:
                vao, rieng = duoc_vao(nhom, bot, url)
                print(
                    f"  {'cho' if vao else 'CHẶN':5}{bot:18}{viec}; "
                    f"theo nhóm {'riêng' if rieng else '*'}"
                )
    for muc, loi in doi_chieu(trang):
        print(f"{muc}: {loi}")
        xau = True
    return 1 if xau else 0


if __name__ == "__main__":
    sys.exit(main())
