# Adversarial drafting

Used in mentor's phase 2 (form), after the paragraphs are written and
before the cold read. Writing.md says how to write a paragraph; this file
says how the draft is tested by readers who did not write it, and how the
writer answers them.

## Why

A writer cannot read its own text as a stranger: it knows the plan, the
log and why each sentence is there, so it fills every gap without seeing
it. Three readers who did not write the text attack it from three sides.
The writer changes the text, never the frozen decisions. Rounds are
capped, so the loop ends.

The readers attack the text, not the paper. The tree, the verdicts, the
report and the pyramid were frozen in phase 1. A finding that needs one of
them changed goes to the author, and a missing analysis is REOPEN.

## Roles

| Role | Sees | Never sees | Returns |
|------|------|------------|---------|
| Writer | the pyramid, dots, frozen report, terms table, voice profile, the findings | | changed text and a status per finding |
| Reader | the manuscript text in reading order (title, abstract, introduction ... discussion) | plan.md, log.md, the report, the conversation, earlier findings | per paragraph: its claim in one sentence, and LOST, JUMP, DOUBT marks |
| Auditor | one section, the frozen report, the .bib, the terms table | plan.md, log.md, the conversation | per sentence that holds a number, result or citation: TRACED, MISMATCH, UNTRACED or INFERRED |
| Opponent | the whole draft and the frozen report | log.md, the conversation, the findings of the other two | per verdict: the strongest objection a reviewer in the field would raise |

The separation is the method. Each role runs in a **new context every
round**, with only the files in its "Sees" column:
- Claude Code: one subagent per role, given the file paths and the role
  prompt below, nothing else.
- Chat apps: a new chat per role with only those files attached.
- If neither is possible, run the role in the same chat and write
  `same context` in the report header. A same-context Reader cannot pass
  D23; its findings still go through the same steps.

Run the role prompts below word for word, so two runs of the same text
look for the same things.

## Marks

Reader, per paragraph:
- **Claim:** the paragraph's point in one sentence, in the Reader's words.
  It is compared with the paragraph's dot: **match** when a reader of the
  dot would accept the restatement as the same claim, scope and strength.
- **LOST:** a term, symbol, abbreviation or object used before the text
  introduced it. Name the word.
- **JUMP:** two sentences with a step missing between them. Name both.
- **DOUBT:** a claim stronger than the evidence shown on the page so far.
  Name the claim and what it lacks.

Auditor, per sentence:
- **TRACED:** the number, result or citation matches a file and field of
  the report or a .bib entry. Name it.
- **MISMATCH:** it points to a source that says something else.
- **UNTRACED:** no source found.
- **INFERRED:** follows from sources but is stated in none (a comparison,
  a "therefore", a rounding). Name the sources it follows from.

Opponent, per verdict (each Results heading, the top, each purpose):
- The objection in one sentence, the sentence of the draft it attacks,
  and its kind: **alternative** explanation, **scope** (the result is
  stretched past its cells), **comparison** (unfair setup, wrong
  baseline), **condition** (a case the design did not cover), or
  **meaning** (the number does not say what the text says it says).
- Strength 1 to 3: 3 is one a reviewer would reject on.

## Order

1. **Auditor**, one section at a time, as each section is written.
2. **Reader** on the whole draft, once every section exists, in reading
   order.
3. **Opponent** on the whole draft, once.
4. The Writer answers every finding (below).
5. **Round 2:** a new Reader and a new Auditor on the changed paragraphs,
   with one paragraph before and after each. The Opponent does not run
   again.

At most two rounds. A finding still open after round 2 goes to the author
with its history. If round 2 finds more problems in the changed paragraphs
than round 1 found there, revert those changes and give the paragraph to
the author.

## The Writer's answers

Every finding ends with one status: **fixed** (name the new sentence),
**kept** (one-line reason), **author** (the author decides), or
**REOPEN** (logged, back to phase 1).

- **Claim does not match the dot:** rewrite the paragraph so a reader
  takes the dot's claim. Do not change the dot. If the Reader's claim is
  truer to the evidence than the dot, the pyramid is wrong: **author**.
- **LOST:** introduce the term at or before its first use.
- **JUMP:** add the missing step as one sentence, or cut the step that
  needed it.
- **DOUBT:** move the evidence next to the claim, or bring the claim's
  words back to its verdict. Never add a hedge, a defence or a sentence
  that argues with an imagined critic.
- **MISMATCH:** change the text to match the source.
- **UNTRACED, INFERRED:** trace it, or cut it, or list it under
  「可能要改的地方」. An INFERRED step that a reader needs stays only if its
  sources are named in the same sentence or the next.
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

| ID | Round | Role | Where (section ¶n or sentence) | Mark | Finding | Status | Change |
```

IDs run R1, R2 ... for the Reader, A1 ... for the Auditor, O1 ... for the
Opponent. End with counts per mark and round, and the open findings. Log
one TEST line per round in log.md.

## Role prompts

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
the file and field or .bib key; MISMATCH with what the source says;
UNTRACED; or INFERRED with the sources it follows from. A number rounded
differently from its source is MISMATCH. Do not judge the writing."

**Opponent.** "You are a careful reviewer in this field who doubts this
paper. For each verdict (each Results heading, the main answer and each
purpose), give the strongest objection you would raise: one sentence, the
sentence of the manuscript it attacks, its kind (alternative, scope,
comparison, condition, meaning), and a strength from 1 to 3, where 3 is
one you would reject the paper on. Use only the manuscript and the
report. Objections to wording are not wanted."
