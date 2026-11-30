# Projected outline (pyramid from the ghost deck; verdicts are expected, not results)

Answer (expected): Across typical applied conditions, the local-SAM adjusted test matches V2/V5 on Type I error and power, so one sam() call can replace the hand computation.

## 1 Introduction
Label: Introduction
Expected verdict: Users who want a structural-only chi-square are left with a naive statistic that over-rejects or a correction they must assemble by hand.
Object: none (parent named in paragraph 1; HARM = naive over-rejection, per 100 correct models)

## 2 Two routes to a structural chi-square
### 2.1 Zhang and Wu's corrected pseudo-chi-square (V2, V5)
Expected verdict: V2/V5 rescale the naive statistic with CFA information matrices.
Object: Equation 1 (left half)
### 2.2 The local-SAM adjusted test
Expected verdict: SAM builds the Stage 2 input from observed covariances and Stage 1 parameters, and adjusts for Stage 1 uncertainty.
Object: Equation 1 (right half)
### 2.3 Same null, same population discrepancy (leaf 1a)
Expected verdict: Under a correct measurement model all five statistics test the same structural null.
Object: Table 2 (population F0 per method)

## 3 Method
Label: Simulation design
Expected verdict: 48 cells cross N, loading, indicators and omitted-path size; five statistics on the same data sets.
Object: Table 1a (design table), with the replicated parent cell marked

## 4 Results
### 4.1 Replication of the parent (precondition 0)
Expected verdict: Our naive/V2/V5 rates reproduce the parent's within 2 MC SEs.
Object: Table 1b
### 4.2 Type I error (leaf 2a)
Expected verdict: SAM rejected between 3.5 and 6.5 of 100 correct models in every cell where V2/V5 did, never more than 1.5 above the better of them; the naive statistic did not.
Object: Figure 1
### 4.3 Power (leaf 3a)
Expected verdict: SAM detected omitted paths within 5 per 100 of the better of V2/V5 in every cell.
Object: Figure 2
### 4.4 Failed runs
Expected verdict: Failure rates per method, reported not dropped.
Object: Table 3 (or one column in Table 1a)

## 5 Discussion
Expected verdict: If you need a two-stage structural chi-square, call sam() instead of the naive statistic or hand-computed V2/V5.
Object: Code box (the one sam() call and where the test appears in the output) — use object
Limitations = boundary: misspecified measurement, non-normal data, index cutoffs not tested.

## Highlights (3–5)
1. The naive two-stage structural chi-square rejects correct structural models more often than nominal; users should stop reporting it.
2. The local-SAM adjusted test (lavaan::sam()) and Zhang & Wu's V2/V5 test the same structural null under a correct measurement model.
3. Across N = 100–1000 and loadings .5–.7, the SAM test's Type I error and power match V2/V5 within pre-set margins (±1.5 and 5 per 100). [expected; pending leaves 2a, 3a]
4. One function call replaces a multi-model hand computation, removing a source of error.
