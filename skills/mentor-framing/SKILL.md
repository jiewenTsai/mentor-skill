---
name: mentor-framing
description: "The framing part of the mentor family. Turns a research idea into a framing: what readers believe now and what they will believe after the paper. Uses ten framings after Zuckerman, adapted to quantitative methods and psychometrics, and first checks the idea against three pseudo-framings (literature has overlooked, open the black box, literature-based puzzle). Each candidate comes with a draft takeaway (the top of the hypothesis tree), a draft diff and a draft rule. Also names the framing of an existing paper. Use for: framing, 我有一個想法, 這算一篇論文嗎, 這個想法值得寫嗎, 貢獻是什麼, 怎麼定調, 讀者會帶走什麼, takeaway, is this a paper, what is the contribution, what is the framing of this paper. Building the plan from the chosen framing is mentor (phase 1)."
license: CC-BY-4.0
metadata:
  version: "0.2.1"
  source: "station 1, step 0 of mentor 7.1.0; framings after Zuckerman, On genre (2015, revised 2017)"
---

# Mentor framing

Version 0.2.1. A framing says what the reader believes now and what they
will believe after reading. It decides whether a paper is worth reading.
The ten framings, the three pseudo-framings and their methods versions
are in `references/framings.md`.

This skill runs before mentor's phase 1 plan, when the author has an idea
but no top yet, usually with no parent either. It needs no project files.

## Modes

- **Frame an idea.** The author brings an idea, notes, evidence, an
  article or an opinion, unsorted. If the author already names a parent,
  read it first and name its framing (the second mode), then frame the
  idea against it.
  1. Map the author's words: what bothers them, who would use the result,
     which decision or reading it would change. Ask only what the words
     do not say, at most three questions.
  2. Check the three pseudo-framings. If the idea is one, say so plainly
     and show how it could become a real framing. If no rescue fits, say
     the contribution is unclear; do not force a framing.
  3. Go through all ten framings, one line each: a draft topic (what
     the paper would say, in one sentence) or "does not fit" with the
     reason. Then propose the two or three that fit best and say which
     you would pick and why.
     For each give: what the reader believes now and after (the takeaway),
     a draft diff sentence, two or three draft tops and a draft rule, in
     the author's language. Say how OLD produces the HARM; if the
     mechanism is unclear, say what the data must show.
  4. Offer the candidates as choices to pick from. With file access,
     write the ten lines and the candidates to `framings.md` in the
     project folder. The author picks one, merges two (one leads, one
     mixes in), or rejects them all; log the pick as a DECISION with part
     `plan.framing`. If all are rejected, ask once which decision the
     result would change and try again; if none fits after that, hand over
     to mentor's phase 1 without a framing.
- **Name a paper's framing.** For a parent, a template paper or the
  author's draft: which framing leads, which ones mix in, and the takeaway
  the introduction promises. Useful when reading the parent (mentor,
  phase 1, step 2) and before writing an introduction (mentor-writing).

## Hand-off to mentor

End with one block that mentor's phase 1 can use:

```
Framing: [lead number and name; any mixed in]
Reader now → after: [...]
Draft diff: [Author, or "parent to find"] did TASK with OLD. We do TASK with NEW, because OLD causes HARM.
Draft top (options): [two or three]
Draft rule: [...]
```

mentor logs the choice as a DECISION line. The framing label is not a
plan.md field: the drafts are options for the diff, the top and the
rule, and the author confirms each in phase 1. The paper type still
sets the gates. If the parent found in phase 1 points to another
framing, the parent wins: say that the framing changed.

## Rules

- Write project files only where mentor's `references/files.md` puts
  them, in its form; a tool that shows the project reads nothing else.
- Read `author-notes.md` first. Kept notes are the author's standing
  rules for this work; answer an open note about the text as files.md
  says.
- The author writes the top. Offer options; never write it as final.
- Every framing needs a HARM: a decision or reading that the reader's
  current belief gets wrong. "Not studied yet" is never one.
- A framing may change after the results (a horse race with no winner
  becomes a false debate). mentor logs it as REREAD.
- A tool or tutorial still needs a framing, usually 1 or 6. Without one,
  say it is a tutorial and aim at venues that publish tutorials.
- Public files carry no example papers and no quotations from the source.
