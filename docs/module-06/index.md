# Module 06: Supervised Learning

> **New to this material?** Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with mathematical notation, formulas, technical vocabulary and code examples.

> **Visual revision:** [Open the course gallery](../visual-learning-gallery.md) for a labelled chart, concept prompt and revision questions linked to this module.


**Stage:** Classical machine learning  
**Duration:** 4 weeks | **Estimated effort:** 40–48 hours  
**Level:** Beginner to intermediate, with advanced extensions  
**Prerequisites:** Modules 01–05, including Python, data preparation, linear algebra, calculus, probability and statistics

## Purpose

Supervised learning uses examples that contain both input features and known target labels. A learner fits a model to the training examples and uses the learned relationship to predict a target for new observations.

This module develops both the mathematical intuition and practical implementation of supervised regression and classification. Learners begin with transparent baselines, study linear and probabilistic models, compare distance- and tree-based methods, understand maximum-margin classifiers and generalised linear models, and construct reproducible learning pipelines.

The main emphasis is model construction and algorithm behaviour. Module 07 develops rigorous model evaluation, validation design, cross-validation, leakage prevention, uncertainty in performance estimates and robustness analysis in greater depth.

All project datasets in this module are synthetic training data. They do not represent real service demand, referral performance or individual decisions.

## Target audience

Learners who have completed the programming and mathematical foundations and want to build, interpret and compare classical supervised learning models. No prior machine learning model implementation is required.

## Learning outcomes

By the end of Module 06, learners will be able to:

1. Distinguish supervised regression and classification and define features, targets, training observations and prediction tasks.
2. Explain empirical risk minimisation, loss functions, model complexity, inductive bias and generalisation.
3. Fit and interpret ordinary least squares regression and diagnose basic residual patterns.
4. Explain and implement ridge, lasso and elastic-net regularisation.
5. Explain logistic regression, the logit link, sigmoid probabilities and multiclass extensions.
6. Describe distance-based learning with k-nearest neighbours and explain the importance of scaling.
7. Explain conditional independence in Naive Bayes and select Gaussian, Bernoulli or Multinomial variants for suitable inputs.
8. Explain decision-tree split criteria, depth controls, leaf size and overfitting.
9. Explain support vector margins, support vectors, kernels and the roles of C and gamma.
10. Describe generalised linear models and identify when a Poisson regression model may be useful for counts.
11. Interpret predicted probabilities, calibration, classification thresholds and decision costs.
12. Build a reproducible scikit-learn pipeline, compare models with introductory metrics and document limitations responsibly.

## Lesson sequence

| Week | Lessons | Main competency |
|---|---|---|
| 1. Supervised learning and regression | 1. Foundations; 2. Ordinary least squares; 3. Regularisation | Formulate regression and understand linear model behaviour |
| 2. Classification foundations | 4. Logistic regression; 5. k-nearest neighbours; 6. Naive Bayes | Produce and interpret classification predictions |
| 3. Nonlinear and probabilistic models | 7. Decision trees; 8. Support vector machines; 9. Generalised linear models | Compare alternative decision functions and likelihood assumptions |
| 4. Decisions and applied workflows | 10. Calibration and thresholds; 11. Multiclass workflows and preprocessing; 12. Responsible modelling and capstone | Build and communicate a supervised learning solution |

## Core algorithms

### Regression

- Dummy mean baseline
- Ordinary least squares
- Ridge regression
- Lasso regression
- Elastic net
- Decision-tree regression

### Classification

- Dummy prior baseline
- Logistic regression
- k-nearest neighbours
- Gaussian Naive Bayes
- Decision-tree classification
- Support vector classification with an RBF kernel

The module also explains the generalised linear model framework, including Poisson regression for non-negative count outcomes.

## Practical applications

- **Humanitarian operations:** Estimate aggregate service request volumes and explore factors associated with demand.
- **Monitoring and evaluation:** Predict an explicitly defined outcome while documenting missing labels and selection limitations.
- **Public services:** Build educational models for referral completion, service prioritisation research or resource planning.
- **Climate and resilience:** Estimate continuous outcomes from environmental and access variables.
- **Financial inclusion:** Explore classification of synthetic application outcomes and the implications of false positives and false negatives.
- **Machine learning engineering:** Package preprocessing and prediction steps so the same transformations are applied during training and inference.

## Practical notebooks

1. **Notebook 16: Supervised regression.** Fit a baseline, ordinary least squares and regularised regressors. Compare predictions, residuals and coefficients.
2. **Notebook 17: Supervised classification.** Compare logistic regression, KNN, Naive Bayes, decision trees and SVM. Explore probabilities and thresholds.
3. **Notebook 18: Supervised learning capstone.** Build the synthetic service-demand and referral-completion modelling workflows and produce a model report.

## Tools

Python 3.12, NumPy, pandas, Matplotlib, SciPy, scikit-learn, JupyterLab and pytest. The core algorithms are implemented with scikit-learn estimators, while the mathematical concepts are derived and interpreted in the lesson notes.

Install the lab environment from the repository root:

~~~bash
python -m pip install -r requirements-labs.txt
~~~

## Differentiated learning pathways

### Beginner

Focus on Lessons 1–7. Understand the regression/classification distinction, fit simple models, explain their assumptions and interpret basic metrics. Use the guided notebooks and worked examples.

### Intermediate

Complete all twelve lessons. Compare the core algorithms, build pipelines, inspect predicted probabilities and thresholds, and complete both parts of the capstone.

### Advanced

Extend the work with multiclass logistic regression, alternative kernels, Poisson GLMs, class weighting, prior or cost-sensitive decisions, model interpretation and sensitivity analysis. Use a clearly defined research question and avoid tuning on the final test set.

## Assessment

| Component | Points |
|---|---:|
| Concepts and mathematical reasoning | 15 |
| Regression methods and interpretation | 20 |
| Classification methods and probability reasoning | 20 |
| Comparative modelling notebooks | 15 |
| Integrated capstone and reproducibility | 25 |
| Communication and responsible-use reflection | 5 |
| **Total** | **100** |

Suggested pass threshold: 70/100, with all capstone acceptance criteria satisfied.

## Module 07 boundary

Module 06 introduces a basic held-out test split and foundational metrics so learners can understand model behaviour. Module 07 will cover the full evaluation discipline: train/validation/test design, cross-validation, grouped and temporal splits, leakage, metric selection, calibration assessment, bootstrap uncertainty, subgroup robustness and model selection.

## Learning materials

- [Twelve lessons](lessons.md)
- [Worked examples](worked-examples.md)
- [Exercises and solutions](exercises-solutions.md)
- [Case study](case-study.md)
- [Assessment and rubric](assessment.md)
- [Capstone project brief](project.md)

## Recommended references

- [scikit-learn User Guide: Supervised learning](https://scikit-learn.org/stable/supervised_learning.html)
- [scikit-learn: Linear models](https://scikit-learn.org/stable/modules/linear_model.html)
- [scikit-learn: Support vector machines](https://scikit-learn.org/stable/modules/svm.html)
- [scikit-learn: Nearest neighbours](https://scikit-learn.org/stable/modules/neighbors.html)
- [scikit-learn: Naive Bayes](https://scikit-learn.org/stable/modules/naive_bayes.html)
- [scikit-learn: Decision trees](https://scikit-learn.org/stable/modules/tree.html)
- [scikit-learn: Pipelines and composite estimators](https://scikit-learn.org/stable/modules/compose.html)
- [scikit-learn: Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html)
- [An Introduction to Statistical Learning with Applications in Python](https://www.statlearning.com/), James, Witten, Hastie, Tibshirani and Taylor. The authors' official site provides the Python edition and companion learning materials.


## Next step

Continue to [Module 07: Model Evaluation and Validation](../module-07/index.md). Review the completion standard above before progressing.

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
