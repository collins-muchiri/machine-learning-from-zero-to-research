# Portfolio project: Reusable data-quality audit toolkit

## Project brief

Build a small Python package that profiles and validates a tabular dataset before it is used for analysis or machine learning. Use the synthetic service-delivery data generated in the notebooks or create a comparable synthetic dataset. Public datasets may be used only when their source, licence and permissible use are documented.

This is an engineering and analytical project. It must be reproducible, testable and explicit about the limits of automated validation.

## Required capabilities

### 1. Input and schema
- Load CSV data without modifying the raw source.
- Check required columns and report missing or unexpected fields.
- Record dataset dimensions and data types.
- Detect or report invalid date and numeric parsing.

### 2. Completeness and uniqueness
- Report missing-value counts and percentages by column.
- Define a business key, such as \`site_id + report_week\`.
- Count duplicate keys and expose records for human review.
- Never delete duplicates automatically without a documented resolution rule.

### 3. Validity and consistency
- Validate numeric ranges configured for each measure.
- Check categories against an approved vocabulary.
- Report non-empty identifier violations and invalid dates.
- Separate errors that prevent use from warnings requiring investigation.

### 4. Visual diagnostics
- Plot numeric distributions and missingness.
- Compare reporting volume across time or categories.
- Label axes, units, filters and time windows.
- State what cannot be inferred from the charts.

### 5. Reporting and reproducibility
- Export a JSON or CSV quality report.
- Preserve the raw input file.
- Write any corrected dataset to a separate output path.
- Document the environment, command, data provenance and audit timestamp.
- Include a concise interpretation and limitations section.

## Suggested repository layout

~~~text
data-quality-audit/
├── README.md
├── requirements.txt
├── data/
│   └── README.md
├── outputs/
│   └── .gitkeep
├── src/
│   └── module01/
│       ├── __init__.py
│       └── quality.py
├── notebooks/
│   └── quality_audit.ipynb
└── tests/
    └── test_quality.py
~~~

Do not commit confidential operational records. Add generated data and personal environment files to \`.gitignore\`. Include a synthetic-data generator if reviewers need to reproduce your results.

## Minimum acceptance criteria

- The audit runs from a clean environment using documented steps.
- Missing required fields are reported clearly.
- Missingness and duplicate keys are quantified.
- At least two numeric range rules and one category rule are tested.
- An output report is generated without changing raw data.
- At least eight automated tests cover normal, boundary and invalid inputs.
- Another learner can reproduce the results.

## Submission

1. Public repository or classroom archive.
2. README with installation and usage instructions.
3. Source code and automated tests.
4. Notebook or script showing the audit.
5. Example machine-readable report generated from synthetic data.
6. Two-page data-quality interpretation brief.
7. Short reflection describing one design decision changed after peer review.

## Assessment weighting

| Component | Weight |
|---|---:|
| Functional validation | 25% |
| Code quality and architecture | 15% |
| Tests and error handling | 20% |
| Visual and statistical analysis | 10% |
| Reporting, reproducibility and provenance | 15% |
| Interpretation, limitations and peer response | 15% |

## Extension tasks

- Add configurable rules using a JSON configuration file.
- Add a command-line interface with clear exit codes.
- Create an HTML report.
- Add schema versioning and data-contract checks.
- Add property-based tests for numerical invariants.
- Compare quality indicators between periods without making unsupported causal claims.

## Definition of done

A good project reports what was checked, how each rule was defined, which records failed, which findings need human review and what actions were taken. It must not claim that passing checks proves data are accurate, representative or fit for every use.
