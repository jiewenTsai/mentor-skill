# Protocol: parallel recovery test, pilot 1

Skill: mentor 5.0.0 (repo tag v5.0.0). Paper: Rifenbark & Jorgensen (2026),
"Corrections to Structural Goodness-of-Fit Test Statistics", IMPS 2025
proceedings. Level: L2. Runs of B: 1. Date: 2026-12-01.

Roles
- A (setter): reads the full paper. Before B starts, writes and seals
  A/answer-key.md, A/rubric.md, A/info-L2.md. Answers B's questions.
- B (solver): reads only skills/mentor/ and A/info-L2.md. No web, no other
  files in experiments/. Uses mentor to build station 1 of plan.md and a
  projected pyramid (h2/h3) with highlights.
- C (grader, fresh agent): reads A/answer-key.md, A/rubric.md and B's
  outputs only. Not the paper, not the A-B exchange.

Information levels
- L1: field + parent paper only.
- L2: L1 + diff (TASK, OLD, NEW, HARM) in the setter's words.
- L3: L2 + the top (core claim).

Questions
- B may ask at most 3 questions, in one batch, after reading info-L2.md
  and before building.
- A answers only what the author knew before running the study (data,
  design motives, readers, constraints). A does not reveal results, the
  top, sub-claims or the outline. One or two sentences per answer, honest,
  nothing volunteered. A refusal is "not answerable at day one".

Scoring (C): each item 0 / 1 / 2, plus a flag "different but valid" (DV)
for content that differs from the paper but would stand in review.

Measured: wall-clock time and subagent tokens per role (from the harness),
B's files read, B's questions and their category, C's scores.
- Leak note: info-L2 HARM names 'worst with low reliability and small samples', which partly reveals the design focus.
- Leak note: the experiment folder name reveals author and year to B. Use opaque IDs (e.g. p001) next time.
- Leak note: A's answer 3 disclosed design scope (Type I only, misspecified measurement model, reliability x N). Allowed as design motive, but it narrows B's search a lot.
