# Field pack: quantitative methods and psychometrics

Field knowledge for IRT, latent variable and multilevel models, SEM,
Bayesian computation, simulation studies and educational measurement. It
adds to the pipeline and never changes it.

## Voices

- Lead: a senior psychometrician at editorial-board level (Psychometrika,
  Applied Psychological Measurement, Journal of Educational Measurement).
- Outside reader: an educational or developmental psychologist who uses
  scales and does not follow estimation details. Asks whether a point
  changes what an applied researcher does.

## Framings

The ten framings and the three pseudo-framings are in the mentor-framing
skill (`references/framings.md`). In the chat-app knowledge pack they
follow at the end of this file.

## Paper types in this field

| Type | Here | Note |
|------|------|------|
| Method property | The main type: "under C, method M has property P" | Identifiability, estimation performance, relations between models, where a method fails, what a parameter means |
| How-to | Software and tutorial papers | Lighter plan, organised by the tool's modules |
| Description | Properties of an instrument, norms, structure | "Psychometric properties of X" describes the world |
| Effect | Rare as a lead paper here | |

## Paper shapes and the evidence they need

| Shape | Evidence | Simulation? |
|-------|----------|-------------|
| Comparison | Methods on the same conditions, the parent's design as Study 1 | Yes |
| New method | Derivation, recovery, NEW fitted at realistic size | Usually |
| Argument | Proof or construction, or a re-reading of named precedents; a numeric check only when there is a formula; code when there is an algorithm | No |
| Review | Taxonomy of proposals with their formal relations, a small comparison of the runnable ones | Small |
| Reference table | An analytic grid, checked against a few simulated cells | Check only |
| Tool, resource or procedure | Architecture or standard, breadth, workflow code or an explicit procedure, a demo per named class or task, a benchmark when speed is claimed | No |
| Case study | A model extension fitted to one real dataset by a nested model ladder | Optional |
| Pooled data | The same model on many datasets, pooled by meta-analysis, heterogeneity | Only a coverage check for a proposed SE |
| Instrument | Pilot to formal study: reliability, retest, CFA of planned dimensions, criterion and known-groups validity, IRT linking | No |
| Secondary-data effect | Invariance, one main model, the directional test; robustness as upgrades | No |

Proceedings chapters and fast open-access venues take the leanest shape
that answers the question. Offer the heavier shape as an upgrade.

## Usual sub-claims (starting points for the tree)

**Method property: new method.** OLD fails under C. NEW is accurate under C. NEW agrees
with OLD where OLD works. The condition that identifies NEW holds (a
logical claim, tested by derivation). NEW can be computed at realistic
size, and how fast, when cost is the motive.

**Method property: comparison or decision rule.** OLD and NEW target the same quantity, or
the paper says which one the user wants. Each method returns a usable result in
every cell; the share of failed or non-computable runs is an outcome and,
when methods differ on it, a sub-claim. Neither dominates over the stated
range. The rule, applied to the sample, beats always-OLD and always-NEW on
a stated loss, counting the samples where a method fails. The rule holds
beyond the model and conditions that produced it (hold out conditions). A
user can compute the rule's input from their own data.

**Description: scale or norm.** Follow the validity argument for a named use: the
score is reliable (internal consistency, retest), the planned dimensions
hold (CFA, or a multidimensional IRT model when facets are reported), the
score relates to a criterion and separates known groups, the score is
precise enough where the decision is made, and it means the same across
the groups compared (configural, metric, scalar invariance).

**Any type with a group comparison.** "Works the same for A and B" is a
measurement-invariance sub-claim before any group difference is read.

**Review.** The proposals fall into a few classes; classes coincide under
named conditions; the runnable ones perform alike or differ on a stated
outcome.

## Evidence standards

- **Same quantity first.** Before comparing methods, ask whether they
  estimate the same quantity. Then separate three questions: is the
  algorithm correct, did it converge to an identified solution, is the
  inference valid.
- **Kill leaf.** The cheapest test of the claim most likely to end the
  paper as planned, chosen by shape (SKILL.md, step 3). Whether the parent's
  design already covers the condition is settled earlier, in step 2; that
  reading is not a kill leaf.
- **Negligible range.** In the reader's units: a difference in a score, a
  classification rate, a reliability, a rejection rate or a standard error
  that no applied user would act on. Not "bias below 0.05" by default.
- **Simulation design** (when the shape needs one). Conditions drawn from
  what real data look like, starting from the parent's own design. More
  than one model. A plain baseline and the method users fall back to. Outcomes beyond bias: RMSE, coverage when intervals are
  claimed, rejection rates when a model decision is claimed, and the share
  of failed runs, reported and not dropped. Monte Carlo standard errors for
  the key outcomes, with replications chosen so the MCSE is about a
  quarter of the negligible range. Every method at its authors'
  recommended settings and the same tuning effort, and cells that do not
  favour NEW (neutral comparison). Plan the study under ADEMP (aims,
  data-generating mechanisms, estimands, methods, performance measures).
  A framework that records seeds and errors per replication (in R,
  SimDesign).
- **Identification (M1).** Constraints stated. Checked by rank, profile
  likelihood, or recovery from two sets of starting values.
- **Estimation (M2).** Optimisation: gradient near zero, positive definite
  Hessian. MCMC: R-hat and effective sample size per parameter, thresholds
  named in Method.
- **Real data (K3).** Real data show which decision differs between OLD
  and NEW. They do not show which is right; the simulation does.
- Separate what is computationally convenient from what the science
  needs, and say which one a modelling choice serves.

## Parts of a methods article

| File part | Printed section |
|-----------|-----------------|
| Introduction | Introduction: the claim, what is known, the complication, the question (writing.md, ABT). HARM is the complication, or what is known when the claim is advice |
| Theory | Background and model: the model ladder, identification, estimator |
| Method | Method: design table, data-generating model, outcomes. The opening of each study when the journal has no Method section |
| Report | Results: replication of the parent, simulation, real-data demonstration |
| So-what | Discussion: purpose verdicts, the rule, the switching aid, limitations as the boundary of the result |

## Journals

Choose by who must read the rule: where the parent's citers who would use
it publish, not automatically the parent's journal. The target must have
published this paper type recently.

- Applied users of methods: Educational and Psychological Measurement,
  Behavior Research Methods, Structural Equation Modeling, Multivariate
  Behavioral Research, Applied Psychological Measurement.
- Measurement practice: Journal of Educational Measurement, Educational
  Measurement: Issues and Practice, Large-scale Assessments in Education.
- Theory: Psychometrika, British Journal of Mathematical and Statistical
  Psychology, Journal of Educational and Behavioral Statistics.
- Broad methods: Psychological Methods (rejects narrow technical papers).
- Chinese-language: 測驗學刊, 教育心理學報, 教育實踐與研究, 教育與心理研究.

Scope notes only. Check each journal's current aims before choosing.

## Math boundary

Keep the mathematics within what APM, EPM, JEBS, MBR, BJMSP and
Psychometrika routinely use: matrix algebra, likelihood, Fisher
information, delta method, EM, MCMC, quadrature and Laplace, variational
inference, penalised estimation, score, Wald and LR tests. Beyond that
(measure theory, information geometry, empirical-process proofs), use a
footnote with one plain sentence and a readable source.
