#!/usr/bin/env python3
"""Soi bản kế hoạch Terraform/OpenTofu dạng JSON trước khi áp.

    terraform show -json tfplan > plan.json      (tệp này chứa bí mật: đừng commit)
    python3 soi_plan.py plan.json
    python3 soi_plan.py --tu-kiem

Chỉ in địa chỉ và tên thuộc tính, không in giá trị. Mã thoát: 0 không có mục
CHẶN, 1 có mục CHẶN, 2 không đọc được. Không thấy gì KHÔNG có nghĩa là an toàn.
"""

import argparse
import json
import re
import sys
from collections import Counter

# Loại tài nguyên giữ dữ liệu hoặc danh tính không lấy lại được.
GIU_DU_LIEU = re.compile(
    r"(db_instance|rds_cluster|sql_database|sql_db_instance|dynamodb_table|elasticache|redis|opensearch"
    r"|elasticsearch|docdb|neptune|redshift|bigquery_(dataset|table)|spanner|bigtable|firestore|s3_bucket$"
    r"|storage_bucket$|storage_account$|storage_container$|ebs_volume|compute_disk|managed_disk|efs_file"
    r"|filestore|kms_|key_vault|secretsmanager_secret|secret_manager_secret|persistent_volume|route53_zone"
    r"|dns_zone|dns_managed_zone|cognito_user_pool|container_registry|ecr_repository|_eip$|compute_address$"
    r"|kubernetes_namespace|database_cluster|droplet_snapshot|_volume$)"
)

# Đổi tại chỗ nhưng áp lại mã cũ không hoàn tác được: (thuộc tính, điều kiện, lời báo).
MOT_CHIEU = [
    (
        "backup_retention_period",
        lambda a, b: so(b) == 0 and so(a) not in (None, 0),
        "xóa backup tự động",
    ),
    (
        "retention_in_days",
        lambda a, b: giam(a, b) or (so(a) == 0 and (so(b) or 0) > 0),
        "xóa nhật ký cũ hơn",
    ),
    (
        "engine_version",
        lambda a, b: chinh(a) != chinh(b),
        "nâng bản chính, không hạ lại được",
    ),
    (
        "allocated_storage",
        lambda a, b: (so(b) or 0) > (so(a) or 0),
        "ổ chỉ tăng, không thu lại được",
    ),
    (
        "deletion_protection",
        lambda a, b: a is True and b is not True,
        "gỡ khóa chống xóa",
    ),
    (
        "skip_final_snapshot",
        lambda a, b: a is not True and b is True,
        "xóa sau này sẽ không có bản chụp cuối",
    ),
    (
        "force_destroy",
        lambda a, b: a is not True and b is True,
        "cho phép xóa cả khi còn dữ liệu",
    ),
]


def so(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def giam(a, b):
    return so(a) is not None and so(b) is not None and 0 < so(b) < so(a)


def chinh(x):
    return str(x).split(".")[0]


def mo_ra_ngoai(x):
    if isinstance(x, dict):
        return any(mo_ra_ngoai(v) for v in x.values())
    if isinstance(x, list):
        return any(mo_ra_ngoai(v) for v in x)
    return x in ("0.0.0.0/0", "::/0")


def soi(plan):
    """Trả (đếm hành động, danh sách (mức, địa chỉ, lời))."""
    if "resource_changes" not in plan and "planned_values" not in plan:
        raise ValueError("không giống JSON của `show -json <tệp plan>`")
    ra, dem = [], Counter()
    if plan.get("errored"):
        ra.append(("CHẶN", "(cả bản)", "bản kế hoạch bị lỗi giữa chừng"))
    if plan.get("complete") is False:
        ra.append(
            ("CHẶN", "(cả bản)", "kế hoạch không đầy đủ: có -target hoặc phần bị hoãn")
        )
    for d in plan.get("resource_drift") or []:
        ra.append(
            (
                "XEM",
                d.get("address", "?"),
                "bản thật đã bị sửa ngoài mã; hỏi ai sửa trước khi ghi đè",
            )
        )
    for r in plan.get("resource_changes") or []:
        c = r.get("change") or {}
        viec, dia_chi, loai = (
            set(c.get("actions") or []),
            r.get("address", "?"),
            r.get("type", ""),
        )
        truoc, sau = c.get("before") or {}, c.get("after") or {}
        chua_biet = c.get("after_unknown") or {}
        quy = bool(GIU_DU_LIEU.search(loai))
        if viec == {"create", "delete"}:
            dem["thay"] += 1
            vi = (
                ", ".join(".".join(map(str, p)) for p in c.get("replace_paths") or [])
                or "không rõ thuộc tính"
            )
            ra.append(
                (
                    "CHẶN",
                    dia_chi,
                    f"XÓA RỒI TẠO LẠI vì {vi}"
                    + ("; loại này giữ dữ liệu" if quy else ""),
                )
            )
        elif viec == {"delete"}:
            dem["xóa"] += 1
            ly_do = r.get("action_reason")
            ra.append(
                (
                    "CHẶN",
                    dia_chi,
                    "XÓA"
                    + (f" ({ly_do})" if ly_do else "")
                    + ("; giữ dữ liệu" if quy else ""),
                )
            )
        elif viec == {"forget"}:
            dem["bỏ khỏi state"] += 1
            ra.append(
                (
                    "XEM",
                    dia_chi,
                    "bỏ khỏi state, tài nguyên thật vẫn còn và vẫn tính tiền",
                )
            )
        elif viec == {"update"}:
            dem["sửa"] += 1
            for cot, dung, loi in MOT_CHIEU:
                if cot in truoc and not (
                    isinstance(chua_biet, dict) and chua_biet.get(cot)
                ):
                    if truoc.get(cot) != sau.get(cot) and dung(
                        truoc.get(cot), sau.get(cot)
                    ):
                        ra.append(("CHẶN", dia_chi, f"một chiều: {cot}, {loi}"))
        elif viec == {"create"}:
            dem["tạo"] += 1
        if viec & {"create", "update"}:
            if (
                re.search(r"security_group|firewall|network_acl", loai)
                and mo_ra_ngoai(sau)
                and not mo_ra_ngoai(truoc)
            ):
                ra.append(
                    (
                        "CHẶN",
                        dia_chi,
                        "mở cho cả internet (0.0.0.0/0 hoặc ::/0); kiểm cổng nào",
                    )
                )
            if re.search(r"iam_|role_assignment|role_binding", loai):
                ra.append(("XEM", dia_chi, "đổi quyền; đọc kỹ chính sách"))
        if r.get("previous_address"):
            ra.append(("XEM", dia_chi, f"đổi địa chỉ từ {r['previous_address']}"))
    return dem, sorted(ra, key=lambda x: x[0] != "CHẶN")


def tu_kiem():
    def mot(loai, viec, truoc=None, sau=None, **them):
        doi = {"actions": viec, "before": truoc, "after": sau, **them.pop("doi", {})}
        return {
            "resource_changes": [
                {"address": f"{loai}.x", "type": loai, "change": doi, **them}
            ]
        }

    muc = lambda p: [(m, loi) for m, _, loi in soi(p)[1]]  # noqa: E731
    assert muc(mot("aws_instance", ["no-op"])) == []
    assert muc(mot("aws_instance", ["create"], None, {"a": 1})) == []
    thay = muc(
        mot(
            "aws_db_instance",
            ["delete", "create"],
            {},
            {},
            doi={"replace_paths": [["storage_encrypted"]]},
        )
    )
    assert (
        thay[0][0] == "CHẶN"
        and "storage_encrypted" in thay[0][1]
        and "giữ dữ liệu" in thay[0][1]
    )
    assert muc(mot("aws_instance", ["create", "delete"], {}, {}))[0][0] == "CHẶN"
    assert "XÓA" in muc(mot("aws_iam_user", ["delete"], {}, None))[0][1]
    mot_chieu = lambda c, a, b: muc(mot("aws_db_instance", ["update"], {c: a}, {c: b}))  # noqa: E731
    assert mot_chieu("backup_retention_period", 7, 0) and not mot_chieu(
        "backup_retention_period", 7, 14
    )
    assert mot_chieu("engine_version", "15.4", "16.1") and not mot_chieu(
        "engine_version", "15.4", "15.7"
    )
    assert mot_chieu("retention_in_days", 0, 30), (
        "0 ở CloudWatch là giữ mãi, đổi thành 30 là xóa bớt"
    )
    assert mot_chieu("deletion_protection", True, False)
    sg = lambda a, b: muc(
        mot("aws_security_group", ["update"], {"ingress": a}, {"ingress": b})
    )  # noqa: E731
    assert sg([], [{"cidr_blocks": ["0.0.0.0/0"]}]) and not sg(
        [], [{"cidr_blocks": ["10.0.0.0/8"]}]
    )
    assert muc({"resource_changes": [], "complete": False})[0][0] == "CHẶN"
    assert (
        "ngoài mã"
        in muc({"resource_changes": [], "resource_drift": [{"address": "a.b"}]})[0][1]
    )
    bi_mat = str(soi(mot("aws_db_instance", ["delete"], {"password": "hunter2"}, None)))
    assert "hunter2" not in bi_mat
    try:
        soi({"values": {}})
    except ValueError:
        pass
    else:
        raise AssertionError("phải từ chối JSON của state")
    print("tự kiểm đạt")


def main():
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    p.add_argument("tep", nargs="?")
    p.add_argument("--tu-kiem", action="store_true")
    a = p.parse_args()
    if a.tu_kiem:
        tu_kiem()
        return 0
    if not a.tep:
        p.error("cần tệp plan dạng JSON")
    try:
        with open(a.tep, encoding="utf-8-sig") as f:
            dem, ra = soi(json.load(f))
    except (OSError, ValueError, AttributeError) as loi:
        print(f"Không đọc được: {loi}", file=sys.stderr)
        return 2
    print("Tổng:", ", ".join(f"{n} {k}" for k, n in dem.items()) or "không đổi gì")
    for muc, dia_chi, loi in ra:
        print(f"{muc}: {dia_chi}: {loi}")
    return 1 if any(m == "CHẶN" for m, _, _ in ra) else 0


if __name__ == "__main__":
    sys.exit(main())
