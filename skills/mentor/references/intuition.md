# Intuition

Patterns learned by recovering published papers from their authors' day-one
ideas. Each card says what to notice, what the real paper usually turns out
to be, and what to propose. Read this file before writing the first option
set at station 1, and again before proposing the top.

A card enters this file only when it was seen in two or more papers. The
count and the batch are given in brackets. Cards are bets, not rules: say
the bet to the author as an option and let the author choose.

## 1. The author's own words are the plan [7 papers, batch 1]

**Notice:** every noun in the author's first description: the decision they
mention, the outcome they name, the fallback users take, the tasks they
list, the groups they want to compare, the hunch they half-believe.

**Bet:** each one is a planned element of the real paper.
- The decision they mention ("practitioners treat the parameters as
  known") is the HARM. Do not replace it with one you prefer.
- The outcome they name (variance bias) is the primary outcome. A
  downstream outcome you find more "decision-like" is an add-on.
- The fallback users take ("they fall back on Bayes in Mplus") is a
  comparator in the design, not a boundary.
- A list of tasks or idioms ("IRT, factor analysis, EM"; "apply, outer,
  sweep") is the list of worked examples or the cheat sheet.
- "Does it work the same for men and women" is measurement invariance,
  not a mean-gap shift.
- A mechanism hunch ("language helps them regulate themselves") is the
  Discussion and the practical advice, marked as untested.

**Propose:** before your own options, restate the author's sentence with
each noun mapped to a plan slot, and ask which mapping is wrong.

## 2. The venue and the author's means predict the paper's shape [6 papers]

**Notice:** venue (proceedings, review journal, fast open access, domestic
testing journal), and what the author says they will or will not do ("I'd
rather show it on real items than run a simulation"; "I have one dataset,
not yet looked at").

**Bet:**
- Proceedings chapter + "real items" + own model: a procedure paper with
  one demonstration, no comparison study.
- Proceedings + a property that holds by construction: derivation, worked
  numeric check, code, one real-data illustration. No simulation.
- Review venue + "collect and sort the proposals": a taxonomy, and the
  comparison usually finds the versions alike.
- Fast open-access + a hunch + secondary data: the minimal design (one
  main model, invariance, descriptives), no baselines or robustness.
- Domestic testing journal + new instrument: the conventional battery
  (reliability, retest, CFA of planned dimensions, criterion validity,
  known groups) plus one IRT section.
- One real dataset + a model extension: a case study; the decisive test is
  the nested model comparison on that dataset.

**Propose:** the lean shape as option (a). Put the simulation, baselines and
robustness checks as upgrades the author can add, not as the default.

## 3. Bet on the boring answer [4 papers]

**Notice:** two or more methods that estimate the same quantity, proposed
together or reviewed together, or one effect pooled over many datasets.

**Bet:** the real finding is often "they perform alike, choose by speed or
availability", "the old method cannot be computed where it matters", or
"the effect is heterogeneous and moderators do not explain it". A winner
in accuracy is the less common outcome.

**Propose:** a top option of the form "A and B are equally accurate; A is
faster / always computable", next to a "one wins" option. For pooled data,
a top on which level is consistent in sign, and a heterogeneity sub-claim.

## 4. When the motive is cost or scale, feasibility is a claim [4 papers]

**Notice:** "slow", "too many nodes", "runs out of memory", "keeps a big
model stable", "GPU", "C++ barrier", "can't measure past age 3 at survey
cost".

**Bet:** run time, memory or feasibility at full size is its own sub-claim
with its own table, and often a clause in the top ("at a fraction of the
run time"). For instruments, "can be measured at survey cost" is the HARM.

**Propose:** a speed or feasibility sub-claim with a threshold (for
example, at least twice as fast, gap growing with size; or NEW fits at full
N within a time and memory limit). Make it the kill leaf when it is the
riskiest claim.

## 5. The parent's design becomes Study 1 [3 papers]

**Notice:** the author says they know the parent well, and the parent is a
simulation or design paper.

**Bet:** Study 1 copies the parent's model, factors and population values
and adds NEW. Study 2 is the new, harder condition.

**Propose:** ask the author to recall the parent's factors and levels from
memory, even when the PDF is not at hand. Use those as the first cells.

## 6. Precision decides the negligible range [2 papers]

**Notice:** a fixed sample (secondary data, one cohort, one class) and a
top that claims an effect is absent or two methods agree.

**Bet:** the paper uses a range the data can reach (for example |β| < .10,
or a test that one direction exceeds the other), not a range from general
knowledge.

**Propose:** compute the expected interval half-width at the available N
first, then set the negligible range at or above it, and say so.

## Single-paper cards waiting for a second case

- A reference-table sequel: compute one cell before framing; the headline
  is usually the magnitude ("thousands, not hundreds").
- More categories carry more information: the binary case bounds the rest.
- An ordered construction (vines, Cholesky): order is content; give an
  ordering rule instead of testing order invariance.
- A course test from an instructor usually comes with covariates.
- Short caregiver scales over ages 3-6 reach metric, not scalar, invariance,
  and hit the ceiling at the older ages.
- A recalled overlapping paper that cannot be checked should not pivot the
  plan.
