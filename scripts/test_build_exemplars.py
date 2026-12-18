#!/usr/bin/env python3
"""Kiểm công cụ exemplars: lược đồ, điểm, ca biên và tính khớp của exemplars/."""

import copy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_exemplars as b  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / b.SRC).read_text(encoding="utf-8"))
CATALOG = {
    p["id"]
    for p in json.loads((ROOT / "data/projects.json").read_text(encoding="utf-8"))[
        "projects"
    ]
}
SHA = "a" * 40


def item(**kw):
    e = {
        "id": "x-demo",
        "type": "ui",
        "name": "Demo",
        "repo": "o/n",
        "url": "https://github.com/o/n",
        "exemplar_of": "việc",
        "why_good": ["một", "hai"],
        "learn": ["a", "b"],
        "apply": "dùng",
        "avoid": "tránh",
        "license": "MIT",
        "stars": 10,
        "stars_date": "2026-12-18",
        "verified_ref": SHA,
        "verification_level": "code-read",
        "files_read": ["a", "b", "c"],
        "catalog_id": None,
        "sources": [f"https://github.com/o/n/blob/{SHA}/a"],
        "score_parts": {"fame": 2, "quality": 3, "transfer": 2, "rights": 2},
    }
    e.update(kw)
    return e


def errs(*items):
    return b.validate({"items": list(items)}, CATALOG)


class Validate(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(errs(item()), [])

    def test_score_below_threshold(self):
        self.assertTrue(
            any(
                "dưới ngưỡng" in x
                for x in errs(
                    item(
                        score_parts={
                            "fame": 1,
                            "quality": 1,
                            "transfer": 1,
                            "rights": 1,
                        }
                    )
                )
            )
        )

    def test_docs_read_caps_quality(self):
        self.assertTrue(
            any("docs-read" in x for x in errs(item(verification_level="docs-read")))
        )

    def test_quality_three_needs_three_files(self):
        self.assertTrue(
            any("ít nhất 3 file" in x for x in errs(item(files_read=["a"])))
        )

    def test_source_must_pin_sha(self):
        self.assertTrue(
            any(
                "ghim" in x
                for x in errs(item(sources=["https://github.com/o/n/blob/main/a"]))
            )
        )

    def test_bad_sha_and_dupe_id_and_catalog_id(self):
        self.assertTrue(
            any("verified_ref" in x for x in errs(item(verified_ref="abc")))
        )
        self.assertTrue(any("id trùng" in x for x in errs(item(), item())))
        self.assertTrue(
            any("catalog_id" in x for x in errs(item(catalog_id="khong-co-id")))
        )

    def test_hidden_unicode_rejected(self):
        self.assertTrue(any("Unicode" in x for x in errs(item(apply="dùng\u202etrái"))))

    def test_parts_range(self):
        self.assertTrue(
            any(
                "0-3" in x
                for x in errs(
                    item(
                        score_parts={
                            "fame": 4,
                            "quality": 3,
                            "transfer": 2,
                            "rights": 2,
                        }
                    )
                )
            )
        )


class Generated(unittest.TestCase):
    def test_data_valid(self):
        self.assertEqual(b.validate(DATA, CATALOG), [])

    def test_every_item_type_is_known_and_core_types_present(self):
        have = {e["type"] for e in DATA["items"]}
        self.assertTrue(have <= set(b.TYPES))
        self.assertTrue({"ui", "prompt", "code", "motion"} <= have)

    def test_matches_data(self):
        catalog_pf = {
            p["id"]: p.get("profile_anchor") or p["profile_path"]
            for p in json.loads(
                (ROOT / "data/projects.json").read_text(encoding="utf-8")
            )["projects"]
        }
        for rel, text in b.render(copy.deepcopy(DATA), catalog_pf).items():
            self.assertEqual((ROOT / rel).read_text(encoding="utf-8"), text, rel)


if __name__ == "__main__":
    unittest.main()
