# Case study: Discovering service-site profiles without imposing categories

## Scenario

A fictional public-service consortium has monthly indicators for 120 service sites. The team has no agreed site taxonomy. It wants to understand whether there are recurring combinations of request volume, case complexity, travel distance, follow-up activity, workload and completion rate that could guide further research.

The consortium has also noticed some unusually high or low values and would like to screen for observations that warrant data-quality review.

All Module 08 learning data are synthetic. No real sites or programme records are represented.

## Questions for the analyst

1. What does "similar service profile" mean for this analysis?
2. Which features are included, excluded or transformed, and why?
3. Are the units and ranges comparable?
4. Do centroid, hierarchy, density and mixture methods reveal similar patterns?
5. Are low-density observations errors, rare cases or valid exceptions?
6. Are the discovered groups stable when features, scaling or random seed changes?
7. Do the groups correspond to independently defined reference labels, if such labels exist?
8. How should a descriptive profile be communicated without assigning blame or inferring cause?

## Data inventory

Use the generated profile dataset with numeric indicators and metadata. reference_profile and is_synthetic_anomaly are reserved for external validation of the teaching experiment. They must not be supplied to clustering algorithms or anomaly detectors.

Read the [dataset guide](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/data/module08/README.md). Exclude record identifiers and all reference fields from the feature matrix.

## Analyst assignment

### Part A: Frame the discovery question
Define the observation unit, analytical objective, intended audience and the decision this analysis might inform. List two possible alternative explanations for any pattern discovered.

### Part B: Prepare the representation
Inspect data types, missingness, range, skew, correlations and outliers. Document scaling and feature inclusion. Compare standard and robust scaling.

### Part C: Compare methods
Fit K-means, agglomerative clustering, DBSCAN and Gaussian mixture models. Record parameters, cluster sizes, noise fraction and internal scores. Include a density-based experiment on the two-moons data to show shape assumptions.

### Part D: Reduce dimensions
Fit PCA and interpret loadings and explained variance. Produce a t-SNE visualisation and examine sensitivity to perplexity and seed. Do not select a cluster solution solely from a 2D embedding.

### Part E: Screen for anomalies
Fit Isolation Forest and Local Outlier Factor. Compare the flags with injected synthetic anomaly labels after fitting. Describe possible false positives and false negatives and design a human review process.

### Part F: Evaluate and test stability
Use silhouette, Calinski-Harabasz and Davies-Bouldin as internal checks. Use ARI/NMI only for the synthetic external labels. Repeat K-means over multiple seeds and compare assignments with ARI. Change one feature or scaling strategy and record the effect.

### Part G: Profile and communicate
Summarise cluster sizes and original-unit feature distributions. Use neutral descriptions such as "high-volume, high-workload profile". Include limitations, privacy risks and a clear statement that clusters are not natural categories or causal explanations.

## Stakeholder discussion

- Which indicators are meaningful to service managers?
- Could workload or completion rates reflect historic resource constraints?
- What safeguards should apply if clusters are used to plan support?
- How can the team avoid treating rare or rural sites as problematic anomalies?
- Who should validate cluster interpretations before operational use?

## Expected deliverables

1. Discovery-question and feature-selection memo.
2. Data preparation and scaling audit.
3. Algorithm comparison table.
4. PCA and nonlinear visualisation appendix.
5. Anomaly-screening and review protocol.
6. Internal/external validation and stability table.
7. Cluster profile report in original feature units.
8. Responsible-use and limitations statement.
