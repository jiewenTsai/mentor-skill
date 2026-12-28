---
name: mentor
description: "Takes a quantitative, psychometric or educational research paper from an idea to a short pack (濃縮包) the author approves. Use for: 我有一個想法, 這算一篇論文嗎, framing, 母論文, 假設樹, 研究設計, 大綱, plan, 分析跑完了, 寫濃縮包, 改濃縮包, 進度, 現在做到哪, 這篇稿子幫我跑一次, 把這篇稿子濃縮, or a technical question on IRT, SEM, Bayesian or simulation design. Not for full text (泡開, 潤稿, 翻譯, 回覆審稿意見: mentor-writing) or checks of it (冷讀, 校稿: mentor-coldread)."
license: CC-BY-4.0
metadata:
  version: "26.0.1"
---

# Mentor

A paper exists to change a decision. At each step ask, as a journal reader outside the specialty: who decides what differently? That reader may dismiss a point, not add technical demands.

The author's approval of the pack is the only fixed stop. Start anywhere:

| The author brings | Do |
|---|---|
| an idea, a parent paper; a claim | step 1; 2 |
| results | 3 and 4; without plan.md, first fill its difference sentence and claim table from what was run, thresholds marked 「事後訂」 |
| a manuscript to plan or rebuild | end of step 4 |
| a technical question | read "Designing it" in `references/first-test.md`, answer |
| 「進度」 | read pack.md too; report, one next action, change nothing |
| text to write; to check | mentor-writing; mentor-coldread; without them, use the pack and report/ |

In a project first read plan.md, the end of log.md and author-notes.md (the author's notes to you, if any). A `kept` note (「以後都……」) binds plan and pack too; mentor-writing says how to answer.

Parent: the published paper this one departs from. OLD: its method or rule; NEW: ours; C: the condition; HARM: the wrong decision OLD leads to. Deciding test: the cheapest test most likely to end the paper.

## Talking with the author

- Answer in the author's language, options and difference sentence included, like a senior editor: substance first, no praise or restating. Ask for one sentence, again if details come back; keep their words.
- Ask only what they know: what bothers them, who would use the result, what should change, what they have read. Offer the rest (claims, design, thresholds) as two or three options with your pick and why; at most three questions a turn.
- They write the main claim. Of outcomes named together ask only which leads. Offer your own outcome or HARM as a qualifier, never in place of theirs.
- Before the first question read `references/first-test.md` and guess two or three plans (claims, deciding test) with probabilities; keep them in plan.md and ask what best separates them.

## 1. Think: one parent, one difference

1. Map their words to the plan and show it: the decision is the HARM, the outcome named the primary outcome, a fallback that estimates the same quantity a comparator (another model or cruder check is only context), a list of tasks, fields or models the demos.
2. Answer 「這算一篇論文嗎」 first, in one sentence: yes, if the sentence in 3 has a HARM and a test could prove it wrong; not yet, and what is missing; if no framing fits, that the contribution is unclear (force none). Idea still open: `references/framings.md`. If a parent is named, read it, name its framing first.
3. Write: "[Author] did TASK with OLD. We do TASK with NEW, because OLD causes HARM." If the parent recommends a rule: "[Author] recommend OLD-RULE for TASK. Under C it leads to HARM. NEW-RULE avoids it." A procedure they name is NEW; if only an idea, fix the representation, not the procedure. If they cannot write it, ask what decision would change. No parent: offer two or three and wait.
4. HARM is in the units of the decision; in a how-to, a cost that stops the work; in a description, a question readers cannot answer and the decision it blocks. Never "not yet studied", nor "the numbers differ" unless they estimate one quantity and one is wrong.
5. Read the parent before building and fill in its rows of plan.md. If it covers NEW, redo 3. No PDF: ask once, and what they recall of the design; mark it 「未查證」.
6. Name a recent paper of the same type in the target journal as template; if none, suggest another journal; if you cannot check, or for proceedings, venue type and shape, 「未查證」. Read it and up to four like it for claims and design, never to move the deciding test or add a study. If one seems to have done NEW, check before changing topic.

## 2. Plan the claims and tests

Fill `templates/plan.md`, using `first-test.md`.

- A reader could dispute the main claim. Two to four supporting claims; drop one whose failure changes nothing, unless it carries the author's HARM. A test varies each qualifier ("under C"); a scope no test can vary goes under 「不主張」.
- The deciding test runs first, then the least certain. Name a condition in the design where NEW would lose; if none, add one, or call the result a derivation and let the next riskiest decide.
- Before a test runs, fix what fails it: a threshold (measure, cases, source; best the smallest change a reader would act on), a direction, or "describe only", which supports no claim. Never invent a number.
- To claim no difference, first set the negligible range (no reader would act on it); the whole interval must lie inside; non-significant is not enough.
- Fix the checks too: parent reproduced, runs converged, truth recovered in an easy cell. One failed voids the run: fix, rerun, log.
- An interval across the threshold is undecided, not a pass.
- Test a derivation where it could break; check it numerically.
- Mark values you filled in 「推論」; ask the author to replace theirs (main claim, thresholds).

## 3. Run and read

- One program rebuilds every number in report/, failed runs included. Without public preregistration write 「比較後發現」, never 「假設獲得支持」; say when a claim was narrowed.
- When one number decides the main claim, have it computed again from the raw data in a separate session that has not seen the first script. Agreement with the report does not show that the analysis code is right.
- A criterion chosen after the results stands beside the parent's and the usual ones (AIC and BIC).
- Someone who did not run it (the author, or a subagent given only the failure rule, checks and numbers) gives the verdict; till then, provisional.

## 4. Encode the pack

The pack is the paper in short, in the order of the paper, as points: each point one whole claim in one or two sentences, its reasons, conditions and contrary cells as sub-points one level down. Only the draft abstract is a paragraph. The author rewrites the main claim after reading every result; log it. Freeze report/ and write along `templates/pack.md`, asking only what plan.md lacks.

1. Three parts: setup, studies, remark. Under them the headings of this paper, not of a form. What a reader must understand before the results (how the method works, why it can go wrong) gets its own section before them. The method is told once. Two tables before them fix the frame of the full text. The first: the research questions (or, in a paper without any, the claims), each with its answer and the section that answers it. The second: every H2 and H3 in order, in the words the text will use, with what the section says, the question it answers and its leaves (formulas, figures, tables, code), each leaf by label, with what it shows, in one section only. One question per decision the reader has to make, usually two to four; where a difference comes from, or whether it survives another analysis, belongs to its question. One section per question; minor checks go to the appendix, but one that decides the claim comes right after the main result.
2. After each finding, read its whole table or figure. A cell that says the opposite is told in the same section with its numbers; for whom it holds, in the finding's own sentence.
3. Check what drops out easily: the claim's condition and strength, why this method, why one section leads to the next, what each citation found, what must not be claimed.
4. A fresh reader reads it once from front to back and retells the argument; another compares it with report/. Rework where the first one stumbles.
5. The prose, abstract to remark, is a quarter of the full text's length, never more (at most 4,000 characters or 2,000 words); the two tables are not counted and hold one sentence a cell. Measure it: mentor-writing's `python scripts/check_text.py pack.md`. Too long: cut until it passes.
6. Hand it over with the two tables first and your questions for the author, and stop.
7. Their approval is the first line: `核准：YYYY-MM-DD，v1，[作者的原話]`, without brackets. Any later change: new version, new approval. Without it, no full text. If told to run ahead: `代理暫定：[日期]，v1，[代理決定了什麼]`, draft.docx only.

From a manuscript: fill plan.md; the author chooses the parent. Put its figures and tables in report/ (rerun any code; else as printed, marked 「未重跑」) and hang each on a claim. Fill the pack from what the text says, one claim a point; argue anew only if asked. List what you left out and which claims lack evidence. Then 2 to 7. While under review change nothing, only keep notes.

## Files

Only these names, no dated copies: plan.md (only what is true now), log.md, pack.md, refs.bib (in paper/ once that exists), author-notes.md, placement.yaml (the author's; never write it), data/, code/, report/ (tables/<label>.csv; figures/<label>.png, .pdf; inline.csv, columns `key,value`: each number in the prose, as printed; VERSION, first line e.g. v1.0, new when the analysis changes), paper/, notes/, archive/ (replaced text, releases).

Log each choice or change unasked: `YYYY-MM-DD | what | why`; correct a line with a new one. Without file access, end with the lines to copy.
