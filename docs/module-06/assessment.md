# Module 06 assessment

## Assessment structure

| Component | Points |
|---|---:|
| Concepts and mathematical reasoning | 15 |
| Regression methods and interpretation | 20 |
| Classification methods and probability reasoning | 20 |
| Comparative modelling notebooks | 15 |
| Integrated capstone and reproducibility | 25 |
| Communication and responsible-use reflection | 5 |
| **Total** | **100** |

Suggested completion threshold: 70/100, with all capstone acceptance criteria satisfied.

## Knowledge assessment

1. Define supervised learning and distinguish regression from classification.
2. Explain empirical risk minimisation and generalisation.
3. Derive the least squares objective and interpret a residual.
4. Compare ridge, lasso and elastic net.
5. Explain the logistic function and log odds.
6. Explain how KNN selects neighbours and why scaling matters.
7. State the Naive Bayes conditional independence assumption.
8. Explain Gini impurity or entropy for a decision tree.
9. Explain support vectors, margin, C and gamma.
10. Describe a GLM and the log link in Poisson regression.
11. Distinguish probability calibration from threshold-based decisions.
12. Explain why an introductory holdout comparison is not a complete validation strategy.

## Practical assessment

Submit:
- Executed notebooks 16–18.
- A regression model comparison with baseline.
- A classification model comparison with baseline.
- Residual or error inspection.
- Probability and threshold experiment.
- Reproducible model pipelines.
- A concise model report with assumptions, limitations and intended use.

## Capstone rubric

| Criterion | Points | Full-credit evidence |
|---|---:|---|
| Problem and target definition | 3 | Correct task, grain, target and predictors |
| Regression modelling | 5 | Baseline and alternative regressors with interpretation |
| Classification modelling | 5 | Baseline and alternative classifiers with probability reasoning |
| Model comparison and diagnostics | 4 | Metrics, residual/error inspection and cautious interpretation |
| Reproducibility | 4 | Fixed split, reproducible code and successful notebook execution |
| Responsible-use documentation | 4 | Clear limitations, intended use and no unsupported causal claims |
| **Total** | **25** | |

## Performance levels

- **Excellent (85–100):** Correct mathematics, justified model choices, reproducible experiments and critical interpretation.
- **Competent (70–84):** Working regression and classification models with suitable explanations and documented limitations.
- **Developing (50–69):** Models run but reasoning, interpretation or reproducibility is incomplete.
- **Incomplete (below 50):** Major issues in target definition, implementation correctness or responsible interpretation.

## Marking principles

- Reward clear assumptions and correct reasoning, not just high scores.
- Penalise use of identifiers or unavailable information as predictors.
- Require scaling to be applied through training-fitted transformations for distance and margin-based models.
- Do not reward repeated tuning against the final test data.
- Require probability estimates and decision thresholds to be distinguished.
- Do not accept causal claims based only on fitted coefficients or predictive importance.
