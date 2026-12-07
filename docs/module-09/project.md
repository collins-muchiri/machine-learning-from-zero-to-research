# Module 09 portfolio project: ensemble model selection

## Objective

Deliver a reproducible report that answers whether an ensemble offers a meaningful benefit over a transparent baseline for a defined prediction task.

## Required deliverables

1. Problem statement, target definition, prediction time and intended users.
2. Data dictionary and provenance note for synthetic data.
3. Exploratory analysis and leakage audit.
4. Linear and single-tree baselines.
5. Bagging, random forest, Extra Trees, boosting and stacking comparisons.
6. Cross-validation results on training data and one final test evaluation.
7. Diversity analysis using prediction or residual correlations.
8. Permutation importance with interpretation limits.
9. Runtime, latency and model-size comparison.
10. Model-selection memo and limitations.

## Required experiments

- Compare random forest max_features settings.
- Compare shallow and deeper trees.
- Compare boosting learning rates and estimator counts.
- Compare a stack with its strongest base model.
- Test stability across at least five random seeds or folds.
- Inspect residuals and high-error cases.

## Completion criteria

The project passes when another learner can reproduce the results from a clean environment, all test-set use is disclosed, model selection is justified by more than one score, and the report does not make causal claims from feature importance.

## Suggested report structure

Executive summary; problem and data; methods and assumptions; validation design; results; diversity and interpretation; operational trade-offs; limitations; recommendation; reproducibility appendix.
