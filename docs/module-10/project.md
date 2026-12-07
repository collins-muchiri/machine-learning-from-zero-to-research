# Module 10 portfolio project: Probabilistic service-demand forecast

## Objective

Build a reproducible forecasting workflow that reports both a point estimate and a defensible measure of predictive uncertainty. Explain how the result could support a planning decision without presenting the forecast as certainty.

## Required tasks

1. Generate or document a suitable dataset. If you use synthetic data, label it clearly and explain the data-generating process.
2. Define the target, unit, forecast horizon and available predictors.
3. Establish a simple baseline and at least one probabilistic or interval-producing approach.
4. Split data into training, calibration/validation and final test sets in a way that reflects the intended deployment setting.
5. Report MAE and RMSE for point forecasts.
6. Report empirical prediction-interval coverage and average interval width.
7. For probability forecasts, report calibration and at least one proper scoring rule.
8. Inspect performance across meaningful subgroups and discuss small-sample limitations.
9. Run automated checks and make the notebook reproducible from a clean kernel.
10. Write a decision memo explaining how uncertainty affects the action.

## Acceptance criteria

- All code runs from top to bottom with a fixed seed.
- Every public helper function has a docstring and validates important inputs.
- The final test data are not used to tune models or intervals.
- The report names the interval type and states the assumptions behind its interpretation.
- Coverage and width are reported together.
- The limitations section discusses distribution shift, data quality and subgroup performance.
- No causal claim is made from predictive importance or association alone.

## Suggested submission structure

```text
module10-project/
├── README.md
├── notebooks/
│   └── probabilistic_forecast.ipynb
├── src/
│   └── forecast.py
├── tests/
│   └── test_forecast.py
└── report/
    ├── figures/
    └── decision_memo.md
```

## Reflection

What evidence would make you widen the interval, retrain the model or stop using the forecast? What would you tell a manager who asks for a guarantee that demand will stay inside the interval?
