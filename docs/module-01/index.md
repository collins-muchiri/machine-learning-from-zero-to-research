# Module 01: Python Programming for Machine Learning

> **New to this material?** Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with mathematical notation, formulas, technical vocabulary and code examples.

> **Visual revision:** [Open the course gallery](../visual-learning-gallery.md) for a labelled chart, concept prompt and revision questions linked to this module.


**Stage:** Programming and mathematical foundations  
**Suggested duration:** 4–5 weeks | **Study effort:** 35–45 hours  
**Level:** Beginner to early intermediate  
**Prerequisites:** Module 00 recommended; no prior programming experience required

## Purpose

Python is the practical working language for much of the machine learning lifecycle. It is used to acquire and validate data, explore patterns, implement algorithms, run experiments, test assumptions and package reproducible workflows. This module teaches Python as an engineering tool for trustworthy data work, not as a collection of disconnected language features.

The central project is a reusable **data-quality audit toolkit**. Learners will inspect a synthetic service-delivery dataset, validate its schema and values, investigate missingness and duplicates, create diagnostic visualisations, export a quality report and verify the code with automated tests.

## Learning outcomes

By the end of the module, you should be able to:

1. Install Python, create an isolated environment and run scripts and Jupyter notebooks.
2. Read and write Python using variables, expressions, types, conditionals and loops.
3. Choose appropriate built-in data structures and transform collections safely.
4. Design reusable functions with arguments, return values, documentation and error handling.
5. Read and write text, CSV and JSON files with explicit encoding and safe path handling.
6. Use NumPy arrays, shapes, dtypes, vectorisation, indexing and broadcasting.
7. Use pandas Series and DataFrames to inspect, clean, join, group and summarise data.
8. Create clear exploratory charts with Matplotlib.
9. Debug code systematically and use logging rather than relying only on print statements.
10. Write unit tests with pytest and organise code into reusable modules.
11. Build, test and document a reproducible data-quality audit workflow.

## Stakeholder design review

Five perspectives shaped the module:

| Stakeholder | Contribution | Design decision |
|---|---|---|
| Curriculum designer | Sequence prerequisites and measurable outcomes | Move from environment setup to language fundamentals, libraries and an integrated project |
| Software engineer | Emphasise maintainability, interfaces, exceptions and tests | Teach functions, modules, validation and tests before the capstone |
| Data scientist | Focus on array thinking, tabular transformations and visual diagnostics | Use NumPy, pandas and Matplotlib on one coherent dataset |
| Student | Request clear examples, predictable setup and help with common errors | Include Windows and cross-platform setup, small exercises and worked solutions |
| Instructional designer | Reinforce skills through retrieval practice and authentic assessment | Use short knowledge checks, progressive notebooks, peer review and a portfolio rubric |

**Debate resolved:** learners need enough syntax to become productive, but the module should not turn into a catalogue of every Python feature. Advanced metaprogramming and framework-specific engineering are deferred. Object-oriented programming is introduced only where it helps learners understand reusable software structure. The capstone integrates skills rather than adding another unrelated toy example.

## Lesson sequence

| Lesson | Topic | Practical evidence |
|---|---|---|
| 1 | Python installation, environments and notebooks | Reproducible environment and running notebook |
| 2 | Syntax, variables, types and control flow | Small validated calculations |
| 3 | Built-in data structures | Transform records and remove duplicates |
| 4 | Functions, scope, modules and packages | Reusable, documented functions |
| 5 | File handling and exceptions | Read CSV/JSON and safely write outputs |
| 6 | NumPy foundations | Vectorised numeric analysis |
| 7 | pandas foundations | DataFrame profiling and cleaning |
| 8 | Visualisation with Matplotlib | Clear distribution and quality charts |
| 9 | Debugging and defensive programming | Reproduce, isolate and fix a defect |
| 10 | Unit testing and code organisation | pytest suite and package layout |
| 11 | Integrated data-quality workflow | Auditable command-line or notebook report |

## Learning architecture

~~~mermaid
flowchart TD
 A[Python setup] --> B[Syntax and core types]
 B --> C[Collections and functions]
 C --> D[Files and exceptions]
 D --> E[NumPy arrays]
 E --> F[pandas tables]
 F --> G[Visual diagnostics]
 G --> H[Debug and test]
 H --> I[Data-quality audit project]
 I --> J[Portfolio evidence]
~~~

## Practical notebooks

1. [Notebook 01: Python foundations and functions](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/01_python_foundations.ipynb)
2. [Notebook 02: NumPy, pandas and visualisation](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/02_numpy_pandas_visualisation.ipynb)
3. [Notebook 03: Data-quality audit project](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/03_data_quality_project.ipynb)

## Additional learning materials

- [Full lessons 1–11](lessons.md)
- [Mathematical and computational worked examples](worked-examples.md)
- [Exercises and worked solutions](exercises-solutions.md)
- [Case study: service delivery data quality](case-study.md)
- [Assessment, answer key and marking rubric](assessment.md)
- [Portfolio project specification](project.md)

## Set up your environment

Use Python 3.11 or 3.12 for the course environment. Python versions and package compatibility change over time; follow the supported version stated in the repository's lab requirements.

~~~powershell
# Windows PowerShell, from the repository root
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements-labs.txt
python -m pip install -e .
python -m ipykernel install --user --name ml-course --display-name "Python (ML Course)"
jupyter lab
~~~

On macOS or Linux, create the environment with \`python3 -m venv .venv\` and activate it with \`source .venv/bin/activate\`. If PowerShell blocks activation, use the Windows Python launcher to invoke \`.venv\Scripts\python.exe\` directly or adjust the execution policy only in accordance with your device's security rules.

## Suggested weekly plan

| Week | Focus | Deliverable |
|---|---|---|
| 1 | Setup, syntax, types, collections and functions | Exercises and Notebook 01 |
| 2 | Files, exceptions, NumPy and pandas | Notebook 02 and data transformation worksheet |
| 3 | Visualisation, debugging, tests and project design | Draft audit specification and tests |
| 4 | Build and validate the quality toolkit | Notebook 03 and project repository |
| 5 | Peer review, corrections and portfolio presentation | Final data-quality report and reflection |

## Completion standard

A learner completes Module 01 when their project can load a dataset, validate expected columns and types, quantify missing values and duplicates, check configured ranges and categories, produce useful visual summaries, export a report, and pass automated tests. The submission must document assumptions and must never silently replace unknown values with zero or delete records without an explicit rationale.

**Responsible practice:** all course data are synthetic. Do not commit personal, health, financial or confidential organisational records to a public repository.


## Next step

Continue to [Module 02: Linear Algebra for Machine Learning](../module-02/index.md). Review the completion standard above before progressing.

## Continue through the course

<div class="module-path-nav" markdown>

<div markdown>

<span class="path-label">PREVIOUS MODULE</span>

[Module 00: Introduction to Machine Learning](../module-00/index.md)

</div>

<div markdown>

<span class="path-label">NEXT MODULE</span>

[Module 02: Linear Algebra for Machine Learning](../module-02/index.md)

</div>

</div>
