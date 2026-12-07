# Module 05: Data Science and Scientific Computing

> **New to this material?** Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with mathematical notation, formulas, technical vocabulary and code examples.

> **Visual revision:** [Open the course gallery](../visual-learning-gallery.md) for a labelled chart, concept prompt and revision questions linked to this module.


**Stage:** Programming and mathematical foundations  
**Duration:** 4 weeks | **Estimated effort:** 36–44 hours  
**Level:** Beginner to intermediate, with advanced extensions  
**Prerequisites:** Python, NumPy and pandas from Module 01; basic statistics from Module 04

## Purpose

Module 05 connects programming and statistics to the practical work of producing reliable evidence from imperfect data. Learners move from an analytical question to data acquisition, provenance, quality assessment, cleaning, transformation, exploration, scientific computing, reproducible pipelines and communication.

The module is intentionally distinct from Module 01. Module 01 introduces Python and core data libraries. Module 05 uses those foundations to build a complete analytical workflow that can be tested, repeated and reviewed by another person.

The central case study uses synthetic public-service records. The dataset includes duplicate identifiers, missing fields, inconsistent categories, invalid dates and relationships that need validation. All records are generated for education and do not describe an actual organisation, programme or population.

## Learning outcomes

By the end of this module, learners will be able to:

1. Translate an analytical question into a data investigation with a defined unit of analysis, population, variables and outputs.
2. Read and write CSV, JSON, JSON Lines, Excel and Parquet files and query SQLite databases.
3. Explain provenance, metadata, data licensing, privacy and responsible data management.
4. Design data dictionaries and inspect schemas, keys and relationships.
5. Identify missing values, duplicates, inconsistent categories, invalid records and suspicious observations.
6. Apply documented cleaning and transformation methods while preserving raw source data.
7. Combine datasets using joins, aggregation, filtering, grouping and reshaping.
8. Perform exploratory data analysis using numerical summaries and interpretable visualisations.
9. Apply vectorised scientific computing and explain memory and performance trade-offs.
10. Create reproducible workflows using notebooks, scripts, environments, configuration and version control.
11. Validate data pipelines using automated tests and quality checks.
12. Produce a documented report that communicates findings, uncertainty and limitations.

## How this module connects to earlier modules

| Earlier module | Foundation | Application in Module 05 |
|---|---|---|
| 00: Introduction to ML | Problem framing and evaluation | Turn questions into testable data investigations |
| 01: Python programming | Python, NumPy, pandas and tests | Apply reusable functions to multi-source datasets |
| 02: Linear algebra | Arrays, matrices and numerical structure | Efficient array operations and scientific computing |
| 03: Calculus and optimisation | Numerical reasoning and reproducible code | Benchmark alternative computational approaches |
| 04: Probability and statistics | Sampling, distributions and inference | Interpret variation without overstating evidence |

## Lesson sequence

| Week | Lessons | Main deliverable |
|---|---|---|
| 1. Acquisition and provenance | 1. Scientific workflow; 2. Data formats and acquisition; 3. Provenance and responsible management | Data inventory, provenance manifest and source register |
| 2. Quality and transformation | 4. Schemas and relationships; 5. Data quality assessment; 6. Cleaning and transformation | Quality report and transformation log |
| 3. Exploration and computing | 7. Exploratory data analysis; 8. Scientific visualisation; 9. Efficient scientific computing | Exploratory report, visualisations and benchmark |
| 4. Reproducibility and communication | 10. Reproducible research; 11. Pipelines and validation; 12. Reporting and peer review | Tested pipeline and analytical brief |

## Practical notebooks

1. [Notebook 13: Data acquisition and provenance](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/13_data_acquisition_and_provenance.ipynb)
2. [Notebook 14: Data quality, cleaning and exploratory analysis](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/14_data_quality_cleaning_and_eda.ipynb)
3. [Notebook 15: Reproducible scientific data pipeline](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/15_reproducible_scientific_data_pipeline.ipynb)

## Applications

- **Humanitarian operations:** Inspect service requests, referrals, distribution records and site activity.
- **Public administration:** Reconcile administrative records and assess service coverage.
- **Monitoring and evaluation:** Document indicator definitions, missingness and data-quality limitations.
- **Climate and resilience:** Process time series and geospatial attribute tables while preserving provenance.
- **Public health:** Validate non-identifying synthetic or appropriately authorised data and communicate uncertainty.
- **Machine learning:** Prepare traceable features and datasets before training and evaluation.

## Learning pathways

### Beginner pathway

Complete Lessons 1–8 using the guided examples and prepared synthetic datasets. Focus on reading data, understanding schemas, cleaning records, calculating summaries and choosing meaningful charts.

### Intermediate pathway

Complete all twelve lessons. Build the modular pipeline, automate quality checks, benchmark transformations and generate the final report.

### Advanced extensions

- Query a public API and preserve request metadata, response timestamps and source terms.
- Compare CSV and Parquet storage size and read performance.
- Profile memory usage on a larger synthetic dataset.
- Process a large file in chunks and compare output equivalence.
- Add schema contracts, structured logs and data-drift checks.
- Extend the project with geospatial joins or a time-series analysis.

## Tools and environment

The core environment uses Python 3.12, pandas, NumPy, SciPy, Matplotlib, JupyterLab, SQLite and pytest. PyArrow supports Parquet, Requests supports HTTP APIs and OpenPyXL supports Excel workbooks. These are open-source tools.

From the repository root:

~~~bash
python -m pip install -r requirements-labs.txt
~~~

## Assessment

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

## Capstone

**From Raw Programme Records to Reproducible Evidence**

Learners acquire and audit synthetic service records, clean and join the data, calculate defensible summaries, produce visualisations, test a reusable pipeline and communicate findings in a concise evidence brief.

See the [project brief](project.md), [case study](case-study.md), [assessment rubric](assessment.md) and [all lessons](lessons.md).


## Next step

Continue to [Module 06: Supervised Learning](../module-06/index.md). Review the completion standard above before progressing.

## Continue through the course

<div class="module-path-nav" markdown>

<div markdown>

<span class="path-label">PREVIOUS MODULE</span>

[Module 04: Probability and Statistics](../module-04/index.md)

</div>

<div markdown>

<span class="path-label">NEXT MODULE</span>

[Module 06: Supervised Learning](../module-06/index.md)

</div>

</div>
