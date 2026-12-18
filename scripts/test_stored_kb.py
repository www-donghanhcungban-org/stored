#!/usr/bin/env python3
"""Kiểm thư viện stored_kb: nạp dữ liệu, lọc, tìm không dấu, so sánh, danh sách kiểm, CLI."""

import contextlib
import io
import json
from pathlib import Path
import sys
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import stored_kb  # noqa: E402
from stored_kb import cli, core  # noqa: E402

LIB = stored_kb.load()


def run(*args):
    buf, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(err):
        code = cli.main(list(args))
    return code, buf.getvalue(), err.getvalue()


class Basics(unittest.TestCase):
    def test_loaded(self):
        self.assertEqual(len(LIB.items), LIB.meta["kept"])
        self.assertTrue(all(i.score >= LIB.meta["threshold"] for i in LIB.items))

    def test_fold(self):
        self.assertEqual(core.fold("Đánh giá Bộ Nhớ"), "danh gia bo nho")

    def test_filters(self):
        res = LIB.search(
            group="ai-agents",
            min_score=8,
            reuse="permissive",
            min_evidence=3,
            limit=None,
        )
        self.assertTrue(res)
        for i in res:
            self.assertEqual(i.group, "ai-agents")
            self.assertGreaterEqual(i.score, 8)
            self.assertEqual(i.rights, 2)
            self.assertGreaterEqual(i.evidence, 3)

    def test_min_score_below_threshold_is_empty_of_new(self):
        self.assertTrue(all(i.score >= 6 for i in LIB.search(min_score=1, limit=None)))

    def test_exclude_flagged(self):
        self.assertTrue(
            all(not i.flags for i in LIB.search(exclude_flagged=True, limit=None))
        )

    def test_search_diacritics_insensitive_and_all_tokens(self):
        a = {i.id for i in LIB.search("bo nho", limit=None)}
        b = {i.id for i in LIB.search("bộ nhớ", limit=None)}
        self.assertEqual(a, b)
        both = {i.id for i in LIB.search("agent memory", limit=None)}
        one = {i.id for i in LIB.search("agent", limit=None)}
        self.assertLessEqual(both, one)

    def test_name_match_ranks_first(self):
        top = LIB.search(LIB.items[0].name, limit=1)[0]
        self.assertEqual(top.id, LIB.items[0].id)

    def test_bad_reuse(self):
        with self.assertRaises(ValueError):
            LIB.search(reuse="x")

    def test_get_and_compare_and_checklist(self):
        ids = [i.id for i in LIB.items[:2]]
        rows = LIB.compare(ids)
        self.assertEqual([r["id"] for r in rows], ids)
        self.assertGreaterEqual(len(LIB.checklist(ids[0])), 5)
        with self.assertRaises(KeyError):
            LIB.get("khong-co-id-nay")

    def test_checklist_warns_on_weak_items(self):
        weak = next(i for i in LIB.items if i.evidence == 0)
        self.assertTrue(any("mới đọc tài liệu" in x for x in LIB.checklist(weak.id)))

    def test_limit(self):
        self.assertEqual(len(LIB.search(limit=3)), 3)


class Cli(unittest.TestCase):
    def test_search_json(self):
        code, out, _ = run("--json", "search", "agent", "--limit", "2")
        self.assertEqual(code, 0)
        self.assertLessEqual(len(json.loads(out)), 2)

    def test_show_unknown(self):
        code, _, err = run("show", "khong-co-id-nay")
        self.assertEqual(code, 2)
        self.assertIn("lỗi", err)

    def test_groups(self):
        code, out, _ = run("groups")
        self.assertEqual(code, 0)
        self.assertIn("ai-agents", out)


class Packaging(unittest.TestCase):
    def test_pyproject(self):
        meta = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        self.assertEqual(meta["project"]["dependencies"], [])
        self.assertEqual(meta["project"]["version"], stored_kb.__version__)
        self.assertTrue((ROOT / meta["project"]["readme"]).exists())
        self.assertIn(
            "data/*.json", meta["tool"]["setuptools"]["package-data"]["stored_kb"]
        )


if __name__ == "__main__":
    unittest.main()
