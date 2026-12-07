# Module 05 lessons

> **New to this material?** Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with mathematical notation, formulas, technical vocabulary and code examples.

Each lesson includes a concept, an applied task and evidence of learning. Learners should retain the raw data, record important transformations and explain why a chosen method is appropriate.


## Visual roadmap

Use this map to see how the module's ideas connect. Read the explanation, trace the example, run the linked practical, attempt the questions, and record one limitation before moving on.

~~~mermaid
flowchart LR
 A[Analytical question] --> B[Acquire and document sources]
 B --> C[Profile quality and schema]
 C --> D[Clean with traceable rules]
 D --> E[Explore and visualise]
 E --> F[Build tested pipeline]
 F --> G[Communicate evidence]
~~~

![Bar chart of illustrative missing, duplicate identifier, invalid value and unmatched key counts in a 100-record dataset.](../assets/learning/module-05-quality-profile.svg)

*Issue counts can overlap because one record may fail several rules. Always state the denominator and rule definition.*

**Follow-up materials:** [Worked examples](worked-examples.md) | [Exercises and solutions](exercises-solutions.md) | [Case study](case-study.md) | [Assessment](assessment.md) | [Project brief](project.md)  
**Practical notebooks:** [Notebook 1](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/13_data_acquisition_and_provenance.ipynb) | [Notebook 2](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/14_data_quality_cleaning_and_eda.ipynb) | [Notebook 3](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/15_reproducible_scientific_data_pipeline.ipynb)


## Week 1: Data science foundations and acquisition

### Lesson 1: The scientific data workflow

**Source basis:** [Wilson et al. (2014)](references.md#wilson-2014); [Sandve et al. (2013)](references.md#sandve-2013).


**Objectives**

- Distinguish an analytical question from a data-processing task.
- Define the unit of analysis, population, observation period and variables.
- Plan a workflow that connects source data to a useful output.

**Core ideas**

A data investigation begins with a question, not a chart or a tool. A clear plan identifies the intended decision, target population, unit of analysis, outcome variables, source systems and known constraints. A workflow should make it possible to trace every reported result to a source and transformation.

**Worked example**

A programme manager asks, "Which service categories have the highest monthly demand?" The question becomes an analysis plan only after the analyst defines the unit of analysis (one service request), the period (calendar month), the category field and the measure (count of requests). A useful output is a monthly count by category, accompanied by a completeness check for the date and category fields.

**Practical task**

A fictional programme manager asks: "Which service categories have the greatest demand, and how reliably are the records captured?" Write a one-page analysis plan. Define each term that needs a precise operational definition and list the data required.

**Check your understanding**

1. What is the unit of analysis if one row represents a service request?
2. Why should an indicator definition include numerator, denominator and reporting period?
3. What is the difference between a research question and a dashboard request?

### Lesson 2: Data acquisition and formats

**Source basis:** [Sandve et al. (2013)](references.md#sandve-2013); [pandas User Guide](references.md#pandas-user-guide).


**Objectives**

- Read CSV, JSON, JSON Lines, Excel and Parquet files.
- Query SQLite tables and distinguish structured from semi-structured data.
- Recognise encoding, delimiter, data type and schema issues.

**Core ideas**

CSV is portable but does not preserve rich data types. JSON supports nested structures. Excel workbooks may contain multiple sheets and formulas. Parquet is a columnar format suited to analytical workloads. SQLite stores relational tables in a local database. APIs provide programmatic access but require attention to authentication, pagination, rate limits, terms and timeouts.

**Worked example**

A CSV cell containing `2026-04-05` is initially read as text, while a JSON record may store a nested address object. Before comparing formats, load both into a common table, parse the date explicitly, flatten only the fields required for analysis, then compare row counts and data types. Equal row counts do not prove equal content.

**Practical task**

Load the same small table from CSV and JSON. Query the site table in SQLite. Compare row counts, column names, types and missingness. Record any differences rather than silently coercing values.

**Check your understanding**

1. Why should a date column be inspected after CSV import?
2. When is Parquet useful?
3. Why should an API request have a timeout and status check?

### Lesson 3: Data provenance and responsible management

**Source basis:** [Sandve et al. (2013)](references.md#sandve-2013).


**Objectives**

- Record where data originated and how it was transformed.
- Distinguish metadata from observations.
- Document licensing, ownership, access and privacy constraints.

**Core ideas**

Provenance answers where a dataset came from, who created it, when it was acquired and which operations changed it. A useful source register records the source URL or owner, access date, licence or terms, collection method, transformation history and limitations. Checksums can help detect file changes but do not prove that the data are accurate.

Sensitive service records require data minimisation, access control, lawful authority, secure storage and careful disclosure review. Public availability does not automatically mean unrestricted reuse.

**Worked example**

A source file is acquired and its SHA-256 checksum is recorded as `hash_A`. After a documented transformation, the output checksum becomes `hash_B`. The different hashes establish that the files differ; they do not establish which file is correct. The provenance record should retain the source identity, access date, transformation script, parameters and output hash.

**Practical task**

Create a provenance register for the supplied synthetic records. Generate SHA-256 checksums and a JSON manifest. State explicitly that the records are synthetic and identify the reuse terms.

**Check your understanding**

1. What does a checksum verify?
2. Why is a public dataset not automatically free of licence restrictions?
3. Which identifiers should be removed or protected before sharing a sensitive dataset?

## Week 2: Data quality, cleaning and transformation

### Lesson 4: Schemas and data structures

**Source basis:** [Wilson et al. (2014)](references.md#wilson-2014); [pandas User Guide](references.md#pandas-user-guide).


**Objectives**

- Inspect columns, data types and constraints.
- Define primary and foreign keys.
- Explain one-to-one, one-to-many and many-to-many relationships.

**Core ideas**

A schema describes structure and expected types. A data dictionary adds meaning, definitions, units, allowed values and missing-value conventions. A primary key identifies a record. A foreign key links a record to another table. Join cardinality matters: an unexpected many-to-many join can multiply rows and distort totals.

**Worked example**

The request table has three rows with site IDs A, B and A. The site register has two rows for A and one for B. A join produces four rows because each A request matches both site records. The output has more rows than the request input, revealing a broken many-to-one assumption. Resolve the duplicate site key before calculating totals.

**Practical task**

Inspect requests, sites and monthly stock tables. Document each table's grain, primary key, foreign key, units, allowed categories and key constraints. Validate that each request site exists in the site register.

**Check your understanding**

1. Why is a unique request ID important?
2. What can happen when a parent key contains duplicates?
3. How can a many-to-many join inflate an aggregate?

### Lesson 5: Data quality assessment

**Source basis:** [Wilson et al. (2014)](references.md#wilson-2014); [pandas User Guide](references.md#pandas-user-guide).


**Objectives**

- Detect missing, duplicated, invalid and inconsistent records.
- Apply range, category and relationship checks.
- Produce a machine-readable quality report.

**Core ideas**

Data quality is contextual. Completeness, uniqueness, validity, consistency, timeliness and integrity are related but distinct dimensions. A missing value is not necessarily zero. An outlier is not necessarily an error. A failed validation rule should be investigated and classified, not automatically deleted.

**Worked example**

A 250-row table has 12 missing service dates. Missing-date rate is 12 / 250 = 4.8%. Five rows have duplicate identifiers and eight have invalid categories. These issue counts may overlap, so they must not be added and reported as 25 distinct bad rows. Preserve a separate row-level flag for each rule.

**Practical task**

Audit the synthetic requests table. Report missingness by column, duplicate rows, duplicate IDs, invalid quantities, unexpected categories and unmatched site references. Separate observed defects from proposed corrections.

**Check your understanding**

1. What is the difference between a missing value and a zero?
2. Why should outliers be flagged before removal?
3. Which checks are required to validate a foreign key?

### Lesson 6: Data cleaning and transformation

**Source basis:** [pandas User Guide](references.md#pandas-user-guide).


**Objectives**

- Standardise text and categories through documented mappings.
- Parse dates and handle invalid values transparently.
- Deduplicate by a justified business key.
- Join, group and reshape datasets.

**Core ideas**

Cleaning should be explicit, reversible where possible and traceable. Preserve raw source files. Store a cleaned copy and record the rules applied. Deduplication requires a definition of what makes two records duplicates. Imputation requires a reasoned model of missingness and should not be treated as a purely mechanical step.

**Worked example**

A category field contains `"Food"`, `"food "` and `"FOOD"`. A documented normalisation step can trim whitespace and standardise case so all three map to `"Food"`. Keep the raw field, save the normalised field separately and record the mapping. Do not merge categories that differ in meaning merely because their spelling is similar.

**Practical task**

Standardise service labels, parse dates, identify and remove duplicate request IDs using a documented keep rule, and join the cleaned request data to a de-duplicated site register. Retain flags for unresolved issues.

**Check your understanding**

1. Why is removing duplicates by every column different from deduplicating by request ID?
2. Why should a transformation log record both the rule and number of affected rows?
3. What happens when a date parser coerces an invalid date?

## Week 3: Exploration and scientific computing

### Lesson 7: Exploratory data analysis

**Source basis:** [pandas User Guide](references.md#pandas-user-guide).


**Objectives**

- Summarise numerical and categorical variables.
- Explore distributions, group differences and time patterns.
- Use Module 04 statistical concepts without overclaiming.

**Core ideas**

EDA is a process for understanding a dataset and generating questions. It can reveal data issues, skewness, unusual patterns and relationships. Descriptive association does not establish causality. Summary statistics should be interpreted with the unit of analysis, missingness and observation period in view.

**Worked example**

Monthly request counts are [8, 9, 10, 11, 45]. The mean is 16.6, while the median is 10. The high final value pulls the mean upward. Report both summaries and inspect the observation before interpreting it as a demand surge; it may be a real event, a data-entry error or a change in reporting coverage.

**Practical task**

Summarise request counts and delivered quantities by service type, county and month. Compare mean, median and spread. Investigate any suspicious differences before drawing conclusions.

**Check your understanding**

1. Why can the mean and median tell different stories?
2. How can aggregation hide variation between sites?
3. Why must group denominators be reported?

### Lesson 8: Scientific visualisation

**Source basis:** [Wilson et al. (2014)](references.md#wilson-2014).


**Objectives**

- Select plots based on the question and variable types.
- Label axes, units, periods and populations.
- Identify misleading scales and visual encodings.

**Core ideas**

Use histograms for distributions, box plots for spread and potential outliers, bar charts for category comparisons, line charts for ordered time and scatter plots for relationships between numerical variables. Avoid decorative 3D effects, truncated axes that exaggerate differences and colour choices that obscure meaning.

**Worked example**

To compare monthly demand, use a line chart because months are ordered in time. To compare total demand across service categories, use a bar chart. A histogram is appropriate for the distribution of request counts, while a scatter plot can show the relationship between two numerical measures. Label the period, units, population and denominator.

**Practical task**

Produce five charts: a time trend, category comparison, distribution, site comparison and relationship plot. Add a one-sentence interpretation and one limitation to each.

**Check your understanding**

1. When should a line chart not be used?
2. Why should a bar chart normally start its quantitative axis at zero?
3. What context should accompany a percentage?

### Lesson 9: Numerical and efficient scientific computing

**Source basis:** [Wilson et al. (2014)](references.md#wilson-2014).


**Objectives**

- Apply NumPy vectorisation and broadcasting.
- Explain memory costs and computational trade-offs.
- Benchmark alternative implementations correctly.

**Core ideas**

Vectorisation replaces Python-level loops with array operations implemented in optimised libraries. Broadcasting applies compatible shapes without manually copying arrays. A computation's speed depends on data size, data types, memory layout and operation. A benchmark should use equivalent inputs, warm-up where appropriate, repeated measurements and a clear metric.

Chunking can reduce peak memory usage when processing files larger than available memory. A faster approach is not useful if it changes the result or makes the workflow harder to verify.

**Worked example**

For delivered quantities [10, 20, 30] and planned quantities [20, 25, 40], the delivery rates are [0.50, 0.80, 0.75]. A vectorised NumPy expression `delivered / planned` returns the same rates as a loop. Compare the outputs before benchmarking; a faster calculation with a different result is not an improvement.

**Practical task**

Compute delivered quantity rates using a loop and a vectorised NumPy expression. Compare outputs for equivalence, then measure timings on increasingly large synthetic arrays.

**Check your understanding**

1. What is broadcasting?
2. Why can a vectorised expression still use excessive memory?
3. Why should outputs be compared before declaring one implementation superior?

## Week 4: Reproducibility and communication

### Lesson 10: Reproducible scientific research

**Source basis:** [Wilson et al. (2014)](references.md#wilson-2014); [Sandve et al. (2013)](references.md#sandve-2013).


**Objectives**

- Organise notebooks, scripts and modules.
- Manage environments and dependencies.
- Use deterministic seeds, paths, configuration and version control.

**Core ideas**

A reproducible workflow documents inputs, software versions, parameters and execution steps. Notebooks are useful for exploration and teaching but should not be the only implementation of a repeatable pipeline. Separate reusable logic into importable functions and keep configuration distinct from processing code.

**Worked example**

A reproducible analysis records Python and package versions, input file checksums, configuration, random seed and the command used to run the pipeline. A colleague can recreate the environment and execute the same command. The seed helps control random simulation, but it does not replace data provenance or dependency documentation.

**Practical task**

Move repeated cleaning and validation steps into a Python module. Add an execution guide, fixed random seed where simulation is used and a dependency file.

**Check your understanding**

1. Why are absolute local file paths a reproducibility risk?
2. What should be captured in a requirements file?
3. Why should a notebook be restarted and executed from top to bottom?

### Lesson 11: Data pipelines and validation

**Source basis:** [Wilson et al. (2014)](references.md#wilson-2014); [Sandve et al. (2013)](references.md#sandve-2013).


**Objectives**

- Organise processing into modular stages.
- Add schema, range and relationship checks.
- Write automated tests and quality reports.

**Core ideas**

A pipeline is a repeatable sequence of transformations from source to output. Each stage should have defined inputs, outputs and failure conditions. Unit tests check individual functions; integration tests check combined behaviour. Quality reports should show counts, exceptions and unresolved issues.

**Worked example**

A pipeline expects every `site_id` in the request table to exist in the site register. A validation test checks that the unmatched-key count is zero. When one request refers to site Z, the test fails with a clear message and the pipeline stops before producing a misleading aggregate. A quality report retains the offending key for investigation.

**Practical task**

Run the Module 05 service pipeline. Verify row counts, duplicate handling, join results, output files and provenance checksums. Add one new validation rule and a test for it.

**Check your understanding**

1. What is the difference between a unit test and an integration test?
2. Why should pipeline stages have explicit inputs and outputs?
3. What evidence should a quality report preserve?

### Lesson 12: Scientific reporting and communication

**Source basis:** [Wilson et al. (2014)](references.md#wilson-2014); [Sandve et al. (2013)](references.md#sandve-2013).


**Objectives**

- Structure a concise analytical report.
- Communicate methods, evidence and limitations.
- Provide reproducible deliverables for review.

**Core ideas**

A useful report states the question, data sources, unit of analysis, methods, results and limitations. Every chart needs a clear message and context. Recommendations should be traceable to evidence. Distinguish what the data show from what the analyst infers.

**Worked example**

A one-page report might state: "The synthetic dataset contains 1,240 requests; 4.8% have no service date." That is an observation. "Date completeness should be checked before the monthly timeliness indicator is published" is a recommendation. Keep the two distinct and explain that the synthetic example does not describe a real programme.

**Practical task**

Prepare a one-page evidence brief for a non-technical programme manager. Include three supported findings, two data limitations, one recommended next step and links to reproducible outputs.

**Check your understanding**

1. How should an analyst report an indicator with missing data?
2. What is the difference between a result and a recommendation?
3. How can a technical appendix support reproducibility?

## Final lesson review

A learner is ready to complete the capstone when they can explain the grain of each dataset, trace its origin, identify and document defects, build a validated join, reproduce summaries and explain uncertainty and limitations.

**References:** See the [module bibliography and lesson-to-source map](references.md) for verified publication details and topic-specific source links.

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
