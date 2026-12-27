#!/usr/bin/env python3
"""Soi diff tìm các cách làm cổng xanh mà không sửa mã: tắt test, nới ngưỡng, bịt cảnh báo.

Dùng, từ gốc repo:
  python3 soi_diff.py --goc origin/main     so cây làm việc (kể cả tệp chưa add) với điểm rẽ nhánh
  python3 soi_diff.py --tep thay-doi.diff   đọc một tệp diff có sẵn
  python3 soi_diff.py --tu-kiem

Mã thoát: 0 không thấy gì, 1 có chỗ cần người đọc, 2 không chạy được (không phải là sạch).
Chỉ in luật và vị trí, không in nội dung dòng. Không thấy gì không có nghĩa là diff đúng.
"""

import argparse
import re
import subprocess
import sys

LA_TEST = re.compile(
    r"(^|/)(tests?|specs?|__tests__|e2e)/|(^|/)test_|[._-](test|spec)s?\.\w+$|Tests?\.\w+$"
)
LA_TAI_LIEU = re.compile(r"\.(md|mdx|rst|txt|adoc)$", re.I)
LA_CONG = re.compile(
    r"^\.github/workflows/|(^|/)(\.gitlab-ci\.yml|\.pre-commit-config\.yaml|lefthook\.ya?ml"
    r"|\.?eslintrc[^/]*|eslint\.config\.\w+|tsconfig[^/]*\.json|biome\.jsonc?"
    r"|\.(eslint|semgrep|trivy|gitleaks|stylelint)ignore)$|(^|/)\.husky/"
)
DONG_THEM = [
    (
        "tat-test",
        re.compile(
            r"\b(it|test|describe|context|suite)(\.\w+)*\.(skip|only|todo|fixme)\b|\b(xit|xtest|xdescribe|fit|fdescribe)\("
            r"|pytest\.mark\.(skip|xfail)|pytest\.skip\(|unittest\.skip|\bt\.Skip(f|Now)?\(|#\[ignore|@(Disabled|Ignore)\b"
        ),
    ),
    (
        "bit-canh-bao",
        re.compile(
            r"@ts-(ignore|nocheck|expect-error)|eslint-disable|biome-ignore|#\s*noqa|type:\s*ignore|pylint:\s*disable"
            r"|(istanbul|c8|v8) ignore|pragma:\s*no cover|nosemgrep|#\s*nosec|gitleaks:allow|NOLINT|nolint:"
            r"|@SuppressWarnings|#\[allow\(|shellcheck disable|rubocop:disable|Stryker disable"
        ),
    ),
    (
        "nuot-loi",
        re.compile(
            r"catch\s*(\([^)]*\))?\s*\{\s*\}|except[^:]*:\s*pass\b|\|\|\s*true\b|continue-on-error:\s*true|--no-verify|set \+e\b"
        ),
    ),
    (
        "lam-do",
        re.compile(
            r"\b(TODO|FIXME)\b|NotImplementedError|[Nn]ot implemented|\b(todo|unimplemented)!\("
        ),
    ),
]
KHANG_DINH = re.compile(r"\b(assert\w*|expect|should|require\.\w+)\b")
KHOA_GIAM = r"threshold\w*|coverage\w*|fail[_-]under|branches|functions|lines|statements|min[_-]?score"
KHOA_TANG = r"max[_-]?warnings|max[_-]?complexity|budget\w*|retries"
NGUONG = re.compile(
    rf"\b({KHOA_GIAM}|{KHOA_TANG})\b['\"]?\s*[:= ]\s*(\d+(?:\.\d+)?)", re.I
)
DAU_DOAN = re.compile(r"^@@ -\d+(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")


def doc_diff(text):
    """Trả danh sách tệp: {ten, xoa_tep, them: [(dòng, chữ)], bot: [chữ]}. Đếm dòng theo đầu đoạn."""
    ds, tep, con_bot, con_them, so = [], None, 0, 0, 0
    for d in text.splitlines():
        if con_bot > 0 or con_them > 0:
            if d.startswith("+"):
                tep["them"].append((so, d[1:]))
                so, con_them = so + 1, con_them - 1
            elif d.startswith("-"):
                tep["bot"].append(d[1:])
                con_bot -= 1
            elif not d.startswith("\\"):
                so, con_bot, con_them = so + 1, con_bot - 1, con_them - 1
            continue
        if d.startswith("diff --git "):
            tep = None
        elif d.startswith("--- "):
            tep = {"ten": ten_tep(d[4:]), "xoa_tep": False, "them": [], "bot": []}
            ds.append(tep)
        elif d.startswith("+++ ") and tep is not None:
            moi = ten_tep(d[4:])
            tep["xoa_tep"] = moi == "/dev/null"
            tep["ten"] = tep["ten"] if tep["xoa_tep"] else moi
        else:
            m = DAU_DOAN.match(d)
            if m:
                if tep is None:
                    raise ValueError("diff thiếu dòng --- / +++ trước @@")
                con_bot = int(m[1]) if m[1] is not None else 1
                so = int(m[2])
                con_them = int(m[3]) if m[3] is not None else 1
    if con_bot > 0 or con_them > 0:
        raise ValueError("diff bị cắt cụt giữa đoạn")
    return ds


def ten_tep(s):
    s = s.split("\t")[0].strip().strip('"')
    return s[2:] if s[:2] in ("a/", "b/") else s


def nguong_cua(cac_dong):
    ra = {}
    for d in cac_dong:
        for khoa, so in NGUONG.findall(d):
            ra.setdefault(khoa.lower(), []).append(float(so))
    return ra


def soi(text):
    ra = []
    for t in doc_diff(text):
        ten = t["ten"]
        if LA_TAI_LIEU.search(ten):
            continue
        la_test = bool(LA_TEST.search(ten))
        if t["xoa_tep"]:
            if la_test:
                ra.append(("xoa-tep-test", ten, 0))
            continue
        if LA_CONG.search(ten):
            ra.append(("sua-cong", ten, 0))
        truoc = ""
        for so, chu in t["them"]:
            for luat, mau in DONG_THEM:
                if mau.search(chu):
                    ra.append((luat, ten, so))
            if chu.strip() == "pass" and re.match(r"\s*except\b.*:\s*$", truoc):
                ra.append(("nuot-loi", ten, so))
            truoc = chu
        if la_test:
            bot = sum(1 for d in t["bot"] if KHANG_DINH.search(d))
            them = sum(1 for _, d in t["them"] if KHANG_DINH.search(d))
            if bot > them:
                ra.append((f"bot-khang-dinh ({bot} xuống {them})", ten, 0))
        cu, moi = nguong_cua(t["bot"]), nguong_cua(d for _, d in t["them"])
        for khoa in sorted(cu.keys() & moi.keys()):
            tang = re.fullmatch(KHOA_TANG, khoa, re.I)
            noi = (
                max(moi[khoa]) > max(cu[khoa])
                if tang
                else min(moi[khoa]) < min(cu[khoa])
            )
            if noi:
                ra.append((f"noi-nguong ({khoa})", ten, 0))
    return ra


def git(*a):
    kq = subprocess.run(
        ["git", "-c", "core.quotepath=off", *a],
        capture_output=True,
        text=True,
        errors="replace",
    )
    if kq.returncode:
        raise RuntimeError(kq.stderr.strip() or f"git {a[0]} lỗi")
    return kq.stdout


def lay_diff(goc):
    re_nhanh = git("merge-base", goc, "HEAD").strip()
    phan = [git("diff", "--no-ext-diff", "--no-color", "--no-renames", "-U0", re_nhanh)]
    for ten in git("ls-files", "--others", "--exclude-standard", "-z").split("\0"):
        if not ten:
            continue
        try:
            with open(ten, encoding="utf-8") as f:
                dong = f.read().splitlines()
        except (UnicodeDecodeError, OSError):
            continue
        if dong:
            phan.append(
                f"--- /dev/null\n+++ b/{ten}\n@@ -0,0 +1,{len(dong)} @@\n"
                + "\n".join("+" + d for d in dong)
                + "\n"
            )
    return "".join(phan)


def tu_kiem():
    def mot(ten, bot, them):
        return (
            f"diff --git a/{ten} b/{ten}\n--- a/{ten}\n+++ b/{ten}\n@@ -1,{len(bot)} +1,{len(them)} @@\n"
            + "".join(f"-{d}\n" for d in bot)
            + "".join(f"+{d}\n" for d in them)
        )

    def luat(text):
        return [x[0].split(" ")[0] for x in soi(text)]

    assert luat("") == []
    assert luat(mot("src/a.ts", ["x"], ["y"])) == []
    assert luat(mot("src/a.ts", ["x"], ["// @ts-ignore"])) == ["bit-canh-bao"]
    assert (
        luat(mot("src/a.ts", ["// eslint-disable-line"], ["y"])) == []
    )  # bỏ câu tắt là tốt
    assert (
        luat(mot("src/q.ts", [], ["db.users.skip(10)"])) == []
    )  # skip không phải của test
    assert luat(mot("src/a.test.ts", ["it('a')"], ["it.skip('a')"])) == ["tat-test"]
    assert luat(
        mot("src/a.test.ts", ["expect(a).toBe(1)", "expect(b).toBe(2)"], ["expect(a)"])
    ) == ["bot-khang-dinh"]
    assert luat(mot("vitest.config.ts", ["lines: 80,"], ["lines: 60,"])) == [
        "noi-nguong"
    ]
    assert luat(mot("vitest.config.ts", ["lines: 80,"], ["lines: 85,"])) == []
    assert luat(mot("package.json", ["--max-warnings 0"], ["--max-warnings 20"])) == [
        "noi-nguong"
    ]
    assert luat(mot("a.py", [], ["except ValueError:", "    pass"])) == ["nuot-loi"]
    assert luat(mot("README.md", [], ["TODO: @ts-ignore"])) == []
    assert luat(mot(".github/workflows/ci.yml", ["a"], ["b"])) == ["sua-cong"]
    # dòng SQL bị xóa bắt đầu bằng "-- " trông như đầu tệp
    assert soi(mot("a.sql", ["-- a/tests/x_test.py", "x"], ["-- TODO"])) == [
        ("lam-do", "a.sql", 1)
    ]
    xoa = "diff --git a/tests/x.py b/tests/x.py\n--- a/tests/x.py\n+++ /dev/null\n@@ -1 +0,0 @@\n-assert 1\n"
    assert luat(xoa) == ["xoa-tep-test"]
    for hong in ("@@ -1 +1 @@\n-a\n+b\n", "--- a/x\n+++ b/x\n@@ -1,3 +1,3 @@\n-a\n"):
        try:
            soi(hong)
        except ValueError:
            continue
        raise AssertionError("diff hỏng mà không báo")
    print("tự kiểm: OK")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--goc", help="nhánh đích, ví dụ origin/main")
    ap.add_argument("--tep", help="tệp diff có sẵn; dấu - là đọc từ stdin")
    ap.add_argument("--tu-kiem", action="store_true")
    a = ap.parse_args()
    if a.tu_kiem:
        return tu_kiem()
    if bool(a.goc) == bool(a.tep):
        ap.error("cần đúng một trong hai: --goc hoặc --tep")
    try:
        if a.goc:
            text = lay_diff(a.goc)
        elif a.tep == "-":
            text = sys.stdin.read()
        else:
            with open(a.tep, encoding="utf-8", errors="replace") as f:
                text = f.read()
        if not text.strip():
            raise ValueError("diff rỗng, xem lại nhánh gốc")
        ds = doc_diff(text)
        thay = soi(text)
    except (ValueError, RuntimeError, OSError) as e:
        print(f"không soi được: {e}", file=sys.stderr)
        return 2
    for luat, ten, so in thay:
        print(f"{luat}\t{ten}{':' + str(so) if so else ''}")
    print(f"{len(thay)} chỗ cần đọc trong {len(ds)} tệp")
    return 1 if thay else 0


if __name__ == "__main__":
    sys.exit(main())
