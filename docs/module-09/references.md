# Module 09 references and source map

These references support bootstrap aggregation, random forests, boosting, stacking, prediction diversity and ensemble interpretation.

## References

### 1. James et al. (2023): *An Introduction to Statistical Learning with Applications in Python* {#james-2023}

James, G., Witten, D., Hastie, T., Tibshirani, R., & Taylor, J. (2023). *An Introduction to Statistical Learning: With Applications in Python*. Springer. <https://doi.org/10.1007/978-3-031-38747-0>.

**Relevant material:** tree-based methods, bagging, random forests, boosting and model interpretation.

### 2. Breiman (1996): “Bagging Predictors” {#breiman-bagging-1996}

Breiman, L. (1996). Bagging predictors. *Machine Learning, 24*, 123–140. <https://doi.org/10.1007/BF00058655>.

**Relevant material:** bootstrap aggregation and averaging or voting over predictors trained on bootstrap samples.

### 3. Breiman (2001): “Random Forests” {#breiman-random-forests-2001}

Breiman, L. (2001). Random forests. *Machine Learning, 45*, 5–32. <https://doi.org/10.1023/A:1010933404324>.

**Relevant material:** tree ensembles, random feature selection, strength, correlation and generalisation.

### 4. Friedman (2001): “Greedy Function Approximation: A Gradient Boosting Machine” {#friedman-2001}

Friedman, J. H. (2001). Greedy function approximation: A gradient boosting machine. *The Annals of Statistics, 29*(5), 1189–1232. <https://doi.org/10.1214/aos/1013203451>.

**Relevant material:** stagewise additive modelling and gradient boosting.

### 5. Wolpert (1992): “Stacked Generalization” {#wolpert-1992}

Wolpert, D. H. (1992). Stacked generalization. *Neural Networks, 5*(2), 241–259. <https://doi.org/10.1016/S0893-6080(05)80023-1>.

**Relevant material:** stacking and the use of a second-level learner to combine base learners.

## Lesson-to-source map

| Lesson | Topic | Source basis |
|---|---|---|
| 1 | Bias, variance and prediction error | [1], [3] |
| 2 | Model diversity: why different errors matter | [1], [3] |
| 3 | Bootstrap sampling and bagging | [1], [2] |
| 4 | Random forests | [1], [3] |
| 5 | Extremely randomised trees | [1] |
| 6 | Boosting: learn sequentially | [1], [4] |
| 7 | AdaBoost | [1] |
| 8 | Gradient boosting | [1], [4] |
| 9 | Stacking and blending | [1], [5] |
| 10 | Feature importance and interpretation | [1], [3] |
| 11 | Measuring diversity and comparing ensembles | [1], [3] |
| 12 | Responsible selection and reporting | [1] |

## Audit note

The Springer book record and the primary journal DOI records were checked on 7 December 2026. The lesson map identifies foundational literature; implementation-specific behaviour, feature-importance limitations and tuning practices should also cite the relevant library version and method documentation.
