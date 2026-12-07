# Module 08: Unsupervised Learning

> **New to this material?** Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with mathematical notation, formulas, technical vocabulary and code examples.

> **Visual revision:** [Open the course gallery](../visual-learning-gallery.md) for a labelled chart, concept prompt and revision questions linked to this module.


## Purpose

Unsupervised learning seeks useful structure in data when a target label is not supplied to the learning algorithm. This module teaches clustering, density estimation concepts, representation learning, dimensionality reduction, anomaly detection and the difficult task of evaluating discoveries when no definitive ground truth is available.

The module follows [Module 07: Model Evaluation and Validation](../module-07/index.md). Learners will carry forward its principles of reproducibility, sensitivity analysis and honest reporting, while recognising that unsupervised evaluation needs different evidence from supervised prediction.

A cluster is an algorithmic grouping under a chosen representation, distance and set of assumptions. It is not automatically a natural category, a causal explanation or a policy-relevant group.

## Target audience and prerequisites

Learners who have completed Modules 00–07 or can demonstrate equivalent knowledge of Python, NumPy, pandas, probability, linear algebra, exploratory data analysis, supervised learning and model evaluation.

## Learning outcomes

By the end of this module, learners can:

1. Distinguish clustering, dimensionality reduction, density estimation and anomaly detection.
2. Define an unsupervised learning question and choose a representation suitable for the analytical purpose.
3. Explain how scale, distance, feature dependence, missingness and outliers affect unsupervised algorithms.
4. Fit and compare K-means, agglomerative clustering, DBSCAN/OPTICS and Gaussian mixture models.
5. Explain hard versus soft cluster assignments and the expectation-maximisation process.
6. Apply PCA and SVD-based representations and interpret explained variance and component loadings.
7. Use t-SNE and Isomap for exploratory visualisation while explaining their limitations.
8. Apply Isolation Forest and Local Outlier Factor for outlier or novelty screening.
9. Evaluate clusters with internal metrics such as silhouette, Calinski-Harabasz and Davies-Bouldin, and external metrics such as ARI/NMI only when reference labels genuinely exist.
10. Assess cluster stability under resampling, random initialisation, scaling and parameter changes.
11. Profile discovered groups using original features and communicate uncertainty without assigning unsupported meanings to clusters.
12. Produce a reproducible clustering and anomaly-analysis report with safeguards for responsible use.

## Duration and workload

**Four weeks, 40–48 hours**, approximately 10–12 hours each week.

## Module map

| Week | Lessons | Central question | Evidence |
|---|---|---|---|
| 1 | 1–3 | What structure are we seeking, and how do representations and distances affect it? | Feature audit, scaling experiment and K-means comparison |
| 2 | 4–6 | Which clustering assumptions match the observed geometry? | Hierarchical, density-based and probabilistic comparison |
| 3 | 7–9 | Can we represent complex data and identify unusual observations? | PCA/t-SNE analysis and anomaly-screening experiment |
| 4 | 10–12 | Are the discovered groups meaningful, stable and responsibly interpreted? | Validation matrix, stability analysis and capstone report |

## Core teaching sequence

1. Unsupervised problem framing and discovery objectives.
2. Representation, feature scaling, distance and data quality.
3. K-means, inertia, initialisation and choosing cluster count.
4. Hierarchical clustering, linkage criteria and dendrograms.
5. Density-based clustering with DBSCAN and OPTICS.
6. Gaussian mixture models, soft assignments and expectation maximisation.
7. PCA, SVD and variance-preserving representations.
8. Manifold learning and visual exploration with t-SNE and Isomap.
9. Outlier detection, novelty detection, Isolation Forest and Local Outlier Factor.
10. Internal and external cluster validation.
11. Stability, sensitivity, cluster profiling and interpretation.
12. Responsible discovery, reporting and capstone defence.

## Practical notebooks

| Notebook | Lab | Main outputs |
|---|---|---|
| [22. Clustering methods](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/22_clustering_methods.ipynb) | Compare centroid, hierarchical, density and probabilistic clustering | Label maps, cluster counts, noise rate, internal and external metrics |
| [23. Dimensionality reduction](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/23_dimensionality_reduction.ipynb) | Compare PCA and nonlinear visual embeddings | Explained-variance curves, component interpretation and 2D embeddings |
| [24. Anomaly detection capstone](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/24_unsupervised_capstone.ipynb) | Combine cluster validation, stability, anomaly detection and group profiling | Reproducible discovery report and responsible-use checklist |

## Data and software

The module uses deterministic synthetic service-profile and two-moons datasets generated by the Module 08 synthetic data utilities. The profile data include synthetic reference labels and injected anomalies for retrospective method checks. These labels are never used to fit the clustering algorithms; they are reserved for external comparison after the unsupervised analysis.

The lab environment uses Python, NumPy, pandas, Matplotlib, SciPy, scikit-learn, Jupyter and pytest. No paid service, external API or network dataset download is required.

See the [dataset guide](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/data/module08/README.md) for data dictionaries, generation methods and responsible-use notes.

## Assessment

| Component | Weight |
|---|---:|
| Problem framing, data audit and representation | 20 |
| Clustering algorithm comparison | 20 |
| Dimensionality reduction and anomaly detection | 20 |
| Cluster validation and stability analysis | 20 |
| Final reproducible report and responsible interpretation | 20 |
| **Total** | **100** |

See the [assessment guide](assessment.md) for detailed criteria.

## Capstone

**Discovering service profiles without imposing categories.** Learners will explore synthetic site profiles, compare four clustering approaches, inspect lower-dimensional representations, detect unusual observations, examine stability and profile clusters using original variables. Synthetic reference labels are used only for external method evaluation and not as training targets.

See the [capstone specification](project.md), [case study](case-study.md), [worked examples](worked-examples.md) and [exercises with solutions](exercises-solutions.md).

## Completion standard

Submit a reproducible project containing:

- A clear unsupervised discovery question and feature-inclusion rationale.
- A documented data-quality and scaling workflow.
- At least three clustering algorithms with stated assumptions.
- Internal validation scores and, where available, external reference comparisons.
- A sensitivity or stability analysis.
- A dimensionality-reduction analysis with appropriate caveats.
- An anomaly-screening experiment and review criteria.
- Cluster profiles calculated from original features.
- A report that avoids causal, natural-category or individual-risk claims unsupported by the experiment.

## Further study

- [scikit-learn unsupervised learning guide](https://scikit-learn.org/stable/unsupervised_learning.html)
- [scikit-learn clustering guide](https://scikit-learn.org/stable/modules/clustering.html)
- [scikit-learn clustering performance evaluation](https://scikit-learn.org/stable/modules/clustering.html#clustering-performance-evaluation)
- [scikit-learn unsupervised dimensionality reduction](https://scikit-learn.org/stable/modules/unsupervised_reduction.html)
- [scikit-learn novelty and outlier detection](https://scikit-learn.org/stable/modules/outlier_detection.html)
- [Module development standard](../module-development-standard.md)


## Next step

**Module 09: Ensemble Learning is planned, not yet published.** Complete this module's capstone, exercises and assessment before advancing. The [development status](../curriculum/development-status.md) identifies what is currently available.

## Continue through the course

<div class="module-path-nav" markdown>

<div markdown>

<span class="path-label">PREVIOUS MODULE</span>

[Module 07: Model Evaluation and Validation](../module-07/index.md)

</div>

<div markdown>

<span class="path-label">NEXT DEVELOPMENT STAGE</span>

[Check what is published and what is still planned](../curriculum/development-status.md)

</div>

</div>


*Module 09 is a roadmap outline, not a published teaching package. Complete the Module 08 capstone before selecting the next topic.*
