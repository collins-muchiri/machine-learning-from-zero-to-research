# Module 12 lessons: Feature Engineering and Representation Learning

This guide contains ten sequenced lessons. Each lesson begins with a practical problem, defines its terminology, explains the reasoning, works through a small example and ends with practice. The running context is a fictional service-centre dataset. All example values are synthetic.

## Lesson 01: Feature types and domain-informed design

### Learning objectives

- Classify common feature types and explain why the type affects the transformation.
- Distinguish a predictive feature from an identifier, a target and a field unavailable at prediction time.
- Propose a feature and document its source, unit, availability and limitations.

### Start with the problem

Imagine a table containing a request number, a service centre, a reported travel time, the date a request arrived, a free-text note and the date the request was finally closed. A model is asked to predict the time required to close a new request.

All six columns are pieces of data, but they do not have the same role. The request number may identify a record without describing the request. The arrival date is known when the prediction is made. The closing date is not. Treating every column as an ordinary numeric input would be a serious design mistake.

### What is a feature?

A *feature* is an input representation used by a model. It may be a raw field, such as travel time, or a derived value, such as the day of the week extracted from an arrival timestamp.

Common feature types include:

| Type | Example | Important question |
|---|---|---|
| Continuous numeric | travel time in minutes | What are the units, range and measurement errors? |
| Count | number of previous visits | Is the count available at prediction time? |
| Binary | appointment confirmed | Does 0/1 have a clear meaning? |
| Nominal categorical | service centre or channel | Is there a genuine order? |
| Ordinal categorical | low, medium, high | Is the order defined and defensible? |
| Datetime | request arrival time | Which time zone and prediction cutoff apply? |
| Text | request note | Which language and privacy rules apply? |
| Identifier | request ID | Does it encode order, source or target information? |
| Target | eventual closure time | Is this the outcome being predicted? |

A nominal category has labels but no meaningful ranking. For example, north, south and east are not naturally ordered. Assigning them codes 1, 2 and 3 can falsely tell a model that east is greater than south. An ordinal variable has an explicit order, but the distance between levels may still be unknown.

### Domain-informed design

A domain-informed feature begins with a question about the process, not a convenient column operation. For a prediction made at request arrival, possible features include the arrival weekday, the current number of open requests at the centre, and the number of previous visits recorded before the arrival time.

A useful feature contract records:

1. Name and plain-language meaning.
2. Source table or event.
3. Data type, unit and valid range.
4. Time at which the value becomes available.
5. Missing-value meaning.
6. Transformation and version.
7. Known limitations, potential proxy effects and access restrictions.

A timestamp is not automatically valid because it exists in a database. Ask whether it was recorded before the prediction cutoff. A feature built from a future event is unavailable even when the historical table contains it.

### Worked example

Suppose a row contains:

- `request_id = 10452`
- `travel_minutes = 35`
- `channel = "phone"`
- `arrival_time = 2026-03-12 09:30`
- `closed_time = 2026-03-13 14:00`

For a prediction made at arrival:

- `request_id` is an identifier, not automatically a useful measurement.
- `travel_minutes` is a numeric feature if it is known and consistently measured.
- `channel` is nominal categorical.
- `arrival_time` can produce calendar features.
- `closed_time` is the outcome endpoint and must not be used as an input for that prediction.

The distinction is not a property of the column name. It follows from the prediction question and information available at the decision time.

### Guided activity

Create a six-column data dictionary for a task you understand. Assign each column a type, modelling role, unit, availability time and one limitation. Mark all identifiers and target fields explicitly.

### Knowledge check

1. Why is a service-centre code not necessarily an ordinal variable?
2. When could a request number become a leakage risk?
3. Why is a closing timestamp unavailable for an arrival-time prediction?

**Answer guidance:** A nominal category has no inherent order. An ID can encode chronology, batches or target-related allocation. The closing time occurs after the prediction point, so it is future information.

### Application and limitations

A useful feature can still be an inappropriate feature. A location, demographic proxy or service-access variable may improve prediction while encoding structural inequalities. Record why a feature is used, who could be affected and what additional review is required. Predictive usefulness alone is not sufficient justification.

---

## Lesson 02: Missing values and categorical encoding

### Learning objectives

- Distinguish an observed zero, a missing value and an unknown category.
- Explain missing completely at random, missing at random and missing not at random as assumptions about the missingness mechanism.
- Fit imputers and encoders on training data and apply the same fitted rules to later data.

### What does missing mean?

A zero is an observed value. A missing cell says that a value was not recorded or is unavailable. The reason matters. A travel time may be missing because a device failed, because a respondent declined to answer or because the question was not applicable.

Three common descriptions of missingness are:

- **Missing completely at random (MCAR):** missingness is unrelated to observed and unobserved values.
- **Missing at random (MAR):** missingness can be explained by variables that are observed.
- **Missing not at random (MNAR):** missingness depends on the unobserved value itself or another unobserved factor.

These are assumptions about the process that generated missing data. They cannot generally be diagnosed from a missing-value count alone.

### Imputation

Imputation replaces missing values with a specified estimate. For numeric data, the mean is sensitive to extreme values; the median is often more robust. For categories, a most-frequent value or an explicit missing category may be appropriate depending on the meaning and estimator.

A missingness indicator adds a feature showing whether the original value was absent. It can be useful when the fact that a measurement is missing carries information, but it can also encode operational inequalities. Explain the mechanism rather than assuming the indicator is harmless.

**Fit-time rule:** Calculate the median, mode or category vocabulary using the training subset. Store that result. Apply it unchanged to validation, test and inference data.

### Categorical encoding

One-hot encoding creates an indicator column for each category observed during fitting. For a fitted category set `{phone, web, walk-in}`, a phone row becomes `[1, 0, 0]`. The indicators do not imply an order.

Unknown categories may appear after deployment. An encoder configured to ignore unknown categories can transform them without changing the fitted feature dimension. Ignoring an unknown value does not make it understood; monitor how often new values appear.

Rare-category grouping can reduce unstable columns by mapping infrequent training categories to a shared label. The threshold must be fitted on training rows. An unseen category should be distinguishable from a category deliberately grouped as rare.

### Worked example

Training values are `[10, 12, missing, 18, 20]`.

The observed median is 15. If median imputation is fitted on the training rows, the completed training vector is `[10, 12, 15, 18, 20]`. A future missing value is also replaced by 15. The value 15 is not recalculated from the future batch.

For a channel variable, the training categories `phone, web, phone, walk-in` create three one-hot indicators. A future category `kiosk` is unknown to the fitted encoder. It must not silently create a fourth column in a deployed model whose weights expect three.

### Guided activity

For a dataset with one numeric and one categorical feature, compare median imputation, a missingness indicator, most-frequent category imputation and an explicit missing category. Write down the assumption made by each choice.

### Knowledge check

1. Why should a missing numeric value not automatically be replaced by zero?
2. Why is an unknown category different from a missing category?
3. Which subset should determine the median and category vocabulary?

**Answer guidance:** Zero may be a real observation; unknown means a non-missing value that the fitted mapping has not seen; fit transformations on training rows only.

### Application and limitations

Imputation can reduce the visible evidence of missingness. Keep missing rates in reports and, where appropriate, retain indicators. Do not use a missingness pattern as a causal explanation without evidence.

---

## Lesson 03: Scaling, transformations and discretisation

### Learning objectives

- Calculate a standardised value and explain its units.
- Explain when logarithmic or robust transformations may be appropriate.
- Create bins from training data and describe information lost through discretisation.

### Scaling changes representation, not the underlying observation

A numeric column can have a range of 0–1 while another ranges from 0–100,000. Some algorithms use distances, dot products or regularised coefficients and can be dominated by the larger numerical scale.

Standard scaling subtracts a training mean and divides by a training standard deviation:

[
z = rac{x - mu_{	ext{train}}}{sigma_{	ext{train}}}
]

Here (x) is an observed value, (mu_{	ext{train}}) is the mean calculated from training rows and (sigma_{	ext{train}}) is the corresponding standard deviation. The result is measured in standard-deviation units relative to that training population.

For (x=60), (mu_{	ext{train}}=50) and (sigma_{	ext{train}}=5), the calculation is:

[
z = rac{60-50}{5}=2
]

The value is two training standard deviations above the training mean. It does not mean the original measurement is 2 units.

Min-max scaling maps a fitted range to a specified interval. Robust scaling uses the median and interquartile range. The choice depends on the model, the feature distribution and the operational meaning of extreme values.

### Transformations

A transformation changes the scale or shape of a feature. For non-negative skewed counts, (log(1+x)) compresses large values while remaining defined at zero. A transformation should not be applied automatically: inspect the domain and check whether the new scale still supports interpretation.

### Discretisation

Discretisation converts a numeric measurement into intervals. For example, travel time could be represented as short, moderate or long using documented cut points. Bins can capture threshold effects or make a report easier to communicate. They also discard within-bin differences and can create artificial jumps at boundaries.

Learn bin edges from training data, store them and apply the same edges to later observations. Quantile bins are not guaranteed to have distinct edges when values repeat; constant or highly discrete columns need special handling.

### Worked example

Suppose the training median travel time is 30 minutes and the interquartile range is 12 minutes. A robust-scaled observation at 42 minutes is:

[
x_{	ext{robust}} = rac{42-30}{12}=1
]

The observation is one interquartile range above the training median. This is not a probability or percentile.

### Guided activity

Take a right-skewed count column. Compare the original histogram, `log1p` values and a three-bin representation. Explain which differences are preserved and which are lost.

### Knowledge check

1. Which values are stored when a scaler is fitted?
2. Why must the test set not determine the bin boundaries?
3. Does standard scaling make a feature normally distributed?

**Answer guidance:** The fitted mean and standard deviation are stored; the test set must not influence learned preprocessing; scaling centres and rescales but does not generally change the distribution into a normal distribution.

### Application and limitations

Tree-based models are often less sensitive to monotonic feature scaling than distance-based or regularised linear methods. Even when scaling is not necessary for a model, consistent transformations remain important for reproducibility and inference.

---

## Lesson 04: Interaction and polynomial features

### Learning objectives

- Interpret a product interaction and a squared feature.
- Explain how polynomial expansion changes the feature space.
- Recognise the increased variance, multicollinearity and computational cost that can result.

### Why combine features?

A model with only additive terms assumes that each feature contributes independently on the model's chosen scale. Some processes depend on a combination. For example, the effect of daily request volume may differ when travel time is high.

An interaction between (x_1) and (x_2) is the product (x_1x_2). In a linear model, including the interaction allows the effect associated with one variable to vary with the other.

A degree-two polynomial expansion of two variables can include:

[
1,quad x_1,quad x_2,quad x_1^2,quad x_1x_2,quad x_2^2
]

The constant column may be omitted when the estimator already fits an intercept. The expanded representation lets a linear estimator fit a curved relationship in the original inputs.

### Numerical example

Let (x_1=3) and (x_2=4). The interaction value is (3	imes4=12). If a model uses:

[
hat y = 2x_1 + x_2 + 0.5x_1x_2
]

then:

[
hat y = 2(3)+4+0.5(12)=16
]

The interaction contributes 6 units to this prediction. The coefficient is not automatically causal; it is part of a fitted predictive relationship.

### Risks and controls

Polynomial expansion can increase feature count rapidly. With (p) input variables and degree two, the number of generated terms is larger than the original (p) columns. More columns can increase variance, training time and interpretability burden.

Scaling continuous inputs before generating high-degree terms can help numerical conditioning. Regularisation can reduce unstable coefficients. Fit scaling and expansion inside the training pipeline.

### Guided activity

For the variables `travel_minutes` and `daily_requests`, list the degree-two terms. Explain why a product term might be meaningful and propose one situation where it would be misleading.

### Knowledge check

1. What pattern can an interaction represent that two additive terms cannot?
2. Why can polynomial expansion overfit?
3. What should be used to control unstable coefficients?

**Answer guidance:** Interactions allow conditional effects; expansion creates many candidate terms; regularisation and held-out evaluation help control overfitting.

---

## Lesson 05: Feature selection and regularisation

### Learning objectives

- Distinguish filter, wrapper and embedded feature-selection methods.
- Explain how correlation filtering and mutual information differ.
- Fit selection rules only within training and cross-validation folds.

### Why select features?

A dataset may contain duplicate, irrelevant, noisy or unstable columns. Removing features can reduce computation, simplify a model and improve generalisation. A feature-selection score is evidence under a chosen sample and method, not a permanent truth about a column.

Three broad approaches are:

- **Filter methods:** score or screen columns before fitting the final estimator, using variance, correlation or association measures.
- **Wrapper methods:** evaluate subsets by repeatedly fitting a chosen model, as in recursive feature elimination.
- **Embedded methods:** select or shrink features during model fitting, for example through L1 regularisation or tree-based importance.

### Correlation filtering

A high absolute pairwise correlation can indicate redundant linear information. A deterministic filter can retain the first feature and drop a later feature whose correlation with a retained column exceeds a specified threshold.

This method is not a general redundancy detector. It can miss nonlinear relationships, depends on the training sample and may keep a less meaningful feature merely because it appeared first. Record the ordering and threshold.

### Regularisation

L1-regularised linear models add a penalty proportional to the absolute coefficients. L2 regularisation penalises squared coefficients. Both constrain coefficient size; L1 can set some coefficients to zero, but selection depends on scaling and correlated features. Standardise numeric inputs within the pipeline when coefficient penalties are used.

### Leakage warning

Do not calculate feature-selection scores on the full dataset before cross-validation. If the held-out fold influences the selected columns, validation performance no longer estimates a genuinely unseen evaluation. Put selection in the pipeline so each fold fits its own selection rule.

### Guided activity

Create a duplicate column and a random noise column. Fit a correlation filter, then compare with a mutual-information ranking and an L1-regularised model. Explain why their selected columns need not match.

### Knowledge check

1. Why is correlation filtering not the same as model-based feature selection?
2. Why must supervised selection use only the training fold?
3. Does a non-zero model coefficient prove that a feature causes the outcome?

**Answer guidance:** The methods use different criteria; selection on held-out data leaks information; a predictive coefficient describes an association under a model and does not establish causality.

---

## Lesson 06: Text and time-series feature construction

### Learning objectives

- Explain term frequency–inverse document frequency (TF-IDF).
- Construct interpretable calendar and text statistics.
- Build lag and rolling features using only information available before the prediction time.

### Text as model input

Text is not directly a numeric matrix. A basic feature representation can include character count, word count, digit count and documented keyword indicators. These are interpretable but deliberately limited.

TF-IDF gives greater weight to terms that are frequent in a document but not common across every document. A common form is:

[
operatorname{tfidf}(t,d)=operatorname{tf}(t,d)	imes operatorname{idf}(t)
]

Here (t) is a term, (d) is a document, term frequency measures the term's weight within the document, and inverse document frequency reduces the weight of terms that appear in many documents. The exact normalisation and smoothing depend on the vectorizer configuration.

The vocabulary is fitted on training documents. An inference document is transformed using that existing vocabulary; it must not silently rebuild the feature space.

### Datetime features

A timestamp can produce year, month, weekday, hour, weekend or cyclical features. Cyclical encoding uses sine and cosine so the last value of a cycle is close to the first. For hour (h):

[
h_{sin}=sin(2pi h/24),qquad h_{cos}=cos(2pi h/24)
]

This representation recognises that hour 23 is near hour 0. Define the time zone first. A local service operating across time zones may need local calendar fields rather than UTC fields.

### Time-series features

A lag is a past observation. If (y_t) is today's demand, the one-step lag is (y_{t-1}). A trailing rolling mean of width (w), when used to predict time (t), should be:

[
ar y_{t,w}=rac{1}{w}sum_{j=1}^{w}y_{t-j}
]

The current value (y_t) is excluded. This shift-before-rolling order is essential. If the current target is included, the feature reveals the answer.

Group lags by entity, such as service centre or product. Sort by timestamp. Check duplicate entity/time keys and consider whether a time gap means an observation is genuinely missing.

### Guided activity

For a sequence of daily counts `[10, 12, 15, 13]`, calculate the one-step lag and three-observation rolling mean for day four. The one-step lag is 15 and the three-observation trailing mean is ((10+12+15)/3=12.33).

### Knowledge check

1. Why is the TF-IDF vocabulary fitted only on training documents?
2. Why does a one-step lag use a shift?
3. What is the time-zone assumption behind a feature extracted from an unqualified timestamp?

**Answer guidance:** Training-only vocabulary avoids information from held-out documents; shifting excludes the current target; unqualified timestamps require a documented timezone convention.

---

## Lesson 07: Leakage-safe preprocessing pipelines

### Learning objectives

- Identify preprocessing leakage.
- Combine numeric, categorical, datetime and text transformations using a column-wise pipeline.
- Fit the complete pipeline on training data and reuse it for evaluation and inference.

### The leakage problem

A transformation may learn from data. A median imputer learns a median. A scaler learns a mean and standard deviation. A category encoder learns category levels. A text vectorizer learns a vocabulary. A feature selector learns which columns appear useful.

If a held-out test row influences any of those fitted values, information crosses the evaluation boundary. The resulting score can be optimistic.

### Correct order

1. Define the prediction time and target.
2. Split the data using an evaluation design that matches the deployment process.
3. Fit the preprocessing pipeline on training rows only.
4. Fit the estimator using the transformed training rows.
5. Transform validation/test rows with the fitted pipeline.
6. Calculate metrics on the untouched evaluation targets.

A scikit-learn `Pipeline` chains learned transformations and the estimator. A `ColumnTransformer` routes numeric, categorical, date and text columns through different transformations. During cross-validation, the pipeline is cloned and refitted within each training fold.

![Leakage-safe split and preprocessing sequence](../assets/learning/module-12/leakage-safe-pipeline.svg)

### Worked example

A model uses numeric request amount, categorical region and free-text description. The numeric branch imputes the training median and scales values. The categorical branch learns a one-hot vocabulary and ignores unknown categories at transform time. The text branch learns TF-IDF vocabulary from training descriptions. A final classifier is fitted after these transformations.

At prediction time, the same fitted pipeline transforms a new row. The model receives the same feature order and encoding it was trained to expect.

### Common leakage sources

- Scaling or imputing before splitting.
- Selecting features using the full target vector before cross-validation.
- Creating target aggregates that include future events.
- Randomly splitting time-dependent records when future performance is the intended use.
- Fitting a text vocabulary on evaluation documents.
- Calculating rolling features before sorting or without shifting.

### Guided activity

Build a pipeline using the Module 12 helper. Fit it on a training subset. Add a new, previously unseen category to the test subset and confirm that the same fitted pipeline transforms it without refitting.

### Knowledge check

1. Which method is called on training data: `fit_transform` or `transform`?
2. What should happen to a new category at inference?
3. Why is a pipeline safer than a series of notebook cells run manually?

**Answer guidance:** Fit transformations on training data only; use transform on evaluation data; the pipeline preserves the fitted preprocessing/model sequence and can be refitted within cross-validation.

---

## Lesson 08: Embeddings and learned representations

### Learning objectives

- Explain the difference between manually engineered features and learned representations.
- Describe TF-IDF followed by truncated singular value decomposition.
- Interpret embedding coordinates as model-generated dimensions rather than original measurements.

### What is a representation?

A representation is the numeric form a learning algorithm uses. One-hot encoding represents each category by an indicator. TF-IDF represents documents by weighted vocabulary terms. An embedding maps an input into a usually lower-dimensional vector whose coordinates are learned from data or an objective.

A learned representation can compress information, capture co-occurrence patterns or make downstream learning easier. It can also discard rare but important information.

### Latent semantic representation

A TF-IDF document matrix can be decomposed into a lower-rank approximation with truncated singular value decomposition. If the original document matrix has many vocabulary columns, the reduced matrix has fewer latent dimensions. Similarity in that space may reflect co-occurrence structure, but it is not automatically a human-defined topic or causal concept.

### What should be evaluated?

- Predictive performance on a valid held-out set.
- Stability across random seeds or time periods.
- Sensitivity to vocabulary and corpus changes.
- Behaviour for short, empty, multilingual or out-of-domain text.
- Whether the reduced representation removes information needed by a stakeholder.
- Computational cost, memory and inference latency.

### Worked interpretation

Suppose a text embedding maps 5,000 TF-IDF columns to 32 components. The number 32 is the chosen embedding dimension, not a claim that the corpus contains exactly 32 meaningful topics. Examine reconstruction or predictive performance, stability and example neighbours before assigning meaning to the coordinates.

### Guided activity

Run the text-embedding pipeline on the synthetic descriptions in Notebook 36. Change the component count and compare output shape, fit time and the downstream score. Avoid naming a component until evidence supports the interpretation.

### Knowledge check

1. Are embedding coordinates necessarily interpretable in original units?
2. Does lower dimensionality guarantee better prediction?
3. Why should an embedding model be refitted only on each training fold?

**Answer guidance:** Coordinates are learned dimensions; compression can discard useful information; vocabulary and projection must be learned without held-out data.

---

## Lesson 09: Representation evaluation and drift

### Learning objectives

- Compare feature sets using a common validation design.
- Explain distribution drift and population stability index (PSI).
- Distinguish a drift signal from proof of model performance degradation.

### Evaluate representations, not just model scores

A feature set should be evaluated with the same target, validation split, estimator family and metric where a controlled comparison is intended. An ablation removes one feature group at a time and measures the change. If a feature is removed, all transformations depending on it must be refitted on the training fold.

A small improvement may be unstable. Repeat controlled comparisons over appropriate folds or time windows. Report uncertainty and practical cost rather than selecting the highest single score.

### Feature drift

Feature drift is a change in the distribution of an input between a reference period and a current period. Examples include a new category appearing, a higher missing rate, or numeric values moving to a different range.

PSI compares proportions in common bins. For expected reference share (E_i) and current share (A_i) in bin (i):

[
operatorname{PSI}=sum_i (A_i-E_i)lnleft(rac{A_i}{E_i}ight)
]

The bins must be defined consistently. In this module the numeric bin edges are fitted from the reference sample and reused for current data. Small smoothing prevents logarithms of zero.

PSI is descriptive. It is sensitive to bin definitions and sample size. It is not a calibrated probability that a model has failed, and no universal threshold should replace context and validation.

![Illustrative reference and current feature distributions](../assets/learning/module-12/feature-drift.svg)

### A useful monitoring sequence

1. Monitor missing rates and category frequencies.
2. Compare feature distributions with a documented reference period.
3. Check data quality, source changes and collection procedures.
4. When labels become available, evaluate predictive performance and subgroup behaviour.
5. Decide whether to investigate, retrain or roll back using evidence and operational risk.

### Guided activity

Using the synthetic reference and current samples in Notebook 36, calculate a PSI value for one numeric feature and one categorical feature. Then write a short investigation note that separates the observed distribution change from any claim about model performance. List at least two additional checks you would request before recommending retraining.

### Knowledge check

1. Why must numeric drift use the same bin edges for reference and current data?
2. Does a positive PSI prove accuracy has fallen?
3. What additional evidence is needed before retraining?

**Answer guidance:** Shared bins make the proportions comparable; PSI is only a distribution diagnostic; check data pipelines, labels, performance and consequences before action.

---

## Lesson 10: Feature stores and reproducibility concepts

### Learning objectives

- Explain the purpose of an offline and online feature store.
- Describe point-in-time correctness and training-serving consistency.
- Create a feature manifest that identifies definitions, source snapshots, fitting cutoff and code revision.

### Why feature stores exist

A feature store is a managed system for defining, storing, discovering and serving features. An offline store commonly supports historical training and analysis. An online store commonly supports low-latency feature retrieval for predictions. The exact design depends on the platform.

The most important property is not the product name. It is consistency: the model should receive the intended feature definition at training and inference.

### Point-in-time correctness

A historical training row should use only information available at its prediction timestamp. Suppose an event occurs on day 4 but is recorded in the warehouse on day 6. A point-in-time join for a prediction on day 5 must not use that event simply because the event date is earlier. Availability time matters.

Feature definitions should document both event time and processing/availability time when delayed records are possible.

### Reproducibility manifest

A manifest records:

- feature name, type, source and transformation;
- source-data snapshot or immutable identifier;
- code revision;
- cutoff used to fit learned transformations;
- version of the feature contract.

The Module 12 `FeatureManifest` serialises this metadata and calculates a fingerprint. It does not store data, deploy a feature service or guarantee that external dependencies have been preserved. Retain the actual source snapshot, fitted pipeline, environment lock and model artifact separately.

### Guided activity

Create a manifest for three features. Change one transformation description and confirm that the fingerprint changes. Explain why a fingerprint helps identify a changed contract but does not prove that the implementation is correct.

### Knowledge check

1. What does point-in-time correctness prevent?
2. Why should an offline training feature match the online inference definition?
3. What does a manifest fingerprint prove, and what does it not prove?

**Answer guidance:** It prevents future information from entering historical rows; consistent definitions prevent training-serving skew; the hash identifies manifest content but does not validate the underlying data or code.

### Application and limitations

Feature stores introduce governance, freshness, lineage, access-control, availability and operational-cost questions. This course introduces the concepts and builds a lightweight manifest. It does not claim to deliver a production feature-store platform.

## Continue through the course

[Return to the Module 12 overview](index.md) · [Complete worked examples](worked-examples.md) · [Exercises and solutions](exercises-solutions.md) · [Capstone](project.md)
