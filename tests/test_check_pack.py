"""check_pack.py: what must fail, what must pass, what the author is told. All packs are invented."""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[1] / "skills"
SCRIPT = SKILLS / "mentor" / "scripts" / "check_pack.py"

ZH = """核准：2026-12-25，v1，好，就這樣

# 濃縮包：測試

- 論文題目：虛構的題目
- 版本：pack v1（2026-12-25）　報表：v1
- 全文目標字數：9000
- 圖表上限：8
- 語言：zh

## Setup

### Yes：主張
- 主張：測驗甲比測驗乙短。
- 條件：只在十歲的學生身上看過，把握中等。
- 支持點：fig-a
- so-what：老師可以少考十題。

## Study 1：比較長度 {#claim-1}

### 發現一
- 主張：測驗甲少了十題。
- 支持點：fig-a；aaa2020reading（短測驗一樣準）

## Study 2：代價 {#claim-2}

### 發現一
- 主張：代價不大。
- 支持點：tbl-b

## Remark

### 結論
- 主張：可以用短的。

## 葉子（不計字數）

| 標籤 | 種類 | 支持哪一格 | 正文或附錄 | 來源檔 |
|---|---|---|---|---|
| fig-a | 圖 | Study 1 發現一 | 正文 | |
| tbl-b | 表 | Study 2 發現一 | 正文 | |
"""

EN = """Approved: 2026-12-25, v1, fine, go ahead

# Pack: test

- Paper title: An invented title
- Version: pack v1 (2026-12-25)
- Target length: 6000
- Object limit: 8
- Language: en

## Setup

### Yes: the claim
- Claim: Test A is shorter than test B.
- Condition: Seen in ten-year-olds only, so moderately sure.
- Support: fig-a
- So-what: Teachers can drop ten items.

## Study 1: Length

### Finding 1
- Claim: Test A has ten items fewer.
- Support: fig-a

## Study 2: Cost

### Finding 1
- Claim: The cost is small.
- Support: tbl-b

## Remark

### Conclusion
- Claim: Use the short one.

## Leaves

| Label | Kind | Cell | Where | Source |
|---|---|---|---|---|
| fig-a | figure | Study 1 Finding 1 | body | |
| tbl-b | table | Study 2 Finding 1 | body | |
"""


class CheckPack(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def run_script(self, text, *options):
        pack = self.folder / "pack.md"
        pack.write_text(text, encoding="utf-8", newline="\n")
        env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
        done = subprocess.run([sys.executable, str(SCRIPT), str(pack), *options],
                              capture_output=True, text=True, encoding="utf-8", env=env)
        self.assertNotIn("Traceback", done.stderr)
        return done.returncode, done.stdout

    def passes(self, text, *options):
        code, out = self.run_script(text, *options)
        self.assertEqual(code, 0, out)
        return out

    def fails(self, text, *options):
        """The ✗ lines."""
        code, out = self.run_script(text, *options)
        self.assertEqual(code, 1, out)
        return [x for x in out.splitlines() if x.startswith("✗")]

    def skeleton(self, text):
        path = self.folder / "skeleton.md"
        self.run_script(text, "--skeleton", str(path))
        return path.read_text(encoding="utf-8")

    def change(self, old, new, text=ZH):
        self.assertIn(old, text)
        return text.replace(old, new)

    def test_two_copies_are_the_same(self):
        self.assertEqual(SCRIPT.read_bytes(), (SKILLS / "paper-brew" / "scripts" / "check_pack.py").read_bytes())

    def test_good_packs_pass_without_a_warning(self):
        for text in (ZH, EN):
            self.assertNotIn("△", self.passes(text, "--decode"))

    # P3, P4: cells not written
    def test_empty_claim_fails(self):
        bad = self.fails(self.change("- 主張：代價不大。", "- 主張："), "--decode")
        self.assertEqual(len(bad), 1)
        self.assertIn("Study 2（發現一）", bad[0])

    def test_claim_line_gone_or_only_the_inferred_mark_fails(self):
        self.fails(self.change("- 主張：代價不大。\n", ""))
        self.fails(self.change("代價不大。", "推論："))

    def test_placeholder_in_claim_fails(self):
        for blank in ("[第一句是發現；裡面的數字要在圖表上看得到]", "少了 [ ] 題", "[分成 2 到 4 個發現，每個一句]"):
            self.assertIn("Remark（結論）", self.fails(self.change("可以用短的。", blank))[0])

    def test_placeholder_in_study_heading_fails(self):
        self.assertIn("Study 1（標題）", self.fails(self.change("比較長度", "[子主張，一句]"))[0])

    def test_values_and_citations_in_brackets_are_not_placeholders(self):
        for value in ("[0.2, 0.4]", "[-.3, .2]", "[95% CI 0.2, 0.4]", "[@aaa2020reading; @bbb2019item]", "[2]",
                      "[附錄](appendix.md)", "$x \\in [a, b]$"):
            self.passes(self.change("代價不大。", f"代價不大，{value}。"), "--decode")

    def test_claim_written_as_a_list_below_its_label_passes(self):
        self.passes(self.change("- 主張：代價不大。", "- 主張：\n  - 時間少。\n  - 錢也少。"))

    def test_cell_removed_with_its_heading_passes(self):
        text = self.change("### 發現一\n- 主張：代價不大。", "### 問題\n- 主張：代價多大？\n\n### 發現一\n- 主張：代價不大。")
        self.passes(text)
        self.passes(self.change("### 問題\n- 主張：代價多大？\n\n", "", text))

    def test_shipped_template_fails_with_a_short_list(self):
        for skill in ("mentor", "paper-brew"):
            template = (SKILLS / skill / "templates" / "pack.md").read_text(encoding="utf-8-sig")
            bad = self.fails(template)
            self.assertLessEqual(len(bad), 8)
            cells = [x for x in bad if "還沒寫" in x]
            self.assertEqual(len(cells), 1)
            for part in ("Setup（", "Study 1（", "Study 2（", "Remark（"):
                self.assertIn(part, cells[0])

    # P5: language
    def test_declared_language_must_match(self):
        self.assertIn("語言", self.fails(self.change("語言：zh", "語言：en"))[0])
        self.assertIn("語言", self.fails(self.change("Language: en", "Language: zh", EN))[0])

    # P6, P8: approval
    def test_version_is_compared_in_full(self):
        text = self.change("pack v1（", "pack v1.3（")
        self.assertIn("v1.1", self.fails(self.change("，v1，", "，v1.1，", text), "--decode")[0])
        self.fails(text, "--decode")
        self.passes(self.change("，v1，", "，v1.3，", text), "--decode")

    def test_version_alone_is_not_the_authors_words(self):
        text = self.change("pack v1（", "pack v1.3（")
        self.fails(self.change("，v1，好，就這樣", "，v1.3", text), "--decode")

    def test_quoted_number_in_approval_passes_and_placeholder_does_not(self):
        self.passes(self.change("好，就這樣", "照 [2] 的順序，其他都好"), "--decode")
        self.assertIn("方括號", self.fails(self.change("好，就這樣", "[作者的原話]"), "--decode")[0])

    # P7: bold labels, and the skeleton
    def test_bold_labels_are_read(self):
        for bold in ("- **主張**：", "- **主張：**"):
            text = self.change("- 主張：", bold)
            self.passes(text)
            self.assertEqual(self.skeleton(text), self.skeleton(ZH))
            self.fails(self.change("代價不大。", "", text))

    def test_skeleton_has_condition_but_no_support(self):
        text = self.skeleton(ZH)
        self.assertIn("測驗甲比測驗乙短。\n條件：只在十歲的學生身上看過，把握中等。\nso-what：老師可以少考十題。", text)
        self.assertNotIn("fig-a", text)
        self.assertNotIn("claim-1", text)
        self.assertIn("Seen in ten-year-olds only", self.skeleton(EN))

    # the condition line
    def test_condition_missing_warns_and_unwritten_fails(self):
        line = "- 條件：只在十歲的學生身上看過，把握中等。\n"
        out = self.passes(self.change(line, ""))
        self.assertEqual(sum("條件" in x for x in out.splitlines() if x.startswith("△")), 1)
        for left in ("- 條件：\n", "- 條件：[在什麼情況下成立、把握多大]\n"):
            self.assertIn("Yes 的條件", self.fails(self.change(line, left))[0])

    def test_condition_label_is_not_counted_but_its_text_is(self):
        size = lambda text: int(self.passes(text).split("濃縮包 ")[1].split()[0])
        self.assertEqual(size(ZH) - size(self.change("- 條件：只在十歲的學生身上看過，把握中等。\n", "")), 15)
        self.assertEqual(size(EN) - size(self.change("- Condition: Seen in ten-year-olds only, so moderately sure.\n", "", EN)), 7)

    # so-what, inferred, references
    def test_empty_so_what_warns_once(self):
        text = self.change("- so-what：老師可以少考十題。", "- so-what：")
        text = self.change("- 主張：代價不大。", "- 主張：代價不大。\n- so-what：", text)
        warned = [x for x in self.passes(text).splitlines() if x.startswith("△")]
        self.assertEqual(len(warned), 1)
        self.assertIn("Setup（Yes）；Study 2（發現一）", warned[0])

    def test_inferred_cells_are_listed_once(self):
        text = self.change("- 主張：可以用短的。", "- 主張：可以用短的。推論：只限小學。")
        text = self.change("so-what：老師", "so-what：推論：老師", text)
        warned = [x for x in self.passes(text).splitlines() if x.startswith("△")]
        self.assertEqual(len(warned), 1)
        self.assertIn("Setup（Yes）；Remark（結論）", warned[0])
        self.assertIn("Study 2（Finding 1）", self.passes(self.change("Claim: The cost", "Claim: Inferred: The cost", EN)))

    def test_bare_reference_keys_warn_once(self):
        keys = "aaa2020reading、bbb2019item；ccc-ddd2001why (2)、müller2015scale、eee2011test"
        warned = [x for x in self.passes(self.change("- 支持點：tbl-b", "- 支持點：tbl-b；" + keys)).splitlines() if x.startswith("△")]
        self.assertEqual(len(warned), 1)  # aaa2020reading is glossed in Study 1
        self.assertIn("4 篇", warned[0])
        self.assertIn("bbb2019item、ccc-ddd2001why、müller2015scale", warned[0])
        self.assertNotIn("eee2011test", warned[0])
        for glossed in ("bbb2019item (fewer items, same error)", "**bbb2019item** (fewer items)", "[@bbb2019item] (fewer items)"):
            self.assertNotIn("△", self.passes(self.change("Support: tbl-b", "Support: tbl-b; " + glossed, EN)))

    # the same pack typed in another way
    def test_other_bullets_and_spacing_read_the_same(self):
        plain = self.skeleton(ZH)
        for new in ("* {}：", "-   {}：", "  - {}：", "- {} ：", "* **{}**：", "- **{}** ：", "**{}：** ", "{}："):
            text = ZH
            for name in ("主張", "條件", "支持點", "so-what"):
                text = text.replace(f"- {name}：", new.format(name))
            self.assertNotIn("△", self.passes(text, "--decode"), new)
            self.assertEqual(self.skeleton(text), plain, new)
        self.assertNotIn("△", self.passes(ZH.replace("\n- ", "\n* "), "--decode"))
        self.assertNotIn("△", self.passes(ZH.replace("\n", "\r\n"), "--decode"))
        self.assertIn("\n+ b", self.skeleton(self.change("代價不大。", "代價是\n$$\na\n+ b\n$$")))

    def test_yes_heading_in_other_forms_still_needs_its_condition(self):
        line = "- 條件：只在十歲的學生身上看過，把握中等。\n"
        for heading in ("### Yes", "### Yes — 主張", "### Yes 主張", "### **Yes**：主張"):
            text = self.change("### Yes：主張", heading)
            self.assertNotIn("△", self.passes(text))
            self.assertIn("沒有「- 條件：」", self.passes(self.change(line, "", text)))
            self.assertIn("Yes 的條件", self.fails(self.change(line, "- 條件：\n", text))[0])

    def test_hash_lines_and_notes_are_not_unwritten_cells(self):
        claim = "- 主張：代價不大。"
        for below in ("```r\n# fit the model\n```", "#1 要先看", "#### 備註\n先不寫細節。"):
            self.passes(self.change(claim, claim + "\n\n" + below))
        text = self.change(claim, "#### 第一部分\n" + claim)
        self.passes(text)
        self.assertIn("#### 第一部分\n代價不大。", self.skeleton(text))
        self.fails(self.change("代價不大。", "", text))

    def test_headings(self):
        self.passes(self.change("## Setup", "## Setup："))
        for left in ("## Study 1：[子主張，一句]{#claim-1}", "## Study 1： {#claim-1}"):
            self.assertIn("Study 1（標題）", self.fails(self.change("## Study 1：比較長度 {#claim-1}", left))[0])
        text = self.change("### 發現一\n- 主張：代價不大。", "### （一）發現\n- 主張：")
        self.assertIn("（一）發現", self.fails(text)[0])

    def test_words_that_look_like_marks(self):
        self.assertNotIn("△", self.passes(self.change("The cost is small.", "What can be inferred: the cost is small.", EN)))
        self.passes(self.change("The cost is small.", "The \"affect [sic] of tests\" is small.", EN))

    def test_version_right_after_a_chinese_word(self):
        self.passes(self.change("2026-12-25，v1，好", "2026-12-25 濃縮包v1 好"), "--decode")
        self.fails(self.change("2026-12-25，v1，好", "2026-12-25 濃縮包v1.2 好"), "--decode")

    def test_file_in_another_encoding_gets_a_message(self):
        pack = self.folder / "pack.md"
        pack.write_bytes(ZH.encode("utf-16"))
        done = subprocess.run([sys.executable, "-B", str(SCRIPT), str(pack)], capture_output=True, text=True,
                              encoding="utf-8", env=dict(os.environ, PYTHONIOENCODING="utf-8"))
        self.assertEqual(done.returncode, 1)
        self.assertIn("UTF-8", done.stderr)
        self.assertNotIn("Traceback", done.stderr)


if __name__ == "__main__":
    unittest.main()
