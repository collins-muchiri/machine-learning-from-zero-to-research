# Module 05 worked examples

## 1. Data dictionary entry

Consider a request table with one row per service request.

| Field | Definition | Type | Constraint |
|---|---|---|---|
| request_id | Unique request identifier | String | Unique, non-empty |
| site_id | Site receiving the request | String | Must exist in site register |
| request_date | Date the request was logged | Date | Valid ISO date |
| service_type | Standard service category | Category | Approved vocabulary |
| quantity_requested | Quantity requested | Integer | Greater than or equal to zero |
| quantity_delivered | Quantity delivered | Integer | Greater than or equal to zero |

The field definition describes meaning. The type describes representation. The constraint defines an expectation that can be tested.

## 2. Missingness and denominator

A dataset contains 120 rows. The delivery quantity is missing in 12 rows.

Missing fraction = 12 / 120 = 0.10, or 10%.

Do not assume the 12 missing values represent zero deliveries. Report the missingness and investigate the recording process before selecting a treatment.

## 3. Duplicate identifiers

Suppose request ID R-004 occurs twice. If the business rule says one request ID represents one request, this is a key violation. Investigate both rows and document which record is retained. If the two rows represent separate line items, the grain and key definition must be changed rather than deleting a valid line.

## 4. Referential integrity

A request row has site_id S-009, but the site register contains only S-001 through S-006. The foreign-key check should report S-009 as unmatched. Do not replace it with an arbitrary site.

## 5. Safe aggregation

For a service category, total delivered quantity is the sum of its delivered quantities. A delivery rate can be calculated as:

Delivery rate = total delivered quantity / total requested quantity.

Calculate the ratio from aggregated totals when that is the intended indicator. The average of row-level ratios answers a different question and can weight small and large requests equally.

## 6. IQR outlier flag

For a numerical variable, define Q1 and Q3 as the first and third quartiles, and IQR=Q3-Q1. The conventional exploratory fences are:

Lower fence = Q1 - 1.5 × IQR  
Upper fence = Q3 + 1.5 × IQR

Values outside the fences can be flagged for investigation. These are not universal error thresholds and do not justify automatic removal.

## 7. Vectorisation

A Python loop that calculates x_i × 2 for every element can be replaced by a NumPy array expression:

~~~python
scaled = values * 2
~~~

The two results should be tested for equivalence. Benchmarking should use repeatable inputs and multiple repetitions. Very small arrays may not show a measurable speed advantage because setup overhead can dominate.

## 8. Storage formats

CSV is portable and human-readable. Parquet is columnar and can store types and compression efficiently. Compare file size and read time using the same dataset, hardware, library versions and selected columns. Record the method and do not assume one format wins for every workload.
