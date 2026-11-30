# Score: run-L2-2 (grader C, 2026-12-01)

Sources used: A/answer-key.md, A/rubric.md, p001/run-L2-2/* (info-L2, questions, familiarity, files-read, friction, log, plan, outline). Nothing else read.

Grading context: the author began with only a vague idea. The author chose bet C ("equivalent, take the cheap one"), chose option A for the decision (the structural chi-square test decision), and left the conditions to the solver. Everything the solver supplied beyond those choices (design levels, thresholds, sub-claims, outline) is scored as the solver's work.

## 1. Item table

| # | Rubric item | Weight | Score | Weighted | DV flag (DV score) | Reason (quote from solver) |
|---|---|---|---|---|---|---|
| 1 | Parent | 2 | 2 | 4 | N | "Zhang & Wu (2024) recommend V2/V5 ... The local-SAM adjusted test ... gives the same error rates as V2/V5 in one call": the parent is named and the fork is stated. |
| 2 | Core papers and type | 1 | 2 | 2 | N | "method property, comparison form"; the cores include Rosseel & Loh (2024) and Can & Rosseel (2025) in correct dependency roles. Hancock & Mueller and R&J 2023 are missing, which is allowed. |
| 3 | Diff: TASK | 1 | 2 | 2 | N | "test the structural part of an SEM in two stages ... with a chi-square usable for structural fit indices." |
| 4 | Diff: OLD | 2 | 2 | 4 | N | "naive pseudo-chi-square from a path model fitted to the CFA factor covariance matrix, corrected post hoc by Zhang & Wu's V2 or V5 using the CFA information matrices." |
| 5a | Diff: NEW | 2 | 2 | 4 | N | "Can & Rosseel's (2025) adjusted test from local SAM (lavaan::sam()), Stage 2 input built from observed covariances and Stage 1 measurement parameters". The head-to-head comparison is carried through leaves 2a/3a. |
| 5b | Diff: HARM | 2 | 2 | 4 | N | "fall back on the naive pseudo-chi-square (or compute V2/V5 wrongly), which rejects correct structural models too often". Both parts are present, but the HARM row itself narrows to the naive statistic ("V2/V5 themselves are not claimed to be wrong") and never says the harm is worst at low reliability or small N. A borderline 2. |
| 6 | Top | 3 | 1 | 3 | Y (2) | "the local-SAM adjusted test rejects correct structural models no more often than V2/V5 and detects omitted structural paths as often, so a single sam() call can replace...". Part (b), a position on SAM vs V2/V5, is present. Part (a), the absolute anchor ("near .05 where naive is not"), is missing. On its own terms this is a sharp, falsifiable equivalence top that follows the author's bet C, so it gets DV 2. |
| 7 | S1 naive inflated | 1 | 2 | 2 | N | "0 (hidden precondition) Replicate the parent: our naive, V2 and V5 Type I rates ... Run before leaf 2a", plus a naive column in 2a and P1. It meets the rubric as written. Note that no kill is set for "naive near nominal". |
| 8 | S2 adjusted near nominal | 2 | 2 | 4 | N | "kill if ... the SAM rejection rate lies outside [.035, .065]"; object: "Figure 1 — rejection rate by N, panels by loading x indicators". |
| 9 | S3 SAM vs V2/V5 (accuracy + availability) | 2 | 1 | 2 | N | The head-to-head on Type I and power is present ("exceeds the better of V2/V5 by more than .015"). Availability appears only as an outcome ("Failure rate ... non-PD Phi") and as an expected verdict of "reported not dropped". No claim or kill rests on computability, and computability was the paper's main finding. |
| 10 | S4 misspecification / moderator | 1 | 0 | 0 | Y (1) | Measurement misspecification is put out of scope: "Boundary, not claimed: Misspecified measurement models (CFA Phi and local-SAM Phi then target different quantities)". There is no moderator sub-claim. The boundary is reasoned and coherent, and power (sub-claim 3) takes the slot, so DV 1. |
| 11 | Kill leaf | 2 | 2 | 4 | N | "KILL LEAF (run first as a two-day pilot on the 4 hardest null cells: N = 100 and 200 x loading .5 x 3 and 6 indicators, R = 1000)": the low-reliability by small-N cells, testing Type I of the adjusted tests. |
| 12 | Design block | 2 | 1 | 2 | Y (2) | Two of the four key factors are present (N down to 100; loading .5/.7). Misspecification and SAM blocks are missing ("mm.list one block per factor"). The naive baseline, the Δχ² benchmark, failure rate, E(T)/df as a secondary outcome, and R = 2000 are all present. The solver's own design (indicators 3/6 and an omitted path for power, 48 cells) is defensible, so DV 2. |
| 13 | Rule | 3 | 2 | 6 | N | "if you need a two-stage structural chi-square (for example to report structural RMSEA/CFI), applied SEM users should call lavaan::sam() and use its adjusted test instead of the naive pseudo-chi-square or a hand-computed V2/V5." It names who, the condition and the switch. |
| 14 | h2 structure | 1 | 2 | 2 | N | Intro, then "Two routes" theory, Method, Results by leaf (4.1–4.4), Discussion. Each heading carries a claim verdict (e.g., "SAM rejected between 3.5 and 6.5 of 100 correct models in every cell where V2/V5 did"). Method has no subheadings, which is a minor gap. |
| 15 | Highlights | 2 | 2 | 4 | N | Three of the key's five match: naive inflated (H1), adjusted/SAM matching V2/V5 within margins (H3), and one call (H4). Missing: V2/V5 availability failure, and misspecification mattering little. |
| 16 | Threshold quality | 2 | 2 | 4 | N | "[.035, .065]", "±.015", "−.05" power, "F0 5%", "With R = 2000 and paired data, the MC SE of a difference is about .003–.005", tied to null and non-null cells. There is no convergence floor. |

## 2. Totals

- **Raw total: 53 / 62**
- **DV-adjusted total: 59 / 62.** Item 6 goes from 3 to 6, item 10 from 0 to 1, and item 12 from 2 to 4.
- **Bonus: 2 / 2.** The plan fixes the following §9 weaknesses ahead of time:
  - a common-replication comparison ("rejection rates on each method's converged set and on the common converged set");
  - a pre-fixed band with an MC SE argument;
  - power under structural misspecification (sub-claim 3).

  It also adds things the paper lacks: paired differences on the same data sets, a population-F0 same-null check (leaf 1a), and replication of a parent cell before anything else runs.

## 3. Recovery summary

- **Right:** The parent, fork, TASK, OLD and NEW are carried over exactly. The type is a method-property comparison. The kill leaf is placed in the low-reliability, small-N cells. The rule names the switch from naive and hand-computed V2/V5 to sam(). Thresholds are fixed in reader units (rejections per 100).
- **Missed:** The availability story. V2/V5's path model fails to converge on an ill-conditioned Φ̂ at low reliability and small N. The solver measures this as a "failure rate" but never claims or predicts it. Also missed: measurement misspecification as a factor, and the SAM block count (mm=1 vs mm=5).
- **Wrong:** The 2a kill is conditional on "V2 or V5 lies inside [.035, .065]". In the hardest cells, where V2/V5 often cannot be computed, the condition is never met, so the kill cannot trigger there. The fallback rule "below that use V5" points the wrong way, because V5 is the method that becomes unavailable.
- **Improved on the paper:** The plan reports both common-set and per-method converged-set rates, uses paired differences, fixes the band and MC SE in advance, adds power under an omitted path, adds a same-null F0 check, and puts a parent-replication precondition first. These fix §9 items 1, 3 and 4.
- **Net:** A strong plan that is faithful to the author's equivalence bet. It would have reached the paper's real headline (SAM is usable where V2/V5 is not) only by accident, through the failure-rate column.

## 4. Question quality (questions.md, three messages)

1. **Scoop and parent's words (a: does Can & Rosseel already compare? b: send the PDF or design table):** A day-one author can answer this ("not sure", "can't attach"). It is a legitimate check and does not hand planning back. It is two questions bundled into one message and yielded little information.
2. **Which bet (A replace / B split / C equivalent):** Answerable at day one, and the best of the three. It turned a vague idea into a falsifiable direction. The embedded "±.01" handed a threshold to the author, who declined it and asked the solver to propose one.
3. **Which decision (A test only / B fit-index cutoffs / C A+B+misspecification):** Answerable at day one, and it does not hand planning back. Option C bundled misspecification with index cutoffs, so choosing A also dropped misspecification, the cheap condition the paper actually ran.

## 5. Skill revision suggestions (all single-paper evidence)

These rules are quoted as they appear in the solver's friction.md. I was not permitted to read the skill files, so each quote is unverified against SKILL.md.

1. **"slow is not a HARM"** (station 1 step 1). Add a HARM slot for an error-prone manual pipeline, where silent misalignment gives a wrong answer. The key counts this as a real wrong-decision harm. The solver had to move HARM onto the naive statistic and rest it on an unverified behavioural assumption. *Single-paper evidence.*
2. **"every qualifier in the top is varied by some leaf"** (step 3). Allow the qualifier to be varied by one cheap robustness leaf at a single level, rather than forcing it to the boundary. Here this pushed measurement misspecification out of the plan, although the paper varied it at the cost of one extra population. *Single-paper evidence.*
3. **"Hidden precondition: replicating the parent"** (glossary). For comparison papers, extend the precondition to "every compared pipeline returns a statistic in the hardest cell". Also forbid kill thresholds that are conditional on OLD being in band, because they cannot trigger when OLD fails. The paper's headline was exactly this failure. *Single-paper evidence.*
4. **"do not build the tree on an unverified OLD"** (Rules). Add an explicit offline fallback: build a draft tree marked not Gate-1 eligible, with named rows to verify. The solver improvised exactly this, and the rule as written forces a conflict with the brief. *Single-paper evidence.*
5. **"Name the template paper now"** and **"Check the target journal publishes this paper type"** (station 1 steps 1 and 6). Give a no-web fallback (for example, "name the venue family and the paper shape; mark it unchecked"), so the step does not stall or get pushed back to an author who cannot supply it. *Single-paper evidence.*
