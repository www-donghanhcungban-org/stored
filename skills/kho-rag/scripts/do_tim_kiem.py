#!/usr/bin/env python3
"""So hai cách tìm kiếm trên cùng bộ câu: recall@k, MRR và khoảng tin cậy của mức chênh.

Đầu vào JSONL, mỗi dòng: {"id": "q1", "dung": ["d12"], "A": ["d3", "d12"], "B": ["d12"]}
Mã đoạn là chữ hoặc số nguyên; 12 và "12" là một mã.
Câu không có đáp án để "dung": []; được đếm riêng, không tính vào recall.
Chỉ kết luận khi khoảng tin cậy không chứa 0 VÀ kiểm dấu hai phía dưới 0,05 (ít nhất 6 câu hơn khi không câu nào kém).
Chạy thử: python3 do_tim_kiem.py --tu-kiem
"""

import argparse
import json
import math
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


def p_dau(hon, kem):
    """Kiểm dấu hai phía. Bốc lại không thấy rủi ro khi mọi chênh lệch cùng chiều, nên cần thêm phép này."""
    n = hon + kem
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(min(hon, kem) + 1)) / 2**n)


def ket_luan(chenh):
    """Trả (khoảng tin cậy, số câu hơn, số câu kém, câu kết luận) của B so với A."""
    thap, cao = khoang_tin_cay(chenh)
    hon, kem = sum(x > 0 for x in chenh), sum(x < 0 for x in chenh)
    kl = "chưa kết luận được"
    if p_dau(hon, kem) < 0.05:
        if thap > 0 and hon > kem:
            kl = "B hơn"
        elif cao < 0 and kem > hon:
            kl = "A hơn"
    return (thap, cao), hon, kem, kl


def danh_gia(cau, k):
    """Trả về các dòng kết quả để in."""
    co = [c for c in cau if c["dung"]]
    if not co:
        raise ValueError("không có câu nào có đoạn đúng")
    thieu = [str(c["id"]) for c in co if "B" not in c]
    if 0 < len(thieu) < len(co):
        raise ValueError(f"có câu thiếu kết quả B: {', '.join(thieu)}")
    dong = [
        f"{len(co)} câu có đáp án, {len(cau) - len(co)} câu không có đáp án (chấm ở bước trả lời)"
    ]
    for ten, ham in (
        (f"recall@{k}", lambda c, b: recall(c["dung"], c[b], k)),
        ("MRR", lambda c, b: nghich_dao_hang(c["dung"], c[b])),
    ):
        a = [ham(c, "A") for c in co]
        if thieu:
            dong.append(f"{ten}: A {sum(a) / len(a):.3f}")
            continue
        b = [ham(c, "B") for c in co]
        (thap, cao), hon, kem, kl = ket_luan([y - x for x, y in zip(a, b)])
        dong.append(
            f"{ten}: A {sum(a) / len(a):.3f} · B {sum(b) / len(b):.3f} · chênh [{thap:+.3f}, {cao:+.3f}]"
            f" · {hon} câu hơn, {kem} câu kém → {kl}"
        )
    return dong


def kiem_dong(ln):
    """Đọc và kiểm một dòng. Sai kiểu phải báo, vì chuỗi "d12" thay cho mảng vẫn tính ra recall 0."""
    c = json.loads(ln)
    if not isinstance(c, dict):
        raise ValueError("không phải đối tượng JSON")
    for khoa in ("id", "dung", "A"):
        if khoa not in c:
            raise ValueError(f"thiếu '{khoa}'")
    if not la_ma(c["id"]):
        raise ValueError("'id' phải là chữ hoặc số nguyên")
    for khoa in ("dung", "A", "B"):
        if khoa in c:
            gt = c[khoa]
            if not (isinstance(gt, list) and all(la_ma(x) for x in gt)):
                raise ValueError(f"'{khoa}' phải là mảng các mã, chữ hoặc số nguyên")
            c[khoa] = [str(x) for x in gt]
    return c


def la_ma(x):
    return isinstance(x, (str, int)) and not isinstance(x, bool)


def doc(duong_dan):
    """Đọc JSONL, báo rõ dòng sai."""
    cau, ma = [], set()
    with open(duong_dan, encoding="utf-8-sig") as f:
        for i, ln in enumerate(f, 1):
            if not ln.strip():
                continue
            try:
                c = kiem_dong(ln)
            except ValueError as e:
                raise ValueError(f"dòng {i}: {e}") from None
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
    # mẫu quá nhỏ hoặc quá ít câu đổi: khoảng không chứa 0 nhưng vẫn chưa kết luận
    assert "chưa kết luận" in danh_gia(tot[:1], 5)[1]
    for so, mong in ((4, "chưa kết luận"), (5, "chưa kết luận"), (6, "B hơn")):
        assert ket_luan([1.0] * so + [0.0] * (35 - so))[3].startswith(mong), so
    nguoc = [{**c, "A": c["B"], "B": c["A"]} for c in tot]
    assert "A hơn" in danh_gia(nguoc, 5)[1]
    # vài câu tăng mạnh kéo trung bình lên trong khi đa số câu giảm: không gọi là hơn
    assert ket_luan([1.0] * 12 + [-0.1] * 30)[3] == "chưa kết luận được"
    try:
        danh_gia([*tot, {"id": "thieu", "dung": ["d"], "A": ["d"]}], 5)
    except ValueError as e:
        assert "thieu" in str(e)
    else:
        raise AssertionError("câu thiếu B mà không báo")
    for hong in (
        "[]",
        "x",
        '{"id": 1, "dung": ["d"]}',
        '{"id": 1, "dung": "d12", "A": []}',
        '{"id": 1, "dung": ["d"], "A": "d12"}',
        '{"id": 1, "dung": [1.5], "A": ["12"]}',
        '{"id": 1, "dung": [true], "A": ["12"]}',
        '{"id": 1, "dung": ["d"], "A": ["d"], "B": null}',
        '{"id": [1], "dung": ["d"], "A": ["d"]}',
    ):
        try:
            kiem_dong(hong)
        except ValueError:
            continue
        raise AssertionError(f"dòng hỏng mà không báo: {hong}")
    # khóa bigint của PostgreSQL ra số ở phía này, chữ ở phía kia
    c = kiem_dong('{"id": 1, "dung": [12], "A": ["3", "12"], "B": [12]}')
    assert recall(c["dung"], c["A"], 5) == recall(c["dung"], c["B"], 5) == 1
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
