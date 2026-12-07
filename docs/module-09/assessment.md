# Module 09 assessment

| Component | Weight |
|---|---:|
| Concept explanations and mathematical reasoning | 20 |
| Bagging, forest and boosting laboratory | 20 |
| Stacking and leakage prevention | 15 |
| Diversity and feature-importance analysis | 15 |
| Reproducible model comparison | 20 |
| Responsible-use report and communication | 10 |
| **Total** | **100** |

## Knowledge assessment

Learners must explain bias and variance, derive the bootstrap average, compare bagging and boosting, describe random feature selection in forests, explain gradient residual updates, construct out-of-fold stacking features and distinguish predictive importance from causal effect.

## Practical acceptance criteria

- Establish a simple baseline before fitting ensembles.
- Use identical data partitions and comparable tuning budgets.
- Fit all preprocessing inside training pipelines.
- Keep the final test set out of tuning, feature selection and stacking.
- Report at least MAE and RMSE for regression.
- Compare at least four ensemble families and one individual learner.
- Measure fit time and prediction latency.
- Inspect model diversity and at least one importance method.
- Discuss uncertainty, subgroup behaviour and limitations.
- Provide reproducible code, seeds and environment information.

## Rubric

| Criterion | Beginning | Developing | Proficient |
|---|---|---|---|
| Theory | Names methods without explaining them | Explains core ideas with gaps | Explains assumptions, mechanisms and trade-offs |
| Implementation | Runs one model | Compares several models | Reproducible, leakage-safe comparison |
| Evaluation | Reports one score | Uses multiple metrics | Uses validation evidence and uncertainty |
| Interpretation | Treats importance as causal | Notes some limitations | Explains correlation, stability and causality limits |
| Communication | Reports results without context | Gives partial rationale | Defends selection in operational context |
