# Module 05 synthetic training data

All files in this directory are deterministic synthetic datasets generated for the Machine Learning Complete curriculum. They do not describe a real organisation, programme, service point, county, or person. No personal information is present.

## Licence and reuse

The synthetic files are released under CC0-1.0 for unrestricted educational reuse. The generating purpose and synthetic status should remain visible when the records are redistributed or used in derived teaching examples.

## Files and dataset grain

| File | Rows (approximately) | Grain | Key |
|---|---:|---|---|
| service_requests.csv | 97 | One row per request record, with one deliberately duplicated request ID | request_id |
| sites.csv | 7 | One row per site-register record, with a duplicated site ID | site_id |
| monthly_stock.csv | 36 | One row per site, month and service type | site_id + month + service_type |

## service_requests.csv

| Field | Meaning | Expected values |
|---|---|---|
| request_id | Request identifier | Unique non-empty string |
| site_id | Service point identifier | Must match sites.site_id |
| request_date | Date recorded | YYYY-MM-DD |
| service_type | Service category | food assistance, health referral, shelter support, cash support |
| quantity_requested | Units requested | Non-negative integer |
| quantity_delivered | Units delivered | Non-negative integer, subject to validation |

This file deliberately includes duplicate request IDs, missing values, inconsistent category labels, invalid date text, negative and missing quantities, a delivery quantity exceeding the request, a blank site ID and an unmatched site identifier. These defects are teaching cases and are not a statement about actual field data.

## sites.csv

| Field | Meaning |
|---|---|
| site_id | Site identifier |
| site_name | Synthetic site name |
| county | Synthetic administrative label |
| service_zone | Urban, peri-urban or rural category |

One site identifier is deliberately duplicated to demonstrate why parent keys must be checked before a many-to-one join. Remove or resolve duplicate site keys according to a documented business rule before joining.

## monthly_stock.csv

| Field | Meaning |
|---|---|
| site_id | Site identifier |
| month | Reporting month |
| service_type | Service category |
| opening_stock | Opening quantity |
| receipts | Quantity received |
| distributed | Quantity distributed |
| closing_stock | Reported closing quantity |

One row intentionally does not reconcile against opening_stock + receipts - distributed. Identify and report the mismatch; do not silently overwrite the source value.

## Responsible use

The records are intended for learning data validation, provenance, cleaning, exploratory analysis, testing and reporting. Do not interpret the generated data as actual demand, need, coverage, efficiency or programme performance.
