# Module 09 case study: forecasting synthetic service demand

## Scenario

A fictional network of service sites wants to forecast next month's request volume using historical monthly indicators. The data are synthetic and contain no real people or organisations. The task is to compare models, not to allocate resources automatically.

## Analytical question

Can a nonlinear ensemble improve held-out demand prediction enough to justify its additional complexity and operating cost compared with a transparent linear baseline?

## Data and target

Each row represents a synthetic site-month. Features include recent request counts, outreach sessions, staffing capacity, travel burden, prior-month demand and seasonal indicators. The target is a continuous synthetic demand score.

## Investigation plan

1. Define prediction time and ensure every feature would be available then.
2. Split rows into training and final test sets. For a real time-dependent deployment, use temporal validation rather than random splitting.
3. Fit preprocessing and models on training data only.
4. Compare linear regression, a decision tree, bagging, random forest, Extra Trees, gradient boosting and stacking.
5. Tune parameters using cross-validation on training data only.
6. Compare RMSE and MAE, plus fit time and prediction latency.
7. Calculate permutation importance on validation data as a descriptive diagnostic.
8. Discuss limitations and operational controls.

## Interpretation prompts

Which models reduce error relative to the baseline? Does the ranking remain similar across folds? Are the largest errors concentrated in high-demand observations? Does feature importance remain stable? Would a slightly less accurate model be easier to validate, explain and maintain?

## Guardrails

Do not treat feature importance as causal evidence. Do not claim synthetic data represent a real service network. Do not deploy model output as an automatic resource-allocation decision. A real deployment would need domain review, temporal and subgroup validation, monitoring, privacy review and human oversight.
