# Module 07 lessons: Model Evaluation and Validation

> **New to this material?** Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with mathematical notation, formulas, technical vocabulary and code examples.

The goal of these lessons is to develop evaluation judgement. Every reported score is conditional on a question, a sample, a split strategy, a metric and a set of modelling decisions. A high score from an invalid experiment is not evidence of reliable deployment performance.

Use the companion notebooks after reading each lesson. Keep a short evaluation log: write down the prediction unit, target, prediction time, split design, metric and limitations before running a model comparison.


## Visual roadmap

Use this map to see how the module's ideas connect. Read the explanation, trace the example, run the linked practical, attempt the questions, and record one limitation before moving on.

~~~mermaid
flowchart TD
 A[State deployment prediction task] --> B[Choose a valid split design]
 B --> C[Fit preprocessing inside training folds]
 C --> D[Select model and threshold]
 D --> E[Lock all decisions]
 E --> F[Evaluate once on held-out test data]
 F --> G[Report uncertainty and subgroup limits]
~~~

![Calibration plot comparing predicted probability with observed event frequency and the ideal diagonal.](../assets/learning/module-07-calibration-curve.svg)

*Calibration is about the agreement between predicted probabilities and observed frequencies, not just class accuracy.*

**Follow-up materials:** [Worked examples](worked-examples.md) | [Exercises and solutions](exercises-solutions.md) | [Case study](case-study.md) | [Assessment](assessment.md) | [Project brief](project.md)  
**Practical notebooks:** [Notebook 1](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/19_validation_designs.ipynb) | [Notebook 2](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/20_metrics_and_calibration.ipynb) | [Notebook 3](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/21_robustness_evaluation_capstone.ipynb)


## Lesson 1: Evaluation goals, prediction units and generalisation

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


### Learning objectives
- Define the target population, observation unit, prediction time and outcome horizon.
- Explain the difference between training performance and generalisation performance.
- Describe the intended deployment setting before selecting a validation design.

### Concept and intuition
Evaluation asks how a fitted procedure is expected to perform on observations that were not used to fit or select it. The relevant question is not merely whether records are new rows. A new row from a site already seen during training is a different prediction problem from a new row from a completely new site. Predicting next month's demand is different from filling in a missing historical month. Repeated observations from one person, household, facility or region are not automatically independent.

Define the prediction unit (the entity receiving one prediction), the prediction timestamp, the information available at that timestamp and the outcome horizon. This prevents features that arrive after the decision from being treated as valid predictors.

### Worked example
A service-demand model is intended to forecast the next month's request count for existing sites. Historical months from the same sites may legitimately be available at training time, but future months must remain later than the training period. If the intended use is forecasting at new sites, an evaluation that mixes records from every site into both training and test sets is optimistic for that different deployment question.

### Guided practice
Write a one-page evaluation brief for a forecasting or classification problem. Specify the prediction unit, target, features available at prediction time, target horizon, target population and operational decision. State whether deployment involves new rows, new sites, future periods or a combination.

### Knowledge check
1. Why does the deployment setting determine the validation strategy?
2. What is the difference between a new row and a new group?
3. Give one example of information that would be unavailable at prediction time.

## Lesson 2: Holdout design and the roles of train, validation and test sets

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


### Learning objectives
- Distinguish training, validation and test data.
- Design a holdout split that reflects the target population and class distribution.
- Explain why the test set must not guide model selection.

### Concept and intuition
The training set estimates model parameters. A validation set supports model selection, hyperparameter choice, threshold selection and other development decisions. A final test set is reserved for a one-time, honest estimate after those decisions are fixed. In smaller datasets, cross-validation can replace a single validation holdout, but a final independent test set may still be needed for a final performance claim.

Stratification attempts to preserve class proportions across folds. It does not solve group dependence, temporal ordering or sampling bias. Random splitting is appropriate only when the observations are plausibly exchangeable for the intended prediction task.

### Worked example
Suppose 1,000 records contain 100 positive outcomes. An 80/20 stratified holdout aims to place approximately 80 positive cases in training and 20 in test. The split preserves the observed class ratio but says nothing about whether the same site or time period appears in both partitions. Those questions require group or time-aware constraints.

### Guided practice
Use train_test_split with and without stratify=y. Record class counts in each partition. Then write a rule for when stratification is appropriate and a separate rule for when random splitting is invalid.

### Knowledge check
1. Which partition can be used to select a threshold?
2. Why should the final test set not be inspected repeatedly?
3. Does stratification prevent site-level leakage?

## Lesson 3: K-fold, repeated and nested cross-validation

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


### Learning objectives
- Explain K-fold and stratified K-fold validation.
- Interpret fold-level scores and variation across folds.
- Explain the purpose of nested cross-validation and avoid tuning on the final test set.

### Concept and intuition
In K-fold cross-validation, observations are divided into K folds. Each fold is held out once while the remaining folds fit the estimator. The K held-out scores provide a distribution of performance estimates under the chosen split assumptions. Stratified K-fold aims to preserve class proportions. Repeated K-fold repeats random partitions to examine sensitivity to fold assignment.

Hyperparameter tuning is itself model selection. If the same folds are used to choose the best hyperparameters and report the selected model's performance, the estimate may be optimistic. Nested cross-validation uses an inner loop for tuning and an outer loop for estimating the full selection procedure. It can be computationally expensive, so the design should match the sample size and decision.

### Worked example
Five-fold validation produces MAE values of 8.1, 8.4, 7.9, 8.8 and 8.2. The mean is 8.28 and the standard deviation is about 0.34. Reporting only the best fold (7.9) would misrepresent the experiment. Reporting mean and variation is more informative, while still not a formal confidence interval for all possible future deployment settings.

### Guided practice
Use KFold for a regression task and StratifiedKFold for classification. Store every fold score, then report the mean, standard deviation and individual fold results. Compare this with a single holdout estimate and explain why the values differ.

### Knowledge check
1. What does each fold contribute to a K-fold experiment?
2. Why does the standard deviation across folds not automatically equal a confidence interval?
3. Which loop in nested cross-validation selects hyperparameters?

## Lesson 4: Grouped, temporal and spatial validation

**Source basis:** [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


### Learning objectives
- Identify repeated-measure and clustered data structures.
- Use group-aware cross-validation when groups must not cross partitions.
- Use chronological splits for future prediction.
- Explain when spatial blocking or grouped spatial validation is necessary.

### Concept and intuition
Records from the same site, person, household, organisation or machine may share hidden characteristics. If the evaluation target is a new group, all records from a group must remain in one partition. GroupKFold enforces non-overlapping groups. For imbalanced classification with groups, StratifiedGroupKFold can seek both class balance and group separation, although it cannot guarantee perfect balance when groups are few or highly unequal.

Time-dependent observations must be evaluated in the direction of prediction. TimeSeriesSplit creates expanding training windows and later test windows. The data must be ordered before splitting; a gap can exclude observations between train and test where nearby records could leak information. For spatial data, nearby locations may be correlated. Hold out complete regions, spatial blocks or buffered areas when deployment concerns new geographic areas.

### Worked example
A dataset has 48 sites observed monthly. To estimate performance at unseen sites, split on site_id with GroupKFold. To forecast future months at existing sites, sort by month_index and use chronological splits. These two experiments answer different questions and should not be combined into one unexplained score.

### Guided practice
In Notebook 19, compare ordinary K-fold, GroupKFold and TimeSeriesSplit on the synthetic service panel. For each fold, check overlap between training and test site IDs and verify that the latest training month precedes the earliest test month.

### Knowledge check
1. What constraint does GroupKFold enforce?
2. Why can ordinary shuffled K-fold be optimistic for a future forecasting problem?
3. When might a spatial block split be more appropriate than random splitting?

## Lesson 5: Leakage mechanisms and safe preprocessing pipelines

**Source basis:** [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


### Learning objectives
- Identify target, temporal, group, preprocessing and duplicate-record leakage.
- Explain why feature selection and imputation must be fitted inside training folds.
- Build pipelines that keep transformations inside cross-validation.
- Distinguish leakage prevention from representative sampling.

### Concept and intuition
Leakage occurs when information that would not be available at prediction time influences model fitting, selection or evaluation. A feature may directly encode the target, be recorded after the prediction decision, contain a future aggregate or reveal a repeated entity across folds. Preprocessing can also leak: fitting a scaler, imputer, encoder, feature selector or dimensionality reduction method on the full dataset exposes the validation data to the training procedure.

Use a scikit-learn Pipeline or ColumnTransformer so each transformation is fitted only on the training partition of each fold. Split first. Fit only on training observations. Apply the learned transformation to validation and test observations without refitting.

### Worked example
Suppose a numeric feature is standardised using the mean and standard deviation of all 1,000 observations before a cross-validation split. Each held-out fold has influenced the transformation used to train the model. Although the labels were not used, this is still information leakage. A pipeline containing StandardScaler and LogisticRegression refits the scaler separately on each training fold.

### Guided practice
Create a deliberately leaky workflow by scaling the entire dataset before cross-validation. Compare it with a pipeline that scales inside each fold. Explain why the pipeline is the valid design even when the difference in score is small.

### Knowledge check
1. Why must feature selection be performed inside the pipeline?
2. Can an identifier cause leakage even if it is not the target?
3. What is the difference between leakage and ordinary sampling bias?

## Lesson 6: Regression metrics and residual diagnostics

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


### Learning objectives
- Interpret MAE, RMSE, median absolute error and R-squared.
- Match the metric to the units and consequences of prediction error.
- Use residual plots to identify systematic error.
- Explain why metrics from different test populations are not directly comparable.

### Concept and intuition
For observed values y_i and predictions y_hat_i, MAE is the mean absolute error and is expressed in the target units. RMSE is the square root of mean squared error and penalises large errors more heavily. Median absolute error is less sensitive to a small number of extreme errors. R-squared compares the model's squared error with a mean-baseline reference; it can be negative on held-out data and does not communicate error size in operational units.

A metric is not a complete description of model behaviour. Inspect residuals against fitted values, time, site and important predictors. Look for curvature, changing spread, outliers and systematic subgroup error.

### Worked example
Model A has MAE 12 and RMSE 15; Model B has MAE 10 and RMSE 24. Model B is better on typical absolute error but has larger squared-error penalties, suggesting a few much larger errors. Which is preferred depends on whether occasional large misses are particularly costly.

### Guided practice
Evaluate the regression models in Notebook 19. Report MAE and RMSE, plot residuals against predicted demand, and compare errors across site regions and future periods. Explain which metric better reflects the operational consequences in the case study.

### Knowledge check
1. Which metric penalises large errors more strongly: MAE or RMSE?
2. Can held-out R-squared be negative?
3. What pattern in a residual plot would suggest a missing nonlinear relationship?

## Lesson 7: Classification metrics, ROC and precision-recall analysis

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


### Learning objectives
- Calculate confusion-matrix counts, precision, recall, specificity and F1.
- Explain class imbalance and the limitations of accuracy.
- Interpret ROC-AUC and average precision.
- Select a metric based on the positive class and the decision context.

### Concept and intuition
The confusion matrix counts true positives, false positives, true negatives and false negatives at a chosen threshold. Precision asks what proportion of positive predictions are correct. Recall (sensitivity) asks what proportion of actual positives are found. Specificity measures the proportion of actual negatives correctly rejected. F1 is the harmonic mean of precision and recall.

Accuracy can be misleading when one class dominates. ROC curves plot true-positive rate against false-positive rate across thresholds. Precision-recall curves focus on performance for the positive class and are often more informative when positives are rare. ROC-AUC and average precision measure ranking over thresholds; neither chooses the operational threshold for you.

### Worked example
A classifier is evaluated on 1,000 records, with 100 actual positives. It predicts 80 positives: 60 are true positives and 20 are false positives. It therefore has recall 60/100 = 0.60 and precision 60/80 = 0.75. It finds 60 positives but misses 40; whether that is acceptable depends on the consequences of missed cases.

### Guided practice
Use Notebook 20 to plot ROC and precision-recall curves. Compare the results with the confusion matrix at thresholds 0.3, 0.5 and 0.7. Explain why a single threshold is not enough to summarise ranking quality.

### Knowledge check
1. What does precision measure?
2. Why can accuracy be misleading for an imbalanced dataset?
3. What does ROC-AUC measure, and what decision does it not make?

## Lesson 8: Decision thresholds, costs and utility

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


### Learning objectives
- Distinguish a ranking model from a decision rule.
- Calculate expected decision cost at different thresholds.
- Select a threshold using validation data and a pre-specified cost structure.
- Explain why a universal 0.5 threshold is not generally optimal.

### Concept and intuition
A probability model estimates a risk or event probability. A threshold converts that score into an action. The appropriate threshold depends on the costs of false positives and false negatives, the available capacity and the policy constraints. The threshold should be chosen on training/validation data, not the final test set.

A simple expected cost is C = c_FP × FP + c_FN × FN, where each cost is defined for the decision context. If the costs are not known, report a threshold-performance trade-off and avoid inventing one.

### Worked example
At threshold 0.4, a model produces 18 false positives and 12 false negatives. At threshold 0.7, it produces 6 false positives and 28 false negatives. If false negatives have cost 5 and false positives cost 1, the respective costs are 78 and 146. The lower threshold is preferred under this illustrative cost structure. This is not a universal recommendation; a different capacity or cost structure could change the decision.

### Guided practice
In Notebook 20, define an explicit cost ratio, choose a threshold using validation predictions, and freeze it before evaluating the test set. Compare the chosen threshold with 0.5. Write down the stakeholder assumptions behind the costs.

### Knowledge check
1. Why should a threshold be selected outside the final test set?
2. How does increasing the cost of false negatives affect the preferred threshold?
3. What should be reported when reliable cost estimates are unavailable?

## Lesson 9: Probability calibration and proper scoring rules

**Source basis:** [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18); [Guo et al. (2017)](references.md#guo-2017); [Gneiting and Raftery (2007)](references.md#gneiting-raftery-2007).


### Learning objectives
- Distinguish discrimination from calibration.
- Interpret reliability diagrams.
- Calculate and interpret Brier score and log loss.
- Explain how a calibration model must be fitted without test-set leakage.

### Concept and intuition
Discrimination concerns ranking positive cases above negative cases. Calibration concerns whether predicted probabilities correspond to observed event frequencies. Among cases assigned probability near 0.7, approximately 70% should be positive in a well-calibrated model, subject to sampling uncertainty and the chosen binning scheme.

Brier score is mean squared probability error for binary outcomes. Log loss strongly penalises confident incorrect probabilities. These are proper scoring rules, but neither isolates calibration alone: they also reflect discrimination/resolution and outcome uncertainty. Reliability diagrams compare mean predicted probability with observed positive frequency across bins. Small samples per bin make the diagram noisy.

Calibration methods such as sigmoid or isotonic mapping must be fitted using training data or cross-validation within training data. Never fit calibration using the final test outcomes.

### Worked example
A group of 100 cases receives an average predicted probability of 0.8, but only 55 cases are positive. This bin shows overconfidence: the predictions are too high for the observed frequency. A different bin with mean prediction 0.3 and observed frequency 0.32 is closer to calibration.

### Guided practice
Fit a calibrated classifier inside the training partition in Notebook 20. Plot a reliability diagram and inspect the distribution of predicted probabilities. Compare Brier score and log loss with an uncalibrated model, while explaining why a lower score is not a pure measure of calibration.

### Knowledge check
1. What does calibration mean for predictions near 0.8?
2. How does discrimination differ from calibration?
3. Why must calibration be fitted without access to the final test labels?

## Lesson 10: Bootstrap uncertainty and paired model comparison

**Source basis:** [James et al. (2023)](references.md#james-2023); [Gneiting and Raftery (2007)](references.md#gneiting-raftery-2007).


### Learning objectives
- Explain why an estimated metric varies with the evaluation sample.
- Construct a bootstrap interval for a performance metric.
- Compare two models on matched resamples.
- Explain what a bootstrap interval does and does not capture.

### Concept and intuition
A reported metric is an estimate based on a finite sample. The non-parametric bootstrap resamples evaluation cases with replacement and recomputes the metric. Percentile intervals describe the variation under the empirical resampling scheme. They do not correct a biased evaluation design, leakage, distribution shift or unrepresentative sampling.

For model comparison, resample the same observations for both models and calculate the metric difference on each resample. This paired design preserves the fact that both models were evaluated on the same cases. A confidence interval around the difference is more useful than comparing two unrelated intervals.

### Worked example
Suppose two regressors are evaluated on the same 200 cases. Their MAEs are 10.2 and 9.6. Bootstrap the cases and calculate MAE(Model B) − MAE(Model A) for each resample. If the interval for the difference spans zero, the sample does not provide strong evidence that one model is consistently better under that metric and resampling assumption.

### Guided practice
Use the bootstrap utility in Notebook 21 to construct an interval for ROC-AUC or MAE. Resample the test cases jointly for two candidate models and interpret the interval for their paired metric difference.

### Knowledge check
1. What unit is resampled in a case bootstrap?
2. Why should model comparisons use the same resampled observations?
3. Does a narrow bootstrap interval prove that a model will be robust under future distribution shift?

## Lesson 11: Subgroup robustness, sensitivity and distribution shift

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18).


### Learning objectives
- Compare performance across pre-specified subgroups.
- Distinguish subgroup variation from causal explanations.
- Identify covariate, label and concept shift.
- Conduct sensitivity analysis under plausible evaluation changes.

### Concept and intuition
A model can have acceptable aggregate performance while performing poorly for a particular region, time period or operational subgroup. Report group sample sizes alongside metrics; small groups produce unstable estimates. Do not infer why a gap exists from a metric table alone. Investigate measurement quality, missingness, sample composition, process differences and model limitations.

Distribution shift occurs when the deployment data differ from the evaluation data. Covariate shift concerns changes in the predictor distribution; label shift concerns changes in outcome prevalence; concept drift concerns changes in the relationship between predictors and outcomes. These distinctions can guide monitoring, but they cannot be inferred reliably from one score.

### Worked example
An evaluation reports 0.82 overall recall. By region, recall is 0.91 in Region A and 0.58 in Region B. Region B has only 40 positive cases, so its estimate is uncertain. Report the sample size and interval, investigate whether data quality or workflow differs, and avoid describing the gap as an inherent property of the region or its population.

### Guided practice
In Notebook 21, calculate performance by region and cohort month. Add sample counts, compare subgroup intervals where practical, and document one plausible explanation and one alternative explanation for every important gap.

### Knowledge check
1. Why should subgroup sample sizes accompany metrics?
2. What is the difference between covariate shift and concept drift?
3. Does an observed subgroup gap by itself establish discrimination or its cause?

## Lesson 12: Reproducible evaluation reports and capstone defence

**Source basis:** [James et al. (2023)](references.md#james-2023); [scikit-learn User Guide (1.8)](references.md#sklearn-guide-18); [Gneiting and Raftery (2007)](references.md#gneiting-raftery-2007).


### Learning objectives
- Produce an evaluation report with traceable data, split and metric choices.
- Explain model-selection decisions and limitations.
- Distinguish an exploratory result from a final test result.
- Communicate findings to technical and non-technical stakeholders.

### Concept and intuition
An evaluation report should allow another analyst to reproduce the result and understand what it means. Record dataset version, synthetic/real status, feature definitions, excluded fields, prediction timing, split strategy, random seeds, preprocessing pipeline, model parameters, scoring rules, threshold-selection method and software versions.

The final report must separate development evidence from the reserved test result. Do not repeatedly inspect the test set, select a model based on it and then report the same score as an unbiased estimate. When test performance informs a new development cycle, a new untouched evaluation set or a clearly documented limitation is required.

### Worked example
A report states: "The grouped five-fold validation MAE was 11.4 requests; future-period holdout MAE was 13.1. The second estimate is more aligned with forecasting at existing sites. Performance was lower in the final two months, where demand increased. The model is a planning aid and must not allocate supplies without human review." This describes both the metric and the evaluation context.

### Guided practice
Complete the Module 07 capstone. Present the design before the result, show fold-level and held-out performance, justify the metric, discuss uncertainty and subgroup results, and state the situations where the model should not be used.

### Knowledge check
1. Which decisions should be recorded to make an evaluation reproducible?
2. Why should a final test score not guide repeated model selection?
3. What information must accompany a subgroup metric?

## Module completion checklist

- [ ] I can define the deployment question and prediction unit.
- [ ] I can justify a holdout and cross-validation strategy.
- [ ] I can demonstrate group separation and chronological ordering.
- [ ] I can explain and prevent preprocessing and target leakage.
- [ ] I can select regression and classification metrics for the decision.
- [ ] I can interpret ROC/PR curves, thresholds and calibration.
- [ ] I can estimate uncertainty and perform paired model comparisons.
- [ ] I can investigate subgroup performance and distribution shift.
- [ ] I can produce a reproducible evaluation report with limitations.

**References:** See the [module bibliography and lesson-to-source map](references.md) for verified publication details and topic-specific source links.

## Continue through the course

<div class="module-path-nav" markdown>

<div markdown>

<span class="path-label">PREVIOUS MODULE</span>

[Module 06: Supervised Learning](../module-06/index.md)

</div>

<div markdown>

<span class="path-label">NEXT MODULE</span>

[Module 08: Unsupervised Learning](../module-08/index.md)

</div>

</div>
