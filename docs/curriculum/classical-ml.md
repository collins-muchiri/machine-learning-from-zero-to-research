# Stage 2: Classical machine learning

> **Teaching status:** Modules 06–13 have complete teaching packages in the repository. Modules 06–12 are published; Module 13 is under review on a feature branch. See the [development status](development-status.md).

This stage develops modelling judgement. The emphasis is not on collecting algorithms, but on understanding assumptions, building baselines, choosing validation designs and interpreting model behaviour.

## Module 06: Supervised Learning

**Prerequisites:** Modules 01–05.  
**Duration:** Four weeks.  
**Purpose:** Learn supervised regression and classification, understand classical algorithms and build reproducible prediction pipelines.

### Lessons
1. Supervised learning, objectives, empirical risk and generalisation
2. Linear regression, least squares, coefficients and residuals
3. Regularisation: ridge, lasso and elastic net
4. Logistic regression, log odds, probabilities and multiclass extensions
5. k-nearest neighbours, distance functions and feature scaling
6. Naive Bayes and conditional independence
7. Decision trees, impurity, split selection and complexity controls
8. Support vector machines, maximum margins and kernels
9. Generalised linear models, including Poisson regression for counts
10. Probability calibration, classification thresholds and decision costs
11. Multiclass prediction and leakage-safe preprocessing pipelines
12. Responsible supervised modelling, error analysis and project communication

**Practical notebooks:** Supervised regression; supervised classification; integrated supervised learning capstone.

**Core models:** Dummy baselines, OLS, ridge, lasso, elastic net, logistic regression, KNN, Gaussian Naive Bayes, decision trees and RBF support vector classification.

**Capstone:** Fit a regression model for synthetic service-demand counts and a classifier for synthetic referral-completion labels. Compare baselines and alternatives, inspect residuals or classification errors, explore thresholds and prepare model documentation.

**Assessment:** Mathematical reasoning, regression, classification, comparative modelling, reproducibility and responsible-use reporting.

**Exit evidence:** A tested model comparison report that states targets, features, assumptions, metrics, intended use and limitations.

**Teaching materials:** [Complete Module 06 lessons, worked examples, exercises, case study, assessment and capstone](../module-06/index.md).

## Module 07: Model Evaluation and Validation

**Status:** Published teaching package.  
**Prerequisites:** Module 06: Supervised Learning.  
**Duration:** Four weeks (40–48 hours).  
**Purpose:** Design leakage-safe evaluation experiments that reflect the target deployment setting, and communicate performance, calibration, uncertainty and robustness honestly.

### Lessons
1. Evaluation goals, prediction units and generalisation
2. Holdout design and the roles of train, validation and test sets
3. K-fold, repeated and nested cross-validation
4. Grouped, temporal and spatial validation
5. Leakage mechanisms and safe preprocessing pipelines
6. Regression metrics and residual diagnostics
7. Classification metrics, ROC and precision-recall analysis
8. Decision thresholds, costs and utility
9. Probability calibration and proper scoring rules
10. Bootstrap uncertainty and paired model comparison
11. Subgroup robustness, sensitivity and distribution shift
12. Reproducible evaluation reports and capstone defence

**Practical notebooks:** Validation designs; metrics and calibration; robustness evaluation capstone.

**Core methods:** KFold, StratifiedKFold, GroupKFold, TimeSeriesSplit, leakage-safe pipelines, MAE, RMSE, R-squared, precision, recall, specificity, F1, ROC-AUC, average precision, Brier score, log loss, reliability diagrams and bootstrap intervals.

**Capstone:** Evaluate synthetic service-demand and referral-completion models under group-aware and future-period designs. Compare metrics, fit calibration without test leakage, choose thresholds on validation data, quantify uncertainty and investigate subgroup performance.

**Teaching materials:** [Complete Module 07 lessons, worked examples, exercises, case study, assessment and capstone](../module-07/index.md).

**Exit evidence:** A reproducible evaluation dossier with a justified split design, leakage audit, metric rationale, calibration analysis, uncertainty estimates, subgroup results and explicit limitations.

## Module 08: Unsupervised Learning

**Status:** Published teaching package.  
**Prerequisites:** Modules 01–07.  
**Duration:** Four weeks (40–48 hours).  
**Purpose:** Discover and evaluate structure without target labels. Compare clustering assumptions, representations, anomaly methods and stability evidence, and communicate patterns responsibly.

### Lessons
1. Unsupervised problem framing and discovery objectives
2. Representation, scaling, distance and data quality
3. K-means and choosing the number of clusters
4. Hierarchical clustering and linkage
5. Density-based clustering with DBSCAN and OPTICS
6. Gaussian mixture models and expectation maximisation
7. PCA, SVD and variance-preserving representations
8. Manifold learning and visual exploration
9. Outlier detection and novelty detection
10. Internal and external cluster validation
11. Stability, sensitivity and cluster profiling
12. Responsible discovery and capstone reporting

**Practical notebooks:** Clustering methods; dimensionality reduction; unsupervised learning capstone.

**Core methods:** K-means, agglomerative clustering, DBSCAN, OPTICS concepts, Gaussian mixtures, PCA, t-SNE, Isomap, Isolation Forest, Local Outlier Factor, silhouette, Calinski-Harabasz, Davies-Bouldin, ARI, NMI and pairwise cluster stability.

**Capstone:** Discover synthetic service profiles, compare clustering algorithms, inspect PCA and nonlinear embeddings, detect injected anomalies, test stability and produce neutral original-unit cluster profiles.

**Teaching materials:** [Complete Module 08 lessons, worked examples, exercises, case study, assessment and capstone](../module-08/index.md).

**Exit evidence:** A reproducible discovery report that distinguishes internal and external validation, quantifies stability, documents feature choices and avoids unsupported natural-category or causal claims.

## Module 09: Ensemble Learning

**Status:** Published teaching package.  
**Prerequisites:** Modules 06–08, especially supervised learning and model evaluation.  
**Duration:** Four weeks (40–48 hours).  
**Purpose:** Understand how multiple learners can be combined, when ensemble methods reduce error, and how to compare predictive benefit with complexity, diversity and interpretability.

### Lessons
1. Bias, variance and prediction error
2. Model diversity and complementary errors
3. Bootstrap sampling and bagging
4. Random forests
5. Extremely randomised trees
6. Boosting principles
7. AdaBoost
8. Gradient boosting and modern gradient-boosting families
9. Stacking, blending and out-of-fold predictions
10. Feature importance and interpretation
11. Diversity diagnostics and ensemble comparison
12. Responsible model selection and reporting

**Practical notebooks:** Bagging and random forests; boosting and stacking; ensemble comparison capstone.

**Core methods:** BaggingRegressor, RandomForestRegressor, ExtraTreesRegressor, AdaBoostRegressor, GradientBoostingRegressor, StackingRegressor, cross-validation, permutation importance, MAE, RMSE and R-squared.

**Capstone:** Compare a linear baseline and a single tree with bagging, random forest, Extra Trees, AdaBoost, gradient boosting and stacking on deterministic synthetic nonlinear regression data. Assess accuracy, error diversity, feature importance, fit time and prediction latency.

**Teaching materials:** [Complete Module 09 lessons, worked examples, exercises, case study, assessment and capstone](../module-09/index.md).

**Exit evidence:** A reproducible ensemble-selection report that explains bias-variance behaviour, uses leakage-safe stacking, compares model skill and diversity, and justifies the selected model using performance and operational constraints.

## Module 10: Advanced Statistical and Probabilistic Learning

**Status:** Published teaching package. See the [complete Module 10 teaching package](../module-10/index.md).  
**Prerequisites:** Modules 04, 06, 07 and 09.  
**Duration:** Four weeks (40–48 hours).  
**Purpose:** Estimate probability models, update beliefs with evidence, generate predictive distributions, evaluate calibration and communicate uncertainty.

### Lessons
1. Probability models and random variables
2. Likelihood: how data support parameter values
3. Maximum likelihood estimation
4. Bayesian inference: prior, likelihood and posterior
5. Beta-Binomial updating by hand
6. Posterior predictive distributions
7. Confidence intervals, credible intervals and prediction intervals
8. Aleatoric and epistemic uncertainty
9. Probability calibration
10. Proper scoring rules: log loss and Brier score
11. Conformal prediction intervals
12. Communicating uncertainty for decisions

**Practical notebooks:** Likelihood and maximum likelihood; Bayesian updating and predictive uncertainty; calibration and conformal prediction.

**Core methods:** Bernoulli and Binomial likelihoods, maximum likelihood estimation, Beta-Binomial conjugate updating, posterior predictive simulation, Brier score, log loss, Gaussian negative log likelihood and split conformal intervals.

**Capstone:** Build a probabilistic service-demand forecast, report point estimates and uncertainty intervals, evaluate calibration and coverage, and communicate assumptions and operational limitations.

**Exit evidence:** A reproducible uncertainty report that distinguishes parameter uncertainty from outcome variability, states the meaning of each interval and checks the assumptions behind predictive coverage.

## Module 11: Advanced Optimisation

**Status:** Teaching package published. See the [complete Module 11 learning package](../module-11/index.md).

### Lessons
1. Numerical conditioning and stability
2. Stochastic and mini-batch gradient descent
3. Momentum and adaptive optimisers
4. Learning-rate schedules and warm-up
5. Coordinate descent and proximal methods
6. Second-order optimisation
7. Constrained and regularised optimisation
8. Multi-objective optimisation
9. Hyperparameter optimisation
10. Reproducible optimisation experiments

**Practical notebooks:** First-order and stochastic optimisation; proximal, second-order and constrained optimisation; multi-objective and hyperparameter experiments.

**Core methods:** Batch, stochastic and mini-batch gradient descent, momentum, AdaGrad, RMSProp, Adam, learning-rate schedules, coordinate descent, proximal gradient, Newton, BFGS, L-BFGS, projected gradient, constrained solvers, Pareto analysis, grid/random/successive-halving/Bayesian search.

**Capstone:** Build an optimisation benchmarking and model-training decision system using mathematical benchmarks and a synthetic supervised learning task.

**Teaching materials:** [Ten lessons, worked examples, exercises and solutions, case study, assessment, capstone, references and three practical notebooks](../module-11/index.md).

**Exit evidence:** Diagnose optimisation behaviour using objective histories, gradient norms, constraint violations, function evaluations and computational cost; defend an algorithm-selection decision using reproducible evidence.

## Module 12: Feature Engineering and Representation Learning

**Status:** In review. See the [complete Module 12 teaching package](../module-12/index.md).

### Lessons
1. Feature types and domain-informed design
2. Missing values and categorical encoding
3. Scaling, transformations and discretisation
4. Interaction and polynomial features
5. Feature selection and regularisation
6. Text and time-series feature construction
7. Leakage-safe preprocessing pipelines
8. Embeddings and learned representations
9. Representation evaluation and drift
10. Feature stores and reproducibility concepts

**Practical notebooks:** Feature types, missingness and encoding; transformations, interactions and temporal features; pipelines, embeddings, drift and manifests.

**Core methods:** Feature schemas, imputation, rare-category grouping, one-hot encoding, scaling, polynomial features, mutual information, correlation filtering, datetime features, TF-IDF, lag and rolling features, ColumnTransformer, Pipeline, truncated SVD, PSI and feature manifests.

**Capstone:** Build a reproducible feature-engineering and representation review for a defined prediction task, including a leakage-safe pipeline, representation comparison, drift review and versioned feature contract.

**Teaching materials:** [Ten lessons, worked examples, exercises and solutions, case study, assessment, capstone, references and three practical notebooks](../module-12/index.md).

**Exit evidence:** Demonstrate that feature transformations are fitted only on training data, temporal features respect prediction time, and the complete fitted representation is reusable at inference time.

## Module 13: Causal Machine Learning

### Lessons
1. Prediction versus causal inference
2. Potential outcomes and treatment effects
3. Directed acyclic graphs and causal assumptions
4. Confounding, selection bias and collider bias
5. Randomised experiments
6. Matching and propensity scores
7. Instrumental variables
8. Difference-in-differences
9. Regression discontinuity
10. Heterogeneous treatment effects and causal forests
11. Sensitivity analysis and unmeasured confounding
12. Communicating causal limitations

**Lab:** Analyse a carefully documented observational or experimental dataset. State the estimand and identification assumptions before fitting a model.

**Exit evidence:** A causal analysis that separates observed association, model-based adjustment and defensible causal claims.

**Module 13 teaching package (in review):** [Twelve causal-inference lessons, worked examples, exercises and solutions, a synthetic evaluation case study, assessment, capstone, references and three executable notebooks](../module-13/index.md).

## Stage 2 integrated project: Model selection under constraints

Build a predictive system for a clearly defined task. Compare a simple baseline with at least two alternatives, choose a valid evaluation design, perform error analysis, assess calibration or uncertainty where appropriate, and explain deployment constraints. Include a model card or equivalent documentation.
