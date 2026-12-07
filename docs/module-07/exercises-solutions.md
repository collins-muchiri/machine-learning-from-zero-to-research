# Module 07 exercises and worked solutions

Attempt each question before opening its solution. The sets progress from evaluation vocabulary to design decisions and implementation reasoning.

## Exercise 1: Define the prediction task

A system predicts whether a referral will be completed within 30 days.

1. Define the prediction unit, prediction time, target and outcome horizon.
2. Give two examples of features that may be unavailable at prediction time.
3. State whether you are evaluating new referrals at existing sites or referrals at unseen sites.

### Solution
The unit is one referral record. The prediction time must be specified, for example immediately after referral registration. The target is completion within the following 30 days. A completion date or any follow-up status recorded after registration is unavailable at prediction time and must not be a feature. The unseen-site versus existing-site distinction determines whether ordinary stratified splitting or group separation is needed.

## Exercise 2: Stratification is not group separation

There are 500 records from 25 sites. Each site contributes 20 records. The outcome prevalence is 10%.

1. What does stratification attempt to preserve?
2. Why can stratified random splitting still leak site information?
3. Which splitter would you choose to estimate performance at unseen sites?

### Solution
Stratification aims to preserve class proportions. It does not prevent records from the same site appearing in both training and test partitions. Use GroupKFold with site IDs as groups, and verify that the group intersection is empty in each fold. If classification balance is important and groups are numerous enough, consider StratifiedGroupKFold.

## Exercise 3: Cross-validation summary

A five-fold regression experiment returns MAE values [9.2, 10.1, 9.8, 11.4, 9.5].

1. Calculate the mean MAE.
2. Calculate the range.
3. Why should the fold scores not be treated as five independent studies?

### Solution
The mean is (9.2+10.1+9.8+11.4+9.5)/5 = 10.0. The range is 11.4 − 9.2 = 2.2. The training sets overlap substantially across folds, so the fold estimates are dependent. The mean and standard deviation describe variation across the selected partitions but do not automatically provide a classical confidence interval.

## Exercise 4: Time leakage

A team sorts records by site name and then uses TimeSeriesSplit.

1. What is wrong with the split?
2. What ordering should be used?
3. Why might a gap be required?

### Solution
A chronological splitter requires observations to be ordered by time, not by site name. Sort by the time index and ensure all rows from a period are handled according to the target forecast horizon. A gap may be necessary when adjacent periods share rolling windows, delayed labels or overlapping target intervals. The gap must be defined in meaningful time units; a row count is not necessarily a calendar period in panel data.

## Exercise 5: Find the leakage

An analyst imputes missing values, standardises the complete dataset, selects the top 20 features using all labels, then runs five-fold cross-validation.

1. Identify the leakage sources.
2. Rewrite the workflow safely.

### Solution
Imputation, scaling and supervised feature selection have been fitted using held-out observations. Put all transformations and the estimator into a Pipeline or ColumnTransformer. Run cross-validation on the full pipeline so each fold learns preprocessing from its training partition only. Keep the final test set separate from model and feature selection.

## Exercise 6: Choose a regression metric

Model A has MAE 8 and RMSE 10. Model B has MAE 7 and RMSE 18.

1. Which model has lower typical absolute error?
2. Which model appears to produce more large errors?
3. What further diagnostics are required?

### Solution
Model B has lower MAE. Its much higher RMSE suggests that it may have a few large errors. Inspect residual distributions, extreme errors and performance by time and site. The preferred model depends on the operational penalty for large misses.

## Exercise 7: Classification metrics

A model produces TP=32, FP=8, TN=140 and FN=20.

1. Calculate precision, recall and specificity.
2. Explain why accuracy alone would be incomplete.
3. State what should be reported about the positive class.

### Solution
Precision = 32/40 = 0.80. Recall = 32/52 ≈ 0.615. Specificity = 140/148 ≈ 0.946. Accuracy = 172/200 = 0.86, but it hides the 20 false negatives and the imbalance between positive and negative cases. State the positive label and report the confusion counts and metrics.

## Exercise 8: Threshold selection

At threshold 0.3, FP=25 and FN=6. At threshold 0.7, FP=5 and FN=22. False-negative cost is estimated as three times false-positive cost.

1. Calculate relative costs.
2. Which threshold has lower cost?
3. What additional validation is necessary?

### Solution
Set false-positive cost to 1 and false-negative cost to 3. Cost at 0.3 is 25 + 18 = 43. Cost at 0.7 is 5 + 66 = 71. Threshold 0.3 is preferred under these assumptions. Select it using validation data, document the assumed costs and evaluate it once on untouched test data.

## Exercise 9: Calibration interpretation

A reliability bin contains 80 predictions with mean probability 0.75. The observed positive fraction is 0.50.

1. Interpret the bin.
2. Can a model have high ROC-AUC and poor calibration?
3. Why is Brier score not a pure calibration measure?

### Solution
The predictions are overconfident in this bin: predicted risk is higher than observed frequency. A model can rank cases well but assign probabilities that are too extreme or systematically shifted. Brier score reflects calibration, resolution and outcome uncertainty together, so inspect reliability diagrams and probability distributions as well.

## Exercise 10: Bootstrap and paired comparisons

Two models are evaluated on the same test set. Model A's MAE is 12.0 and Model B's MAE is 11.4.

1. What statistic would you bootstrap to compare them?
2. Why should both models use the same resampled rows?
3. What does an interval spanning zero imply?

### Solution
Bootstrap the paired difference MAE(B) − MAE(A) on each resample. Use the same sampled row indices for both models so the comparison retains the paired structure. If the interval spans zero, the evaluation sample does not show a clear difference under this bootstrap procedure; it does not prove the models are identical.

## Exercise 11: Subgroup robustness

Overall recall is 0.84. Recall is 0.91 in Group A (n=400 positives) and 0.55 in Group B (n=18 positives).

1. Why should the group sample sizes be shown?
2. What checks should follow?
3. What cannot be concluded from the gap alone?

### Solution
The small positive sample in Group B makes its estimate unstable. Inspect confidence intervals, missingness, data quality, site and time composition, feature availability, workflow differences and threshold suitability. The gap alone does not establish its cause, a causal explanation or discrimination.

## Exercise 12: Validation plan critique

A study uses random train/test splitting, scales all rows before splitting, tries 40 model configurations and reports the highest test ROC-AUC.

### Solution
The design has at least three problems: preprocessing leakage, selection on the test set and possible random-split mismatch to deployment. Define the prediction setting first. Keep a final test set untouched. Put preprocessing inside a pipeline. Tune with inner cross-validation and, where appropriate, nested cross-validation or a separate validation design. Report the selected procedure's performance using data not used to select it.

## Coding challenge

Build a pipeline with a numeric imputer, scaler and logistic regression. Evaluate it using stratified cross-validation. Then replace the splitter with a group-aware design and add an assertion that no group appears in both train and test folds. Explain any change in performance.

## Reflection prompts

- Which deployment assumption had the greatest effect on your evaluation design?
- Which metric best represented the decision costs, and which metric provided an important counter-check?
- What evidence would make you stop deployment even if the aggregate score appeared strong?
