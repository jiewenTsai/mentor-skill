# Projected pyramid (from the station-1 ghost deck; PROVISIONAL, built on unverified OLD)

Answer (expected, Option A, proposed for author): the local-SAM adjusted
test keeps Type I error near nominal wherever V2/V5 do, and rejects correct
structural models less often than V2/V5 when the measurement model is
misspecified, so two-stage users should run lavaan::sam() instead of V2/V5.

Expected verdicts are the ghost-deck captions with the planned direction;
numbers stay blank until the report is frozen.

## 1 Introduction
Label: Introduction
Verdict: Testing the structural model after a CFA needs a corrected χ², and users have no head-to-head evidence on which correction to trust.
- Situation: two-stage testing; structural fit indices need a Stage-2 χ². Evidence: Anderson & Gerbing (1988); structural fit index reference.
- Complication (HARM): the naive pseudo-χ² ignores Stage-1 uncertainty and rejects correct structural models too often; V2/V5 fix this in the parent's conditions (Zhang & Wu, 2024; unverified page).
- Question: does the local-SAM adjusted test (Rosseel & Loh, 2024; Can & Rosseel, 2025) do at least as well, and better when the measurement model is wrong?

## 2 Background
### 2.1 Pseudo-χ² and the V1–V6 corrections
Label: Corrected pseudo-χ² statistics
Verdict: V2 and V5 rescale the naive statistic with the CFA's expected information under the hypothesized structural model.
Object: Equation (1); a 2 × 3 grid of V1–V6 (Γ form × information matrix) in text or a small table.
### 2.2 The local-SAM adjusted test
Label: The local-SAM adjusted test
Verdict: SAM computes the Stage-2 input from S and the measurement parameters and adjusts the test for Stage-1 uncertainty; both routes test the same H0. (leaf 1a)
Object: Equations (2)–(3), probability limits under correct and misspecified measurement models.

## 3 Method
Label: Simulation design
Verdict: 24 cells cross reliability (low, high), N (100–1000) and measurement specification (correct, cross-loading omitted, residual covariances omitted), with the structural model always correct.
Object: Table 1 (design: factors and levels, methods incl. naive baseline and one-stage χ² difference, outcomes, 1000 replications, failure handling).

## 4 Results
### 4.1 Correct measurement model
Label: Type I error with a correct measurement model
Expected verdict (leaf 0a + 2a): the naive test over-rejects, worst at low reliability and N = 100; V2, V5 and the SAM test stay within [.035, .065] and within 2 points of each other in every cell.
Objects: Figure 1 (rejection rate by N, panels by reliability, lines by method, MCSE bars); Table 2 first rows (parent-matched replication, failure rates).
### 4.2 Misspecified measurement model
Label: Type I error with a misspecified measurement model
Expected verdict (leaf 3a): V2/V5 reject the correct structural model increasingly often as N grows; the SAM test rejects it at least 2 points less often in most cells. (If leaf 3a fails: no correction protects the structural test from measurement misfit.)
Object: Figure 2 (as Figure 1, columns by misspecification type); Table 2 remaining rows (failure rates per method).

## 5 Discussion
Label: Discussion
Verdict: If you test a structural model after a CFA, report the SAM adjusted test; with high reliability, large N and a correct measurement model the choice does not matter.
- The rule and the supporting purpose (when the choice does not matter; leaf 2a).
- Practical note: one call to lavaan::sam() (dev version) instead of a manual multi-model computation (not argued as HARM).
- Limitations as boundary: Type I only, no power, no fit indices, normal continuous data, ML only, one population structural model.

## Highlights (expected; what a reader should take away)
1. The naive pseudo-χ² from a path model fitted to CFA factor covariances rejects correct structural models too often, most at low reliability and small N; do not report it.
2. With a correct measurement model, the local-SAM adjusted test controls Type I error as well as Zhang and Wu's V2/V5, in one lavaan call.
3. When the measurement model is misspecified, the corrected pseudo-χ² statistics attribute measurement misfit to the structural model; the SAM adjusted test does so less (expected, kill leaf).
4. Rule: for two-stage structural testing, especially with low reliability or doubtful measurement models, use lavaan::sam()'s adjusted test instead of V2/V5.
