"""Kiểm rằng check_links.py đỏ với liên kết hỏng và không báo nhầm ví dụ trong khối mã."""

import contextlib
import importlib.util
import io
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

spec = importlib.util.spec_from_file_location(
    "check_links", Path(__file__).with_name("check_links.py")
)
cl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cl)


class LinkTests(unittest.TestCase):
    """Dựng cây nhỏ rồi kiểm từng loại."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.goc = Path(self.tmp.name)
        (self.goc / "a").mkdir()
        self.b = self.goc / "b.md"
        self.b.write_text(
            '# Đo, rồi `sửa`\n\n## Mục [x](y)\n\n## Lặp\n\n## Lặp\n\n<a id="tay"></a>\n',
            encoding="utf-8",
        )
        cl.neo.cache_clear()

    def loi(self, text):
        p = self.goc / "a" / "t.md"
        p.write_text(text, encoding="utf-8")
        return cl.kiem_tep(p, self.goc)

    def test_dung(self):
        self.assertEqual(
            self.loi(
                "[1](../b.md#đo-rồi-sửa) [2](../b.md#mục-x) [3](../b.md#lặp-1) [4](../b.md#tay)"
                f" [5](https://x.y/z#q) [6](mailto:a@b.c) [7]({cl.KHO}b.md#lặp) [8](#t)\n# T\n"
            ),
            [],
        )

    def test_hong(self):
        self.assertEqual(len(self.loi("[1](b.md) [2](../b.md#lặp-2) [3](#khong)\n")), 3)
        self.assertEqual(len(self.loi(f"[1]({cl.KHO}khong.md) ![2](anh.png)\n")), 2)

    def test_trong_o_bang_va_long_nhau(self):
        self.assertEqual(len(self.loi("| [a [b]](sai.md) | [c](../b.md) |\n")), 1)

    def test_moi_dang_lien_ket(self):
        (self.goc / "a b.md").write_text("x", encoding="utf-8")
        (self.goc / "c(1).md").write_text("x", encoding="utf-8")
        self.assertEqual(
            self.loi("[1](<../a b.md>) [2](../b.md 't') [3](../c(1).md) [4][r]\n\n[r]: ../b.md\n<a href=\"../b.md\">x</a>\n"),
            [],
        )
        for hong in (
            "[1](<../k k.md>)",
            "[2](../k.md 't')",
            "[4][r]\n\n[r]: ../k.md",
            "<a href=\"../k.md\">x</a>",
            "<img alt=\"\" src='../k.png'>",
            "https://github.com/www-donghanhcungban-org/stored/tree/main/khong".join(("[5](", ")")),
        ):
            self.assertEqual(len(self.loi(hong + "\n")), 1, hong)

    def test_ma_thoat(self):
        def chay(goc):
            with mock.patch.object(cl, "ROOT", goc), contextlib.redirect_stdout(io.StringIO()):
                return cl.main()

        subprocess.run(["git", "init", "-q", str(self.goc)], check=True)
        self.assertEqual(chay(self.goc), 1)  # b.md có [x](y) hỏng trong tiêu đề
        self.b.write_text("# Ổn\n", encoding="utf-8")
        cl.neo.cache_clear()
        self.assertEqual(chay(self.goc), 0)
        self.b.unlink()
        self.assertEqual(chay(self.goc), 1)  # không có tệp nào để kiểm

    def test_ma_khong_tinh(self):
        self.assertEqual(self.loi("`[a](sai.md)` và\n```md\n[a](sai.md)\n```\n"), [])
        self.assertEqual(len(self.loi("```md\nx\n```\n[a](sai.md)\n")), 1)
        self.assertEqual(len(self.loi("```md\nx\n`````\n[a](sai.md)\n")), 1)


if __name__ == "__main__":
    unittest.main()
