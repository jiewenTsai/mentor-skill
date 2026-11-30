# Pilot 1 summary: Rifenbark & Jorgensen (2026), mentor 5.0.0, L2

## Scores (rubric max 62; DV = different but valid)
| Run | A's role | Raw | DV-adjusted | Bonus |
|-----|----------|-----|-------------|-------|
| L2-1 | oracle (answered from the full paper) | 52 | 53 | 2/2 |
| L2-2 | persona (fuzzy day-one author) | 53 | 59 | 2/2 |

Both runs recovered parent, TASK, OLD, NEW and the rule. Both missed the
paper's headline: V2/V5 often cannot be computed at low reliability and
small N, while SAM always can. Both measured failure rate but never made
it a claim.

## Questions
- Oracle run: B asked the author for the parent's design table and the
  conditions, i.e. handed the planning back (C: Q3 partly invalid).
- Persona run: two of three messages were option menus (which bet, which
  decision). All three answerable at day one. The bet menu worked best.

## Cost (Claude Code subagents, Opus)
| Step | Tokens | Seconds |
|------|--------|---------|
| A setup (answer key, rubric, info pack) | 88k | 173 |
| A persona card | 95k | 18 |
| B questions | 61-63k | 49-50 |
| A answers | 93-98k | 20-36 |
| B build | 80-82k | 160-242 |
| C grade | 78-80k | 85-109 |
Total for this pilot (two conditions): about 0.82M tokens, 13-15 min wall clock.
One paper, persona condition only: about 0.5M tokens, about 10 min.
Every agent call costs 60-100k because the full context (system prompt,
skill or paper) is reloaded on each resume; the work itself is small.

## Skill revision candidates (single-paper evidence; change only if a second paper repeats them)
1. "Slow is not a HARM" dropped the clue (manual V2/V5 is error-prone) that pointed to the headline. Both runs.
2. Method comparisons need a standing sub-claim: can each method be computed in every cell.
3. Kill leaf: run every method in the hardest cell of the design. Both runs.
4. No fallback path when the parent cannot be read. Both runs.
5. Template-paper rule assumes a journal; proceedings venue not handled.
6. "Ask for an empty field one question at a time" pushes planning onto the author; prefer option menus (from the persona run).

## Protocol fixes for the next runs
- A plays the fuzzy day-one author (persona card) by default. Oracle condition dropped.
- Opaque folder names (p001...). Info pack checked for result hints.
- A's answers given by a cheap agent that holds only persona.md, not the paper.
