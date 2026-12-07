# Case study: predicting service demand and referral completion

## Scenario

A fictional public-service network wants to understand two prediction tasks:

1. Estimate the number of service requests in a site-period.
2. Estimate whether a synthetic referral record is marked as completed.

The case study is designed to teach two different supervised learning problems. The data are deterministic synthetic teaching records. They do not represent real services, sites, communities or individuals.

## Datasets

| File | Task | Target |
|---|---|---|
| service_demand_regression.csv | Regression | service_requests |
| referral_completion_classification.csv | Binary classification | referral_completed |

See the [dataset README](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/data/module06/README.md) for the data dictionary and synthetic-data statement.

## Questions

### Regression
- How does a linear model approximate request counts from site-period features?
- How do ridge and lasso change coefficient estimates?
- Does a shallow decision tree produce a different pattern?
- Which observations have large residuals?

### Classification
- How do logistic regression, KNN, Naive Bayes, decision trees and SVMs differ?
- How do feature scaling and hyperparameters affect predictions?
- How does a classification threshold affect false-positive and false-negative counts?
- How should a probability estimate be distinguished from a decision?

## Investigation protocol

1. Inspect target definitions and data dictionaries.
2. Exclude record identifiers and grouping metadata from predictors.
3. Create one reproducible train/test split for the introductory comparison.
4. Fit a DummyRegressor or DummyClassifier baseline.
5. Fit alternative models using consistent training data.
6. Compare introductory metrics.
7. Inspect residuals or classification errors.
8. Record assumptions, limitations and intended use.

## Interpretation safeguards

- The records are synthetic and cannot validate a real operational model.
- Correlation or coefficient size does not establish causality.
- A classifier's probability is not the same as a final action.
- Training score is not evidence of future performance.
- One random holdout is a teaching demonstration, not a complete validation strategy.
- Grouping variables are illustrative labels, not protected attributes or validated fairness categories.

## Expected deliverables

Two model comparison notebooks, a regression interpretation, a classification interpretation, reproducible code and a model report that states intended use and limitations.
