# Module 10: Advanced Statistical and Probabilistic Learning

> New to this topic? Keep the [beginner learning guide](../beginner-learning-guide.md) open as you work through the lessons.

## Why this module matters

A prediction is not always a single number. A planning team may need to know not only the expected number of requests next week, but also how uncertain that estimate is and how often unusually high demand could occur. A medical screening model may need a trustworthy probability, not just a yes-or-no label. Probabilistic learning makes uncertainty part of the model output.

This module builds on **Module 04: Probability and Statistics**, **Module 06: Supervised Learning**, **Module 07: Model Evaluation and Validation** and **Module 09: Ensemble Learning**. We will move from probability distributions and sampling to likelihood, maximum likelihood estimation, Bayesian updating, predictive distributions, calibration and conformal prediction.

## Prerequisites

- Module 04: random variables, distributions, expectation, variance, sampling and Bayes' rule.
- Module 06: regression, classification, training and prediction.
- Module 07: train/validation/test separation, calibration and leakage prevention.
- Module 09: model comparison, ensemble predictions and validation discipline.
- Python, NumPy, pandas, SciPy, Matplotlib and scikit-learn.

If these topics are unfamiliar, revisit the linked modules before proceeding. The lessons define every new term before using it.

## Learning outcomes

By the end of this module, you can:

1. Distinguish a point prediction, a confidence interval, a credible interval and a prediction interval.
2. Explain a likelihood and calculate it for a small Bernoulli example.
3. Estimate model parameters using maximum likelihood and explain its limitations.
4. Update a prior belief with observed data using Bayes' rule.
5. Construct and interpret a posterior predictive distribution.
6. Separate uncertainty due to limited data from uncertainty due to noisy outcomes.
7. Evaluate probability forecasts with calibration, log loss and the Brier score.
8. Construct a split conformal prediction interval and explain its coverage assumptions.
9. Communicate uncertainty without presenting it as certainty or as a causal claim.

## Learning sequence

~~~mermaid
flowchart TD
 A[Probability refresh] --> B[Random variables and distributions]
 B --> C[Likelihood and estimation]
 C --> D[Maximum likelihood]
 D --> E[Bayesian updating]
 E --> F[Posterior predictive reasoning]
 F --> G[Uncertainty decomposition]
 G --> H[Calibration and proper scores]
 H --> I[Conformal prediction]
 I --> J[Decision and communication]
~~~

## Lessons

1. Probability models and random variables
2. Likelihood: how data support parameter values
3. Maximum likelihood estimation
4. Bayesian inference: prior, likelihood and posterior
5. Beta-Binomial updating by hand
6. Posterior predictive distributions
7. Confidence intervals, credible intervals and prediction intervals
8. Uncertainty: aleatoric and epistemic
9. Probability calibration
10. Proper scoring rules: log loss and Brier score
11. Conformal prediction intervals
12. Communicating uncertainty for decisions

## Practical notebooks

- [28. Likelihood and maximum likelihood](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/28_likelihood_and_mle.ipynb)
- [29. Bayesian updating and predictive uncertainty](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/29_bayesian_updating.ipynb)
- [30. Calibration and conformal prediction](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/30_calibration_and_conformal.ipynb)

The notebooks use deterministic synthetic examples. They do not contain private records or make claims about real people or services.

## Assessment and project

Complete the [worked examples](worked-examples.md), [exercises and solutions](exercises-solutions.md), [case study](case-study.md), [assessment](assessment.md) and [portfolio project](project.md). The final project asks you to build and evaluate a probabilistic demand forecast, report uncertainty intervals, check calibration and explain the limits of your evidence.

## Completion criteria

You are ready to continue when you can reproduce the numerical examples, explain what each interval means, evaluate probability forecasts, run all three notebooks from a clean kernel and submit a reproducible uncertainty report.

## Responsible-use note

A probability is conditional on a model, data and assumptions. A narrow interval can be misleading when the model is misspecified or the data do not represent the future. Do not describe a confidence interval as the probability that a fixed parameter lies inside it, do not treat feature associations as causes, and do not hide uncertainty that could change a decision.

## Continue through the course

## Continue through the course

<div class="module-path-nav" markdown>

<div markdown>

<span class="path-label">PREVIOUS MODULE</span>

[Module 09: Ensemble Learning](../module-09/index.md)

</div>

<div markdown>

<span class="path-label">NEXT MODULE</span>

[Module 11: Advanced Optimisation](../curriculum/classical-ml.md#module-11-advanced-optimisation)

</div>

</div>
