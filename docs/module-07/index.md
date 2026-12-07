# Module 07: Model Evaluation and Validation

> **New to this material?** Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with mathematical notation, formulas, technical vocabulary and code examples.

> **Visual revision:** [Open the course gallery](../visual-learning-gallery.md) for a labelled chart, concept prompt and revision questions linked to this module.


## Purpose

A predictive model is useful only when its evaluation estimates performance under the conditions in which it will be used. This module teaches learners to design credible evaluation experiments, prevent leakage, choose validation strategies for independent, grouped, spatial and time-dependent data, select decision-relevant metrics, assess probability calibration, quantify uncertainty and investigate robustness across important subgroups.

The module extends the supervised models introduced in [Module 06](../module-06/index.md). It does not repeat model fitting as its main objective. Instead, learners will challenge the validity of evaluation results and defend the evidence behind model selection.

## Target audience and prerequisites

Learners who have completed Modules 00–06 or can demonstrate equivalent knowledge of Python, pandas, NumPy, probability, statistical inference, supervised regression and classification, scikit-learn pipelines and basic train/test evaluation.

## Learning outcomes

By the end of this module, learners can:

1. Define the target population, prediction unit, prediction time, outcome horizon and intended deployment setting for an evaluation.
2. Design train, validation and test partitions that reflect the data-generating and deployment process.
3. Choose and implement K-fold, stratified, repeated, grouped, time-aware and spatially grouped validation.
4. Identify target leakage, temporal leakage, group contamination, preprocessing leakage and selection bias.
5. Build pipelines that fit imputation, scaling, encoding, feature selection and calibration inside the training folds.
6. Select regression and classification metrics that reflect error structure, class imbalance and operational consequences.
7. Interpret ROC and precision-recall curves, confusion matrices, calibration diagrams, Brier score and log loss.
8. Select a classification threshold using validation data and a documented decision-cost function.
9. Quantify uncertainty in evaluation metrics and paired model comparisons using bootstrap resampling.
10. Investigate subgroup performance, temporal degradation, sensitivity to assumptions and distribution shift.
11. Produce a reproducible evaluation report that communicates limitations and avoids unsupported claims.

## Duration and workload

**Four weeks, 40–48 hours.** A suggested schedule is 10–12 hours each week. Learners should complete the lessons, notebooks, exercises and final project in sequence.

## Module map

| Week | Lessons | Central question | Evidence |
|---|---|---|---|
| 1 | 1–3 | What new observations should the model be tested on? | Written evaluation design and split diagnostics |
| 2 | 4–6 | How do we prevent contamination and choose useful metrics? | Group/time split experiment and leakage-safe pipeline |
| 3 | 7–9 | How do metrics and probabilities support a decision? | Metric comparison and calibrated threshold report |
| 4 | 10–12 | How certain and robust is the measured performance? | Bootstrap intervals, subgroup analysis and evaluation dossier |

## Practical notebooks

| Notebook | Lab | Main outputs |
|---|---|---|
| [19. Validation designs](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/19_validation_designs.ipynb) | Compare random, stratified, grouped and chronological splits | Fold diagnostics, contamination checks and cross-validation score distributions |
| [20. Metrics and calibration](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/20_metrics_and_calibration.ipynb) | Compare metrics, thresholds and calibrated probabilities | Confusion matrices, ROC/PR curves, reliability diagram and decision table |
| [21. Robustness evaluation capstone](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/21_robustness_evaluation_capstone.ipynb) | Compare models under grouped and temporal evaluation | Bootstrap intervals, subgroup report and reproducible evaluation summary |

## Datasets and software

The module uses deterministic synthetic datasets created by the module07 synthetic data utilities. The datasets represent repeated service-site observations over time and synthetic referral-completion records. They contain no real personal, beneficiary or operational records.

The lab environment uses Python, NumPy, pandas, Matplotlib, SciPy, scikit-learn, Jupyter and pytest. No external API, paid service or network data download is required.

See the [dataset guide](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/data/module07/README.md) for data dictionaries, generation methods and responsible-use notes.

## Assessment

| Component | Weight |
|---|---:|
| Evaluation design and validation reasoning | 20 |
| Leakage audit and pipeline implementation | 20 |
| Metric selection, thresholds and calibration | 20 |
| Uncertainty and robustness analysis | 20 |
| Final reproducible evaluation dossier | 20 |
| **Total** | **100** |

The detailed criteria are in the [assessment guide](assessment.md).

## Capstone

**Reliable prediction under deployment constraints.** Learners will evaluate a synthetic service-demand regressor and referral-completion classifier. They must select evaluation designs that reflect repeated sites and future periods, compare models with appropriate metrics, prevent leakage, quantify uncertainty, assess subgroups and write a decision-focused report.

See the [capstone specification](project.md), [case study](case-study.md), [worked examples](worked-examples.md) and [exercises with solutions](exercises-solutions.md).

## Completion standard

A learner completes the module when they can submit a clean, reproducible repository containing:

- A written definition of the prediction task and deployment setting.
- A justified holdout and cross-validation design.
- Tests showing that grouped or temporal splits do not violate the stated constraints.
- A pipeline that learns preprocessing only from its training data.
- A comparison of at least one simple baseline and two candidate models.
- Metrics selected before inspecting final test results.
- Calibration and threshold analysis where probability predictions are used.
- Uncertainty intervals and subgroup or shift analysis.
- A report that explains limitations, intended use and actions that should not be automated.

## Further study

- [scikit-learn cross-validation guide](https://scikit-learn.org/stable/modules/cross_validation.html)
- [scikit-learn common pitfalls and data leakage](https://scikit-learn.org/stable/common_pitfalls.html)
- [scikit-learn model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html)
- [scikit-learn probability calibration](https://scikit-learn.org/stable/modules/calibration.html)
- [Module development standard](../module-development-standard.md)


## Next step

Continue to [Module 08: Unsupervised Learning](../module-08/index.md). Review the completion standard above before progressing.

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
