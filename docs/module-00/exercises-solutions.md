# Module 00 exercises and worked solutions

Use these activities after reading the eight lesson notes and the worked examples. Attempt each question before opening its solution. All scenarios and numbers are fictional teaching examples.

## Part A: Concept checks

### Exercise 1: Is machine learning needed?

A programme team has a fixed rule: every request with a missing mandatory document is returned for completion. The rule is documented, stable and already produces the required decision.

**Question:** Should the team automatically build a machine learning classifier?

**Worked solution:** No. A deterministic rule may be more transparent, cheaper and easier to audit. Machine learning is justified when a decision requires learning patterns from data and the expected benefit exceeds the cost, risk and governance burden. First test whether the existing rule meets the need. A model should not be introduced merely because the technology is available.

### Exercise 2: Identify the learning task

Classify each target:

1. Predict the number of requests next week.
2. Predict whether a referral will be completed.
3. Group service sites by similar profiles without a supplied target.
4. Rank cases for a limited review queue.

**Worked solution:**

1. Regression, because the target is numerical.
2. Binary classification, because the target has two categories.
3. Clustering, because the task is to explore similarity without labels.
4. Ranking or prioritisation, because the output is an ordered list rather than a simple class.

The problem statement and intended decision determine which task is appropriate.

### Exercise 3: Define an observation and a target

A dataset has one row per monthly site report. It contains site ID, report month, requests received, requests completed and requests still open.

**Question:** Identify a possible prediction unit, target, and two features for forecasting next month's request volume.

**Worked solution:** The prediction unit is a site-month forecast. The target is requests received in the next month. Features available at the forecast time might include historical requests received, recent open requests and calendar month. The current month's final completion count should only be used if it is known before the forecast is issued. The site ID is an identifier and should not be treated as a meaningful numeric measurement.

### Exercise 4: Detect a leakage feature

A model predicts whether a request will be completed. Candidate features include request type, intake month, assigned team and final closure date.

**Question:** Which feature is unsafe at the time of intake prediction?

**Worked solution:** Final closure date is recorded after the outcome process has unfolded. It directly reveals future information and would not be available at the decision time. Exclude it. Request type, intake month and assigned team may be available, but availability, policy permission and possible proxy effects still need review.

## Part B: Numerical practice

### Exercise 5: Calculate a mean baseline

Training counts are 8, 10, 12 and 14.

**Question:** What does a mean baseline predict for the next observation?

**Worked solution:** The mean is (8 + 10 + 12 + 14) / 4 = 11. The baseline predicts 11 for each future observation. This is a reference prediction, not a claim that every period will have exactly 11 requests.

### Exercise 6: Calculate mean absolute error

Actual values are [8, 10, 12, 14] and predictions are [9, 9, 11, 15].

**Worked solution:** Absolute errors are [1, 1, 1, 1]. MAE = (1 + 1 + 1 + 1) / 4 = 1. The average absolute error is one unit of the target. Always report the target unit.

### Exercise 7: Interpret a classification result

A classifier produces TP = 18, FP = 6, FN = 2 and TN = 24.

**Worked solution:** Precision = 18 / (18 + 6) = 0.75. Recall = 18 / (18 + 2) = 0.90. Accuracy = (18 + 24) / 50 = 0.84. The classifier catches most positive cases, but one quarter of its positive alerts are false positives. Whether this is acceptable depends on the cost and capacity implications.

### Exercise 8: Explain a baseline comparison

A baseline has MAE 5.2 and a candidate model has MAE 4.8 on the same valid test observations.

**Worked solution:** The absolute MAE reduction is 5.2 - 4.8 = 0.4 units. The relative reduction is 0.4 / 5.2 ≈ 7.7%. This is an improvement on this test sample and metric, but it does not prove that the model is useful, robust or fair. Check uncertainty, subgroups, data leakage, operational cost and the intended deployment setting.

## Part C: Applied reasoning

### Exercise 9: Choose a useful evaluation unit

The same household can submit several requests. A model is intended to predict outcomes for households that have never appeared in the training data.

**Worked solution:** Keep all records for a household together when creating the evaluation split. If rows from one household appear in both training and test sets, shared characteristics can make the test score optimistic for new-household prediction. Module 07 develops group-aware validation.

### Exercise 10: Identify a responsible-use risk

A team proposes using a risk score to automatically deny assistance to applicants.

**Worked solution:** Automatic denial is a high-impact use. Before any model is considered, the team must define lawful authority, necessity, proportionality, appeal and human review, data quality, measurement bias, subgroup performance and the consequences of error. A score should not be treated as a neutral or definitive judgement about a person. The initial use may be limited to carefully governed quality checks or decision support, subject to safeguards and evidence.

## Self-review checklist

- [ ] I can state the decision before naming an algorithm.
- [ ] I can define the observation unit, target and prediction time.
- [ ] I can distinguish regression, classification, clustering and ranking.
- [ ] I can calculate a baseline metric and explain its unit.
- [ ] I can identify a feature that would leak future information.
- [ ] I can explain why a test score is conditional on the split design.
- [ ] I can name at least two potential harms and a practical safeguard.

## Suggested marking guide

Award one point for each of the ten exercises when the answer includes the correct reasoning, not merely a label or number. For numerical items, show the formula, substitution, result and unit. For applied items, state the assumptions and one limitation. A suggested completion threshold is 8/10, with any leakage or responsible-use misconception reviewed before moving on.
