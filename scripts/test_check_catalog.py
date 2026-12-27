"""Kiểm các sai lệch có thể làm catalog/CI báo xanh sai; không gọi mạng."""
import csv
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

spec = importlib.util.spec_from_file_location("check_catalog", Path(__file__).with_name("check_catalog.py"))
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class CatalogIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "data").mkdir()
        (self.root / "01-sample").mkdir()
        (self.root / "01-sample/README.md").write_text("# Sample\n\n## Evidence\n", encoding="utf-8")
        self.project = dict(id="sample", name="Sample", repo="owner/sample", category="tool", license="MIT",
                            stars=0, open_source=True, notes="Read source", section="01",
                            last_verified_at="2026-11-02", verified_ref="a" * 40, verification_level="code-read",
                            sources=["https://github.com/owner/sample"], profile_anchor="01-sample/README.md#evidence")
        self.data = dict(meta=dict(schema_version=2, snapshot_date="2026-11-02", categories=["tool"], count=1), projects=[self.project])
        self.write()

    def write(self):
        (self.root / "data/projects.json").write_text(json.dumps(self.data), encoding="utf-8")
        with (self.root / "data/projects.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(checker.CSV_FIELDS)
            writer.writerows(checker.csv_row(p) for p in self.data["projects"])

    def test_xt_milestone_reminder_handles_skipped_multiples(self):
        self.assertEqual(checker.xt_milestone_due(1113, 1100), None)
        self.assertEqual(checker.xt_milestone_due(1150, 1100), 1150)
        self.assertEqual(checker.xt_milestone_due(1212, 1100), 1200)
        self.assertEqual(checker.xt_milestone_due(1113, None), 1100)
        self.assertEqual(checker.xt_milestone_due(1113, True), 1100)
        self.assertEqual(checker.xt_milestone_due(30, None), None)

    def test_valid_fixture(self):
        self.assertEqual(checker.validate(self.root), [])

    def write_taxonomy(self, subs=None, categories=("tool",)):
        cats = {c: ({"subcategories": subs} if subs else {}) for c in categories}
        tax = dict(groups=dict(g=dict(label="Nhóm", categories=cats)), merged_categories={})
        (self.root / "data/taxonomy.json").write_text(json.dumps(tax), encoding="utf-8")

    def test_taxonomy_requires_registered_subcategory(self):
        self.write_taxonomy({"cli": "CLI"})
        self.assertTrue(any("subcategory thiếu" in e for e in checker.validate(self.root)))
        self.project["subcategory"] = "gui"
        self.write()
        self.assertTrue(any("subcategory thiếu" in e for e in checker.validate(self.root)))
        self.project["subcategory"] = "cli"
        self.write()
        self.assertEqual(checker.validate(self.root), [])

    def test_taxonomy_must_cover_every_category_once(self):
        self.write_taxonomy(categories=("tool", "ghost"))
        self.assertTrue(any("taxonomy lệch" in e for e in checker.validate(self.root)))

    def test_subcategory_rejected_where_category_has_none(self):
        self.write_taxonomy()
        self.project["subcategory"] = "cli"
        self.write()
        self.assertTrue(any("không có subcategory" in e for e in checker.validate(self.root)))

    def test_same_names_and_row_count_cannot_hide_changed_license(self):
        path = self.root / "data/projects.csv"
        path.write_text(path.read_text().replace(",MIT,", ",GPL-3.0,"), encoding="utf-8")
        self.assertTrue(any("từng ô" in e for e in checker.validate(self.root)))

    def test_stars_boolean_is_not_integer_measurement(self):
        self.project["stars"] = True
        self.write()
        self.assertTrue(any("stars" in e for e in checker.validate(self.root)))

    def test_missing_anchor_and_source_do_not_claim_code_read(self):
        self.project["profile_anchor"] = "01-sample/README.md#missing"
        self.project["sources"] = []
        self.write()
        errors = checker.validate(self.root)
        self.assertTrue(any("neo không tồn tại" in e for e in errors))
        self.assertTrue(any("nguồn" in e or "sources" in e for e in errors))

    def test_invalid_calendar_date_rejected(self):
        self.project["last_verified_at"] = "2026-02-30"
        self.write()
        self.assertTrue(any("ngày" in e for e in checker.validate(self.root)))

    def test_entity_ids_are_unique_even_when_names_differ(self):
        self.data["projects"].append(dict(self.project, name="Different entity"))
        self.data["meta"]["count"] = 2
        self.write()
        self.assertTrue(any("id trùng" in e for e in checker.validate(self.root)))

    def test_profile_cannot_escape_repository(self):
        self.project["profile_anchor"] = "../outside.md#evidence"
        self.write()
        self.assertTrue(any("nằm trong kho" in e for e in checker.validate(self.root)))

    def test_same_upstream_can_have_distinct_entities(self):
        # Khác danh mục thì được; cùng danh mục phải khai rõ là hai thành phần khác nhau.
        self.data["projects"].append(dict(self.project, id="sample-plugin", name="Sample plugin", category="plugin"))
        self.data["meta"].update(count=2, categories=["plugin", "tool"])
        self.write()
        self.assertEqual(checker.validate(self.root), [])
        self.data["projects"][1]["category"] = "tool"
        self.data["meta"]["categories"] = ["tool"]
        self.write()
        self.assertTrue(checker.validate(self.root))
        with mock.patch.object(checker, "REPO_NHIEU_HO_SO", {("owner/sample", "tool")}):
            self.assertEqual(checker.validate(self.root), [])

    def test_fenced_example_is_not_real_anchor(self):
        text = "# Heading\n```md\n## Example\n```\n## Real\n## Real\n"
        self.assertEqual(checker.markdown_anchors(text), {"heading", "real", "real-1"})

    def test_malformed_optional_values_fail_without_crashing(self):
        for field, value in [("section", []), ("verification_level", []), ("profile_anchor", "http://[")]:
            with self.subTest(field=field):
                original = self.project[field]
                self.project[field] = value
                self.write()
                self.assertTrue(checker.validate(self.root))
                self.project[field] = original
        self.data["meta"]["schema_version"] = "2"
        self.write()
        self.assertTrue(checker.validate(self.root))

    def test_null_handoff_fields_report_validation_errors(self):
        handoff = dict(meta=None, items=[dict(id="XT-H-001", date="2026-11-02", column="deeper",
                                            stored_ref=["01 §1"], profile_anchors=None, xt_ids=None)])
        (self.root / "data/xt-handoff.json").write_text(json.dumps(handoff), encoding="utf-8")
        errors = checker.validate(self.root)
        self.assertTrue(any("profile_anchors" in e for e in errors))
        self.assertTrue(any("xt_ids" in e for e in errors))
        self.assertTrue(any("meta" in e for e in errors))

    def test_metadata_contract_rejects_missing_or_wrong_values(self):
        for field, value in [("snapshot_date", "2026-02-30"), ("count", None), ("schema_version", 3)]:
            with self.subTest(field=field):
                original = self.data["meta"][field]
                self.data["meta"][field] = value
                self.write()
                self.assertTrue(checker.validate(self.root))
                self.data["meta"][field] = original
        del self.data["meta"]["snapshot_date"]
        self.write()
        self.assertTrue(checker.validate(self.root))

    def test_present_optional_fields_cannot_hide_invalid_types(self):
        for field, value in [("verification_level", None), ("sources", None), ("verified_ref", "bad"), ("repo", "chủ/repo")]:
            with self.subTest(field=field):
                original = self.project[field]
                self.project[field] = value
                self.write()
                self.assertTrue(checker.validate(self.root))
                self.project[field] = original

    def test_binary_profile_reports_error_instead_of_crash(self):
        (self.root / "01-sample/binary.bin").write_bytes(b"\xff\xfe")
        self.project["profile_anchor"] = "01-sample/binary.bin#evidence"
        self.write()
        self.assertTrue(any("UTF-8" in e for e in checker.validate(self.root)))

    def test_nested_short_fence_does_not_invent_anchor(self):
        text = "````md\n```\n## Fake\n```\n````\n## Real\n"
        self.assertEqual(checker.markdown_anchors(text), {"real"})

    def test_html_examples_and_comments_are_not_real_anchors(self):
        text = '`<a id="inline"></a>`\n<!-- <a id="comment"></a> -->\n<a id="real"></a>\n'
        self.assertEqual(checker.markdown_anchors(text), {"real"})

    def test_null_byte_in_path_reports_error(self):
        self.project["profile_anchor"] = "01-sample/%00#evidence"
        self.write()
        self.assertTrue(any("đường dẫn" in e for e in checker.validate(self.root)))

    def errors_with(self, **change):
        """Lỗi báo ra khi đổi vài trường của hồ sơ mẫu."""
        old = dict(self.project)
        self.project.update(change)
        self.write()
        out = checker.validate(self.root)
        self.project.clear()
        self.project.update(old)
        self.write()
        return out

    def test_each_bad_field_is_reported(self):
        cases = {
            "category chưa đăng ký": dict(category="la"),
            "cần repo hoặc url": dict(repo=None, url=None),
            "url không hợp lệ": dict(url="ftp://x"),
            "bị cắt giữa chừng": dict(license="MIT (trừ thư mục "),
            "lệch ngoặc": dict(license="Apache-2.0 (trừ enterprise: license thươ"),
            "license hạn chế": dict(license="BUSL-1.1"),
            "notes mất phần đầu": dict(notes="; ★ 1/1/2026"),
            "summary cần": dict(summary="Ngắn."),
            "trường lạ maintainance": dict(maintainance="archived"),
            "mà maintenance không phải archived": dict(notes="Mẫu. Đã lưu trữ trên GitHub (search API, 2026-12-27)."),
            "license rỗng": dict(license=""),
            "maintenance phải thuộc": dict(maintenance=["archived"]),
            "integration cần": dict(integration=[{}]),
            "last_verified_at ở tương lai": dict(last_verified_at="2999-01-01"),
            "last_verified_at sau meta.snapshot_date": dict(last_verified_at="2026-11-03"),
            "cần profile_path hoặc profile_anchor": dict(profile_anchor=None, verification_level="unassessed"),
            "thiếu file": dict(profile_anchor="01-sample/KHONG.md#a"),
        }
        for message, change in cases.items():
            with self.subTest(message):
                found = self.errors_with(**change)
                self.assertTrue(any(message in e for e in found), found)
        self.assertEqual(checker.validate(self.root), [])

    def test_valid_new_fields_pass(self):
        self.assertEqual(self.errors_with(summary="Công cụ mẫu dùng để thử bộ kiểm.", maintenance="archived",
                                          integration=["cli", "docker"], license="LGPL-2.1+"), [])

    def test_restricted_license_names(self):
        for lic in ("Functional Source License 1.1", "Creative Commons Attribution-NonCommercial 4.0", "SSPLv1", "BSL 1.1",
                    "Giấy phép BUSL-1.1", "không có LICENSE"):
            self.assertTrue(any("license hạn chế" in e for e in self.errors_with(license=lic)), lic)
        for lic in ("BSL-1.0", "CC BY-SA 4.0", "Không có LICENSE gốc; license trong từng skill"):
            self.assertEqual(self.errors_with(license=lic), [], lic)

    def test_fields_match_schema(self):
        schema = json.loads((Path(checker.__file__).parents[1] / "data/projects.schema.json").read_text(encoding="utf-8"))
        item = schema["properties"]["projects"]["items"]
        self.assertEqual(set(item["properties"]), checker.FIELDS)
        self.assertIs(item["additionalProperties"], False)

    def test_maintenance_checked_at_is_a_date(self):
        self.data["meta"]["maintenance_checked_at"] = "27/12/2026"
        self.write()
        self.assertTrue(any("maintenance_checked_at" in e for e in checker.validate(self.root)))

    def test_restricted_license_is_fine_when_not_open_source(self):
        self.assertEqual(self.errors_with(license="BUSL-1.1", open_source=False), [])

    def test_same_repo_twice_in_one_category_is_rejected(self):
        self.data["projects"].append(dict(self.project, id="sample-2", name="Sample 2", repo="Owner/Sample"))
        self.data["meta"]["count"] = 2
        self.write()
        self.assertTrue(any("2 hồ sơ cùng danh mục" in e for e in checker.validate(self.root)))

    def test_duplicate_name_and_missing_csv_row(self):
        self.data["projects"].append(dict(self.project, id="sample-2", repo="owner/other"))
        self.data["meta"]["count"] = 2
        (self.root / "data/projects.json").write_text(json.dumps(self.data), encoding="utf-8")
        found = checker.validate(self.root)
        self.assertTrue(any("tên rỗng hoặc trùng" in e for e in found))
        self.assertTrue(any("CSV có 1 dòng" in e for e in found))

    def test_empty_catalog_is_not_ok(self):
        self.data.update(projects=[])
        self.data["meta"]["count"] = 0
        self.write()
        self.assertIn("projects rỗng", checker.validate(self.root))

    def test_discovery_must_not_list_profiled_repo(self):
        path = self.root / "data/discovery.json"
        path.write_text(json.dumps(dict(entries=[dict(repo="Owner/Sample")])), encoding="utf-8")
        self.assertTrue(any("đã có hồ sơ" in e for e in checker.validate(self.root)))
        path.write_text(json.dumps(dict(meta=dict(count=2), entries=[dict(repo="owner/new")])), encoding="utf-8")
        self.assertTrue(any("meta.count 2" in e for e in checker.validate(self.root)))
        path.write_text(json.dumps(dict(entries=[dict(repo="owner/new")])), encoding="utf-8")
        self.assertEqual(checker.validate(self.root), [])

    def test_exit_code_follows_errors(self):
        """Cổng CI chỉ nhìn mã thoát, nên phải thử đúng đường lệnh."""
        def run():
            return subprocess.run([sys.executable, "-I", str(Path(checker.__file__)), "--root", str(self.root)],
                                  capture_output=True, text=True, check=False)
        self.assertEqual(run().returncode, 0)
        self.project["license"] = "khác CSV"
        (self.root / "data/projects.json").write_text(json.dumps(self.data), encoding="utf-8")
        bad = run()
        self.assertEqual(bad.returncode, 1, bad.stdout)
        self.assertIn("CSV", bad.stdout)


class CatalogViewsTests(unittest.TestCase):
    """build_catalog_views --check phải đỏ khi trang sinh ra bị sửa, thiếu hoặc thừa."""

    def run_views(self, *extra):
        script = Path(__file__).with_name("build_catalog_views.py")
        return subprocess.run([sys.executable, "-I", str(script), "--root", str(self.root), *extra],
                              capture_output=True, text=True, check=False).returncode

    def test_check_detects_every_kind_of_drift(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "data").mkdir()
        rows = [dict(id=i, name=i, category="tool", section="01", stars=n, open_source=True, profile_path="01-a/README.md",
                     notes=f"Ghi chú {i}. Thêm.", **extra)
                for i, n, extra in (("it-sao", 1, dict(summary="Câu mô tả viết tay của hồ sơ này.")), ("nhieu-sao", 9, {}))]
        tax = dict(groups=dict(g=dict(label="Nhóm", categories=dict(tool={}))))
        (self.root / "data/projects.json").write_text(json.dumps(dict(projects=rows)), encoding="utf-8")
        (self.root / "data/taxonomy.json").write_text(json.dumps(tax), encoding="utf-8")
        self.assertEqual(self.run_views("--check"), 1)
        self.assertEqual(self.run_views(), 0)
        self.assertEqual(self.run_views("--check"), 0)
        page = self.root / "catalog/g/tool.md"
        text = page.read_text(encoding="utf-8")
        self.assertLess(text.index("nhieu-sao"), text.index("it-sao"))
        self.assertIn("Câu mô tả viết tay của hồ sơ này.", text)
        self.assertNotIn("Ghi chú it-sao", text)
        self.assertIn("Ghi chú nhieu-sao.", text)
        page.write_text(text + "x", encoding="utf-8")
        self.assertEqual(self.run_views("--check"), 1)
        page.write_text(text, encoding="utf-8")
        (page.parent / "thua.md").write_text("x", encoding="utf-8")
        self.assertEqual(self.run_views("--check"), 1)


if __name__ == "__main__":
    unittest.main()
