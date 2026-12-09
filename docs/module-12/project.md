# Capstone: Reproducible feature engineering and representation review

## Project brief

Design and evaluate a feature representation for a well-defined prediction task. You may use the synthetic service-centre workload case study or a dataset whose licence, provenance and privacy status you can document.

Your deliverable is not a collection of clever columns. It is a reproducible contract describing what each feature means, when it becomes available, how it is transformed and how the transformation is applied consistently at training and inference.

## Required components

### 1. Problem and prediction-time statement

State the prediction target, unit of analysis, prediction time, outcome horizon and intended decision. Identify which information is available at that time.

### 2. Feature dictionary

For every retained feature, record:

- name and plain-language meaning;
- source and source snapshot;
- type, unit and valid values;
- event time and availability time;
- missingness meaning;
- transformation and version;
- known limitations, privacy considerations and potential proxy risks.

### 3. Transformation design

Include appropriate methods from the module:

- numeric imputation and scaling;
- categorical encoding and unknown-category handling;
- date/time extraction;
- justified interactions or polynomial terms;
- text statistics or TF-IDF when permitted;
- lags or rolling statistics for ordered observations;
- feature selection or regularisation;
- an embedding or dimensionality-reduction comparison where appropriate.

You do not need to use every technique. Explain why a technique is unsuitable if you omit it.

### 4. Leakage-safe implementation

Use a train/validation/test or time-based evaluation design aligned to the prediction task. Put learned transformations inside a scikit-learn Pipeline. Use ColumnTransformer for heterogeneous features. Fit on the training subset and call transform/predict on held-out data. Keep temporal feature creation point-in-time safe.

### 5. Representation evaluation

Compare a baseline to at least two reasonable representations using the same evaluation design. Report predictive metrics, feature count, fit/transform cost and inference cost where practical. Include an ablation or sensitivity check.

### 6. Drift and reproducibility

Choose a reference period and create a feature drift report. Explain the binning, missingness treatment and limitations of PSI. Create a FeatureManifest with feature definitions, source snapshot, fitting cutoff and code revision. Retain the fitted pipeline and environment information separately.

### 7. Responsible use

Discuss data minimisation, privacy, missingness, proxy features, subgroup performance, source quality and possible changes in the collection process. Do not claim causal meaning from feature importance or predictive association.

## Acceptance criteria

The project is complete when:

- [ ] The prediction point and target are unambiguous.
- [ ] Every retained feature has a documented definition and availability time.
- [ ] Identifiers, post-outcome fields and future information are excluded or justified.
- [ ] All learned preprocessing is fitted only inside training folds.
- [ ] Unknown categories and missing values have explicit policies.
- [ ] Time-series features use only earlier observations.
- [ ] The fitted pipeline transforms held-out rows without rebuilding the feature space.
- [ ] At least two representations are compared under the same validation design.
- [ ] Metrics and limitations are interpreted rather than merely printed.
- [ ] Drift results are reviewed with source and performance evidence.
- [ ] The manifest and source snapshot make the feature contract identifiable.
- [ ] Unit tests and notebook execution pass from a clean environment.
- [ ] The report contains a reproducibility section and a responsible-use review.

## Suggested repository layout

```text
feature-engineering-capstone/
├── README.md
├── data/
│   └── DATA_DICTIONARY.md
├── notebooks/
│   ├── 01_feature_audit.ipynb
│   ├── 02_pipeline_experiments.ipynb
│   └── 03_evaluation_and_drift.ipynb
├── src/
│   ├── features.py
│   └── train.py
├── tests/
│   └── test_features.py
├── reports/
│   ├── representation_comparison.md
│   ├── drift_review.md
│   └── model_card.md
└── manifests/
    └── feature_manifest.json
```

## Submission

Submit the repository, a short technical report, executed notebooks, test results, feature manifest and model card or equivalent documentation. Include exact environment setup and a command to reproduce the main experiment.
