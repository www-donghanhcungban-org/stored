#!/usr/bin/env python3
"""Kiểm thang điểm kho áp dụng: ca biên license, trần, ngưỡng và tính khớp của adoption/."""

import json
from pathlib import Path
import sys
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
        s = b.score(rec(notes="Skill có CLI; repo archived."))
        self.assertEqual(s["score"], 5)
        self.assertTrue(s["caps"])

    def test_no_rights_cap(self):
        s = b.score(rec(license="proprietary", verification_level="checks-run"))
        self.assertLessEqual(s["score"], 7)

    def test_bounds(self):
        low = b.score(
            rec(
                category="learning",
                license=None,
                verification_level=None,
                notes="archived",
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
        data = json.loads((ROOT / "adoption/adoption.json").read_text(encoding="utf-8"))
        self.assertTrue(data["items"])
        self.assertTrue(all(b.THRESHOLD <= i["score"] <= 10 for i in data["items"]))
        self.assertEqual(data["meta"]["kept"], len(data["items"]))
        ids = [i["id"] for i in data["items"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_matches_data(self):
        for rel, text in b.build(ROOT).items():
            self.assertEqual((ROOT / rel).read_text(encoding="utf-8"), text, rel)


if __name__ == "__main__":
    unittest.main()
