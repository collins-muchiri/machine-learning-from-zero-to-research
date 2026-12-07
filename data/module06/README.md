# Module 06 synthetic datasets

The two CSV files in this directory are deterministic synthetic training datasets. They contain no real beneficiary, patient, employee, organisation or programme records. They are provided to practise supervised regression and classification.

## Licence

The synthetic records are released under CC0-1.0 for unrestricted educational reuse. Preserve the synthetic-data statement when redistributing them.

## 1. service_demand_regression.csv

**Grain:** one synthetic site-period observation per row.

| Field | Description | Role |
|---|---|---|
| record_id | Synthetic observation key | Identifier; exclude from predictors |
| catchment_households | Synthetic catchment size | Feature |
| mean_rainfall_mm | Period rainfall in millimetres | Feature |
| road_distance_km | Distance to a supply hub, kilometres | Feature |
| site_capacity | Nominal service capacity, arbitrary units | Feature |
| road_access_index | Synthetic index from 0.15 to 1.0 | Feature |
| month_index | Month number from 1 to 12 | Feature |
| service_requests | Simulated request count | Regression target |

The target is generated from a known nonlinear-free signal with seasonal variation and random noise. The construction is for learning; it is not a validated model of actual demand.

## 2. referral_completion_classification.csv

**Grain:** one synthetic referral record per row.

| Field | Description | Role |
|---|---|---|
| record_id | Synthetic referral key | Identifier; exclude from predictors |
| waiting_days | Wait before referral action | Feature |
| travel_distance_km | Travel distance, kilometres | Feature |
| follow_up_contact | Whether a follow-up contact was recorded, 0/1 | Feature |
| case_complexity | Synthetic ordinal score, 1 to 5 | Feature |
| language_match | Whether language support was available, 0/1 | Feature |
| site_workload | Synthetic workload index | Feature |
| site_cluster | Synthetic A/B/C grouping for descriptive slices | Grouping field; exclude from default predictors |
| referral_completed | Simulated completion label, 0/1 | Binary target |

The binary target is generated from a probabilistic process with noise. The fields are illustrative predictors, not established causal factors. The model must not be used to make real decisions about individual referrals.

## Use restrictions and interpretation

- Use only the documented feature columns; exclude identifiers and target columns from X.
- The data are synthetic and do not encode real programme performance.
- Predictive association does not establish causality.
- The model output is a teaching estimate, not an operational decision rule.
