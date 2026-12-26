---
name: mentor-apaquarto
description: "Builds and tests the Quarto project of a paper with apaquarto: the part qmd files that the pack is decoded into, one figure-and-table qmd, a main.qmd with includes, A4 Word output with version numbers, edits the author made in Word written back to the qmd, figure style with ggprism, citation key format, and render checks. Use for 「建 qmd」「apaquarto」「輸出 word」「出一版 word」「Word 改完寫回 qmd」「合併總檔」「檢查 render」「畫圖主題」 or /mentor-apaquarto."
license: CC-BY-4.0
metadata:
  version: "2.2.0"
---

# Mentor apaquarto

Version 2.2.0. The document layer of the mentor family. The pack
(`pack.md`, 濃縮包) holds what the paper says, paper-brew decodes it,
mentor-writing writes the prose, mentor-testing tests the content. This
skill builds the Quarto project the prose is written into from the first
sentence, and checks that it renders to an APA manuscript. It never writes
argument or prose, and never changes the pack.

Set 2026-11-30 by the author. Main reference: the apaquarto pages
"Writing" (https://wjschne.github.io/apaquarto/writing.html) and
"Template Options" (https://wjschne.github.io/apaquarto/options.html).
Read them when an option is missing here or a build fails; the fixes below
stay as they are for the version they were tested on.

## Layout

```
project/
  pack.md                # the approved pack
  report/                # frozen report, read only (VERSION, estimates, fit, tables, figdata, derived, CHECKS, inline.csv)
  figures/               # every figure's image, made by its script from figdata, and a diagram's source
  archive/v<N>/          # the qmd files behind Word version N, made by build.py
  paper/
    main.qmd             # YAML, one read-only report chunk, includes
    _setup.qmd           # introduction
    _theory.qmd          # only when the journal's papers have one
    _method.qmd          # empirical papers and journals with a Method section
    _report.qmd          # results, or one section per study
    _sowhat.qmd          # discussion
    _figtbl.qmd          # every figure and table of the body
    _appendix.qmd        # appendix headings with their tables and code
    _abstract_en.qmd     # a second-language abstract, when the journal wants one
    refs.bib
    dots.md              # the map from the pack to paragraphs
    zh_apa.lua           # Chinese papers only: APA punctuation of citations
    postprocess.py       # optional: the journal's own layout, format only
    word/                # draft.docx, and the numbered versions
    returned/            # Word files the author handed back
    _extensions/         # apaquarto, installed here
```

Rules:
- The part files follow the journal's sections, not the pack's. Setup,
  studies and remark are the pack's shape; the map in `dots.md` says which
  file each paragraph goes to. Leave out a part the paper does not need.
- Part files start with an underscore so Quarto does not render them alone.
- The first line of each part file is a comment with the pack version it
  was written from: `<!-- pack v3 -->`.
- The paper folder runs no analysis and draws no figure. Figures are image
  files in `figures/`. Tables read a table csv from `report/`. Any value
  that needs arithmetic is computed in the report program and stored as a
  derived field.
- Working notes stay in plain md outside `paper/`.

## Install

The fixes below were tested on apaquarto 5.0.16 only. `quarto add
wjschne/apaquarto` installs the newest version instead (7.3.2 on
2026-12-25), so in the paper folder, once per paper, copy `_extensions/`
from an earlier paper that has 5.0.16. With no such paper, run `quarto
add`, tell the author the version is untested, and check each fix below. It
asks whether to trust the extension author. Commit `_extensions/` with the
paper so every machine renders the same version. Record the apaquarto
version in log.md and keep it until the paper is submitted. After an
upgrade, check each fix again.

Order for a new paper: make `paper/`, add the extension there, write
main.qmd (next section) with its `lang`, then, from the project root,
`python <this skill>/scripts/build.py a4` once for an A4 template. When
`lang` is Chinese it also puts `zh_apa.lua` in the paper folder. Then
`build.py draft`.

## main.qmd

```yaml
---
title: "Full Title"
shorttitle: "Running Head"
author:
  - name: Author Name
    corresponding: true
    orcid: 0000-0000-0000-0000
    email: name@example.edu
    affiliations:
      - id: aff1
        name: University
        city: City
        country: Country
abstract: 'One paragraph on one line, in single quotes.'
keywords: [keyword1, keyword2, keyword3]
author-note:
  disclosures:
    data-sharing: "..."
    conflict-of-interest: "The author has no conflict of interest to declare."
bibliography: refs.bib
lang: en
papersize: a4
floatsintext: false
documentmode: man
mask: false
format:
  apaquarto-docx:
    reference-doc: apaquarto_a4.docx
---
```

A paper in Chinese sets `lang: zh-TW`, and adds the filter and the labels:

```yaml
format:
  apaquarto-docx:
    reference-doc: apaquarto_a4.docx
    filters:
      - at: post-render
        path: zh_apa.lua
```

Without the filter a citation prints as 「Barnett 等 (2005)」 with
half-width brackets, a Chinese reference as 「王小明, 李大華, & 林美玉.」, and
a space stands before every 表 and 圖. It changes punctuation only. In one
bracket each work keeps its own commas: 「（Lord, 1960；王小明，2020）」. A
project keeps the filter it was built with; copy the new `zh_apa.lua` in by
hand to update it. Write Chinese authors in refs.bib as whole names in
braces, `{王小明} and {李大華}`.
Without the labels, English ones appear in the output:

```yaml
language:
  crossref-fig-title: "圖"
  crossref-fig-prefix: "圖"
  crossref-tbl-title: "表"
  crossref-tbl-prefix: "表"
  crossref-eq-prefix: "公式"
  crossref-apx-title: "附錄"
  crossref-apx-prefix: "附錄"
  figure-table-note: "註"
  section-title-abstract: "摘要"
  section-title-appendixes: "附錄"
  section-title-references: "參考文獻"
  title-block-author-note: "作者註"
  title-block-correspondence-note: "本文通訊作者為"
  title-block-keywords: "關鍵詞"
  citation-last-author-separator: "與"
```

Notes on the fields:
- `build.py` renders `main.qmd` only. A translation beside it
  (`main.en.qmd`) is rendered with `quarto render main.en.qmd`, and its
  Word file numbered by hand like the draft it translates.
- `abstract` is one line in single quotes. As a `|` block it disappears
  from the Word file (5.0.16), and in double quotes a LaTeX backslash
  breaks the YAML.
- The numbers in the abstract are typed: it stands before the chunk that
  reads `inline.csv`. `build.py` lists those that are not in that file.
- `suppress-author-note: true` when there is no author note; `corresponding:
  false` alone leaves an empty heading.
- The title is printed again above the first section. When the first part
  opens with its own heading (「緒論」, "Introduction"), set
  `suppress-title-introduction: true`.
- `papersize: a4` works for .pdf and is ignored by .docx, which takes its
  page from `reference-doc`. That is what `build.py a4` makes.
- Turning the title page off also removes the abstract. For anonymous
  review keep it and use `mask: true` with
  `suppress-title-introduction: true`.
- `apaquarto-html: {embed-resources: true, knitr: {opts_chunk: {dev:
  png}}}` when an HTML copy is wanted: its default needs the svglite
  package. `apaquarto-pdf: default` adds a PDF.
- `floatsintext: false` is the default and puts figures and tables at the
  end, the usual APA submission form. Set `true` only for a reading copy.
  Then every float appears where `_figtbl.qmd` is included, so a reading
  copy needs figures split into the part files.
- `documentmode: man` for submission. `jou` gives a journal-like preprint
  in .pdf and Typst.
- `mask: true` for anonymous review. List self-citations to hide under
  `masked-citations`.
- `apaquarto-typst: default` may be added as a fast PDF route.

Body of main.qmd:

````
```{r}
#| include: false
rpt <- read.csv("../report/inline.csv", colClasses = "character")
rpt <- setNames(rpt$value, rpt$key)
```

{{< include _setup.qmd >}}

{{< include _theory.qmd >}}

{{< include _method.qmd >}}

{{< include _report.qmd >}}

{{< include _sowhat.qmd >}}

# References

::: {#refs}
:::

{{< include _figtbl.qmd >}}

{{< include _appendix.qmd >}}
````

The appendix comes last. Before `_figtbl.qmd`, its heading would turn the
body's tables into Table A1.

A level-1 heading after the references is read as an appendix, and the
objects after it are numbered A1; `{.unnumbered}` does not prevent it. A
second-language title and abstract that the journal wants there are written
with no heading:

```
::: {custom-style="Author"}
**English Title**

**Abstract**
:::

One paragraph of abstract.

*Keywords:* word, word
```

The report chunk only reads files. It never filters, mutates, summarises
or fits anything. An inline number in the parts is `` `r rpt["key"]` ``:
`inline.csv` holds it as printed, so nothing is rounded or formatted in the
paper. A number it lacks is added by the report program, not typed.

## Part files

- Headings are the journal's sections and the labels in `paper/dots.md`,
  word for word, with their ids (`{#claim-1}`).
- No code chunks. Inline code only reads `rpt` fields.
- Citations by key: `[@key]`, `@key`, `[@key1; @key2]`, `@key ['s]`.
  Every key exists in refs.bib. Words that share the bracket go inside it:
  `[…的定義；@key]`. `（…[@key]）` prints two brackets.
- An inline number read from the report is traced, not yet visible. The
  reader must also find it in a figure or table of the paper
  (mentor-writing, Visible).
- Citation key format (set 2026-11-30): first author's family name, year,
  first word of the title, all lowercase, no separators. Example:
  `smith2020reading`. Skip a leading article (a, an, the). Strip accents,
  hyphens and spaces from the family name (`vandenoord1997note`). For a
  Chinese-language entry use the romanized family name and the first word
  of the English title, or of the romanized title when there is none. If
  two entries collide, add more title words to both, up to three
  (`smith2020readinggrowth`, then `smith2020readinggrowthacross`). Keys are never renamed after a
  part file cites them, so check for a collision when an entry is added.
- Cross-references only to objects: `@fig-label`, `@tbl-label`,
  `@eq-label`, `@apx-label`. Never to text locations (mentor-testing D18).
- A family name with a particle is braced in refs.bib, `{van Zyl}, J. M.`,
  or it prints as "Zyl". Read the rendered citations once.
- Appendices: `_appendix.qmd`, a level-1 heading with `{#apx-label}` each.
  Their figures and tables keep `fig-` and `tbl-` labels and print as
  Table A1. Appendix code is a saved script (`analysis/appendix-code.R`)
  that was run once and gives the paper's numbers.

## _figtbl.qmd

Figures, from image files:

```
![Caption Stating the Verdict](../figures/fig-main.png){#fig-main fig-alt="..." apa-note="One-line note."}
```

Tables, from a report table csv:

````
```{r}
#| label: tbl-compare
#| tbl-cap: "Caption Stating the Verdict"
#| apa-note: "One-line note."
#| tbl-colwidths: [30, 40, 30]
read.csv("../report/tables/tbl-compare.csv", colClasses = "character", check.names = FALSE) |>
  knitr::kable()
```
````

The report program writes `report/tables/` as printed: final headers, no
leading zero where APA drops it, a dash for an empty cell. Read as text, or
R turns 0.000 into 0.

Rules:
- Labels start with `fig-` or `tbl-` and match the leaves listed in
  pack.md. The number in the body stays within the pack's limit.
- Captions are the captions on the object cards, word for word.
- A wide table sets `tbl-colwidths` (percent, one per column); without it
  Word squeezes a column to one character per line. Rough width on A4: 3
  percent per Chinese character and 1.5 per Latin letter of the longest
  word, plus 2. An interval 「[−0.33, 0.11]」 needs about 18. Ten narrow
  columns are about the most a portrait page holds. One header row only: put the
  group in the label, 「偏誤：雙前測」.
- Image files: PNG at 600 dpi for .docx and .pdf, with the vector PDF kept
  beside it for the journal. Sizes in cm, set by the figure script. Open
  both: Chinese letters or the minus sign can turn to boxes in the PDF only
  (use a font that has them, for example `cairo_pdf` with Noto Sans CJK or
  Microsoft JhengHei, and look again).

Figure style (set 2026-11-30). Figure scripts use ggplot2 with the ggprism
package (https://csdaw.github.io/ggprism/reference/index.html):
`theme_prism()` as the theme, `scale_colour_prism()`, `scale_fill_prism()`
and `scale_shape_prism()` for scales, `guide_prism_minor()` or
`guide_prism_offset()` for axes, and `add_pvalue()` only when a test result
belongs on the figure. Check argument names on the package's reference
pages before the first figure of a paper. Where ggprism is not installed,
`theme_classic()` with the same sizes will do.

Text and numbers on the figure are as large as the panel allows:
- Draw each figure at its final printed size in cm (one column about 8.5
  cm wide, full width about 17 cm on A4). Never draw large and shrink, which
  shrinks the text with it.
- Set the theme's base size to 14 pt where the panels leave room. The
  floor, which Q12 tests: no text on the figure is
  smaller than 10 pt at the printed size: axis numbers, axis titles, legend,
  facet labels and annotations.
- Numbers written on the plot with `geom_text()` or `geom_label()` use the
  same point size as the axis numbers (size in pt divided by `.pt`).
- Make room for large text by removing ink, not by shrinking type: fewer
  axis breaks, short axis titles with units, direct labels in place of a
  legend when there are four series or fewer, at most six panels per
  figure, and rounding to the digits the claim needs.
- One style object per paper: a single `theme_paper <- theme_prism(...)`
  and one palette, defined once in the figure script folder and used by
  every figure.

Design for greyscale print first (set 2026-11-30). Colour is allowed, but
many journals, domestic ones especially, print in grey, so every figure
must still read without colour:
- Colour is never the only cue. Each series also differs in point shape,
  line type or fill pattern, and is labelled directly where possible.
- Choose the paper's one palette so its colours differ in lightness, not
  only in hue. Ordered groups go from light to dark.
- At most four series per panel. More than that go to facets.
- Filled areas next to each other get an outline, so they separate in grey.
- Captions and text never name a series by its colour ("the blue line").
  They name it by its label or line type.

Notes under figures and tables:
- An `apa-note` starting with `NoNote` drops the "Note." prefix.
- `disable-apaquarto-processing: true` allows a multi-page table in .pdf,
  but then `apa-note` is not shown.

## One qmd, numbered Word files

The qmd files are the master from the first sentence to submission. There
is one copy, with fixed names, no date and no version number, and every
change goes into it. Word is an output.

```
python build.py draft                    # paper/word/draft.docx, overwritten each time
python build.py release NAME "note"      # paper/word/NAME_v7_20261225.docx
python build.py plain [FILE.docx]        # notes/plain.md, for readers and checks
python build.py pages [FILE.docx]        # notes/pages/p01.png ..., to look at
```

- **Release** a version whenever a Word file goes to the author, a
  co-author or a journal. It gets the next number and never overwrites an
  earlier one. The script also copies the qmd files and the pack to
  `archive/v7/` and writes one line in log.md. It refuses when pack.md
  exists and its first line does not approve its current version, when an
  included part file names another pack version in its first line, when
  pack.md changed after an earlier release under the same version, and when
  its own check finds a fault (a ✗).
- **Draft** is for checking the render. It has no number. Look at its pages
  before a release.
- The script renders in a temporary folder with an ASCII path: apaquarto
  cannot load its Lua modules from a path with Chinese characters, and a
  synced folder may lock files during clean-up.
- The script also gives negative numbers in Chinese text a run of their
  own; without it Word parts the minus sign from its number at a line end.
- A numbered list prints single-spaced in a double-spaced paper. Put steps
  in a table, and research questions in sentences (「研究一回答……」).
- A journal's own layout (font, spacing, page breaks) goes in
  `paper/postprocess.py`, which the script runs on the docx. It changes
  format only, never text.

### Writing Word edits back to the qmd (Word 改完寫回 qmd)

1. Save the returned file as `paper/returned/NAME_v7_作者改.docx`. Read
   its version number; do not assume it is the latest.
2. List the author's edits: mentor-writing's
   `python check_scope.py paper/word/NAME_v7_….docx paper/returned/NAME_v7_作者改.docx`.
   Comparing with the version the author had, not with today's qmd, keeps
   their edits apart from changes made since. When the qmd moved on, its
   state at v7 is in `archive/v7/`.
3. An edit that changes a claim, a number, a citation or the order goes
   to the author as a list first, with what it touches in the pack. An
   edit to words goes straight in.
4. Write each edit into its part file, in the author's words. Change
   nothing else in that paragraph.
5. Render a draft and run check_scope.py on it against the returned file.
   Every difference left is one you can name: a later change, or an edit
   waiting for the author. Then release the next version.

A manuscript that was finished in Word and never had a qmd is brought in
the same way: build the part files from the Word file, render, and compare
paragraph by paragraph, cell by cell, and by page count, until nothing is
left unexplained.

### Where a change goes

| Change | Where |
|--------|-------|
| A claim, its evidence, a study, the order | pack.md first, approved by the author, then the part files |
| Words in a sentence or paragraph | The part file that holds it |
| A number | The report program, new report version. Never in a qmd |
| The content of a figure or table | The report or figure script, then regenerate the image |
| A caption or note | The object card, then _figtbl.qmd |
| A heading | `paper/dots.md`, then the part file |

## Tests

Run after every build. Each is right or wrong from the files. Write one
TEST line per result in log.md, with who set to mentor-apaquarto.

- Q1 Render. `build.py draft` ends without a ✗ and prints no warning about
  unresolved references or missing citations.
- Q2 References resolve. The output has no `?@fig`, `?@tbl`, `?@eq` or
  `?@apx`, and no citation key printed as text.
- Q3 Citation keys. Every key in refs.bib follows the key format
  (family name, year, first title word, lowercase). Every key used in the
  parts exists in refs.bib, and
  every entry used was checked against Crossref (mentor-testing C5).
- Q4 Numbers come from the report. In the part files, every number with a
  decimal point or a percent sign outside inline code is listed. Each one
  is moved to an inline `rpt` value unless it is a year, or a design
  constant (a level, a cut-off, a nominal rate) in a method cell of the
  pack, or a worked example whose inputs are on the page. The abstract's numbers are on the list `build.py` prints.
- Q5 No computation in the paper folder. Scan the code chunks and inline
  code, not the prose or the YAML, for calls that fit models or change data
  (`mutate(`, `filter(`, `summarise(`, `group_by(`, `lm(`, `glm(`, `sem(`,
  `ggplot(`). Any hit fails. Code shown to readers and not run is exempt.
- Q6 Objects match the pack. Every `fig-` and `tbl-` label in
  _figtbl.qmd and _appendix.qmd is a leaf in pack.md, is cited at least once in a part file,
  and has the caption of its card, when it has one, word for word. Every image path exists, and
  the body holds no more objects than the pack's limit.
- Q7 Pack version. The comment line of each part file equals the version
  in pack.md, and pack.md's approval line names that same version.
- Q8 Text-location references. The D18 scan on the part files.
- Q12 Figure text size. Every figure script uses the paper's one theme
  object, sets its output size in cm, and sets no text size below 10 pt.
  Open each image at 100 percent of its printed size and confirm the
  smallest text is readable.
- Q13 Greyscale. Convert each figure to greyscale and view it. Every
  series can still be told apart, and no caption or sentence refers to a
  series by colour.
- Q9 Page and format. Every format is A4, the running head shows the
  short title, the abstract is there, and figures and tables sit at the end
  when `floatsintext` is false. Run `build.py pages` and look at the
  changed pages: squeezed columns, a title broken inside a word, a number
  cut in two and a lost symbol show up nowhere else.
- Q10 Masked build, before submission only. Render with `mask: true`. The
  output contains no author name, affiliation, email, ORCID or listed
  self-citation.
- Q11 Budget. Words per level-1 section, pages and objects, against the
  limits in pack.md (mentor-testing D11).

Output:

```
mentor-apaquarto build: PASS / FAIL      apaquarto [version]   pack v[N]   report v[N]   Word v[N] / draft
Formats   : docx [ok/fail]  pdf [ok/fail]
Failed    : [Q-ID] [file and line] [what to change]
Numbers to move to inline fields: [list or none]
```

## Handoffs

- The pack and the decoding steps: paper-brew. The tree, the object cards
  and the template profile: mentor.
- Prose inside the part files: mentor-writing.
- Content tests (D, C, T): mentor-testing.
- A failed Q test that needs a new report field: back to the report
  program, new report version, then rebuild.

## Rules

- Never write or rewrite prose. Never change a heading or caption.
- Never compute inside the paper folder.
- Never read plan-archive.md.
- Report a failed test with its file and line, then stop.