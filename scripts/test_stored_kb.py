#!/usr/bin/env python3
"""Kiểm thư viện stored_kb: nạp dữ liệu, lọc, tìm không dấu, so sánh, danh sách kiểm, CLI."""

import contextlib
import copy
import io
import json
import os
from pathlib import Path
import pickle
import subprocess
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
        self.assertLess(both, one)
        self.assertLess(len(one), len(LIB.items))
        self.assertEqual(LIB.search("zzzkhongco", limit=None), [])
        self.assertEqual(LIB.search("agent zzzkhongco", limit=None), [])

    def test_short_words_match_word_starts_only(self):
        ids = [i.id for i in LIB.search("rag", limit=None)]
        self.assertTrue(ids)
        for wrong in ("fragma-ui", "dsh-superagent"):
            self.assertNotIn(wrong, ids)
        inner = core._weigh(["ultra"], [("hypultrax", 5, True), ("ultra", 1, False)])
        self.assertEqual(inner, 1)
        self.assertEqual(core._weigh(["rag"], [("fragma", 5, True)]), 0)
        self.assertEqual(core._weigh(["gram"], [("fragrama", 5, True)]), 1)
        self.assertEqual(core._weigh(["rag"], [("ultrarag", 5, True)]), 5)
        self.assertEqual(core._weigh(["rag"], [("ultrarag", 3, False)]), 0)
        self.assertEqual(core._weigh(["ui"], [("gui", 5, True)]), 0)
        self.assertEqual(core._weigh(["c++"], [("lap trinh c++ co ban", 1, False)]), 1)

    def test_unknown_filter_names_raise(self):
        for call in (
            lambda: LIB.search(group="ai-agent"),
            lambda: LIB.search(category=["rag", "khong-co"]),
            lambda: LIB.categories("zzz"),
            lambda: LIB.exemplars(type="zzz"),
            lambda: LIB.search(limit=-1),
            lambda: LIB.exemplars(limit=-1),
        ):
            with self.assertRaises(ValueError):
                call()
        self.assertEqual(LIB.search(group=[], limit=None), [])

    def test_valid_but_empty_category_is_not_an_error(self):
        empty = {c for cs in LIB.meta["taxonomy"].values() for c in cs} - set(LIB.categories())
        self.assertTrue(empty)
        for c in empty:
            self.assertEqual(LIB.search(category=c), [])
        self.assertEqual(run("search", "--category", min(empty))[0], 0)

    def test_name_ending_with_the_word_is_on_the_first_page(self):
        for query, ids in (
            ("pdf", ("ocrmypdf", "verapdf-library")),
            ("lint", ("eslint-eslint", "oxlint", "stylelint", "textlint")),
            ("test", ("pytest", "vitest")),
        ):
            top = [i.id for i in LIB.search(query)]
            for x in ids:
                self.assertIn(x, top, query)

    def test_limit_zero_is_empty(self):
        self.assertEqual(LIB.search(limit=0), [])

    def test_category_and_evidence_filters(self):
        every = LIB.search(limit=None)
        self.assertTrue(any(i.evidence == 0 for i in every))
        read = LIB.search(min_evidence=3, limit=None)
        self.assertTrue(read)
        self.assertTrue(all(i.evidence >= 3 for i in read))
        some = LIB.search(category="rag", limit=None)
        self.assertTrue(some)
        self.assertEqual({i.category for i in some}, {"rag"})

    def test_items_copy_pickle_and_hash(self):
        it = LIB.items[0]
        for other in (copy.copy(it), copy.deepcopy(it), pickle.loads(pickle.dumps(it))):
            self.assertEqual(other, it)
            self.assertEqual(len({it, other}), 1)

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
        for level, words in ((0, "Không có quyền tái dùng rõ"), (1, "copyleft")):
            it = next(i for i in LIB.items if i.rights == level)
            self.assertTrue(any(words in x for x in LIB.checklist(it.id)), it.id)
        flagged = next(i for i in LIB.items if i.flags)
        self.assertTrue(any(flagged.flags[0] in x for x in LIB.checklist(flagged.id)))

    def test_limit(self):
        self.assertEqual(len(LIB.search(limit=3)), 3)


class Cli(unittest.TestCase):
    def test_search_json(self):
        code, out, _ = run("--json", "search", "agent", "--limit", "2")
        self.assertEqual(code, 0)
        self.assertLessEqual(len(json.loads(out)), 2)

    def test_search_flags_reach_the_library(self):
        cases = (
            (["--group", "ai-agents"], dict(group="ai-agents")),
            (["--category", "rag"], dict(category="rag")),
            (["--min-score", "8"], dict(min_score=8)),
            (["--reuse", "permissive"], dict(reuse="permissive")),
            (["--min-evidence", "3"], dict(min_evidence=3)),
            (["--exclude-flagged"], dict(exclude_flagged=True)),
        )
        everything = len(LIB.items)
        for args, kw in cases:
            code, out, _ = run("--json", "search", "--limit", "9999", *args)
            self.assertEqual(code, 0)
            got = [i["id"] for i in json.loads(out)]
            self.assertEqual(got, [i.id for i in LIB.search(limit=None, **kw)], args)
            self.assertLess(len(got), everything, args)

    def test_wrong_names_exit_2(self):
        for args in (
            ("search", "agent", "--group", "ai-agent"),
            ("categories", "--group", "zzz"),
            ("exemplars", "--type", "site", "--industry", "zzz"),
            ("search", "--limit", "-1"),
        ):
            code, out, err = run(*args)
            self.assertEqual((code, out), (2, ""), args)
            self.assertIn("lỗi", err)

    def test_checklist_command(self):
        code, out, _ = run("checklist", LIB.items[0].id)
        self.assertEqual(code, 0)
        self.assertGreaterEqual(out.count("\n- ") + 1, 5)

    def test_closed_pipe_is_quiet(self):
        p = subprocess.Popen(
            [sys.executable, "-m", "stored_kb", "--json", "search", "--limit", "500"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env={**os.environ, "PYTHONPATH": str(ROOT / "src")},
        )
        p.stdout.readline()
        p.stdout.close()
        self.assertEqual(p.stderr.read(), b"")
        p.stderr.close()
        self.assertEqual(p.wait(), 0)

    def test_show_unknown(self):
        code, _, err = run("show", "khong-co-id-nay")
        self.assertEqual(code, 2)
        self.assertIn("lỗi", err)

    def test_groups(self):
        code, out, _ = run("groups")
        self.assertEqual(code, 0)
        self.assertIn("ai-agents", out)


class Exemplars(unittest.TestCase):
    def test_loaded_and_threshold(self):
        ex = LIB.exemplars(limit=None, min_score=0)
        self.assertTrue(ex)
        meta = LIB.exemplar_meta
        for e in ex:
            ref = e["type"] == "site" and e["score_parts"]["rights"] == 0
            floor = meta["threshold_ref"] if ref else meta["threshold"]
            self.assertTrue(floor <= e["score"] <= 10, e["id"])
        self.assertEqual(meta["count"], len(ex))
        # mặc định (min_score=None) giữ đúng mọi mẫu của kho, kể cả mẫu site chỉ tham khảo bố cục
        self.assertEqual(len(LIB.exemplars(limit=None)), len(ex))
        # reuse="open" loại mẫu rights 0
        self.assertTrue(
            all(
                e["score_parts"]["rights"] >= 1
                for e in LIB.exemplars(reuse="open", limit=None)
            )
        )

    def test_type_filter_and_all_four_types(self):
        for t in sorted({e["type"] for e in LIB.exemplars(limit=None)}):
            res = LIB.exemplars(type=t, limit=None)
            self.assertTrue(res, t)
            self.assertTrue(all(e["type"] == t for e in res))

    def test_industry_filter_only_for_site(self):
        sites = LIB.exemplars(type="site", limit=None)
        self.assertTrue(sites)
        for ind in sorted({e["industry"] for e in sites}):
            res = LIB.exemplars(industry=ind, limit=None)
            self.assertTrue(res, ind)
            self.assertTrue(
                all(e["type"] == "site" and e["industry"] == ind for e in res)
            )
        with self.assertRaises(ValueError):
            LIB.exemplars(industry="khong-co-nganh", limit=None)
        code, out, _ = run(
            "--json",
            "exemplars",
            "--type",
            "site",
            "--industry",
            sites[0]["industry"],
            "--limit",
            "1",
        )
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)[0]["industry"], sites[0]["industry"])

    def test_reuse_filter(self):
        res = LIB.exemplars(reuse="permissive", limit=None)
        self.assertTrue(res)
        self.assertTrue(all(e["score_parts"]["rights"] == 2 for e in res))
        self.assertLess(
            len(res), len(LIB.exemplars(limit=None))
        )  # mẫu license riêng bị loại

    def test_query_diacritics_and_all_tokens(self):
        a = {e["id"] for e in LIB.exemplars("chuyển động", limit=None)}
        b = {e["id"] for e in LIB.exemplars("chuyen dong", limit=None)}
        self.assertEqual(a, b)
        self.assertTrue(
            {e["id"] for e in LIB.exemplars("spring reduced", limit=None)}
            < {e["id"] for e in LIB.exemplars("spring", limit=None)}
        )
        self.assertEqual(LIB.exemplars("spring zzzkhongco", limit=None), [])

    def test_every_exemplar_has_pinned_sources(self):
        for e in LIB.exemplars(limit=None):
            self.assertRegex(e["verified_ref"], r"^[0-9a-f]{40}$")
            self.assertTrue(
                all(e["verified_ref"] in s for s in e["sources"] if "/blob/" in s)
            )

    def test_bad_reuse(self):
        with self.assertRaises(ValueError):
            LIB.exemplars(reuse="x")

    def test_cli(self):
        code, out, _ = run("--json", "exemplars", "--type", "ui", "--limit", "2")
        self.assertEqual(code, 0)
        self.assertLessEqual(len(json.loads(out)), 2)
        first = LIB.exemplars(type="ui", limit=1)[0]["id"]
        code, out, _ = run("exemplar", first)
        self.assertEqual(code, 0)
        self.assertIn("Vì sao hay", out)
        code, _, err = run("exemplar", "khong-co")
        self.assertEqual(code, 2)
        self.assertIn("lỗi", err)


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
