#!/usr/bin/env python3
"""Soi bản kế hoạch Terraform/OpenTofu dạng JSON trước khi áp.

    terraform show -json tfplan > plan.json      (tệp này chứa bí mật: đừng commit)
    python3 soi_plan.py plan.json
    python3 soi_plan.py --tu-kiem

Chỉ in địa chỉ và tên thuộc tính, không in giá trị. Mã thoát: 0 không có mục
CHẶN, 1 có mục CHẶN, 2 không đọc được. Không thấy gì KHÔNG có nghĩa là an toàn:
khối lồng nhau (luật hết hạn, versioning) và giá trị chưa biết lúc lập kế hoạch
không được soi.
"""

import argparse
import ipaddress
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

CUM_K8S = r"(eks|kubernetes|container)_cluster$"
MAY_CSDL = r"(postgresql|mysql|mariadb)\w*_server$|database_cluster$"
LOI_BAN_CSDL = "đổi bản chính của CSDL, không hạ lại được"
LOI_BAN_K8S = (
    "nâng bản Kubernetes, thường không lùi được (EKS: một bản nhỏ, trong 7 ngày)"
)

# Đổi tại chỗ nhưng áp lại mã cũ không hoàn tác được:
# (thuộc tính, loại tài nguyên, điều kiện nhận giá trị trước, sau, tên máy CSDL; lời báo).
MOT_CHIEU = [
    (
        "backup_retention_period",
        "",
        lambda a, b, _: giam(a, b) or (so(b) == 0 and so(a) not in (None, 0)),
        "xóa backup tự động cũ hơn hạn mới; về 0 là xóa hết",
    ),
    (
        "retention_in_days",
        "",
        lambda a, b, _: giam(a, b) or (so(a) == 0 and (so(b) or 0) > 0),
        "xóa nhật ký cũ hơn",
    ),
    ("engine_version", "", lambda a, b, may: khac_ban(a, b, may), LOI_BAN_CSDL),
    ("version", MAY_CSDL, lambda a, b, may: khac_ban(a, b, may), LOI_BAN_CSDL),
    ("database_version", "", lambda a, b, _: bool(a and b), LOI_BAN_CSDL),
    ("version", CUM_K8S, lambda a, b, _: khac_ban(a, b, "k8s"), LOI_BAN_K8S),
    ("kubernetes_version", "", lambda a, b, _: khac_ban(a, b, "k8s"), LOI_BAN_K8S),
    ("min_master_version", "", lambda a, b, _: khac_ban(a, b, "k8s"), LOI_BAN_K8S),
    (
        "allocated_storage",
        "",
        lambda a, b, _: (so(b) or 0) > (so(a) or 0),
        "ổ chỉ tăng, không thu lại được",
    ),
    (
        "deletion_protection",
        "",
        lambda a, b, _: a is True and b is not True,
        "gỡ khóa chống xóa",
    ),
    (
        "skip_final_snapshot",
        "",
        lambda a, b, _: a is not True and b is True,
        "xóa sau này sẽ không có bản chụp cuối",
    ),
    (
        "force_destroy",
        "",
        lambda a, b, _: a is not True and b is True,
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


def ban_chinh(x, may):
    """Phần số làm nên bản chính: PostgreSQL 15.4 → 15, MySQL 8.4.3 → 8.4, MariaDB 10.11.6 → 10.11."""
    phan = re.findall(r"\d+", str(x or ""))
    if ten := re.match(r"[A-Za-z]{2,}", str(x or "")):  # OpenSearch_2.11
        return [ten[0].lower(), *phan[:1]]
    if re.search(r"redis|valkey", may):
        mot_so = True
    elif re.search(r"postgres|^pg$", may) or (not may and len(phan) <= 2):
        mot_so = bool(phan) and int(phan[0]) >= 10
    else:
        mot_so = False
    return phan[:1] if mot_so else phan[:2]


def khac_ban(a, b, may):
    """So phần chung, vì mã có thể chỉ ghi '8.0' còn bản thật là '8.0.39'."""
    a, b = ban_chinh(a, may), ban_chinh(b, may)
    n = min(len(a), len(b))
    return a[:n] != b[:n]


TUONG_LUA = re.compile(r"security_group|security_rule|secgroup|firewall|network_acl")
KHOI_VAO = ("ingress", "inbound_rule", "inbound", "security_rule", "rule")
KHOI_RA = ("egress", "outbound_rule", "outbound")
# Đổi mấy thuộc tính này không làm luật mở thêm.
KHONG_XET = {
    "description",
    "name",
    "id",
    "arn",
    "tags",
    "tags_all",
    "timeouts",
    "priority",
    "rule_no",
    "rule_number",
    "security_group_rule_id",
}


def la_nguon_mo(x, khoa):
    """Một chuỗi có nghĩa là 'từ bất kỳ đâu' hay không."""
    if not isinstance(x, str):
        return False
    if x.lower() in ("*", "any", "internet"):  # Azure; ở đích và cổng thì '*' vô hại
        return khoa.startswith("source") and "address" in khoa
    try:
        # /1 cũng tính: hai dải /1 cộng lại là cả internet
        return "/" in x and ipaddress.ip_network(x, strict=False).prefixlen <= 1
    except ValueError:
        return False


def co_nguon_mo(x, khoa=""):
    if isinstance(x, dict):
        dau, cuoi = x.get("start_ip_address"), x.get("end_ip_address")
        try:  # tường lửa của CSDL Azure khai bằng dải địa chỉ
            if (
                int(ipaddress.ip_address(cuoi)) - int(ipaddress.ip_address(dau))
                >= 2**31
            ):
                return True
        except ValueError:
            pass
        return any(
            co_nguon_mo(v, k)
            for k, v in x.items()
            if not k.startswith(("dest", *KHOI_RA))
        )
    if isinstance(x, list):
        return any(co_nguon_mo(v, khoa) for v in x)
    return la_nguon_mo(x, khoa)


def cho_vao(luat):
    """Luật chiều vào, loại cho phép, đang bật."""
    chu = [str(luat.get(k) or "").lower() for k in ("direction", "type")]
    if luat.get("egress") is True or any(c.startswith(("out", "egress")) for c in chu):
        return False
    viec = [str(luat.get(k) or "").lower() for k in ("access", "rule_action", "action")]
    if any(v in ("deny", "drop", "reject", "block") for v in viec):
        return False
    return not (luat.get("deny") and not luat.get("allow")) and not luat.get("disabled")


def gon(x):
    """Bỏ phần không làm luật rộng ra, để đổi mô tả hay thêm một IP lẻ không bị báo là mở mới."""
    if not isinstance(x, dict):
        return x
    ra = {}
    for k, v in x.items():
        if k in KHONG_XET or v in (None, "", [], {}):
            continue
        if isinstance(v, list) and all(isinstance(i, str) for i in v):
            mo = sorted(i for i in v if la_nguon_mo(i, k))
            if not mo and re.search(r"cidr|source|src|prefix_list", k):
                continue
            v = mo or sorted(v)
        elif isinstance(v, list):
            v = [gon(i) for i in v]
        ra[k] = gon(v)
    return ra


def luat_mo(loai, x):
    """Tập các luật vào đang mở cho cả internet của một tài nguyên."""
    if "egress" in loai:
        return set()
    khoi = [k for k in KHOI_VAO if isinstance(x.get(k), list)]
    if khoi or any(isinstance(x.get(k), list) for k in KHOI_RA):
        cac = [d for k in khoi for d in x[k] if isinstance(d, dict)]
    else:
        cac = [x]  # tài nguyên tự nó là một luật
    return {
        json.dumps(gon(d), sort_keys=True) for d in cac if cho_vao(d) and co_nguon_mo(d)
    }


def soi(plan):
    """Trả (đếm hành động, danh sách (mức, địa chỉ, lời))."""
    if not isinstance(plan, dict):
        raise ValueError("không giống JSON của `show -json <tệp plan>`")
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
        elif viec == {"create", "forget"}:
            dem["tạo mới và bỏ cái cũ khỏi state"] += 1
            ra.append(
                (
                    "CHẶN",
                    dia_chi,
                    "TẠO CÁI MỚI và bỏ cái cũ khỏi state: cái cũ vẫn chạy, vẫn tính tiền"
                    + ("; dữ liệu không tự chuyển sang" if quy else ""),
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
            may = str(truoc.get("engine") or "").lower()
            if not may and re.search(MAY_CSDL, loai):
                may = loai
            for cot, chi_loai, dung, loi in MOT_CHIEU:
                if (
                    cot not in truoc
                    or not re.search(chi_loai, loai)
                    or (isinstance(chua_biet, dict) and chua_biet.get(cot))
                ):
                    continue
                a, b = truoc.get(cot), sau.get(cot)
                if a != b and dung(a, b, may):
                    ra.append(("CHẶN", dia_chi, f"một chiều: {cot}, {loi}"))
        elif viec == {"create"}:
            dem["tạo"] += 1
        elif not viec or not viec <= {"no-op", "read"}:
            dem["không rõ"] += 1
            ten = ", ".join(sorted(map(str, viec))) or "(trống)"
            ra.append(("CHẶN", dia_chi, f"hành động script chưa biết: {ten}; tự đọc"))
        if viec & {"create", "update"}:
            if TUONG_LUA.search(loai) and luat_mo(loai, sau) - luat_mo(loai, truoc):
                ra.append(
                    (
                        "CHẶN",
                        dia_chi,
                        "mở thêm luật vào cho cả internet; kiểm cổng nào",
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
    mot_chieu = lambda c, a, b, loai="aws_db_instance", **k: muc(  # noqa: E731
        mot(loai, ["update"], {c: a, **k}, {c: b, **k})
    )
    assert mot_chieu("backup_retention_period", 7, 0) and not mot_chieu(
        "backup_retention_period", 7, 14
    )
    assert mot_chieu("backup_retention_period", 30, 1)
    assert mot_chieu("engine_version", "15.4", "16.1") and not mot_chieu(
        "engine_version", "15.4", "15.7"
    )
    assert mot_chieu("retention_in_days", 0, 30), (
        "0 ở CloudWatch là giữ mãi, đổi thành 30 là xóa bớt"
    )
    assert mot_chieu("deletion_protection", True, False)
    for a, b, may, bao in (
        ("8.0.39", "8.4.3", "mysql", True),
        ("8.0.39", "8.4.3", "", True),
        ("8.0.39", "8.0.40", "mysql", False),
        ("8.0", "8.0.39", "mysql", False),
        ("10.6.14", "10.11.6", "mariadb", True),
        ("11.4", "11.8", "mariadb", True),
        ("9.5.25", "9.6.24", "postgres", True),
        ("15.4", "15.7", "aurora-postgresql", False),
        ("15.4", "16.1", "aurora-postgresql", True),
        ("5.7.mysql_aurora.2.11.1", "8.0.mysql_aurora.3.04.0", "aurora-mysql", True),
        ("7.0", "7.1", "redis", False),
        ("OpenSearch_2.11", "OpenSearch_2.13", "", False),
        ("OpenSearch_2.11", "OpenSearch_3.1", "", True),
    ):
        k = {"engine": may} if may else {}
        assert bool(mot_chieu("engine_version", a, b, **k)) is bao, (a, b, may)
    for loai, cot, a, b, bao in (
        ("aws_eks_cluster", "version", "1.33", "1.34", True),
        ("aws_eks_node_group", "version", "1.33", "1.34", False),
        ("azurerm_kubernetes_cluster", "kubernetes_version", "1.32.4", "1.33.1", True),
        ("google_container_cluster", "min_master_version", "1.32.4", "1.32.6", False),
        ("azurerm_postgresql_flexible_server", "version", "14", "16", True),
        ("azurerm_mysql_flexible_server", "version", "8.0.21", "8.4", True),
        (
            "google_sql_database_instance",
            "database_version",
            "POSTGRES_15",
            "POSTGRES_17",
            True,
        ),
        ("aws_lambda_layer_version", "version", "1", "2", False),
    ):
        assert bool(mot_chieu(cot, a, b, loai)) is bao, (loai, cot, a, b)

    luat = lambda cong, *dai: {
        "from_port": cong,
        "to_port": cong,
        "cidr_blocks": [*dai],
    }  # noqa: E731
    sg = lambda a, b: muc(  # noqa: E731
        mot("aws_security_group", ["update"], {"egress": ra, **a}, {"egress": ra, **b})
    )
    moi, ra = "0.0.0.0/0", [luat(0, "0.0.0.0/0")]
    vao = lambda *x: {"ingress": [*x]}  # noqa: E731
    assert sg(vao(), vao(luat(5432, moi))), "egress mở sẵn không được che ingress mới"
    assert sg(vao(luat(443, moi)), vao(luat(443, moi), luat(22, moi)))
    assert sg(vao(), vao(luat(22, "0.0.0.0/1", "128.0.0.0/1")))
    assert not sg(vao(), vao(luat(22, "10.0.0.0/8")))
    assert not sg(
        vao(luat(443, moi)), vao({**luat(443, moi, "1.2.3.4/32"), "description": "a"})
    )
    assert not muc(
        mot("aws_security_group", ["create"], None, {"ingress": [], "egress": ra})
    )
    az = {"direction": "Inbound", "access": "Allow", "source_address_prefix": "*"}
    az_ra = {"destination_address_prefix": "*", "source_port_range": "*"}
    for loai, x, bao in (
        ("aws_security_group_rule", {"type": "ingress", **luat(22, moi)}, True),
        ("aws_security_group_rule", {"type": "egress", **luat(22, moi)}, False),
        ("aws_vpc_security_group_ingress_rule", {"cidr_ipv6": "::/0"}, True),
        ("aws_vpc_security_group_egress_rule", {"cidr_ipv4": moi}, False),
        ("aws_network_acl_rule", {"egress": True, "cidr_block": moi}, False),
        ("aws_network_acl_rule", {"rule_action": "deny", "cidr_block": moi}, False),
        ("azurerm_network_security_rule", {**az, **az_ra}, True),
        (
            "azurerm_network_security_rule",
            {**az, "source_address_prefix": "Internet"},
            True,
        ),
        ("azurerm_network_security_rule", {**az, "access": "Deny"}, False),
        ("azurerm_network_security_rule", {**az, "direction": "Outbound"}, False),
        (
            "azurerm_network_security_rule",
            {**az, **az_ra, "source_address_prefix": "10.0.0.0/8"},
            False,
        ),
        ("azurerm_network_security_group", {"security_rule": [az]}, True),
        (
            "azurerm_mssql_firewall_rule",
            {"start_ip_address": "0.0.0.0", "end_ip_address": "255.255.255.255"},
            True,
        ),
        (
            "google_compute_firewall",
            {
                "direction": "INGRESS",
                "allow": [{"ports": ["22"]}],
                "source_ranges": [moi],
            },
            True,
        ),
        (
            "google_compute_firewall",
            {"direction": "EGRESS", "destination_ranges": [moi]},
            False,
        ),
        ("linode_firewall", {"inbound": [], "outbound": [{"ipv4": [moi]}]}, False),
        ("linode_firewall", {"inbound": [{"ipv4": [moi]}], "outbound": []}, True),
        (
            "digitalocean_firewall",
            {
                "inbound_rule": [{"port_range": "22", "source_addresses": [moi]}],
                "outbound_rule": [],
            },
            True,
        ),
    ):
        assert bool(muc(mot(loai, ["create"], None, x))) is bao, (loai, x)
    doi_cong = mot("aws_security_group_rule", ["update"], luat(443, moi), luat(22, moi))
    assert muc(doi_cong), "luật đã mở mà đổi cổng là mở cổng mới"

    for viec in (["create", "forget"], ["forget", "create"]):
        assert "cái cũ vẫn chạy" in muc(mot("aws_instance", viec, {}, {}))[0][1]
    assert "chưa biết" in muc(mot("aws_instance", ["hien-la"], {}, {}))[0][1]
    assert muc(mot("aws_instance", ["read"], {}, {})) == []
    assert muc({"resource_changes": [], "complete": False})[0][0] == "CHẶN"
    assert (
        "ngoài mã"
        in muc({"resource_changes": [], "resource_drift": [{"address": "a.b"}]})[0][1]
    )
    bi_mat = str(soi(mot("aws_db_instance", ["delete"], {"password": "hunter2"}, None)))
    assert "hunter2" not in bi_mat
    for la in ({"values": {}}, None, [], "x", 1):
        try:
            soi(la)
        except ValueError:
            continue
        raise AssertionError(f"phải từ chối {la!r}: không phải JSON của plan")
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
    except (OSError, ValueError, AttributeError, TypeError) as loi:
        print(f"Không đọc được: {loi}", file=sys.stderr)
        return 2
    print("Tổng:", ", ".join(f"{n} {k}" for k, n in dem.items()) or "không đổi gì")
    for muc, dia_chi, loi in ra:
        print(f"{muc}: {dia_chi}: {loi}")
    return 1 if any(m == "CHẶN" for m, _, _ in ra) else 0


if __name__ == "__main__":
    sys.exit(main())
