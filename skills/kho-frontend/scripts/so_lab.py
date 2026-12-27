#!/usr/bin/env python3
"""So nhiều lần chạy Lighthouse trước và sau khi sửa: trung vị, khoảng, có thật khác không.

Dùng:
  python3 so_lab.py --truoc truoc/*.json --sau sau/*.json
  python3 so_lab.py --sau chay/*.json          # chỉ tóm tắt một bản
  python3 so_lab.py --tu-kiem

Mỗi tệp là JSON do `lighthouse --output=json` ghi. Mỗi bên cần ít nhất 3 lần chạy.
Chỉ kết luận "nhanh hơn" khi khoảng [nhỏ nhất, lớn nhất] của hai bên không chồng nhau.
Đây là phép so thận trọng cho ít lần chạy, không thay số đo từ người dùng thật.
Thoát mã 1 khi có chỉ số chậm đi rõ, 2 khi dữ liệu không dùng được.
"""

import argparse
import json
import statistics
import sys
import tempfile
from pathlib import Path

CHI_SO = {
    "largest-contentful-paint": ("LCP", "ms", 2500),
    "total-blocking-time": ("TBT", "ms", 200),
    "cumulative-layout-shift": ("CLS", "", 0.1),
}
TOI_THIEU = 3


def doc(tep):
    """Trả về (giá trị theo chỉ số, điều kiện chạy). Báo lỗi nếu lần chạy hỏng."""
    kq = json.loads(Path(tep).read_text(encoding="utf-8"))
    if kq.get("runtimeError", {}).get("code", "NO_ERROR") != "NO_ERROR":
        raise ValueError(f"{tep}: lần chạy hỏng, {kq['runtimeError']['code']}")
    kiem = kq.get("audits")
    if not kiem:
        raise ValueError(f"{tep}: không phải JSON của Lighthouse")
    so = {
        k: kiem[k]["numericValue"]
        for k in CHI_SO
        if isinstance(kiem.get(k, {}).get("numericValue"), (int, float))
    }
    cai = kq.get("configSettings", {})
    dieu_kien = (
        kq.get("lighthouseVersion"),
        cai.get("formFactor"),
        cai.get("throttlingMethod"),
        kq.get("finalDisplayedUrl") or kq.get("finalUrl"),
    )
    return so, dieu_kien


def gom(cac_lan, khoa):
    return [so[khoa] for so, _ in cac_lan if khoa in so]


def so_sanh(truoc, sau):
    """'giam', 'tang', 'chua-ro' hoặc 'thieu' (dưới số lần tối thiểu)."""
    if min(len(truoc), len(sau)) < TOI_THIEU:
        return "thieu"
    if max(sau) < min(truoc):
        return "giam"
    if min(sau) > max(truoc):
        return "tang"
    return "chua-ro"


def hien(ds, don_vi):
    le = 0 if don_vi else 3
    return f"{statistics.median(ds):.{le}f}{don_vi} [{min(ds):.{le}f}–{max(ds):.{le}f}]"


CHU = {
    "giam": "tốt hơn",
    "tang": "XẤU ĐI",
    "chua-ro": "chưa thấy khác biệt",
    "thieu": f"cần ≥ {TOI_THIEU} lần mỗi bên",
}


def bao_cao(truoc, sau):
    xau = False
    for khoa, (ten, dv, moc) in CHI_SO.items():
        t, s = gom(truoc, khoa), gom(sau, khoa)
        if not s:
            print(f"{ten:5} không có số")
            continue
        dong = f"{ten:5} "
        if t:
            kq = so_sanh(t, s)
            xau |= kq == "tang"
            dong += f"{hien(t, dv)} → "
        dong += f"{hien(s, dv)}"
        if t:
            dong += f"  {CHU[kq]}"
        if moc is not None and statistics.median(s) > moc:
            dong += f"  (trung vị vẫn trên mốc {moc}{dv})"
        print(dong)
    return xau


def tu_kiem():
    assert so_sanh([3000, 3100, 3200], [2000, 2100, 2999]) == "giam"
    assert so_sanh([3000, 3100, 3200], [2000, 2100, 3000]) == "chua-ro"
    assert so_sanh([0, 0, 0], [0, 0, 0]) == "chua-ro"
    assert so_sanh([0.01, 0.02, 0.02], [0.2, 0.3, 0.2]) == "tang"
    assert so_sanh([3000], [1000, 1000, 1000]) == "thieu"
    assert hien([1, 3, 2], "ms") == "2ms [1–3]"
    with tempfile.TemporaryDirectory() as thu:
        tep = Path(thu, "a.json")
        tep.write_text(
            json.dumps(
                {
                    "audits": {
                        "largest-contentful-paint": {"numericValue": 0},
                        "total-blocking-time": {"numericValue": None},
                    }
                }
            ),
            encoding="utf-8",
        )
        so, _ = doc(tep)
        # 0 là số đo thật, None là thiếu số.
        assert so == {"largest-contentful-paint": 0}
        for hong in ({"runtimeError": {"code": "NO_FCP"}, "audits": {"x": {}}}, {}):
            tep.write_text(json.dumps(hong), encoding="utf-8")
            try:
                doc(tep)
            except ValueError:
                continue
            raise AssertionError("phải báo lỗi với tệp hỏng")
    print("tự kiểm: đạt")


def main():
    doi = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    doi.add_argument("--truoc", nargs="+", default=[])
    doi.add_argument("--sau", nargs="+", default=[])
    doi.add_argument("--tu-kiem", action="store_true")
    ts = doi.parse_args()
    if ts.tu_kiem:
        tu_kiem()
        return 0
    if not ts.sau:
        doi.error("thiếu --sau")
    try:
        truoc, sau = [doc(t) for t in ts.truoc], [doc(t) for t in ts.sau]
    except (OSError, ValueError) as loi:
        print(f"lỗi: {loi}", file=sys.stderr)
        return 2
    if len({dk for _, dk in truoc + sau}) > 1:
        print(
            "cảnh báo: các lần chạy khác phiên bản, thiết bị, kiểu giả lập hoặc URL; so sánh không công bằng",
            file=sys.stderr,
        )
    return 1 if bao_cao(truoc, sau) else 0


if __name__ == "__main__":
    sys.exit(main())
