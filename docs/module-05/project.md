# Capstone: from raw programme records to reproducible evidence

## Objective

Build an end-to-end data investigation using synthetic public-service records. Demonstrate that you can acquire, document, validate, clean, transform, explore, test and communicate data without losing traceability.

## Scenario

A fictional network of service points records requests, sites and monthly stock movements. The programme manager needs a reliable overview of recorded activity and the limitations of the available data.

All datasets are synthetic. Do not represent the results as evidence about a real programme or use the records to make claims about real communities.

## Inputs

The repository provides:

- data/module05/raw/service_requests.csv
- data/module05/raw/sites.csv
- data/module05/raw/monthly_stock.csv
- data/module05/README.md

The raw files intentionally contain some defects. Do not edit the files in place.

## Part A: Acquisition and provenance

- Load the supplied files.
- Record file names, sizes, checksums and synthetic-data statement.
- Create a data dictionary that documents grain, field meanings, types, units, allowed values and constraints.
- Record the licence and source description.

## Part B: Quality assessment

- Check required fields and data types.
- Measure missingness.
- Identify duplicate rows and primary-key violations.
- Check numeric ranges and allowed categories.
- Validate foreign keys between request and site records.
- Reconcile monthly stock arithmetic where values are complete.

Create a JSON quality report. Distinguish defects from warning conditions.

## Part C: Cleaning and transformation

- Create clean copies without modifying raw source files.
- Standardise service labels with an explicit mapping.
- Parse dates and report invalid date values.
- Resolve duplicate request identifiers using a documented rule.
- Validate site relationships and explain unmatched values.
- Join requests to sites with enforced many-to-one relationship validation.
- Create useful monthly and category summaries.

A transformation log must record each rule, reason and number of affected observations.

## Part D: Exploratory data analysis

Produce at least five visualisations:
1. Requests over time.
2. Requests by service category.
3. Distribution of requested or delivered quantities.
4. Comparison between service sites.
5. Relationship between requested and delivered quantities.

For each chart, state the message, denominator or unit, and one limitation. Explain why the observed values may not represent true demand or need.

## Part E: Scientific computing benchmark

Compare a row-oriented implementation with a vectorised NumPy operation on a generated numerical array. Check numerical equivalence before comparing speed. Record data size, number of repetitions and timing method. Discuss memory usage and why benchmark results depend on environment and scale.

## Part F: Pipeline, tests and reporting

Build a reusable pipeline that generates:
- Cleaned request records.
- Grouped service summaries.
- A JSON quality report.
- A provenance manifest.

Add tests for schema validation, missingness, key integrity, cleaning behaviour, join cardinality and pipeline outputs.

Write a one-page evidence brief with:
- Decision question.
- Dataset and synthetic-data statement.
- Methods.
- Three findings supported by the records.
- Two limitations.
- One recommended next step.
- Links to code and reproducible outputs.

## Required repository structure

~~~text
project/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── src/
├── tests/
├── reports/
└── README.md
~~~

## Acceptance criteria

- Raw data remain unchanged.
- Data dictionary and provenance are complete.
- Validation reports identify known data defects.
- Cleaning transformations are explicit and logged.
- Joins enforce expected cardinality.
- Notebooks execute from top to bottom.
- Pipeline runs independently of the notebook.
- Automated tests cover important rules and failure cases.
- Visualisations are labelled and interpreted.
- The brief does not make unsupported causal or population-level claims.

## Extension challenges

Advanced learners may query an approved API, add an SQLite staging database, write Parquet outputs, process a larger file in chunks, add structured logs or build a small data-quality dashboard. Extensions must preserve reproducibility and data provenance.
