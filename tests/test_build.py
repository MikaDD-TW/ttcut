import ast, re, shutil, subprocess, tempfile, unittest, pathlib
from tests.common import CODE, ROOT, build


def skeleton(code):
    """The program with every piece of text blanked out: only the logic is left."""
    tree = ast.parse(code)
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.ClassDef, ast.Module)) and ast.get_docstring(n) is not None:
            n.body = n.body[1:] or [ast.Pass()]
        if isinstance(n, ast.JoinedStr):
            n.values = [v for v in n.values if isinstance(v, ast.FormattedValue)]
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, str):
            n.value = "text"
    return ast.dump(tree)


def page(code):
    return re.search(r'^HTML = r"""(.*?)"""$', code, re.S | re.M).group(1)


class Build(unittest.TestCase):
    def test_files_on_disk_are_current(self):
        for path, code in CODE.values():
            self.assertTrue(path.exists(), f"{path.name} missing: run build.py")
            self.assertEqual(path.read_bytes(), code.encode("utf-8"), f"{path.name}: run build.py")

    def test_both_languages_share_the_same_logic(self):
        self.assertEqual(skeleton(CODE["zh"][1]), skeleton(CODE["en"][1]))

    def test_both_pages_have_the_same_elements(self):
        ids = [re.findall(r'\bid="([^"]+)"', page(CODE[k][1])) for k in ("zh", "en")]
        self.assertEqual(*ids)
        self.assertEqual(len(ids[0]), len(set(ids[0])), "duplicate id")

    @unittest.skipUnless(shutil.which("node"), "node not installed")
    def test_page_scripts_parse(self):
        for lang, (_, code) in CODE.items():
            js = "\n".join(re.findall(r"<script[^>]*>(.*?)</script>", page(code), re.S))
            self.assertGreater(len(js), 1000)
            with tempfile.TemporaryDirectory() as d:
                f = pathlib.Path(d) / "page.js"
                f.write_text(js, encoding="utf-8")
                r = subprocess.run(["node", "--check", str(f)], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, f"{lang}: {r.stderr[:400]}")

    def test_english_build_has_no_chinese_text(self):
        code = CODE["en"][1]
        left = [l.strip() for l in code.split("\n") if re.search("[\u4e00-\u9fff]", l)]
        self.assertEqual(left, [])

    def test_marks(self):
        src = "a\n#@zh\n一\n#@en\none\ntwo\n#@end\nx ⟦二¦2⟧ y"
        self.assertEqual(build.expand(src, "zh"), "a\n一\nx 二 y")
        self.assertEqual(build.expand(src, "en"), "a\none\ntwo\nx 2 y")
        for bad in ("⟦a", "⟦a¦b", "a⟧", "#@en", "#@zh\n#@end", "#@zh\n#@en", "#@zh\n#@zh"):
            with self.assertRaises(build.BuildError, msg=bad):
                build.expand(bad, "zh")

    def test_launchers_are_identical(self):
        self.assertEqual((ROOT / "ttcut.bat").read_bytes(), (ROOT / "ttcut_EN.bat").read_bytes())
