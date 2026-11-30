# Questions to the author (Phase 1)

**1. Scoop and the parent's own words.** Two short answers.
(a) Have you read Can & Rosseel (2025)? Does it already compare its adjusted
test with Zhang & Wu's V2/V5 (even in one table)? Yes / no / partly / not sure.
(b) Can you send the Zhang & Wu (2024) PDF, or paste the page where they
recommend V2/V5 and their simulation design table? Without it I mark OLD
"unverified" and cannot fix which of their cells we replicate.

**2. Which bet do you want to make? Pick one (or say which you suspect is true).**
- A. **Replace.** "The local-SAM adjusted test keeps Type I error within
  [.04, .06] wherever V2/V5 do, and also where they do not, so applied users
  should use sam() and drop V2/V5." (Rule: always NEW.)
- B. **Split.** "Neither dominates: V2/V5 are better in small samples with
  weak measurement, the SAM test is better when the measurement model is
  slightly misspecified or data are non-normal." (Rule: if C, use NEW;
  otherwise OLD.)
- C. **Equivalent, so take the cheap one.** "The two target the same
  quantity and agree within ±.01 in rejection rate across realistic
  conditions; the SAM test gets there in one call, so V2/V5 are no longer
  needed." (How-to flavoured; the harm is the manual-computation error.)

**3. What decision should a reader change? Pick the one closest to your intent.**
- A. **The test decision only**: Type I error and power of the structural
  chi-square (reject / retain the structural model).
- B. **The fit-index decision**: whether structural RMSEA/CFI built from each
  chi-square lead a user to accept or reject the structural model at usual
  cutoffs (e.g. RMSEA < .06). This is closer to what applied users report.
- C. **A and B, plus robustness to a misspecified measurement model**
  (e.g. omitted cross-loadings), the condition I expect most likely to
  separate the two methods, since SAM's Stage-1 is local per block.
