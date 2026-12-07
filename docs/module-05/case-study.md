# Case study: service records and evidence quality

## Scenario

A fictional network of service points records requests, site information and stock movements. A programme manager wants a reliable overview of recorded service activity, but the source files were assembled from different reporting processes.

The supplied files are synthetic training data. They do not describe a real organisation, county, programme or beneficiary population. Do not infer real service demand from them.

## Dataset inventory

| File | Grain | Primary key | Description |
|---|---|---|---|
| service_requests.csv | One row per request record | request_id | Dates, site, category, quantities |
| sites.csv | One row per registered site | site_id | Site name, county and service zone |
| monthly_stock.csv | One row per site, category and month | Composite key | Stock opening, receipts, distribution and closing balance |

The files contain deliberately introduced defects such as missing fields, duplicate keys, inconsistent labels, invalid dates and unmatched relationships. Review the actual data before choosing a cleaning rule.

## Questions to investigate

1. Which fields have the highest missingness?
2. Are request IDs unique at the stated grain?
3. Are all site references present in the site register?
4. Which values violate stated numeric or category constraints?
5. How do recorded requests vary by service type, site and month?
6. Does the stock movement arithmetic reconcile?
7. What limitations prevent the results from being interpreted as true service need or programme performance?

## Suggested investigation

1. Read all source files without modifying them.
2. Record row counts, schema, file sizes and checksums.
3. Create a data dictionary and quality rules.
4. Run an initial audit before cleaning.
5. Resolve duplicates and categories using explicit rules.
6. Parse dates and flag invalid observations.
7. Validate foreign keys and join cardinality.
8. Generate grouped summaries and charts.
9. Test the pipeline and save a machine-readable quality report.
10. Write a concise evidence brief with recommendations and limitations.

## Important distinctions

- Recorded requests are not necessarily equivalent to unmet need.
- A missing delivery record is not proof that no delivery occurred.
- A site with more recorded activity may have a larger catchment or more complete reporting.
- A stock discrepancy may indicate an accounting issue, timing difference or data-entry error. Investigate before deciding.
- Descriptive differences do not establish that a site or county caused an outcome.

## Deliverables

Submit a data dictionary, source register, quality report, transformation log, executed notebook, tested pipeline and one-page report. The report should distinguish findings supported by the records from questions requiring additional evidence.
