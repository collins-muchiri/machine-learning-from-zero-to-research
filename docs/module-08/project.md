# Capstone: Discovering service profiles responsibly

## Project objective

Conduct a reproducible unsupervised analysis of synthetic service-site indicators. Compare cluster structure, reduce dimensionality, screen unusual observations, quantify stability and communicate the results without claiming that algorithmic groups are natural categories.

## Dataset

Use make_service_profiles() and make_two_moons() from the Module 08 synthetic data package. Review the [data dictionary](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/data/module08/README.md).

Use only the numeric service-profile features as the main matrix. Keep identifiers, synthetic reference profiles and synthetic anomaly flags out of the fitting matrix.

## Required deliverables

### Part A: Discovery protocol
Define the observation unit, purpose, intended audience, feature list, exclusion decisions and possible operational consequences. Identify two interpretations that could be mistaken for causes.

### Part B: Data audit and representation
Inspect missing values, feature distributions, units, skew, correlations and outliers. Compare StandardScaler and RobustScaler. Explain how scaling changes the geometry.

### Part C: Clustering comparison
Fit K-means, agglomerative clustering, DBSCAN and a Gaussian mixture model. Compare cluster counts, cluster sizes, noise fraction, internal scores, AIC/BIC for the mixture and external ARI/NMI only after fitting. Include a two-moons geometry experiment to compare centroid and density assumptions.

### Part D: Dimensionality reduction
Fit PCA on standardised data. Report explained variance, cumulative explained variance and loadings. Produce t-SNE visualisations under at least two settings and explain what does and does not remain interpretable.

### Part E: Anomaly screening
Fit Isolation Forest and Local Outlier Factor. Compare results with the synthetic injected anomaly flag after model fitting. Report precision/recall for the artificial benchmark and explicitly state why this does not estimate field performance.

### Part F: Validation and stability
Report silhouette, Calinski-Harabasz and Davies-Bouldin where mathematically defined. Repeat K-means over at least eight random seeds and compute pairwise ARI. Change one feature or scaler and compare the resulting partitions.

### Part G: Cluster profiles
Profile each selected cluster using medians, interquartile ranges and counts in original units. Use descriptive names, not judgemental labels. Include an alternative interpretation and identify where more data or stakeholder validation is required.

### Part H: Final report
Include:

1. Executive summary and question.
2. Data dictionary and feature-inclusion rationale.
3. Preprocessing and scaling choices.
4. Algorithm assumptions and configurations.
5. Internal and external validation results.
6. PCA and nonlinear embedding interpretation.
7. Anomaly-screening evidence and review protocol.
8. Stability and sensitivity analysis.
9. Cluster profiles and alternative interpretations.
10. Responsible-use limits and reproduction instructions.

## Suggested repository layout

~~~text
module-08-unsupervised/
├── README.md
├── notebooks/
│   ├── 22_clustering_methods.ipynb
│   ├── 23_dimensionality_reduction.ipynb
│   └── 24_unsupervised_capstone.ipynb
├── reports/
│   ├── discovery_protocol.md
│   ├── feature_audit.csv
│   └── final_discovery_report.md
├── src/
│   └── discovery_experiment.py
└── tests/
    └── test_discovery_design.py
~~~

## Acceptance criteria

- [ ] The discovery question and intended use are explicit.
- [ ] Identifiers and reference labels are excluded from model fitting.
- [ ] Scaling and feature choices are documented.
- [ ] At least three cluster algorithms are compared.
- [ ] Internal and external metrics are correctly distinguished.
- [ ] PCA and nonlinear visualisation limitations are discussed.
- [ ] Anomaly flags have a human review process.
- [ ] Stability or sensitivity is quantified.
- [ ] Cluster profiles use original units and sample counts.
- [ ] The report avoids causal, natural-category and individual-risk claims.
- [ ] All notebooks execute from a clean kernel.

## Assessment weighting

The capstone follows the [Module 08 rubric](assessment.md). A good-looking visualisation is not sufficient evidence of a good discovery analysis.
