# Module 08 exercises and worked solutions

## Exercise 1: Choose an unsupervised objective

A programme has no agreed label for service-site type but wants to explore whether site profiles differ.

1. Propose a defensible unsupervised question.
2. Name two different analytical objectives beyond clustering.
3. Explain why cluster labels should not be treated as an outcome truth.

### Solution
A defensible question is: "Do the selected service indicators exhibit repeatable patterns that can help analysts describe variation across sites?" Other objectives could include reducing correlated indicators into a compact representation or screening observations for unusual profiles. Cluster labels arise from selected features and algorithm assumptions; they are not ground-truth categories.

## Exercise 2: Scaling and distance

Feature A has standard deviation 200 and feature B has standard deviation 0.2. A pair of observations differs by 100 units on A and 0.1 on B.

1. Calculate raw squared Euclidean distance.
2. Calculate squared distance after standardising each feature by its stated standard deviation.
3. Explain the change.

### Solution
Raw squared distance is 100² + 0.1² = 10,000.01. Standardised differences are 100/200=0.5 and 0.1/0.2=0.5, giving 0.25+0.25=0.5. Scaling makes the features comparable relative to their spreads, but it also changes the meaning of similarity and must be justified.

## Exercise 3: K-means assumptions

List three data patterns that can make K-means a poor choice and suggest an alternative for each.

### Solution
Irregularly shaped density-connected groups may be better explored with DBSCAN or OPTICS. Strongly unequal cluster sizes or densities may challenge K-means and may require hierarchical or density-based approaches. Heavy outliers can distort centroids; robust preprocessing, trimming with a justified policy or anomaly screening may be appropriate. No alternative is universally best.

## Exercise 4: Linkage

Explain how single, complete and Ward linkage define the merge decision differently. Why may they produce different results?

### Solution
Single linkage uses the smallest distance between any two points across clusters; complete linkage uses the largest cross-cluster distance; Ward linkage merges the pair that produces the smallest increase in within-cluster sum of squares. They encode different geometric preferences, so the hierarchy changes.

## Exercise 5: DBSCAN noise

A DBSCAN result contains three clusters and 35% noise points.

1. What does the noise label mean?
2. Does it prove that the records are erroneous?
3. What sensitivity checks would you run?

### Solution
The noise label means a point was not assigned to a density-connected cluster under the chosen epsilon and min_samples. It does not prove that the record is an error; it could be a legitimate rare pattern. Check scaling, feature selection, parameter sensitivity, local density and domain context.

## Exercise 6: Gaussian mixture

An observation receives component probabilities [0.05, 0.47, 0.48].

1. Which component would a hard assignment choose?
2. Why is the assignment uncertain?
3. What should a report retain?

### Solution
A maximum-posterior hard assignment chooses component 3, but it differs from component 2 by only 0.01. Retain the full probability vector or an uncertainty summary and treat this as a boundary observation. Components do not automatically correspond to real categories.

## Exercise 7: PCA

PCA produces explained variance ratios [0.50, 0.25, 0.15, 0.10].

1. How much variance is explained by the first two components?
2. How many components are required to retain at least 90%?
3. Why does this not prove that 90% of task-relevant information remains?

### Solution
The first two explain 75%. The first three explain 90%. PCA preserves variance, not necessarily information relevant to a future decision or a rare but important pattern. Inspect loadings and the purpose of the representation.

## Exercise 8: t-SNE interpretation

A t-SNE plot shows three separated islands. Can this prove that the data contain three natural clusters? Explain.

### Solution
No. t-SNE prioritises local neighbourhood relationships and can rearrange global distances. Its result depends on perplexity, learning settings, sample and random seed. Compare local neighbourhoods across runs and validate structure in the original feature space with other evidence.

## Exercise 9: Internal and external metrics

Classify each metric as internal or external: silhouette, Davies-Bouldin, ARI and NMI.

### Solution
Silhouette and Davies-Bouldin are internal and do not require reference labels. ARI and NMI compare predicted partitions with reference labels and are external measures. External scores are only meaningful when the reference labels are independently defined and relevant.

## Exercise 10: Anomaly detection

A detector flags 100 observations, of which 60 match a synthetic anomaly flag. There are 80 synthetic anomalies in the data.

1. Calculate precision.
2. Calculate recall.
3. Give two reasons these metrics may not transfer to real deployment.

### Solution
Precision = 60/100=0.60. Recall = 60/80=0.75. Synthetic anomalies may be easier or different from real anomalies, and the injection proportion may not reflect real prevalence. Real labels may be incomplete and operational processes may change.

## Exercise 11: Stability

Two K-means runs produce identical cluster counts but ARI=0.35. Interpret the result.

### Solution
The number of clusters is the same, but observation assignments differ substantially. The solution is sensitive to initialisation or data geometry. Repeat initialisations, examine feature dependence and compare other representations or methods before interpreting the groups.

## Exercise 12: Responsible reporting

Rewrite "Cluster 2 contains poor-performing sites that should receive less support" in a defensible way.

### Solution
"Under the selected feature set and clustering configuration, Cluster 2 contains sites with higher workload and lower observed completion rates in this synthetic or study dataset. This descriptive pattern does not establish cause or justify reducing support. Review data quality, capacity constraints and operational context before proposing an intervention."

## Coding challenge

Using the service-profile dataset:

1. Standardise numeric features.
2. Fit K-means, agglomerative clustering and DBSCAN.
3. Calculate internal metrics and noise fraction.
4. Compare ARI/NMI with synthetic reference labels only after fitting.
5. Profile clusters in original units.
6. Repeat K-means over at least five seeds and calculate pairwise ARI.

## Reflection

- Which feature choices most changed the results?
- Which algorithm assumptions aligned best with the observed geometry?
- What evidence would make you reject a cluster interpretation?
