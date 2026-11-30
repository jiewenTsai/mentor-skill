# Intuition

Intuition is guessing the right hypothesis tree from little information.
It works as prior x evidence. The cards below are the prior: patterns
learned by recovering published papers from their authors' day-one ideas.
The parent, the diff, the citers, the impact estimate and the author's
answers are the evidence. Read this file before the first option set at
station 1 and again before proposing the top.

A card enters only when seen in two or more papers; the count is in
brackets. Cards are bets, not rules: say the bet as an option and let the
author choose. Each card says when it does not apply.

## How to update (station 1)

1. **T0, prior.** Write two or three candidate trees (top, sub-claims,
   kill leaf) with probabilities. Shape from venue and means (card 2);
   result direction from cards 3, 7, 8, 11.
2. **Update with stated likelihoods.**
   - Strong evidence: the author's answers on shape, venue, data and
     comparators; a directional hunch or a specific complaint.
   - Neutral: a non-answer (card 9). Do not move.
   - Not evidence: your own technical objection. It becomes a qualifier
     on the tree, never a reason to drop the author's noun.
3. **T1, merge, do not swap.** Keep every sub-claim shared by trees that
   together hold at least half the probability. Swapping to a new tree lost
   the real tree more often than merging.
4. **Kill leaf.** Start from the shape default (SKILL.md, step 3). When two
   trees are close, prefer the cheapest test whose outcome changes which
   tree is on top.

Generating the right tree was rarely the problem (the real top was among
the candidates in 8 of 10 papers). Ranking and updating lost the points.

## 1. The author's own words are the plan [17 papers]

**Notice:** every noun in the first description and in the answers: the
decision, the outcome, the fallback, the tasks, sub-fields, model classes,
the precedents named, the hunch.

**Bet:** each one is a planned element.
- The decision is the HARM. The outcome named, or the object the diff is
  about, is the primary outcome.
- A fallback that estimates the same quantity is a comparator. A fallback
  that is a different model or a cruder check ("squash the ratings", "look
  at demographics", "go back to ML") is HARM context, not a design arm.
- A list of tasks, sub-fields, model classes or precedents is the list of
  demos.
- "Does it work the same for A and B" is measurement invariance, not a
  mean-gap shift.
- A hunch that questions a default ("why always A to B?") is the bet. A
  mechanism hunch goes to the Discussion.

**Propose:** map each noun to a slot and show the mapping. When your
technical reasoning argues against a noun, offer it as a qualifier, not a
replacement.

## 2. The venue and the author's means predict the shape [11 papers]

**Notice:** the venue and what the author will or will not do ("real items,
no simulation", "one dataset, not yet looked at", "accuracy is in the
methods paper").

**Bet:**
- Proceedings + real items + own model: a procedure paper with one demo.
- Proceedings + a property that holds by construction: derivation,
  numeric check, code, one illustration.
- Review venue + "collect and sort the proposals": a taxonomy; the
  runnable versions usually perform alike.
- Fast open access + a hunch + secondary data: the minimal design.
- Domestic testing journal + new instrument: the conventional battery plus
  one IRT section.
- Software journal: a tool paper (card 10).
- One real dataset + a model extension: a case study decided by a nested
  model comparison on that dataset.

**Propose:** the lean shape as option (a) only for proceedings, fast open
access and software papers. A methods journal or a substantive domestic
journal carries its usual battery. "Conceptual" means no numeric demo.

## 3. Bet on the boring answer, at the right level [7 papers]

**Notice:** a cheaper method offered as a stand-in for a reference method;
one effect or check estimated on large real data; several proposals
reviewed together.

**Bet:** NEW matches the reference apart from a small price (card 8), and
only NEW computes at scale; or the net or focal effect is small or null.

**Not when:**
- the author names a mechanism by which OLD is biased (card 7);
- the alternatives are substantive orderings or mediators (both are
  non-zero and one is larger);
- the foil is "they correlate highly" (card 11);
- the paper is a tool or resource paper (card 10).

**Propose:** the boring option next to a "one wins" option.

## 4. When the author names a cost, feasibility is a claim [7 papers]

**Notice:** the author's own words: "slow", "runs out of memory", "no big
inverse", "C++ barrier", "can't measure past age 3 at survey cost". A cost
you infer yourself gets no sub-claim and is never the kill leaf.

**Bet:** run time, memory or feasibility at full size is its own sub-claim
with its own table, often a clause in the top ("at a fraction of the run
time"). For instruments, "can be measured at survey cost" is the HARM.

**Propose:** a speed or feasibility sub-claim with a threshold (at least
twice as fast, the gap growing with size; or NEW fits at full N within a
time and memory limit).

## 5. The parent's analysis becomes Study 1 [5 papers]

**Notice:** the author knows the parent, of any type.

**Bet:** the parent's design, analysis steps and headline metric carry
over.
- Simulation cells become Study 1; the new condition is Study 2.
- A two-stage check becomes nested models (background first, then the
  focal variables).
- A MIMIC or invariance sequence becomes the stages.
- The parent's headline quantity (rank change, coverage) becomes the
  primary outcome and often the kill leaf.

**Propose:** ask the author to recall the parent's steps and headline
metric in one line, even without the PDF.

## 6. Precision sets the floor, the reader sets the range [3 papers]

**Notice:** a top that claims absence or agreement.

**Bet:** at small N the range is no narrower than the interval the sample
can reach. At N in the thousands everything is detectable, and the paper
calls a difference small or large in the reader's unit.

**Propose:** set the range in the reader's practical unit before the data
are seen. No range for resource, software or conceptual papers.

## 7. The complaint names where NEW wins [3 papers]

**Notice:** a specific complaint about OLD: "bounds act as a prior and pull
the estimates", "inherits an arbitrary scale parameter", "why does the
arrow always go from emotion to social".

**Bet:** NEW, or the non-default ordering, wins on exactly that quantity.
The parameter named in the complaint is the main design factor, varied
widely, and the expert fix of OLD is sensitive to it.

**Propose:** this top first. Do not demote it on your own reasoning.

## 8. The top carries a one-signed price [3 papers]

**Notice:** NEW removes a prior or penalty, approximates a reference
method, or is a standard error judged by coverage at the extremes.

**Bet:** the top concedes the price: a larger RMSE; variances a little
more underestimated than the reference but less than the baseline;
undercoverage caused by point-estimate bias.

**Propose:** put the price in the qualifier with its own leaf. Make the
kill bound one-sided (NEW lies between the reference and the baseline),
not a ± band.

## 9. A non-answer is not a null [4 papers]

**Notice:** "no bet", "whatever it shows", "haven't run it", "don't know
yet".

**Bet:** the paper still states a verdict, usually the one card 7 or card 3
points to.

**Propose:** do not move the probabilities. Keep the verdict clause as
option (a) with its kill leaf. Log "author will not predict".

## 10. A tool or resource paper claims it works, not what it finds [2 papers]

**Notice:** "implements it as a package", "on top of X", "one common
format, tools to find and pull", "accuracy is in the methods paper".

**Bet:** the claims are the architecture or standard, breadth, a short
workflow, and demos spanning the classes the author names. No accuracy
study, no head-to-head, no findings clause.

**Propose:** kill leaf = the hardest claimed case, end to end.

## 11. A reassuring aggregate hides local movement [2 papers]

**Notice:** a sensitivity or counterbalanced-order question where the prior
says "they correlate above .9" or the net effect is near zero.

**Bet:** the paper reports both: "despite high correlations, large per-unit
movement"; "net small, local large and opposite".

**Propose:** that top, with a leaf that sets the aggregate and the per-unit
quantity side by side.

## 12. More categories carry more information [2 papers]

**Notice:** the parent is binary and NEW is ordinal or polytomous.

**Bet:** the number of categories is a factor, and the binary case bounds
the rest.

**Propose:** a K factor (2, 3, 5).

## 13. A recalled overlapping paper does not pivot the plan [7 papers]

**Notice:** a close paper you recall but cannot check.

**Bet:** it is a neighbour or a dependency, or the target itself.

**Propose:** a novelty reading as a pre-gate before Gate 1. Keep building
the plan the author described; the kill leaf still follows the shape.

## Waiting for a second case

- A reference-table sequel: compute one cell before framing; the headline
  is usually the magnitude.
- An ordered construction (vines, Cholesky): order is content; give an
  ordering rule instead of testing order invariance.
- A course test from an instructor usually comes with covariates.
- Short caregiver scales over ages 3–6 reach metric, not scalar,
  invariance, and hit the ceiling at older ages (2 minor hits).
- An ad hoc SE in a real-data paper gets a small coverage simulation.
- A revived estimator needs an identification sub-claim.
- "No big inverse" means SE timing is a scaling claim.
- Approximate-inference software sells its diagnostics.
- For a log-data outcome, the measurement model is the kill leaf.
- Get the block-by-session map before defining position.
- Survey venue: strata and the sampling frame come first.
- A domestic ed-psych mediation paper carries CMV, controls, CR/AVE and VAF.
- A definitional fork adds a criterion, has a history sub-claim and comes
  before the rival framework.
