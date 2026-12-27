#!/usr/bin/env python3
"""Kiểm thang điểm kho áp dụng: ca biên license, trần, ngưỡng và tính khớp của adoption/."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_adoption as b  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def rec(**kw):
    base = {
        "id": "x",
        "name": "x",
        "category": "harness-pack",
        "license": "MIT",
        "open_source": True,
        "notes": "Skill có CLI.",
        "verification_level": "code-read",
    }
    base.update(kw)
    return base


class Rights(unittest.TestCase):
    def test_permissive(self):
        for lic in (
            "MIT",
            "Apache-2.0",
            "BSD-3-Clause",
            "CC0-1.0",
            "Unlicense",
            "MIT OR Apache-2.0",
        ):
            self.assertEqual(b.rights(rec(license=lic)), 2, lic)

    def test_copyleft_or_partial(self):
        for lic in (
            "GPL-3.0",
            "AGPL-3.0",
            "MPL-2.0",
            "CC-BY-4.0",
            "MIT (repo; 50 file mang license riêng)",
        ):
            self.assertEqual(b.rights(rec(license=lic)), 1, lic)

    def test_full_names_and_prefixes(self):
        cases = {
            "The MIT License": 2,
            "Song giấy phép MIT hoặc Apache-2.0": 2,
            "Kép MIT hoặc Apache License 2.0": 2,
            "PostgreSQL": 2,
            "Boost Software License 1.0": 2,
            "BSL-1.0": 2,
            "BSD-3-Clause hoặc giấy phép thương mại": 2,
            "MIT OR GPL-2.0": 2,
            "GNU General Public License v3.0": 1,
            "GNU Affero General Public License v3": 1,
            "Mozilla Public License 2.0": 1,
            "CC BY-SA 4.0": 1,
            "AGPL-3.0 hoặc giấy phép thương mại": 1,
        }
        for lic, want in cases.items():
            self.assertEqual(b.rights(rec(license=lic)), want, lic)

    def test_permissive_core_with_other_part_is_partial(self):
        for lic in (
            "MIT (ngoài packages/backend/src/ee); ee theo Lightdash Source Available License",
            "MIT (lõi) + OpenShorts Commercial License cho thư mục cloud/",
            "Apache-2.0 (core); AGPL-3.0-only (Studio)",
            "Apache-2.0 + Mastra Enterprise License cho thư mục `ee/`",
            "Apache License 2.0 có sửa đổi",
            "MIT (mã); CC BY-NC-SA 4.0 (nội dung)",
            "Apache-2.0 ngoài tsl; Timescale License trong tsl",
            "Apache-2.0 OR MIT (lõi); tính năng Pro cần khóa thương mại",
            "Apache-2.0 cho mã; ChatGLM-6B Model License cho trọng số",
            "MIT (CodeShield); LICENSE gốc và model theo Llama Community License",
            "MIT; apps/web theo Tailwind UI License, không phải nguồn mở",
            "MIT (mã ứng dụng); bpmn-js theo giấy phép bpmn.io",
        ):
            self.assertEqual(b.rights(rec(license=lic)), 1, lic)

    def test_brand_or_permissive_parts_stay_permissive(self):
        for lic in (
            "MIT OR Apache-2.0 cho mã; tài sản thương hiệu có điều khoản riêng",
            "MIT cho Core; tên và logo GDevelop không theo MIT",
            "MIT (đóng góp ký CLA)",
            "MIT (mã) + CC-BY-4.0 (nội dung)",
            "CC0-1.0 (LICENSE); nêu Community Specification License 1.0 cho đặc tả",
        ):
            self.assertEqual(b.rights(rec(license=lic)), 2, lic)

    def test_no_rights(self):
        for lic in (
            None,
            "",
            "proprietary",
            "CC-BY-NC-4.0",
            "BUSL-1.1",
            "Elastic-2.0",
            "MIT + Commons Clause",
            "Không có LICENSE (mặc định giữ mọi quyền)",
        ):
            self.assertEqual(b.rights(rec(license=lic)), 0, lic)
        self.assertEqual(b.rights(rec(open_source=False)), 0)


class Score(unittest.TestCase):
    def test_docs_read_ceiling_is_six(self):
        s = b.score(rec(verification_level="docs-read"))
        self.assertEqual(s["score"], 6)

    def test_code_read_clean_tier_a(self):
        self.assertEqual(b.score(rec())["score"], 9)

    def test_archived_cap(self):
        for state in ("archived", "unmaintained"):
            s = b.score(rec(maintenance=state))
            self.assertEqual(s["score"], 5)
            self.assertTrue(s["caps"])
            self.assertTrue(s["flags"])

    def test_words_in_notes_do_not_set_maintenance(self):
        for notes in (
            "Skill có CLI. README không ghi deprecated.",
            "Skill có CLI; 21 skill cũ trong deprecated/.",
            "Skill có CLI; repo chưa archived.",
        ):
            self.assertEqual(b.score(rec(notes=notes))["score"], 9, notes)

    def test_star_source_is_not_an_integration_surface(self):
        def applicability(**kw):
            return b.score(rec(**kw))["breakdown"]["applicability"]

        self.assertEqual(applicability(notes="★ 1/1/2026: 10 (GitHub API)."), 2)
        self.assertEqual(applicability(notes="★ 10 (GitHub search API)."), 2)
        self.assertEqual(applicability(notes="Có API REST; ★ 10 (GitHub API)."), 3)
        self.assertEqual(applicability(notes="★ 10 (GitHub API).", integration=["sdk"]), 3)

    def test_license_flags_follow_license_field(self):
        mit = rec(notes='Catalog cũ ghi "không có LICENSE"; mã chép kèm không có license riêng.')
        self.assertEqual(b.score(mit)["flags"], [])
        self.assertIn("không có license rõ", b.score(rec(license=None))["flags"])
        weights = rec(license="MIT (mã); trọng số theo model card (chưa xác minh)")
        self.assertIn("có điểm ghi (chưa xác minh)", b.score(weights)["flags"])
        ee = rec(license="MIT (lõi); ee/ theo giấy phép thương mại")
        self.assertIn("có phần mang license riêng", b.score(ee)["flags"])

    def test_no_rights_cap(self):
        s = b.score(rec(license="proprietary", verification_level="checks-run"))
        self.assertLessEqual(s["score"], 7)

    def test_bounds(self):
        low = b.score(
            rec(
                category="learning",
                license=None,
                verification_level=None,
                maintenance="archived",
            )
        )
        self.assertGreaterEqual(low["score"], 1)
        high = b.score(rec(verification_level="checks-run"))
        self.assertEqual(high["score"], 10)

    def test_tier_c_docs_only_below_threshold(self):
        self.assertLess(
            b.score(rec(category="learning", verification_level="docs-read"))["score"],
            b.THRESHOLD,
        )


class Generated(unittest.TestCase):
    def test_only_threshold_and_up(self):
        data = json.loads((ROOT / b.DATA_PATH).read_text(encoding="utf-8"))
        self.assertTrue(data["items"])
        self.assertTrue(all(b.THRESHOLD <= i["score"] <= 10 for i in data["items"]))
        self.assertEqual(data["meta"]["kept"], len(data["items"]))
        ids = [i["id"] for i in data["items"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_summary_says_something(self):
        for i in json.loads((ROOT / b.DATA_PATH).read_text(encoding="utf-8"))["items"]:
            self.assertRegex(i["summary"], r"[^\W\d_]{2,}.*[^\W\d_]{2,}", i["id"])
            self.assertNotRegex(i["summary"], r"^Đọc (mã|đặc tả|tài liệu|README)\b|\b(?=[a-f]*\d)[a-f0-9]{10,}\b", i["id"])

    def test_check_exit_code(self):
        def run(root, *extra):
            return subprocess.run(
                [sys.executable, "-I", b.__file__, "--root", str(root), *extra],
                capture_output=True,
                check=False,
            ).returncode

        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "data").mkdir()
            row = rec(profile_path="01-a/README.md", summary="Hồ sơ mẫu để thử bộ sinh.")
            data = {"meta": {"snapshot_date": "2026-01-01"}, "projects": [row]}
            tax = {"groups": {"g": {"label": "G", "categories": {"harness-pack": {}}}}}
            (root / "data/projects.json").write_text(json.dumps(data), encoding="utf-8")
            (root / "data/taxonomy.json").write_text(json.dumps(tax), encoding="utf-8")
            self.assertEqual(run(root, "--check"), 1)
            self.assertEqual(run(root), 0)
            self.assertEqual(run(root, "--check"), 0)
            (root / "adoption/thua.md").write_text("x", encoding="utf-8")
            self.assertEqual(run(root, "--check"), 1)
            self.assertEqual(run(root), 0)
            top = root / "adoption/TOP.md"
            top.write_text(top.read_text(encoding="utf-8") + "x", encoding="utf-8")
            self.assertEqual(run(root, "--check"), 1)

    def test_matches_data(self):
        for rel, text in b.build(ROOT).items():
            self.assertEqual((ROOT / rel).read_text(encoding="utf-8"), text, rel)


if __name__ == "__main__":
    unittest.main()
