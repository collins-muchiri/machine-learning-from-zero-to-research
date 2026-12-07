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



## Complete worked walkthroughs

### Walkthrough A: Create a defensible data-quality indicator

A monthly service report contains 250 records. Twelve have a missing service date, five have duplicate request identifiers, and eight contain an invalid category. The issue sets may overlap.

1. Report missing dates as 12 / 250 = 4.8%.
2. Report duplicate identifiers as five affected rows or five duplicate keys, and define which count is being used.
3. Report invalid categories as 8 / 250 = 3.2%.
4. Do not add 12 + 5 + 8 and claim that 25 unique rows are defective. A row may be missing a date and have an invalid category.
5. Preserve a row-level issue flag and a summary by rule. Document which problems were corrected, quarantined or left unresolved.

**Check:** A percentage without its denominator, rule definition and treatment of overlaps is difficult to interpret.

### Walkthrough B: Protect totals when joining operational tables

Suppose a request table contains one row per request, while a site table contains one row per site. Before merging, verify that the site identifier is unique in the site table. If it is not, resolve duplicates using a documented rule rather than allowing a many-to-many join.

After the join, compare request row counts, unmatched site IDs and totals of a stable numeric field. Use a many-to-one validation assertion in pandas. If the number of request rows increases unexpectedly, stop the pipeline and inspect the duplicated keys.

**Check:** A join that executes without an error can still produce analytically wrong totals. Test row grain and key cardinality as part of the pipeline.
