# Module 06 lessons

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

**Practical task**

Classify the two supplied Module 06 datasets as regression or classification. Identify target, predictor columns, observation grain and fields that should not enter X. Explain why prediction is not the same as causal explanation.

**Check your understanding**

1. Why should a record ID usually be excluded from predictors?
2. What is the difference between a feature and a target?
3. Why can a model with very low training error still predict poorly on new data?

### Lesson 2: Linear regression and least squares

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

**Practical task**

Fit LinearRegression to the service-demand dataset. Compare predicted versus observed requests, inspect residuals and interpret coefficients with their units.

### Lesson 3: Regularisation: ridge, lasso and elastic net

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

**Practical task**

Compare OLS, ridge, lasso and elastic net on the same training split. Inspect coefficient magnitudes and explain the trade-off between fit and complexity.

## Week 2: Classification foundations

### Lesson 4: Logistic regression and probabilistic classification

**Objectives**

- Explain binary classification and the logistic link.
- Convert linear scores into probabilities.
- Interpret coefficients as changes in log odds.

**Core concepts**

Logistic regression models the probability of a positive class:

p(y=1|x) = 1 / (1 + exp(-z)), where z = beta_0 + beta^T x.

The logit link is log(p/(1-p)) = beta_0 + beta^T x. The model is commonly fitted by maximising the Bernoulli likelihood, equivalently minimising log loss. A probability is not itself a final class decision. A threshold is applied to convert the probability into a prediction.

For multiclass problems, multinomial logistic regression uses a softmax transformation to produce class probabilities that sum to one.

**Practical task**

Fit logistic regression on synthetic referral completion records. Inspect probabilities, predicted labels and the direction of fitted coefficients. Do not describe an observational feature association as causal.

### Lesson 5: k-nearest neighbours

**Objectives**

- Explain instance-based learning.
- Calculate Euclidean distance.
- Describe how k and distance choices affect predictions.

**Core concepts**

KNN predicts from the labels or target values of the k closest training observations. For two vectors x and z, Euclidean distance is:

d(x,z) = sqrt(sum_j (x_j-z_j)^2).

Classification commonly uses majority vote or distance-weighted vote. Regression commonly averages neighbouring target values. A small k can be sensitive to noise; a large k produces smoother predictions and may miss local patterns.

KNN is sensitive to feature scale because distances combine units. Standardisation should be fitted only on the training data and then applied consistently to later observations.

**Practical task**

Compare KNN classification with logistic regression. Vary k and inspect how neighbourhood size changes the decision boundary.

### Lesson 6: Naive Bayes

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

**Practical task**

Fit GaussianNB to the numeric referral dataset. Compare it with logistic regression and discuss the independence assumption.

## Week 3: Nonlinear and probabilistic models

### Lesson 7: Decision trees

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

**Practical task**

Fit a shallow and a deeper tree. Compare their structures and predictions. Explain why the deeper tree may have lower training error without necessarily generalising better.

### Lesson 8: Support vector machines and kernels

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

**Practical task**

Compare a linear classifier and RBF SVM on the same standardised features. Vary C and gamma and describe the decision boundary changes.

### Lesson 9: Generalised linear models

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

**Practical task**

Explain why a count target may call for a Poisson GLM rather than ordinary linear regression. Use the supplied request data to inspect count dispersion and discuss the assumptions before extending the code.

## Week 4: Decisions, reproducibility and responsible use

### Lesson 10: Probability calibration, thresholds and decision costs

**Objectives**

- Distinguish probability estimates from class labels.
- Explain calibration.
- Choose a threshold in light of decision costs.

**Core concepts**

A classifier may estimate P(Y=1|X). A threshold t converts this probability into a positive prediction when p >= t. The default threshold of 0.5 is not universally optimal.

A calibrated model has probabilities that correspond to empirical event frequencies over groups of predictions. For example, among cases assigned a probability near 0.7, about 70% should be positive in a sufficiently large representative sample if calibration holds.

The decision threshold depends on the relative consequences of false positives and false negatives, capacity constraints, policy rules and the use context. It should not be chosen by inspecting the final test set repeatedly. Module 07 will study calibration curves, proper scoring rules and threshold evaluation in more depth.

**Practical task**

Use logistic regression probabilities to compare thresholds 0.3, 0.5 and 0.7. Describe the corresponding changes in false positives and false negatives. State whose costs are being considered.

### Lesson 11: Multiclass prediction and preprocessing pipelines

**Objectives**

- Distinguish binary, multiclass and multioutput targets.
- Explain one-vs-rest and multinomial strategies.
- Build a preprocessing and model pipeline.

**Core concepts**

Binary classification has two labels. Multiclass classification predicts one of more than two mutually exclusive classes. Multioutput prediction has multiple target variables. Some algorithms handle multiclass tasks natively; others use one-vs-rest or one-vs-one strategies.

A preprocessing pipeline chains transformations and an estimator. The pipeline is fitted on training observations and applies the learned transformations to later observations. This prevents common errors such as fitting a scaler or imputer on the complete dataset before splitting.

Use ColumnTransformer and Pipeline for mixed data when appropriate. Choose encoding and scaling based on the feature types and model.

**Practical task**

Build a scikit-learn Pipeline that standardises numerical predictors and fits logistic regression. Confirm that the scaler is part of the fitted pipeline. Prepare a short note on how you would extend it to categorical features.

### Lesson 12: Responsible supervised learning and the capstone

**Objectives**

- Perform a basic error analysis.
- Explain limitations of model interpretation and subgroup summaries.
- Document intended use, prohibited use and known limitations.

**Core concepts**

Predictive models can reproduce gaps in training data, perform differently across groups and create harms when used beyond their intended purpose. A model card should document intended task, data provenance, target definition, features, training procedure, evaluation context, limitations and appropriate use.

Feature importance or coefficient magnitude is not a causal explanation. Subgroup performance comparisons require adequate sample size and a valid evaluation design. Module 07 develops robust subgroup and error analysis.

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
