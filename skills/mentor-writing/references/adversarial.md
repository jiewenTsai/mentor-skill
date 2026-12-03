# Adversarial drafting

Used in mentor's phase 2 (form) twice: a **skeleton read** of the dots
before any paragraph is written, and an **adversarial pass** on the
written draft before the cold read. Writing.md says how to write a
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

Structure is checked early, on the dots, so that the late pass does not
have to catch everything. The writer changes the text, never the frozen
decisions. Rounds are capped, so the loop ends.

The readers attack the text, not the paper. The tree, the verdicts, the
report and the pyramid were frozen in phase 1. A finding that needs one of
them changed goes to the author, and a missing analysis is REOPEN.

## Roles

| Role | Sees | Never sees | Returns |
|------|------|------------|---------|
| Writer | the pyramid, dots, frozen report, terms table, voice profile, the findings | | changed text and a status per finding |
| Skeleton reader | the title, headings and dots in reading order | plan.md, log.md, the report, the paragraphs, the conversation | the paper's main answer in one sentence, each section's point in one sentence, LOST and JUMP marks between dots |
| Reader | the manuscript text in reading order (title, abstract, introduction ... discussion) | plan.md, log.md, the report, the conversation, earlier findings | per paragraph: its claim in one sentence, and LOST, JUMP, DOUBT marks |
| Auditor | one section, the frozen report, the .bib, the terms table, the claims table of plan.md (verified source rows), and the full text of the sources it cites | the rest of plan.md, log.md, the conversation | per sentence that holds a number, result or citation: a trace mark; per citation, a support mark |
| Opponent | the whole draft and the frozen report | log.md, the conversation, the findings of the other roles | per verdict: the strongest objection a reviewer in the field would raise |

## How each role is run

**A new context every run.** Each run of a role starts with only the
files in its "Sees" column and the role prompt below, word for word.
Readers get the text as a reader of the paper would see it: rendered, or
converted to plain text with figure and table numbers in place of
cross-reference keys (`@fig-…`, `@tbl-…`), citation keys as author and
year, and comments and planning notes removed. Raw source makes the
readers report the markup.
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
a MISMATCH, UNTRACED, PARTIAL or NOT FOUND, the Writer opens the source
and confirms it. A mark the source does not bear out is closed as
**kept**, with the file, field or page that shows it.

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
- **Section point:** each section's point in one sentence, compared with
  that heading's verdict in the pyramid.
- **LOST:** a term used in a dot before any earlier dot introduced it.
- **JUMP:** two consecutive dots with a step missing between them.

Reader, per paragraph:
- **Claim:** the paragraph's point in one sentence, in the Reader's words.
  It is compared with the paragraph's dot: **match** when a reader of the
  dot would accept the restatement as the same claim, scope and strength.
- **LOST:** a term, symbol, abbreviation or object used before the text
  introduced it. Name the word.
- **JUMP:** two sentences with a step missing between them. Name both.
- **DOUBT:** a claim stronger than the evidence shown on the page so far.
  Name the claim and what it lacks.

Auditor, trace mark per sentence:
- **TRACED:** the number, result or citation matches a file and field of
  the report, a verified row of the claims table, or a .bib entry. Name
  it.
- **MISMATCH:** it points to a source that says something else.
- **UNTRACED:** no source found.
- **INFERRED:** follows from sources but is stated in none (a comparison,
  a "therefore", a rounding). Name the sources it follows from.

Auditor, support mark per citation. Open the cited work's full text
(the author's reference library, or a PDF or text file in the project)
and find the passage the sentence relies on:
- **SUPPORTED:** the passage says what the sentence says. Name the page
  or section; do not copy the passage.
- **PARTIAL:** the passage says something narrower, weaker or
  conditional. Say what it does say.
- **NOT FOUND:** the work was opened and no passage says it.
- **NO ACCESS:** the full text could not be opened. Never guess from the
  title or the abstract.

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

**Skeleton read**, after the dots and before the paragraphs:
1. Three Skeleton reader runs on the title, headings and dots.
2. The Writer answers every kept finding by changing the dots: wording,
   order, a missing dot. A dot still needs a dash. A finding that needs
   the pyramid changed (a heading, a verdict, the top) goes to the
   author.
3. Round 2, three new runs on the changed skeleton. At most two rounds.

**Adversarial pass**, once the paragraphs are written:
1. **Auditor**, one section at a time, as each section is written.
2. **Reader**, three runs on the whole draft, in reading order.
3. **Opponent**, three runs on the whole draft.
4. The Writer answers every kept finding (below).
5. **Round 2:** three new Reader runs and a new Auditor on the changed
   paragraphs, with one paragraph before and after each. The Opponent
   does not run again.

At most two rounds in each. A kept finding still open after round 2 goes
to the author with its history. If round 2 keeps more findings in the
changed paragraphs than round 1 kept there, revert those changes and give
the paragraph to the author.

## The Writer's answers

Every kept finding ends with one status: **fixed** (name the new
sentence), **kept** (one-line reason), **author** (the author decides), or
**REOPEN** (logged, back to phase 1). Single findings get a status only
when the Writer acts on them.

- **Skeleton LOST or JUMP that a paragraph will close:** a dot carries
  one sentence, so details its paragraph gives (sample sizes, conditions,
  the outcome) can look missing. **kept** when the dash of the dot before
  the gap names where the paragraph gives it; the Reader then checks it
  in the written text. A missing claim or question is never closed this
  way.
- **Main answer or section point does not match:** change the dots until
  a reader takes the top and the verdicts from them. If the reader's
  version is truer to the evidence, the pyramid is wrong: **author**.
- **Claim does not match the dot:** rewrite the paragraph so a reader
  takes the dot's claim. Do not change the dot. If the Reader's claim is
  truer to the evidence than the dot, the pyramid is wrong: **author**.
- **LOST:** introduce the term at or before its first use.
- **JUMP:** add the missing step as one sentence (or one dot), or cut the
  step that needed it.
- **DOUBT:** move the evidence next to the claim, or bring the claim's
  words back to its verdict. Never add a hedge, a defence or a sentence
  that argues with an imagined critic.
- **MISMATCH:** change the text to match the source.
- **UNTRACED, INFERRED:** trace it, or cut it, or list it under
  「可能要改的地方」. An INFERRED step that a reader needs stays only if its
  sources are named in the same sentence or the next.
- **PARTIAL:** bring the sentence to what the passage says, or cite a
  source in the author's library that says the stronger thing. Never
  keep the stronger wording on a weaker source.
- **NOT FOUND:** **author**: the author confirms the passage or the
  citation goes.
- **NO ACCESS:** list it under 「可能要改的地方」 for the author to check;
  it stays open until the author has.
- **Objection:** never written into the text by the Writer. Sort it:
  answered by a leaf already in the paper (name the sentence; **kept**),
  a limitation already stated (**kept**), a stated limitation that is
  missing (**author**, with a one-sentence limitation to offer), or a new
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
| ID | Round | Where (heading or dot) | Mark | Runs | Finding | Status | Change |

## Adversarial pass
| ID | Round | Role | Where (section ¶n or sentence) | Mark | Runs | Finding | Status | Change |
```

`Runs` is how many of the runs made the finding (3/3, 2/3, 1/3 single).
IDs run K1, K2 ... for the Skeleton reader, R1 ... for the Reader, A1 ...
for the Auditor, O1 ... for the Opponent. End with counts per mark and
round, and the open findings. Log one TEST line per round in log.md.

Cost: with three runs, a round of the pass is about six reader runs plus
one Auditor per section. Say so to the author before the first round.

## Role prompts

**Skeleton reader.** "You are a researcher in this field. Below are the
title, the headings and the opening sentence of every paragraph of a
paper that is not yet written; there is no other document. Read them in
order. Write, in one sentence each: what the whole paper will claim, and
what each section will claim. Then list: LOST, any term used before an
earlier line introduced it; JUMP, any two consecutive lines with a step
missing between them. Quote the words you mean. Do not suggest rewrites."

**Reader.** "You are a researcher in this field reading this manuscript
for the first time. You have only the text below; there is no other
document. Read it in order. For each paragraph, write its claim in one
sentence in your own words. Then list: LOST, any term, symbol or
abbreviation used before the text introduced it; JUMP, any two sentences
with a step missing between them; DOUBT, any claim stronger than the
evidence shown so far. Quote the words you mean. Do not suggest
rewrites. Do not judge the style."

**Auditor.** "Check this section against its sources. For every sentence
that holds a number, a result or a citation, give one mark: TRACED with
the file and field, the claims-table row or the .bib key; MISMATCH with what the source says;
UNTRACED; or INFERRED with the sources it follows from. A number rounded
differently from its source is MISMATCH. Then, for every citation, open
the cited work's full text and find the passage the sentence relies on:
SUPPORTED with the page or section; PARTIAL with what the passage does
say; NOT FOUND; or NO ACCESS if you cannot open it. Do not judge from a
title or an abstract. Do not judge the writing."

**Opponent.** "You are a careful reviewer in this field who doubts this
paper. For each verdict (each Results heading, the main answer and each
purpose), give the strongest objection you would raise: one sentence, the
sentence of the manuscript it attacks, its kind (alternative, scope,
comparison, condition, meaning), and a strength from 1 to 3, where 3 is
one you would reject the paper on. Use only the manuscript and the
report. Objections to wording are not wanted."
