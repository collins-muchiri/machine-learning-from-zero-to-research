# Module 01 references and source map

These references support the Python language, NumPy, pandas, Matplotlib and testing tools used in Module 01. Software documentation is pinned to the versions used in the course or CI environment wherever versioned documentation is available.

## References

### 1. Python Software Foundation: *The Python Tutorial, Python 3.12.16* {#python-tutorial}

Python Software Foundation. (2026). *The Python Tutorial: Python 3.12.16 documentation*. <https://docs.python.org/3.12/tutorial/>.

**Relevant material:** interpreter use, core data types, control flow, functions, modules, file handling, exceptions, classes and iterators.

### 2. NumPy Developers: *NumPy User Guide, 2.5* {#numpy-user-guide}

NumPy Developers. (2026). *NumPy 2.5 User Guide*. <https://numpy.org/doc/stable/user/>.

**Relevant material:** ndarray creation, indexing, data types, broadcasting, vectorised operations and numerical computing. See also the [absolute beginner guide](https://numpy.org/doc/stable/user/absolute_beginners.html). The CI lock pins NumPy 2.5.5.

### 3. pandas Development Team: *pandas User Guide, 3.1.2* {#pandas-user-guide}

pandas Development Team. (2026). *pandas 3.1.2 User Guide*. <https://pandas.pydata.org/docs/user_guide/>.

**Relevant material:** Series and DataFrame structures, missing data, selection, joins, grouping, reshaping, time series and data import/export. The CI lock pins pandas 3.1.2.

### 4. Matplotlib Development Team: *Matplotlib Quick Start, 3.11.2* {#matplotlib-quick-start}

Matplotlib Development Team. (2026). *Quick start guide*. Matplotlib 3.11.2 documentation. <https://matplotlib.org/3.11.2/users/explain/quick_start.html>.

**Relevant material:** Figure and Axes model, plotting, labelling and basic visualisation workflows. The versioned documentation URL is used instead of the moving `stable` alias; the CI lock pins Matplotlib 3.11.2.

### 5. pytest Development Team: *pytest Documentation, 8.4.x* {#pytest-docs}

pytest Development Team. (2025). *pytest documentation* (8.4.x). <https://docs.pytest.org/en/8.4.x/>.

The CI lock pins pytest 8.4.2. The [pytest 8.4.2 release notes](https://docs.pytest.org/en/8.4.x/announce/release-8.4.2.html) identify the patch release date as 3 September 2025. Accessed 9 December 2026.

**Relevant material:** test functions, assertions, fixtures, parametrisation and test discovery. Consult the 8.4 documentation for the version used in CI, rather than the moving `stable` alias.

## Lesson-to-source map

| Lesson | Topic | Source basis |
|---|---|---|
| 1 | Python installation, environments and notebooks | [1] |
| 2 | Syntax, variables, types and control flow | [1] |
| 3 | Built-in data structures | [1] |
| 4 | Functions, scope, modules and packages | [1] |
| 5 | File handling and exceptions | [1] |
| 6 | NumPy arrays and vectorised computation | [2] |
| 7 | pandas Series, DataFrames and data transformations | [3] |
| 8 | Visualisation with Matplotlib | [4] |
| 9 | Debugging and defensive programming | [1], [5] |
| 10 | Unit testing and code organisation | [5] |
| 11 | Integrated workflow: design a data-quality audit | [1], [2], [3], [4], [5] |

## Audit note

Official project documentation and the relevant published versions were checked on 7 December 2026, with this version-traceability update checked on 9 December 2026. The Module 01 map establishes a software API trail; it does not replace citations at individual code examples. Further editorial checks should cite package functions and version-specific behaviour at the relevant code examples, and should check that notebooks remain compatible with the repository's supported dependency ranges.
