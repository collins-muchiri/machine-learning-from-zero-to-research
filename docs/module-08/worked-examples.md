# Module 08 worked examples

## 1. Why scaling changes Euclidean distance

Two observations differ by 200 monthly requests and 0.2 in a follow-up rate. Raw squared Euclidean distance is:

\[
d^2 = 200^2 + 0.2^2 = 40000.04.
\]

The volume feature dominates. If the observed standard deviations are 100 requests and 0.1 rate units, standardised differences are 2 and 2, so squared distance becomes \(2^2+2^2=8\). Standardisation changes the geometry and implicitly changes the relative weighting of features. It is a modelling choice, not a neutral correction.

## 2. K-means inertia

Suppose four observations on a line are 1, 2, 8 and 9. With K=2, centroids at 1.5 and 8.5 minimise within-cluster squared distance:

- First cluster: \((1-1.5)^2+(2-1.5)^2=0.5\).
- Second cluster: \((8-8.5)^2+(9-8.5)^2=0.5\).
- Total inertia = 1.0.

With K=4, each point can be its own centroid and inertia is zero. The lower value is guaranteed when adding clusters; model usefulness requires other evidence.

## 3. Silhouette coefficient

For one observation, let a be its mean distance to points in its own cluster and b its mean distance to the nearest other cluster. Its silhouette is:

\[
s = \frac{b-a}{\max(a,b)}.
\]

If a=2 and b=5, s=(5-2)/5=0.6. If a=4 and b=3, s=(3-4)/4=-0.25. Positive values suggest the point is closer to its own cluster; negative values suggest it may be assigned to a neighbouring cluster. A high average silhouette does not prove that the clusters are substantively meaningful.

## 4. PCA explained variance

Suppose the first three PCA components explain 52%, 27% and 11% of total variance. Their cumulative explained variance is 52%, 79% and 90%. Retaining two components preserves 79% of total variance, but a low-variance direction may still contain rare but important information. Inspect loadings and the downstream analytical purpose before deciding how many components to retain.

## 5. Gaussian mixture membership

Suppose a fitted mixture model gives an observation probabilities [0.10, 0.25, 0.65]. The maximum-probability assignment is component 3, but 35% posterior membership remains assigned elsewhere. This is an uncertain boundary observation, not a certain member of a real-world category.

## 6. DBSCAN parameter sensitivity

DBSCAN defines a neighbourhood radius epsilon and minimum neighbour count min_samples. Smaller epsilon tends to increase noise points and may fragment a cluster. Larger epsilon may connect nearby density regions and merge clusters. Always report the parameters, cluster count, noise fraction and scaling method together.

## 7. Anomaly detector confusion counts

Suppose an injected anomaly benchmark contains 40 synthetic anomalies and a detector flags 50 cases. If 32 flagged cases are true injected anomalies:

- True positives = 32.
- False positives = 18.
- False negatives = 8.
- Precision = 32/50 = 0.64.
- Recall = 32/40 = 0.80.

Precision and recall describe agreement with the synthetic injection rule only. They do not establish performance on real operational anomalies.

## 8. Stability across clusterings

If two clustering runs assign 90% of observations to visually similar groups but renumber cluster identifiers, direct label equality is misleading. ARI compares pairs of observations that are grouped together or separately and is invariant to label permutations. ARI near 1 indicates similar partitions; values near 0 indicate agreement similar to chance under its adjustment.

## Practice

1. Explain how a duplicated feature can change distance-based clustering.
2. Why does a lower Davies-Bouldin score not automatically settle model selection?
3. Describe how to profile a cluster without assigning it a causal interpretation.
4. Explain why t-SNE visual islands should not be treated as validated clusters.



## Complete worked walkthroughs

### Walkthrough A: Calculate and interpret a silhouette value

For one observation, the average distance to observations in its own cluster is a = 2. The average distance to the nearest alternative cluster is b = 5.

The silhouette value is (b - a) / max(a, b) = (5 - 2) / 5 = 0.60.

A positive value indicates that the observation is, on average, closer to its assigned cluster than to the nearest alternative. A value near zero indicates a boundary case. A negative value suggests the observation may be closer to another cluster.

A mean silhouette score summarises these values, but it can favour compact, well-separated groups and does not prove that a segmentation is useful. Inspect cluster size, stability, feature profiles and operational meaning as well.

**Check:** A high silhouette value is not a substitute for checking the question, representation and limitations.

### Walkthrough B: See why scaling changes distance

Two observations differ by 200 units in monthly volume and 0.20 in a follow-up rate. Raw squared Euclidean distance is 200 squared + 0.20 squared = 40,000.04. Almost all of the distance comes from volume because the two features use very different scales.

After standardisation, a difference is expressed relative to the feature's standard deviation. If volume has a standard deviation of 100 and follow-up rate has a standard deviation of 0.10, the standardised differences are 2 and 2. The squared distance becomes 2 squared + 2 squared = 8.

Standardisation makes the two features comparable in spread, but it does not decide whether they should be equally important. Feature selection and scaling are substantive modelling choices that must be explained.
