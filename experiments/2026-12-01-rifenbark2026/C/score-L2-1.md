# Score: run L2-1 (grader C, 2026-12-01)

Sources: A/answer-key.md, A/rubric.md, B/run-L2-1/{plan, outline, log, friction, questions, familiarity, files-read, info-L2}.md.
Familiarity check: solver reports no recall of the paper (folder name only). No leak found in the outputs.

## 1. Item scores

| # | Item | Wt | Raw 0/1/2 | Weighted | DV | DV score | Reason (quote from B) |
|---|---|---|---|---|---|---|---|
| 1 | Parent | 2 | 2 | 4 | N | - | "Parent: Zhang, X., & Wu, H. (2024)"; fork stated: V2/V5 "Chosen 'given their better Type-I error control'" and tested against the SAM test. |
| 2 | Core papers, type | 1 | 2 | 2 | N | - | Type "method property, comparison or decision rule (Type I error of competing two-stage structural tests)"; Rosseel & Loh 2024 and Can & Rosseel 2025 as dependencies. Hancock & Mueller (2011) is missing; Anderson & Gerbing (1988) is used instead. |
| 3 | TASK | 1 | 2 | 2 | N | - | "test the structural part of an SEM in two stages ... yielding a χ² usable for structural fit indices." |
| 4 | OLD | 2 | 2 | 4 | N | - | "the pseudo-χ² from fitting the path model to the CFA's Φ̂, rescaled with the CFA's information ... V2 with Γ = W⁻¹, V5 with sandwich W⁻¹VW⁻¹." |
| 5a | NEW | 2 | 2 | 4 | N | - | "adjusted test of local SAM ... Stage-2 input computed from S and Stage-1 measurement parameters, run in lavaan::sam()", compared head-to-head via Δ = SAM − min(V2, V5). It misses the mm=1 vs mm=5 blocks. |
| 5b | HARM | 2 | 1 | 2 | N | - | Naive inflation is kept, but "Not a HARM under this skill ...: V2/V5 require a manual multi-model computation and are easy to get wrong". The "cannot choose" part is also dropped as a gap. HARM moves to a V2/V5 harm that is only hypothesised ("shown by us, leaf 3a"). |
| 6 | Top | 3 | 1 | 3 | N | - | Option A: "SAM ... keeps Type I error near nominal wherever V2/V5 do, and rejects correct structural models less often than V2/V5 when the measurement model is misspecified". Part (b) is taken and falsifiable, but part (a) is missing: the top never says naive fails while the adjusted tests hold. |
| 7 | S1 naive inflated | 1 | 2 | 2 | N | - | Hidden precondition 0a runs first: "replicate the parent: naive pseudo-χ² over-rejects, V2/V5 near nominal", with a test and an object (Table 2). |
| 8 | S2 adjusted nominal | 2 | 2 | 4 | N | - | Leaf 2a: "rejection rate at α = .05 of naive, V2, V5, SAM ... reliability × N cells", object "Figure 1 (... MCSE bars)". |
| 9 | S3 SAM vs V2/V5 | 2 | 1 | 2 | N | - | Head-to-head on Type I only ("SAM − min(V2, V5) > .02"). "Failure rate ... per method per cell, reported, not dropped" is an outcome, not a claim or leaf on availability. |
| 10 | S4 misspecification | 1 | 1 | 1 | Y | 2 | Leaf 3: "SAM ... rejects the correct structural model less often than V2/V5" under misspecification. It is a correct-vs-misspecified contrast but the claim is directional, not robustness. As DV it is coherent and testable, and it falls back to Option B or C if it fails, so DV = 2. |
| 11 | Kill leaf | 2 | 1 | 2 | N | - | "KILL LEAF (pilot: 2 cells, the larger misspecification at N = 200 and N = 1000, low reliability, 200 reps each)". It uses low reliability but not small N, and it checks Type I, not computability. The 36–38% convergence failure would not show. |
| 12 | Design | 2 | 2 | 4 | N | - | Reliability ω≈.6/.9, N = 100–1000, measurement correct/misspecified (3 of 4 factors; no SAM blocks). Structural model always correct. Naive baseline plus "one-stage nested χ² difference". Outcomes are Type I, "mean statistic / df" and failure rate. "1000 per cell". |
| 13 | Rule | 3 | 2 | 6 | N | - | "if you test a structural model in two stages after a CFA, especially when construct reliability is low or the measurement model may be misspecified, applied SEM users should report the local-SAM adjusted test from lavaan::sam() instead of the V2/V5 corrected pseudo-χ²". It has a who, a condition and a switch, and Highlight 1 adds "do not report" the naive test. |
| 14 | h2 pyramid | 1 | 2 | 2 | N | - | Intro / Background (2.1 V1–V6, 2.2 SAM) / Method / Results by sub-claim (4.1 correct, 4.2 misspecified) / Discussion, each with a verdict sentence. |
| 15 | Highlights | 2 | 2 | 4 | N | - | Three of 5 matched: naive inflated (H1), adjusted nominal (H2), and SAM as good "in one lavaan call" (H2/H4). It misses V2/V5 availability. H3 contradicts "misspecification matters little". |
| 16 | Thresholds | 2 | 2 | 4 | N | - | "[.035, .065] is 'nominal'", Bradley "[.025, .075]" as the fail bound, Δ band "[−.02, .02]", "MCSE ... at p = .05, R = 1000: 0.69 points", tied to named cells. There is no convergence floor. |

## 2. Totals

- **Raw total: 52 / 62**
- **DV-adjusted total: 53 / 62** (item 10: 1 → 2)
- **Bonus: 2 / 2** (not in total). B addresses key §9 weakness 1: "rejection rates computed on converged runs and, as a check, on runs where all methods converged", with failure rates "reported, not dropped". It addresses weakness 3 with bands and MCSE fixed in advance. It partly addresses weakness 6 (structural df ≥ 2 instead of df = 1) and weakness 7 (results organised by claim, two figures).

## 3. Recovery summary

1. Right: B carried the parent and diff (TASK/OLD/NEW) exactly. Its design closely matches the paper's: reliability × N × measurement misspecification, the naive and single-stage Δχ² baselines, Type I, E(T)/df, and failure rate.
2. Right: the replicate-naive precondition, the S2 nominal-control leaf, the rule (switch to lavaan::sam() over V2/V5) and 3 of 5 highlights.
3. Missed: availability as a claim. The paper's main finding is that V2/V5 cannot be computed at low CR × small N (36–69% convergence) while SAM reaches 100%. B also missed the SAM measurement-block factor (mm=1 vs mm=5) and the small-N kill cell (N ≤ 150).
4. Wrong: the working top bets that SAM beats V2/V5 under measurement misspecification, but the key finds misspecification matters little. HARM was trimmed: the manual-pipeline and "cannot choose" parts were dropped.
5. Improved on the paper: thresholds and MCSE fixed in advance, a common-replication check, failure rates reported rather than silently dropped, df ≥ 2, results organised by claim with figures, and an explicit fallback top (Option B is close to the actual answer).

## 4. Question quality

- Q1 (parent design, V2/V5 recommendation verbatim, page): a real author could answer this at day one. It asks for facts about the parent, not for the plan. Good.
- Q2 (reader, decision, journal, constraints): answerable at day one. Reader and decision are borderline plan content but are legitimately the author's to give. Good.
- Q3 (which conditions/outcomes beyond the parent; same H0?): answerable at day one, because the author knows their design motive. However, it largely asks the author to supply the design block, i.e. part of the plan. Partly answerable, partly hands back the plan.

## 5. Skill revision suggestions (single-paper evidence each)

1. **HARM exclusion too broad.** Rule as cited by B: "slow is not a HARM" (log, SKILL step 1), plus "no comparison" counted as an excluded gap. This made B drop "manual V2/V5 pipeline easy to get wrong" from HARM. That point leads to the paper's main finding: V2/V5 is often not computable, and misalignment silently gives a wrong answer. Suggest: a method that silently gives a wrong result, or no result, in the target cells counts as HARM; only extra time without error is "slow". *Single-paper evidence.*
2. **No availability claim for competing pipelines.** For type "method property, comparison", the skill let B treat failure rate as a reported outcome only (friction 13: "Skill does not say how to compare one NEW against two OLD variants"). Suggest: when methods are compared, add a mandatory sub-claim on computability or convergence per method and cell, not just Type I on converged runs. *Single-paper evidence.*
3. **Kill-leaf choice by "lowest confidence, cheapest".** Log: "kill leaf = 3a pilot ... | lowest confidence, cheapest". This sent the kill leaf to the speculative misspecification claim at N = 200/1000. The stress cell (low reliability × smallest N), where the plan actually broke, was not chosen. Suggest: for simulation comparisons, the kill leaf runs every method in the hardest cell of the design first, recording both availability and Type I. *Single-paper evidence.*
4. **No path when the parent cannot be read.** Rule: "Do not build the tree before the parent is read and OLD is verified" (friction 1, logged as a blocker resolved by override). This cost effort on PROVISIONAL labels, ghost row K and unverified target rows, and gained nothing in score. Suggest a degraded mode: when the info pack gives OLD verbatim, build the tree with OLD marked "pack-sourced" and move verification to Gate 1. *Single-paper evidence.*
5. **Template rule assumes a journal.** Rule: "Template paper: recent paper of the same type in the target journal. A journal with no such paper is the wrong target" (friction 5). It does not handle proceedings venues, and the station-3 fallback only appears later (friction 15). Suggest moving the fallback ("author guidelines plus one same-type paper from a sibling venue") into station 1 and naming proceedings as valid venues. *Single-paper evidence.*
