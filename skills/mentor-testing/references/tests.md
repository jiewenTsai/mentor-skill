# Tests

Every test is right or wrong from a file. Only blocking tests stop the
work. Advisory questions are asked once, the reply is logged as a NOTE, and
the author decides.

Status of a test: not run, pass, fail, or not applicable with a one-line
reason (for example M1 in a paper that compares existing estimators).
A gate the author skipped (optional at the paper's Rigor in plan.md, with
a SKIP line in log.md) is not run: mark it skipped in the gate table and
its tests not applicable, reason "skipped". A required gate is never
skipped; if a SKIP line names one, report it as fail.

A value marked [ASSUMED] is one the mentor chose because the author did
not answer. For the author's own decisions (the top, thresholds,
confidences, verdicts) it counts as not filled. Elsewhere it counts as
filled when it is marked and logged.

## Every gate: F0

- **F0 Files in place** (blocking, every gate, run first). The files the
  gate reads are where mentor's `references/files.md` puts them and in
  its form: plan.md's header fields and gate table, the tree heading, log
  lines, the current report at the top of `report/` with VERSION, object
  cards, the draft in `paper/`. A file kept elsewhere fails with where it
  should go; the gate's other tests still run on the file found.
- **N1 Author notes** (every gate). Every note in `author-notes.md` has a
  status other than open, and what the gate tests keeps every kept note.
  An open note is reported at Gates 1 to 3; at Gates 4 and 5 it blocks,
  and so does a kept note the draft breaks (quote the note and the line).

## Gate map

F0 and N1 run at every gate; the table lists the rest.

| Gate | When | Blocking | Advisory, asked once |
|------|------|----------|----------------------|
| 1 Framing | Phase 1 plan written, before the kill leaf runs | K1, S0, S1, S2, S5, S22, F1, T2 and T3 on the OLD row, T6 on the HARM row | L3 |
| 2 Report | Leaving phase 1: report ready to freeze | K2, K3, C1, C2, and M1–M3, M5–M7 (method property) or P2, P4 (description or effect) | Purpose interrogation |
| 3 Pyramid (the pack) | Leaving phase 1. Before the pack is drafted: S19. Before the author approves it: D20, D21, D25, D26 | S19, D20, D21, D25, D26 | When the skeleton read was skipped: one outsider reads the pack |
| 4 Draft | Phase 2: the whole draft, after the cold read; saved as paper/gates-report.md with the target tests | D1, D2, D3, D11, D14, D18, D21, D22, D23, D24, D26, C3, C5, T1–T6 on new text | D4, L1 |
| 5 Release | End of phase 3, 「可以投了嗎」 | The four submit items, every row of tests.md passing | — |

How-to (software or tutorial) paper: run only S0, S1, M2, D1–D3 and one
outside user run.

## tests.md

Copied from `templates/tests-template.md` as v0. Becomes v1 when Gate 1
first runs, with this paper's own objects filled in (which parent table,
which report files). Becomes v2 when the rows of Gates 2 to 5 are added
after Gate 1 passes. Otherwise a new version only when the diff or the
parent changes. Lists blocking tests only.

```
tests.md  v1  [date]  paper: [name]  parent: [Author, Year]
Gate | ID | Test | Object tested | Status | Evidence file
```

## Gate 1: framing

- **K1 Kill condition.** plan.md names the kill leaf (the cheapest test
  most likely to end the paper, run first) and what the paper becomes if
  it fails. Its `kill if:` is filled and logged.
- **S0 Day One Answer.** One sentence, written by the author, stating both
  the claim and the question it answers. A reader could say "I disagree".
- **S1 Parent.** Exactly one parent. Other core papers (five at most) each
  have a role: dependency, issue or template.
- **S2 Diff.** The diff sentence is in one of the two allowed forms, with
  every slot filled. HARM is of the kind its paper type asks for (mentor
  SKILL.md, step 1): a wrong decision or inference, or for a how-to or
  instrument a cost that stops the work, or for a description or review a
  question readers cannot answer now, with the decision it blocks. Never a gap or "not yet studied". If HARM is a difference between OLD and
  NEW, both target the same quantity.
- **S5 What the parent covers.** plan.md names the parent's design table
  and one result table, and lists what NEW adds. If the parent already
  covers it, fail: no diff.
- **S22 Hypothesis tree.** The top is the Day One Answer. Two to four
  sub-claims, each a statement with a confidence. Every qualifier (glossary) and
  comparison in the top is varied by a named leaf. Every leaf has a test,
  one object, a ghost row covering fail and inconclusive, and named
  checks. Every leaf's `kill if:` is a threshold, a direction or none
  (describe only); a threshold names the quantity, units, cases and its
  source. A sub-claim held up only by describe-only leaves fails. When the top claims absence or
  agreement, a negligible range is named. Every quantity a threshold uses
  is defined in the Quantities line of plan.md. The design
  block is filled. Fail on: a branch written as a question, an undefined
  quantity, a threshold whose outcome is set by the author's choice of a
  condition level, or a threshold that cannot fire in some cell it covers
  (for example, one defined only where OLD can be computed), or a
  planned sample or replication count whose interval is wider than the
  negligible range, when there is one, or a kill leaf with no condition in
  the design under which the recommended option would lose.
- **F1 Fit.** The target journal has published this paper type recently,
  and the template paper is named. For a proceedings venue, the venue type
  and paper shape are named instead. When the template cannot be checked
  in the phase 1 plan, F1 passes if it is marked unchecked and log.md
  says it will be checked before Gate 3 (S19 then needs it).
- **T2, T3** on the OLD row, and on the HARM row only when HARM cites a
  published instance. **T6** on the HARM row; at Gate 1 it passes when
  HARM is "shown by us" and names its leaf. See Target tests.

Advisory:
- **L3 Reviewer.** The three strongest objections a reviewer from the
  parent's community would raise against the tree and the design, before
  any data. The author decides which change the design. The rest go to
  reviewer-notes.md.

If OLD or HARM fails, say so first: the diff is rewritten before any other
test matters.

## Gate 2: report

- **K2 Kill leaf first.** The frozen report has the kill leaf's result
  beside its `kill if:`, and log.md shows it ran first. Each verdict
  line's who is not the pass that ran the leaf (the author,
  mentor-testing or a fresh reader). Every run in log.md appears in the report, and every REREAD is
  named there.
- **K3 Real data.** One real dataset run with OLD and NEW, showing which
  decision differs. Which one is right is shown where the truth is known
  (simulation). Advisory for a short note.
- **C1** Every claims-table row has a source and a status.
- **C2** Every verified claim has a check file that exists.

Method property paper:
- **M1 Identification.** Constraints stated, and a check: rank, profile
  likelihood, or recovery from two sets of starting values.
- **M2 Estimation.** Convergence criteria stated and met: gradient and
  positive definite Hessian, or R-hat and ESS for MCMC.
- **M3 Recovery.** Simulation with known truth; bias and RMSE per
  parameter, coverage when intervals are claimed, failed runs counted.
- **M5 Replication.** The first result table reproduces the parent within a
  stated tolerance.
- **M6 Side by side.** OLD and NEW on the same data or conditions, one
  table.
- **M7 Where NEW loses.** At least one condition where NEW is no better.

Description or effect paper:
- **P2 Measurement.** Reliability for every score; invariance where groups
  or waves are compared.
- **P4 Size.** Every main result has an effect size and an interval.

Advisory, **purpose interrogation**, once, before the discussion is
drafted. For each purpose: met, met under conditions, or not met (one word,
then one sentence)? Which file and field shows it? Is it what you expected
when the plan was written? Can the named reader act on it today? Accept no answer that
starts with details or caveats. Do not help reword a not-met purpose.

## Gate 3: the pack

- **S19 Template profile.** plan.md has the profile of a named same-type
  paper (or the logged fallback): section order, heading style, paragraphs
  and words per section (with the counting unit: words, or Chinese
  characters with or without punctuation), figure and table count,
  abstract form, reference count. No profile, no pack.
- **D20 Tree and objects.** Every leaf has a report file and one object.
  Every figure or table is a leaf's object, a use object of the rule, the
  design table, or the replication table. Anything else goes to the
  appendix. Every figure has an image in `figures/`; a data figure has
  its data file in `report/figdata/` and a script that redraws the image
  from it; a diagram has an editable source beside its image (.pptx,
  Mermaid or DiagrammeR). Every other object has its card in
  `report/objects/`: a table its CSV and the program that writes it; an
  equation its steps, what each symbol means (symbols) and a program that
  checks the result; an algorithm
  its steps and the program that runs it; a code listing a file and lines
  that exist. Every figure and table has a caption and a note, on its
  card or in the draft (apa-note).
- **D21 Claims follow the tree.** Each study of pack.md is one sub-claim
  (`{#claim-N}`), in tree order, and its claim is the verdict in the
  frozen report. A verdict that differs from its ghost row has a log
  entry. At Gate 4 the draft's headings follow the tree too
  (mentor-writing, writing.md, Headings follow the tree): each sub-claim
  has its `##` with `{#claim-N}`, each leaf its `###` with `{#leaf-Na}`
  when its sub-claim shows two or more, in tree order; no
  Results heading without an id; a label is a topic, not a verdict; at
  most one body figure or table per lowest heading. treehouse lists what
  does not match.
- **D25 Skeleton read.** In `paper/adversarial-report.md`, an Auditor
  checked the pack's numbers and limits against the report, the last
  skeleton round read the skeleton file in separate contexts, the main
  answer matches the top, each part's point matches its claim, and no
  kept LOST, JUMP, CLASH or STUCK is open. Not applicable, with the reason, when no
  separate context could be had, or when the step was skipped.
- **D26 Pack.** `check_pack.py` passes: two to four studies between setup
  and remark; never over 4,000 Chinese characters or 2,000 English words
  (a quarter of the target length is a guide, not a test); the object limit
  filled and kept; every object named in the text listed as a leaf. Read
  the But cell of the setup and the cost cell of the remark: each troubles
  the claim. The advice says what to conclude when results disagree. At
  Gate 4, run it with `--decode`: the first line holds the author's
  approval of the current version. A provisional line leaves D26 open.
  `notes/pack-check.md` names the paragraph that holds each pack cell, its
  condition included; without that file, or with a cell that has none and
  no reason, D26 fails.
  Where no script can run, check the same points by reading.

## Gate 4: draft

- **D1 Numbers.** Every number in the text matches a file and field of the
  frozen report, and a reader can see it, or read it off, in a figure or
  table of the paper or its appendix. Size words count (twice, most, close
  to). Exempt, unless the main claim rests on them: fit indices, the
  reliability used, coverage, type I error, facts of the design. Exempt
  too: a worked example whose inputs are on the page.
- **D2 Consistency.** A number matches across abstract, tables and text.
- **D3 One name per object**, matching the terms table.
- **D11 Length.** No section more than 20 percent over its budget (10
  percent when an existing text is rewritten); shorter passes. The whole
  within the word, page and
  object limits in the header of pack.md.
- **D14 Evidence distance.** Each core claim and its evidence sit in the
  same or the next paragraph. Core evidence only in an appendix fails;
  a robustness check passes when the body states its result and names the
  appendix table.
- **D18 No text-location references.** No 「如前所述」「上述」「第 X 節」,
  "as noted above", "see Section X". References to tables, figures,
  equations and appendix code pass. The roadmap paragraph is exempt.
- **D22 Zones.** Theory states no result. Results interpret no further
  than their verdicts. Discussion promises nothing beyond the purpose
  verdicts.
- **D23 Read cold.** In `paper/adversarial-report.md`, the last Reader
  round ran in separate contexts, its claim matches the dot for every
  paragraph (in at least two of three runs, or in the one run when
  `runs: 1`), and no kept LOST, JUMP or DOUBT is open (status author counts as
  closed only with the author's reply logged). Not applicable, with the
  reason, when no separate context could be had or log.md has a SKIP line
  for the pass (part `step.adversarial`).
- **D24 Traced.** In the same report, the last Auditor round has no
  MISMATCH, OVERREACH, ADDED, MISSING, UNTRACED, INFERRED, HIDDEN, PARTIAL or NOT FOUND open
  (`part` counts as open), it read every sentence changed since, every
  NO ACCESS citation is listed for the author and closed only with the author's reply
  logged; and every kept strength-3 objection has a status. Not
  applicable when the pass was skipped, as in D23; D1 still runs.
- **C3** No unverified claim in the manuscript.
- **C5** Every reference matches its Crossref record.

Advisory:
- **D4 Dots.** Each paragraph's first sentence says its dot's claim; read
  alone, those sentences tell their section.
- **L1 Outsider read.** A reader from outside the specialty reads the abstract
  and introduction and writes the questions the discussion should answer.
  If they differ from the purposes, name the sentence that set the wrong
  expectation.

## Target tests (稻草人檢查)

Is everything this paper argues against really in the literature? Rows are
in the targets table of plan.md.

- **T1 Every target has a row.** Cue words: assume, ignore, overlook, fail
  to, traditional, conventional, common practice, researchers often.
- **T2 Primary source, read at the passage.** Never pass from memory, an
  abstract or a snippet. A row that cannot be opened is unverified, and
  unverified fails.
- **T3 Faithful wording.** Ours matches theirs in scope, strength and
  conditions.
- **T4 Our labels declared.** A grouping we made has verified members and
  the text says the grouping is ours.
- **T5 Prevalence backed.** "Commonly", "most", "standard" need a bounded
  count, a software default or a guideline.
- **T6 HARM documented.** One published instance, or "shown by us" with a
  leaf that has passed by Gate 4.

## Gate 5: submit check

Default answer: **投** (submit). Answer each item yes or no. No quality
critique.
1. **Reproducible.** Every number comes from the frozen report; the
   reproduction package exists.
2. **Format.** Word count, keywords, references and anonymisation follow
   the journal.
3. **Cover letter.** Drafted; its first three sentences state the finding.
4. **Statements.** Conflict of interest, funding, data availability, AI-use
   disclosure.

```
Gate 5: SUBMIT / FIX THEN SUBMIT
tests.md: [all pass / failing IDs]
Failing items: [or none]
Journal ladder: [1st / 2nd / 3rd]
```

If asked 「還有哪裡可以更好」, answer that the reviewers will say.

## Running a gate again

After a failed gate and a fix, the gate runs again. Rerun:

- every row of the gate that is not pass;
- every pass row whose object changed since that row passed: a file
  named in the caller's list of changed files, or a later log.md line
  (CHANGE, REOPEN, REREAD, a new run) that names the object;
- every row, when tests.md has a new version, when the author asks, at
  Gate 5, or when there is no list of changed files and the log cannot
  tell what changed.

Keep the other rows as they are and list them under Carried. When unsure
whether an edit touches a row, rerun it.

## Output format of any gate

```
Gate [n]: CLEAR / NOT CLEAR          tests.md v[N]
Passed : [IDs]
Carried: [IDs kept from the last run, or none]
Failed : [ID] [reason]  -> change: [field], one question to answer
Advisory: [ID] [author's one-line reply]
Next   : [one action]
```

Log one TEST line per blocking result in log.md, with who = test.

## Review mapping

When a decision letter arrives, map each point to a test ID. Sort the
points: factual correction, framing clarification, new analysis,
disagreement to defend. A point that maps to nothing is answered in the
response letter and changes no text unless the editor asks. The full
map (node, kind, test, cost, the author's decision) is drawn by mentor's
Revision mode, `references/revision.md`.
