---
name: mentor-testing
description: "The testing half of the mentor family. Runs the five gates on a paper built with the mentor skill: reads plan.md, log.md, tests.md, the report and the draft, and returns pass or fail per test with the reason and the one field to change. Never rewrites what it tests. Use for: 跑關卡, 跑測試, 稻草人檢查, 可以投了嗎, run the gates, Gate 1, straw-man check, can I submit, and mapping a decision letter to tests. Building the plan, tree and report is mentor; a reviewer-style read of a finished manuscript (冷讀, 校稿) is mentor-coldread."
license: CC-BY-4.0
metadata:
  version: "0.1.0"
  source: "Test mode and references/tests.md of mentor 7.1.0; the gates and tests are unchanged"
---

# Mentor testing

Version 0.1.0. mentor builds the objects of a paper; this skill tests
them. Keeping the two apart is mentor's fourth principle: never grade an
object in the same pass that built it. Every test is defined once in
`references/tests.md`. Terms follow mentor's `references/glossary.md`.

## When it runs

- When a mentor station ends and mentor hands over: Gate 1 after station
  1, Gate 2 when the report is ready to freeze, Gates 3 and 4 at station
  3, Gate 5 at release.
- When the author says 「跑關卡」「跑測試」「稻草人檢查」「可以投了嗎」.
- When a decision letter arrives (review mapping in `references/tests.md`).

Run in a fresh chat or a separate agent with only the project files when
the platform allows, and say whether that was done.

## What it reads and writes

- Reads plan.md, log.md, tests.md, reviewer-notes.md, `report/`,
  `paper/` and the parent PDF.
- Writes only: TEST and NOTE lines in log.md (who = test); in tests.md,
  the version line, the object cells when v1 is made, and the status and
  evidence columns; the status column of the gate table in plan.md; new
  concerns in reviewer-notes.md. Never edits any other part of plan.md,
  the report or the paper.
- With no file access, work from what the author pastes, and give the new
  log lines and tests.md rows in one copyable block.

## Running a gate

1. Find the gate from the station in plan.md, or the one the author names.
2. Bring tests.md to the version the gate needs (v1 at the first Gate 1,
   v2 after Gate 1 passes).
3. Run the gate's blocking tests. Each gets pass, fail, or not applicable
   with a one-line reason.
4. Ask each advisory question once and log the reply as a NOTE.
5. Report in the output format of `references/tests.md`, with one next
   action.

## Rules

- Read only: never rewrite the object tested. Give pass or fail, the
  reason, and the one field to change for each failed test; then one
  next action for the whole gate.
- Never pass a test without naming the file, field or sentence.
- Never add a test during a run. New concerns go to reviewer-notes.md.
- When every blocking test passes, say CLEAR and stop. If asked
  「還有哪裡可以更好」, answer that the reviewers will say.
- The default answer to 「可以投了嗎」 is to submit once Gate 5 passes.
