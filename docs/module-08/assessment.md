# Module 08 assessment and marking rubric

## Assessment structure

| Component | Points | Evidence |
|---|---:|---|
| Problem framing, data audit and representation | 20 | Discovery brief, feature audit, scaling rationale |
| Clustering algorithm comparison | 20 | At least three methods, parameter log and cluster-size comparison |
| Dimensionality reduction and anomaly detection | 20 | PCA/t-SNE analysis and outlier-screening report |
| Cluster validation and stability analysis | 20 | Internal/external metrics and sensitivity results |
| Final reproducible report and responsible interpretation | 20 | Executable notebooks, profiles, limitations and safeguards |
| **Total** | **100** | |

## Knowledge assessment

1. Distinguish clustering, dimensionality reduction and anomaly detection.
2. Explain how standardisation changes distance calculations.
3. Derive the K-means inertia objective and explain why it decreases with K.
4. Compare single, complete and Ward linkage.
5. Explain DBSCAN's core, border and noise points.
6. Describe expectation and maximisation in a Gaussian mixture model.
7. Explain PCA and the meaning of explained variance.
8. Explain why t-SNE is primarily a visualisation method.
9. Distinguish outlier detection from novelty detection.
10. Distinguish internal and external cluster validation.
11. Explain why cluster stability and sensitivity should be assessed.
12. Describe ethical risks of operationalising unsupervised group labels.

## Practical assessment

Learners must:

- Define a discovery problem and document the feature representation.
- Apply and justify appropriate scaling.
- Compare at least three clustering approaches.
- Use internal validation measures and state their assumptions.
- Use reference labels only for external validation after model fitting.
- Fit PCA and a nonlinear visual embedding and interpret them cautiously.
- Apply one anomaly detector and define a human review procedure.
- Test stability across multiple seeds or perturbations.
- Profile clusters using original feature units.
- Report limitations, privacy risks and prohibited interpretations.

## Marking rubric

| Criterion | Excellent | Competent | Developing | Points |
|---|---|---|---|---:|
| Problem framing and representation | Question and features justified; data quality, scale and distance assumptions explicit | Main choices documented | Algorithm chosen before question or feature audit absent | 20 |
| Algorithm comparison | At least three distinct assumptions compared with reproducible parameters | Two or more methods compared | One method or no assumptions discussion | 20 |
| Representation and anomaly analysis | PCA interpretation, nonlinear visualisation caveats and anomaly review protocol | Core analyses present | Embedding treated as proof or anomalies treated as facts | 20 |
| Validation and stability | Internal/external evidence separated; sensitivity and stability quantified | Metrics and one stability check reported | Single metric or external labels used to fit | 20 |
| Reproducibility and responsibility | Clean execution, neutral cluster profiles, privacy and limitations documented | Mostly reproducible report | Unsupported causal or judgemental claims | 20 |

## Performance levels

- **90–100, Advanced:** Method assumptions are explicit, several approaches are compared, structure is stress-tested and conclusions are cautious and useful.
- **75–89, Proficient:** Sound data representation, algorithm comparison and evaluation, with minor gaps in sensitivity or interpretation.
- **60–74, Developing:** A working analysis exists but relies heavily on one method or metric and has limited robustness evidence.
- **Below 60, Not yet competent:** Feature design is unjustified, validation is misleading, reference labels are used as fitting targets, or the report makes unsupported claims.

## Feedback and resubmission

Feedback should identify the representation, method assumption or validation issue that needs correction. Learners may revise feature selection, scaling, algorithm parameters and interpretation. A high silhouette score does not compensate for a poorly framed problem or harmful use of the results.

## Academic integrity and responsible reporting

Use the provided synthetic data or data whose terms permit the intended use. Disclose preprocessing, algorithm parameters, random seeds and code adaptations. Never claim that injected anomalies reproduce real-world fraud or misconduct. Do not use discovered clusters to determine access, eligibility, penalties or individual risk.
