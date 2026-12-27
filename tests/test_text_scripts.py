"""check_text.py, check_scope.py and the reader they share. All content is invented.
Run from the repository root: python -m unittest discover -s tests"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True
SCRIPTS = Path(__file__).resolve().parents[1] / "skills" / "mentor-writing" / "scripts"
sys.path.insert(0, str(SCRIPTS))
from manuscript import read, sentences  # noqa: E402

W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'


def par(text, after=""):
    return f'<w:p><w:r><w:t xml:space="preserve">{text}</w:t></w:r>{after}</w:p>'


def ref(n, kind="footnote"):
    return f'<w:r><w:{kind}Reference w:id="{n}"/></w:r>'


class Case(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.dir, ignore_errors=True)

    def write(self, name, text):
        path = self.dir / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return str(path)

    def docx(self, name, body, notes=None, kind="footnote"):
        path = self.dir / name
        with zipfile.ZipFile(path, "w") as z:
            z.writestr("word/document.xml", f"<w:document {W}><w:body>{body}</w:body></w:document>")
            if notes:
                inner = "".join(f'<w:{kind} w:id="{i}">{par(t)}</w:{kind}>' for i, t in notes.items())
                z.writestr(f"word/{kind}s.xml", f"<w:{kind}s {W}>{inner}</w:{kind}s>")
        return str(path)

    def run_script(self, script, *args):
        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONIOENCODING": "utf-8"}
        p = subprocess.run([sys.executable, str(SCRIPTS / script), *args], capture_output=True, env=env)
        out = (p.stdout + p.stderr).decode("utf-8")
        self.assertNotIn("Traceback", out)
        return p.returncode, out

    def check(self, text, name="draft.qmd", *args):
        code, out = self.run_script("check_text.py", self.write(name, text), *args)
        self.assertEqual(code, 0, out)
        return out

    def scope(self, before, after, *args, name="x.qmd"):
        return self.run_script("check_scope.py", self.write("before_" + name, before), self.write("after_" + name, after), *args)

    def total(self, out):
        return int(re.search(r"(\d+)  合計", out).group(1))


class HeadingNumbers(Case):
    """Quarto numbers the headings in Word; the qmd has none."""
    STYLES = "".join(f'<w:style w:styleId="Heading{n}"><w:name w:val="heading {n}"/></w:style>' for n in (1, 2, 3))

    def heads(self, *titles):
        path = self.dir / "h.docx"
        body = "".join(f'<w:p><w:pPr><w:pStyle w:val="Heading{n}"/></w:pPr><w:r><w:t>{x}</w:t></w:r></w:p>' for n, x in titles)
        with zipfile.ZipFile(path, "w") as z:
            z.writestr("word/document.xml", f"<w:document {W}><w:body>{body}</w:body></w:document>")
            z.writestr("word/styles.xml", f"<w:styles {W}>{self.STYLES}</w:styles>")
        return [b.text for b in read(path)]

    def test_numbers_are_dropped(self):
        self.assertEqual(self.heads((1, "摘要"), (1, "1. 緒論"), (2, "1.1 三種做法"), (3, "1.1.1 第一種"), (1, "參考文獻")),
                         ["摘要", "緒論", "三種做法", "第一種", "參考文獻"])

    def test_a_number_that_belongs_to_the_title(self):
        self.assertEqual(self.heads((1, "Results"), (2, "3 schools dropped out"), (2, "Year 2")),
                         ["Results", "3 schools dropped out", "Year 2"])


class Sentences(unittest.TestCase):
    def test_splits(self):
        for text, n in {
            "We fitted it with SEM. The items used IRT. The next step was new.": 3,
            "The scale had ten items in $k$. The next step used scores.": 2,
            "It was fixed. $k$ was ten.": 2,
            "It was short (WLE). The rest was long.": 2,
            "It was called “short.” The rest was long.": 2,
            "The model was fixed.[^1] The rest was free.": 2,
            "The value was .85. The next was .90. Both held.": 3,
            "The items were in group B. The rest were not.": 2,
            "The total. All of it.": 2,
            "It fell to 12%. That is low.": 2,
            "The scale was short. @abel2001 showed it. [@baker2002] did too.": 3,
            "It was short. Östlund agreed. `lavaan` was used. _Post hoc_ tests followed.": 4,
            "The items were in group B. However, the rest were not. We used form A. Both held.": 4,
        }.items():
            self.assertEqual(len(sentences(text)), n, text)

    def test_does_not_split(self):
        for text in ("This follows Abel et al. Results by others agree.",
                     "Some models, e.g. SEM, i.e. LISREL, are old.",
                     "We compared WLE vs. EAP in all groups.",
                     "The path is in Fig. A1 and Eq. $1$ and No. B2.",
                     "See p. A3 and pp. B1 to B4 and Chap. B.",
                     "It was made by J. M. Abel and K. Baker.",
                     "The value 0.85 and .90 are close."):
            self.assertEqual(sentences(text), [text])

    def test_chinese_is_as_before(self):
        self.assertEqual(sentences("第一句。第二句！第三句"), ["第一句。", "第二句！", "第三句"])


class CheckText(Case):
    GLUED = "# 方法\n\n分數由下面的式子算出來\n$$\ny = a + b\n$$ {#eq-y}\n其中這一段文字還提到進行分析的事情。\n"

    def test_formula_without_blank_lines(self):
        apart = self.GLUED.replace("\n$$\ny", "\n\n$$\ny").replace("{#eq-y}\n", "{#eq-y}\n\n")
        glued, apart = self.check(self.GLUED), self.check(apart)
        self.assertEqual(self.total(glued), self.total(apart))
        self.assertEqual(self.total(glued), 28)
        self.assertIn("「進行」", glued)

    def test_formula_first_in_its_paragraph(self):
        out = self.check("# 方法\n\n$$y = a$$\n其中進行分析。\n")
        self.assertEqual(self.total(out), 6)

    def test_formula_in_a_table_or_in_code_stays(self):
        kinds = [b.kind for b in read(self.write("a.qmd", "| a | b |\n|---|---|\n| $$x$$ | 2 |\n\n```r\ncat('$$')\n::: x\ncat('$$')\n```\n"))]
        self.assertEqual(kinds, ["table", "code"])

    def test_dollars_that_are_not_a_displayed_formula(self):
        for text in ("能力是$\\theta$$\\beta$兩個，還有$a$$b$這兩個。", "用 `$$` 開頭，再用 `$$` 結尾。"):
            self.assertEqual([(b.kind, b.text) for b in read(self.write("a.qmd", text + "\n"))], [("text", text)])

    def test_paragraph_that_starts_with_a_shortcode(self):
        text = "{{< var n >}} 位學生，一半是女生。\n\n{{< var a >}} 和 {{< var b >}}\n\n{{< pagebreak >}}\n"
        self.assertEqual([b.kind for b in read(self.write("a.qmd", text))], ["text", "text", "code"])
        self.assertIn("數量 1 句", self.check("# 結果\n\n" + text))

    def test_sentence_length_with_acronyms(self):
        text = "# Method\n\nWe fitted the model with SEM. The items were scored with IRT. The scale had items in $k$. The next step used WLE. The last model was held fixed.\n"
        self.assertIn("句長中位數 6 詞", self.check(text))

    def test_missing_include(self):
        out = self.check("# 緒論\n\n正文。\n\n{{< include _gone.qmd >}}\n")
        self.assertRegex(out, r"✗ .*_gone\.qmd")
        self.assertNotIn("✗", self.check("# 緒論\n\n正文。\n\n<!-- {{< include _gone.qmd >}} -->\n"))

    def test_missing_include_in_the_base_or_in_code(self):
        base = self.write("old.qmd", "{{< include _oldgone.qmd >}}\n")
        self.assertRegex(self.check("# 緒論\n\n正文。\n", "new.qmd", "--base", base), r"✗ .*_oldgone\.qmd")
        self.assertRegex(self.check("# 緒論\n\n```{r}\n{{< include gone.R >}}\n```\n"), r"✗ .*gone\.R")

    def test_include_in_a_one_line_comment_stays_hidden(self):
        self.write("_old.qmd", "舊的 <!-- 內 --> 舊的尾巴。\n")
        self.assertEqual(self.total(self.check("# 緒論\n\n<!-- {{< include _old.qmd >}} -->\n\n四個字喔。\n")), 4)

    def test_file_in_another_encoding(self):
        path = self.dir / "a.md"
        path.write_bytes("# 緒論\n\n正文\n".encode("big5"))
        code, out = self.run_script("check_text.py", str(path))
        self.assertEqual(code, 1)
        self.assertRegex(out, r"✗ .*UTF-8")

    def test_include_that_includes_itself(self):
        self.write("_loop.qmd", "字。\n\n{{< include _loop.qmd >}}\n")
        self.assertRegex(self.check("# 緒論\n\n{{< include _loop.qmd >}}\n"), r"✗ .*_loop\.qmd")

    def test_quoted_and_nested_includes(self):
        self.write("parts/one two.qmd", "# 方法\n\n{{< include parts/_deep.qmd >}}\n")  # nested: from the main file
        self.write("parts/_deep.qmd", "十個字的內文在這裡呢。\n")
        for quote in "\"'":
            out = self.check("# 緒論\n\n正文。\n\n{{< include %sparts/one two.qmd%s >}}\n" % (quote, quote))
            self.assertRegex(out, r"10  方法")
            self.assertNotIn("✗", out)

    def test_include_from_the_project_folder(self):
        self.write("_quarto.yml", "project:\n  type: default\n")
        self.write("shared/_a.qmd", "四個字喔。\n")
        self.assertNotIn("✗", self.check("# 緒論\n\n{{< include /shared/_a.qmd >}}\n", "paper/main.qmd"))

    def test_caption_in_an_object_div_is_not_prose(self):
        table = "\n| a |\n|---|\n| 1 |\n\n這是虛構表格的標題\n\n"
        text = "# 結果\n\n見 @tbl-a。\n\n::: {#tbl-a}\n" + table + ":::\n\n後面四字。\n"
        self.assertEqual(self.total(self.check(text)), 1 + 1 + 4)  # the @tbl-a counts as a word
        self.assertEqual(self.total(self.check(text.replace("{#tbl-a}", "{.wide}"))), 1 + 1 + 4 + 9)

    def test_a_div_left_open_does_not_hide_the_next_section(self):
        out = self.check("# 結果\n\n::: {#tbl-a}\n\n標題\n\n# 討論\n\n這裡六個字喔。\n")
        self.assertRegex(out, r"6  討論")

    def test_labels_anywhere_in_the_attributes_and_in_dot_chunks(self):
        out = self.check("# 結果\n\n見 @fig-path、@fig-wide、@fig-ok、@fig-r。\n\n```{dot}\n//| label: fig-path\ndigraph { a }\n```\n\n"
                         "![寬](a.png){width=80% #fig-wide}\n\n![好](b.png){#fig-ok}\n\n```{r}\n#| label: \"fig-r\"\nx\n```\n")
        self.assertIn("正文圖表 4 個", out)
        self.assertNotIn("✗", out)
        out = self.check("# 結果\n\n見 @fig-path。\n\n```{dot}\n//| label: fig-path\ndigraph { a }\n```\n")
        self.assertNotIn("✗", out)

    def test_block_abstract_with_two_paragraphs(self):
        for mark in ("|", ">-", "|+"):
            out = self.check(f"---\ntitle: x\nabstract: {mark}\n  第一段六個字。\n\n  第二段進行分析。\nkeywords: [a]\n---\n\n# 緒論\n\n正文。\n")
            self.assertRegex(out, r"13  （標題之前）")
            self.assertIn("「進行」", out)
        self.assertRegex(self.check('---\nabstract: "只有六個字喔"\ntitle: x\n---\n\n# 緒論\n\n正文。\n'), r"6  （標題之前）")

    def test_cross_references_are_not_citations(self):
        filler = "這一段文字很長所以會超過二十五個字的下限，這裡再補上幾個字。"
        out = self.check(f"# 方法\n\n{filler}步驟見 @alg-one、@code-two、@thm-a、@app-b。\n")
        self.assertIn("引用 0 次", out)

    def test_component_is_not_a_size_word(self):
        self.assertIn("數量 0 句", self.check("# 結果\n\n第二成分在第三欄。二成分模型較好。一成不變的做法。\n"))
        self.assertIn("數量 3 句", self.check("# 結果\n\n有三成的學生。約二成分數偏低。這裡是一成。\n"))
        self.assertIn("數量 3 句", self.check("# 結果\n\n有七成員工同意。三成長者不同意。六成學生答對。二成員小組。\n"))

    def test_works_and_mentions_with_keys(self):
        filler = "這一段文字很長所以會超過二十五個字的下限，這裡再補上幾個字。"
        out = self.check(f"# 緒論\n\n{filler}[@abel2001; @baker2002]。再說一次 @abel2001。\n\n# 討論\n\n{filler}[@abel2001]。\n")
        self.assertRegex(out, r"緒論：引用 3 次.*文獻 2 篇")
        self.assertRegex(out, r"討論：引用 1 次.*文獻 1 篇")
        self.assertNotIn("參考", out)  # no standard sizes

    def test_keys_with_dots_or_chinese_are_separate_works(self):
        filler = "這一段文字很長所以會超過二十五個字的下限，這裡再補上幾個字。"
        out = self.check(f"# 緒論\n\n{filler}[@abel.2001; @abel.2002; -@甲乙2003, p. 3]。寄到 a@b.org。\n")
        self.assertRegex(out, r"引用 3 次.*文獻 3 篇")

    def test_an_at_sign_in_the_header_is_not_a_citation_key(self):
        out = self.check("---\nurl: https://x.example/@abel\n---\n\n# Introduction\n\nMany earlier studies of this short scale have been published "
                         "in several different fields of education and also in other fields (Abel, 2001; Baker, 2002).\n")
        self.assertRegex(out, r"引用 2 次.*文獻 2 篇")

    def test_works_and_mentions_without_keys(self):
        out = self.check("# Introduction\n\nThe first study was large (Abel & Baker, 2001; Coe et al., 2002). Later Abel and Baker (2001) agreed. "
                         "So did Coe et al. (2002, 2003) and the reports of others (e.g., Dunn, 2004a, 2004b) in many other schools.\n", "a.md")
        self.assertRegex(out, r"Introduction：引用 7 次.*文獻 5 篇")
        self.assertNotIn("參考", out)
        out = self.check("# 緒論\n\n先前的研究都說這個量尺很短而且很穩定（甲乙丙、丁戊己，2001）。後來甲乙丙與丁戊己（2001）又說了一次，"
                         "庚辛壬等人（2002）也同意（庚辛壬等，2002）。\n", "b.md")
        self.assertRegex(out, r"緒論：引用 4 次.*文獻 2 篇")

    def test_word_paragraph_that_starts_with_table_is_not_its_title(self):
        for last in ("Table 1 shows the scores.", "Table 1. The scores."):
            body = par("Table 1") + par("Scores by grade") + par("Figure 2. Path of the model.") + par("The path is in Figure 2.") + par(last)
            out = self.run_script("check_text.py", self.docx("a.docx", body))[1]
            self.assertEqual("表1 沒有在正文提到" in out, "shows" not in last, out)
            self.assertNotIn("圖2", out)

    def test_word_footnotes_are_mentioned(self):
        out = self.run_script("check_text.py", self.docx("a.docx", par("正文。", ref(2)), {2: "進行"}))[1]
        self.assertRegex(out, r"△ Word 註腳 1 個")


PACK = """核准：

# 濃縮包：甲

- 全文目標字數：{target}　摘要字數：20　圖表上限：2

## 研究問題與答案

| 研究問題 | 答案 | 在哪一節回答 |
|---|---|---|
| RQ1：分數一樣嗎？ | 不一樣 | 結果：低兩分 |

## 章節與葉子

| H2 | H3 | 這一節說什麼 | RQ | 葉子 |
|---|---|---|---|---|
| 緒論 | – | 甲 | RQ1 | – |
| 結果 | 低兩分 | 乙 | RQ1 | 表 1，tbl-a：差 |
| 結果 | 名單變長 | 丙 | RQ1 | – |

## 摘要（草稿）

{prose}

## Setup

### 緒論

{prose}

## 全文要守的界線

這裡的字不算進去，寫再多也不會算進濃縮包的長度。
"""


class PackCheck(Case):
    def pack(self, target="80", n=10):
        return self.write("pack.md", PACK.format(target=target, prose="字" * n))

    def test_quarter_leaves_out_tables_and_bounds(self):
        out = self.run_script("check_text.py", self.pack())[1]
        self.assertIn("散文 20 字", out)
        self.assertIn("✓ 長度可以", out)
        self.assertIn("問題或主張 1 個，標題 4 個", out)

    def test_too_long(self):
        self.assertIn("✗ 太長，要刪掉約 20 字", self.run_script("check_text.py", self.pack(n=20))[1])

    def test_no_target_is_not_called_fine(self):
        out = self.run_script("check_text.py", self.pack(target=""))[1]
        self.assertIn("沒有填全文目標字數", out)
        self.assertNotIn("✓", out)

    def test_text_that_follows_the_tables(self):
        text = self.write("a.md", "# 題目\n\n## 緒論\n\n問題是：\n\n- RQ1：**分數一樣嗎？**\n\n## 結果\n\n### 1. 低兩分\n\n字。\n\n### 名單變長\n\n字。\n")
        out = self.run_script("check_text.py", text, "--pack", self.pack())[1]
        self.assertIn("問題 1/1，標題 4/4", out)
        self.assertNotIn("表裡沒有", out)

    def test_tables_under_another_title(self):
        pack = Path(self.pack())
        pack.write_text(pack.read_text(encoding="utf-8").replace("## 章節與葉子", "## 骨架"), encoding="utf-8")
        self.assertIn("標題 4 個", self.run_script("check_text.py", str(pack))[1])

    def test_pack_without_the_heading_table(self):
        pack = Path(self.pack())
        pack.write_text(pack.read_text(encoding="utf-8").replace("| H2 | H3", "| 甲 | 乙"), encoding="utf-8")
        out = self.run_script("check_text.py", self.write("a.md", "## 緒論\n\n字。\n"), "--pack", str(pack))[1]
        self.assertIn("缺「章節與葉子」", out)
        self.assertNotIn("表裡沒有的標題", out)

    def test_text_that_does_not(self):
        text = self.write("a.md", "## 緒論\n\n分數同樣嗎？\n\n## 結果\n\n### 名單變長\n\n字。\n\n### 低兩分\n\n字。\n\n### 新的一節\n\n字。\n")
        out = self.run_script("check_text.py", text, "--pack", self.pack())[1]
        for x in ("問題的字句不同", "表裡沒有的標題：新的一節", "標題的順序和表不同"):
            self.assertIn(x, out)


class CheckScope(Case):
    TEXT = "# 結果\n\n## 小節 {#claim-1}\n\n第一段。第二句。\n\n::: {#tbl-a}\n\n| a |\n|---|\n| 1 |\n\n標題\n\n:::\n\n![圖](a.png){#fig-a}\n"

    def test_no_change(self):
        code, out = self.scope(self.TEXT, self.TEXT)
        self.assertEqual(code, 0)
        self.assertIn("共 0 處不同", out)
        self.assertRegex(out, r"沒有比：.*::: 區塊到哪裡結束")

    def test_windows_line_endings_are_no_change(self):
        path = self.dir / "crlf.qmd"
        path.write_bytes(self.TEXT.replace("\n", "\r\n").encode("utf-8"))
        self.assertIn("共 0 處不同", self.run_script("check_scope.py", self.write("lf.qmd", self.TEXT), str(path))[1])

    def test_change_in_a_paragraph_that_starts_with_a_shortcode(self):
        self.assertIn("段落，修改", self.scope("{{< var n >}} 位學生參加。\n", "{{< var n >}} 位老師參加。\n")[1])

    def test_changed_ids(self):
        for old, new in (("{#claim-1}", "{#claim-2}"), (" {#claim-1}", ""), ("#tbl-a", "#tbl-zzz"), ("#fig-a", "#fig-b")):
            code, out = self.scope(self.TEXT, self.TEXT.replace(old, new), "--only", "第一段")
            self.assertEqual(code, 1, out)
            self.assertIn("共 1 處不同", out)
            self.assertIn(old.strip(" {}#")[:3], out)

    def test_changed_text_next_to_a_glued_formula(self):
        self.assertIn("共 1 處不同", self.scope("甲。\n$$x$$\n乙丙丁。\n", "甲。\n$$x$$\n乙丙戊。\n")[1])

    def test_changed_reference_and_page_break(self):
        text = "正文。\n\n{{< pagebreak >}}\n\n::: {custom-style=\"Bibliography\"}\nAbel (2001). A title.\n:::\n"
        self.assertIn("文獻，修改", self.scope(text, text.replace("2001", "2002"))[1])
        self.assertIn("共 1 處不同", self.scope(text, text.replace("{{< pagebreak >}}\n\n", ""))[1])

    def test_missing_include(self):
        code, out = self.scope("{{< include _gone1.qmd >}}\n\n正文。\n", "{{< include _gone2.qmd >}}\n\n正文。\n")
        self.assertEqual(code, 1)
        self.assertRegex(out, r"✗ 改之前.*_gone1\.qmd")
        self.assertRegex(out, r"✗ 改之後.*_gone2\.qmd")

    def test_word_notes(self):
        plain = self.docx("a.docx", par("The cost is small.") + par("Second."))
        for kind in ("footnote", "endnote"):
            one = self.docx("b.docx", par("The cost is small.") + par("Second.", ref(2, kind)), {2: "A new note."}, kind)
            two = self.docx("c.docx", par("The cost is small.") + par("Second.", ref(2, kind)), {2: "A new date."}, kind)
            code, out = self.run_script("check_scope.py", plain, one, "--only", "cost")
            self.assertEqual(code, 1)
            self.assertRegex(out, r"註腳，新增\s+A new note\.")
            self.assertIn("註腳，修改", self.run_script("check_scope.py", one, two)[1])
            self.assertIn("註腳，刪除", self.run_script("check_scope.py", one, plain)[1])

    def test_word_note_numbers_alone_are_no_change(self):
        a = self.docx("a.docx", par("One.", ref(2)), {2: "Same."})
        b = self.docx("b.docx", par("One.", ref(5)), {5: "Same."})
        self.assertIn("共 0 處不同", self.run_script("check_scope.py", a, b)[1])

    def test_word_note_in_a_table_without_its_text(self):
        def table(after):
            return f"<w:tbl><w:tr><w:tc>{par('a', after)}</w:tc></w:tr></w:tbl>" + par("End.")
        out = self.run_script("check_scope.py", self.docx("a.docx", table("")), self.docx("b.docx", table(ref(2))))[1]
        self.assertIn("註腳，新增", out)
        self.assertIn("共 1 處不同", out)
        self.assertIn("書籤", out)  # what Word files are not compared on


@unittest.skipUnless(shutil.which("quarto"), "Quarto is not installed")
class Quarto(Case):
    def test_glued_formula_and_nested_include_are_read_as_quarto_does(self):
        self.write("sub/_a.qmd", "{{< include sub/_b.qmd >}}\n")
        self.write("sub/_b.qmd", "Deep words.\n")
        main = self.write("main.qmd", "Before it\n$$\ny = a\n$$\nafter it.\n\n{{< include \"sub/_a.qmd\" >}}\n")
        p = subprocess.run([shutil.which("quarto"), "render", main, "--to", "gfm", "-o", "out.md"], cwd=self.dir, capture_output=True)
        self.assertEqual(p.returncode, 0, p.stderr.decode("utf-8", "replace"))
        made = " ".join((self.dir / "out.md").read_text(encoding="utf-8").split())
        for b in read(main):
            if b.kind == "text":
                self.assertIn(b.text, made)
        self.assertEqual([b.kind for b in read(main)], ["text", "formula", "text", "text"])


if __name__ == "__main__":
    unittest.main()
