# Module 11 case study: Optimising a public-service prediction system

## Scenario

A fictional public-service organisation wants to forecast weekly service requests so it can plan staffing. The team has synthetic historical records with weekly request counts, staffing hours, service categories, seasonal indicators and processing times.

The team has three goals:

1. Make predictions useful enough for planning.
2. Keep training and inference costs within an operational budget.
3. Explain why the chosen optimisation method is appropriate and where it may fail.

No real beneficiary records are used. The dataset must be generated from documented assumptions and a fixed random seed.

## Roles

Work individually or in a group of three:

- **Modelling analyst:** defines the prediction target, features and objective.
- **Optimisation analyst:** compares algorithms and diagnoses convergence.
- **Evaluation reviewer:** checks data splitting, metrics, reproducibility and limitations.

For an individual learner, rotate through all three roles and keep a short decision log.

## Investigation tasks

| Question | Lesson | Evidence |
|---|---|---|
| Why is training slow or unstable? | 01 | Feature scales, contours and conditioning discussion |
| Does mini-batch training help? | 02 | Batch-size comparison |
| Does momentum change the optimisation path? | 03 | Loss and gradient histories |
| Which learning-rate schedule is reasonable? | 04 | Schedule plot and controlled comparison |
| Does a penalty reduce model complexity? | 05 | Coefficient comparison |
| Is a second-order method useful? | 06 | Solver outcomes and evaluation cost |
| Are resource constraints satisfied? | 07 | Feasibility calculations |
| Which model offers an acceptable trade-off? | 08 | Pareto plot |
| Which hyperparameters improve validation performance? | 09 | Search log and selected configuration |
| Can another learner reproduce the result? | 10 | Environment, seeds, scripts and report |

## Data design

Generate at least 200 weekly observations. Include seasonality, a trend, random variation and a small number of operational predictors. Document every generating rule and the meaning and units of each column. Do not imply that synthetic relationships are empirical findings about a real public service.

## Investigation procedure

1. Define the prediction unit and forecast horizon.
2. Create a time-aware training, validation and test split. Preserve chronology.
3. Establish a simple baseline before tuning.
4. Inspect feature scales and apply preprocessing inside the training pipeline.
5. Compare at least two optimisation strategies where the model and solver support a fair comparison.
6. Use validation data for algorithm and hyperparameter selection.
7. Compare error, training time, inference latency and, where appropriate, model complexity.
8. Investigate performance across service categories or periods.
9. Repeat stochastic experiments with multiple documented seeds.
10. Write a decision memo that explains why the selected method is suitable for the stated requirements.

## Discussion prompts

- Would a model with slightly higher prediction error be preferable if it is much faster?
- What changes when the next year's service-demand pattern differs from the historical pattern?
- Does feature scaling change the original meaning of a coefficient?
- What evidence would cause the team to stop using the model?
- Which conclusions are supported by a synthetic experiment, and which would require real operational evidence?

## Deliverables

- Reproducible synthetic data generator and data dictionary.
- A notebook with optimisation comparisons.
- A table of results and diagnostic plots.
- A short methods note describing objective, constraints and validation design.
- A two-page decision memo.
- A limitations and reproducibility checklist.

## Acceptance criteria

The submission is accepted when data generation is documented; the time split is leakage-safe; the baseline and alternatives are compared fairly; all optimisation settings are recorded; results can be regenerated; diagrams are labelled; and the decision memo distinguishes evidence from assumptions.
