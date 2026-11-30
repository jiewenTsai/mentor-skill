# Familiarity check (written before reading the skill; after reading info-L2.md, since "this" is defined there)

**Does this remind me of a specific published paper doing exactly this?**

- The parent, Zhang & Wu (2024, SEM 31(5)), I know only at the level the
  info pack states: two-stage structural fit, a naive pseudo-chi-square from a
  path model on the CFA factor covariance matrix, and post-hoc corrections.
  I do not reliably remember the labels "V2" and "V5" or their exact formulas.
- Rosseel & Loh (2024, Psychological Methods) on SAM (local and global
  structural-after-measurement): I know this paper and that lavaan::sam()
  implements it. Confidence it exists and is as described: high.
- Can & Rosseel (2025) on an adjusted chi-square test for local SAM: I recall
  the name from the info pack and vaguely from lavaan development, but I cannot
  name the venue or its simulation conditions. Confidence in details: low.
- **A paper that does exactly this (head-to-head simulation of the local-SAM
  adjusted test vs Zhang & Wu's V2/V5 corrections for structural fit):** I do
  not know one. It is plausible that Can & Rosseel (2025) themselves include
  a small comparison with Zhang & Wu's corrections, since both target the same
  quantity; if so, that is the closest scoop risk.
  Confidence that no exact-duplicate exists: low-to-moderate (~50%).
  Confidence that Can & Rosseel (2025) partially overlaps: moderate (~40%).
- Adjacent work I recall with moderate confidence: McDonald & Ho (2002) and
  Hancock & Mueller (2011) on separating measurement and structural fit (the
  RMSEA-P / structural-fit index line); Lance et al. (2016) on structural fit;
  Devlieger, Mayer & Rosseel (2016) and Croon's method on factor-score
  regression bias; Satorra-Bentler style scaled tests and Yuan & Bentler
  two-stage corrections, which the adjusted test belongs to in spirit.

**Action implied:** the first thing to check before investing is whether
Can & Rosseel (2025) already compares against Zhang & Wu (2024). I cannot
check this without the web; I will ask the author.
