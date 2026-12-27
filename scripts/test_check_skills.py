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
        self.do("bước 1 cần đúng một 'Xong khi:'")

    def test_xong_khi_don_vao_mot_buoc(self):
        """Tổng số vẫn khớp nhưng một bước hai cái, bước khác không có cái nào."""
        p = self.d / "SKILL.md"
        s = p.read_text(encoding="utf-8")
        dau, sau = s.split("Xong khi:", 1)
        p.write_text(dau + "Xong:" + sau.replace("Xong khi:", "Xong khi: a. Xong khi:", 1), encoding="utf-8")
        self.do("bước 1 cần đúng một")
        self.do("bước 2 cần đúng một")

    def them(self, ten, chu):
        p = self.d / ten
        p.write_text(p.read_text(encoding="utf-8") + chu, encoding="utf-8")

    def test_so_buoc(self):
        p = self.d / "SKILL.md"
        s = p.read_text(encoding="utf-8")
        qt = ks.phan(s, "Quy trình")
        p.write_text(s.replace(qt, "\n1. Làm. Xong khi: có tệp.\n\n"), encoding="utf-8")
        self.do("Quy trình có 1 bước")

    def test_do_dai(self):
        self.them("SKILL.md", "x" * ks.MAX_SKILL)
        self.do(f"tối đa {ks.MAX_SKILL}")
        self.them("references/nguon.md", "x" * ks.MAX_REF)
        self.do(f"dài hơn {ks.MAX_REF}")

    def test_mo_ta_dai_va_yaml(self):
        self.sua("SKILL.md", "Dùng khi", "x" * ks.MAX_DESC + " Dùng khi")
        self.do("description ")
        self.assertTrue(any("ký tự, cần 150" in x for x in ks.kiem(self.d)))
        p = self.d / "SKILL.md"
        s = p.read_text(encoding="utf-8")
        mo_ta = ks.dau_trang(s)["description"]
        p.write_text(s.replace(mo_ta, "Dùng khi a: b. Keywords: c"), encoding="utf-8")
        self.do("phải bọc trong dấu nháy")

    def test_bay_va_danh_sach_kiem(self):
        p = self.d / "SKILL.md"
        s = p.read_text(encoding="utf-8")
        bay = ks.phan(s, "Bẫy")
        s = s.replace(bay, "\n- a\n- b\n- c\n\n").replace("- [ ] ", "- ")
        p.write_text(s, encoding="utf-8")
        self.do("Bẫy cần ít nhất 4 ý")
        self.do("danh sách đánh dấu")

    def test_tham_khao(self):
        for i in range(6):
            (self.d / "references" / f"thua{i}.md").write_text("# Thừa\n", encoding="utf-8")
        self.do("references/thua0.md không được SKILL.md nhắc tới")
        self.do("cần 2–5 tệp tham khảo")
        shutil.rmtree(self.d / "references")
        self.do("đang có 0")

    def test_lien_ket_kieu_khac(self):
        """Liên kết có tiêu đề, kiểu tham chiếu, HTML và trong references cũng phải kiểm."""
        for chu in (
            '[a](references/mat1.md "tiêu đề")',
            "[a]: references/mat2.md",
            '<a href="references/mat3.md">a</a>',
            f"[a]({ks.KHO_THU_MUC}recipes/mat4)",
        ):
            self.them("SKILL.md", f"\n{chu}\n")
        for i in range(1, 5):
            self.do(f"mat{i}")
        self.them("references/nguon.md", "\n[a](mat5.md)\n")
        self.do("nguon.md: liên kết hỏng: mat5.md")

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
        e["evals"][0]["assertions"] = "một chuỗi dài không phải danh sách"
        e["skill_name"] = "kho-khac"
        p.write_text(json.dumps(e), encoding="utf-8")
        self.do("dưới 3 tiêu chí")
        self.do("skill_name khác tên thư mục")

    def test_script_hong(self):
        p = next((self.d / "scripts").glob("*.py"))
        p.write_text("# --tu-kiem\nraise SystemExit(3)\n", encoding="utf-8")
        self.do("--tu-kiem hỏng")
        p.write_text("print('lờ tham số')\n", encoding="utf-8")
        self.do("chưa có --tu-kiem")
        con = p.parent / "con"
        con.mkdir()
        (con / "la.py").write_text("# --tu-kiem\n", encoding="utf-8")
        self.do("scripts/la.py không được nhắc tới")

    def test_goi_cai(self):
        g = ks.ROOT.parent / ".claude-plugin"
        g.mkdir()
        g.joinpath("marketplace.json").write_text(
            json.dumps({"plugins": [{"skills": ["./skills/kho-ma"]}]}), encoding="utf-8"
        )
        self.assertEqual(len(ks.kiem_goi([self.d])), 2)

    def chay(self):
        """Mã thoát và chữ in ra của main() trên cây tạm."""
        with contextlib.redirect_stdout(io.StringIO()) as ra:
            ma = ks.main([])
        return ma, ra.getvalue()

    def test_main_do_vi_tung_ly_do(self):
        """Cây tạm phải xanh trước, rồi mỗi lần chỉ hỏng một chỗ."""
        muc_luc = ks.ROOT / "README.md"
        muc_luc.write_text("[a](kho-rag/SKILL.md)\n", encoding="utf-8")
        g = ks.ROOT.parent / ".claude-plugin"
        g.mkdir()
        goi = g / "marketplace.json"
        dung = json.dumps({"plugins": [{"skills": ["./skills/kho-rag"]}]})
        goi.write_text(dung, encoding="utf-8")
        self.assertEqual(self.chay(), (0, "OK: 1 skill\n"))
        goi.write_text(json.dumps({"plugins": []}), encoding="utf-8")
        self.assertIn("có trong 0 gói", self.chay()[1])
        self.assertEqual(self.chay()[0], 1)
        goi.write_text(dung, encoding="utf-8")
        muc_luc.write_text("", encoding="utf-8")
        self.assertIn("chưa có trong skills/README.md", self.chay()[1])
        self.assertEqual(self.chay()[0], 1)
        muc_luc.write_text("[a](kho-rag/SKILL.md)\n", encoding="utf-8")
        (ks.ROOT / "rag-moi").mkdir()
        ma, chu = self.chay()
        self.assertEqual(ma, 1)
        self.assertIn("rag-moi", chu)

    def test_neo_tieng_viet(self):
        ra = ks.neo("# A\n## 5. Đo, rồi sửa\n```\n# khong\n```\n## A\n")
        self.assertEqual(ra, {"a", "5-đo-rồi-sửa", "a-1"})


if __name__ == "__main__":
    unittest.main()
