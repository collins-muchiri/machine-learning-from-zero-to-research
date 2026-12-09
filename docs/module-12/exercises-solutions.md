# Module 12 exercises and solutions

Attempt each question before opening its answer. The exercises move from feature classification to implementation, validation and operational reasoning.

## Part A: Foundations

### Exercise 1: Classify features

A request table contains `case_id`, `travel_minutes`, `service_channel`, `priority_band`, `arrival_timestamp` and `closed_timestamp`. The prediction is made at arrival.

Classify each field and identify any field that should be excluded from the input.

<details>
<summary>Worked answer</summary>

- `case_id`: identifier; investigate whether it encodes sequence or allocation information before considering any use.
- `travel_minutes`: numeric if available at arrival and measured consistently.
- `service_channel`: nominal categorical.
- `priority_band`: ordinal only if the ordering is defined by the domain; the distance between levels is not automatically equal.
- `arrival_timestamp`: datetime available at prediction.
- `closed_timestamp`: future outcome information; exclude.

</details>

### Exercise 2: Write a feature contract

Define a feature named `requests_last_7_days`. List its source, unit, availability time, calculation, missingness meaning and one leakage risk.

<details>
<summary>Worked answer</summary>

The feature is the number of requests recorded at a centre during the seven days strictly before the prediction timestamp. Its source is the request event table; its unit is a count; its availability depends on event ingestion time. It must exclude events that occur or become available after the prediction cutoff. A delayed event can otherwise leak into historical training rows.

</details>

### Exercise 3: Explain missingness

A travel-time field is missing for 18% of records. Give three possible mechanisms and explain why a missingness percentage cannot identify the mechanism.

<details>
<summary>Worked answer</summary>

It could be MCAR due to random device failure, MAR because particular centres have less complete recording, or MNAR because unusually long trips are less likely to be reported. The percentage gives frequency, not the relationship between missingness and observed or unobserved values.

</details>

## Part B: Transformations

### Exercise 4: Standard scaling

Training mean is 30 and training standard deviation is 10. Calculate the standardised value for 45.

<details>
<summary>Worked answer</summary>

((45-30)/10=1.5). The value is 1.5 training standard deviations above the training mean.

</details>

### Exercise 5: Choose a transformation

A non-negative count has many small values and a few very large values. Suggest a transformation and state two limitations.

<details>
<summary>Worked answer</summary>

`log1p(x)` is defined at zero and compresses large values. It changes the interpretation and spacing of values; it does not guarantee a normal distribution. Retain the original unit for communication and fit any learned parameters on training data.

</details>

### Exercise 6: Interpret an interaction

A model includes travel time (x_1), request volume (x_2) and the product (x_1x_2). What pattern can the product allow the model to represent?

<details>
<summary>Worked answer</summary>

The relationship associated with travel time can vary depending on request volume (and vice versa). The interaction is predictive structure, not proof that increasing either variable causes the outcome.

</details>

### Exercise 7: Polynomial growth

For two input variables, list all degree-two terms excluding the intercept.

<details>
<summary>Worked answer</summary>

(x_1), (x_2), (x_1^2), (x_1x_2), and (x_2^2).

</details>

## Part C: Selection and temporal features

### Exercise 8: Correlation filtering

Two numeric columns have a training absolute correlation of 0.997. Explain what a filter with threshold 0.99 does and what it does not establish.

<details>
<summary>Worked answer</summary>

A greedy correlation filter may remove one of the pair according to its documented column order. This indicates strong pairwise linear redundancy in the training sample; it does not prove that the removed column is useless in every subgroup or future period.

</details>

### Exercise 9: Feature selection leakage

A researcher calculates mutual information using the full target vector, then cross-validates a model with the selected columns. Explain the problem and the correction.

<details>
<summary>Worked answer</summary>

The validation targets influenced the selected features. Selection must be fitted within each training fold, preferably as a step inside a scikit-learn Pipeline.

</details>

### Exercise 10: Calculate a lag

Daily values are `[7, 9, 12, 10]`. For day 4, find the one-step lag and the three-observation trailing mean.

<details>
<summary>Worked answer</summary>

The lag is 12. The rolling mean is ((7+9+12)/3=28/3approx9.33). The current value 10 is excluded.

</details>

### Exercise 11: Time order

Why is a random train/test split often inappropriate when evaluating a model intended to forecast future demand?

<details>
<summary>Worked answer</summary>

Random splitting can place later observations in training and earlier observations in testing. The evaluation then does not reproduce the future-prediction direction and can expose the model to information that would not yet exist in deployment.

</details>

## Part D: Pipelines, embeddings and monitoring

### Exercise 12: Pipeline fit order

State which data are used to fit an imputer, scaler, category vocabulary and text vocabulary in a leakage-safe workflow.

<details>
<summary>Worked answer</summary>

Fit each transformation on the training subset only. Apply the stored transform to validation, test and inference data. In cross-validation, refit each pipeline within the training fold.

</details>

### Exercise 13: Unknown category

A fitted one-hot encoder has categories `north`, `south` and `east`. A new record contains `central`. What should a production-safe pipeline do?

<details>
<summary>Worked answer</summary>

Use a documented unknown-category policy, such as `handle_unknown="ignore"`, and monitor the new-category frequency. Do not refit the encoder per request or change the model's feature dimension silently.

</details>

### Exercise 14: Embedding interpretation

A 5,000-term TF-IDF vector is reduced to 32 components. Can component 4 automatically be called "urgency"?

<details>
<summary>Worked answer</summary>

No. The components are learned linear combinations under the training corpus and reduction method. Naming one requires inspecting loadings, representative examples, stability and domain evidence.

</details>

### Exercise 15: Interpret PSI

A feature's PSI rises between the reference and current periods. List three checks before considering retraining.

<details>
<summary>Worked answer</summary>

Check source definitions and collection changes, current/reference missingness and category coverage, and predictive performance once labels arrive. Also inspect operational changes and subgroup effects. PSI alone does not prove the model has degraded.

</details>

### Exercise 16: Feature manifest

Name four fields that should be recorded in a reproducibility manifest and explain why a fingerprint is useful.

<details>
<summary>Worked answer</summary>

Examples include feature name/type/source/transformation, source snapshot, fit cutoff and code revision. A fingerprint makes changes in the manifest detectable and supports comparison of feature contracts. It does not prove that the data or code are correct.

</details>

## Part E: Applied design

### Exercise 17: Preventing time leakage

A rolling mean is computed using `series.rolling(7).mean()` and assigned to the same row. What is wrong for next-day prediction?

<details>
<summary>Worked answer</summary>

The rolling window includes the current row. Shift the series by one observation before rolling, and calculate within the correct entity after sorting by time.

</details>

### Exercise 18: Evaluate a representation

Two representations have validation RMSE values 12.1 and 12.0. The second doubles inference time and uses 300 additional features. What should be reported?

<details>
<summary>Worked answer</summary>

Report repeated validation results or uncertainty, inference time, feature count, memory, complexity and operational constraints. A 0.1 change may not be practically meaningful or stable. The decision depends on the task and cost of errors.

</details>

### Exercise 19: Offline/online consistency

A training feature uses a seven-day aggregate calculated at midnight UTC. An online service calculates a local-calendar-day aggregate. Identify the inconsistency.

<details>
<summary>Worked answer</summary>

The time-zone boundary and potentially the feature window differ. Training-serving parity requires the same definition, cutoff, late-arriving event policy and aggregation logic.

</details>

### Exercise 20: Ethical feature review

A postcode feature improves prediction but may act as a proxy for socioeconomic access. What should be documented and tested?

<details>
<summary>Worked answer</summary>

Document the rationale, data source, limitations and affected groups; assess whether the feature is necessary and proportionate; evaluate performance and error rates across relevant groups where lawful and appropriate; and involve domain and governance reviewers. Predictive gain alone does not settle the decision.

</details>
