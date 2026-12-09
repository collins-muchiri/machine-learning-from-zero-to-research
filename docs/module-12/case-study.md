# Case study: Feature engineering for a fictional service-centre workload model

## Context

A fictional public-service network wants to estimate next-day service-centre workload so that managers can plan staffing. The aim is to forecast aggregate demand, not to score individuals or determine eligibility for a service.

All records in this case study are synthetic. The exercise contains no beneficiary names, contact details, case notes from real people or operational data.

## Decision and prediction time

The prediction is made at 18:00 local centre time for the following day. A feature is valid only when its underlying information was available to the system by that cutoff.

The outcome is the number of requests arriving at the centre on the following calendar day. This is a count forecast. A row represents one centre and one prediction date.

## Synthetic feature dictionary

| Field | Type | Meaning | Available by cutoff? |
|---|---|---|---|
| centre_id | Identifier | Fictional centre code | Yes |
| prediction_date | Datetime | Local date for which demand is forecast | Yes |
| open_requests_at_cutoff | Count | Requests still open at 18:00 | Yes, if snapshot is complete |
| arrivals_previous_7d | Count | Requests recorded in the seven days before cutoff | Yes, subject to event-time checks |
| median_travel_minutes | Numeric | Centre-level median from an approved historical aggregate | Yes, if calculated before cutoff |
| service_channel_mix | Categorical features | Prior-period channel proportions or categories | Yes, if the window closes before cutoff |
| holiday_flag | Binary | Whether the forecast date is a defined holiday | Yes, from a versioned calendar |
| notes_summary | Text | Approved aggregate operational notes | Only if available by cutoff and privacy-reviewed |
| next_day_arrivals | Target | Count of arrivals during the forecast date | No; this is the outcome |

The `centre_id` is useful for joining or grouping, but it should not be treated as a numeric measurement without a specific modelling rationale. `next_day_arrivals` is a target and must never appear in a feature calculation for the same prediction row.

## Investigation questions

1. Does the request count have a stable definition across centres and time?
2. Are historical aggregates computed using event time, processing time or both?
3. What happens to records that arrive late or are corrected after the cutoff?
4. Which missingness patterns arise from unavailable sources rather than zero demand?
5. Are centre and channel categories stable across the evaluation period?
6. Do local holidays and time zones use a documented calendar version?
7. Does the text field contain personal or sensitive information? If so, do not use it in this exercise.

## Feature design

Create candidate features in groups:

- **History:** lagged arrivals and trailing seven-day means that stop before the cutoff.
- **Capacity and workload:** open requests at cutoff, with a clear snapshot timestamp.
- **Calendar:** weekday, month, holiday and cyclical weekday features.
- **Categorical:** channel mix and region, with explicit unknown-category handling.
- **Numeric:** scaling and optional log transformation for skewed counts.
- **Interactions:** a limited number of justified interactions, such as open workload multiplied by a capacity indicator.

Do not create a feature merely because it improves one validation score. Explain its source, domain meaning and availability.

## Evaluation design

Use a chronological split. Train on earlier prediction dates and evaluate on later dates. Use a gap or embargo if outcomes or source aggregates arrive with a delay. Fit imputers, category encoders, scalers, feature selection and any text vocabulary inside the training pipeline.

Compare at least:

1. A simple historical-mean or last-period baseline.
2. A numeric/calendar pipeline.
3. A mixed-type pipeline with categorical and approved text features.

Report MAE and RMSE, error by centre and time period, prediction latency, feature count and stability. A percentage metric may be misleading when the observed demand is zero or very small.

## Drift and reproducibility

Choose a reference period and report numeric and categorical feature drift. Include missing-rate changes and new categories. PSI is a monitoring signal, not proof of performance loss.

Create a manifest containing the feature definitions, source snapshot, fit-data cutoff and code revision. Retain the fitted pipeline, model, environment lock, data-generation seed and evaluation split definition.

## Deliverables

- A data dictionary and feature-availability table.
- A leakage-safe preprocessing and modelling pipeline.
- A time-based evaluation report and baseline comparison.
- A feature drift report with an interpretation note.
- A versioned feature manifest and reproducibility instructions.
- A short ethics and operational limitations review.

## Discussion

Which feature would you remove first if the model needed to run with a one-second latency budget? Which transformation is most likely to become inconsistent between training and inference? What evidence would you request before allowing a newly introduced feature into a service that affects the public?
