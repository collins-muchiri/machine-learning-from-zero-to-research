# Module 07 assessment and marking rubric

## Assessment structure

The module is assessed out of 100 points. Learners must demonstrate that the evaluation design is valid before the numerical results are considered.

| Component | Points | Evidence |
|---|---:|---|
| Evaluation design and validation reasoning | 20 | Written task definition, split plan and justification |
| Leakage audit and pipeline implementation | 20 | Feature timing table, safe preprocessing pipeline and split assertions |
| Metric selection, thresholds and calibration | 20 | Regression/classification metric report, threshold analysis and reliability diagram |
| Uncertainty and robustness analysis | 20 | Bootstrap intervals, paired model comparison and subgroup/shift analysis |
| Final reproducible evaluation dossier | 20 | Clean notebooks, reproducible environment, report and limitations |
| **Total** | **100** | |

## Knowledge assessment

Answer in complete sentences and show calculations where requested.

1. Explain why random stratified splitting may be invalid for data with repeated sites.
2. Distinguish validation from final test data.
3. Explain how a pipeline prevents preprocessing leakage.
4. Compare MAE and RMSE.
5. Explain the difference between ROC-AUC and average precision.
6. Define calibration and describe a reliability diagram.
7. Explain why a 0.5 probability threshold is not universally optimal.
8. Describe what a bootstrap interval represents.
9. Give examples of covariate shift and concept drift.
10. Explain why subgroup metrics need sample sizes and uncertainty.

## Practical assessment

Learners receive synthetic site-panel and referral-completion data. They must:

- Define a deployment-relevant evaluation target.
- Use at least one appropriate split design and explain why it is appropriate.
- Demonstrate group separation or chronological ordering programmatically.
- Construct a leakage-safe pipeline.
- Compare a simple baseline and at least two candidate estimators.
- Select metrics before inspecting final test outcomes.
- Evaluate threshold and probability calibration where applicable.
- Quantify metric uncertainty and compare at least two models on paired resamples.
- Report performance for pre-specified subgroups with sample counts.
- Document limitations and intended use.

## Marking rubric

| Criterion | Excellent | Competent | Developing | Points |
|---|---|---|---|---:|
| Evaluation design | Deployment assumptions explicit; split matches data structure; limitations defended | Mostly appropriate split and assumptions | Random split without sufficient justification or unclear prediction target | 20 |
| Leakage prevention | Feature timing audited; all learned preprocessing within pipeline; group/time assertions pass | Pipeline correct with minor omissions | Full-data preprocessing or unresolved feature leakage | 20 |
| Metrics and calibration | Metrics justified by consequences; thresholds chosen on validation data; calibration interpreted accurately | Relevant metrics and threshold report with limited explanation | Accuracy-only or test-set threshold selection | 20 |
| Uncertainty and robustness | Paired bootstrap, subgroup sample counts and shift analysis interpreted cautiously | Uncertainty and subgroup checks present | Point estimates only or unsupported subgroup conclusions | 20 |
| Reproducibility and communication | Clean execution, traceable configuration, clear tables, limitations and actions | Mostly reproducible report | Missing instructions, incomplete results or overclaimed findings | 20 |

## Performance levels

- **90–100, Advanced:** Evaluation is aligned to deployment, leakage is controlled, uncertainty and subgroup evidence are interpreted responsibly, and the dossier is reproducible.
- **75–89, Proficient:** Core validation and metric choices are correct, with minor gaps in robustness or communication.
- **60–74, Developing:** A working model comparison exists, but important assumptions, split constraints or uncertainty are weakly explained.
- **Below 60, Not yet competent:** Evaluation design is invalid, leakage remains, or the report makes unsupported performance claims.

## Feedback and resubmission

Feedback should identify the exact design or interpretation gap, point to the relevant lesson, and specify the evidence required to correct it. Learners may revise their evaluation plan, code and report. A high model score does not compensate for an invalid split or data leakage.

## Academic integrity and responsible reporting

Use only the provided synthetic data or datasets whose terms permit the intended use. Do not claim that synthetic results represent real programme outcomes. Disclose assumptions, code adaptations and external sources. Never fabricate scores, bootstrap intervals or experimental results.
