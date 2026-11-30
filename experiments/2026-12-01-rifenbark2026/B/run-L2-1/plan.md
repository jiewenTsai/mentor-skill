# plan: sam-structural-test
Author: [not supplied; profile to be asked once: name, field, career stage]      Target readers: applied SEM users who test a structural model after a CFA, and methodologists who build structural fit indices from a Stage-2 χ²
Working title: Testing the structural model in two stages: the local-SAM adjusted test versus corrected pseudo-χ² statistics (proposed for author)
Target journal: IMPS 2025 proceedings (Springer, Quantitative Psychology series), short proceedings paper
Status: active
Answer: [copied from TOP once the author writes it; see proposals in 3]
Station: 1   since 2026-12-01   timebox 2 days
Plan version: v1 on 2026-12-01
Frozen: tree - / report - / pyramid -

| Gate      | State   | Date |
|-----------|---------|------|
| 1 Plan    | not run |      |
| 2 Report  | not run |      |
| 3 Pyramid | not run |      |
| 4 Draft   | not run |      |
| 5 Release | not run |      |

Blocking tests: 0 pass / 0 fail / 0 not run   tests.md v0

**Station-1 blocker carried forward.** The parent has not been read (no PDF,
no design table, no verbatim recommendation). The skill's rule "Do not
build the tree before the parent is read and OLD is verified" is therefore
not met. The tree below is built on the author's instruction to proceed and
is marked PROVISIONAL: it may not be frozen at Gate 1 until rows 2 and 6
(OLD, HARM) are verified from the parent.

## Station 1

### 1. Parent and diff
Parent: Zhang, X., & Wu, H. (2024). Investigating structural model fit evaluation. Structural Equation Modeling, 31(5), 863–881.
Template paper: NOT YET NAMED. Needed: a recent simulation-comparison paper (Type I error of competing tests) in an IMPS proceedings volume (Quantitative Psychology, 2023 or 2024). Author to supply; until then Station 3 falls back to Springer's proceedings guidelines plus one same-type paper from SEM journal.
Core papers (five at most):
- Rosseel, Y., & Loh, W. W. (2024). A structural after measurement approach to structural equation modeling. Psychological Methods. Role: dependency (local SAM, NEW's estimator).
- Can, S., & Rosseel, Y. (2025). Adjusted test for the structural part in SAM (as implemented in lavaan::sam(), development version). Role: dependency (NEW's test). Exact reference unverified.
- Anderson, J. C., & Gerbing, D. W. (1988). Structural equation modeling in practice: a two-step approach. Psychological Bulletin. Role: issue (two-step tradition; one-stage nested χ² difference used as plain baseline).
- [Optional, reference for structural fit indices built from a Stage-2 χ², e.g., McDonald & Ho, 2002, or Lance et al., 2016]. Role: issue (why readers need the Stage-2 χ²). Unverified, author to confirm.
Paper type: method property, comparison or decision rule (Type I error of competing two-stage structural tests)

Diff (rule form): Zhang and Wu (2024) recommend the corrected pseudo-χ² statistics V2 and V5 for testing the structural model after a CFA. Under low construct reliability, small samples, or a misspecified measurement model, V2/V5 may still reject correct structural models too often. The local-SAM adjusted test avoids it.
- C: two-stage testing of a correct structural model with low construct reliability, small N, or a misspecified measurement model.
- TASK: test the structural part of an SEM in two stages (measurement model first, then structural model), yielding a χ² usable for structural fit indices.
- OLD: V2 and V5: the pseudo-χ² from fitting the path model to the CFA's Φ̂, rescaled with the CFA's information (expected information, from the hypothesized structural model; V2 with Γ = W⁻¹, V5 with sandwich W⁻¹VW⁻¹). Chosen "given their better Type-I error control in a simulation study (Zhang & Wu, 2024)".
- NEW: the adjusted test of local SAM (Rosseel & Loh, 2024; Can & Rosseel, 2025), Stage-2 input computed from S and Stage-1 measurement parameters, run in lavaan::sam() (development version).
- HARM: the reader rejects a correct structural model (Type I error rate above nominal at α = .05), i.e., revises or abandons a theory-correct path model; in units of rejection rate per 100 analyses. The naive pseudo-χ² harm is documented by the parent (per author); the V2/V5 harm is "shown by us, leaf 3a".
- Not a HARM under this skill (kept as a practical point, not argued): V2/V5 require a manual multi-model computation and are easy to get wrong.

Same quantity (author, 2026-12-01): V2/V5 and the SAM test test the same H0, that the structural model reproduces the latent covariances. They differ only in how the Stage-2 input and its uncertainty are obtained (Φ̂ from a CFA vs computed from S and measurement parameters).

Outside reader ("who decides what differently?"): an applied researcher who already ran a CFA and wants to say whether the path model fits. Decision changed: which structural χ² to report (and feed into structural RMSEA/CFI). The reader would say the paper does not matter if all corrected tests agree within a few points of rejection rate; that is why leaf 2 has a negligible range.

### 2. What the parent covers (read the parent first)
Parent's design table: UNVERIFIED, not at hand. Known from author's secondary source only: six corrections V1–V6 = {Γ = W⁻¹ (V1–V3), Γ = W⁻¹VW⁻¹ (V4–V6)} × {information from saturated structural model (V1/V4), expected (V2/V5), observed (V3/V6), the last two from the hypothesized structural model}.
Result table to redo: the parent's Type I error table for naive pseudo-χ², V2 and V5 in its correctly specified condition(s), table number unknown. To be named on reading.
What NEW adds to it (provisional, to check against the parent):
- the SAM adjusted test as a competitor (certainly new: postdates the parent);
- a population measurement model that is misspecified while the structural model is correct (coverage by parent unknown);
- low vs high construct reliability and small-to-large N (coverage by parent unknown; likely partly covered).
If the parent already covers misspecified measurement models with V2/V5, the diff narrows to "add the SAM test" (see ghost row K).
OLD in the parent's words: "[quote not available]" ([page unknown])   status: unverified
Secondary wording available: V2 and V5 chosen "given their better Type-I error control in a simulation study (Zhang & Wu, 2024)" (author's source, not the parent).
HARM: naive pseudo-χ² inflation: documented by the parent per author, instance and page unverified. V2/V5 inflation under C: shown by us, leaf 3a.

### 3. Hypothesis tree   (PROVISIONAL: built on unverified OLD)
TOP (question -> Day One Answer), proposed for author, choose or rewrite one:
- Option A (comparative): "For two-stage tests of a correct structural model, the local-SAM adjusted test keeps Type I error near nominal wherever V2/V5 do, and rejects correct structural models less often than V2/V5 when the measurement model is misspecified, so the reader should use lavaan::sam() instead of V2/V5."
- Option B (equivalence, safer): "The local-SAM adjusted test controls Type I error as well as V2/V5 across reliability and sample size, so the one-call SAM test can replace the manual V2/V5 computation." (drops the misspecification qualifier; then leaf 3 leaves the tree)
- Option C (contrarian): "No two-stage correction protects the structural test from a misspecified measurement model; with measurement misfit, all of them reject correct structural models."
Working top below uses Option A.
Logic check: if 1 (same H0), 2 (no worse where V2/V5 work) and 3 (better under measurement misspecification) hold, the top holds; if 1 fails the comparison is void; if 2 fails SAM is not a safe replacement; if 3 fails the "better" qualifier falls and the top shrinks to Option B.

0 Hidden precondition (not a purpose): replicate the parent: naive pseudo-χ² over-rejects, V2/V5 near nominal, in the parent's correctly specified condition(s) (or our nearest equivalent while the parent is unread).
  0a test: naive, V2, V5 in the parent-matched cell(s).
     fail if: V2 or V5 rejection rate outside [.035, .065] in the parent-matched cell with N ≥ 500 → the implementation of V2/V5 is suspect; stop and debug before any other leaf.
     object: first rows of Table 2.

1 NEW and OLD test the same H0 about the structural model.      confidence: high (author's statement)
  1a test: derivation: under a correct measurement model, the CFA's Φ̂ and the local-SAM Φ̃ = M(S − Θ̂)M′ converge to the same Φ; both statistics test H0: Φ = Φ(θ_s). Under measurement misspecification, write the two pseudo-true values.
     kill if: the probability limits differ under a correct measurement model (then the comparison is two different tests, and the paper becomes a description of each).
     object: Equation (2)–(3) in Background.

2 Where V2/V5 control Type I error, the SAM adjusted test does too.      confidence: medium
  2a test: simulation, correct measurement model, reliability × N cells; rejection rate at α = .05 of naive, V2, V5, SAM, one-stage χ² difference.
     kill if: SAM rejection rate exceeds .075 (Bradley's liberal bound) in any cell where both V2 and V5 are inside [.025, .075]; or SAM − min(V2, V5) > .02 averaged over all correct-measurement cells.
     object: Figure 1 (rejection rate vs N, panels by reliability, lines by method, MCSE bars).

3 When the measurement model is misspecified and the structural model is correct, the SAM adjusted test rejects the correct structural model less often than V2/V5.      confidence: low
  3a test: simulation, misspecified measurement (omitted cross-loading; omitted residual covariances) × reliability × N; same methods and outcome.
     kill if: SAM − min(V2, V5) ≥ −.02 (SAM not at least 2 points lower) in more than half of the misspecified cells, or in every misspecified cell with N ≥ 500.
     object: Figure 2 (as Figure 1, columns by misspecification type).   KILL LEAF (pilot: 2 cells, the larger misspecification at N = 200 and N = 1000, low reliability, 200 reps each, about two days including getting lavaan::sam() dev version running)

Quantities (name, definition, units):
- Rejection rate: share of converged replications with p < .05 for a correct structural model; units: per 100 analyses (percentage points).
- Δ: SAM rejection rate minus min(V2, V5) rejection rate in the same cell; percentage points.
- Failure rate: share of replications with no usable statistic (non-convergence, non-positive-definite Φ̂ or Φ̃, error in sam()); per method per cell, reported, not dropped.
- MCSE of a rejection rate: sqrt(p(1−p)/R); at p = .05, R = 1000: 0.69 points.
Negligible range per threshold: a rejection rate in [.035, .065] is "nominal" for practical use; a between-method Δ in [−.02, .02] is no difference an applied user would act on (Bradley's [.025, .075] used only as the fail bound for leaf 2).
Order: precondition 0a (implementation check, same run as the pilot); kill leaf 3a pilot; 1a derivation (cheap, in parallel); then 2a full; then 3a full.

Design:
- Population model (provisional; replace with the parent's model on reading): 4 latent factors, 3–4 indicators each, recursive path model with full mediation so the structural model has df ≥ 2 (e.g., ξ1 → η1 → η2 → η3 plus one omitted-then-zero direct path).
- Factors and levels: construct reliability low (standardized loadings ≈ .5, ω ≈ .6) vs high (≈ .8, ω ≈ .9); N = 100, 200, 500, 1000 (real-data source for levels: typical applied SEM sample sizes; to be justified by parent's levels on reading); measurement model correct vs misspecified (omitted cross-loading of size .3 on 1–2 items; omitted residual covariances .2 among 2 pairs). Structural model always correct.
- Methods: naive pseudo-χ² (plain baseline), V2, V5, local-SAM adjusted test (lavaan::sam(), dev version, version hash recorded), and one-stage nested χ² difference (full SEM vs saturated structural model; Anderson & Gerbing reference).
- Outcomes: Type I rejection rate at α = .05 with MCSE; mean statistic / df; failure rate per method. No power, no structural fit indices, no non-normal or ordinal data, no real data.
- Replications: 1000 per cell (2 × 4 × 3 = 24 cells), SimDesign with seeds and errors recorded per replication.
- Failed runs: counted per method and cell, reported in Table 2; rejection rates computed on converged runs and, as a check, on runs where all methods converged.

### 4. Ghost deck
| Leaf | Caption, numbers blank | Kill threshold | If it fails, the paper becomes |
|------|------------------------|----------------|--------------------------------|
| K (step 2 reading) | — | Parent already crosses V2/V5 with a misspecified measurement model | Diff narrows to "SAM test vs V2/V5 in the parent's design"; leaf 3 becomes a replication, top becomes Option B |
| 0a | "Table 2 (first rows). In the parent-matched cell the naive pseudo-χ² rejects __% of correct structural models; V2 and V5 reject __% and __%." | V2 or V5 outside [.035, .065] at N ≥ 500 | Nothing until the V2/V5 implementation is fixed |
| 1a | "Equations 2–3. Under a correct measurement model both inputs converge to Φ; under misspecification they converge to Φ*_CFA and Φ*_SAM." | Limits differ under a correct measurement model | A descriptive note on two different tests; no rule |
| 2a | "Figure 1. With a correct measurement model, the SAM adjusted test rejects __–__% of correct structural models, within __ points of V2/V5 in every cell; the naive test reaches __% at low reliability, N = 100." | SAM > .075 in any cell where V2 and V5 are in range, or mean Δ > .02 | SAM not a safe replacement; paper reports where it over-rejects and the rule becomes "keep V2/V5 under C" |
| 3a | "Figure 2. With a misspecified measurement model, V2/V5 reject __% and SAM __% of correct structural models at N = 1000 (cross-loading); the gap grows with N." | Δ ≥ −.02 in more than half the misspecified cells or in all cells N ≥ 500 | Narrower claim: top becomes Option B (equivalence) or C (no correction protects against measurement misfit), still a proceedings paper |

### 5. The rule
Rule (proposed for author): if you test a structural model in two stages after a CFA, especially when construct reliability is low or the measurement model may be misspecified, applied SEM users should report the local-SAM adjusted test from lavaan::sam() instead of the V2/V5 corrected pseudo-χ².
Supporting purposes (1):
- Tell users when the choice does not matter: with high reliability and N ≥ 500 and a correct measurement model, all corrected tests agree within the negligible range (deciding leaf: 2a).

### 6. Fit and targets
Fit: target venue published this type: IMPS proceedings volumes routinely include short simulation comparisons of tests; specific paper [to be named by author, year] — unverified. Proceedings page limit (about 10–12 pages) fits a two-figure, one-table paper.

| Target | Holder and source | Place | Their words | Our wording | Status |
|--------|-------------------|-------|-------------|-------------|--------|
| OLD    | Zhang & Wu (2024), SEM 31(5) | unknown | not available; secondary: V2/V5 chosen "given their better Type-I error control" | V2 and V5 are the corrected pseudo-χ² statistics with the best Type I control among V1–V6 in the parent's simulation | unverified |
| HARM   | Naive pseudo-χ² inflation: Zhang & Wu (2024), per author. V2/V5 under measurement misspecification: shown by us, leaf 3a | unknown / Figure 2 | not available | Correct structural models are rejected more than 5 times in 100 | unverified |

Hidden reason (never enters the text): not stated by the author.
Boundary, not claimed: power and detection of misspecified structural models; structural fit indices (RMSEA, CFI) built from the χ²; non-normal or ordinal indicators; real data; global SAM; estimators other than ML.

## Station 3

Answer (top with its verdict):
Citable rule (final wording):
Template profile:

### Pyramid
| Section | Level | Label (printed) | Verdict (first sentence) | Object | Leaf or purpose |
|---------|-------|-----------------|--------------------------|--------|-----------------|

### Terms
| Object | Name | Symbol |
|--------|------|--------|

### Claims
| Claim | Source | Status | Check file |
|-------|--------|--------|------------|

## Lists
Dots:
Next fork:
- Power of the SAM adjusted test vs V2/V5 under misspecified structural models.
- Structural RMSEA/CFI built from the SAM χ² vs from V2/V5.
- Non-normal and ordinal indicators (sandwich V5 vs SAM robust variants).
- Global SAM and the Anderson–Gerbing one-stage test as competitors in their own right.
- Real-data demonstration where V2/V5 and SAM lead to different structural decisions.
