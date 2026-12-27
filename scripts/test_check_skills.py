"""Kiểm rằng check_skills.py thật sự đỏ với từng loại lỗi; không gọi mạng."""

import contextlib
import importlib.util
import io
import json
import shutil
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "check_skills", Path(__file__).with_name("check_skills.py")
)
ks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ks)
MAU = ks.ROOT / "kho-rag"


class SkillTests(unittest.TestCase):
    """Chép skill mẫu, làm hỏng một chỗ, bộ kiểm phải nói đúng chỗ đó."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        goc = Path(self.tmp.name)
        self.d = goc / "skills" / "kho-rag"
        shutil.copytree(MAU, self.d)
        shutil.copytree(ks.ROOT.parent / "recipes", goc / "recipes")
        self.addCleanup(setattr, ks, "ROOT", ks.ROOT)
        ks.ROOT = goc / "skills"

    def sua(self, ten, a, b):
        p = self.d / ten
        s = p.read_text(encoding="utf-8")
        self.assertIn(a, s)
        p.write_text(s.replace(a, b, 1), encoding="utf-8")

    def do(self, doan):
        loi = ks.kiem(self.d)
        self.assertTrue(any(doan in x for x in loi), loi)

    def test_mau_sach(self):
        self.assertEqual(ks.kiem(self.d), [])

    def test_dau_trang(self):
        self.sua("SKILL.md", "name: kho-rag", "name: kho-khac")
        self.do("khác tên thư mục")
        self.sua("SKILL.md", "Dùng khi", "Khi")
        self.do("description thiếu 'Dùng khi'")

    def test_muc_va_buoc(self):
        self.sua("SKILL.md", "## Bẫy", "## Lưu ý")
        self.do("mục cấp hai thiếu")
        self.sua("SKILL.md", "Xong khi:", "Xong:")
        self.do("'Xong khi:'")

    def test_lien_ket(self):
        them = (
            "\n[a](../x.md) [b](references/mat.md) [c](references/nguon.md#khong-co)\n"
        )
        p = self.d / "SKILL.md"
        p.write_text(p.read_text(encoding="utf-8") + them, encoding="utf-8")
        self.do("ra ngoài thư mục")
        self.do("liên kết hỏng")
        self.do("neo không có thật")

    def test_lien_ket_ve_kho(self):
        them = (
            f"\n[a]({ks.KHO}recipes/khong-co.md) [b]({ks.KHO}recipes/README.md#sai)\n"
        )
        p = self.d / "SKILL.md"
        p.write_text(p.read_text(encoding="utf-8") + them, encoding="utf-8")
        self.do("liên kết hỏng")
        self.do("neo không có thật")

    def test_nguon_va_eval(self):
        self.sua("references/nguon.md", "`f4baed7`", "main")
        self.sua("references/nguon.md", "`973ba41`", "main")
        self.sua("references/nguon.md", "`80d5f7b`", "main")
        self.do("nguon.md cần ít nhất 3 dòng")
        p = self.d / "evals" / "evals.json"
        e = json.loads(p.read_text(encoding="utf-8"))
        e["evals"] = e["evals"][:1]
        p.write_text(json.dumps(e), encoding="utf-8")
        self.do("ít nhất 3 tình huống")

    def test_script_hong(self):
        p = next((self.d / "scripts").glob("*.py"))
        p.write_text("raise SystemExit(3)\n", encoding="utf-8")
        self.do("--tu-kiem hỏng")

    def test_goi_cai(self):
        g = ks.ROOT.parent / ".claude-plugin"
        g.mkdir()
        g.joinpath("marketplace.json").write_text(
            json.dumps({"plugins": [{"skills": ["./skills/kho-ma"]}]}), encoding="utf-8"
        )
        loi = ks.kiem_goi([self.d])
        self.assertEqual(len(loi), 2, loi)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(ks.main([]), 1)

    def test_neo_tieng_viet(self):
        ra = ks.neo("# A\n## 5. Đo, rồi sửa\n```\n# khong\n```\n## A\n")
        self.assertEqual(ra, {"a", "5-đo-rồi-sửa", "a-1"})


if __name__ == "__main__":
    unittest.main()
