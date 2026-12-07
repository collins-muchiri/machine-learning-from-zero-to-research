# Capstone: supervised modelling for service planning

## Objective

Build two reproducible supervised learning workflows using the synthetic Module 06 datasets: a regression model for aggregate service requests and a binary classifier for referral completion labels.

## Data

- data/module06/service_demand_regression.csv
- data/module06/referral_completion_classification.csv

Read the [dataset README](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/data/module06/README.md). Both datasets are synthetic and must not be treated as evidence about actual programmes or people.

## Part A: Regression task

**Target:** service_requests.

**Candidate predictors:** catchment_households, mean_rainfall_mm, road_distance_km, site_capacity, road_access_index and month_index. Exclude record_id.

Required models:
1. DummyRegressor baseline.
2. Ordinary least squares.
3. Ridge regression.
4. Lasso or elastic net.
5. Decision-tree regression.

Report MAE, RMSE and R-squared. Produce predicted-versus-observed and residual diagnostics. Compare regularised coefficients and discuss model complexity.

## Part B: Classification task

**Target:** referral_completed.

**Candidate predictors:** waiting_days, travel_distance_km, follow_up_contact, case_complexity, language_match and site_workload. Exclude record_id and site_cluster from the default predictor matrix.

Required models:
1. DummyClassifier baseline.
2. Logistic regression.
3. k-nearest neighbours.
4. Gaussian Naive Bayes.
5. Decision-tree classification.
6. RBF support vector classifier.

Report accuracy, precision, recall, specificity and F1. Report Brier score where probabilities are available. Include a confusion matrix, probability distribution and threshold comparison at 0.3, 0.5 and 0.7.

## Part C: Model workflow

- Use a fixed random seed.
- Create a simple train/test split before fitting transformations.
- Fit scaling steps inside pipelines.
- Keep test data out of fitting and preprocessing.
- Record hyperparameters.
- Compare each model with a naive baseline.
- Do not repeatedly tune the test set; Module 07 covers cross-validation and model selection.

## Part D: Model report

For each task include:
1. Problem statement and target definition.
2. Dataset grain, synthetic provenance and predictors.
3. Model families and assumptions.
4. Results and diagnostic plots.
5. Known limitations and failure modes.
6. Intended and prohibited uses.
7. Additional validation required before real deployment.

## Acceptance criteria

- Both targets are correctly defined and excluded from X.
- Identifiers and metadata-only fields are excluded from predictors.
- Baselines are included.
- At least three alternatives are compared for each task.
- Scaling is placed inside pipelines when required.
- All notebooks execute from top to bottom.
- Metrics are computed on held-out observations in the introductory experiment.
- The report distinguishes prediction from causality and synthetic results from real evidence.

## Advanced extensions

Add multinomial logistic regression to a synthetic multiclass target, compare linear and RBF SVMs, test threshold policies under explicit costs, fit a Poisson GLM and discuss overdispersion, or complete a cross-validation study in preparation for Module 07.
