# Module 00: Python and mathematics worked examples

## 1. Regression error by hand

Actual demand is [10, 12, 8] units. Predictions are [9, 14, 7]. Absolute errors are [1, 2, 1].

\[
MAE=\frac{|10-9|+|12-14|+|8-7|}{3}=\frac{4}{3}\approx1.33
\]

Squared errors are [1, 4, 1].

\[
MSE=\frac{1+4+1}{3}=2,\qquad RMSE=\sqrt{2}\approx1.41
\]

Interpretation: the mean absolute error is about 1.33 units on these observations. Name the metric, unit and evaluation set when reporting it.

## 2. Mean baseline

Training targets are [10, 12, 8]. Their mean is:

\[
\bar y=\frac{10+12+8}{3}=10
\]

A mean baseline predicts 10 for every test example. If test targets are [9, 11], then MAE is:

\[
MAE=(|9-10|+|11-10|)/2=1
\]

Compare a candidate model with this baseline on exactly the same test observations.

## 3. Confusion matrix

A classifier is evaluated on 100 cases. There are 20 genuinely urgent cases: 15 are correctly flagged and 5 are missed. Of 80 routine cases, 10 are incorrectly flagged and 70 are correctly left unflagged.

TP=15, FN=5, FP=10, TN=70.

\[
Precision=\frac{TP}{TP+FP}=\frac{15}{25}=0.60
\]

\[
Recall=\frac{TP}{TP+FN}=\frac{15}{20}=0.75
\]

The system identifies 75% of urgent cases. But 40% of the cases it flags as urgent are false alarms. Whether this is acceptable depends on the cost of missed cases and review workload.

## 4. Feature vector and linear prediction

Let x=[2,5], weights w=[3,0.5] and intercept b=1.

\[
\hat y=w^Tx+b=(3)(2)+(0.5)(5)+1=9.5
\]

The dot product combines weighted feature contributions. It is a prediction, not proof of a causal relationship.

## 5. Python: evaluate a regression model

The repository contains dependency-free functions in src/module00_metrics.py:

~~~python
from module00_metrics import regression_metrics, classification_metrics

actual = [10, 12, 8]
predicted = [9, 14, 7]
print(regression_metrics(actual, predicted))

truth = [1, 1, 0, 0, 1]
predictions = [1, 0, 0, 0, 1]
print(classification_metrics(truth, predictions, positive_label=1))
~~~

## 6. Practice

1. Actual values are [5, 7, 9], predictions are [6, 7, 6]. Calculate MAE and MSE.
2. A classifier has TP=18, FP=6 and FN=2. Calculate precision and recall.
3. A dataset has 1,000 rows, but only 100 people contribute 10 rows each. Why might a random row split overstate generalisation to new people?
4. For forecasting next month, why is a chronological split generally more defensible than a random split?

**Indicative answers:**  
1. Absolute errors are [1,0,3]; MAE=4/3 and MSE=10/3.  
2. Precision=18/24=0.75; recall=18/20=0.90.  
3. Each person's patterns may appear in both sets; the model can exploit person-specific signals.  
4. Future observations should not influence the model-selection process for predicting the future.



## Complete worked walkthroughs

### Walkthrough A: Build and score a simple baseline

A team wants to forecast weekly requests. Its training observations are 10, 12, 14 and 16 requests. The validation observations for the next three weeks are 11, 14 and 15 requests.

1. Calculate the training mean: (10 + 12 + 14 + 16) / 4 = 13.
2. Predict 13 for each validation week. Do not use the validation outcomes to calculate the baseline.
3. Calculate absolute validation errors: |11 - 13| = 2, |14 - 13| = 1 and |15 - 13| = 2.
4. Calculate validation MAE: (2 + 1 + 2) / 3 = 1.67 requests (rounded).

The baseline is not expected to understand seasonality or site differences. Its purpose is to set a transparent reference. A complex model should be compared with this baseline using the same validation observations and prediction task.

**Check:** If a fitted model has validation MAE 2.4 on these same three weeks, it has not improved on the baseline. The lower MAE is better.

### Walkthrough B: Interpret a confusion matrix

A classifier marks 50 cases for review. It correctly identifies 18 positive cases, incorrectly marks 6 negative cases as positive, misses 2 positive cases and correctly rejects 24 negative cases.

| Quantity | Count |
|---|---:|
| True positive (TP) | 18 |
| False positive (FP) | 6 |
| False negative (FN) | 2 |
| True negative (TN) | 24 |

Precision = TP / (TP + FP) = 18 / 24 = 0.75. Three quarters of flagged cases are positive. Recall = TP / (TP + FN) = 18 / 20 = 0.90. The model finds nine tenths of all positive cases. Accuracy = (TP + TN) / 50 = 42 / 50 = 0.84.

High recall does not remove the need to examine false positives. In a real workflow, the cost of a missed case, the capacity for review and the consequences for people must be considered before choosing a threshold.

**Check:** Which metric is most relevant when missed positive cases are especially costly? Recall is important, but the operating threshold and capacity constraints must also be assessed.
