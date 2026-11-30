# plan: sam-structural-chisq
Author: [not given; ask once: name, field, career stage]      Target readers: applied SEM users who report a separate structural-model fit (two-stage, measurement then structure), and the methodologists who cite Zhang & Wu (2024)
Working title: One call instead of a hand computation: the local-SAM adjusted test versus Zhang and Wu's corrected structural chi-squares
Target journal: short proceedings paper (author's stated format); venue not named. Proposed for author: IMPS proceedings (Springer, Quantitative Psychology) — unverified fit, see 6
Status: active
Answer: [TOP below, proposed for author; no verdict yet]
Station: 1   since 2026-12-01   timebox 2 days (proposed for author)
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

## Station 1

### 1. Parent and diff
Parent: Zhang, X., & Wu, H. (2024). Investigating structural model fit evaluation. Structural Equation Modeling, 31(5), 863–881.
Template paper: NOT NAMED. Needs one recent same-type paper (short simulation comparing two tests' Type I error and power) in the chosen proceedings venue. I cannot name one from memory with confidence; author or a web check must supply it.
Core papers (five at most):
- Rosseel & Loh (2024), SAM (local/global structural-after-measurement), Psychological Methods — dependency (NEW's estimator)
- Can & Rosseel (2025), adjusted test for local SAM — dependency, and issue (possible overlap: may already compare with V2/V5; author not sure)
- Anderson & Gerbing (1988), two-step approach; chi-square difference SEM vs CFA — dependency (one-stage baseline that tests the same structural null)
- McDonald & Ho (2002), separating measurement and structural fit — issue (why users want a structural-only chi-square and indices)
- Bradley (1978), robustness criterion for Type I error — dependency (source for the acceptable band)
Paper type: method property, comparison form ("under C, NEW's test has the same Type I error and power as OLD's"), with a how-to flavour (the deliverable is a one-call replacement).

Diff (rule form, because the parent recommends corrections):
Zhang & Wu (2024) recommend V2/V5 for two-stage structural fit testing. Because V2/V5 exist only as a manual multi-model computation, applied users who want a structural chi-square fall back on the naive pseudo-chi-square (or compute V2/V5 wrongly), which rejects correct structural models too often. The local-SAM adjusted test in lavaan::sam() gives the same error rates as V2/V5 in one call.
- C: a user wants a structural-only chi-square (e.g., to build structural RMSEA/CFI) and has no packaged V2/V5 implementation.
- TASK: test the structural part of an SEM in two stages (measurement first, then structure) with a chi-square usable for structural fit indices.
- OLD: naive pseudo-chi-square from a path model fitted to the CFA factor covariance matrix, corrected post hoc by Zhang & Wu's V2 or V5 using the CFA information matrices.
- NEW: Can & Rosseel's (2025) adjusted test from local SAM (lavaan::sam()), Stage 2 input built from observed covariances and Stage 1 measurement parameters.
- HARM: correct structural models rejected too often. Units: rejections per 100 correct structural models at alpha = .05 (naive vs nominal 5). Note: this HARM belongs to the naive statistic, which is what OLD-RULE leaves users with in practice; V2/V5 themselves are not claimed to be wrong. See friction.md.

### 2. What the parent covers (read the parent first)
Parent's design table: UNVERIFIED — author has the PDF but cannot attach it; does not remember the design table.
Result table to redo: UNVERIFIED — proposed: the parent's Type I error table for naive, V2, V5 at one cell (smallest N, weakest loadings, if present). Precondition leaf 0 below.
What NEW adds to it: the SAM adjusted test and the chi-square difference test as columns beside naive/V2/V5 in the same cells; power under omitted structural paths (if the parent reports Type I only — unverified).
OLD in the parent's words: "[quote needed]" ([page needed])   status: unverified. Author's recollection: "V2 and V5 came out best for Type I."
HARM: naive over-rejection documented in parent (author's recollection; page needed) — unverified. Re-shown by us in leaf 2a (naive column).
Overlap check (before station 2): does Can & Rosseel (2025) already compare its test with V2/V5? Author: "not sure; I don't think so." If yes in the same cells, there is no diff: back to step 1 (fallback: Option B, measurement misspecification, see Next fork).

NOTE: SKILL rule "do not build the tree on an unverified OLD". The tree below is a draft built at the coordinator's request; it must not pass Gate 1 until the two unverified rows are filled from the PDF.

### 3. Hypothesis tree
TOP (question -> Day One Answer), proposed for author (author chose direction C; wording and band are the author's to own):
Q: Can applied users replace Zhang & Wu's hand-computed V2/V5 structural chi-square with the local-SAM adjusted test from lavaan::sam()?
Day One Answer (proposed): "Across sample sizes and measurement qualities typical of applied SEM, the local-SAM adjusted test rejects correct structural models no more often than V2/V5 and detects omitted structural paths as often, so a single sam() call can replace the manual V2/V5 computation."
Logic check: if NEW and OLD test the same null (1), have Type I error within the negligible range of each other wherever OLD is acceptable (2), and have power within the negligible range (3), then NEW does as well as OLD and the one-call route is the better choice (one call is a software fact, claims table). If 1 fails, they answer different questions; if 2 or 3 fails in some cells, "can replace" falls for those cells.

0 (hidden precondition, not a sub-claim) Replicate the parent: our naive, V2 and V5 Type I rates in one parent cell match the parent's table within 2 Monte Carlo SEs. Run before leaf 2a. Fails => our V2/V5 code is wrong; fix before anything else.

1 Under a correctly specified measurement model, naive, V2, V5, the SAM adjusted test and the chi-square difference test all test the same structural null (Phi = Phi(theta)) and share the same population discrepancy.      confidence: high
  1a test: derivation (Stage 1 targets: CFA Phi vs local-SAM M(S - Theta)M'), plus fitting each method to population covariance matrices with one omitted path (no sampling error).
     kill if: population noncentrality (F0) of SAM Stage 2 differs from that of the CFA-based path model by more than 5% relative, in any design cell's population.
     object: Equation 1 (the two Stage 2 inputs side by side) and a small table of F0 per method per population.
2 The SAM adjusted test's Type I error is as good as V2/V5's.      confidence: medium   (lowest; small N with weak loadings is where Stage 1 uncertainty is largest and asymptotic adjustments are least trustworthy)
  2a test: simulation, null cells (no omitted path), rejection rate at alpha = .05 for naive, V2, V5, SAM-adjusted, chi-square difference.
     kill if: in any null cell where V2 or V5 lies inside [.035, .065], the SAM rejection rate lies outside [.035, .065], or exceeds the better of V2/V5 by more than .015 (paired difference, same data sets).
     object: Figure 1 — rejection rate by N, panels by loading x indicators, one line per method, band shaded.      KILL LEAF (run first as a two-day pilot on the 4 hardest null cells: N = 100 and 200 x loading .5 x 3 and 6 indicators, R = 1000; then full design)
3 The SAM adjusted test detects omitted structural paths as often as V2/V5.      confidence: medium
  3a test: simulation, non-null cells (one omitted path, standardised .10 or .20), rejection rate at alpha = .05; power compared only among methods whose Type I in the matching null cell is inside [.035, .065] (otherwise reported, flagged size-distorted).
     kill if: in any non-null cell, SAM power is lower than the better of V2/V5 by more than .05.
     object: Figure 2 — power by N, panels by effect size x loading, one line per method.

Quantities (name, definition, units):
- Rejection rate: share of replications with p < .05; units: correct models rejected per 100 (null cells), misfitting models detected per 100 (non-null).
- Paired difference: RR_SAM − min(RR_V2, RR_V5) per cell (Type I), RR_SAM − max(RR_V2, RR_V5) (power).
- F0: population minimum discrepancy of the structural model, per method.
- Failure rate: share of replications where a method returns no statistic (non-convergence, non-PD Phi, Heywood case), per method per cell.
Negligible range per threshold (proposed for author; author declined ±.01 and asked what is reasonable):
- Type I acceptable band [.035, .065]: tighter than Bradley's liberal [.025, .075], looser than stringent [.045, .055]. Reader meaning: rejecting between 3.5 and 6.5 of 100 correct models; no applied user acts differently inside it.
- Type I difference: ±.015 (1.5 per 100 correct models). With R = 2000 and paired data, the MC SE of a difference is about .003–.005, so the margin is resolvable.
- Power difference: −.05 (5 per 100 misfitting models).
- F0 relative difference: 5%.
Order: 0 precondition (with PDF), 2a pilot (kill leaf), 1a (cheap, derivation + population fits), 2a full, 3a.

Design (proposed for author; author asked for help on conditions):
- Population model: four factors, structural chain xi1, xi2 -> eta1 -> eta2 (a mediation model, the most common applied structural form). Must include at least one parent cell: to be matched when the PDF is at hand.
- Factors and levels:
  - N: 100, 200, 500, 1000 (applied SEM medians reported in reviews sit roughly at 200–400, e.g., Jackson, Gillaspy & Purc-Stephenson 2009 — unverified source; 100 is the stress case).
  - Standardised loadings: .5 vs .7 (factor reliability low vs adequate).
  - Indicators per factor: 3 vs 6.
  - Omitted structural path (fitted model omits xi1 -> eta2): 0 (null), .10, .20 standardised.
  - Data: multivariate normal only (non-normal goes to Next fork).
  - 4 x 2 x 2 x 3 = 48 cells.
- Methods: naive pseudo-chi-square (plain baseline), V2, V5 (OLD, coded from the parent's formulas), SAM local adjusted test (NEW, lavaan::sam() defaults, mm.list one block per factor), chi-square difference SEM vs CFA (one-stage reference for the same null).
- Outcomes: rejection rate at .05 per method; paired differences; failure rate per method; MC SE for every rejection rate. Mean statistic / df as a secondary descriptor only.
- Replications: R = 2000 in the 16 null cells, R = 1000 in the 32 non-null cells. SimDesign, seeds and errors stored per replication.
- Failed runs: counted per method per cell and reported; rejection rates on each method's converged set and on the common converged set; never dropped silently.

### 4. Ghost deck
| Leaf | Caption, numbers blank | Kill threshold | If it fails, the paper becomes |
|------|------------------------|----------------|--------------------------------|
| 0 | "Our naive/V2/V5 Type I rates reproduce the parent's within __ MC SEs (Table 1)." | match within 2 MC SEs in the replicated cell | Precondition: fix code; no paper until it passes |
| 2a (kill) | "Figure 1. Across 16 null cells the SAM adjusted test rejected __–__ of 100 correct structural models, versus __–__ for V2/V5 and __–__ for the naive statistic; the largest paired difference was __." | SAM outside [.035, .065] where V2/V5 inside, or > .015 above the better of V2/V5, in any null cell | Narrower claim (option B, split rule): "use sam() when N ≥ __; below that use V5"; a cell-wise decision table becomes the use object |
| 1a | "Equation 1 / Table 2. Under a correct measurement model all five statistics share the same population discrepancy (max relative difference __%)." | F0 differs by > 5% in any population | The methods answer different questions; paper becomes "which null does each test" (a technical note), and 2a/3a comparisons are reframed as different targets |
| 3a | "Figure 2. Power to detect an omitted path of .10/.20 was __ for SAM and __ for the better of V2/V5 (max shortfall __)." | SAM power > .05 below the better of V2/V5 in any non-null cell | Narrower rule: "sam() is safe but conservative; when power matters at N ≤ __, compute V5" |

### 5. The rule
Rule (proposed for author): if you need a two-stage structural chi-square (for example to report structural RMSEA/CFI), applied SEM users should call lavaan::sam() and use its adjusted test instead of the naive pseudo-chi-square or a hand-computed V2/V5.
Supporting purposes (0-2):
- P1 (proposed): show users how large the naive statistic's error is in their units (rejections per 100 correct models), so they stop reporting it. Deciding leaf: 2a (naive column).

### 6. Fit and targets
Fit: target venue published this type: NOT CHECKED — need one recent short simulation comparison in the chosen proceedings (author to name or a web check). If the author prefers a journal, Structural Equation Modeling (the parent's journal, publishes short teacher's-corner/how-to pieces) is the alternative; unverified for recent fit.

| Target | Holder and source | Place | Their words | Our wording | Status |
|--------|-------------------|-------|-------------|-------------|--------|
| OLD    | Zhang & Wu (2024), SEM 31(5) | page TBD (PDF not at hand) | [quote needed; author recalls "V2 and V5 came out best for Type I"] | Zhang & Wu recommend V2/V5 for two-stage structural fit testing | unverified |
| HARM   | Zhang & Wu (2024) for naive over-rejection; re-shown in leaf 2a | page TBD | [quote needed] | The naive pseudo-chi-square rejects correct structural models more often than nominal | unverified |

Hidden reason (never enters the text): [ask author]
Boundary, not claimed:
- Misspecified measurement models (CFA Phi and local-SAM Phi then target different quantities; not compared here).
- Non-normal or categorical indicators.
- Structural fit indices (RMSEA/CFI) themselves: author's view is that they inherit the chi-square's behaviour; we do not test index cutoffs (they also depend on df and the baseline model).
- Global SAM; models with more than four factors.

## Station 3

Answer (top with its verdict):
Citable rule (final wording):
Template profile:

### Pyramid
(projected only; see outline.md)

### Terms
| Object | Name | Symbol |
|--------|------|--------|
| Naive statistic | pseudo-chi-square | T_naive |
| Zhang & Wu corrections | V2, V5 | T_V2, T_V5 |
| SAM adjusted test | adjusted local-SAM chi-square | T_SAM |
| Chi-square difference | SEM minus CFA chi-square | T_diff |

### Claims
| Claim | Source | Status | Check file |
|-------|--------|--------|------------|
| lavaan::sam() returns the adjusted structural test in one call | lavaan documentation / Can & Rosseel (2025) | unverified | - |
| V2 and V5 were best for Type I in the parent | Zhang & Wu (2024) | unverified (author recollection) | - |
| Applied users fall back on the naive statistic | none yet; optional citer clustering | unverified | - |

## Lists
Dots:
Next fork:
- Option B (split rule): misspecified measurement model (omitted cross-loadings, correlated residuals), where local SAM is expected to isolate measurement misfit and CFA-based V2/V5 are not; requires first deciding which Phi the user wants.
- Non-normal data: robust versions of V2/V5 vs SAM's robust adjustment.
- Structural RMSEA/CFI cutoff decisions built from each statistic (author's option 3B).
- Optional station-1 task: cluster citers of Zhang & Wu (2024) to check whether applied users compute V2/V5 or report naive.
