#!/usr/bin/env python3
"""So hai cách tìm kiếm trên cùng bộ câu: recall@k, MRR và khoảng tin cậy của mức chênh.

Đầu vào JSONL, mỗi dòng: {"id": "q1", "dung": ["d12"], "A": ["d3", "d12"], "B": ["d12"]}
Câu không có đáp án để "dung": []; được đếm riêng, không tính vào recall.
Chạy thử: python3 do_tim_kiem.py --tu-kiem
"""

import argparse
import json
import random
import sys


def recall(dung, tim, k):
    """Tỷ lệ đoạn đúng nằm trong k kết quả đầu."""
    return len(set(dung) & set(tim[:k])) / len(set(dung))


def nghich_dao_hang(dung, tim):
    """1/hạng của đoạn đúng đầu tiên, 0 nếu không có."""
    return next((1 / i for i, ma in enumerate(tim, 1) if ma in set(dung)), 0.0)


def khoang_tin_cay(chenh, lan=5000, hat=7):
    """Khoảng 95% của trung bình, lấy mẫu lại theo câu."""
    rng = random.Random(hat)
    n = len(chenh)
    tb = sorted(sum(rng.choices(chenh, k=n)) / n for _ in range(lan))
    return tb[int(lan * 0.025)], tb[int(lan * 0.975) - 1]


def danh_gia(cau, k):
    """Trả về các dòng kết quả để in."""
    co = [c for c in cau if c["dung"]]
    if not co:
        raise ValueError("không có câu nào có đoạn đúng")
    dong = [
        f"{len(co)} câu có đáp án, {len(cau) - len(co)} câu không có đáp án (chấm ở bước trả lời)"
    ]
    for ten, ham in (
        (f"recall@{k}", lambda c, b: recall(c["dung"], c[b], k)),
        ("MRR", lambda c, b: nghich_dao_hang(c["dung"], c[b])),
    ):
        a = [ham(c, "A") for c in co]
        if not all("B" in c for c in co):
            dong.append(f"{ten}: A {sum(a) / len(a):.3f}")
            continue
        b = [ham(c, "B") for c in co]
        thap, cao = khoang_tin_cay([y - x for x, y in zip(a, b)])
        kl = (
            "chưa kết luận được"
            if thap <= 0 <= cao
            else ("B hơn" if thap > 0 else "A hơn")
        )
        dong.append(
            f"{ten}: A {sum(a) / len(a):.3f} · B {sum(b) / len(b):.3f} · chênh [{thap:+.3f}, {cao:+.3f}] → {kl}"
        )
    return dong


def doc(duong_dan):
    """Đọc JSONL, báo rõ dòng sai."""
    cau, ma = [], set()
    with open(duong_dan, encoding="utf-8") as f:
        for i, ln in enumerate(f, 1):
            if not ln.strip():
                continue
            c = json.loads(ln)
            for khoa in ("id", "dung", "A"):
                if khoa not in c:
                    raise ValueError(f"dòng {i} thiếu '{khoa}'")
            if c["id"] in ma:
                raise ValueError(f"dòng {i}: id '{c['id']}' bị trùng")
            ma.add(c["id"])
            cau.append(c)
    return cau


def tu_kiem():
    """Kiểm các ca biên của phép tính."""
    assert recall(["a", "b"], ["a", "x", "b"], 2) == 0.5
    assert recall(["a"], [], 5) == 0
    assert nghich_dao_hang(["b"], ["a", "b"]) == 0.5
    assert nghich_dao_hang(["b"], ["a"]) == 0
    tot = [{"id": i, "dung": ["d"], "A": ["x"], "B": ["d"]} for i in range(20)]
    assert "B hơn" in danh_gia(tot, 5)[1]
    hoa = [{"id": i, "dung": ["d"], "A": ["d"], "B": ["d"]} for i in range(20)]
    assert "chưa kết luận" in danh_gia(hoa, 5)[1]
    lan = tot[:1] + [{"id": 99, "dung": ["d"], "A": ["d"], "B": ["x"]}]
    assert "chưa kết luận" in danh_gia(lan, 5)[1]
    assert (
        "1 câu không có đáp án"
        in danh_gia(tot + [{"id": 100, "dung": [], "A": []}], 5)[0]
    )
    print("tự kiểm: đạt")


def main():
    """Điểm vào dòng lệnh."""
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    p.add_argument("tep", nargs="?")
    p.add_argument("--k", type=int, default=5)
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args()
    if a.tu_kiem:
        tu_kiem()
        return 0
    if not a.tep or a.k < 1:
        p.error("cần đường dẫn JSONL và --k từ 1 trở lên")
    try:
        print("\n".join(danh_gia(doc(a.tep), a.k)))
    except (OSError, ValueError) as e:
        print(f"lỗi: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
