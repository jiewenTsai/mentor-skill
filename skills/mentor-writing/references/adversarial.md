# Adversarial drafting

Used twice: a **skeleton read** of the pack before the author approves it
(the end of mentor's phase 1), and an **adversarial pass** on the written
draft before the cold read (phase 2). Writing.md says how to write a
paragraph; this file says how the text is tested by readers who did not
write it, and how the writer answers them.

## Why

A writer cannot read its own text as a stranger: it knows the plan, the
log and why each sentence is there, so it fills every gap without seeing
it. Models also tend to rate their own text too kindly, and a critic that
argues back and forth with the writer is not more reliable than repeated
independent reads. So the readers here are separate, they do not debate
the writer, each one runs more than once, and their findings are kept
only when they recur or can be checked against a source.

Structure is checked early, on the pack, so that the late pass does not
have to catch everything. The writer changes the text, never the frozen
decisions. Rounds are capped, so the loop ends.

The readers attack the text, not the paper. The tree, the verdicts, the
report and the pack were fixed in phase 1. A finding that needs one of
them changed goes to the author, and a missing analysis is REOPEN.

## Roles

| Role | Sees | Never sees | Returns |
|------|------|------------|---------|
| Writer | the pack, dots, frozen report, terms table, voice profile, the findings | | changed text and a status per finding |
| Skeleton reader | the skeleton file: title, headings, claims, the main claim's condition and so-whats, in order (`check_pack.py pack.md --skeleton notes/skeleton.md`) | the pack itself, plan.md, log.md, the report, the conversation | the paper's main answer in one sentence, the point of the setup, each study and the remark in one sentence, LOST, JUMP, CLASH and STUCK marks |
| Reader | the manuscript text in reading order (title, abstract, introduction ... discussion) | plan.md, log.md, the report, the conversation, earlier findings | per paragraph: its claim in one sentence, and LOST, JUMP, DOUBT marks |
| Auditor | one section, the whole draft, or the pack; every figure, table and appendix, the pack, the frozen report and its analysis code, the .bib, the terms table, the claims table of plan.md when it has one, and the full text of the sources it cites | the rest of plan.md, log.md, the conversation | per sentence that holds a number, result, advice or citation: a trace mark; per citation, a support mark |
| Opponent | the whole draft and the frozen report | log.md, the conversation, the findings of the other roles | per verdict: the strongest objection a reviewer in the field would raise |

## How each role is run

**A new context every run.** Each run of a role starts with only the
files in its "Sees" column and the role prompt below, word for word, with
[reader] filled from the pack's main-reader line: who they are and what
they already know. A word is LOST only when that reader would not know it.
Readers get the text as a reader of the paper would see it: rendered, or
converted to plain text (mentor-apaquarto's `build.py plain` writes
`notes/plain.md` from the Word file). Raw source makes the readers report
the markup.
- Claude Code: one subagent per run, given the file paths and the role
  prompt, nothing else.
- Chat apps: a new chat per run with only those files attached.
- If neither is possible, run the role in the same chat and write
  `same context` in the report header. A same-context Reader cannot pass
  D23 and a same-context Skeleton reader cannot pass D25; their findings
  still go through the same steps.

**Three runs of each judging role.** The Skeleton reader, the Reader and
the Opponent each run three times per round, independently, none seeing
another's output. A finding is **kept** when at least two of the three
runs make it at the same place (the same paragraph and the same word, or
the same pair of sentences). A restatement matches its dot when at least
two of the three match. A finding made by one run only is listed as
**single**: the Writer may fix it, but it does not block. One exception: an
Opponent objection of strength 3 is kept even from one run, because one
such objection is enough to reject a paper. When the budget allows only
one run, say `runs: 1` in the header; every finding of that run then
counts as kept.

The Auditor runs once. Its marks are checked, not voted: before acting on
a MISMATCH, OVERREACH, UNTRACED, PARTIAL or NOT FOUND, the Writer opens
the source and confirms it. A mark the source does not bear out is closed
as **no change**, with the file, field or page that shows it.

**A different model when possible.** Run the readers on a different model
from the writer when the tool allows it (in Claude Code, the subagent's
model setting; for example the writer on one model and the readers on
another). Write both in the report header. Same model is allowed and
noted; it does not block.

## Marks

Skeleton reader:
- **Main answer:** in one sentence, what the paper will claim. Compared
  with the top of the tree: **match** when a reader of the top would
  accept it as the same claim, scope and strength.
- **Section point:** each part's point in one sentence, compared with the
  claim of its study, or of the Yes and the conclusion.
- **LOST:** a term used in a claim before any earlier claim introduced it.
  In the opening claim, only when neither it nor the next two cells explain
  the word.
- **JUMP:** two consecutive sentences with a step missing between them, in
  one claim or across two.
- **CLASH:** two claims, anywhere, that cannot both hold, or a limit that
  takes back a claim. Quote both.
- **STUCK:** advice the reader could not act on, or two results that leave
  them with no decision. Say what is missing.

Reader, per paragraph:
- **Claim:** the paragraph's point in one sentence, in the Reader's words.
  It is compared with the paragraph's dot: **match** when a reader of the
  dot would accept the restatement as the same claim, scope and strength.
- **LOST:** a term, symbol, abbreviation or object used before the text
  introduced it, and not explained in the very next sentence. Name the word.
- **JUMP:** a step the reader had to supply: a reason, why a study or a
  design choice is needed, or the answer to an earlier finding that points
  the other way. Name the sentence and the step.
- **DOUBT:** a claim stronger than the evidence shown on the page so far.
  Name the claim and what it lacks.

Auditor, trace mark per sentence:
- **TRACED:** the number, result or citation matches a file and field of
  the report, a verified row of the claims table, or a .bib entry; or, for
  advice, a reason or a limit, a cell of the approved pack. Name it. A correct rounding or a true size word is traced; a wrong one is a
  MISMATCH.
- **MISMATCH:** it points to a source, a table or another sentence of the
  paper that says something else.
- **OVERREACH:** the number is right, but the sentence covers cases the
  source does not hold, or leaves out a condition it holds under. Name the
  cells behind the sentence. A condition stated at the head of the section
  counts as stated.
- **ADDED:** a claim, piece of advice, trend or example that is in neither
  the pack nor an object. A worked example with its inputs on the page is
  not one.
- **UNTRACED:** no source found.
- **HIDDEN:** a result that traces to the report, but that no figure or
  table of the paper shows (writing.md, Visible, with its exemptions).
- **INFERRED:** follows from sources but is stated in none (a comparison,
  a "therefore"). Name the sources it follows from.

On the whole draft, two more lists. **MISSING:** what a pack cell holds and
the text does not: a claim, its condition or strength, a reason for a
method choice, the link from one study to the next, a limit, a piece of
advice. And conditions and checks that were run and that the Method leaves
out, or that the text speaks of as not done.

Auditor, support mark per citation. Open the cited work's full text
(the author's reference library, or a PDF or text file in the project)
and find the passage the sentence relies on:
- **SUPPORTED:** the passage says what the sentence says. Name the page
  or section; do not copy the passage.
- **PARTIAL:** the passage says something narrower, weaker or
  conditional. Say what it does say.
- **NOT FOUND:** the work was opened and no passage says it.
- **NO ACCESS:** the full text could not be opened. Add what the published
  abstract does: agrees, differs (say how) or is silent. It stays open
  either way. An abstract that differs is reported as PARTIAL.

Opponent, per verdict (each Results heading, the top, each purpose):
- The objection in one sentence, the sentence of the draft it attacks,
  and its kind: **alternative** explanation, **scope** (the result is
  stretched past its cells), **comparison** (unfair setup, wrong
  baseline), **condition** (a case the design did not cover), or
  **meaning** (the number does not say what the text says it says).
- Strength 1 to 3: 3 is one a reviewer would reject on.

Readers are not asked which problem matters most; models are poor at
ranking that. The marks are mechanical, and the author reads the kept
findings and decides what weighs most.

## Order

**Skeleton read**, before the author approves the pack:
1. One Auditor on the pack against the report: every number, every
   "all" or "each", every limit, and the support mark of every work a claim
   rests on. An error here is copied into every later page.
2. Three Skeleton reader runs on the skeleton file.
3. The Writer answers every kept finding by changing the claims: wording,
   order, a missing step. A finding that needs a verdict or the top
   changed goes to the author.
4. Round 2, three new runs on the changed pack. At most two rounds.

**Adversarial pass**, once the paragraphs are written:
1. **Auditor**, one section at a time, as each section is written, then
   once on the whole draft for MISSING and what the Method leaves out.
2. **Reader**, three runs on the whole draft, in reading order.
3. **Opponent**, three runs on the whole draft.
4. The Writer answers every kept finding (below).
5. **Round 2:** three new Reader runs and a new Auditor on the changed
   paragraphs, with one paragraph before and after each; it also looks
   again at every open MISSING. The Opponent
   does not run again. When only one round of readers can be afforded, the
   Auditor still reads every sentence that was added or changed.

At most two rounds in each. A kept finding still open after round 2 goes
to the author with its history. If round 2 keeps more findings in the
changed paragraphs than round 1 kept there, revert those changes and give
the paragraph to the author.

## The Writer's answers

Every kept finding ends with one status: **fixed** (name the new
sentence), **part** (what is done, what is open and for whom; counts as
open), **no change** (one-line reason), **author** (nothing changed yet,
the author decides), or **REOPEN** (logged, back to phase 1). Single
findings get a status only when the Writer acts on them. Any other
reviewer's findings (a cold read, a colleague) are answered the same way:
merge those about the same place, then treat scope as OVERREACH, a missing
reason or missing advice as a change to the pack, repetition as a cut. In
the report they keep the reviewer's own number, the severity stands at the
start of Finding, Mark is the mark it was treated as, and Runs is「—」. Any
change that needs a new pack version is **part** until the author approves
that version; write `part (pack vN)`, so it is told from work left undone.

Work in this order, so that a round does not make the text longer and
heavier:
1. **Wording** findings: fix them in the text now.
2. **Pack** findings, those that change what a claim says, narrow it or
   add its condition: collect them in one list, old sentence beside new.
   They go into one new pack version and take one approval; the text
   follows after it.
3. **Cut before adding.** A text at its target length ends no longer than
   it was; one under it may grow, up to the target. Cut what repeats.
   Never cut a step a reader needs, or a sound sentence no finding
   touched, to make room. A condition that several findings ask for is
   stated once (writing.md, "A condition is told once"), not in every
   sentence.
4. **Reread.** Where the first sentence of a paragraph was cut or
   changed, check that its condition still stands there or in the paragraph
   before, then read that whole subsection once more. A sentence that was
   cut and carried a step (a count, a definition, a reason) goes back in.

- **Skeleton LOST or JUMP that a paragraph will close:** a claim is one
  sentence, so details its paragraph gives (sample sizes, conditions, the
  outcome) can look missing. **no change** when a support line of the pack
  gives it; the Reader then checks it in the written text. A missing claim or question is never closed this
  way.
- **Main answer or section point does not match:** change the claims until
  a reader takes the top and the verdicts from them. If the reader's
  version is truer to the evidence, the pack is wrong: **author**.
- **Claim does not match the dot:** rewrite the paragraph so a reader
  takes the dot's claim. Do not change the dot. If the Reader's claim is
  truer to the evidence than the dot, the pack is wrong: **author**.
- **LOST:** introduce the term at or before its first use.
- **JUMP:** add the missing step as one sentence (or one dot), or cut the
  step that needed it.
- **CLASH:** bring the claim down to what the other one leaves standing,
  in the main claim too. **STUCK:** finish the advice in the pack, or
  **author** when the choice is theirs.
- **DOUBT:** move the evidence next to the claim, or bring the claim's
  words back to its verdict. Never add a hedge, a defence or a sentence
  that argues with an imagined critic.
- **MISMATCH:** change the text to match the source.
- **UNTRACED, INFERRED:** trace it, or cut it, or list it under
  「可能要改的地方」. An INFERRED step that a reader needs stays only if its
  sources are named in the same sentence or the next.
- **HIDDEN:** cut it, or narrow it to what the page shows. When the claim
  needs it and the report holds it for every case, print it in an appendix
  table (a pack change and a minor report version). A check that
  decides the main claim goes to the author instead (writing.md, Visible).
- **OVERREACH:** narrow the sentence to its cells. When the pack says the
  same, it is a pack finding.
- **ADDED:** cut it, or put it on the pack list for the author.
- **MISSING:** write it in the paragraph of its cell, from the object. Left
  out on purpose, for length or because it repeats: **author**.
- **PARTIAL:** bring the sentence to what the passage says, or cite a
  source in the author's library that says the stronger thing. Never
  keep the stronger wording on a weaker source.
- **NOT FOUND:** **author**: the author confirms the passage or the
  citation goes.
- **NO ACCESS:** list it under 「可能要改的地方」 for the author to check;
  it stays open until the author has. Put works with no check at all
  first, and those whose abstract agrees together in one line.
- **Objection:** an outside critic's objection is never written into the
  text by the Writer. The cost of the paper's own advice, seen in its own
  results, is not an objection: it is the BUT of the discussion and has a
  cell in the pack. Sort the rest:
  answered by a leaf already in the paper (name the sentence; **no
  change**), a limitation already stated (**no change**), a limitation that
  is missing (**author**, with a one-sentence limitation to offer), or a new
  question (**author**). One that needs a new analysis is **REOPEN**, never
  prose. Strength-3 objections are listed first in the reply.

This keeps the writing stance of writing.md: the text changes to be
clearer and closer to its evidence, not to defend itself.

## Report

Save as `paper/adversarial-report.md`:

```
# Adversarial report
Date | rounds | isolation: separate contexts / same context
runs: 3 / 1 | models: writer [model], readers [model]

## Skeleton read
| ID | Round | Where (part and claim) | Mark | Runs | Finding | Status | Change |

## Adversarial pass
| ID | Round | Role | Where (section ¶n or sentence) | Mark | Runs | Finding | Status | Change |
```

`Runs` is how many of the runs made the finding (3/3, 2/3, 1/3 single).
IDs run K1, K2 ... for the Skeleton reader, R1 ... for the Reader, A1 ...
for the Auditor, O1 ... for the Opponent. End with counts per mark and
round, and the open findings. Log one TEST line per round in log.md.

Cost: with three runs, a round of the pass is about six reader runs plus
one Auditor per section. Say so to the author before the first round. The
light route, for a light or standard paper: one Auditor on the pack, then
one Auditor and one Reader on the whole draft, one round, `runs: 1`.

## Role prompts

**Skeleton reader.** "You are [reader]. Below are the
title, the headings, the claims, the condition of the main claim and the
so-whats, in order, of a paper that is not yet written; there is no other
document. A line marked 推論： or Inferred: is the writer's own inference;
judge it like the others. Read them in order. Write, in one sentence each: what the whole paper will claim, and
what each part will claim. Then list: LOST, any term used before an
earlier line introduced it; JUMP, any two consecutive sentences with a step
missing between them; CLASH, any two lines, anywhere, that cannot both
hold, or a limit that takes back a claim; STUCK, any advice you could not
act on or results that leave you without a decision. A term used
in the very first claim counts as LOST only when neither that part nor the
next two headed parts explain it. Claims are single sentences: a detail that a paragraph
would give (a sample size, a condition) is not a JUMP. Quote the words you
mean. Name what is missing; do not suggest rewrites."

**Reader.** "You are [reader], reading this manuscript
for the first time. You have only the text below; there is no other
document. Read it in order. For each paragraph, write its claim in one
sentence in your own words. Then list: LOST, any term, symbol or
abbreviation you do not know that is used before the text introduced it
(not when the very next sentence explains it); JUMP, any place where you
had to supply a step the page never gives: stop at each "so", "therefore",
"because" (因此、所以、因為), at each sentence that opens a question, a study
or a design choice, and at each earlier finding that points the other way,
and look back for the reason or the answer; DOUBT, any claim stronger than the
evidence shown so far. Quote the words you mean. Name what is missing; do
not suggest rewrites. Do not judge the style."

**Auditor.** "Check this section against its sources. For every sentence
that holds a number, a result, advice or a citation, give one mark: TRACED
with the file and field, the claims-table row or the .bib key, or, for
advice, a reason or a limit, the cell of the approved pack; MISMATCH
with what the source, or another place in the paper, says; OVERREACH when
the number is right but the sentence covers cells the source does not hold
or drops a condition, naming the cells behind it; ADDED when it is in
neither the pack nor a figure or table; UNTRACED; INFERRED with the sources
it follows from; or HIDDEN when it is in the report but in no figure or
table of the paper (fit indices, the reliability used, coverage, type I
error and facts of the design are not HIDDEN unless the main claim rests on
them). A correct rounding is TRACED; a condition stated at the head of the
section counts as stated; a worked example whose inputs are on the page is
not ADDED. On the whole draft, also list MISSING: every claim, condition or
strength, reason for a method choice, link from one study to the next,
limit and piece of advice that is in the pack and not in the text; and
every condition or check that was run and that the Method leaves out. Then,
for every citation,
open the cited work's full text and find the passage the sentence relies on:
SUPPORTED with the page or section; PARTIAL with what the passage does
say; NOT FOUND; or NO ACCESS if you cannot open it, with whether its
published abstract agrees or is silent (PARTIAL when it differs). Say also when the cited
work recommends something else than this paper does and the text does not
say so. Do not judge the writing."

**Opponent.** "You are a careful reviewer in this field who doubts this
paper. For each verdict (each Results heading, the main answer and each
purpose the manuscript states), give the strongest objection you would raise: one sentence, the
sentence of the manuscript it attacks, its kind (alternative, scope,
comparison, condition, meaning), and a strength from 1 to 3, where 3 is
one you would reject the paper on. Use only the manuscript and the
report. Objections to wording are not wanted."
