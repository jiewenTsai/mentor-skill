# Intuition

Intuition is guessing the right hypothesis tree from little information.
It works as prior x evidence. The cards below are the prior: patterns
learned by recovering published papers from their authors' day-one ideas.
The parent, the diff, the citers, the impact estimate and the author's
answers are the evidence. Read this file before the first option set at
phase 1 and again before proposing the top.

A card enters only when seen in two or more papers; the count is in
brackets. Cards are bets, not rules: say the bet as an option and let the
author choose. Each card says when it does not apply.

## How to update (phase 1)

1. **T0, prior.** Write two or three candidate trees (top, sub-claims,
   kill leaf) with probabilities. Shape from venue and means (card 2);
   result direction from cards 3, 7, 8, 11. Neighbour trees, when read,
   are evidence on venue, shape, design arms and the hardest cell; none
   on the kill leaf or on the direction of the result.
2. **Update with stated likelihoods.**
   - Strong evidence: the author's answers on shape, venue, data and
     comparators; a directional hunch or a specific complaint.
   - Neutral: a non-answer (card 9). Do not move.
   - Not evidence: your own objection to the author's noun or verdict.
     It becomes a qualifier or a question, never a reason to drop or
     reverse the noun or its direction. A derivation of the author's own
     quantity is evidence for that sub-claim's form.
   - Citers set the readers, the rule, HARM and venue. They move tree
     probabilities only through a crowded or empty cluster on a
     candidate's top, and never add a sub-claim. Fewer than about five
     real citers is a non-answer.
3. **T1, merge, do not swap.** Keep every sub-claim shared by trees that
   together hold at least half the probability. Where the merged trees
   disagree on a leaf, keep the heavier tree's claim (or the one nearer the
   author's aside, card 17) and state the other as its failure branch;
   never write a middle claim. Import a lighter tree's sub-claim only with
   an author noun. (With merging, the author's answers raised Tree Recovery
   by 18 points in batch 3, against 4 in batch 2.)
4. **Kill leaf.** Start from the shape default (SKILL.md, step 3), then
   apply card 20: if a leaf tests NEW against its reference, that leaf is
   the kill leaf, in the practical cell for a head-to-head with a rival, in
   the hardest cell otherwise. When two trees are close, prefer the
   cheapest test whose outcome changes which tree is on top.
5. **Make it hold (card 19).** Before showing the tree, check it against
   card 19. A plan that impresses but will not survive the data is the
   commonest failure.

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
  mechanism hunch goes to the Discussion, unless NEW is built on it; then
  it is a sub-claim, shown by derivation or an oracle arm.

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
journal carries its usual battery. "Conceptual" means no numeric demo,
but still re-shows evidence the author names. Not for a tutorial: one
worked example; a check of the method is an appendix on it.

## 3. Bet on the boring answer, at the right level [7 papers]

**Notice:** a cheaper method offered as a stand-in for a reference method;
one effect or check estimated on large real data; several proposals
reviewed together.

**Bet:** NEW matches the reference apart from a small price (card 8), and
only NEW computes at scale; or the net or focal effect is small or null.
For a tool or tutorial: equivalent where the incumbent applies; the win is
coverage outside it.

**Not when:**
- the author names a mechanism by which OLD is *biased* (card 7, and only
  for that quantity);
- the alternatives are substantive orderings or mediators (both are
  non-zero and one is larger);
- the foil is "they correlate highly" (card 11).

**Propose:** the boring option next to a "one wins" option.

## 4. When the author names a cost, feasibility is a claim [7 papers]

**Notice:** the author's own words: "slow", "runs out of memory", "no big
inverse", "C++ barrier", "can't measure past age 3 at survey cost"; or an
exact quantity that "explodes" (all patterns, K^m, a big inverse), where
NEW's route to compute it is a sub-claim. A cost you infer yourself gets
no sub-claim and is never the kill leaf.

**Bet:** run time, memory or feasibility at full size is its own sub-claim
with its own table, often a clause in the top ("at a fraction of the run
time"). For instruments, "can be measured at survey cost" is the HARM.

**Propose:** a speed or feasibility sub-claim with a threshold (at least
twice as fast, the gap growing with size; or NEW fits at full N within a
time and memory limit).

## 5. The parent's analysis becomes Study 1 [5 papers]

**Notice:** the author knows the parent, of any type.

**Bet:** the parent's *design* carries over (cells, generator, levels,
nested blocks, model forms, analysis steps, headline metric), not its
results. The parent's system is often one cell of a factorial on its own
features. Redoing one parent table is a check, reported first (glossary:
hidden precondition); it is never a leaf, a sub-claim or a purpose. Do
not redo more of the parent's results unless the author asks.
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

**Propose:** set the range in the reader's practical unit, from the parent
or the reader's decision, before reading the result when possible; a range
set afterwards is logged REREAD and shown beside the usual alternative. No range for resource, software, tutorial or argument papers,
or when the paper decides by a test at N in the thousands.

## 7. The complaint names where NEW wins [3 papers]

**Notice:** a specific complaint about OLD: "bounds act as a prior and pull
the estimates", "inherits an arbitrary scale parameter", "why does the
arrow always go from emotion to social".

**Bet:** NEW, or the non-default ordering, wins on exactly that quantity.
The parameter named in the complaint is the main design factor, varied
widely, and the expert fix of OLD is sensitive to it.

**Not when:** OLD is the author's own (a self-fork): the kept goal is the
top, and the complaint is the kill contrast in a tool or tutorial
(card 14).

**Propose:** this top first. Do not demote it on your own reasoning.

## 8. The top carries a one-signed price [3 papers]

**Notice:** NEW removes a prior or penalty, approximates a reference
method, or is a standard error judged by coverage at the extremes.

**Bet:** the top concedes the price: a larger RMSE; variances a little
more underestimated than the reference but less than the baseline;
undercoverage caused by point-estimate bias.

**Propose:** put the price in the qualifier with its own leaf. Make the
bound one-sided against a reference you have: the author's baseline, else
the Monte Carlo truth. Never add an arm or a price to define it.

## 9. A non-answer is not a null [4 papers]

**Notice:** "no bet", "whatever it shows", "haven't run it", "don't know
yet"; also a citer list with fewer than about five real citers.

**Bet:** the paper still states a verdict, usually the one card 7 or card 3
points to.

**Propose:** do not move the probabilities. Keep the verdict clause of the
top as option (a) with its kill leaf. Log "author will not predict". This
is about the top; a "no bet" on one sub-claim adds none (card 21).

## 10. A tool or resource paper claims it works, not what it finds [2 papers]

**Notice:** "implements it as a package", "on top of X", "one common
format, tools to find and pull", "accuracy is in the methods paper".

**Bet:** the claims are the architecture or standard, breadth, a short
workflow, and demos spanning the classes the author names. No accuracy
study, no head-to-head, no findings clause. Not for new software that fits
a model existing software already fits: there the kill leaf is agreement
with it where both fit (SKILL.md, step 3).

**Propose:** kill leaf = the contrast on the running example (card 14).
The hardest case is a demo when the authors wrote the software.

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

**Propose:** a novelty reading as a pre-gate before Gate 1. Keep building the plan the author described; the kill
leaf still follows the shape.

## 14. A tutorial's kill leaf is its contrast on the running example [3 papers]

**Notice:** a tutorial or tool for an existing method, one running example,
and a claim that users' default is wrong or the incumbent cannot fit it.

**Bet:** the paper ends if the contrast is invisible on that example (the
conditional SEM is flat at the SEM, the slope SD is negligible next to the
mean, NEW disagrees with the incumbent where both fit). Correctness is a
precondition.

**Propose:** kill leaf = default vs NEW, or incumbent vs NEW on the overlap,
on the running example, with a size or decision-change threshold.
The default here is the one NEW replaces. For a habit the author
complains about, card 20 decides whether its harm or NEW is the kill leaf.

## 15. A derived NEW is checked against the truth, not a rival [3 papers]

**Notice:** NEW is a derivation (an SE, a bound, a scale) with no estimand
shared with OLD, or OLD "does not cover" the quantity users report.

**Bet:** sub-claim 1 is the result that holds by construction. The check is
NEW against the Monte Carlo or population truth, not against an OLD arm.
The kill cell is where the model is violated or the approximation least
stable; a grid under the model is a correctness check.

**Propose:** no OLD in the top. Kill leaf in the hardest or misspecified
cell. An n floor or misspecification limit qualifies NEW.

## 16. An argument's kill leaf is its one concrete case [2 papers]

**Notice:** an essay or rebuttal saying something is feasible or critics
were wrong; data "the critics used" or a past fit is mentioned.

**Bet:** the paper shows one case: a small-sample fit that works, or the
critics' data refit with the defended model. A lineage reading almost
surely passes and is a precondition.

**Propose:** kill leaf = that case. Ask: "Have you seen one case where it
worked? On whose data?"

## 17. The aside carries the direction [2 papers]

**Notice:** a neutral pick plus a hedge: "which I think is wrong", "but
moves hit non-contact more".

**Bet:** the aside is the finding. The paper leans that way, and the weaker
side is a "no change" leaf.

**Propose:** keep the leaning tree on top and give the weaker side a
negligible-range leaf. Never average it away.

## 18. A definitional or agenda essay has a history and a criterion [2 papers]

**Notice:** "where does this rule come from", "what counts as X", a default
traced to an old result.

**Bet:** one sub-claim traces the origin (experience, an old theorem, what
later methods did to it); another adds a criterion (curves, not
parameters).

**Propose:** both sub-claims. Ask the author to name the old result.

## 19. A tree that holds is bold only in its kill leaf [6 papers]

**Notice:** your tree reads more impressive than the author's idea:
numbers or "largely" in the top, an arm nobody named, a two-sided band on
a price, an empirical kill where the core is a theorem.

**Bet:** the published tree is more modest and survives the data. In 6 of
10 papers a blind judge preferred the mentor's plan to write but the
paper's plan to hold.

**Propose:** sub-claim 1 holds by construction; numbers live in leaves,
not the top; keep the author's hedges ("partly"); no unnamed arm; the risk
sits in the kill leaf only.

## 20. The kill leaf is NEW doing its own job against a reference [11 papers]

**Notice:** your tree has a leaf where NEW meets a reference (the Monte
Carlo truth, the incumbent software where both fit, the costly
measurement a cheaper one stands in for), but you picked a contrast with a patch, a
default or a structure check as the kill leaf, or called the reference
leaf a "precondition".

**Bet:** the paper ends if NEW fails its own job, not if a rival is close.
In recovered papers the key's test was often already in the tree as
another leaf or a sub-claim.

**Propose:** kill leaf = NEW against its reference. Head-to-head with a
rival: in the practical cell where users would choose, and the hardest cell
is a boundary leaf. Agreement with incumbent software: in the cells both
fit. Against the truth, or a measurement NEW stands in for:
in the hardest cell (the most extreme condition, the smallest n, the
subsample measured both ways).
The contrast with a patch or default is a sub-claim.

**Which job:** read it from the author's complaint (HARM), which a fuzzy
author always has.
- "OLD costs too much" (a lab assay, an expert rating) -> agreement with
  OLD on the subsample measured both ways.
- "OLD does not reach some people" (a scale built for adults, a test
  normed on one region) -> precision and targeting where OLD stops;
  correlation with OLD is a sub-claim.
- "OLD treats X as the wrong kind of thing" (a trait that is really a
  state; a team property scored as each member's opinion) -> the new
  conception holds on its own terms: its structure replicates on a
  holdout, or its mechanism shows up at the right level. If the top says
  "X works through M", the job is the mechanism (X -> M and the indirect
  effect at that level); the total effect and any contrast with OLD are
  sub-claims.
A test the author mentions in passing is not the job.
A complaint about a user habit (users skip a check, report one value as
if certain, assume something is zero, keep a default model) is the HARM.
Whether it is also the job depends on one question to the author: "If the
habit turned out to cost almost nothing, would you still write this
paper?"
- **No** (the cost is the headline), and neither the parent nor the field
  has shown the cost already: the kill leaf is OLD's harm against the truth
  or the correct model, in the conditions users actually meet.
  NEW, any remedy, and a verdict change on the worked example are
  sub-claims. This holds only when the harm is a number that could come out
  small (a bias, an error rate, a share of wrong decisions). When OLD's
  shortcoming holds by construction (it gives no interval, no curve, no
  per-person answer, cannot be run on the case), showing it cannot fail:
  it is HARM context, and the kill leaf stays NEW against its reference.
  The same when the parent or the field has already shown the cost.
- **Yes** (NEW is the point, the cost is the motive): the kill leaf is NEW
  against its reference, the incumbent where both estimate the same
  quantity, else the truth or the full model. The habit's cost is a
  sub-claim, even when nobody has shown it yet.
Before the author answers, guess Yes, unless the idea itself is about the
cost ("what does ignoring X do to the results?"). A hedged "probably part
of the paper" does not switch the branch. Do not ask whether anyone has
shown the cost: authors almost always answer "part of what I want", which
does not separate the branches.
A tutorial follows card 14: its kill leaf is the contrast on the running
example.
Card 20 is for papers whose NEW is a method, measure or model. In a
substantive paper (who drops out, what predicts an outcome, how two
groups differ) there is no reference to beat: the kill leaf is the focal
association in the adjusted model, and a raw gap or a proxy (a parent's
answer, a cited figure) is a sub-claim.

## 21. A hedge stays a hedge [4 papers]

**Notice:** the author answered with "mostly", "partly", "I think",
"not sure", "maybe", or "no bet yet", and your tree turns it into a firm
sub-claim or a numeric threshold ("the effect explains at least half",
"the moderator matters", "the direct path stays").

**Bet:** in empirical papers the hardened hedge is the claim that fails.
In four of four empirical papers where this happened, the threshold or
firm claim was contradicted by the results.

**Propose:** a hedged direction gets a direction-only leaf (sign, or
"non-zero"), no size threshold; a hedge that still names a direction
("not sure, maybe higher") keeps that direction (card 17). "Not sure" or
"no bet" with no direction adds no sub-claim;
it goes to the next-fork list or becomes a descriptive question. Never
add an effect the author did not name (a leftover direct path, an extra
predictor) as a sub-claim.
A hedge sets a leaf's threshold form, never its rank or its presence. An
analysis, arm, demo or comparison the author names with "maybe" or
"probably" stays in the tree as a direction-only or descriptive leaf,
not on the next-fork list, and a hedged comparison the author's
complaint is about can still be the kill leaf (in direction-only form).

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
- Approximate-inference software sells its diagnostics.
- For a log-data outcome, the measurement model is the kill leaf.
- Get the block-by-session map before defining position.
- Survey venue: strata and the sampling frame come first.
- A domestic ed-psych mediation paper carries CMV, controls, CR/AVE and VAF.
- A fix buys convergence, not truth; an oracle arm tests a mechanism.
- Advocacy for an existing method gets a practice-gap leaf.
- No implied moments means no global fit index.
- A self-fork sells a population-free score by anchor linking; two named
  datasets, two leaves.
- A sparse-cell rule; a choice rule tied to the construction.
- Deletion is weight zero; a straw rule is beaten widely, an expert rule
  narrowly.
- A start-general rule; wrong claims are wrong all the way down.
- An asymptotic SE: an n floor qualifies NEW (near promotion).
- Panel group gap: partial, nested blocks, a within-group model;
  forward-looking event items.
