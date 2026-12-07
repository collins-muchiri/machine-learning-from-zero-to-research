# Module 06 lessons

> **New to this material?** Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with mathematical notation, formulas, technical vocabulary and code examples.

The module uses one consistent sequence: define the prediction problem, understand the learning principle, study the assumptions, fit a model, inspect its behaviour and communicate limits. The held-out test examples here are introductory; Module 07 develops rigorous validation.


## Visual roadmap

Use this map to see how the module's ideas connect. Read the explanation, trace the example, run the linked practical, attempt the questions, and record one limitation before moving on.

~~~mermaid
flowchart TD
 A[Define target and prediction time] --> B[Split data for the intended use]
 B --> C[Fit a simple baseline]
 C --> D[Fit candidate estimators]
 D --> E[Compare errors and assumptions]
 E --> F[Inspect probabilities and failure modes]
 F --> G[Prepare a validation plan]
~~~

![Two illustrative classes separated by a linear classification boundary.](../assets/learning/module-06-classification-boundary.svg)

*A decision boundary partitions the feature space. Its apparent fit must be tested on data not used to fit or tune the model.*

**Follow-up materials:** [Worked examples](worked-examples.md) | [Exercises and solutions](exercises-solutions.md) | [Case study](case-study.md) | [Assessment](assessment.md) | [Project brief](project.md)  
**Practical notebooks:** [Notebook 1](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/16_supervised_regression.ipynb) | [Notebook 2](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/17_supervised_classification.ipynb) | [Notebook 3](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/18_supervised_learning_capstone.ipynb)


## Week 1: Supervised learning and regression

### Lesson 1: Supervised learning, objectives and generalisation

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


**Objectives**

- Define a supervised learning problem using features X and target y.
- Distinguish regression from classification.
- Explain empirical risk minimisation and generalisation.

**Core concepts**

A supervised dataset contains pairs (x_i, y_i). A learning algorithm chooses a model f_hat from a class of candidate functions. The model is fitted using labelled training observations and later predicts y for a new x.

Regression predicts a numerical target, such as a service request count. Classification predicts a category, such as completed versus not completed. A feature is information available at prediction time; a target is the outcome being predicted. A record identifier is usually not a useful feature.

A loss function measures disagreement between a prediction and its target. Empirical risk is the average loss over observed training examples:

R_emp(f) = (1/n) sum_i L(y_i, f(x_i)).

The goal is not merely to minimise training loss. A useful model should perform on new observations drawn from the intended prediction setting. Model complexity, sample size, noise, feature quality and distribution changes affect generalisation.

**Worked example**

A dataset has three labelled examples: (hours=2, completed=0), (hours=4, completed=1) and (hours=5, completed=1). The feature matrix X contains the hours column and the target y contains the completion labels. A model learns a mapping from hours to completion probability. The record ID is not included as a predictor because it is only an identifier.

**Practical task**

Classify the two supplied Module 06 datasets as regression or classification. Identify target, predictor columns, observation grain and fields that should not enter X. Explain why prediction is not the same as causal explanation.

**Check your understanding**

1. Why should a record ID usually be excluded from predictors?
2. What is the difference between a feature and a target?
3. Why can a model with very low training error still predict poorly on new data?

### Lesson 2: Linear regression and least squares

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


**Objectives**

- Explain a linear prediction function.
- Derive the ordinary least squares objective.
- Interpret coefficients, intercept and residuals.

**Core concepts**

For p features, a linear regression model predicts:

y_hat = beta_0 + beta_1 x_1 + ... + beta_p x_p.

The ordinary least squares estimator chooses coefficients to minimise the residual sum of squares:

RSS(beta) = sum_i (y_i - y_hat_i)^2.

In matrix notation, the objective is ||y - X beta||_2^2. Module 03 derived the gradient of a squared-error objective; this lesson applies that optimisation to a supervised prediction task.

A coefficient describes the modelled change in the prediction for a one-unit increase in that feature when other included features are held fixed. This is a model interpretation, not automatic evidence of a causal effect. Coefficients are sensitive to feature units and correlations. Residuals are observed targets minus predictions.

**Assumptions and diagnostics**

Inspect linearity, residual patterns, influential observations, collinearity and whether variance changes across the fitted range. Statistical assumptions for coefficient inference are stronger than the requirements for using a fitted linear predictor for prediction.

**Worked example**

For observations (x,y) = (1,3), (2,5) and (3,7), the line y_hat = 1 + 2x predicts 3, 5 and 7. The residuals are all zero and RSS is zero. If the third outcome were 8 instead, its residual would be 1; least squares would adjust the line to balance the squared errors across all observations.

??? question "Check your understanding"
    **Question:** Which information is used to estimate the slope and intercept? **Answer:** The training observations only; validation data are used to assess choices, not to fit the model.

**Practical task**

Fit LinearRegression to the service-demand dataset. Compare predicted versus observed requests, inspect residuals and interpret coefficients with their units.

### Lesson 3: Regularisation: ridge, lasso and elastic net

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


**Objectives**

- Explain overfitting and coefficient instability.
- Compare L1 and L2 penalties.
- Understand the role of feature scaling and penalty strength.

**Core concepts**

Ridge regression minimises squared error plus an L2 penalty:

RSS(beta) + alpha * sum_j beta_j^2.

Lasso uses an L1 penalty:

RSS(beta) + alpha * sum_j |beta_j|.

Elastic net combines L1 and L2 penalties. Ridge tends to shrink coefficients towards zero; lasso can set some coefficients exactly to zero. Elastic net combines shrinkage and sparse feature selection behaviour. The intercept is normally not penalised.

The regularisation parameter alpha controls the penalty strength. A larger value produces more shrinkage. Feature scaling is important because penalties act on coefficient magnitudes. Fit scaling inside a training-only pipeline, not on the complete dataset.

**Worked example**

Suppose a fitted model has coefficients [8.0, 0.2, -0.1]. Ridge regularisation shrinks coefficients toward zero, for example to [5.4, 0.15, -0.08]. Lasso may shrink a weak coefficient exactly to zero. The precise values depend on the data and penalty strength; compare models on the same validation design and scale predictors inside the training pipeline.

??? question "Check your understanding"
    **Question:** What does a larger regularisation penalty do? **Answer:** It increases shrinkage and can reduce variance, though excessive shrinkage can increase bias.

**Practical task**

Compare OLS, ridge, lasso and elastic net on the same training split. Inspect coefficient magnitudes and explain the trade-off between fit and complexity.

## Week 2: Classification foundations

### Lesson 4: Logistic regression and probabilistic classification

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


**Objectives**

- Explain binary classification and the logistic link.
- Convert linear scores into probabilities.
- Interpret coefficients as changes in log odds.

**Core concepts**

Logistic regression models the probability of a positive class:

p(y=1|x) = 1 / (1 + exp(-z)), where z = beta_0 + beta^T x.

The logit link is log(p/(1-p)) = beta_0 + beta^T x. The model is commonly fitted by maximising the Bernoulli likelihood, equivalently minimising log loss. A probability is not itself a final class decision. A threshold is applied to convert the probability into a prediction.

For multiclass problems, multinomial logistic regression uses a softmax transformation to produce class probabilities that sum to one.

**Worked example**

A logistic model has linear score z = -1 + 0.8(2) = 0.6. The sigmoid gives p = 1 / (1 + exp(-0.6)) ≈ 0.646. At a threshold of 0.5 the predicted class is positive. The probability is not a certainty and should be evaluated for calibration and decision costs.

??? question "Check your understanding"
    **Question:** Does a probability above 0.5 guarantee the positive outcome? **Answer:** No. It is an estimate and should be interpreted with calibration and uncertainty.

**Practical task**

Fit logistic regression on synthetic referral completion records. Inspect probabilities, predicted labels and the direction of fitted coefficients. Do not describe an observational feature association as causal.

### Lesson 5: k-nearest neighbours

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


**Objectives**

- Explain instance-based learning.
- Calculate Euclidean distance.
- Describe how k and distance choices affect predictions.

**Core concepts**

KNN predicts from the labels or target values of the k closest training observations. For two vectors x and z, Euclidean distance is:

d(x,z) = sqrt(sum_j (x_j-z_j)^2).

Classification commonly uses majority vote or distance-weighted vote. Regression commonly averages neighbouring target values. A small k can be sensitive to noise; a large k produces smoother predictions and may miss local patterns.

KNN is sensitive to feature scale because distances combine units. Standardisation should be fitted only on the training data and then applied consistently to later observations.

**Worked example**

A new record has features [2, 3]. Three labelled neighbours are [1, 3] with class A, [2, 4] with class B, and [4, 3] with class B. Their Euclidean distances are 1, 1 and 2. With k=3, the majority class is B. With k=1, the nearest neighbour is tied at distance 1, so the tie-breaking rule matters.

??? question "Check your understanding"
    **Question:** Why can KNN change when features use different units? **Answer:** Large-scale features can dominate the distance calculation.

**Practical task**

Compare KNN classification with logistic regression. Vary k and inspect how neighbourhood size changes the decision boundary.

### Lesson 6: Naive Bayes

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


**Objectives**

- Apply Bayes' theorem to classification.
- Explain the conditional independence assumption.
- Distinguish Gaussian, Bernoulli and Multinomial Naive Bayes.

**Core concepts**

Naive Bayes predicts a class using:

P(C|x) proportional to P(C) P(x|C).

The naive assumption is that features are conditionally independent given the class. This assumption is often unrealistic, but the classifier can still provide a useful baseline.

- Gaussian Naive Bayes models continuous features with class-conditional Gaussian distributions.
- Bernoulli Naive Bayes is designed for binary features.
- Multinomial Naive Bayes is commonly used for non-negative count features, such as token counts.

The correct variant depends on the feature representation. Do not apply MultinomialNB directly to arbitrary continuous measurements.

**Worked example**

For a binary class C, suppose P(C)=0.4, P(feature present|C)=0.8, P(not C)=0.6 and P(feature present|not C)=0.2. The unnormalised posterior weights after observing the feature are 0.32 and 0.12. Therefore P(C|feature) = 0.32 / (0.32 + 0.12) ≈ 0.727. Naive Bayes multiplies feature likelihoods under its conditional-independence assumption.

??? question "Check your understanding"
    **Question:** What is the Naive Bayes independence assumption? **Answer:** Features are conditionally independent given the class.

**Practical task**

Fit GaussianNB to the numeric referral dataset. Compare it with logistic regression and discuss the independence assumption.

## Week 3: Nonlinear and probabilistic models

### Lesson 7: Decision trees

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


**Objectives**

- Explain recursive partitioning.
- Compare Gini impurity and entropy.
- Control tree complexity.

**Core concepts**

A decision tree divides the feature space using a sequence of questions. For classification, a split can be chosen to reduce impurity. Gini impurity is:

G = 1 - sum_k p_k^2.

Entropy is:

H = -sum_k p_k log_2(p_k).

A pure node contains observations from one class. Trees can model nonlinear boundaries and interactions, but unrestricted trees can memorise training data. Controls include maximum depth, minimum samples per split, minimum samples per leaf and pruning.

Regression trees use a numerical loss such as squared error to choose splits.

**Worked example**

A node has six positive and four negative observations. Its Gini impurity is 1 - (0.6² + 0.4²) = 0.48. A candidate split creates a pure left node of four positives and a right node of two positives and four negatives. The weighted child impurity is about 0.267, so the impurity reduction is about 0.213.

??? question "Check your understanding"
    **Question:** Does a purer training split guarantee better test performance? **Answer:** No. Tree splits must be validated on held-out data.

**Practical task**

Fit a shallow and a deeper tree. Compare their structures and predictions. Explain why the deeper tree may have lower training error without necessarily generalising better.

### Lesson 8: Support vector machines and kernels

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18); [Cortes and Vapnik (1995)](references.md#cortes-vapnik-1995).


**Objectives**

- Explain maximum-margin classification.
- Identify support vectors and the role of the margin.
- Describe linear and RBF kernels.

**Core concepts**

A linear support vector classifier seeks a separating hyperplane with a large margin. Support vectors are observations that determine the position of the boundary. Soft-margin SVMs allow some violations and balance margin width against classification errors.

The parameter C controls the penalty for margin violations. A high C places greater emphasis on classifying training observations correctly; a lower C allows a wider margin with more violations.

A kernel computes similarities in an implicit feature space. The radial basis function kernel is:

K(x,z) = exp(-gamma ||x-z||^2).

For the RBF kernel, gamma controls the influence radius of individual observations. SVMs are sensitive to feature scaling. Probability estimates from SVC are obtained through an additional calibration procedure and should not automatically be assumed well calibrated.

**Worked example**

A linear SVM uses decision function f(x) = wᵀx + b. For w=[1,1] and b=-4, the boundary is x₁+x₂=4. A point [3,2] has signed score 1 and geometric distance 1/√2 from the boundary. The support vectors are the training observations that determine the margin; changing C changes the penalty for margin violations.

??? question "Check your understanding"
    **Question:** Does a larger C always produce a better SVM? **Answer:** No. It changes the margin-violation penalty and must be tuned with valid evaluation.

**Practical task**

Compare a linear classifier and RBF SVM on the same standardised features. Vary C and gamma and describe the decision boundary changes.

### Lesson 9: Generalised linear models

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


**Objectives**

- Explain the response distribution, linear predictor and link function.
- Identify suitable GLM families.
- Understand Poisson regression for count targets.

**Core concepts**

A generalised linear model combines:
1. A response distribution from an exponential-family model.
2. A linear predictor eta = beta_0 + beta^T x.
3. A link function g that connects the expected response to the linear predictor.

Logistic regression is a GLM with a Binomial response and logit link. Poisson regression models non-negative counts and uses a log link:

log(E[Y|X]) = beta_0 + beta^T X.

A Poisson model assumes conditional mean and variance are equal under its canonical distribution. Strong overdispersion, excess zeros, dependence or varying exposure may require alternatives or extensions. A count model should not be selected solely because the target contains integers.

**Worked example**

A Poisson regression model uses log(E[Y|x]) = beta_0 + beta_1 x. If the linear predictor is 1, the expected count is exp(1) ≈ 2.72. If an exposure offset is needed, include it explicitly. Check overdispersion and dependence before treating the Poisson mean-variance assumption as reasonable.

??? question "Check your understanding"
    **Question:** Does a count target automatically justify Poisson regression? **Answer:** No. Check dispersion, exposure, dependence and the data-generating context.

**Practical task**

Explain why a count target may call for a Poisson GLM rather than ordinary linear regression. Use the supplied request data to inspect count dispersion and discuss the assumptions before extending the code.

## Week 4: Decisions, reproducibility and responsible use

### Lesson 10: Probability calibration, thresholds and decision costs

**Source basis:** [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


**Objectives**

- Distinguish probability estimates from class labels.
- Explain calibration.
- Choose a threshold in light of decision costs.

**Core concepts**

A classifier may estimate P(Y=1|X). A threshold t converts this probability into a positive prediction when p >= t. The default threshold of 0.5 is not universally optimal.

A calibrated model has probabilities that correspond to empirical event frequencies over groups of predictions. For example, among cases assigned a probability near 0.7, about 70% should be positive in a sufficiently large representative sample if calibration holds.

The decision threshold depends on the relative consequences of false positives and false negatives, capacity constraints, policy rules and the use context. It should not be chosen by inspecting the final test set repeatedly. Module 07 will study calibration curves, proper scoring rules and threshold evaluation in more depth.

**Worked example**

A case receives predicted probability 0.30. If false-positive cost is 2 and false-negative cost is 8, the cost-minimising threshold under these simplified constant costs is 2 / (2 + 8) = 0.20. Since 0.30 exceeds 0.20, the positive action has lower expected cost. Real decisions also require capacity, policy and fairness constraints.

??? question "Check your understanding"
    **Question:** Should the threshold be chosen on the final test set? **Answer:** No. Select it with training or validation evidence, then evaluate once on the test set.

**Practical task**

Use logistic regression probabilities to compare thresholds 0.3, 0.5 and 0.7. Describe the corresponding changes in false positives and false negatives. State whose costs are being considered.

### Lesson 11: Multiclass prediction and preprocessing pipelines

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


**Objectives**

- Distinguish binary, multiclass and multioutput targets.
- Explain one-vs-rest and multinomial strategies.
- Build a preprocessing and model pipeline.

**Core concepts**

Binary classification has two labels. Multiclass classification predicts one of more than two mutually exclusive classes. Multioutput prediction has multiple target variables. Some algorithms handle multiclass tasks natively; others use one-vs-rest or one-vs-one strategies.

A preprocessing pipeline chains transformations and an estimator. The pipeline is fitted on training observations and applies the learned transformations to later observations. This prevents common errors such as fitting a scaler or imputer on the complete dataset before splitting.

Use ColumnTransformer and Pipeline for mixed data when appropriate. Choose encoding and scaling based on the feature types and model.

**Worked example**

A training pipeline imputes missing numeric values, standardises numeric columns, one-hot encodes categories and fits logistic regression. The whole pipeline is fitted only on the training fold. The validation fold receives the learned transformations without refitting them. This prevents information from validation observations leaking into preprocessing parameters.

??? question "Check your understanding"
    **Question:** Why fit preprocessing inside cross-validation? **Answer:** To prevent validation-fold information from influencing transformations.

**Practical task**

Build a scikit-learn Pipeline that standardises numerical predictors and fits logistic regression. Confirm that the scaler is part of the fitted pipeline. Prepare a short note on how you would extend it to categorical features.

### Lesson 12: Responsible supervised learning and the capstone

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


**Objectives**

- Perform a basic error analysis.
- Explain limitations of model interpretation and subgroup summaries.
- Document intended use, prohibited use and known limitations.

**Core concepts**

Predictive models can reproduce gaps in training data, perform differently across groups and create harms when used beyond their intended purpose. A model card should document intended task, data provenance, target definition, features, training procedure, evaluation context, limitations and appropriate use.

Feature importance or coefficient magnitude is not a causal explanation. Subgroup performance comparisons require adequate sample size and a valid evaluation design. Module 07 develops robust subgroup and error analysis.

**Worked example**

A model report states the intended prediction time, target, permitted features, training population, evaluation design, subgroup limitations and human-review process. If only five examples exist in a subgroup, its error estimate is highly uncertain. Report the small denominator and avoid claiming equal performance without adequate evidence.

??? question "Check your understanding"
    **Question:** Does a small subgroup sample prove equal model performance? **Answer:** No. It creates substantial uncertainty; report denominators and limitations.

**Practical task**

Complete the integrated capstone. Write a concise model report for each target, identify three failure modes, and state why the synthetic models must not be used operationally.

## Lesson completion checklist

- I can define the prediction target and exclude unavailable or inappropriate features.
- I can explain empirical risk and generalisation.
- I can compare regression and classification methods.
- I can explain regularisation and why scaling matters.
- I can interpret a predicted probability separately from a final decision.
- I can create a reproducible scikit-learn pipeline.
- I can explain the limits of observational prediction and document intended use.

**References:** See the [module bibliography and lesson-to-source map](references.md) for verified publication details and topic-specific source links.

## Continue through the course

<div class="module-path-nav" markdown>

<div markdown>

<span class="path-label">PREVIOUS MODULE</span>

[Module 05: Data Science and Scientific Computing](../module-05/index.md)

</div>

<div markdown>

<span class="path-label">NEXT MODULE</span>

[Module 07: Model Evaluation and Validation](../module-07/index.md)

</div>

</div>
