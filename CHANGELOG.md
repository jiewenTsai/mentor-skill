# Changelog

## 5.1.0 (2026-12-01)
From recovery-experiment pilot 1 (one paper, two runs; single-paper evidence
where noted in experiments/).
- The author brings intent, the mentor brings the plan: ask the author only
  what intent or experience can answer; propose the top, design, thresholds,
  sub-claims and kill leaf as two or three options. Replaces "ask one
  question at a time".
- HARM: effort counts when it yields wrong answers (a manual pipeline that
  fails silently or cannot be computed). "Slow" alone still does not.
- Kill leaf for a comparison: by default, every method in the hardest cell.
  A threshold must be able to fire in every cell it covers (new S22 clause).
- Comparison sub-claims: each method returns a usable result in every cell.
- A secondary qualifier may be covered by one robustness leaf.
- Parent not at hand: a draft tree is allowed, marked "draft: OLD
  unverified"; it cannot pass Gate 1.
- Proceedings venue: name venue type and paper shape instead of a template
  paper (F1).

## 5.0.0 (2026-12-01)
Simplified from mentor-verse 4.5 after a first-user trial and an expert review.
- Seven skills merged into one skill, `mentor`. Testing, status, draft and
  writing are modes of it. About 45 KB in total instead of about 330 KB.
- Station 1 order fixed: diff, read the parent, tree, ghost deck, the rule,
  fit. The tree is not built on an unverified OLD.
- Selling point, so-what, decision rule and citable rule merged into "the
  rule".
- Gate 1: fit (F1) moved here from Gate 5; reviewer objections (L3) run on
  the design before data; citer clustering, impact estimate and framework
  questions are optional.
- Kill leaf defined once: the cheapest test most likely to end the paper.
- Second diff form for a parent that recommends a rule.
- The design table and the replication of the parent are allowed objects.
- Removed: Quarto build checks (Q tests), Notion database sync, the
  educational psychology pack (untested), genres, most advisory tests.
- Portable: Agent Skills standard (Claude, Codex, Gemini CLI) and a
  single instructions file for ChatGPT GPTs, Gemini Gems and Claude Projects.
- Test IDs kept from 4.5 where a test survives, so old plan.md files still read.
