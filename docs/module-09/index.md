# Module 09: Ensemble Learning

## Why this module matters

> New to machine learning? Use the [Beginner learning guide](../beginner-learning-guide.md) alongside these lessons.

A single model is one way of looking at a problem. An **ensemble** combines predictions from several models so that the combined decision can be more accurate, stable or robust than an individual model. Ensembles are widely used for tabular prediction, but they are not automatically better: they can cost more to train and serve, be harder to explain, and still fail when their component models make similar errors.

This module teaches the ideas from first principles. You will build a simple baseline, compare individual learners with ensembles, inspect diversity, evaluate feature importance and make a justified model choice.

## Prerequisites

- Module 06: supervised learning, decision trees, regression and classification.
- Module 07: train/validation/test separation, cross-validation, metrics, leakage and calibration.
- Module 03: functions, derivatives and optimisation at an introductory level.
- Python, pandas, NumPy, scikit-learn and plotting from Modules 01 and 05.

If these ideas are unfamiliar, revisit the [beginner learning guide](../beginner-learning-guide.md) and the linked prerequisite lessons before continuing.

## Learning outcomes

By the end, you should be able to explain bias, variance, irreducible noise, bootstrap sampling, bagging, random forests, Extra Trees, boosting, stacking, out-of-fold predictions, feature importance, model diversity and the trade-offs involved in ensemble selection.

## Learning sequence

~~~mermaid
flowchart TD
 A[One model: baseline] --> B[Bias and variance]
 B --> C[Bootstrap samples]
 C --> D[Bagging and random forests]
 D --> E[Boosting: sequential learning]
 E --> F[Stacking: combine model families]
 F --> G[Importance and diversity]
 G --> H[Leakage-safe comparison]
 H --> I[Select, explain and document]
~~~

Four weeks, approximately 40–48 hours. The sequence contains 12 lessons, three executable notebooks, worked examples, exercises with solutions, a case study, assessment and a portfolio capstone.

| Week | Focus | Evidence |
|---|---|---|
| 1 | Bias-variance, bootstrap, bagging | Explain and simulate variance reduction |
| 2 | Random forests, Extra Trees, feature importance | Compare tree ensembles and inspect importance |
| 3 | Boosting and stacking | Fit sequential and meta-learning ensembles safely |
| 4 | Diversity, comparison and responsible selection | Reproducible model-selection report |

## Practical notebooks

- [25. Bagging and random forests](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/25_bagging_random_forests.ipynb)
- [26. Boosting and stacking](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/26_boosting_stacking.ipynb)
- [27. Ensemble capstone and interpretation](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/27_ensemble_capstone.ipynb)

## Assessment and capstone

The capstone uses a deterministic synthetic dataset. You will compare a simple linear baseline, a single decision tree, bagging, random forest, Extra Trees, gradient boosting and a stacked model. Use a fixed holdout test set only once for final comparison, cross-validation on training data for model selection, and permutation importance on held-out data for interpretation.

See [lessons](lessons.md), [worked examples](worked-examples.md), [exercises and solutions](exercises-solutions.md), [case study](case-study.md), [assessment](assessment.md) and [project brief](project.md).

## Responsible-use note

Feature importance is not causality. Ensemble predictions can encode historical bias, reflect data leakage or become unstable under distribution shift. Never interpret a high feature-importance score as proof that changing that feature will change the outcome. Document intended use, limitations, subgroup performance and operational costs.


## Continue through the course

<div class="module-path-nav" markdown>

<div markdown>

<span class="path-label">PREVIOUS MODULE</span>

[Module 08: Unsupervised Learning](../module-08/index.md)

</div>

<div markdown>

<span class="path-label">NEXT DEVELOPMENT STAGE</span>

[Module 10: Advanced Statistical and Probabilistic Learning](../curriculum/classical-ml.md#module-10-advanced-statistical-and-probabilistic-learning)

</div>

</div>
