# Module 09 lessons: Ensemble Learning

> New to this topic? Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with formulas, technical terms and practical examples.

> **Beginner-first approach:** Every new term is introduced in plain language, connected to a problem, explained with a small example, and then linked to code. If a formula appears unfamiliar, consult the [beginner learning guide](../beginner-learning-guide.md).

![Diagram comparing bagging, boosting and stacking, including independent fits, sequential corrections and out-of-fold meta-learning.](../assets/learning/module-09-ensemble-methods.svg)

## Visual roadmap

~~~mermaid
flowchart LR
 A[Single learner] --> B[Understand its errors]
 B --> C[Train related learners]
 C --> D[Combine predictions]
 D --> E[Measure gain and cost]
 E --> F[Interpret and validate]
~~~

An ensemble is like asking several analysts to estimate the same quantity, then combining their answers. This helps only when the analysts contribute useful information and do not all repeat the same mistake.

**Follow-up:** [Worked examples](worked-examples.md) | [Exercises and solutions](exercises-solutions.md) | [Case study](case-study.md) | [Assessment](assessment.md) | [Project](project.md)

## Lesson 1. Bias, variance and prediction error

**Source basis:** [James et al. (2023)](references.md#james-2023); [Breiman (2001)](references.md#breiman-random-forests-2001).


Imagine estimating the same service demand from repeated samples of historical data. A very simple model may consistently miss important patterns. A very flexible model may fit each sample differently and produce unstable predictions.

**Bias** is systematic error: the model's average prediction is consistently away from the true relationship. **Variance** is sensitivity to the training sample: refitting the model on another sample changes its predictions substantially. **Irreducible noise** is variation in outcomes that the available inputs cannot explain.

A useful conceptual decomposition for squared prediction error is:

$$
\mathbb{E}[(Y-\hat f(X))^2]
=\text{Bias}(\hat f(X))^2+\text{Variance}(\hat f(X))+\text{Noise}
$$

$Y$ is the observed outcome, $X$ the inputs and $\hat f$ the fitted prediction rule. This decomposition relies on standard assumptions; it is not a universal formula for every metric or model.

**Worked example:** Suppose the true demand is 100. A rigid model repeatedly predicts around 80: high bias, possibly low variance. A deep tree might predict 70, 125 and 95 after being trained on three different samples: its predictions vary considerably.

**Recognition clues:** High training and validation error often indicate underfitting, consistent with high bias. Very low training error but much worse validation error often indicates overfitting, consistent with high variance. A train-validation gap is a warning, not proof; leakage and distribution shift can also cause it.

**Practice:** Compare linear regression, a shallow tree and an unrestricted tree using repeated training samples. Plot predictions and compare training and validation errors.

**Check:** Explain bias without using the word. Why can a deep tree have low training error but unstable test performance? Which part of error cannot be removed merely by increasing complexity?


**Guided practice:** Run the matching experiment in the notebook. Change one parameter, predict how the output will change, run the experiment and record whether your explanation was correct.
## Lesson 2. Model diversity: why different errors matter

**Source basis:** [James et al. (2023)](references.md#james-2023); [Breiman (2001)](references.md#breiman-random-forests-2001).


**Diversity** means component models do not make exactly the same predictions or errors. If every model makes the same mistake, averaging them does not remove that mistake.

For two estimators with prediction errors $e_1$ and $e_2$, the error of their average is $(e_1+e_2)/2$. If errors are strongly positively correlated, averaging gives limited benefit. If their errors are less correlated and their individual quality is reasonable, averaging can reduce variance.

Do not confuse disagreement with quality. A random model can disagree with a strong model on every case and still make predictions worse. Evaluate both individual skill and error complementarity.

**Worked example:** Three models predict 90, 100 and 110 for a case whose outcome is 100. Their mean is 100. If they instead predict 70, 70 and 160, the mean is also 100, but the spread and risk profile differ. Inspect errors across many observations, not only one case.

**Practice:** In Notebook 27, compare pairwise prediction correlations and residual correlations. Ask whether models are competent and complementary.


**Guided practice:** Run the matching experiment in the notebook. Change one parameter, predict how the output will change, run the experiment and record whether your explanation was correct.

**Knowledge check:** Explain the central idea in your own words, identify one assumption, and state one limitation. What evidence would convince you that the method is useful on unseen data?
## Lesson 3. Bootstrap sampling and bagging

**Source basis:** [Breiman (1996)](references.md#breiman-bagging-1996); [James et al. (2023)](references.md#james-2023).


**Bootstrap sampling** creates a new training sample by drawing rows from the original dataset *with replacement*. With replacement means the same row can be selected more than once, while another row may not be selected.

**Bagging** means bootstrap aggregating: fit a separate copy of a learner on each bootstrap sample, then combine predictions. For regression, average predictions. For classification, use majority voting or average class probabilities.

If $B$ models predict $\hat y_1,\ldots,\hat y_B$, the regression ensemble prediction is:

$$
\hat y_{bag}(x)=\frac{1}{B}\sum_{b=1}^{B}\hat y_b(x)
$$

**Why it helps:** Many decision trees are unstable: small changes in training rows can change their split choices. Bootstrap samples create varied trees. Averaging can reduce variance when their errors are not perfectly correlated.

**Worked example:** Four trees predict 12, 15, 13 and 20. Their bagged prediction is $(12+15+13+20)/4=15$. The average is less affected by the single high prediction of 20.

**Recognition:** Look for independently trained models on resampled datasets and an aggregation step. Bagging trains models in parallel; it does not require each tree to learn from the previous tree's mistakes.

**Limitations:** Bagging does not automatically fix high bias, poor features, label errors or distribution shift. More estimators increase compute and memory.


**Guided practice:** Run the matching experiment in the notebook. Change one parameter, predict how the output will change, run the experiment and record whether your explanation was correct.

**Knowledge check:** Explain the central idea in your own words, identify one assumption, and state one limitation. What evidence would convince you that the method is useful on unseen data?
## Lesson 4. Random forests

**Source basis:** [Breiman (2001)](references.md#breiman-random-forests-2001); [James et al. (2023)](references.md#james-2023).


A **random forest** is a bagging ensemble of decision trees with an additional source of randomness: at each split, a tree considers only a random subset of candidate features.

Why add feature randomness? If one feature is overwhelmingly strong, many bagged trees may choose it near the root and become similar. Restricting candidate features can make trees less correlated, so averaging has more opportunity to reduce variance.

A forest prediction averages tree outputs for regression or aggregates class probabilities/votes for classification. Important parameters include:
- n_estimators: number of trees.
- max_features: number or fraction of features considered at each split.
- max_depth: maximum tree depth.
- min_samples_leaf: minimum observations in a leaf.
- bootstrap: whether each tree uses bootstrap sampling.

**Worked example:** A forest of 200 trees predicts 42, 45, 43 and other values for one observation. Regression averages the tree predictions. Increasing the number of trees often stabilises the estimate, but gains eventually level off.

**Recognition:** Many decision trees, bootstrap samples (by default) and random feature subsets at splits. A random forest is not a single deep tree.

**Limitations:** Forests can be large, are less transparent than a single tree, may extrapolate poorly in regression and can favour features with many possible split points in impurity-based importance.


**Guided practice:** Run the matching experiment in the notebook. Change one parameter, predict how the output will change, run the experiment and record whether your explanation was correct.

**Knowledge check:** Explain the central idea in your own words, identify one assumption, and state one limitation. What evidence would convince you that the method is useful on unseen data?
## Lesson 5. Extremely randomised trees

**Source basis:** [James et al. (2023)](references.md#james-2023).


**Extra Trees** (Extremely Randomised Trees) increase split randomness. Instead of searching for the best threshold for each selected feature in the same way as a standard tree, candidate split thresholds are randomised and the best among those random candidates is selected. The ensemble averages or votes across many trees.

This can reduce correlation between trees and lower variance, sometimes at the cost of higher bias. Implementations often fit trees on the full training sample by default, unlike the common random-forest bootstrap setting. Check estimator parameters rather than relying on the name.

**Practice:** Compare RandomForestRegressor and ExtraTreesRegressor using the same training split and comparable tree counts. Compare test error, fit time, prediction time and stability across seeds.


**Worked example:** Consider a small training sample and a new observation. Fit the learner on the sample, obtain its prediction for the new observation, and compare that prediction with the known outcome. Record the error before combining this learner with others.

**Guided practice:** Run the matching experiment in the notebook. Change one parameter, predict how the output will change, run the experiment and record whether your explanation was correct.

**Knowledge check:** Explain the central idea in your own words, identify one assumption, and state one limitation. What evidence would convince you that the method is useful on unseen data?
## Lesson 6. Boosting: learn sequentially

**Source basis:** [James et al. (2023)](references.md#james-2023); [Friedman (2001)](references.md#friedman-2001).


Bagging fits models independently and combines them. **Boosting** fits a sequence of weak or modest learners, where later learners are guided by the errors or residual structure left by earlier learners.

A weak learner is a model that is only modestly better than a simple baseline on the task. A shallow decision tree, often called a decision stump when it has one split, is a common boosting component.

Boosting can reduce bias by building a more expressive combined predictor. It can also overfit, especially with too many stages, excessive depth, large learning rates or noisy labels.

**Contrast:** Bagging primarily reduces variance by averaging diverse fits. Boosting builds a sequence to improve the current fit. These are tendencies, not guarantees.


**Worked example:** Consider a small training sample and a new observation. Fit the learner on the sample, obtain its prediction for the new observation, and compare that prediction with the known outcome. Record the error before combining this learner with others.

**Guided practice:** Run the matching experiment in the notebook. Change one parameter, predict how the output will change, run the experiment and record whether your explanation was correct.

**Knowledge check:** Explain the central idea in your own words, identify one assumption, and state one limitation. What evidence would convince you that the method is useful on unseen data?
## Lesson 7. AdaBoost

**Source basis:** [James et al. (2023)](references.md#james-2023).


AdaBoost stands for Adaptive Boosting. In its classic classification form, it repeatedly increases the influence of training examples that earlier learners misclassified. Later weak learners therefore focus more on difficult examples. Learners are combined with weights related to their performance.

Intuition: if a learner gets a case wrong, the next learner is encouraged to pay more attention to it. This can improve the combined decision, but mislabeled observations and outliers may receive too much attention.

**Practice:** Fit an AdaBoost classifier and compare its errors with a decision stump. Inspect how learning rate and number of estimators affect validation performance.


**Worked example:** Consider a small training sample and a new observation. Fit the learner on the sample, obtain its prediction for the new observation, and compare that prediction with the known outcome. Record the error before combining this learner with others.

**Guided practice:** Run the matching experiment in the notebook. Change one parameter, predict how the output will change, run the experiment and record whether your explanation was correct.

**Knowledge check:** Explain the central idea in your own words, identify one assumption, and state one limitation. What evidence would convince you that the method is useful on unseen data?
## Lesson 8. Gradient boosting

**Source basis:** [James et al. (2023)](references.md#james-2023); [Friedman (2001)](references.md#friedman-2001).


Gradient boosting builds an additive model one stage at a time. Each new learner is fitted to a signal related to the negative gradient of the chosen loss function. For squared-error regression, that signal is the residual: observed value minus current prediction.

At stage $m$:

$$
F_m(x)=F_{m-1}(x)+\eta h_m(x)
$$

$F_{m-1}$ is the current model, $h_m$ is the new learner and $\eta$ is the learning rate, which shrinks each update.

**Worked example:** Actual values are [10, 12, 14], and current predictions are [9, 10, 16]. Residuals are [1, 2, -2]. A new shallow tree learns patterns in these residuals; its contribution is scaled by the learning rate and added to current predictions.

Modern gradient-boosting libraries include XGBoost, LightGBM and CatBoost. They add engineering and algorithmic improvements such as regularisation, efficient split finding, missing-value handling or categorical-feature support. They are related methods, not identical implementations.


**Guided practice:** Run the matching experiment in the notebook. Change one parameter, predict how the output will change, run the experiment and record whether your explanation was correct.

**Knowledge check:** Explain the central idea in your own words, identify one assumption, and state one limitation. What evidence would convince you that the method is useful on unseen data?
## Lesson 9. Stacking and blending

**Source basis:** [James et al. (2023)](references.md#james-2023); [Wolpert (1992)](references.md#wolpert-1992).


**Stacking** trains several different base models, then trains a second-level model (the **meta-learner**) to combine their predictions.

A critical issue is leakage. If the meta-learner is trained on predictions from base models fitted on those same rows, it sees unrealistically optimistic predictions. The standard solution is **out-of-fold (OOF) predictions**:

1. Split training data into folds.
2. For each fold, fit each base model on the other folds.
3. Predict the held-out fold.
4. Join the held-out predictions to form OOF features.
5. Fit the meta-learner on OOF features.
6. Refit base learners on all training data for deployment.

Blending is related but commonly uses a separate holdout subset to train the combiner. This uses less data for base-model fitting and must be designed carefully.

**Check:** Why should the final test set never be used to train the meta-learner?


**Worked example:** Consider a small training sample and a new observation. Fit the learner on the sample, obtain its prediction for the new observation, and compare that prediction with the known outcome. Record the error before combining this learner with others.

**Guided practice:** Run the matching experiment in the notebook. Change one parameter, predict how the output will change, run the experiment and record whether your explanation was correct.
## Lesson 10. Feature importance and interpretation

**Source basis:** [James et al. (2023)](references.md#james-2023); [Breiman (2001)](references.md#breiman-random-forests-2001).


Feature importance asks how much a fitted model's predictions or performance depend on a feature under a chosen importance definition.

**Impurity-based importance** in tree models sums the improvement in split criterion attributed to each feature. It is fast but can be biased towards continuous or high-cardinality features and can distribute importance unpredictably among correlated variables.

**Permutation importance** measures the score decrease after randomly shuffling one feature in an evaluation dataset. If shuffling damages performance, the model relied on information in that feature. Calculate it on held-out data or within validation folds, never use the final test set repeatedly to make modelling decisions.

**Important:** Importance is not causation. Correlated features can substitute for one another, and shuffling one can make the data unrealistic. Report the metric, dataset, repeats and uncertainty.


**Worked example:** Consider a small training sample and a new observation. Fit the learner on the sample, obtain its prediction for the new observation, and compare that prediction with the known outcome. Record the error before combining this learner with others.

**Guided practice:** Run the matching experiment in the notebook. Change one parameter, predict how the output will change, run the experiment and record whether your explanation was correct.

**Knowledge check:** Explain the central idea in your own words, identify one assumption, and state one limitation. What evidence would convince you that the method is useful on unseen data?
## Lesson 11. Measuring diversity and comparing ensembles

**Source basis:** [James et al. (2023)](references.md#james-2023).


Compare model skill and diversity together. Useful diagnostics include pairwise prediction correlation for regression, pairwise residual correlation, disagreement rate for classification, double-fault rate (how often two classifiers are both wrong), and ensemble score versus the strongest individual model.

A useful ensemble needs component models that perform reasonably and make complementary errors. There is no single diversity score that proves an ensemble is better.

Use the same train/test split, preprocessing, tuning budget and evaluation metric across candidates. Tune only on training/validation data. Report predictive performance alongside fit time, prediction latency, model size and interpretability.


**Worked example:** Consider a small training sample and a new observation. Fit the learner on the sample, obtain its prediction for the new observation, and compare that prediction with the known outcome. Record the error before combining this learner with others.

**Guided practice:** Run the matching experiment in the notebook. Change one parameter, predict how the output will change, run the experiment and record whether your explanation was correct.

**Knowledge check:** Explain the central idea in your own words, identify one assumption, and state one limitation. What evidence would convince you that the method is useful on unseen data?
## Lesson 12. Responsible selection and reporting

**Source basis:** [James et al. (2023)](references.md#james-2023).


Select an ensemble because evidence supports it for the intended use, not because it is more sophisticated. Consider predictive performance and uncertainty, subgroup performance and error costs, calibration, feature-importance stability, fit time, memory, latency, energy, maintenance and distribution shift.

A model report should state the target, unit of analysis, data provenance, split strategy, candidate models, tuning budget, metric rationale, uncertainty, subgroup checks, limitations and intended-use boundaries.

## Module checkpoint

You should now be able to explain the difference between bagging, random forests, boosting and stacking; derive the logic of a bootstrap average and a gradient-boosting update; identify leakage in stacking; and defend an ensemble choice using performance, diversity and operational evidence.

**Worked example:** Consider a small training sample and a new observation. Fit the learner on the sample, obtain its prediction for the new observation, and compare that prediction with the known outcome. Record the error before combining this learner with others.

**Guided practice:** Run the matching experiment in the notebook. Change one parameter, predict how the output will change, run the experiment and record whether your explanation was correct.

**Knowledge check:** Explain the central idea in your own words, identify one assumption, and state one limitation. What evidence would convince you that the method is useful on unseen data?


**References:** See the [module bibliography and lesson-to-source map](references.md) for verified publication details and topic-specific source links.

## Continue through the course

<div class="module-path-nav" markdown>

<div markdown>

<span class="path-label">PREVIOUS MODULE</span>

[Module 08: Unsupervised Learning](../module-08/index.md)

</div>

<div markdown>

<span class="path-label">NEXT MODULE</span>

[Module 10: Advanced Statistical and Probabilistic Learning](../curriculum/classical-ml.md#module-10-advanced-statistical-and-probabilistic-learning)

</div>

</div>
