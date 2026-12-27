#!/usr/bin/env python3
"""Kiểm công cụ exemplars: lược đồ, điểm, ca biên và tính khớp của exemplars/."""

import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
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

    def test_site_without_license_is_reference_only(self):
        ref = {"fame": 0, "quality": 3, "transfer": 2, "rights": 0}
        site = dict(
            type="site", industry="fnb", score_parts=ref, license="không có LICENSE"
        )
        # 5 điểm, rights 0, avoid có "không sao chép": hợp lệ
        self.assertEqual(errs(item(avoid="không sao chép mã hay ảnh", **site)), [])
        # thiếu lời dặn không sao chép: lỗi
        self.assertTrue(
            any("không sao chép" in x for x in errs(item(avoid="tránh", **site)))
        )
        # dưới 5 điểm vẫn lỗi
        low = dict(
            site, score_parts={"fame": 0, "quality": 2, "transfer": 2, "rights": 0}
        )
        self.assertTrue(
            any("dưới ngưỡng 5" in x for x in errs(item(avoid="không sao chép", **low)))
        )
        # loại khác không được hưởng ngoại lệ (5 điểm vẫn dưới ngưỡng 6)
        other = dict(type="ui", score_parts=ref)
        self.assertTrue(
            any(
                "dưới ngưỡng 6" in x
                for x in errs(item(avoid="không sao chép", **other))
            )
        )
        # site phải có industry hợp lệ; industry không dùng cho loại khác
        self.assertTrue(any("industry" in x for x in errs(item(type="site"))))
        self.assertTrue(any("industry" in x for x in errs(item(industry="fnb"))))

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

    def test_loose_sources_urls_and_dates_rejected(self):
        for change in (
            {"sources": [f"https://github.com/o/n/tree/{SHA}/a"]},
            {"sources": ["https://raw.githubusercontent.com/o/n/main/a"]},
            {"sources": [f"https://github.com/khac/repo/blob/{SHA}/a"]},
            {"url": "https://github.com/o/n/blob/main/a"},
            {"url": f"https://github.com/o/n/tree/{'b' * 40}/a"},
            {"stars_date": "hôm qua"},
            {"stars": True},
        ):
            self.assertTrue(errs(item(**change)), change)
        self.assertEqual(errs(item(url=f"https://github.com/o/n/tree/{SHA}/a")), [])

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

    def test_pages_link_every_pinned_source(self):
        page = "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "exemplars").glob("*.md"))
        for e in DATA["items"]:
            for s in e["sources"]:
                self.assertIn(f"(<{s}>)", page, e["id"])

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
            data = {"meta": {"as_of": "2026-01-01"}, "items": [item()]}
            (root / "data/projects.json").write_text('{"projects": []}', encoding="utf-8")
            (root / b.SRC).write_text(json.dumps(data), encoding="utf-8")
            self.assertEqual(run(root, "--check"), 1)
            self.assertEqual(run(root), 0)
            self.assertEqual(run(root, "--check"), 0)
            (root / "exemplars/thua.md").write_text("x", encoding="utf-8")
            self.assertEqual(run(root, "--check"), 1)
            (root / "exemplars/thua.md").unlink()
            data["items"][0]["stars"] = -1
            (root / b.SRC).write_text(json.dumps(data), encoding="utf-8")
            self.assertEqual(run(root, "--check"), 1)
            self.assertEqual(run(root), 1)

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
