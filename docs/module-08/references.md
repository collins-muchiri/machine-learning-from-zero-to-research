# Module 08 references and source map

These sources support clustering, density-based methods, dimensionality reduction, anomaly detection and cluster validation.

## References

### 1. James et al. (2023): *An Introduction to Statistical Learning with Applications in Python* {#james-2023}

James, G., Witten, D., Hastie, T., Tibshirani, R., & Taylor, J. (2023). *An Introduction to Statistical Learning: With Applications in Python*. Springer. <https://doi.org/10.1007/978-3-031-38747-0>.

**Relevant material:** unsupervised learning, clustering, principal component analysis and high-dimensional data.

### 2. scikit-learn Developers: *User Guide, 1.8.0* {#sklearn-guide-18}

scikit-learn Developers. (2026). *scikit-learn 1.8.0 User Guide*. <https://scikit-learn.org/1.8/user_guide.html>.

**Relevant material:** clustering, mixture models, dimensionality reduction, novelty detection, outlier detection and evaluation tools.

### 3. Rousseeuw (1987): “Silhouettes: A Graphical Aid to the Interpretation and Validation of Cluster Analysis” {#rousseeuw-1987}

Rousseeuw, P. J. (1987). Silhouettes: A graphical aid to the interpretation and validation of cluster analysis. *Journal of Computational and Applied Mathematics, 20*, 53–65. <https://doi.org/10.1016/0377-0427(87)90125-7>.

**Relevant material:** silhouette width and internal cluster validation.

### 4. Ester et al. (1996): “A Density-Based Algorithm for Discovering Clusters in Large Spatial Databases with Noise” {#ester-1996}

Ester, M., Kriegel, H.-P., Sander, J., & Xu, X. (1996). A density-based algorithm for discovering clusters in large spatial databases with noise. In *Proceedings of the Second International Conference on Knowledge Discovery and Data Mining*, 226–231. <https://cdn.aaai.org/KDD/1996/KDD96-037.pdf>.

**Relevant material:** DBSCAN, density-based cluster structure and noise points.

### 5. Jolliffe and Cadima (2016): “Principal Component Analysis: A Review and Recent Developments” {#jolliffe-cadima-2016}

Jolliffe, I. T., & Cadima, J. (2016). Principal component analysis: A review and recent developments. *Philosophical Transactions of the Royal Society A, 374*(2065), 20150202. <https://doi.org/10.1098/rsta.2015.0202>.

**Relevant material:** PCA and dimensionality reduction.

## Lesson-to-source map

| Lesson | Topic | Source basis |
|---|---|---|
| 1 | Unsupervised learning and problem framing | [1], [2] |
| 2 | K-means and centroid-based clustering | [1], [2] |
| 3 | Hierarchical clustering and distance | [1], [2] |
| 4 | Density-based clustering and DBSCAN | [2], [4] |
| 5 | Gaussian mixture models and soft assignments | [1], [2] |
| 6 | Dimensionality reduction and PCA | [1], [2], [5] |
| 7 | Cluster validation and silhouette analysis | [2], [3] |
| 8 | Anomaly and novelty detection | [2] |
| 9 | Comparing clustering methods | [1], [2], [3], [4] |
| 10 | Practical clustering workflows | [1], [2] |
| 11 | Stability, sensitivity and cluster profiling | [1], [2] |
| 12 | Responsible discovery and capstone reporting | [1], [2] |

## Audit note

Publisher, original proceedings and official scikit-learn records were checked on 7 December 2026. A clustering score is not evidence that a discovered group is meaningful or fair; the lesson's limitations and context-specific validation remain necessary.
