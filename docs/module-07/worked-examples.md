# Module 07 worked examples

These examples show complete reasoning. Reproduce each result by hand or with a short Python check before adapting it to the notebooks.

## 1. Stratified holdout counts

A dataset contains 600 records, of which 90 are positive. A 20% stratified test split aims to retain the same positive proportion.

- Total test records: 600 × 0.20 = 120.
- Positive prevalence: 90/600 = 0.15.
- Expected positives in test: 120 × 0.15 = 18.
- Expected negatives in test: 120 − 18 = 102.

Stratification supports class balance. It does not guarantee that sites, households or time periods are separated.

## 2. Group leakage example

Suppose a dataset has 100 sites and 10 records per site. A random row split may place 8 records from a site in training and 2 records from the same site in test. If site-specific characteristics are predictive, the test examples are not independent of site information already seen during training.

A group-aware split assigns all 10 records from a site to one side. Use GroupKFold when the intended evaluation is on previously unseen sites. Check the intersection of train and test site IDs for every fold; it must be empty.

## 3. Time-aware split and gap

Assume observations are ordered by month from January to December. To forecast later months, training must precede testing. A split might train on January–June, leave July as a one-period gap, and test on August–September. The gap can reduce leakage from delayed labels or overlapping outcome windows.

TimeSeriesSplit(gap=1) expresses a one-row gap, not automatically one calendar month. For panel data with several rows per month, use a gap measured in rows or build a custom month-based splitter so that the full intended period is excluded.

## 4. MAE versus RMSE

Observed demand is [10, 12, 13, 15] and predictions are [11, 11, 14, 24].

Absolute errors are [1, 1, 1, 9], so:

\[
MAE = (1+1+1+9)/4 = 3.
\]

Squared errors are [1, 1, 1, 81], so:

\[
RMSE = \sqrt{(1+1+1+81)/4} = \sqrt{21} \approx 4.58.
\]

The single large miss increases RMSE more strongly. Both metrics are useful, but they answer different questions.

## 5. Precision, recall and specificity

Suppose a classifier produces TP=45, FP=15, TN=120 and FN=20.

- Precision = 45/(45+15) = 0.75.
- Recall = 45/(45+20) ≈ 0.692.
- Specificity = 120/(120+15) ≈ 0.889.
- Accuracy = (45+120)/200 = 0.825.
- F1 = 2 × 0.75 × 0.692/(0.75+0.692) ≈ 0.720.

Always state the positive class. Reversing the positive label changes the interpretation of precision and recall.

## 6. Decision threshold from explicit costs

Two thresholds produce the following validation confusion counts:

| Threshold | FP | FN |
|---:|---:|---:|
| 0.35 | 22 | 8 |
| 0.65 | 7 | 21 |

Assume, for illustration only, that the cost of a false negative is 4 units and a false positive costs 1 unit.

- Cost at 0.35 = 22(1) + 8(4) = 54.
- Cost at 0.65 = 7(1) + 21(4) = 91.

Under this assumed cost function, 0.35 has lower validation cost. The cost assumptions must be agreed with stakeholders and the threshold must be frozen before final test evaluation.

## 7. Calibration and Brier score

For four observed labels [1, 0, 1, 0] and probabilities [0.8, 0.3, 0.6, 0.2], the Brier score is the mean squared probability error:

\[
BS = ((1-0.8)^2 + (0-0.3)^2 + (1-0.6)^2 + (0-0.2)^2)/4
= (0.04+0.09+0.16+0.04)/4 = 0.0825.
\]

Lower is better for the same evaluation task, but Brier score combines calibration, resolution and outcome uncertainty. Inspect a reliability diagram as well.

## 8. Bootstrap percentile interval

Given a test sample, draw B bootstrap samples of the same size with replacement. Compute the chosen metric for each sample. Sort the B metric values. For a 95% percentile interval, use the 2.5th and 97.5th percentiles. Report the point estimate, interval, resampling unit and number of valid replicates.

If the observations are clustered, resample groups rather than rows. If the test set represents a later time period, an ordinary row bootstrap does not capture all temporal uncertainty.

## Practice

1. Explain why a random split can still be invalid after stratification.
2. Compare the error profile of two models with similar MAE but different RMSE.
3. Describe how you would select a threshold when false-negative costs are uncertain.
4. Design a grouped bootstrap for a dataset with repeated sites.
