# Where the rules came from

Version 0.1.0 is assembled from tested parts, but the skill as a whole has
been tried on one manuscript only. Treat it as a candidate.

## Sources

1. **Recovery experiments, batches 1–14 and the paired run** (mentor
   6.0.3 to 6.1.0-exp.4; repo mentor-skill-evals). A setter read a
   published paper and wrote its tree: claim, key qualifier, sub-claims,
   kill leaf. 116 papers have answer keys. Used here for pass 1 (rebuild
   the claim, find the deciding evidence) and `qualifiers.md`. These
   experiments tested planning, not proofreading: they show what a
   published paper's claim is built from, not how well a cold reader
   finds faults.
2. **mentor gate tests** (mentor 6.1.0 tests.md; D23 and JARS-Quant from
   the mentor-exp test bed), borrowed
   from Lakens, Registered Reports, ADEMP (Morris, White & Crowther),
   JARS-Quant, Gopen & Swan, Boutron & Ravaud and others; see
   CHANGELOG.md. Used for passes 2–5, 7 and 8.
3. **One unpublished manuscript** (a psychometric linking study, tested
   2026-12-02). Two gate
   reviews of the same manuscript (mentor 6.1.0 and mentor-exp), judged
   blind: 8 and 13 real problems. The ones that only mentor-exp caught
   map to verdict words, scope, cited-passage reading and JARS-Quant
   (passes 2, 7, 8). Five serious problems both missed (identification
   with one or two anchors, an SE that does not apply to the comparison,
   an assumption contradicting a claim, an ordering test with no
   baseline, two estimators compared) are the source of pass 6.
4. **D23 zero-based read** on the same manuscript: 60 items on the strict
   version, 41 after exempting APA symbols and next-sentence definitions.
   Used for pass 4.
5. **Writing principles** (淺語, 短鏈, 倒三角, ABT; mentor-exp
   writing.md). Used for passes 5 and 9 and rule 8.

6. **The author's own corrections** during that test (2026-12-02):
   polish must not raise the register, in Chinese or English; the
   author's words are never swapped (與/和, 作為/當作 both fine); 零基 as a
   rule and a test; APA symbols and next-sentence definitions exempt; no
   added 因此/然而 openers; deliver the revised manuscript, with what only the
   author knows left as it is and listed in the reply (blanks were tried
   and dropped as distracting); papers from Zotero only. These are the
   standing rules in SKILL.md.

## First blind run (0.1.0, 2026-12-02)

A fresh agent got only the skill and the manuscript text. The report
and its comparison are kept privately with the manuscript.
- 28 findings (2 阻擋, 16 重要, 10 小).
- Of 14 real problems from the earlier gate reviews: 10 found, 2 partly,
  2 missed (a data release with no reference entry; a problem stated only as a gap).
  Both misses now have a line in the checklist (pass 7, pass 1).
- Of the 5 serious problems both gate reviews missed: 3 found
  (identification, wrong SE, no baseline). Not independent: pass 6 was
  written from them. Still missed: DIF normalisation under separate
  calibration; WLE against a possibly EAP reference.
- About 11 new problems, among them three on method (#2 order claim wider
  than the 29 items compared, #6 "≤" intervals that pass by construction,
  #7 age-line count is item density). One finding was partly wrong (#12:
  the text bounds d ≤ .31 to 0–72 months). New findings not yet judged
  blind.

## Known limits

- Pass 6 was written from the misses on the same manuscript it was then
  tried on; finding them again there is not independent evidence.
- One manuscript, one run per version, reviewers from the same model
  family.
- Before calling it tested: run it on manuscripts with known reviewer
  reports (a decision letter the author already has), and score how many
  of the reviewers' points the cold read found first.
