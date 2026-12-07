# Case study: Are our service prediction results trustworthy?

## Scenario

A fictional public-service consortium is testing two predictive tools. The first forecasts monthly service requests at existing sites. The second estimates the probability that a referral will be completed within 30 days. Early experiments show high scores under random train/test splitting. Programme managers want to know whether the results are trustworthy enough to support planning.

The dataset contains repeated observations from the same service sites, shared regional conditions and observations from multiple months. Referral outcomes are imbalanced. Some operational fields are recorded after a referral has been registered.

All records used in this case study are synthetic.

## The evaluation questions

1. Is the model being evaluated on future periods, unseen sites or new records from familiar sites?
2. Are the prediction features actually available at the time the decision is made?
3. Do repeated site observations cross between training and test partitions?
4. Does model ranking remain similar when the validation design changes?
5. Are the chosen metrics consistent with the consequences of false positives, false negatives and large forecast errors?
6. Are predicted probabilities calibrated?
7. Does performance vary by region, workload or month?
8. How uncertain are the reported metric estimates?

## Data inventory

The teaching package contains two deterministic synthetic data generators:

- A panel of monthly service demand with repeated site and region identifiers.
- Referral-completion records with site, region, cohort month and pre-decision predictor fields.

Read the [dataset documentation](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/data/module07/README.md) before modelling. Treat site IDs and time fields as split metadata, not automatically as model predictors. Exclude record identifiers and any post-outcome fields from X.

## Analyst assignment

### Part A: Define the prediction setting
Write the prediction unit, timestamp, outcome horizon, target population and intended use. State whether generalisation to unseen sites or future months is the primary objective.

### Part B: Audit the initial evaluation
Recreate a random row split and diagnose whether records from the same sites occur in both partitions. Compare the result with grouped and chronological validation.

### Part C: Prevent leakage
List every predictor and state when it becomes available. Identify identifiers, target-derived fields, delayed labels and transformations that could leak information. Put all learned preprocessing inside a pipeline.

### Part D: Compare metrics
For demand forecasting, compare MAE, RMSE and residual patterns. For referral completion, report confusion counts, precision, recall, specificity, F1, ROC-AUC and average precision. Explain the decision relevance of the positive class.

### Part E: Probability and decision analysis
Plot reliability diagrams, calculate Brier score and log loss, and choose a threshold from validation data using an explicit cost assumption. Evaluate that frozen threshold on the final test set.

### Part F: Uncertainty and robustness
Calculate bootstrap intervals for key metrics. Report subgroup sample sizes and metrics by region and cohort period. Investigate at least one plausible distribution-shift scenario.

### Part G: Communicate the evidence
Write an executive summary, methods section, metric table, limitations and recommendation. Clearly distinguish model performance evidence from causal claims and operational impact claims.

## Stakeholder discussion

- What is the cost of an under-forecast compared with an over-forecast?
- Who defines the cost of a false negative in referral follow-up?
- Which site or time groups should be held out to represent deployment?
- What additional evidence is needed before the model can influence resource allocation?
- Which decisions must remain under human review?

## Expected deliverables

1. Evaluation design memo.
2. Leakage audit and feature-availability table.
3. Reproducible notebooks with split diagnostics.
4. Cross-validation and held-out metric tables.
5. Calibration and threshold report.
6. Bootstrap and subgroup robustness appendix.
7. Model card or evaluation dossier with explicit limitations.
