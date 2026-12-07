# Module 05 assessment

## Assessment structure

| Component | Points |
|---|---:|
| Data science concepts and knowledge checks | 10 |
| Acquisition, provenance and documentation | 15 |
| Quality, cleaning and transformation | 20 |
| Exploratory analysis and visualisation | 15 |
| Reproducible pipeline, automation and tests | 25 |
| Final report and reflection | 15 |
| **Total** | **100** |

Suggested pass threshold: 70/100, with the capstone acceptance criteria satisfied.

## Knowledge checks

1. Define the unit of analysis and explain why dataset grain matters.
2. Compare CSV, JSON, Excel, Parquet and SQLite.
3. Explain provenance, metadata and licensing.
4. Define primary key, foreign key and join cardinality.
5. Distinguish completeness, uniqueness, validity and referential integrity.
6. Explain why missingness is not equivalent to zero.
7. Describe a defensible duplicate-resolution procedure.
8. Explain why outliers should be investigated before removal.
9. Choose a visualisation for a distribution, time trend and category comparison.
10. Explain vectorisation and one memory trade-off.
11. Distinguish exploratory notebooks from reusable pipeline code.
12. Explain the role of unit and integration tests.

## Practical submission

Submit:
- Executed notebooks 13–15.
- Data dictionary and provenance register.
- Before-and-after data-quality report.
- Transformation log with affected row counts.
- Python source package and automated tests.
- Five visualisations with written interpretations.
- Reproducible final evidence brief.

## Detailed marking rubric

| Criterion | Points | Full-credit evidence |
|---|---:|---|
| Concepts and analytical framing | 10 | Defines the decision question, unit of analysis, population and limits |
| Acquisition and provenance | 15 | Reads sources correctly; records metadata, licence, synthetic status and checksums |
| Quality, cleaning and transformation | 20 | Reports defects, justifies rules, validates keys and preserves raw data |
| EDA and visualisation | 15 | Appropriate summaries and clear charts with units and interpretation |
| Reproducible pipeline and tests | 25 | Modular pipeline, automated tests, reproducible outputs and performance comparison |
| Reporting and reflection | 15 | Clear evidence brief, limitations and defensible next step |
| **Total** | **100** | |

## Performance levels

- **Excellent (85–100):** Traceable, tested and efficient workflow; thoughtful quality decisions; strong communication.
- **Competent (70–84):** Correct end-to-end analysis with adequate tests, documentation and interpretation.
- **Developing (50–69):** Basic analysis works but important validation or reproducibility gaps remain.
- **Incomplete (below 50):** Major correctness, integrity or documentation requirements are missing.

## Marking principles

- Preserve the original data and show transformation decisions.
- Do not reward automatic deletion or imputation without justification.
- Penalise joins that silently multiply rows or corrupt totals.
- Require chart labels, units and denominators where relevant.
- Require reports to distinguish recorded observations from interpretations.
