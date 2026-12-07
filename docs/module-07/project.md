# Capstone: Reliable model evaluation under deployment constraints

## Project objective

Design, implement and defend an evaluation programme for a regression model forecasting service demand and a classifier estimating referral completion. The objective is not to maximise a score at any cost. It is to produce credible evidence for a clearly defined prediction setting.

## Scenario and datasets

Use the deterministic synthetic data generators in the module07 source package:

- make_service_panel() creates repeated monthly service-demand observations for sites and regions.
- make_referral_records() creates synthetic referrals with site, region and cohort metadata.

See the [data dictionary](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/data/module07/README.md). Do not use identifier, group or outcome metadata as predictors without a clear prediction-time justification.

## Required deliverables

### Part A: Evaluation protocol
Write a concise protocol before fitting candidate models. It must define the prediction unit, target, prediction time, target horizon, target population, intended deployment setting, primary metric, secondary metrics and the final test policy.

### Part B: Split strategy
For regression, evaluate the intended forecasting task using a chronological holdout and TimeSeriesSplit. Add a group-based evaluation to estimate performance on unseen sites. Explain the distinction.

For classification, use a stratified holdout for an independent-record baseline and a group-aware cross-validation design for new-site generalisation. Show fold-level class distributions and group overlap diagnostics.

### Part C: Leakage audit
Create a feature-availability table with one row per feature. Identify post-outcome data, identifiers, duplicate records, future aggregates, group metadata and transformations. Construct a scikit-learn pipeline that learns all preprocessing inside each training fold.

### Part D: Model comparison
Compare a baseline with at least two candidate models. Use identical folds for candidate comparisons. Report individual fold scores, mean and standard deviation. Do not use the final test set to choose a model or threshold.

### Part E: Metric and threshold selection
For regression, report MAE, RMSE and residual diagnostics. For classification, report confusion counts, precision, recall, specificity, F1, ROC-AUC and average precision. Explain the positive class and the costs of errors.

Choose a threshold using validation predictions and an explicit decision-cost or capacity rationale. Freeze it before final test evaluation.

### Part F: Calibration and uncertainty
Plot a reliability diagram and calculate Brier score and log loss. If calibration is applied, fit it entirely within training data or cross-validation. Use bootstrap intervals for at least one primary metric and a paired bootstrap comparison of two candidate models.

### Part G: Robustness analysis
Report metrics by at least two pre-specified subgroups and by time or region. Include subgroup sample counts. Identify one plausible shift scenario and discuss what additional monitoring evidence would be needed.

### Part H: Final dossier
Write a report with the following sections:

1. Executive summary.
2. Prediction task and deployment assumptions.
3. Dataset, data provenance and feature availability.
4. Split design and leakage controls.
5. Model comparison and metric definitions.
6. Calibration and threshold rationale.
7. Uncertainty and robustness results.
8. Limitations, intended use and prohibited interpretations.
9. Reproduction instructions and software versions.

## Suggested repository layout

~~~text
module-07-evaluation/
├── README.md
├── notebooks/
│   ├── 19_validation_designs.ipynb
│   ├── 20_metrics_and_calibration.ipynb
│   └── 21_robustness_evaluation_capstone.ipynb
├── reports/
│   ├── evaluation_protocol.md
│   ├── leakage_audit.csv
│   └── final_evaluation_report.md
├── src/
│   └── evaluation_experiment.py
└── tests/
    └── test_evaluation_design.py
~~~

## Acceptance criteria

- [ ] The task and deployment setting are defined before modelling.
- [ ] The split design matches the target deployment question.
- [ ] Group or temporal constraints are tested programmatically.
- [ ] No preprocessing step is fitted on held-out observations.
- [ ] Baseline and candidate models use comparable evaluation folds.
- [ ] Metric definitions and positive class are stated.
- [ ] Threshold selection uses validation data, not final test outcomes.
- [ ] Calibration is fitted without test-set access.
- [ ] At least one bootstrap interval and paired comparison are included.
- [ ] Subgroup sample counts and performance are reported.
- [ ] The report states limitations and avoids causal claims.
- [ ] All notebooks execute from a clean kernel.

## Assessment weighting

The capstone follows the [Module 07 assessment rubric](assessment.md). A technically strong model does not pass if the evaluation design is invalid.

## Advanced extensions

- Nested cross-validation for hyperparameter selection.
- Cluster bootstrap when sites are the independent sampling unit.
- Spatial block validation for geographic prediction.
- Calibration drift monitoring over time.
- Cost-sensitive decision curves and capacity-constrained threshold selection.
- Sensitivity analysis for missing-not-at-random data and outcome prevalence shift.
