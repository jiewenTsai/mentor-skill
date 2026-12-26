# Files

Where every mentor skill writes, and in what form. Tools that show a
project (such as treehouse, an optional viewer) read these places and forms and nothing else: a file
written anywhere else, or a line in another form, is not seen. Every skill
of the mentor family follows this file. When a rule here and an older
habit of a project disagree, this file wins; move the old files (see
Moving an old project).

## The folder

```
<project>/
  plan.md  log.md  tests.md  reviewer-notes.md  status.yaml
  pack.md                     the pack (濃縮包): the approved argument (see Pack)
  author-notes.md             notes from the author to every skill
  placement.yaml              where the author puts each object (see Objects)
  plan-archive.md  tests-archive.md   replaced text, dated (see Current and history)
  archive/<YYYY-MM-DD>/       what a tidy moved out of the way, never deleted
  archive/v<N>/               the draft and pack behind Word version N
  framings.md                 mentor-framing: the ten lines and the candidates
  report/                     the current report version, at the top
    VERSION                   first line: the version, e.g. v1.2
    derived.md  CHECKS.md     derived values with formulas; the checks
    inline.csv                every number the prose prints (key,value)
    *.csv                     result tables (small; one row per cell or item)
    tables/                   each table as printed: <label>.csv, final headers
                              and formats, all text
    estimates/  data/         raw output, not shown
    figdata/                  the data of each data figure
    objects/                  one card per object (see Objects)
    old/v<old>/               earlier versions, never deleted
  figures/                    every figure's image, and a diagram's source
  paper/
    main.qmd                  the draft; parts it includes sit beside it
    main.en.qmd ...           translations: <name>.<lang>.qmd
    _setup.qmd ...            the parts, with a leading underscore: _theory,
                              _method, _report, _sowhat, _figtbl (objects of
                              the body), _appendix
    _abstract_en.qmd          the abstract in a second language, if any
    zh_apa.lua  postprocess.py  _extensions/   the build's own files (see
                              mentor-apaquarto)
    refs.bib                  the references; key: family name, year, first
                              title word, lowercase (smith2020reading)
    dots.md                   the map: pack cell, claim and dash per paragraph
    adversarial-report.md  coldread-report.md  gates-report.md
    word/                     Word output: draft.docx, <name>_v<N>_<YYYYMMDD>.docx
    returned/                 Word files the author handed back, with .md
  notes/                      working notes; skeleton.md (what the Skeleton
                              reader gets), plain.md (the paper as plain
                              text), pages/ (page images), pack-changes.md
                              (old and new sentences waiting for approval),
                              pack-check.md (where the text holds each pack
                              cell)
  source/                     a manuscript written elsewhere
  reviews/round<N>/           decision letter and reviews; revision-map.md
                              and response.md once written
```

- Names are fixed: no dated copies (`plan.md.bak_…`, `GATES_20261204.md`)
  beside these files. A gate's report is `paper/gates-report.md` in phase
  2 and 3; in phase 1 the gate's result is the gate table and the TEST
  lines. Keep history in log.md and in `report/old/`, not in copies.
  The one exception is Word output (see Paper).
  Never copy a file to keep its old version: treehouse keeps a version of
  every working file before each turn (`.treehouse/versions/`); without
  treehouse, replaced text goes to the archives below.
- Analysis programs live where the project keeps code (`R/`, `analysis/`,
  or `report/` beside the output); the report names them.
- Working notes that fit nowhere above go to `notes/`. Nothing a gate
  reads lives there, and no reading copy of the paper sits in `paper/`: a
  tool would take it for the draft.

## plan.md

The header, one field per line, `Key: value`, before the first `## `
heading:

```
# plan: <short name>
Working title: ...
Target journal: ...
Writing language: zh-TW | en
Rigor: strict | standard | light
Status: active | paused | submitted | revising | accepted | closed
Answer: ...
Phase: <1|2|3> <explore|form|refine>   since YYYY-MM-DD   day N of 21
Decision point: <GO|NARROW|PIVOT|STOP> on YYYY-MM-DD
Plan version: vN on YYYY-MM-DD   mentor <version>
Frozen: tree <date|-> / report <date|-> / pyramid <date|->
```

The gate table, rows in this order and this form (state: not run, pass,
fail, skipped; Decision holds its exit):

```
| Gate      | State   | Date       |
|-----------|---------|------------|
| 1 Framing | pass    | 2026-11-12 |
| Decision  | GO      | 2026-11-15 |
| 2 Report  | not run |            |
| 3 Pyramid | not run |            |
| 4 Draft   | not run |            |
| 5 Release | not run |            |
```

The tree sits under a heading `### 3. Hypothesis tree`, as in the
template: `TOP: ...`; a sub-claim line starts with its number (`1 ...
confidence: low`); a leaf line is indented and starts with its id and
`test:` (`  1a test: ...   KILL LEAF`); its `kill if:`, `checks:` and
`object:` lines follow, indented. `kill if:` holds a threshold, a
direction (`direction: ...`), or `none (describe only)`; it is never
left empty. Notes in a field go after it in
parentheses; never put a second value on the line.

## Current and history

What a skill reads at the start of work holds only what is true now; the
path that led there is history and lives elsewhere.

- plan.md holds only what holds now: no superseded, old-version or
  history sections. Text that is replaced moves, in the same turn, to
  `plan-archive.md` under a dated heading.
- tests.md is the test table, one row per test with its latest status; a
  rerun changes rows in place. What a run found goes in its TEST lines and
  in `paper/gates-report.md`, which each run overwrites, as each cold read
  and adversarial pass overwrites its own report. A new tests.md version
  moves the old table to `tests-archive.md`.
- A field holds its current value only: the Gate notes in plan.md and
  `next` in status.yaml are rewritten, not extended with "the old note
  was ...". The old value moves to `plan-archive.md`; log.md already
  records when it changed.
- log.md is never shortened, but each line stays short (about 200
  characters); detail goes in a file the line names.
- **Tidy** (整理檔案). When plan.md or tests.md passes about 300 lines
  outside its tables, or holds a line of over 1000 characters that is not
  a table row,
  when a dated copy or a backup folder sits in the project, or when the
  author asks: list each move (from, to, why), ask the author once, then
  move. Replaced plan or test text goes to the two archives; dated
  copies, backup folders, per-round change notes and folders of an older
  layout go to `archive/<YYYY-MM-DD>/` with their paths kept. Never
  delete. Log one CHANGE line with part `files`.

## Pack

`pack.md`, from `templates/pack.md`. First line: `核准：YYYY-MM-DD，v3，`
and the author's own words (`Approved:` in English); empty until the author
approves. The version is the one in the header; when the two differ, the
pack is not approved. A claim, its evidence or the order changes only in a
new version. `代理暫定：` (`Provisional:`) in place of `核准：` marks a
version agents went on with at the author's request; it never gives a
numbered Word file. A draft may be written from it, and the gates run, but
D26 stays open until the author approves.
Then the header fields, `## Setup`, two to four `## Study N：... {#claim-N}`,
`## Remark`, and `## 葉子` (`## Leaves`), a table with one row per figure,
table or formula: label, kind, the cell it supports, body or appendix,
source file. A table of steps or advice holds words, not results: it is
typed in the draft as a pipe table and follows the pack, not the report.
When the object limit is full, a descriptive table goes to the appendix
first, then an object whose numbers another one repeats. The leaf table
replaces the pyramid table of plan.md. Tools keep the old
names: the gate row `3 Pyramid` and the `pyramid` date of the Frozen line
are the pack's.

## log.md

One line per entry, append only, each about 200 characters at most:
`YYYY-MM-DD | TYPE | part | what | why or evidence | who`. TYPE is one of
DECISION, CHANGE, FREEZE, REOPEN, REREAD, TEST, NOTE, STATUS, SKIP,
WITHDRAW. A pipe inside a field is written `\|`. Parts used by tools:
`leaf 2a` (a leaf), `plan.framing`, `plan.rigor`, `step.<id>` (SKIP). A
wrong line is taken back by a WITHDRAW line, never edited.

## author-notes.md

Short notes the author writes for whoever works on the project next (a
tool such as treehouse adds them). Each note:

```
## A3 | 2026-12-04 | open
The author's text, one or more lines.

> Claude 2026-12-04: what was done, or why it cannot be.
> author 2026-12-05: a follow-up; the note is open again.
```

- Status is one of open, done, cannot, kept. kept is a standing rule
  (「以後都…」): it binds every later step, writing above all.
- Read this file at the start of every session, before any other step
  (except mentor-coldread, which never opens it; mentor-testing only
  reports its open notes).
  Answer every open note in that session: do it, or say why not, in one
  `> Claude YYYY-MM-DD:` line under it (more lines start with `>`), and
  set the status. A note that would change a claim, a number or the tree
  is asked about first and stays open until the author answers.
- Never change or delete the author's text or a reply; never renumber.
  New notes from a session's own talk with the author are not written
  here; they go to log.md as usual.

## placement.yaml

Where the author wants each figure, table, formula, algorithm and code
listing, one line per object (a tool such as treehouse writes it):

```
fig-steps: main         # in the body
tbl-items: appendix     # in the appendix
eq-score: off           # left out of the paper; stays in report/
lst-fit: appendix       # code shown in the paper
```

- Keys are object labels, or a figure's file stem. Only a labelled
  object can be placed: give every table, algorithm and code listing in
  the draft a label (`::: {#tbl-x}`, `::: {#alg-x}`, `::: {#lst-x}`
  around it). A table that directly follows another table takes an
  anchor line, `[]{#x}`, just before it instead: a div would remove the
  paragraph that keeps the two apart in Word. An appendix figure or table
  that the text names keeps its `fig-` or `tbl-` label and is printed as
  Table A1. Only a part that must have no number (a piece of another table)
  avoids Quarto's `tbl-`, `lst-` prefixes: `apptbl-A4`, `applst-A4`. An object not listed
  is placed by the skill, as before.
- The author's choice wins. Whenever the paper is written, revised or
  assembled, make it match: move the object, and its citations in the
  text, to the body or the appendix; drop an off object and every
  reference to it. Log each move as a CHANGE (part: paper).
- Never write this file; ask the author when a choice breaks a claim
  (an off figure that the takeaway rests on).

## status.yaml

From `templates/status.yaml`, rewritten whole whenever plan.md, log.md or
tests.md changes. Keys and value words as in the template; plan.md wins.

## Report

- The current version is at the top of `report/`; VERSION's first line
  names it. Before a new version, move the old files into
  `report/old/v<old>/`. (A project may instead keep each version in its
  own folder, `report/v1.2/` with its VERSION; the newest wins.)
- Result tables are CSV with a header row, at most a few hundred rows.
  Raw output goes in `estimates/` or `data/`.
- `inline.csv` has two columns, `key,value`: each number the prose will
  print, as text, rounded and formatted as printed (`-0.28`, `.224`,
  `[-0.36, 0.14]`), with a key that names the cell (`d_speed_latent`). The
  report program writes it, so no number is typed or rounded in the paper.
- After the freeze numbers do not change. Printing a number the report
  already holds (a column, an appendix table, a line of `inline.csv`) is a
  minor version (v1.1), not a REOPEN. So is appendix code that reproduces
  numbers already there. A minor version copies only the files it changes
  and VERSION to `report/old/`; the raw estimates stay where they are. A
  caption or note may be corrected on its card with a log line.
- Figures: the image in `figures/` (PNG, and a vector PDF beside it),
  named by its label (`fig-bias.png`). A data figure has its data in
  `report/figdata/` with the same stem and a script that names that stem;
  a diagram has its source beside the image (`.pptx`, `.mmd`, `.dot`).

## Objects

Every object other than a figure has a card, `report/objects/<label>.md`;
a figure may have one for its caption, note and leaf. Every figure and
table has a caption and a note (on its card or in the draft); every
equation names what each of its symbols means. Labels start with
`fig-`, `tbl-`, `eq-`, `alg-` or `lst-` (code; `code-` in older projects),
with `app` before it for an unnumbered part, and are the labels the draft
uses.

```
---
kind: equation          # figure, table, equation, algorithm, code
caption: The verdict, as printed
note: The APA note under it
leaf: 2a
source: report/bias.csv # table: its CSV; algorithm: the program that runs
                        # it; code: file and lines, R/sim.R:40-62
script: report/check-eq1.R  # table: what writes it; equation: what checks it
symbols:                # equation: what each symbol means, one per line
  \theta_j: ability of person j
  a_i: slope of item i
---
The derivation in LaTeX ($$ ... $$), or the algorithm in numbered steps.
```

## Paper

- `paper/main.qmd` with `lang:` set to the writing language; parts are
  included with `{{< include _part.qmd >}}`.
- `paper/dots.md`: a heading as the draft prints it, with its id and
  budget, then one row per paragraph:

  ```
  ## 截距是否相等 {#claim-1} (900 字)
  | ¶ | pack cell | claim | dash |
  |---|---|---|---|
  | 1 | Study 1 發現一 | 九個截距有兩個不相等 | tbl-fit, row 3 |
  ```
- Tables of the draft are pipe tables followed by a caption line
  `: Caption {#tbl-label apa-note="..."}`, or code chunks with
  `#| label:` and `#| apa-note:`. Images: `![Caption](../figures/x.png){#fig-x apa-note="..."}`.
- Math is LaTeX: `$...$` inline, `$$...$$` on its own lines for display.
  Every symbol in the text is inline math (`$\lambda_i$`, `$c_{ik}$`),
  never plain text or Unicode (`λ_i`, `c_ik`).
  A display formula that the text refers to has a label after it,
  `$$ ... $$ {#eq-label}`, and a card of the same label with its symbols.

- The draft is one copy under fixed names, edited in place from the first
  sentence to submission, with no version in its name. Word is output. A
  Word file handed to the author, a co-author or a journal gets the next
  number, `paper/word/<name>_v<N>_<YYYYMMDD>.docx`, and is never
  overwritten; the draft and pack it came from are copied to
  `archive/v<N>/`, and one NOTE line in log.md says what changed. A test
  render is `paper/word/draft.docx`, overwritten each time.

## Moving an old project

A project from an older mentor version may keep files elsewhere (a report
under `02_inputs/report/`, gate reports in a drafts folder, dated plan
copies). Before other work in such a project, list each file that is not
where this file says, with where it should go, and ask the author once.
Then move each into place, and what has no place into
`archive/<YYYY-MM-DD>/`; delete nothing. Log one CHANGE line per folder
with part `files`.
