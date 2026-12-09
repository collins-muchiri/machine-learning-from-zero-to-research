# Module 13: Causal Machine Learning

> **Teaching status:** In review. This branch contains the complete teaching package. It is not part of the published course until review, CI, notebook execution, strict site build, responsive checks and deployment have passed.

## Module at a glance

| Item | Description |
|---|---|
| Curriculum stage | Stage 2: Classical machine learning |
| Prerequisites | Modules 04, 06, 07, 10 and 12; probability, regression and evaluation |
| Duration | Four weeks, approximately 40–48 hours |
| Lessons | 12 |
| Practical notebooks | 3, numbered 37–39 |
| Main tools | Python, NumPy, pandas, scikit-learn and Matplotlib |
| Capstone | Evaluate a programme or policy using a defensible causal design |

## Why this module matters

Prediction asks what outcomes are likely for people or systems with observed characteristics. Causal inference asks a different question: what would change under an intervention compared with a specified alternative? A model can predict accurately while giving a misleading answer about what would happen if a policy, service or treatment were changed.

The module develops a disciplined workflow: define the intervention and outcome, specify the target estimand, draw a causal model, state identification assumptions, select a design, estimate effects, diagnose support and sensitivity, and communicate the limits of the evidence. Statistical adjustment cannot repair an ill-defined question or guarantee that unmeasured confounding is absent.

## Learning outcomes

By the end of this module, learners should be able to:

1. Distinguish prediction, association and causal effects.
2. Define potential outcomes, the average treatment effect (ATE), the average treatment effect on the treated (ATT) and conditional average treatment effects (CATE).
3. Draw and interpret directed acyclic graphs (DAGs), including confounders, mediators, colliders and selection mechanisms.
4. State consistency, exchangeability, positivity and no-interference assumptions and explain their practical meaning.
5. Explain why randomisation supports causal identification and why implementation failures still matter.
6. Estimate treatment propensity, construct inverse-probability weights and examine overlap and covariate balance.
7. Explain outcome regression, inverse-probability weighting and augmented inverse-probability weighting.
8. Describe instrumental-variable, difference-in-differences and regression-discontinuity designs with their identifying assumptions.
9. Distinguish average effects from heterogeneous treatment effects without treating subgroup noise as discovery.
10. Use sensitivity analysis, falsification checks and design-based reasoning to challenge causal conclusions.
11. Produce reproducible code and a transparent causal-analysis report.
12. Communicate what the analysis does and does not establish to decision-makers.

## Prerequisite readiness

You should be able to fit and interpret a regression model, distinguish a training/test split from a randomised study, calculate conditional probabilities and means, and use NumPy arrays and scikit-learn estimators. Review Modules 04, 06, 07 and 10 before starting. Module 12 is useful for data availability, missingness and leakage discipline.

## Learning pathway

1. Prediction versus causal inference.
2. Potential outcomes, estimands and counterfactuals.
3. Causal graphs and adjustment logic.
4. Confounding, selection and collider bias.
5. Randomised experiments and target-trial thinking.
6. Propensity scores, matching and weighting.
7. Outcome regression and doubly robust estimation.
8. Instrumental variables.
9. Difference-in-differences.
10. Regression discontinuity.
11. Heterogeneous effects, sensitivity and robustness.
12. Reporting, ethics and decision communication.

## Practical notebooks

| Notebook | Focus | Lessons |
|---|---|---|
| [37: Potential outcomes and confounding](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/37_potential_outcomes_and_confounding.ipynb) | Simulate confounding, reveal potential outcomes and compare assignment designs | 1–5 |
| [38: Propensity scores and doubly robust estimation](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/38_propensity_scores_and_doubly_robust_estimation.ipynb) | Estimate propensities, inspect overlap, calculate IPW and cross-fitted AIPW | 6–7, 11 |
| [39: Quasi-experimental designs](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/39_quasi_experimental_designs.ipynb) | Work through IV, difference-in-differences and regression discontinuity | 8–10 |

## Reusable Python package

The tested package in the source tree provides synthetic confounded data with known truth; difference-in-means, propensity, normalised IPW and AIPW estimators; cross-fitted nuisance estimation; overlap, effective-sample-size and balance diagnostics; and transparent Wald IV, two-period DiD and local-linear sharp RD contrasts.

These functions calculate estimators and diagnostics. They do not verify causal assumptions, select covariates automatically or certify that an observational estimate is causal. Read the function docstrings before use.

## Assessment overview

| Component | Weight |
|---|---:|
| Causal questions, estimands and diagrams | 15% |
| Potential outcomes and randomised design | 15% |
| Propensity, weighting and balance laboratory | 15% |
| Quasi-experimental design comparison | 15% |
| Sensitivity, limitations and ethics | 10% |
| Reproducible capstone | 25% |
| Communication and reflection | 5% |
| **Total** | **100%** |

Proposed pass mark: 70%. See [Assessment](assessment.md).

## Module resources

- [Twelve lesson guides](lessons.md)
- [Worked examples](worked-examples.md)
- [Exercises and worked solutions](exercises-solutions.md)
- [Applied case study](case-study.md)
- [Assessment and marking rubric](assessment.md)
- [Causal analysis capstone](project.md)
- [References and source map](references.md)

## Completion criteria

Complete all twelve lessons, attempt the exercises and knowledge checks, execute all three notebooks from clean kernels, pass the module assessment and submit a reproducible causal-analysis dossier. The dossier must define a target estimand, show the causal diagram, justify identification assumptions and design, report overlap and balance where relevant, include sensitivity or falsification checks, and state the limits of any causal claim.

## Continue through the course

[Previous: Module 12, Feature Engineering and Representation Learning](../module-12/index.md)

[Next: Module 14, Neural Network Foundations](../module-14/index.md)
