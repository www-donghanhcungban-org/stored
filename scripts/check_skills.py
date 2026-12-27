#!/usr/bin/env python3
"""Kiểm hình thức bộ skill tổng ở skills/kho-*: python3 -I scripts/check_skills.py [tên...]"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "skills"
MUC = [
    "Chọn nhánh",
    "Quy trình",
    "Bẫy",
    "Kiểm trước khi báo xong",
    "Cần người quyết",
    "Giao lại",
]
MAX_DESC, MAX_SKILL, MAX_REF = 700, 8000, 9000
# [chữ](đích "tiêu đề"), [nhãn]: đích, href="đích"
LINK = re.compile(
    r"""(?<!!)\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+["'(][^\n]*?)?\)|^ {0,3}\[[^\]^][^\]]*\]:\s*<?([^\s>]+)|href=["']([^"']+)["']""",
    re.M,
)
KHO = "https://github.com/www-donghanhcungban-org/stored/blob/main/"
KHO_THU_MUC = KHO.replace("/blob/", "/tree/")
NGUON = re.compile(
    r"^\|.*https://github\.com/[\w.-]+/[\w.-]+.*`[0-9a-f]{7,40}`.*\|", re.M
)


def bo_ma(text: str) -> str:
    """Bỏ khối mã để không kiểm liên kết trong ví dụ."""
    return re.sub(r"^\s*```.*?^\s*```", "", text, flags=re.M | re.S)


def neo(text: str) -> set[str]:
    """Các neo GitHub sinh ra từ tiêu đề."""
    ra: set[str] = set()
    for t in re.findall(r"^#{1,6} (.+)$", bo_ma(text), re.M):
        t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t).strip().lower()
        goc = re.sub(r"[^\w\- ]", "", t).replace(" ", "-")
        ten, i = goc, 0
        while ten in ra:
            i += 1
            ten = f"{goc}-{i}"
        ra.add(ten)
    return ra


def dau_trang(text: str) -> dict[str, str]:
    """Đọc phần đầu YAML một dòng mỗi khóa."""
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    return {
        k.strip(): v.strip()
        for k, _, v in (ln.partition(":") for ln in m[1].split("\n"))
    }


def phan(text: str, ten: str) -> str:
    """Nội dung của một mục cấp hai."""
    m = re.search(rf"^## {re.escape(ten)}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m[1] if m else ""


def kiem_lien_ket(d: Path, tep: Path, loi: list[str]) -> set[Path]:
    """Liên kết tương đối phải có thật và nằm trong thư mục skill."""
    dich = set()
    for nhom in LINK.findall(bo_ma(tep.read_text(encoding="utf-8"))):
        u = "".join(nhom)
        duong, _, n = u.partition("#")
        if u.startswith((KHO, KHO_THU_MUC)):
            # trang của chính kho: tệp và neo phải có thật ở cây hiện tại
            p = ROOT.parent / duong[len(KHO) :]
        elif re.match(r"[a-z]+:", u):
            continue
        else:
            p = (tep.parent / duong).resolve() if duong else tep.resolve()
            if not p.is_relative_to(d.resolve()):
                loi.append(f"{tep.name}: liên kết ra ngoài thư mục: {u}")
                continue
            dich.add(p)
        if not p.exists():
            loi.append(f"{tep.name}: liên kết hỏng: {u}")
        elif n and p.suffix == ".md" and n not in neo(p.read_text(encoding="utf-8")):
            loi.append(f"{tep.name}: neo không có thật: {u}")
    return dich


def kiem_eval(d: Path, loi: list[str]) -> None:
    """evals.json đúng khuôn, đủ ca, đủ tiêu chí."""
    try:
        e = json.loads((d / "evals" / "evals.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as x:
        loi.append(f"evals.json: {x}")
        return
    if e.get("skill_name") != d.name:
        loi.append("evals.json: skill_name khác tên thư mục")
    ca = e.get("evals", [])
    if len(ca) < 3:
        loi.append("evals.json: cần ít nhất 3 tình huống")
    for c in ca:
        ds = c.get("assertions")
        if (
            not c.get("prompt")
            or not c.get("expected_output")
            or not isinstance(ds, list)
            or len({x for x in ds if isinstance(x, str) and x.strip()}) < 3
        ):
            loi.append(
                f"evals.json: ca {c.get('id')} thiếu prompt, expected_output hoặc dưới 3 tiêu chí"
            )


def kiem(d: Path) -> list[str]:
    """Trả về danh sách lỗi của một skill."""
    loi: list[str] = []
    tep = d / "SKILL.md"
    if not tep.is_file():
        return ["thiếu SKILL.md"]
    text = tep.read_text(encoding="utf-8")
    dau = dau_trang(text)
    if (
        dau.get("name") != d.name
        or not re.fullmatch(r"kho(-[a-z0-9]+)+", d.name)
        or len(d.name) > 64
    ):
        loi.append(f"name '{dau.get('name')}' không hợp lệ hoặc khác tên thư mục")
    mo_ta = dau.get("description", "")
    if not 150 <= len(mo_ta) <= MAX_DESC:
        loi.append(f"description {len(mo_ta)} ký tự, cần 150–{MAX_DESC}")
    for tu in ("Dùng khi", "Keywords:"):
        if tu not in mo_ta:
            loi.append(f"description thiếu '{tu}'")
    # YAML: giá trị không bọc nháy mà có ': ' sẽ bị trình đọc chuẩn từ chối
    if mo_ta[:1] not in "\"'" and ": " in mo_ta:
        loi.append("description có ': ' nên phải bọc trong dấu nháy")
    if len(text) > MAX_SKILL:
        loi.append(f"SKILL.md {len(text)} ký tự, tối đa {MAX_SKILL}")
    thay = re.findall(r"^## (.+)$", bo_ma(text), re.M)
    if [m for m in thay if m in MUC] != MUC:
        loi.append(f"mục cấp hai thiếu hoặc sai thứ tự: {thay}")
    qt = bo_ma(phan(text, "Quy trình"))
    buoc = re.split(r"^\d+\. ", qt, flags=re.M)[1:]
    if not 5 <= len(buoc) <= 8:
        loi.append(f"Quy trình có {len(buoc)} bước, cần 5–8")
    for i, b in enumerate(buoc, 1):
        if b.count("Xong khi:") != 1:
            loi.append(f"Quy trình bước {i} cần đúng một 'Xong khi:'")
    if len(re.findall(r"^- ", phan(text, "Bẫy"), re.M)) < 4:
        loi.append("Bẫy cần ít nhất 4 ý")
    if "- [ ] " not in phan(text, "Kiểm trước khi báo xong"):
        loi.append("Kiểm trước khi báo xong phải là danh sách đánh dấu")

    dich = kiem_lien_ket(d, tep, loi)
    refs = sorted((d / "references").glob("*.md"))
    for r in refs:
        kiem_lien_ket(d, r, loi)
        if r.resolve() not in dich:
            loi.append(f"references/{r.name} không được SKILL.md nhắc tới")
        if len(r.read_text(encoding="utf-8")) > MAX_REF:
            loi.append(f"references/{r.name} dài hơn {MAX_REF} ký tự")
    if not 3 <= len(refs) <= 6:
        loi.append(f"cần 2–5 tệp tham khảo cộng nguon.md, đang có {len(refs)}")
    nguon = d / "references" / "nguon.md"
    n = len(NGUON.findall(nguon.read_text(encoding="utf-8"))) if nguon.is_file() else 0
    if n < 3:
        loi.append(
            f"nguon.md cần ít nhất 3 dòng có liên kết repo và commit, đang có {n}"
        )
    kiem_eval(d, loi)
    gop = "\n".join(p.read_text(encoding="utf-8") for p in [tep, *refs])
    for s in sorted((d / "scripts").rglob("*.py")):
        if s.name not in gop:
            loi.append(f"scripts/{s.name} không được nhắc tới")
        if "--tu-kiem" not in s.read_text(encoding="utf-8"):
            loi.append(f"scripts/{s.name} chưa có --tu-kiem")
            continue
        o = subprocess.run(
            [sys.executable, "-I", str(s), "--tu-kiem"],
            capture_output=True,
            text=True,
            timeout=60,
        )
        if o.returncode:
            loi.append(
                f"scripts/{s.name} --tu-kiem hỏng: {(o.stderr or o.stdout).strip()[-200:]}"
            )
    return loi


def kiem_goi(ds: list[Path]) -> list[str]:
    """Mỗi skill nằm trong đúng một gói cài ở marketplace.json."""
    tep = ROOT.parent / ".claude-plugin" / "marketplace.json"
    try:
        goi = json.loads(tep.read_text(encoding="utf-8"))["plugins"]
        co = [s for g in goi for s in g["skills"]]
    except (OSError, ValueError, KeyError) as x:
        return [f"marketplace.json: {x!r}"]
    can = {f"./skills/{d.name}" for d in ds}
    return [f"{s}: có trong {co.count(s)} gói, cần đúng 1" for s in sorted(can) if co.count(s) != 1] + [
        f"marketplace.json: {s} không có thật" for s in sorted(set(co) - can)
    ]


def main(argv: list[str]) -> int:
    """Kiểm mọi skill hoặc các skill được nêu tên."""
    ds = [ROOT / a for a in argv] or sorted(p for p in ROOT.glob("kho-*") if p.is_dir())
    hong = 0
    for d in ds:
        for x in kiem(d):
            hong += 1
            print(f"{d.name}: {x}")
    if not argv:
        muc_luc = (
            (ROOT / "README.md").read_text(encoding="utf-8")
            if (ROOT / "README.md").is_file()
            else ""
        )
        for d in ds:
            if f"({d.name}/SKILL.md)" not in muc_luc:
                hong += 1
                print(f"{d.name}: chưa có trong skills/README.md")
        for p in sorted(ROOT.iterdir()):
            if p.is_dir() and not p.name.startswith(".") and p not in ds:
                hong += 1
                print(f"{p.name}: thư mục skill phải có tên bắt đầu bằng kho-")
        for x in kiem_goi(ds):
            hong += 1
            print(x)
    print(f"{'LỖI: ' + str(hong) if hong else 'OK'}: {len(ds)} skill")
    return 1 if hong else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
