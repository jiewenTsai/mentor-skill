# Information pack (L2)

**Field:** psychometrics / structural equation modeling, evaluation of
structural model fit.

**Parent paper:** Zhang, X., & Wu, H. (2024). Investigating structural model
fit evaluation. *Structural Equation Modeling: A Multidisciplinary Journal,
31*(5), 863–881.

**Diff**

- **TASK:** Test the fit of the structural part of an SEM in two stages
  (fit the measurement model first, then the structural model), producing a
  χ² statistic that can be used to build structural fit indices.
- **OLD:** Zhang and Wu's post-hoc corrections (their V2 and V5) rescale the
  naive "pseudo-χ²" obtained by fitting a path model to the factor covariance
  matrix estimated by a CFA, using the CFA's information matrices.
- **NEW:** The adjusted test from local structural-after-measurement (SAM;
  Rosseel & Loh, 2024; adjusted test by Can & Rosseel, 2025, in
  lavaan::sam()), which builds the Stage-2 input from the observed covariances
  and Stage-1 measurement parameters, compared head-to-head with V2/V5.
- **HARM:** The naive pseudo-χ² ignores Stage-1 uncertainty, so it rejects
  correct structural models too often, worst with low reliability and small
  samples. Users have no comparison telling them which correction to trust,
  and the V2/V5 route is a manual multi-model computation that is easy to get
  wrong.
