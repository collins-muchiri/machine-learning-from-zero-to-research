# Module 15 assessment and marking rubric

## Assessment structure

Total: **100 points**. Proposed pass mark: 70%. Correct code without a valid split design, correct image-coordinate interpretation and class-wise evaluation is incomplete.

| Component | Points |
|---|---:|
| Knowledge and mathematical reasoning | 25 |
| Practical implementation and evaluation | 40 |
| Reproducible portfolio capstone | 30 |
| Communication and reflection | 5 |
| **Total** | **100** |

## Knowledge assessment: 25 points

- **22–25:** Correctly explains image representation, convolution, receptive fields, transfer learning and task-specific metrics; calculations and assumptions are explicit.
- **18–21:** Strong understanding with minor omissions in formulas, coordinate conventions or metric interpretation.
- **13–17:** Partial understanding; several operations, dimensions or evaluation assumptions remain unclear.
- **0–12:** Important concepts such as image layout, IoU, leakage or class-wise errors are confused.

Use the ten knowledge checks in the lesson pages as formative preparation. The examination should include image dimensions, a convolution output calculation, a receptive-field or parameter-count calculation, and interpretation of a class-wise result.

## Practical implementation: 40 points

| Criterion | Points | Proficient evidence |
|---|---:|---|
| Image source and data handling | 5 | Declared source, units, channel order, metadata and permitted use |
| Preprocessing | 7 | Correct shape/range handling with transformations justified |
| Convolution and architecture reasoning | 8 | Correct output dimensions, parameter count and receptive-field explanation |
| Task metrics | 10 | Correct class metrics, box IoU or mask IoU with conventions stated |
| Tests and reproducibility | 5 | Deterministic code, input validation and meaningful edge-case tests |
| Robustness experiment | 5 | Plausible shift or corruption, comparable clean/shifted evaluation |
| **Total** | **40** | |

## Capstone: 30 points

| Criterion | Points | Proficient evidence |
|---|---:|---|
| Problem framing and baseline | 5 | Prediction unit, intended use, baseline and error consequences defined |
| Model and data design | 6 | Architecture, preprocessing, provenance and trainable parameters documented |
| Evaluation design | 7 | Independent spatial/temporal split and class-wise metrics |
| Robustness and error review | 5 | Shift experiment and reviewed representative failures |
| Reproducibility | 4 | Environment, seed, split manifest and clean run instructions |
| Responsible use | 3 | Privacy, human review, limitations and stop-use conditions |
| **Total** | **30** | |

## Communication and reflection: 5 points

- **5:** Clear report, readable figures, accurate uncertainty and limitations.
- **3–4:** Understandable report with minor omissions.
- **1–2:** Results are difficult to reproduce or interpret.
- **0:** No meaningful interpretation or reporting.

## Non-compensable errors

A proficient rating is not possible if imagery or labels are used without checking rights; overlapping or augmented versions of the same source cross the train/test split; integer masks are resized with an inappropriate interpolator; box coordinates are not mapped back after resizing; only aggregate accuracy is reported for an imbalanced task; or a synthetic score is presented as evidence of operational readiness.

## Feedback guidance

Identify whether the learner's main gap is image representation, mathematical operations, task metrics, split design or responsible interpretation. Ask for a concrete diagnostic such as a shape trace, filter calculation, coordinate overlay, class-wise confusion matrix or spatial split diagram. Do not recommend a larger model before checking the data and evaluation design.
