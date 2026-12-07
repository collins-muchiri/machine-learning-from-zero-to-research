# Case study: Improving service-delivery data quality

## Context

A fictional multi-county programme receives weekly service reports from 45 service points. Each report records the reporting week, service point, county, attendance, kits distributed, referral count and reporting status. Reports arrive through several channels and are consolidated into a single table for monitoring and operational planning.

The monitoring team notices that some weekly totals appear unusually high, certain service points are missing several weeks, and county names are written in different ways. Analysts have been manually correcting spreadsheets, but the changes are not consistently documented.

The programme wants a reproducible Python workflow that identifies quality issues before data are used for dashboards or machine learning. All records in the teaching exercises are generated and synthetic.

## Example problems

- Required fields are absent or renamed.
- Attendance or distribution quantities are negative.
- The same service point and reporting week appear more than once.
- County names contain inconsistent spelling or whitespace.
- Reporting dates are outside the reporting period.
- Values are missing, but the reason for missingness is unknown.
- Data types differ between files, such as a numeric quantity stored as text.

## Analyst's assignment

Build a quality audit that does not silently rewrite the source. It should:

1. Load the source CSV with explicit date and type handling.
2. Report the dataset shape, column names and dtypes.
3. Identify absent required columns.
4. Quantify missing values by column.
5. Count duplicate service-point-week keys.
6. Flag negative or out-of-range numeric values.
7. Identify categories outside an approved list.
8. Visualise missingness and selected numeric distributions.
9. Export a JSON or CSV report and a separate list of records requiring review.
10. Explain what can and cannot be concluded from the audit.

## Data contract

| Field | Expected type | Rule |
|---|---|---|
| report_week | date | Within the agreed reporting period |
| site_id | string | Non-empty stable identifier |
| county | category/string | Must match the approved vocabulary |
| attendance | integer | Non-negative and plausible |
| kits_distributed | integer | Non-negative and plausible |
| referrals | integer | Non-negative and plausible |
| reporting_status | category/string | One of submitted, partial, not_submitted |

A data contract is a documented expectation, not proof that the data are accurate. Confirm field definitions and thresholds with the data owner.

## Discussion questions

1. Is a missing attendance value equivalent to zero attendance?
2. What evidence is needed before treating a duplicated site-week as an error?
3. Should an extreme but possible value be deleted or flagged for review?
4. How would inconsistent county names affect joins and aggregated statistics?
5. Which checks should stop downstream modelling, and which should generate warnings?
6. How should the team preserve an audit trail of any corrections?

## Expected outcome

A tested Python package and concise quality report that can be run again when a new weekly file arrives. The programme should be able to see what was checked, the number of findings and the limitations of the checks.

## Instructor extension

Ask learners to compare quality indicators across reporting channels or counties. Remind them that a higher missingness rate does not automatically indicate poor staff performance: reporting access, connectivity, staffing and form design may differ. Interpret patterns with domain context rather than assigning blame.
