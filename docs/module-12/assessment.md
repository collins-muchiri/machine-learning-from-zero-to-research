# Module 12 assessment and marking rubric

## Assessment structure

Total: **100 points**. The proposed pass mark is 70%. A technically correct transformation does not receive full credit if it uses future information, cannot be reproduced or is interpreted beyond the evidence.

| Component | Points |
|---|---:|
| Feature types and domain-informed design | 10 |
| Missing values and categorical encoding | 10 |
| Scaling, transformations and interactions | 10 |
| Feature selection and regularisation | 10 |
| Text and time-series feature construction | 10 |
| Leakage-safe pipeline and representation evaluation | 20 |
| Reproducible capstone | 25 |
| Communication and reflection | 5 |
| **Total** | **100** |

## Knowledge assessment: 20 points

Answer questions on feature roles, missingness assumptions, scaling, categorical encoding, interactions, feature selection, temporal lags, embeddings, drift and feature-store concepts.

- 18–20: Accurate explanations, clear assumptions and correct identification of leakage risks.
- 14–17: Mostly correct, with minor gaps in assumptions or interpretation.
- 10–13: Partial understanding; several distinctions or steps remain unclear.
- 0–9: Important concepts are confused or answers do not address the prediction task.

## Practical pipeline assessment: 40 points

| Criterion | Points | Proficient evidence |
|---|---:|---|
| Feature schema and data dictionary | 5 | Correct types, roles, units and availability times |
| Missingness and categorical rules | 5 | Training-fitted imputers and unknown-category policy |
| Scaling and derived features | 5 | Correct training-only transformations and justified interactions |
| Feature selection | 5 | Selection fitted within training folds and limitations stated |
| Text and temporal features | 5 | Vocabulary fitted on training data; lags exclude current/future observations |
| Pipeline integration | 10 | Reusable ColumnTransformer/Pipeline with stable inference behaviour |
| Tests and validation | 5 | Tests cover valid inputs, edge cases and invalid configurations |

A pipeline that fits an imputer, scaler, encoder, vocabulary, feature selector or embedding on the full dataset cannot receive the leakage-safe pipeline points.

## Capstone assessment: 35 points

| Criterion | Points | Proficient evidence |
|---|---:|---|
| Domain framing and feature availability | 5 | Prediction time, target and valid inputs are explicit |
| Controlled representation comparison | 7 | Baseline, alternatives and common evaluation design |
| Evaluation and error analysis | 6 | Suitable metrics, uncertainty or repeated evidence, subgroup/time checks where relevant |
| Drift analysis | 5 | Stable reference, consistent bins/categories and cautious interpretation |
| Reproducibility manifest | 5 | Source snapshot, transformations, cutoff and code revision recorded |
| Operational and ethical review | 4 | Limitations, privacy, proxy and training-serving consistency considered |
| Communication | 3 | Report is clear, reproducible and accurately scoped |

## Technical communication and reflection: 5 points

Provide a concise explanation of one feature decision, one discarded feature, one leakage control and one limitation that affects use of the model.

## Feedback guidance

Feedback should identify:

1. What the learner implemented correctly.
2. Which assumption or transformation needs revision.
3. What evidence is missing.
4. The next concrete experiment or documentation change.

## Academic integrity and reproducibility

Submit the notebook outputs or execution instructions, source code, unit tests, feature manifest and evaluation protocol. Cite external methods and documentation. Disclose generative or automated tools used for code or text. Synthetic data are suitable for this exercise; do not include personal or sensitive operational records.
