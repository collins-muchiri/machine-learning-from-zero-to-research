# Module 08 lessons: Unsupervised Learning

> **New to this material?** Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with mathematical notation, formulas, technical vocabulary and code examples.

Unsupervised analysis is exploratory and assumption-dependent. It can reveal patterns worth investigating, but a clustering algorithm does not prove that natural groups exist. Work through the data representation and validation decisions before interpreting any cluster.

Use the notebooks after the corresponding lessons. Keep an experiment log containing the feature set, scaling method, distance, algorithm, parameters, random seed, validation measures and interpretation limits.


## Visual roadmap

Use this map to see how the module's ideas connect. Read the explanation, trace the example, run the linked practical, attempt the questions, and record one limitation before moving on.

~~~mermaid
flowchart TD
 A[Frame an exploratory question] --> B[Choose features and representation]
 B --> C[Scale and inspect distance assumptions]
 C --> D[Compare clustering or anomaly methods]
 D --> E[Check internal scores and stability]
 E --> F[Profile groups in original units]
 F --> G[Communicate uncertainty and limits]
~~~

![Three illustrative groups of points and isolated observations representing possible noise.](../assets/learning/module-08-cluster-structure.svg)

*Clusters depend on the features, distance and algorithm. Treat discovered groups as hypotheses to investigate, not automatic real-world categories.*

**Follow-up materials:** [Worked examples](worked-examples.md) | [Exercises and solutions](exercises-solutions.md) | [Case study](case-study.md) | [Assessment](assessment.md) | [Project brief](project.md)  
**Practical notebooks:** [Notebook 1](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/22_clustering_methods.ipynb) | [Notebook 2](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/23_dimensionality_reduction.ipynb) | [Notebook 3](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/24_unsupervised_capstone.ipynb)


## Lesson 1: Unsupervised problem framing and discovery objectives

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


### Learning objectives
- Distinguish clustering, dimensionality reduction, density estimation and anomaly detection.
- Define an unsupervised discovery question.
- Explain why clusters are not automatically real-world categories.

### Concept and intuition
Unsupervised learning operates without a target variable supplied to the algorithm. Clustering groups observations according to a similarity rule. Dimensionality reduction creates a lower-dimensional representation. Density estimation models where observations are concentrated. Anomaly detection identifies observations that differ from a learned pattern.

The question should guide the method. "Find the true types of service sites" assumes categories exist. "Explore whether service profiles show repeatable patterns across a selected set of indicators" is a more defensible exploratory question. The feature set defines what similarity means. Excluding or including a feature can change the discovered groups.

### Worked example
Suppose two service sites have similar monthly request volume but very different travel distance, case complexity and follow-up rates. A clustering model using request volume alone may group them together. A model using all six indicators may separate them. Neither result is universally correct; each answers a different question about similarity.

### Guided practice
Write an unsupervised question for service-site profiling. Define the observation unit, intended users, variables available, analytical purpose and possible misuse. List two alternative feature sets and predict how they might change the grouping.

### Knowledge check
1. How does clustering differ from dimensionality reduction?
2. Why is the term "true cluster" usually too strong without external evidence?
3. What decisions should be made before selecting a clustering algorithm?

## Lesson 2: Representation, scaling, distance and data quality

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


### Learning objectives
- Explain why representation and feature scaling affect distance-based learning.
- Compare Euclidean and Manhattan distance conceptually.
- Identify the effects of skew, outliers, missingness and redundant variables.
- Choose a scaling strategy based on the data and algorithm.

### Concept and intuition
Many clustering algorithms rely on distances. If monthly volume ranges from 0 to 1,000 while a follow-up rate ranges from 0 to 1, unscaled Euclidean distance will often be dominated by volume. Standardisation gives features comparable variance, while robust scaling uses medians and quantiles and can reduce the influence of extreme values. Scaling is not neutral: it changes the geometry and therefore the meaning of similarity.

Euclidean distance uses squared coordinate differences. Manhattan distance sums absolute coordinate differences. Correlated or duplicated features can be counted multiple times. Categorical data require an appropriate encoding and distance; arbitrary integer codes can create false numeric ordering.

### Worked example
Two sites differ by 200 requests and 0.2 in a follow-up rate. Under raw Euclidean distance, the request difference contributes 40,000 to squared distance while the rate difference contributes only 0.04. After standardisation, both differences are expressed relative to their observed spread. The resulting neighbourhoods may be very different.

### Guided practice
In Notebook 22, compare K-means on raw features with K-means after StandardScaler. Record how inertia, silhouette and cluster sizes change. Try RobustScaler and explain which features become influential.

### Knowledge check
1. Why can raw Euclidean distance be misleading for features with different units?
2. Does standardisation guarantee that every feature is equally important?
3. How can duplicated or strongly correlated variables affect clustering?

## Lesson 3: K-means and choosing the number of clusters

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


### Learning objectives
- Explain the K-means objective and centroid updates.
- Describe the assumptions and limitations of K-means.
- Compare initialisations and interpret inertia.
- Use elbow and silhouette analysis without treating either as a definitive answer.

### Concept and intuition
K-means assigns each point to the nearest centroid, recomputes each centroid as the mean of its assigned observations, and repeats until convergence. Its objective is the within-cluster sum of squared distances (inertia). It favours compact, roughly convex and similarly scaled clusters. It requires the number of clusters in advance and can be sensitive to outliers, scale and initialisation.

Inertia always decreases or stays the same as the number of clusters increases, so the minimum inertia alone cannot choose K. The elbow plot looks for diminishing returns. Silhouette measures relative within-cluster cohesion and nearest-cluster separation, but it also favours certain cluster shapes. Domain usefulness, stability and simplicity matter too.

### Worked example
A K-means run with K=2 has inertia 1,400; K=3 has 920; K=4 has 730; K=5 has 660. The reductions are 480, 190 and 70. This may suggest diminishing returns after K=4, but the result should be checked for cluster stability, size and interpretability rather than accepted from the elbow alone.

### Guided practice
Fit K-means for K from 2 to 8 with repeated random seeds. Plot inertia and silhouette. Record empty or tiny groups and inspect centroids in original feature units.

### Knowledge check
1. What does inertia measure?
2. Why does inertia not provide a standalone choice of K?
3. What kinds of cluster geometry can make K-means unsuitable?

## Lesson 4: Hierarchical clustering and linkage

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


### Learning objectives
- Explain agglomerative clustering and dendrograms.
- Compare single, complete, average and Ward linkage.
- Interpret a cut through a hierarchy.
- Describe computational considerations and sensitivity to distance.

### Concept and intuition
Agglomerative clustering begins with one cluster per observation and repeatedly merges the closest pair according to a linkage rule. Single linkage uses the closest pair of points and can chain long structures. Complete linkage uses the furthest pair and tends to create compact groups. Average linkage averages pairwise distances. Ward linkage merges clusters that produce the smallest increase in within-cluster variance and is associated with Euclidean geometry.

A dendrogram visualises the merge sequence. Choosing a horizontal cut creates a partition, but the cut height is a modelling decision. Hierarchical methods can be expensive for large datasets and are sensitive to representation and distance choices.

### Worked example
Four points lie at 0, 1, 3 and 8 on a line. Single linkage can merge 0 with 1, then 3 with that group if the nearest gap is small. Complete linkage waits until the maximum distance between groups is acceptable. The two methods can produce different hierarchies from the same points.

### Guided practice
Fit agglomerative clustering with Ward, complete and average linkage in Notebook 22. Compare cluster sizes and silhouette. Draw a small dendrogram for a sample of observations and explain what a selected cut means.

### Knowledge check
1. How does Ward linkage differ from single linkage?
2. Why can a dendrogram be cut at more than one useful height?
3. What limits hierarchical clustering on large datasets?

## Lesson 5: Density-based clustering with DBSCAN and OPTICS

**Source basis:** [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18); [Ester et al. (1996)](references.md#ester-1996).


### Learning objectives
- Explain core points, border points and noise in DBSCAN.
- Interpret epsilon and minimum-sample parameters.
- Compare density-based and centroid-based assumptions.
- Explain why a density method may label many points as noise.

### Concept and intuition
DBSCAN finds dense regions separated by low-density areas. Epsilon defines a neighbourhood radius, and min_samples defines how many nearby observations are needed for a core point. Border points are connected to a core region but are not themselves core points. Points not assigned to a dense region are labelled noise, commonly as -1.

DBSCAN can identify irregularly shaped clusters and does not require K. Its performance depends strongly on feature scale and epsilon. A single global density threshold can struggle when clusters have different densities. OPTICS orders observations to represent density structure across a range of neighbourhood radii and can be useful when one epsilon is inadequate.

### Worked example
Suppose six points form a tight group and six others form a looser group. An epsilon that captures the tight group may label the loose group as noise. Increasing epsilon may merge the two groups. The number of clusters and noise points therefore needs to be interpreted as a function of parameters, not as a fixed property of the data.

### Guided practice
Use the two-moons data in Notebook 22. Compare K-means and DBSCAN. Change epsilon and min_samples, recording cluster count, noise fraction and silhouette on non-noise points.

### Knowledge check
1. What distinguishes a core point from a border point?
2. Why should DBSCAN noise not automatically be interpreted as data errors?
3. What is one reason OPTICS may help when density varies?

## Lesson 6: Gaussian mixture models and expectation maximisation

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


### Learning objectives
- Distinguish hard cluster labels from probabilistic membership.
- Explain Gaussian mixture components and covariance assumptions.
- Describe the expectation and maximisation steps.
- Interpret component probabilities cautiously.

### Concept and intuition
A Gaussian mixture model represents data as a weighted sum of Gaussian components. Each observation has a posterior responsibility for each component. The expectation step calculates these responsibilities using the current parameters. The maximisation step updates mixture weights, means and covariance matrices. These steps repeat until convergence or a stopping rule is met.

Unlike K-means, a mixture model provides soft membership probabilities and can represent ellipsoidal components depending on covariance type. It assumes a Gaussian mixture structure and can converge to local optima. Component count can be explored using information criteria such as AIC and BIC, but these are not guarantees of substantive meaning.

### Worked example
An observation has posterior component probabilities [0.05, 0.70, 0.25]. The maximum-probability component is 2, but the observation has meaningful uncertainty between components 2 and 3. Reporting only the hard label hides this ambiguity.

### Guided practice
Fit GaussianMixture models for 2–7 components. Compare AIC, BIC and silhouette of hard assignments. Plot the posterior membership confidence and identify ambiguous observations.

### Knowledge check
1. What is updated in the E-step?
2. What parameters are updated in the M-step?
3. Why might a soft membership vector be more informative than a single cluster label?

## Lesson 7: PCA, SVD and variance-preserving representations

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18); [Jolliffe and Cadima (2016)](references.md#jolliffe-cadima-2016).


### Learning objectives
- Explain PCA as a linear projection to orthogonal directions of high variance.
- Interpret principal components and explained variance.
- Connect PCA to singular value decomposition.
- Distinguish variance preservation from preservation of task-relevant information.

### Concept and intuition
PCA centres the data and finds orthogonal directions that successively maximise projected variance. It can be computed through eigendecomposition of a covariance matrix or singular value decomposition of the centred data matrix. Scaling before PCA is important when variables use different units or have very different variances.

Explained variance describes how much total variance each component captures. It does not guarantee that a component is meaningful or that low-variance information is unimportant. Principal components are combinations of original variables; inspect loadings to understand which variables contribute.

### Worked example
If PC1 explains 45% of total variance and PC2 explains 25%, the first two components retain 70% of total variance. This does not mean 70% of the information relevant to every future question is retained. Rare but important signals may lie in later components.

### Guided practice
In Notebook 23, standardise the synthetic profile features, fit PCA, plot explained variance and cumulative variance, then inspect component loadings. Compare with PCA on unscaled features and explain the difference.

### Knowledge check
1. Why are principal components orthogonal?
2. What does explained variance quantify?
3. Why is it possible to lose an important signal when retaining only high-variance components?

## Lesson 8: Manifold learning and visual exploration

**Source basis:** [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


### Learning objectives
- Explain the difference between linear and nonlinear dimensionality reduction.
- Describe the aim of t-SNE and Isomap.
- Identify parameter sensitivity and visualisation limitations.
- Avoid treating a 2D plot as proof of cluster structure.

### Concept and intuition
Many high-dimensional datasets lie near lower-dimensional nonlinear structures. Manifold methods seek low-dimensional representations that preserve selected neighbourhood or geodesic relationships. Isomap estimates geodesic distances using a neighbourhood graph. t-SNE constructs probability distributions over local similarities and seeks a low-dimensional representation that preserves those local relationships.

t-SNE is primarily a visualisation tool. Distances between separated islands, cluster sizes and global geometry should not be interpreted as faithfully as local neighbourhoods. Results depend on perplexity, initialisation, random seed and sampling. A visual gap is not evidence of a meaningful category.

### Worked example
Two t-SNE runs on the same observations may rotate, reflect or rearrange the visual layout while retaining local neighbour structure. Comparing the visual coordinates directly is therefore inappropriate. Compare neighbourhood consistency and use the original feature space for substantive cluster validation.

### Guided practice
Create 2D PCA and t-SNE embeddings. Change perplexity and random seed. Record which local neighbourhoods remain similar and which global patterns change. Label the chart explicitly as exploratory visualisation.

### Knowledge check
1. Which type of structure does t-SNE prioritise?
2. Why should inter-island distance in t-SNE not be overinterpreted?
3. How does Isomap use a neighbourhood graph?

## Lesson 9: Outlier detection and novelty detection

**Source basis:** [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


### Learning objectives
- Distinguish outlier detection from novelty detection.
- Explain Isolation Forest and Local Outlier Factor.
- Interpret contamination as an assumption or operating parameter.
- Plan human review for anomaly flags.

### Concept and intuition
Outlier detection searches for unusual observations within a dataset that may itself contain anomalies. Novelty detection learns a reference distribution from data assumed mostly normal, then evaluates new observations. Isolation Forest isolates observations using random partition trees; unusual observations tend to be isolated in fewer splits. Local Outlier Factor compares the local density of an observation with that of its neighbours.

Both methods are sensitive to feature selection, scaling, neighbourhood size and contamination settings. An anomaly score is a prioritisation signal, not evidence of fraud, misconduct, poor quality or individual risk. Anomaly flags should be investigated with context and an appeal or correction pathway.

### Worked example
A service profile with very high request volume and extremely low follow-up may be flagged as unusual. This could reflect a data-entry problem, a seasonal event, a distinct but legitimate service model or a feature-timing mismatch. The flag gives a review question, not a verdict.

### Guided practice
Use Notebook 24 to compare Isolation Forest and Local Outlier Factor against injected synthetic anomalies. Change contamination and neighbourhood size. Record false positives and false negatives and write a review protocol for flagged cases.

### Knowledge check
1. How does novelty detection differ from outlier detection?
2. What does contamination control?
3. Why should an anomaly flag never be treated as a final decision?

## Lesson 10: Internal and external cluster validation

**Source basis:** [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18); [Rousseeuw (1987)](references.md#rousseeuw-1987).


### Learning objectives
- Distinguish internal and external cluster evaluation.
- Interpret silhouette, Calinski-Harabasz and Davies-Bouldin scores.
- Use ARI or NMI only when independent reference labels exist.
- Explain the effects of noise points and unequal cluster geometry.

### Concept and intuition
Internal measures assess the geometry of a clustering without reference labels. Silhouette compares within-cluster cohesion with the nearest alternative cluster. Calinski-Harabasz compares between-cluster and within-cluster dispersion. Davies-Bouldin summarises similarity between clusters. They encode preferences for certain shapes and densities; no single score defines a universally correct clustering.

External metrics compare predicted partitions with reference labels, if such labels are available and are appropriate for the purpose. Adjusted Rand Index (ARI) and Normalised Mutual Information (NMI) can evaluate agreement while accounting for label permutations. Do not supply reference labels to the algorithm and then describe the result as unsupervised discovery. For DBSCAN, noise treatment must be stated.

### Worked example
Two methods produce silhouette scores 0.48 and 0.42. The higher score suggests more compact separation under the silhouette geometry, but the lower-scoring method may better represent irregular density-connected shapes. Inspect cluster sizes, noise, stability and the analytical question before selecting a method.

### Guided practice
Compare all clusterers in Notebook 22 using silhouette, Calinski-Harabasz, Davies-Bouldin, ARI and NMI. Explain which scores are internal and which rely on synthetic reference labels. Repeat internal scoring with DBSCAN noise points excluded and report the exclusion rule.

### Knowledge check
1. Which of these measures requires reference labels: silhouette, Davies-Bouldin or ARI?
2. Why can internal metrics favour compact convex clusters?
3. What must be disclosed when noise points are excluded from a metric?

## Lesson 11: Stability, sensitivity and cluster profiling

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


### Learning objectives
- Assess stability across random seeds and subsamples.
- Conduct sensitivity analysis for scaling, features and model parameters.
- Profile clusters using original variables.
- Explain why labels and cluster numbers may change across runs.

### Concept and intuition
A useful discovery should not depend entirely on one arbitrary seed or small parameter change. Stability can be examined by rerunning algorithms over random initialisations or subsamples and comparing assignments using ARI. Because cluster labels can be permuted, compare partitions rather than numeric label values. For density methods, changes in noise assignment and cluster count also matter.

Cluster profiling returns the features that characterise each discovered group. Use medians, quantiles and distributions in original units, not only centroids in scaled feature space. Report group sizes and uncertainty. Profiles support interpretation but do not establish causes or immutable types.

### Worked example
A K-means model finds four clusters under one seed and four under another. The label numbers may be different, but ARI can quantify agreement between partitions. If ARI is low, the assignment is unstable even though the number of clusters is identical.

### Guided practice
Fit K-means over 10 seeds and compare pairwise ARI. Repeat after removing one feature and after applying RobustScaler. Profile the resulting clusters using original units and write down which interpretations remain stable.

### Knowledge check
1. Why is ARI useful for comparing partitions with permuted labels?
2. How can cluster stability be tested?
3. Why should cluster profiles use original feature units?

## Lesson 12: Responsible discovery and capstone reporting

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


### Learning objectives
- Communicate clusters as exploratory analytical outputs.
- Document feature choices, model settings and validation limitations.
- Identify privacy, fairness and re-identification risks in group profiling.
- Present findings and non-findings in a reproducible report.

### Concept and intuition
Unsupervised outputs can affect how people or places are described, served or prioritised. Clusters may reflect service access, measurement quality, resource constraints or historic decisions rather than intrinsic properties of a group. Sensitive attributes can be inferred indirectly. Small clusters may be identifiable even when direct identifiers are removed.

A responsible report explains what the algorithm did, what it did not establish, how results changed under alternatives, and who should review any operational use. Clustering should not silently determine eligibility, penalties, resource exclusion or individual-level decisions.

### Worked example
A cluster contains sites with low completion and high workload. Calling it "poor-performing sites" assigns blame without evidence. A more neutral profile is "high-workload, lower-completion pattern in this dataset". Further analysis should examine capacity, case complexity, measurement timing and operational context before any intervention.

### Guided practice
Complete the capstone report with a methods section, validation table, cluster profiles, anomaly review notes, sensitivity analysis and a responsible-use section. Add a paragraph describing at least one plausible alternative interpretation.

### Knowledge check
1. Why should cluster labels avoid judgemental or causal language?
2. What risks arise from very small clusters?
3. Which evidence is required before a discovered pattern informs operational decisions?

## Module completion checklist

- [ ] I can distinguish clustering, representation learning and anomaly detection.
- [ ] I can explain how features, scale and distance shape the result.
- [ ] I can compare K-means, hierarchical, density-based and mixture approaches.
- [ ] I can interpret PCA and nonlinear embeddings with appropriate caveats.
- [ ] I can distinguish outlier detection from novelty detection.
- [ ] I can evaluate clusters using internal and external evidence appropriately.
- [ ] I can measure sensitivity and stability.
- [ ] I can profile groups in original feature units.
- [ ] I can communicate uncertainty and prevent harmful overinterpretation.

**References:** See the [module bibliography and lesson-to-source map](references.md) for verified publication details and topic-specific source links.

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
