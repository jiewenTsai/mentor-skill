# Changelog

## 26.0.1 (2026-12-28)
- The pack is written as points, no longer as short paragraphs. Each point is
  one whole claim in one or two sentences; reasons, conditions and contrary
  cells stand one level below it. Only the draft abstract is a paragraph. The
  two tables, the length (a quarter of the full text) and the decoding steps
  stay the same.
- Why: in a comparison on two invented studies (eight papers) points kept
  slightly more of the planned claims (114 against 108 of 120) with fewer
  unsupported statements (7 against 12). Model graders preferred the papers
  from paragraphs in 15 of 24 comparisons, but a blind reading by a person,
  which was set beforehand to decide, found one pair about equal, with
  slightly better prose from points.

## 26.0.0 (2026-12-27)
The first part of the version number is now the year, and the four skills share
one number. The next major version in 2027 will be 27.0.0. There is no version
10 to 25.

Eight skills become four, and the five gates give way to encoding and
decoding. The skill texts shrink from about 280,000 characters to 80,000.
- mentor takes a paper from an idea to the pack. It now holds the framings
  (mentor-framing) and the part of paper-brew that writes the pack. The three
  phases, the gates and tests.md (mentor-testing) are gone: the author's
  approval of the pack is the only fixed stop.
- mentor-writing takes the pack to the full text. It now holds the decoding
  steps of paper-brew and the Quarto and Word part of mentor-apaquarto.
- mentor-coldread keeps two readers: a source check and an outside read.
- mentor-voice (0.1.2 before): the public example gains a rule on connectives,
  and more of its examples are invented anew.
- The pack is a quarter of the full text, never more, and opens with two
  tables: research questions with their answers and sections, and headings
  with their figures, tables and formulas. In eight test papers every
  question, heading and object stood where the tables said.
- Decoding ends with a smoothing pass by a reader who did not write the
  draft and who follows the author's voice profile. Connectives are used
  only for a real turn.
- Headings are numbered 1., 1.1, 1.1.1 by Quarto, in Chinese and English.
  The reference list and appendices carry no section number. Word files no
  longer end with an empty page.
- Removed: check_pack.py (check_text.py measures the pack), the fallback
  converter md_to_apa_docx.py, status.yaml and the other templates that
  belonged to the gates.
- The chat-app pack has 9 knowledge files. prompts/instructions.md is
  rewritten for the new flow and has not been tested in ChatGPT or Gemini.
- What was tested, and what was not, is in README.md.

## 9.4.0 (2026-12-27)
Four invented studies were packed and written out again, with 34 planted
claims each, and 32 errors were planted in two of the papers. What the
9.3.0 pack still lost, and what no check caught, is repaired here.
- Pack (mentor, paper-brew 2.3.1): after each finding the whole table is
  read once more for the cell that goes against the claim, and for whom or
  in what range the claim holds. The contrary cell gets its number in the
  boundary cell. An exception left in a table hardly ever reached the text.
- mentor-testing 0.11.1: D26 needs `notes/pack-check.md` at Gate 4. In the
  trial three of four writers skipped it.
- mentor-writing 0.9.1: the Reader's JUMP is a step the reader had to
  supply, looked for at each "because", each new question or design choice
  and each finding that points the other way. It caught one of the two
  missing steps that every check had passed.
- Plans compared on eight papers published after the model's knowledge
  cutoff, graded blind by another model: full skill 88.3 per cent, the
  short version (`prompts/instructions.md`) 86.6, no skill 87.9. The plan
  stage shows no measured gain on this score, which was close to its
  ceiling. No rule was removed, and none will be added to that stage
  without a test that shows it helps.

## 9.3.0 (2026-12-27)
A clean-up after an audit of all eight skills and three small trials.
No rule was added to the tree; contradictions between files were removed.
- Pack (mentor, paper-brew 2.3.0): the Yes says when it holds and how sure
  it is. A so-what in the setup and the studies is optional. What the agent
  inferred is marked `推論：` (`Inferred:`) and shown to the author. Method
  cells list every reason; a cited work gets a few words on what it found;
  tables give the two raw numbers. In the trials these were what an encoded
  pack lost or invented most often.
- Decoding: the figure or table is opened again before each paragraph.
  After the sentence check, each pack cell is looked up in the text
  (`notes/pack-check.md`), and the Auditor marks what is MISSING.
- Kill leaf: SKILL.md and intuition card 20 now give the same cell (against
  a rival, the practical one; against the truth, the hardest) and the same
  question for a user habit. A reading is never the kill leaf.
- mentor-writing 0.9.0: citations are counted with repeats, 20 to 30 per
  1,000 English words in an introduction (13 to 20 per 1,000 Chinese
  characters). The old 15 to 20 was a counting fault. Methods papers have
  shorter paragraphs. The reader prompts hold the limits of their marks.
- mentor-testing 0.11.0: Gate 4 runs once, on the whole draft; open DOUBT,
  INFERRED and MISSING marks block. mentor-coldread 0.4.1: an introduction
  that opens with the paper's own advice is a finding.
- `check_pack.py`: empty or bracketed claims fail, the language is checked,
  versions are compared in full. `check_text.py`: text after a formula is
  no longer lost, sentences ending in an acronym are split, a missing
  include is reported. `check_scope.py`: ids, labels and footnotes are
  compared. mentor-apaquarto 2.2.0: `zh_apa.lua` keeps spaces in Latin
  keywords and handles years with a letter, editors and accented names;
  `build.py release` stops when the parts and the pack do not match.
- `tests/`: script tests, run by `build.sh`.

## 9.2.0 (2026-12-25)
A Chinese paper now follows the structure and the size of an English
journal article. The numbers come from 25 English articles.
- mentor-writing 0.8.0: new section "The model: an English journal article"
  in `writing.md`: sentence and paragraph length, citations per 1,000
  words, each section's share, the moves of each section, and at most 1.5
  Chinese characters for each English word. The introduction opens with a
  claim the field accepts, not with the paper's advice and an example (the
  9.1.0 rule is gone). The discussion takes one paragraph per finding and
  compares it with earlier studies. Works are cited in brackets at the end
  of a claim, after at least the abstract was read. `check_text.py` prints
  these sizes next to the English reference values.
- Pack template: the target length is English words times 1.5; the And
  lists two to four findings, each with its literature; the reference list
  names every work to be cited.
- paper-brew 2.2.1 and mentor-apaquarto 2.1.1 join this repository.
  `build.sh` checks that paper-brew's copies of `pack.md` and
  `check_pack.py` equal mentor's.
- mentor-writing 0.8.1 (2026-12-27): three rules after Gewin (2018, Nature
  555, 129-130) and Mensh and Kording (2017, PLOS Computational Biology).
  The discussion deals with another plausible explanation of the main
  finding; parallel points keep one order and one sentence form; the last
  sentence under a Results heading answers its question. Paragraphs still
  open with their claim, not with context.
- mentor-voice 0.1.2 and mentor-writing 0.8.2 (2026-12-27): the example
  profile gains the five-part abstract, in Chinese and English with an
  invented example, and the rule for a score unit of the instrument's own.
  A Chinese paper gets both abstracts, with the same claims and numbers.

## 9.1.0 (2026-12-25)
Fixes from three short test papers (two in Chinese, one in English) that
agents wrote, reviewed and revised with 9.0.0.
- Pack: the approval line names the version it approves, and
  `check_pack.py` compares it with the pack's. A quarter of the target
  length is a guide; 4,000 Chinese characters or 2,000 English words stays
  the limit. New cells: theory (optional) and the cost of the advice. When
  the claim is advice, the fault of the old practice is an And, and the But
  is what makes the advice hard. Advice says what to conclude when results
  disagree. `--skeleton` writes the file the Skeleton reader gets.
- Kill leaf: name the condition in which the recommended option would lose;
  with none, the result holds by construction (Gate 1, S22).
- Report: `inline.csv` holds every number the prose prints, as printed.
- mentor-writing 0.7.0: a paragraph keeps its dot's claim, not its wording;
  the citable rule stands word for word in the abstract and the conclusion
  only; a condition is told once per section; the target length is a
  ceiling; a check that decides the main claim gets an appendix table
  instead of being cut; a cited work that recommends another method is
  answered. adversarial.md: the pack is audited before it is approved; new
  marks CLASH, STUCK, OVERREACH and ADDED; an order for answering reviews
  (wording, one list of pack changes, cut before adding, reread).
  `check_text.py` finds more size words, tells appendix objects apart and
  prints the change in length.
- mentor-voice 0.1.1: two example phrases replaced by invented ones.
- mentor-coldread 0.4.0: follow the advice on a case of one's own; what the
  cited source itself advises; repetition; results known in advance; an
  admitted limitation can still be a finding.
- mentor-testing 0.10.0: S22, D1, D4, D21, D24, D25 and D26 follow. D11
  has no lower bound. The author-notes test is N1; F1 is Fit only.
- Second round. The same three reports were written up with the skills as
  they were before 9.0.0 and with 9.1.0; six blind judges of six chose the
  9.1.0 text. What they still missed became rules: an ordinary case in the
  first paragraph, a lighter abstract, advice in steps as a table, two or
  three numbers per results paragraph, no cutting of a step the reader
  needs. Rewritten with these rules, the three papers were again preferred
  to their earlier versions (one judge each).
- `check_scope.py` now sees titles, images and table chunks;
  `check_text.py` counts qmd, plain text and Word alike.
- Contradictions between files settled: names of the part files, `lst-`
  for code, the kill condition in the tree form, the glossary's rules, the
  pack step in revision mode. The chat-app package now holds the pack
  template.

## 9.0.0 (2026-12-25)
- The pack (濃縮包, `pack.md`) replaces the pyramid table and the list of
  dots in plan.md. Writing is encoding, then decoding: phase 1 ends with
  the whole argument as setup, two to four studies and a remark, at most a
  quarter of the target length and never over 4,000 Chinese characters or
  2,000 English words; the author approves it in their own words; phase 2
  only lays it out in the journal's sections. New `templates/pack.md` and
  `scripts/check_pack.py`. Tools keep the old names: gate row
  `3 Pyramid`, the `pyramid` date, `paper/dots.md` (now the map).
- Phase 2 writes front to back, the abstract last (it was results first).
- The skeleton read moves to the pack, before it is approved. D25 moves to
  Gate 3; D26 (the pack) is new; D1 also asks that a reader can see each
  number in a figure or table; D11 also covers the journal's limits.
- mentor-writing 0.6.0: Introduction, Theory and Discussion state their
  claim first, then And, But, Therefore; Method and Results And, And, And;
  a Discussion paragraph ends with its so-what. New rules, merged into
  the old ones: Visible, Forward, others' studies, strength by kind of
  sentence, edit only what was asked. New `scripts/check_text.py` and
  `scripts/check_scope.py`.
- mentor-coldread 0.3.0: visible on the page, forward flow, title check,
  the journal's current guidelines, the claim read per section.
- files.md: the draft is one copy with no version; Word files handed out
  are numbered (`paper/word/<name>_v<N>_<YYYYMMDD>.docx`) and their
  sources kept in `archive/v<N>/`.
- mentor-testing 0.9.0. The plugin version now follows mentor's.

## 8.12.0 (2026-12-05)
- Headings follow the tree (mentor-writing writing.md, mentor SKILL.md,
  D21): `#` is a template section; under Theory and Results one `##` per
  sub-claim (`{#claim-N}`) and one `###` per leaf when a sub-claim shows
  several (`{#leaf-Na}`), in tree order; Method has a `##` per study;
  Discussion's conclusion, recommendation and limitations carry `{#top}`,
  `{#rule}`, `{#limits}`. A label is a short topic and the verdict is the
  first sentence, never the heading. At most one body figure or table per
  lowest heading; appendix objects do not count. A `#` section with no
  lead paragraph has 「—」 as its verdict. The pyramid table's last column
  is Node. mentor-writing 0.5.0, mentor-testing 0.8.2.

## 8.11.3 (2026-12-05)
- placement.yaml (files.md): a table right after another table is
  labelled by an anchor line `[]{#x}`, not a div, so Word keeps the two
  apart; a label that must not be numbered avoids `tbl-` and `lst-`.

## 8.11.2 (2026-12-05)
- placement.yaml (files.md, mentor-writing): algorithms and code listings
  are placed too, like figures, tables and formulas. Only a labelled
  object can be placed, so every table, algorithm and code listing in the
  draft gets a label (`::: {#tbl-x}`, `::: {#alg-x}`, `::: {#lst-x}`).
  mentor-writing 0.4.6.

## 8.11.1 (2026-12-05)
- Tidy (files.md): the 300-line mark counts lines outside tables, and a
  table row is never a long line. A long test table is current content.

## 8.11.0 (2026-12-05)
- Current and history (files.md): plan.md and tests.md hold only what
  holds now. Replaced plan text moves to `plan-archive.md`; a rerun
  changes rows of tests.md in place and a new version moves the old table
  to `tests-archive.md`; gate, cold-read and adversarial reports are
  overwritten each run. A field (Gate notes, `next` in status.yaml)
  holds its current value only. log.md lines stay short (about 200
  characters).
  No backup copies: treehouse keeps each file as it was before every turn.
- Tidy (整理檔案): past about 300 lines or a line of over 1000
  characters, or with dated copies or backup
  folders in the project, list the moves, ask once, then move into the
  archives or `archive/<date>/`; never delete. Moving an old project now
  moves instead of copying.
- A session starts from status.yaml, plan.md and the last 30 lines of
  log.md, not the whole log. mentor-testing 0.8.1 writes tests.md rows in
  place, with no run sections.

## 8.10.0 (2026-12-05)
- Every leaf's `kill if:` is required, in one of three forms fixed before
  the run: a threshold, a direction, or `none (describe only)`. Only a
  threshold or direction leaf can support the top or a sub-claim; a
  describe-only leaf is background. Never invent a number when the author
  has none; offer a direction.
- Verdicts are read in another pass: the run writes numbers to the
  report and names the file and columns; the author, mentor-testing or a
  fresh subagent given only the leaf's `kill if:`, `checks:` and those
  columns writes passed, failed or inconclusive. mentor-testing 0.8.0:
  K1 and S22 need a filled `kill if:`, S22 fails a sub-claim held up only
  by describe-only leaves, K2 fails a verdict written by the pass that
  ran the leaf.

## 8.9.0 (2026-12-04)
- Placement: `placement.yaml` holds the author's choice for each figure,
  table and formula: main (the body), appendix, or off (left out of the
  paper, kept in report/). treehouse writes it; skills make the paper
  match and never write it (files.md; mentor-writing 0.4.5).

## 8.8.0 (2026-12-04)
- Author notes: `author-notes.md` holds short notes from the author
  (treehouse has a tab for them). Every skill reads it at the start of a
  session, answers each open note under it (`> Claude date: ...`) and
  sets it done, cannot or kept; a kept note is a standing rule for all
  later work. mentor-testing 0.7.0 adds F1: open notes are reported, and
  block at Gates 4 and 5 with any kept note the draft breaks
  (mentor-writing 0.4.4, mentor-framing 0.2.1).

## 8.7.1 (2026-12-04)
- Objects: an equation card lists what each symbol means (`symbols:`, one
  `symbol: meaning` line each); every figure and table has a caption and
  a note. A display formula the text refers to is labelled
  `$$ ... $$ {#eq-label}` and has a card of that label. D20 checks both
  (mentor-testing 0.6.1).
- Inline math: every symbol in the text is `$...$` LaTeX, never plain
  text or Unicode such as `c_ik` or a Greek letter with `_i`
  (mentor-writing 0.4.3, files.md).

## 8.7.0 (2026-12-04)
- Rigor: plan.md's Rigor line (strict, standard, light) says how strict
  the paper is. Each level leaves some steps optional; the author may
  skip one with a reason, logged as SKIP (a new log type) with part
  `step.<id>`, and a skipped gate is marked skipped. Gate 1 and the kill
  leaf stay required at every level.
- Objects: besides figures and tables, an equation (a derivation), an
  algorithm or a code listing can show a leaf, and a derivation can be a
  leaf. Each object other than a figure has a card in `report/objects/`
  with its caption, note, leaf, source and script; D20 checks them.
- `references/files.md`: one layout for every skill of the family and
  for the tools that show a project (treehouse): every path, file name
  and line format, object cards, and how to move an old project (copy
  into place, ask once, log it). mentor-testing 0.6.0 adds F0 (files in
  place) to every gate; mentor-writing and mentor-framing point to it.
- mentor-framing 0.2.0: goes through all ten framings, one draft topic
  each, before proposing two or three; writes them to `framings.md` and
  logs the pick as a DECISION on `plan.framing`.

## 8.6.0 (2026-12-03)
- Revision mode (`references/revision.md`), for 「審稿回來了」「審查意見」
  「被退稿」 or a manuscript handed in with its reviews. The editor's
  letter is read first (revise, reject with reviews, scope). Every
  comment is then mapped onto the tree before any text changes: the
  project's frozen tree, or a quick tree rebuilt from the manuscript with
  Draft mode's rules and a top the author confirms. Each row names the
  node, one of four kinds, the test ID and the cost; the author decides
  Accept, Negotiate or Decline. Then new analyses, text, checks in new
  contexts (Reader, Opponent, Auditor when numbers change, cold read) and
  the response letter last. Files go in `reviews/round<N>/`.
- The chat-app instructions point to revision.md; the Gate 1 list there
  moved to the gate map in tests.md, which the pack already holds.

## 8.5.0 (2026-12-03)
Three changes that cut the cost of a paper without changing what is tested.
- Gates run on Sonnet: in Claude Code, mentor-testing (0.5.0) starts its
  agent on Sonnet unless the author asks for another model. The tests
  check files against fixed rules; building the tree, the report and the
  prose stays on the author's model.
- A gate run again reruns only what is open: rows not passed, and passed
  rows whose object changed since (a file in the caller's list of changed
  files, or a later log line naming it). Every row reruns when tests.md
  has a new version, when the author asks, and at Gate 5. Kept rows are
  listed under `Carried` in the gate output.
- Each phase starts in a new chat. plan.md, log.md, tests.md and the
  report carry what the next phase needs.

## 8.4.1 (2026-12-03)
- Report layout: the current version sits at the top of `report/`, and the
  first line of VERSION names it. Before a new version, the old files move
  into `report/old/v<old>/`; no run is deleted. Before, each version could
  sit in its own folder (`report/v1.2/`), and tools reading the report could
  not tell which one was current.

## 8.4.0 (2026-12-03)
- plan.md's `Manuscript language:` becomes `Writing language:`: the
  language the draft is written in, which may differ from the journal's.
  The output language is chosen when the Word file is assembled; another
  language is a translation beside the draft (`paper/main.<code>.qmd` and
  `<part>.<code>.qmd`), made with mentor-writing. An English paper can
  then keep a Chinese version, and a Chinese draft can go out in English.
- Phase 3: the author can hand back the edited Word file (treehouse saves
  it in `paper/returned/` with a text version that keeps tracked changes).
  The mentor merges the edits, stops on any edit that changes a claim, a
  number, a citation or the tree, and updates the translation if one
  exists.
- Gates run in a fresh context: a new chat, or in Claude Code a subagent
  given only the project files.

## 8.3.2 (2026-12-03)
- The manuscript language is decided in phase 1, step 6, with the target
  journal, and kept in plan.md's new `Manuscript language:` line (`zh-TW`,
  `en`). Phase 2 writes in it and sets it as `lang` in `paper/main.qmd`.
  Before, nothing said which language the draft was in, and assembly took
  whatever `main.qmd` had.

## 8.3.1 (2026-12-03)
Three fixes found by a trial of 8.3.0 on a fictional form-phase draft
(14 reader runs in separate contexts).
- The Auditor also gets the claims table of plan.md (its verified source
  rows), not the rest of plan.md. Without it, claims about the parent that
  were verified in phase 1 came back UNTRACED.
- Readers get the text as a reader of the paper sees it: rendered, or
  plain text with figure and table numbers, author-year citations, and no
  comments or planning notes. Raw cross-reference keys were reported as
  LOST by every run.
- A skeleton LOST or JUMP that the paragraph under the earlier dot will
  close (sample sizes, conditions, the outcome) is kept when that dot's
  dash names where; the Reader checks it later. A missing claim or
  question is never closed this way.
- mentor-writing 0.4.1.

## 8.3.0 (2026-12-03)
Four changes to the adversarial method, after a look at how current
paper-writing agents, automated reviewers, self-correction and debate
studies, writing centres and proposal reviews test a draft.
- **Three runs, keep what recurs.** The Skeleton reader, the Reader and
  the Opponent each run three times per round, independently. A finding is
  kept when two of three runs make it at the same place; one-run findings
  are listed as single and do not block (a strength-3 objection is kept
  from one run). The Auditor runs once and its marks are checked against
  the source instead of voted. Repeated independent reads are steadier
  than one read or a writer-critic debate.
- **A different model for the readers** when the tool allows it, written
  in the report header. Same model is allowed and noted.
- **Citations checked against the cited work.** The Auditor opens each
  cited work's full text and marks the citation SUPPORTED (page or
  section), PARTIAL, NOT FOUND or NO ACCESS; it never judges from a title
  or an abstract. PARTIAL brings the sentence down to the source;
  NOT FOUND and NO ACCESS go to the author.
- **Skeleton read before the paragraphs.** Phase 2 gets a new step 2:
  readers see only the title, headings and dots, and state what the paper
  and each section will claim; the dots change until that matches the top
  and the verdicts. Structure is fixed before any paragraph exists, so the
  late pass does not have to catch everything.
- Readers are not asked which problem matters most; the author ranks the
  kept findings.
- mentor-testing 0.4.0: D23 counts matches across runs; D24 adds PARTIAL,
  NOT FOUND and NO ACCESS; new D25 (skeleton read) in Gate 4.
  mentor-writing 0.4.0. instructions.md stays at 8000 characters.

## 8.2.0 (2026-12-03)
- Phase 2 gets an adversarial pass between the files and the cold read
  (mentor-writing 0.3.0, `references/adversarial.md`). Three readers who
  did not write the draft test it, each in a new context with only its
  files: a zero-based Reader restates every paragraph in one sentence and
  marks LOST terms, JUMPs and DOUBTs; an Auditor marks every sentence with
  a number, result or citation TRACED, MISMATCH, UNTRACED or INFERRED; an
  Opponent gives the strongest objection to each verdict, with its kind
  and a strength from 1 to 3. The writer answers every finding with a
  status (fixed, kept, author, REOPEN) and changes only the text: no
  hedges, no defensive sentences, objections are never written in by the
  writer, and a missing analysis is REOPEN. At most two rounds; a round
  that makes the changed paragraphs worse is reverted. The role prompts
  are fixed, so two runs look for the same things. Saved as
  `paper/adversarial-report.md`.
- mentor-testing 0.3.0: Gate 4 adds D23 (read cold: the last isolated
  Reader round matches every dot, no LOST or JUMP open) and D24 (traced:
  no MISMATCH or UNTRACED open, every strength-3 objection has a status).
- Chat-app pack: the pass is appended to `writing.md`; instructions.md
  names it and stays under 8000 characters.

## 8.1.2 (2026-12-03)
- New log type WITHDRAW: a wrong log line is taken back by appending a
  line (`withdraws YYYY-MM-DD "first words" ...`, same part), never by
  editing log.md. Quoting the first words names the exact lines, so lines
  of the same day that still hold are kept. A leaf's state in `status.yaml` comes from its latest
  line that is not withdrawn. Found when a resumed session voided a run
  and a dashboard kept showing the void numbers.

## 8.1.1 (2026-12-03)
Wording fixes found by building three test projects with 8.1.0, each of
which wrote `status.yaml` unprompted:
- A leaf's state in `status.yaml` comes from its latest log line; a long
  run logs a NOTE when it starts, so "running" has a source. A leaf that
  passed in part, with the qualifier in the top, is passed.
- NARROW's change to the top is the decision point's own change, not a
  REOPEN.
- The Files list names `figures/` and `report/figdata/` (made with the
  first figure).
- `status.yaml` template: `day` is the day of the current phase; gate
  values listed; a not-applicable count added.
- The SKILL.md body showed the old version number.

## 8.1.0 (2026-12-03)
- New project file `status.yaml` (template in `skills/mentor/templates/`):
  a summary of plan.md, log.md and tests.md for tools that read the
  project, such as a dashboard. It holds the phase and its day, the
  decision, the gates, the blocking-test counts, each leaf's state
  (todo, running, passed, failed, inconclusive, described, dropped) and
  the next action. mentor rewrites it whole whenever one of those files
  changes; mentor-testing (0.2.1) updates its gates and next action.
  It adds no new information, and plan.md wins when the two disagree.
  Skipped without file access, so the chat-app pack is unchanged.
- How the tree is built is unchanged.

## 8.0.0 (2026-12-03)
- Four stations become three phases around the hypothesis tree. From
  agile, two ideas are borrowed, with no ceremonies: explore is the
  sprint, and the draft from form is the MVP.
  - **1 Explore** (at most 21 days): the plan (old station 1, steps 0 to
    6, unchanged), Gate 1 before the kill leaf runs, then the runs (old
    station 2). Leaving it needs Gates 2 and 3: the frozen report, the
    template profile, and the pyramid the author approves.
  - **2 Form** (one day): assembles the draft from the frozen pyramid:
    dots, paragraphs, files (four qmd parts with mentor-apaquarto if
    installed), a cold read saved as `paper/coldread-report.md`, Gate 4
    saved as `paper/gates-report.md`. A missing analysis is not fixed
    here: REOPEN, back to explore.
  - **3 Refine** (about a week): the author edits, the mentor polishes.
    Before a change to the tree, the mentor shows the log lines behind
    the current choice, the tests it would void and the cost; the author
    decides, and the change is logged as REOPEN. Gate 5, submit.
- Decision point after the kill leaf, logged as a DECISION: GO, NARROW,
  PIVOT (rewrite the top from the failed leaf's ghost row) or STOP. Only
  STOP ends a topic. An author's doubt (an advisor's idea they do not
  believe) is a low confidence, so its leaf runs early.
- Countdown in explore: decision point by day 7, most verdicts by day
  14, exit by day 21; then what is verified is frozen and the rest goes
  to the next-fork list. Only the author extends.
- Every figure is made in phase 1 and is traceable or editable: its
  image in `figures/`; for a data figure, its data in `report/figdata/`
  and the script that draws it; for a diagram such as a flowchart, an
  editable source (.pptx, Mermaid or DiagrammeR). Format follows
  mentor-apaquarto's figure style when installed, otherwise printed size,
  text 10 pt or more, readable in grey, PNG 600 dpi with a vector PDF.
  Phase 1 cannot end without them (Gate 3, D20).
- How the tree is built is unchanged: the plan steps, intuition cards and
  kill-leaf rules keep their text (only "station 1" reads "phase 1"), so
  the recovery runs of 7.1.0 still apply.
- plan.md gains Phase, day count, decision point, and the mentor version.
  The glossary defines phase and decision point and maps the old station
  numbers.
- mentor-testing 0.2.0 (gate timing by phase; Gate 4 saved as a report),
  mentor-writing 0.2.1, mentor-coldread 0.2.2, mentor-framing 0.1.1:
  wording for the phases.
- A dry run across files settled ten wordings: the pyramid ends phase 1
  in the README diagrams; the report freezes after Gates 2 and 3; S19
  runs before the pyramid is drafted; phase 1 also hands over the terms
  table; claims rows carry a status and only verified rows enter the
  paper; the decision point fills its plan.md line; the chat pack logs
  the framing as a DECISION and sizes n to the negligible range.

## 7.1.0 (2026-12-03)
- Station 1 is renamed framing (Gate 1 likewise). How steps 1 to 6 pick
  the tree is unchanged.
- New optional step 0, used only when the author brings an idea with no
  parent and no top. The mentor checks the idea against three
  pseudo-framings (literature has overlooked, open the black box,
  literature-based puzzle), each a diff with no HARM, then proposes two or
  three of ten framings after Zuckerman's "On genre" (2017). Each framing
  gives the reader's belief before and after (a draft of the top), a
  draft diff and a draft rule. The framing is logged as a DECISION, not a
  plan.md field; the paper type still sets the gates.
- mentor-framing 0.1.0, new: step 0 as its own skill. Modes: frame an
  idea, and name the framing of an existing paper. It holds
  references/framings.md (ten framings, three pseudo-framings, methods
  versions) and ends with a hand-off block for station 1.
- mentor-testing 0.1.0, new: Test mode and references/tests.md move out
  of mentor, so building and testing sit in separate skills. The gates
  and tests are unchanged. mentor hands each station to it.
- The chat-app knowledge pack is unchanged in content: tests.md comes from
  mentor-testing and the framings follow psychometrics.md. The glossary
  defines framing. The chat instructions add step 0 and drop lines
  repeated in the knowledge files.
- Nine contradictions between files, found in a dry run, are settled in
  wording only:
  - candidate trees stay in the chat until there is a parent; the plan
    template's "0. Candidate trees" loses its number (step 0 is framing);
  - redoing one parent table is a check reported first, never a leaf or a
    purpose (intuition card 5 now agrees with the glossary);
  - plan.md and log.md are the author's working files; the private-profile
    rule covers the paper and files that leave the author;
  - F1 passes with the template marked unchecked and logged for checking
    before station 3; neighbour trees wait until then;
  - an [ASSUMED] value counts as not filled for the author's decisions
    (top, thresholds, confidences, verdicts); mentor asks the author to
    replace them before Gate 1;
  - S22 needs a negligible range only when the top claims absence or
    agreement, as SKILL.md already said;
  - T2 and T3 apply to the OLD row, T6 to the HARM row;
  - the glossary defines qualifier and [ASSUMED], and station 1 is
    "1 Framing" there too;
  - station 1, step 6 ends with a hand-over block (top, kill leaf,
    unchecked rows, assumed values, files to bring).
- Two station-1 rules get a clarifying sentence, wording only, after a
  recovery run on ten papers (each was met in seven or more papers, with
  different choices and no consistent cost):
  - a one-sided or direction-only leaf is inconclusive when its interval
    contains the threshold or zero; precision is sized against the
    distance to the threshold, with no invented band width;
  - when the author names one procedure inside a family, NEW is pinned
    to it; when they name only the idea, the family stays.
- Recovery check: on the same ten papers, 7.1.0 matched 6.1.0's
  station 1 (tree recovery -2.4 points, within run noise; kill leaf,
  sub-claims holding and risk hits level or better). A candidate rule
  for unnamed baselines was tested on ten new papers and not adopted.
- mentor-coldread 0.2.1: points "can I submit?" to mentor-testing.
- Release builds seven zips.

## 7.0.1 (2026-12-03)
- mentor-voice 0.1.0, new: the voice part of mentor-writing as its own
  skill. Modes: build a profile from the author's texts, calibrate it over
  rounds of author edits, check a passage, and publish a rules-only copy.
  It holds voice.md (what to measure, six warmth moves), the blank
  profile, and examples/voice-profile-example.md: one author's profile
  after four calibration rounds and a cold-session test, with rules only
  (no name, sources, counts or quotations; example sentences are made up).
- mentor-writing 0.2.0: drafts, polishes and translates; reads the voice
  profile but no longer builds or calibrates it.
- mentor 7.0.1: points voice requests to mentor-voice. No method change.
- Release adds mentor-voice-skill.zip (five zips).

## 7.0.0 (2026-12-03)
- Thresholds fixed before the run are no longer required. Writing the
  story after seeing the results is normal practice, and a reviewer cannot
  tell a private log from a story told afterwards. Two lines hold whatever
  the order of work: report every run, and never write a result found
  after the run as predicted. Without a public preregistration (OSF, a
  registered report), the prose says "we found", never "the hypothesis
  was supported".
- Thresholds become optional notes in log.md, kept for one use: stopping
  the author and the mentor from reading a near miss as a pass. A reading
  changed after the result is logged with the new TYPE REREAD; changing
  is allowed, hiding it is not. The top may be rewritten from the results
  at Gate 2.
- A criterion chosen after seeing results is reported beside the parent's
  and the usual alternatives (AIC and BIC both). The parent's criteria are
  the external anchor a reviewer can check.
- Changed: SKILL.md (principle 1, station rules, tree, station 2, rules),
  tests.md K1, K2, S22, glossary, intuition card on negligible ranges,
  plan template, chat-app instructions (7996 characters).
- mentor-coldread 0.2.0: pass 2 flags a result written as predicted with
  no public preregistration cited, and a criterion that looks chosen for
  the result with no usual alternative shown.
- mentor-writing 0.1.1: no blanks or [CHECK] placeholders in the text;
  what is missing or inferred is listed in the reply under
  「可能要改的地方」. The voice method was calibrated on one author over
  four rounds (Chinese edits fell from about 1 per 100 characters to 0;
  English had none) and passed a cold-session test (about 0.3 per 100).

## 6.2.0 (2026-12-03)
- Writing moves out of mentor into a new skill, **mentor-writing** 0.1.0:
  `references/writing.md` (unchanged rules, one added line: a calibrated
  voice profile wins on word-level rules), `references/voice.md` (what a
  voice profile measures, six warmth moves, calibration) and
  `templates/voice-profile.md`. The aim is prose that sounds like the
  author, a little warmer; de-AI rules become a final check.
- mentor's Writing mode becomes a hand-off to mentor-writing. The chat-app
  knowledge pack still carries writing.md, so it stays at 10 files.
- Untested: the voice method has been tried on one author's papers, with
  no calibration round yet.

## 6.1.1 (2026-12-03)
- Keep the axis: when a turn does not move the paper toward the current
  gate (or after three turns with no step toward it), say so, write the
  idea to the next-fork list, restate the top, station and one next
  action. Replaces the one-line next-fork rule, so no rule is added.
- mentor-coldread 0.1.1: the revised manuscript no longer carries
  「＿＿＿＿」 blanks. What only the author knows is left as written and
  listed in the reply under 「可能要改的地方」.

## 6.1.0 (2026-12-03)
Station 1 (plan and tree) from the mentor-exp test bed, batches 11-14,
then a paired run against 6.0.3 on batch 14's ten papers (same setter
keys, author answers and citers; one run per arm). A blind judge preferred
6.1.0's plan in 8 of 10 (rule fixed before the run: 7); TR 80.3 against
66.3, higher in 7, lower in 0; kill leaf strict 12/20 against 5/20,
lenient 18/20 against 13/20; HOLD and RISK within noise. The gain comes
after the author's answers: 6.0.3 moved the kill leaf to OLD's harm in 5
of 10 papers (1 strict point), 6.1.0 in 1.
- Card 20: the branch is decided by "If the habit turned out to cost
  almost nothing, would you still write this paper?" No: OLD's harm is
  the kill leaf. Yes: NEW against its reference, the habit's cost a
  sub-claim. A shortcoming that holds by construction is HARM context.
  The 6.0.3 question is retired.
- Card 21: a hedge sets a leaf's form, never its rank or presence.
- Neighbour trees: the template and up to four same-shape papers in the
  target journal, read as trees; evidence on venue, shape, design arms
  and the hardest cell only; never the kill leaf, not votes, no new arm.
- Leaf fields: threshold source, checks, three outcomes (pass, fail,
  inconclusive) with a ghost-deck column; precision sized to the
  negligible range; rivals at their authors' settings. Gate 1, station 2
  steps 3-5 and the pyramid map follow these fields.
- Issue-tree seeds for an author who cannot write the top.
- Short instructions: the above in brief; trimmed to stay under 8,000
  characters (the log line format now points to SKILL.md).
- Writing principles (writing.md): plain words (淺語) in Chinese and
  English, short chains with zero-based reading, inverted triangle, ABT.
  ZH→ZH rewrite is minimum change and keeps the author's words; translation
  keeps the source's plain register; However/Therefore and 因此/然而 only
  where sentences really follow or contrast. The 口語→學術 table is
  replaced by a 淺語 table for words the writer adds. Source: the author's
  corrections on one manuscript; both mentor versions had raised the
  register (和→與, added 因此/然而). Not a recovery-experiment result.
- L1 renamed "Outsider read" (also at Gate 3), so "cold read" means only
  mentor-coldread. Draft mode and the description route 冷讀, 校稿 and
  投稿前檢查 to mentor-coldread.
- New companion skill **mentor-coldread 0.1.0** (skills/mentor-coldread):
  a manuscript-only, reviewer-style read in nine passes with one findings
  table. First blind run on one unpublished manuscript: of 14 real
  problems found earlier by two gate reviews, 10 found, 2 in part, 2
  missed (both now in the checklist). Built as its own zip.
Not merged (untested; stations 2-4 other than the writing principles,
and the novelty-reading procedure, stay in mentor-exp). Waiting list: q087 (a hedged "maybe" became the kill
leaf), q093 (a comparison the author only complained about was added),
q089 (kill leaf on a secondary trait); and, at two cases, a new estimator
or SE judged by coverage instead of against the Monte Carlo truth.

## 6.0.3 (2026-12-03), stable
From batch 9 and a re-score of the methods kill leaf with a second,
independent setter (batches 8-9). Two setters agreed on the kill leaf in
8 of 10 papers; the mentor found a defensible kill leaf in 85% but the
paper's own in only 40-50%. The misses had a direction: when a paper had
to show first what an old habit costs, card 20 pulled the kill leaf to
NEW against its reference.
- Card 20, SKILL.md step 3 and the short instructions: a habit complaint
  is the HARM. If nobody has shown what the habit costs, the kill leaf is
  OLD's harm against the truth and NEW is a sub-claim; if the cost is
  known, the kill leaf is NEW against its reference. One question to ask
  the author when unsure.
- Card 14 points to card 20 for this choice.

Declared stable after batch 10 (six new methods papers): kill leaf 7/12
against the setter's key (6.0.2: 5/12), 9/12 against any defensible leaf,
risk on a real trouble spot 0.83, claims holding 88%. The one miss with a
cause (the habit was one condition in a comparison of two procedures) is
on the waiting list.

## 6.0.2 (2026-12-02)
From batch 8 (ten new papers on 6.0.1). 6.0.1 held: kill leaf 12/20
(substantive papers 8/12, up from 2/8), tree recovery 72, risk placement
0.95, claims holding 87%. One fix from a two-paper pattern in methods
papers (q041, q042), where the kill leaf missed:
- Card 20, SKILL.md step 3 and the short instructions: a complaint about a
  user habit that NEW does not replace (skipping a check, one value
  reported as certain, a default model) is the HARM and the rule, not the
  job. The kill leaf stays NEW against its reference; the contrast with the
  habit or a verdict change on the worked example is a sub-claim.
- Card 14: the "default" in a tutorial's contrast is the one NEW replaces.

## 6.0.1 (2026-12-02)
From batch 7 (ten new papers on 6.0, each run three times). 6.0 was stable
(kill score the same in at least 2 of 3 runs for 10/10 papers; TR spread
4.5) and held on tree recovery (77.7), risk placement (0.8) and claims
holding (91%); the kill leaf reached 11/20, just under the 12/20 bar.
Small clarifications, no new mechanism:
- Card 20 scoped to method, measure and model papers. In substantive
  papers (who drops out, what predicts Y) the kill leaf is the focal
  association in the adjusted model; a raw gap or proxy is a sub-claim
  (q023, q024, q027 pattern). Also in the step-3 shape list.
- Card 21: a hedge that still names a direction ("not sure, maybe higher")
  keeps a direction-only leaf, as card 17 says.

## 6.0.0 (2026-12-02)
5.9 frozen after a generalisation test on eight papers never used before
(batch 6): kill leaf 10/16, Tree Recovery after the author's answers 71,
risk placed on a real trouble spot in 7 of 8, claims holding 81%. No
content change from 5.9.
Known limits: card 20 can misfire on substantive (non-method) papers,
taking a proxy as the reference; a merged tree can lose its descriptive
sub-claims at the answer step.

## 5.9.0 (2026-12-02)
From batch 5b (card 21 worked; card 20's construct type misfired on a
mediation top).
- Card 20: for a top that says "X works through M", the kill leaf is the
  mechanism (X -> M and the indirect effect at the right level); the total
  effect and any contrast with OLD are sub-claims. Complaint types laid
  out as a list.
- Cards 20 and 21 use neutral examples, not cases from the test papers.

## 5.8.0 (2026-12-02)
- Card 20 and step 3: a third complaint type. "OLD treats the construct as
  the wrong kind of thing" -> the kill leaf is the new conception holding
  on its own terms (holdout structure, the path at the right level); the
  contrast with OLD is a sub-claim (2 papers in batch 5).

## 5.7.0 (2026-12-02)
From batch 5 (9 papers: 5 instruments, 4 empirical; citers via OpenAlex).
Stop rule failed on two of three items: one instrument kill leaf scored 0
(a construct complaint), and empirical Tree Recovery at T1 was 56 (needed
65). Risk placement passed (RISK_HIT 0.89). One fix, untested:
- Card 21, "a hedge stays a hedge" (4 empirical papers): "mostly", "not
  sure", "maybe" get a direction-only leaf or none, never a size threshold;
  no effect the author did not name becomes a sub-claim. Also in step 3.
- Waiting list: card 20 on a construct complaint (2 papers), not applied.
- Experiment IDs removed from the skill text.

## 5.6.0 (2026-12-02)
From batch 4b (5.5 re-run on seven papers: kill leaf 45% -> 75%, but
control q007 fell from 2 to 1). Card 20 grabbed a test the author mentioned
in passing as the kill reference.
- Card 20 and step 3: the kill leaf tests the author's complaint (HARM),
  which a fuzzy author always has. Costly examiner test -> agreement with
  it; old test does not reach some ages -> precision and targeting there.
  A comparison mentioned in passing is a sub-claim.

## 5.5.0 (2026-12-02)
From validation batch 4 (5 batch-3 papers re-run with 5.4, plus 5 new ones).
Two of three stop-rule items passed: the mentor's tree held in 3 of 5
paired papers by blind judge (batch 3: 0/5; HOLD% >= 80 in 4 of 5), and new
papers reached mean Tree Recovery 70.8 at T1. The kill leaf failed: 9 of 20
points (45%, needed 50%). Per the protocol, only this item was fixed.
- Card 20, "the kill leaf is NEW doing its own job against a reference"
  (5 papers): in five misses the key's test was already in the tree as
  another leaf. Kill leaf = NEW against the truth, the incumbent where both
  fit, or the examiner test it stands in for, in the hardest cell; a
  contrast with a patch, a default or a structure check is a sub-claim.
- Shape defaults split: tutorial = contrast on the example; new software
  for an existing model = agreement with the incumbent (not a
  precondition); proxy instrument = agreement with the examiner test.

## 5.4.0 (2026-12-02)
From recovery batch 3 (ten 2026 papers from Zotero; Tree Recovery 48.6 at
T0, 49.4 after citers, 67.0 after the author's answers; batch 2 gained 3.6.
Grader noise about ±10 points, same sign on every step).
- Card 19, "a tree that holds is bold only in its kill leaf" (6 papers):
  a blind judge preferred the mentor's plan to write but the paper's plan
  to hold. Sub-claim 1 holds by construction; numbers in leaves, not the
  top; keep the author's hedges; no unnamed arm. Also a rule in step 3.
- Kill leaf defaults per shape rewritten (8 papers): derived methods are
  checked against the truth in the hardest cell; tutorials on the contrast
  in their running example; arguments on their one concrete case.
- Update procedure: merging worked (10/10 merged, +18 TR); added a rule for
  leaves the merged trees disagree on; the mentor's objection may not
  reverse the author's direction; citers set rule, HARM and venue but
  never add a sub-claim; never make the author pick between outcomes they
  named together.
- Ten card rewrites and five new cards (14 tutorial contrast, 15 derived
  NEW vs truth, 16 an argument's one case, 17 the aside carries the
  direction, 18 history and criterion), plus card 19.

## 5.3.0 (2026-12-02)
From recovery batch 2 (ten papers; Tree Recovery 45 at T0, 49 at T1; the
real top was among the candidates in 8 of 10; the solver's plan won the
blind comparison in 10 of 10, with caveats).
- Station 1 is now "guess the tree, then update it": two or three candidate
  trees with probabilities before the first question, updated after each
  piece of evidence; merge rather than swap; a non-answer moves nothing;
  the mentor's own objection is a qualifier, not evidence. Candidates table
  added to plan.md.
- intuition.md rewritten: the six cards narrowed with "not when" clauses
  (cards 3 and 6 misled more often than they helped); seven new cards seen
  in 2+ papers (the complaint names where NEW wins; a one-signed price; a
  non-answer is not a null; tool papers claim it works; aggregates hide
  local movement; more categories; a recalled paper does not pivot the plan).
- Kill leaf by shape revised (6 papers): NEW against the expert OLD in the
  deciding cell; a sure-pass precondition is not a kill leaf; when trees
  are close, the test that changes which tree is on top.
- A fallback is a comparator only if it estimates the same quantity.
- Pruning never drops the author's named HARM or deliverable.
- Negligible range only when the top claims absence or agreement, in the
  reader's unit, fixed before the data.
- Shapes: "argument" replaces "derivation and demo"; tools, resources and
  procedures share one row.

## 5.2.0 (2026-12-01)
From recovery batch 1 (ten papers, mean 36.7/50 raw, 40.8/50 with
different-but-valid credit). Only patterns seen in two or more papers.
- New `references/intuition.md`: six intuition cards (the author's words
  are the plan; venue and means predict the shape; bet on the boring
  answer; feasibility is a claim when cost is the motive; the parent's
  design becomes Study 1; precision decides the negligible range).
- The author's words come first: map each noun in the author's
  description to a plan slot before proposing options.
- HARM by paper type (6 papers): how-to and instrument papers may claim a
  cost that stops the work; description and review papers a question
  readers cannot answer. Replaces the 5.1 "slowness only if wrong" rule,
  which made solvers invent harms.
- Kill leaf by paper shape (5 papers): the 5.1 comparison default is now
  one case among several.
- Paper shapes table in the field pack (5 papers): not every paper needs
  a simulation; proceedings take the leanest shape.
- Parent not at hand: ask the author to recall its design (2 papers).
- Baseline includes what users fall back to today (2 papers).
- Negligible range no narrower than the sample can reach (2 papers).
- Description sub-claims now include the conventional reliability and
  validity battery and invariance for group comparisons.

## 5.1.0 (2026-12-01)
From recovery-experiment pilot 1 (one paper, two runs; single-paper evidence
where noted in experiments/).
- The author brings intent, the mentor brings the plan: ask the author only
  what intent or experience can answer; propose the top, design, thresholds,
  sub-claims and kill leaf as two or three options. Replaces "ask one
  question at a time".
- HARM: effort counts when it yields wrong answers (a manual pipeline that
  fails silently or cannot be computed). "Slow" alone still does not.
- Kill leaf for a comparison: by default, every method in the hardest cell.
  A threshold must be able to fire in every cell it covers (new S22 clause).
- Comparison sub-claims: each method returns a usable result in every cell.
- A secondary qualifier may be covered by one robustness leaf.
- Parent not at hand: a draft tree is allowed, marked "draft: OLD
  unverified"; it cannot pass Gate 1.
- Proceedings venue: name venue type and paper shape instead of a template
  paper (F1).

## 5.0.0 (2026-12-01)
Simplified from mentor-verse 4.5 after a first-user trial and an expert review.
- Seven skills merged into one skill, `mentor`. Testing, status, draft and
  writing are modes of it. About 45 KB in total instead of about 330 KB.
- Station 1 order fixed: diff, read the parent, tree, ghost deck, the rule,
  fit. The tree is not built on an unverified OLD.
- Selling point, so-what, decision rule and citable rule merged into "the
  rule".
- Gate 1: fit (F1) moved here from Gate 5; reviewer objections (L3) run on
  the design before data; citer clustering, impact estimate and framework
  questions are optional.
- Kill leaf defined once: the cheapest test most likely to end the paper.
- Second diff form for a parent that recommends a rule.
- The design table and the replication of the parent are allowed objects.
- Removed: Quarto build checks (Q tests), Notion database sync, the
  educational psychology pack (untested), genres, most advisory tests.
- Portable: Agent Skills standard (Claude, Codex, Gemini CLI) and a
  single instructions file for ChatGPT GPTs, Gemini Gems and Claude Projects.
- Test IDs kept from 4.5 where a test survives, so old plan.md files still read.
