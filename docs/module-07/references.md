# Module 07 references and source map

These references support validation design, cross-validation, leakage prevention, metrics, probability calibration, robustness, distribution shift and evaluation reporting.

## References

### 1. James et al. (2023): *An Introduction to Statistical Learning with Applications in Python* {#james-2023}

James, G., Witten, D., Hastie, T., Tibshirani, R., & Taylor, J. (2023). *An Introduction to Statistical Learning: With Applications in Python*. Springer. <https://doi.org/10.1007/978-3-031-38747-0>.

**Relevant material:** resampling, model selection, cross-validation, performance measures, bootstrap and model evaluation.

### 2. scikit-learn Developers: *User Guide, 1.8.0* {#sklearn-guide-18}

scikit-learn Developers. (2026). *scikit-learn 1.8.0 User Guide*. <https://scikit-learn.org/1.8/user_guide.html>.

**Relevant material:** cross-validation, scoring, model selection, threshold tuning, calibration, pipelines and common pitfalls.

### 3. Guo et al. (2017): “On Calibration of Modern Neural Networks” {#guo-2017}

Guo, C., Pleiss, G., Sun, Y., & Weinberger, K. Q. (2017). On calibration of modern neural networks. *Proceedings of the 34th International Conference on Machine Learning*, PMLR 70, 1321–1330. <https://proceedings.mlr.press/v70/guo17a.html>.

**Relevant material:** probability calibration and temperature scaling. The paper focuses on neural networks; it should not be treated as the source for every calibration method.

### 4. Gneiting and Raftery (2007): “Strictly Proper Scoring Rules, Prediction, and Estimation” {#gneiting-raftery-2007}

Gneiting, T., & Raftery, A. E. (2007). Strictly proper scoring rules, prediction, and estimation. *Journal of the American Statistical Association, 102*(477), 359–378. <https://doi.org/10.1198/016214506000001437>.

**Relevant material:** probabilistic forecast scoring and the rationale for proper scoring rules.

## Lesson-to-source map

| Lesson | Topic | Source basis |
|---|---|---|
| 1 | Validation design and data leakage | [1], [2] |
| 2 | Holdout and cross-validation strategies | [1], [2] |
| 3 | Classification and regression metrics | [1], [2] |
| 4 | Thresholds and decision costs | [1], [2] |
| 5 | Probability calibration | [2], [3] |
| 6 | Proper scoring and uncertainty-aware evaluation | [2], [4] |
| 7 | Error analysis and model comparison | [1], [2] |
| 8 | Evaluation under operational constraints | [1], [2] |
| 9 | Experimental design for model evaluation | [1], [2] |
| 10 | Confidence intervals and uncertainty in metrics | [1], [4] |
| 11 | Subgroup robustness, sensitivity and distribution shift | [1], [2] |
| 12 | Reproducible evaluation reports and capstone defence | [1], [2], [4] |

## Audit note

The Springer book record, official scikit-learn guide, PMLR proceedings page and JASA DOI record were checked on 7 December 2026. The mapping is indicative. Claims about specific metric assumptions, confidence intervals and subgroup comparisons should receive more granular references in the relevant lesson paragraphs.
