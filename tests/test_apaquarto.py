"""zh_apa.lua and build.py of mentor-writing. All names and works are invented."""
import contextlib
import importlib.util
import io
import shutil
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

SKILL = Path(__file__).resolve().parent.parent / "skills/mentor-writing"
QUARTO = shutil.which("quarto")
spec = importlib.util.spec_from_file_location("apaquarto_build", SKILL / "scripts/build.py")
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)

# [text]{.c pre="..."} becomes the Cite that citeproc leaves, with its prefix
CITE = """return {{ Span = function(s)
  if s.classes:includes("c") then
    return pandoc.Cite(s.content, {pandoc.Citation("k", "NormalCitation", pandoc.Inlines(s.attributes.pre or ""))})
  end
end }}"""


@unittest.skipUnless(QUARTO, "Quarto is not installed")
class Filter(unittest.TestCase):
    """The filter runs after citeproc, so the input is what citeproc prints."""

    def convert(self, cases):
        """cases: list of (markdown, wanted plain text). One pandoc run for all."""
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "cite.lua").write_text(CITE, encoding="utf-8")
            (Path(d) / "in.md").write_text("\n\n".join(c[0] for c in cases) + "\n", encoding="utf-8")
            done = subprocess.run([QUARTO, "pandoc", "in.md", "--lua-filter", "cite.lua", "--lua-filter",
                                   str(SKILL / "templates/zh_apa.lua"), "-t", "plain", "--wrap=none"],
                                  cwd=d, capture_output=True, encoding="utf-8")
        self.assertEqual(done.returncode, 0, done.stderr)
        got = [b.replace("\u00a0", " ") for b in done.stdout.strip().split("\n\n")]
        self.assertEqual(len(got), len(cases), got)
        for (source, want), text in zip(cases, got):
            with self.subTest(source):
                self.assertEqual(text, want)

    def refs(self, cases):
        self.convert([(f"::: {{#ref-w{i}}}\n{a}\n:::", b) for i, (a, b) in enumerate(cases)])

    def test_keywords(self):
        self.convert([
            ("*關鍵詞*: 測驗, 信度, item response theory", "關鍵詞：測驗、信度、item response theory"),
            ("*關鍵詞*: growth curve model, 測驗, SEM", "關鍵詞：growth curve model、測驗、SEM"),
            ("關鍵詞的分析用了 1,200 篇，見下。", "關鍵詞的分析用了 1,200 篇，見下。"),  # not the keyword line
        ])

    def test_commas_of_a_bracket(self):
        self.convert([
            # Latin names: half-width, whatever the letters
            ("甲[(Björnvik, 1969; Lorden, 1960)]{.c}。", "甲（Björnvik, 1969；Lorden, 1960）。"),
            ("甲[(O'Brannon, 1970; van der Lorden, 2010a, 2010b)]{.c}。", "甲（O’Brannon, 1970；van der Lorden, 2010a, 2010b）。"),
            ("甲[(Smithe 等, 2020; Lorden 與 Novak, 1968, 頁 3)]{.c}。", "甲（Smithe 等人, 2020；Lorden 與 Novak, 1968, 頁 3）。"),
            ("甲[(參見 Lorden, 1960)]{.c pre=參見}。", "甲（參見 Lorden, 1960）。"),
            ("甲[Smithe 等 (2020, p. 3)]{.c}說。", "甲Smithe 等人（2020, p. 3）說。"),
            # Chinese names: full-width
            ("甲[(王小明 與 李大華, 2020a, 2020b)]{.c}。", "甲（王小明與李大華，2020a，2020b）。"),
            ("甲[(陳一., 2018, 頁 3)]{.c}。", "甲（陳一，2018，頁 3）。"),
            ("王小明[(2020, 頁 3)]{.c}說。", "王小明（2020，頁 3）說。"),  # [-@key, 頁 3]
            ("甲[(R&D 中心, 2018)]{.c}。", "甲（R&D 中心，2018）。"),
            # both in one bracket: each work keeps its own kind
            ("甲[(Lorden, 1960; 王小明, 2020)]{.c}。", "甲（Lorden, 1960；王小明，2020）。"),
            ("甲[(王小明, 2020; Björnvik, 1969, p. 3)]{.c}。", "甲（王小明，2020；Björnvik, 1969, p. 3）。"),
        ])

    def test_reference_dates(self):
        self.refs([
            ("王小明. (2020). 測驗一. *虛構學報*, *1*(2), 3--9.", "王小明（2020）。測驗一。虛構學報，1(2)，3–9。"),
            ("王小明., & 李大華. (2020a). 測驗一. *虛構學報*, *1*(2), 3--9.", "王小明、李大華（2020a）。測驗一。虛構學報，1(2)，3–9。"),
            ("王小明, 李大華, & 林美玉. (2020b). 測驗二. *虛構學報*, *2*, 3--9.", "王小明、李大華、林美玉（2020b）。測驗二。虛構學報，2，3–9。"),
            ("虛構部. (2019, 五月). *SEM 手冊, 第一冊*. 虛構出版社.", "虛構部（2019，五月）。SEM 手冊，第一冊。虛構出版社。"),
            ("虛構部. (2019a, 五月 3). 手冊. <https://example.org/a>", "虛構部（2019a，五月 3）。手冊。https://example.org/a"),
            ("趙七. (in press). 付梓. *虛構學報*.", "趙七（in press）。付梓。虛構學報。"),
            ("趙八. (不詳). 無日期. 虛構出版社.", "趙八（不詳）。無日期。虛構出版社。"),
        ])

    def test_reference_editors(self):
        self.refs([
            ("林美玉 (主編). (2018). 測驗三 (第二版). 虛構出版社.", "林美玉（主編）（2018）。測驗三（第二版）。虛構出版社。"),
            ("林美玉. (編). (2016a). *測驗五* (2 版). 虛構出版社.", "林美玉（編）（2016a）。測驗五（2 版）。虛構出版社。"),
            ("林美玉., & 周五. (編). (2015). *測驗六*. 虛構出版社.", "林美玉、周五（編）（2015）。測驗六。虛構出版社。"),
            ("鄭六. (2014). 章名. 收入 林美玉. & 周五. (編), *書名* (頁 1--9). 虛構出版社.",
             "鄭六（2014）。章名。收入林美玉、周五（編），書名（頁 1–9）。虛構出版社。"),
            # editors print their initials first
            ("鄭六. (2014). 章名？. 收入 F. M. Lorden, W. Novak, & 周五 (編), *書名* (頁 1--9). 虛構出版社.",
             "鄭六（2014）。章名？收入 F. M. Lorden、W. Novak、周五（編），書名（頁 1–9）。虛構出版社。"),
        ])

    def test_reference_brackets_and_marks(self):
        self.refs([
            # Nos., because pandoc reads 「No. 12」 in the test input with a space that does not break
            ("虛構部. (2018). *調查報告* (Nos. 1--2). 虛構出版社.", "虛構部（2018）。調查報告（Nos. 1–2）。虛構出版社。"),
            ("虛構部. (2018). 虛構報告 Nos. 1--2. 虛構出版社.", "虛構部（2018）。虛構報告 Nos. 1–2。虛構出版社。"),
            ("鄭六. (2005). *舊書*. 虛構出版社. (原著 1970)", "鄭六（2005）。舊書。虛構出版社。（原著 1970）"),
            ("鄭六. (2014). 測驗要多長？. *虛構學報*, *1*, 3--9.", "鄭六（2014）。測驗要多長？虛構學報，1，3–9。"),
            ("鄭六. (2015). *測驗要多長？*. 虛構出版社.", "鄭六（2015）。測驗要多長？虛構出版社。"),
        ])

    def test_reference_with_latin_letters(self):
        self.refs([
            ("王小明. (2020). 用 item response theory 的比較. *虛構學報*, *2*, 3--9.",
             "王小明（2020）。用 item response theory 的比較。虛構學報，2，3–9。"),
            ("趙九., & Lorden, F. (2013). 合寫. *虛構學報*, *2*, 3--9.", "趙九、Lorden, F.（2013）。合寫。虛構學報，2，3–9。"),
            ("王小明. (2020a). 章名. 收入 Lorden, F. M., 趙九., & Novak, M. (編), *Two tests, compared* (頁 3--9). Fictive Press.",
             "王小明（2020a）。章名。收入 Lorden, F. M.、趙九、Novak, M.（編），Two tests, compared（頁 3–9）。Fictive Press。"),
            # a braced name in refs.bib comes as a span
            ("趙九, [van der Lorden]{.nocase}, W. J., & Novak, M. (2019). 合寫. *虛構學報*.",
             "趙九、van der Lorden, W. J.、Novak, M.（2019）。合寫。虛構學報。"),
            # no author: the title stands first
            ("*測驗手冊* (第 2 版). (2020). 虛構出版社.", "測驗手冊（第 2 版）（2020）。虛構出版社。"),
            # Latin authors keep plain APA, also with a Chinese journal
            ("Lorden, F., & Novak, M. (1968a). 題目. *虛構學報*, *2*, 1--9.",
             "Lorden, F., & Novak, M. (1968a). 題目. 虛構學報, 2, 1–9."),
        ])


class Tidy(unittest.TestCase):
    """Heading numbers stay as Quarto prints them, except in the appendix; no empty last page."""
    HEAD = '<w:p><w:pPr><w:pStyle w:val="Heading{}" /></w:pPr><w:r><w:t xml:space="preserve">{} </w:t></w:r><w:r><w:t>{}</w:t></w:r></w:p>'
    BREAK = '<w:p><w:r><w:br w:type="page"/></w:r></w:p>'
    END = '<w:bookmarkEnd w:id="6" /><w:sectPr><w:pgSz w:h="1" w:w="1" /></w:sectPr></w:body></w:document>'

    def tidy(self, body):
        with tempfile.TemporaryDirectory() as d:
            with zipfile.ZipFile(Path(d) / "a.docx", "w") as z:
                z.writestr("word/document.xml", "<w:document><w:body>" + body + self.END)
            with zipfile.ZipFile(build.tidy(Path(d) / "a.docx")) as z:
                return z.read("word/document.xml").decode("utf-8")

    def test_numbers_of_the_body_stay(self):
        out = self.tidy(self.HEAD.format(1, "1.", "緒論") + self.HEAD.format(2, "1.1", "背景") + self.HEAD.format(1, "12.", "End")
                        + "<w:p><w:r><w:t>3. </w:t></w:r></w:p>")
        for text in (">1. </w:t>", ">1.1 </w:t>", ">12. </w:t>", ">3. </w:t>"):
            self.assertIn(text, out)

    def test_number_and_title_in_one_run(self):
        out = self.tidy(self.HEAD.format(1, "1. Introduction", "") + self.HEAD.format(3, "1.1.1 Items", ""))
        self.assertIn(">1. Introduction ", out)
        self.assertIn(">1.1.1 Items ", out)

    def test_appendix_has_no_section_number(self):
        head = self.HEAD.format
        out = self.tidy(head(1, "1.", "緒論") + head(1, "參考文獻", "") + head(1, "2.", "附錄") + head(2, "2.1", "題目"))
        self.assertNotIn(">2", out)
        self.assertIn("附錄", out)
        out = self.tidy(head(1, "References", "") + head(2, "3", "schools"))  # a paper without numbers
        self.assertIn(">3 </w:t>", out)

    def test_only_the_last_page_break_goes(self):
        out = self.tidy(self.BREAK + "<w:p><w:r><w:t>Note.</w:t></w:r></w:p>" + self.BREAK)
        self.assertEqual(out.count('w:type="page"'), 1)
        self.assertTrue(out.endswith(self.END))
        self.assertLess(out.index('w:type="page"'), out.index("Note."))


class Build(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name)
        (self.root / "paper/word").mkdir(parents=True)
        self.write("paper/main.qmd", "---\nlang: zh-TW\n---\n\n" + "\n\n".join(
            "{{< include %s >}}" % name for name in ("_setup.qmd", '"_method.qmd"', "./_figtbl.qmd")))
        self.pack("v1", "甲比乙短。")

    def write(self, name, text):
        (self.root / name).write_text(text, encoding="utf-8", newline="\n")

    def pack(self, version, claim, words="好"):
        self.write("pack.md", f"核准：2026-01-02，{version}，{words}\n\n- 版本：pack {version}\n\n{claim}\n")

    def part(self, name, version):
        self.write(f"paper/{name}", f"<!-- pack {version} -->\n\n# 緒論\n")

    def docx(self, body):
        path = self.root / "built.docx"
        with zipfile.ZipFile(path, "w") as z:
            z.writestr("word/document.xml", f'<w:document><w:body>{body}<w:sectPr>'
                       '<w:pgSz w:w="11906" w:h="16838"/></w:sectPr></w:body></w:document>')
        return path

    def release(self):
        """The message when refused, None when the version came out. Quarto is not run."""
        built = self.docx("<w:p><w:r><w:t>短文</w:t></w:r></w:p>")
        with mock.patch.object(build, "render", return_value=built), contextlib.redirect_stdout(io.StringIO()):
            try:
                build.release(self.root, "PAPER", "note")
            except SystemExit as stop:
                return str(stop)

    def test_parts_of_another_pack_version(self):
        self.pack("v2", "甲比乙短。")
        self.part("_setup.qmd", "v1")
        self.part("_method.qmd", "v2")
        self.write("paper/_figtbl.qmd", "| 甲 |\n")  # says nothing about a pack
        said = self.release()
        self.assertIn("_setup.qmd", said)
        self.assertNotIn("_method.qmd", said)
        self.assertNotIn("_figtbl.qmd", said)
        self.assertFalse((self.root / "archive").exists())
        self.part("_setup.qmd", "v2")
        self.assertIsNone(self.release())

    def test_part_that_is_not_in_the_paper(self):
        self.pack("v2", "甲比乙短。")
        self.part("_setup.qmd", "v2")
        self.part("_setup_en.qmd", "v1")  # of main.en.qmd, or a leftover
        self.assertIsNone(self.release())
        self.write("paper/_setup.qmd", "<!-- pack v2 -->\r\n\r\n{{< include _inner.qmd >}}\r\n")
        self.write("paper/_inner.qmd", "<!-- pack v1 -->\r\n\r\n字\r\n")
        self.assertIn("_inner.qmd", self.release())

    def test_pack_saved_with_windows_line_ends(self):
        self.assertIsNone(self.release())
        text = (self.root / "pack.md").read_text(encoding="utf-8")
        self.write("pack.md", "\ufeff" + text.replace("\n", "\r\n"))
        self.assertIsNone(self.release())

    def test_pack_changed_under_the_same_version(self):
        self.assertIsNone(self.release())
        self.pack("v1", "甲比乙短。", words="可以")  # signed again, same pack
        self.assertIsNone(self.release())
        self.pack("v1", "甲比乙長。")
        self.assertIn("版本", self.release())
        self.assertFalse((self.root / "archive/v3").exists())
        self.pack("v2", "甲比乙長。")
        self.assertIsNone(self.release())

    def check(self, body):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            build.check(self.docx(body), self.root)
        return "雙層括號" in out.getvalue()

    def test_double_brackets(self):
        for text in ("（見定義（Lorden, 1960））", "(see the definition (Lorden, 1960))",
                     "（見定義 (Lorden, 1960a)）", "(見定義（王小明，2020）)", "（見 Lorden（1960））",
                     "(see the rule (Lorden, 1960, pp. 3–5; Novak, 1970))", "（見定義（王小明，2020，頁 3））",
                     "（見定義（Lorden, 1960, 1970））"):
            with self.subTest(text):
                self.assertTrue(self.check(f"<w:p><w:r><w:t>{text}</w:t></w:r></w:p>"))
        for text in ("（Lorden, 1960）與 (Novak, 1968)", "第 1(2) 期 (2020)", "(樣本 (n = 1200) 較大)",
                     "(three sample sizes (500, 1000, 2000))", "（每組人數相同（共 1200））", "(the fall wave (May 5, 2020))",
                     "(replications (1000))"):
            with self.subTest(text):
                self.assertFalse(self.check(f"<w:p><w:r><w:t>{text}</w:t></w:r></w:p>"))

    def test_double_brackets_in_code(self):
        self.assertFalse(self.check(
            '<w:p><w:r><w:t>用</w:t></w:r><w:r><w:rPr><w:rStyle w:val="VerbatimChar" /></w:rPr>'
            '<w:t>f(g(2000))</w:t></w:r></w:p>'
            '<w:p><w:pPr><w:pStyle w:val="SourceCode" /></w:pPr><w:r><w:t>f(g(2000))</w:t></w:r></w:p>'))


if __name__ == "__main__":
    unittest.main()
