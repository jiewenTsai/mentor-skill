---
name: mentor-testing
description: "The testing half of the mentor family. Runs the five gates on a paper built with the mentor skill: reads plan.md, log.md, tests.md, the report and the draft, and returns pass or fail per test with the reason and the one field to change. Never rewrites what it tests. Use for: 跑關卡, 跑測試, 稻草人檢查, 可以投了嗎, run the gates, Gate 1, straw-man check, can I submit, and mapping a decision letter to tests. Building the plan, tree and report is mentor; a reviewer-style read of a finished manuscript (冷讀, 校稿) is mentor-coldread."
license: CC-BY-4.0
metadata:
  version: "0.8.2"
  source: "Test mode and references/tests.md of mentor 7.1.0; the gates and tests are unchanged"
---

# Mentor testing

Version 0.8.1. mentor builds the objects of a paper; this skill tests
them. Keeping the two apart is mentor's fourth principle: never grade an
object in the same pass that built it. Every test is defined once in
`references/tests.md`. Terms follow mentor's `references/glossary.md`.

## When it runs

- When mentor hands over, at fixed points of its three phases: Gate 1
  when the phase 1 plan is written, before the kill leaf runs; Gates 2
  and 3 to leave phase 1 (report ready to freeze, pyramid drafted); Gate
  4 in phase 2, saved as `paper/gates-report.md`; Gate 5 at the end of
  phase 3.
- When the author says 「跑關卡」「跑測試」「稻草人檢查」「可以投了嗎」.
- When a decision letter arrives (review mapping in `references/tests.md`).

Run in a fresh chat or a separate agent with only the project files when
the platform allows, and say whether that was done. In Claude Code, start
that agent on Sonnet (the Agent tool's model setting) unless the author
asks for another model: the tests check files against fixed rules, and a
smaller model does that well at a fraction of the cost.

## What it reads and writes

- Reads plan.md, log.md, tests.md, reviewer-notes.md, author-notes.md, `report/`,
  `paper/` and the parent PDF, at the places mentor's
  `references/files.md` gives; F0 checks that they are there.
- Writes only: TEST and NOTE lines in log.md (who = test); in tests.md,
  the version line, the object cells when v1 is made, and the status and
  evidence columns, changed in place (no run sections; a run's account
  goes in its TEST lines and in `paper/gates-report.md`, overwritten each
  run); the status column of the gate table in plan.md; new
  concerns in reviewer-notes.md; and, if the project has `status.yaml`,
  its gates, blocking-test counts and next action. Never edits any other
  part of plan.md, the report or the paper.
- With no file access, work from what the author pastes, and give the new
  log lines and tests.md rows in one copyable block.

## Running a gate

1. Find the gate from the phase and gate table in plan.md, or the one the author names.
2. Bring tests.md to the version the gate needs (v1 at the first Gate 1,
   v2 after Gate 1 passes).
3. Run the gate's blocking tests. Each gets pass, fail, or not applicable
   with a one-line reason. When the gate has run before on the same
   tests.md version, rerun only what the last run leaves open (see
   「Running a gate again」 in `references/tests.md`).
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
