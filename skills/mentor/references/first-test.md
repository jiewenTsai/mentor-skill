# What to show, which test first

| Type | Must show | Deciding test |
|---|---|---|
| Comparison, decision rule | Neither wins everywhere; the rule beats always-OLD and always-NEW on a stated loss, failed runs counted, held-out conditions too, with input users have | NEW against the expert's OLD in the practical cell, not the hardest |
| New method | OLD fails under C; NEW is identified, accurate, agrees with OLD where OLD works, runs at realistic size | Against the truth in the hardest or misspecified cell; scalable: at full size; a fix: in the cell that breaks |
| Tool, procedure | It works: architecture, breadth, workflow, a demo per class named, speed; no accuracy study, head-to-head or findings in the claim | The contrast on the running example, or agreement with software that fits the model |
| Tutorial | One worked example; checks in an appendix | Default against NEW on it: a size, or a changed decision |
| Argument | A proof, or precedents reread; numbers only for a formula. A rule's origin: one claim traces it, one gives a criterion; ask for the old result | The weakest step |
| Review | Classes of proposals, when they coincide | A small comparison of the runnable ones; bet they perform alike |
| Reference table | An analytic grid, some cells simulated | One cell, before framing; its size is the headline |
| Case study | A model extension on one real dataset, nested models | The nested comparison |
| Secondary-data effect | Invariance, one main model, a directional test | The adjusted effect in the full model, not a raw gap |
| Pooled data | One model on many datasets, meta-analysis, heterogeneity | The least certain |
| Instrument, norms | For a named use: reliability, retest, dimensions (CFA; MIRT for facets), criterion, known groups, precision at the decision | The least certain |

"Works the same for A and B" is measurement invariance, tested before group differences.

## Choosing it

- What will almost surely pass cannot decide. Compare a derived result with the truth, not another method.
- The complaint is a user habit: ask "If it cost almost nothing, would you still write this paper?" If no, and the cost is unshown, perhaps small, OLD's harm where users meet it decides. Else, or until they answer, NEW against its reference; the cost supports.
- The parent's design carries over (cells, generator, model steps, headline measure, which often decides), not its results: its simulation is Study 1, the new condition Study 2; two-stage checks become nested models.

## When X, then Y

- Proceedings: own model on real items, one procedure, one demo; if true by construction: derivation, numeric check, code, illustration.
- Fast open access, a hunch, secondary data, proceedings, software: offer the smallest design first; only here.
- Methods or domestic journal: its usual battery (instrument: add IRT; mediation: CMV, controls, CR/AVE, VAF).
- "Conceptual": no numeric demo, but show the evidence they name.
- A cheap stand-in for a reference, or one effect in large data: bet on "the same at a small price", or null, beside "one wins", unless they say why OLD is biased or two mechanisms compete. A tool: equal where the old one applies, a gain where it does not.
- A precise complaint about OLD: bet that NEW wins on that quantity; the parameter they name is the main factor, varied widely. Never demote it. But if OLD is the author's own method, the main claim is the goal it shares with NEW, and the complaint is the deciding test.
- NEW drops a prior, approximates, or is an SE judged at the extremes: concede the price (RMSE, coverage) in the main claim, tested one-sided against the author's baseline, else the truth. Add no arm.
- "They correlate above .9", or a net effect near zero: show how far persons move.
- "Mostly", "maybe": keep it, test the sign only; it may still decide. "Not sure": describe only, or the next paper. Add no effect they did not name.
- Your plan outshines their idea: first claim true by construction, no number in the main one, risk only in the deciding test.
- Course test: ask for covariates. Short child scale: metric, not scalar, invariance; a ceiling at older ages.
- New outcome: its measurement model comes first; from log data, it decides. Position effects: first the block-by-session map. Survey data: first strata and sampling frame.
- Group gap in a panel: partial, nested blocks, a within-group model.
- Ordered construction (vines, Cholesky): give an ordering rule.
- Ad hoc or asymptotic SE: a small coverage simulation, minimum n.
- Revived estimator: claim identification. Approximate inference: feature the diagnostics. No implied moments: no global fit index.
- A fix for non-convergence buys convergence, not truth; an arm with the true values tests why it works.

## Designing it

- Ask separately: do the methods estimate one thing, is the algorithm right, did it converge, does the inference hold, does a choice serve convenience or science?
- Simulation, if needed: ADEMP; conditions from real data and the parent; several models; a plain baseline and what users fall back on; each method at its authors' settings, equally tuned; cells not favouring NEW.
- Beyond bias: RMSE, coverage, rejection rates; Monte Carlo error a quarter of the negligible range.
- Check identification (rank, profile likelihood, two starts); state convergence criteria.
- Real data show which decision differs, not which method is right.
