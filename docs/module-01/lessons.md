# Module 01 lessons: Python Programming for Machine Learning

> **New to this material?** Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with mathematical notation, formulas, technical vocabulary and code examples.

The lessons move from the Python runtime to data structures, scientific libraries and tested data workflows. Run the companion notebooks as you progress.

---


## Visual roadmap

Use this map to see how the module's ideas connect. Read the explanation, trace the example, run the linked practical, attempt the questions, and record one limitation before moving on.

~~~mermaid
flowchart LR
 A[Raw files and APIs] --> B[Inspect format and schema]
 B --> C[Validate types and constraints]
 C --> D[Transform with a log]
 D --> E[Explore and visualise]
 E --> F[Test and export a report]
~~~

![Grouped bars show flagged issues and the subset with a review action recorded for four data-quality checks.](../assets/learning/module-01-quality-checks.svg)

*A quality profile makes defects visible. Keep unresolved rows flagged or quarantined instead of silently deleting them.*

**Follow-up materials:** [Worked examples](worked-examples.md) | [Exercises and solutions](exercises-solutions.md) | [Case study](case-study.md) | [Assessment](assessment.md) | [Project brief](project.md)  
**Practical notebooks:** [Notebook 1](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/01_python_foundations.ipynb) | [Notebook 2](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/02_numpy_pandas_visualisation.ipynb) | [Notebook 3](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/03_data_quality_project.ipynb)


## Lesson 1. Python installation, environments and notebooks

**Source basis:** [Python Tutorial (3.12)](references.md#python-tutorial).


**Objectives:** Explain the role of the Python interpreter; create an isolated environment; install packages; run a script and notebook.

Python is an interpreted, general-purpose programming language. A Python program is a sequence of instructions executed by the interpreter. Libraries provide reusable functionality: NumPy supports numerical arrays, pandas supports labelled tabular data, Matplotlib supports visualisation, and pytest supports automated tests.

### Install and verify

Install a supported Python 3 release from the official Python distribution for your operating system. On Windows, the Python launcher \`py\` can select an installed version. Verify the interpreter:

~~~powershell
py --version
py -0p
~~~

A virtual environment isolates a project's installed packages from other projects. Without isolation, one project may upgrade a dependency and unexpectedly break another project.

~~~powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install numpy pandas matplotlib jupyterlab pytest
python -m pip freeze
~~~

On macOS/Linux, use \`python3 -m venv .venv\` and \`source .venv/bin/activate\`. Keep a dependency declaration such as \`requirements-labs.txt\` under version control. Do not commit the environment directory.

### Scripts and notebooks

A script is a text file ending in \`.py\` and is useful for repeatable jobs. A notebook combines code, narrative and output and is useful for exploration and teaching. Notebooks are not a substitute for tested, reusable modules.

~~~python
# hello_ml.py
print("Python environment is ready")
~~~

Run with \`python hello_ml.py\`. In JupyterLab, choose the kernel created from the same virtual environment. A common failure is installing a package into one interpreter while the notebook uses another. Compare \`sys.executable\` inside the notebook with the active environment's Python path.

### Worked example

Create a project environment and check which Python it uses.

1. Run `py -3.12 -m venv .venv` to create a separate environment.
2. Activate it with `.venv\Scripts\Activate.ps1`.
3. Install a package using `python -m pip install numpy`.
4. In Python, run `import sys; print(sys.executable)`.

The printed path should point inside the project's `.venv` folder. This confirms that the notebook or terminal is using the project's interpreter rather than another Python installation.

**Activity:** Create an environment, install the lab dependencies, start JupyterLab and run a cell that prints \`sys.version\` and \`sys.executable\`.

**Pitfall:** Do not use \`sudo pip\` or install into the operating system's managed Python. Use a project environment.

**Check:** What problem does a virtual environment solve? How can you identify which interpreter a notebook kernel uses?

---

## Lesson 2. Syntax, variables, types and control flow

**Source basis:** [Python Tutorial (3.12)](references.md#python-tutorial).


**Objectives:** Use indentation, names, core types, expressions, conditional logic and loops.

Python uses indentation to define code blocks. Four spaces are the conventional indentation level. A colon introduces a block.

~~~python
temperature_c = 28.5
if temperature_c >= 30:
    category = "hot"
else:
    category = "moderate"
print(category)
~~~

A variable is a name bound to an object. Python is dynamically typed: a name can later refer to an object of another type, although changing types unexpectedly can make code harder to understand.

Core built-in types include:

| Type | Example | Typical use |
|---|---|---|
| \`int\` | \`12\` | counts and identifiers only when arithmetic is intended |
| \`float\` | \`12.5\` | measurements and continuous quantities |
| \`str\` | \`"Nairobi"\` | text |
| \`bool\` | \`True\` | logical conditions |
| \`NoneType\` | \`None\` | absence of a value |

Use \`type(value)\` to inspect a type. Convert intentionally with \`int()\`, \`float()\` and \`str()\`. Conversion can fail: \`int("12.5")\` raises \`ValueError\`; convert to float first if decimal input is expected.

Arithmetic operators include \`+\`, \`-\`, \`*\`, \`/\`, floor division \`//\`, remainder \`%\` and exponentiation \`**\`. Comparisons include \`==\`, \`!=\`, \`<\`, \`<=\`, \`>\` and \`>=\`. Use \`and\`, \`or\` and \`not\` for boolean expressions. Do not confuse assignment \`=\` with comparison \`==\`.

~~~python
records = 135
valid_records = 126
valid_rate = valid_records / records
print(f"Valid rate: {valid_rate:.1%}")
~~~

Strings can be formatted with f-strings. They are especially useful for readable reports. Control flow uses \`if / elif / else\`, \`for\` and \`while\`. Prefer a \`for\` loop when iterating over a known collection.

~~~python
missing_counts = [0, 2, 0, 5]
for position, count in enumerate(missing_counts):
    if count > 0:
        print(f"Column {position} has {count} missing values")
~~~

A loop should have a clear termination condition. An accidental infinite \`while\` loop can consume resources.

### Worked example

Let `valid = 126` and `total = 135`. Python evaluates `valid / total` as approximately `0.9333`. Multiplying by 100 gives about 93.33 percent. An `if` statement can compare that value with a 95 percent rule and print `"review required"`.

The code works because Python stores values under names, evaluates the expression first, then chooses the matching branch. The comparison is `<`, while assignment uses `=`.

**Activity:** Given a list of reported and valid rows, calculate a validity percentage. Add a condition that prints "review required" when the rate is below 95%.

**Pitfall:** Floating-point values are approximations. For exact currency calculations use integer minor units or \`decimal.Decimal\`, not ordinary binary floating point.

**Check:** What is the difference between \`None\` and \`0\`? Why does indentation matter?

---

## Lesson 3. Built-in data structures

**Source basis:** [Python Tutorial (3.12)](references.md#python-tutorial).


**Objectives:** Select and transform lists, tuples, dictionaries and sets.

A list is ordered and mutable. Use it for a sequence that may change:

~~~python
daily_counts = [18, 21, 17]
daily_counts.append(23)
daily_counts[0] = 19
~~~

List indexing begins at zero. Negative indices count from the end. Slices use a start-inclusive, stop-exclusive interval: \`daily_counts[0:2]\` returns the first two elements.

A tuple is ordered and immutable. It is useful for fixed records or values that should not be reassigned:

~~~python
coordinate = (-1.286389, 36.817223)
latitude, longitude = coordinate
~~~

A dictionary maps keys to values. It is ideal for named records, configuration and lookups:

~~~python
service_point = {
    "site_id": "SP-001",
    "county": "Nakuru",
    "active": True,
}
print(service_point["county"])
~~~

Use \`.get()\` when a key might be absent: \`service_point.get("subcounty", "Unknown")\`. A set stores unique elements and supports fast membership checks:

~~~python
seen_ids = {"SP-001", "SP-002"}
print("SP-001" in seen_ids)
~~~

Comprehensions create collections concisely:

~~~python
counts = [3, 0, 5, 2]
positive_counts = [value for value in counts if value > 0]
lookup = {name: len(name) for name in ["Python", "NumPy"]}
~~~

Do not use a set if order or repeated values are meaningful. Do not use mutable lists or dictionaries as default function arguments. Do not rely on a dictionary key being present without validating it.

### Worked example

Suppose one service point has daily counts [18, 21, 17]. A **list** is suitable because the values form an ordered sequence that may change. Its fixed GPS coordinate can be a **tuple** such as (-1.28, 36.82). Its named attributes can be a **dictionary** with keys such as `"site_id"` and `"county"`. A **set** can hold unique county names when duplicates should be removed.

Choose a data structure based on what the data represent and which operations you need.

**Activity:** Convert a list of site dictionaries into a dictionary keyed by unique site ID. Detect duplicate identifiers before overwriting records.

**Pitfall:** Assigning \`copy = original\` does not make an independent list; both names refer to the same mutable object. Use \`original.copy()\` for a shallow copy or a deliberate deep copy for nested structures.

**Check:** When would a tuple be preferable to a list? What does a dictionary key lookup return when the key is absent?

---

## Lesson 4. Functions, scope, modules and packages

**Source basis:** [Python Tutorial (3.12)](references.md#python-tutorial).


**Objectives:** Write reusable functions with clear interfaces, docstrings, return values and type hints.

A function packages a task behind a name and parameter list. Functions reduce repetition, make logic testable and help separate concerns.

~~~python
def validity_rate(valid_count: int, total_count: int) -> float:
    """Calculate the share of valid records."""
    if total_count <= 0:
        raise ValueError("total_count must be greater than zero")
    if valid_count < 0 or valid_count > total_count:
        raise ValueError("valid_count must be between zero and total_count")
    return valid_count / total_count
~~~

Parameters are names in the function definition; arguments are values passed at the call. A function may use positional or keyword arguments. Return a value rather than relying on a print statement, because returned values can be tested and reused.

Variables created inside a function are local by default. Avoid unnecessary global state. A function should ideally perform one coherent task and have explicit inputs and outputs.

A docstring communicates purpose, arguments and return value. Type hints improve readability and editor support, but Python does not automatically enforce them at runtime.

Place related functions in a module, which is a \`.py\` file. A package groups modules in a directory, usually with an \`__init__.py\` file. Use imports deliberately and keep script execution behind:

~~~python
def main():
    print("Run the quality audit")

if __name__ == "__main__":
    main()
~~~

### Worked example

A function can wrap a repeated calculation:

~~~python
def validity_rate(valid_count, total_count):
    if total_count <= 0:
        raise ValueError("total_count must be positive")
    return valid_count / total_count

rate = validity_rate(126, 135)
print(f"{rate:.1%}")
~~~

The function receives two arguments, checks that the denominator is valid, calculates the ratio and returns it. The call prints approximately 93.3%. A function does not have to print: returning a value makes it easier to reuse and test.

**Activity:** Implement \`safe_mean(values)\`, raising a clear error for an empty sequence. Write two test cases.

**Pitfall:** A function that prints but returns \`None\` cannot be used as a numeric result. Keep input/output behaviour explicit.

**Check:** Why is returning a value more flexible than printing? What does the \`if __name__ == "__main__"\` guard do?

---

## Lesson 5. File handling and exceptions

**Source basis:** [Python Tutorial (3.12)](references.md#python-tutorial).


**Objectives:** Work safely with paths, text, CSV and JSON; use context managers and handle predictable errors.

Files let a program persist data and exchange information with other tools. Use \`pathlib.Path\` to build paths portably rather than concatenating operating-system path separators manually.

~~~python
from pathlib import Path

output_path = Path("outputs") / "summary.txt"
output_path.parent.mkdir(parents=True, exist_ok=True)
with output_path.open("w", encoding="utf-8") as file:
    file.write("Quality audit complete\n")
~~~

The \`with\` statement creates a context manager that closes the file even if an error occurs. Specify \`encoding="utf-8"\` for text files to reduce cross-platform encoding surprises.

For CSV files, the standard library offers \`csv.DictReader\` and \`csv.DictWriter\`; pandas provides \`read_csv\` and \`to_csv\`. JSON represents structured data such as dictionaries and lists and can be handled with the \`json\` module.

~~~python
import json
from pathlib import Path

report = {"rows": 120, "valid_rate": 0.975}
path = Path("outputs") / "report.json"
path.parent.mkdir(exist_ok=True)
path.write_text(json.dumps(report, indent=2), encoding="utf-8")
~~~

Exceptions communicate failures. Catch exceptions you can respond to meaningfully. Do not write a broad \`except:\` that hides errors and makes an invalid report look successful.

~~~python
try:
    number = float("not-a-number")
except ValueError as error:
    print(f"Invalid numeric input: {error}")
~~~

For machine learning, file handling is also a data provenance issue: document the source, licence, date, schema and transformations. Do not silently overwrite raw source data. Write cleaned data to a separate output location.

### Worked example

A CSV file contains the rows `site_id,county` and `S01,Nakuru`. Use `Path("sites.csv")` to describe the file location. Open it with `encoding="utf-8"` and a context manager, then pass the open file to `csv.DictReader`. The reader gives each row as a dictionary, for example `{"site_id": "S01", "county": "Nakuru"}`.

The `with` block closes the file even if an error occurs. Catch `FileNotFoundError` when the file is absent, and explain which path the program expected instead of silently returning an empty dataset.

**Activity:** Read a CSV file, count its rows and write a JSON summary. Add a clear error message when the file does not exist.

**Pitfall:** Relative paths are resolved from the current working directory, which may differ between a terminal and notebook. Inspect \`Path.cwd()\` and construct paths deliberately.

**Check:** Why is a context manager safer? When should you catch an exception?

---

## Lesson 6. NumPy arrays and vectorised computation

**Source basis:** [NumPy User Guide](references.md#numpy-user-guide).


**Objectives:** Create arrays, inspect shape and dtype, index arrays, use broadcasting and perform vectorised numerical calculations.

NumPy is the foundation of much scientific Python. An ndarray is a multidimensional array whose elements generally share a data type. Arrays make numerical operations concise and efficient.

~~~python
import numpy as np

measurements = np.array([12.0, 15.0, 18.0])
print(measurements.shape)  # (3,)
print(measurements.dtype)
print(measurements.mean())
~~~

A scalar has zero dimensions, a vector one dimension and a matrix two dimensions. The shape describes the size along each axis. For example, an array with shape \`(100, 4)\` has 100 observations and four variables.

Array arithmetic is usually element-wise:

~~~python
values = np.array([2, 4, 6])
scaled = values * 10
~~~

The dot product combines corresponding elements and sums the products. For vectors \(x=[2,5]\) and \(w=[3,0.5]\):

\[
w^Tx=3(2)+0.5(5)=8.5
\]

Use \`np.dot(w, x)\` or \`w @ x\`. Use \`@ \` for matrix multiplication, not \`*\`.

Vectorisation replaces explicit Python loops with array operations. It is often clearer and faster:

~~~python
values = np.array([2.0, 4.0, 6.0])
mean = values.mean()
std = values.std()
z_scores = (values - mean) / std
~~~

Broadcasting allows compatible shapes to participate in an operation. A vector of shape \`(4,)\` can be subtracted from every row of a matrix with shape \`(3, 4)\`. The dimensions are compatible because the trailing dimensions match. Incompatible shapes raise an error rather than guessing.

NumPy supports slicing, boolean masks, reductions such as \`sum\`, \`mean\`, \`min\` and \`max\`, and random number generation through \`np.random.default_rng(seed)\`. A fixed seed supports reproducibility.

For a matrix \(X\) with observations in rows, \`X.mean(axis=0)\` computes a mean for each column; \`axis=1\` computes a mean for each row. Axis mistakes are common in ML preprocessing.

### Worked example

Let `measurements = np.array([10.0, 20.0, 30.0])`. Its shape is `(3,)`, meaning one axis with three values. Subtracting the mean, 20, gives [-10, 0, 10] in one array operation. NumPy applies the same operation to each element without a Python loop.

The result is still three values and has shape `(3,)`. Check shapes before combining arrays: vectorised operations are concise, but incompatible shapes can produce errors or unintended broadcasting.

**Activity:** Create a 5-by-3 array, compute column means and standard deviations, and standardise each column using broadcasting.

**Pitfall:** NumPy slices can be views that share memory with the original array. Use \`.copy()\` when an independent array is required. Check shape before matrix operations.

**Check:** What does shape \`(100, 4)\` mean? What is the difference between element-wise multiplication and matrix multiplication?

---

## Lesson 7. pandas Series, DataFrames and data transformations

**Source basis:** [pandas User Guide](references.md#pandas-user-guide).


**Objectives:** Load tabular data, inspect it, select rows and columns, handle missing values, detect duplicates, transform columns, group records and join tables.

A pandas Series is a one-dimensional labelled array. A DataFrame is a two-dimensional table with labelled rows and columns. DataFrames are widely used for tabular data preparation.

~~~python
import pandas as pd

df = pd.DataFrame({
    "site": ["A", "B", "C"],
    "kits": [12, None, 18],
    "county": ["Nakuru", "Nairobi", "Nakuru"],
})
print(df.head())
print(df.info())
print(df.describe(include="all"))
~~~

Use \`.shape\`, \`.columns\`, \`.dtypes\`, \`.isna().sum()\`, \`.duplicated().sum()\` and \`.nunique()\` to profile a dataset. Use \`.loc\` for label-based selection and \`.iloc\` for positional selection. A filter such as \`df.loc[df["kits"] > 10]\` is explicit and readable.

Missing values require interpretation. \`dropna()\` removes records or fields; \`fillna()\` replaces missing values. Neither should be applied without a rationale. A missing report may mean the value is unknown, not zero. Record the number and proportion missing before deciding.

Use \`.drop_duplicates()\` only after defining what makes a record duplicate. Often a composite key such as site ID and reporting date is more meaningful than requiring every field to match.

Use \`.groupby()\` for summaries and \`.merge()\` to combine tables. Check join keys, row counts and unexpected row multiplication after a merge.

~~~python
summary = (
    df.groupby("county", dropna=False)["kits"]
      .agg(["count", "mean", "sum"])
      .reset_index()
)
~~~

Set dtypes intentionally, parse dates with \`pd.to_datetime\`, and use \`to_csv(index=False)\` to avoid accidentally exporting the DataFrame index as an extra column.

### Worked example

A DataFrame contains three requests: A has quantity 2, B has quantity 4, and C has a missing quantity. First inspect `df.shape` and `df.dtypes`. Use `df["quantity"].isna().sum()` to count missing values. Group complete records by service type with `groupby` to calculate totals.

Do not replace the missing quantity with zero unless the data definition says that missing means zero. A missing report and a true zero delivery are different facts.

**Activity:** Load the synthetic service dataset from Notebook 02. Create a missingness summary, identify duplicate site-week keys, and calculate total kits by county.

**Pitfall:** Avoid chained assignment such as \`df[df["x"] > 0]["flag"] = True\`. Use \`df.loc[df["x"] > 0, "flag"] = True\` or create an explicit copy.

**Check:** What is the difference between \`.loc\` and \`.iloc\`? Why might dropping every row with one missing value be inappropriate?

---

## Lesson 8. Visualisation with Matplotlib

**Source basis:** [Matplotlib Quick Start](references.md#matplotlib-quick-start).


**Objectives:** Select a chart for a question, label it clearly and avoid misleading visual design.

Visualisation helps identify distributions, anomalies, trends and relationships. It is part of data quality work because unexpected patterns can signal incorrect units, duplicated records, missing reporting periods or invalid values.

Use a histogram to inspect a numeric distribution, a bar chart to compare categories, a line chart for ordered time data, and a scatter plot to examine the relationship between two numeric variables. A box plot can help compare distributions and identify extreme observations.

~~~python
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(df["kits"].dropna(), bins=12, edgecolor="black")
ax.set(title="Distribution of reported kits", xlabel="Kits", ylabel="Number of reports")
fig.tight_layout()
plt.show()
~~~

Every chart should answer a question. Use informative titles, axis labels and units. State filters and time windows. Use readable fonts and avoid decorative effects that distort comparison. A truncated y-axis can exaggerate differences in a bar chart. Do not infer causation from a scatter plot.

### Worked example

Suppose monthly counts are [5, 7, 4, 9]. A line chart is suitable because month order matters. A histogram is useful for seeing the distribution of many numerical counts. A bar chart is better for comparing named categories. A scatter plot helps examine the relationship between two numerical variables.

Every chart should state what is counted, the period, units and population. A chart is an argument made with visual evidence, not decoration.

**Activity:** Produce a histogram of kit quantities, a bar chart of records by county and a line chart of weekly reporting volume. Write one observation and one limitation for each.

**Pitfall:** A chart that silently drops missing values may hide data quality problems. Show missing counts or state explicitly what was excluded.

**Check:** Which chart would you use for a distribution? Which for change over time?

---

## Lesson 9. Debugging and defensive programming

**Source basis:** [Python Tutorial (3.12)](references.md#python-tutorial); [pytest documentation](references.md#pytest-docs).


**Objectives:** Interpret common exceptions; reproduce and isolate defects; use assertions and logging responsibly.

Debugging is a disciplined process: reproduce the problem, read the traceback from the bottom upward, identify the line and input that caused it, form a hypothesis, make one targeted change, and rerun tests.

Common exceptions include:

- \`SyntaxError\`: invalid Python grammar.
- \`NameError\`: a name has not been defined.
- \`TypeError\`: an operation is incompatible with an object's type.
- \`ValueError\`: the type is acceptable but the value is not.
- \`KeyError\`: a dictionary key or DataFrame column is absent.
- \`IndexError\`: a sequence index is outside its valid range.
- \`FileNotFoundError\`: the requested path does not exist.

Assertions check assumptions during development, for example \`assert len(values) > 0\`. They are not a replacement for validating untrusted input because Python can disable assertions when optimised.

Use the logging module for messages that need severity and context:

~~~python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logger.info("Loaded %s rows", len(df))
logger.warning("Found %s missing values", int(df.isna().sum().sum()))
~~~

Use \`logger.exception()\` inside an exception handler when you need the traceback. Avoid logging private record contents, credentials or sensitive identifiers.

### Worked example

A program raises `TypeError: can only concatenate str (not "int") to str` because it tries to calculate `"12" + 3`. First reproduce the failure with the same input. The traceback identifies the line. Check the types with `type(value)`; then decide whether the text is intended to represent a number. If so, convert it with `int("12")` before addition.

Do not patch the line blindly. Understand whether the input should be a number or text, fix the source of the mismatch and rerun the relevant tests.

**Activity:** Intentionally request a missing dictionary key, inspect the traceback, then fix the code using validation or \`.get()\`.

**Pitfall:** Do not catch every exception and continue as if the output were valid. Fail clearly when a required condition is not met.

**Check:** How does a KeyError differ from a ValueError? Why should logs avoid raw personal information?

---

## Lesson 10. Unit testing and code organisation

**Source basis:** [pytest documentation](references.md#pytest-docs).


**Objectives:** Write small tests with pytest, separate implementation from tests and test both expected and invalid inputs.

A unit test checks one small piece of behaviour independently. Tests make assumptions executable and reduce the chance that a future change silently breaks existing functionality.

A test commonly follows Arrange, Act, Assert:

~~~python
def test_validity_rate():
    # Arrange
    valid, total = 95, 100
    # Act
    result = validity_rate(valid, total)
    # Assert
    assert result == 0.95
~~~

Run tests using \`python -m pytest -q\`. Pytest discovers files named \`test_*.py\` and functions named \`test_*\`. Use parameterised tests for multiple cases and fixtures for repeatable setup.

Test normal cases, boundary values and invalid inputs. A function that validates non-negative counts should be tested with zero, a normal value, a negative value and an impossible count larger than the total. Test functions should not depend on external services or a particular execution order.

Keep reusable code in a package under \`src/\` and tests under \`tests/\`. Store configuration and dependency declarations in version control. Keep generated outputs and local virtual environments out of source control.

### Worked example

Assume `validity_rate(126, 135)` should return approximately 0.9333. A pytest test arranges those values, calls the function, and asserts the result with a tolerance. A second test passes a zero denominator and expects `ValueError`.

The first test checks normal behaviour; the second checks a boundary condition. A test should fail when the implementation is wrong, so it needs a meaningful assertion rather than simply checking that the function ran.

**Activity:** Write tests for a function that returns missing-value percentages. Include an empty DataFrame, a fully populated column and a fully missing column.

**Pitfall:** A test that only checks that code runs is weak. Check the actual result and failure behaviour.

**Check:** What is a unit test? Why should invalid inputs be tested?

---

## Lesson 11. Integrated workflow: design a data-quality audit

**Source basis:** [Python Tutorial (3.12)](references.md#python-tutorial); [NumPy User Guide](references.md#numpy-user-guide); [pandas User Guide](references.md#pandas-user-guide); [Matplotlib Quick Start](references.md#matplotlib-quick-start); [pytest documentation](references.md#pytest-docs).


**Objectives:** Combine Python, NumPy, pandas, visualisation, exceptions and tests into a reproducible workflow.

A data-quality audit describes whether data are fit for a particular purpose. Quality is not one universal score. A dataset may be complete but inaccurate, valid but not representative, or internally consistent but out of date.

The project dataset represents service-point weekly reporting. The audit should inspect:

- **Schema:** required fields exist and have suitable types.
- **Completeness:** count and percentage of missing values.
- **Uniqueness:** duplicate records according to a meaningful key.
- **Validity:** numeric values fall within configured plausible ranges.
- **Consistency:** categories follow an approved vocabulary and identifiers are stable.
- **Timeliness:** reporting dates fall within the expected period.
- **Provenance:** source and transformations are documented.

~~~mermaid
flowchart TD
 A[Load source file] --> B[Check file and schema]
 B --> C[Profile types and missingness]
 C --> D[Check duplicates and domain rules]
 D --> E[Summarise findings]
 E --> F[Visualise quality issues]
 F --> G[Export report]
 G --> H[Run automated tests]
 H --> I[Review and document decisions]
~~~

A robust audit separates detection from correction. Flag invalid values before changing them. Do not delete duplicates unless the key and resolution policy are understood. Do not impute missing measurements automatically. Keep raw input unchanged and write any cleaned output to a separate location with a documented transformation log.

### Worked example

A synthetic table has 100 service requests. A quality audit finds 4 missing dates, 2 duplicate identifiers and 3 invalid categories. These counts may overlap, so the report should say "4 missing dates, 2 duplicate IDs and 3 invalid categories" rather than claiming that exactly 9 unique rows are defective.

A reproducible pipeline preserves the raw file, validates the schema, records the rules used, flags affected rows, produces a summary and runs tests. The report should retain the denominator and explain the treatment of each issue.

**Activity:** Complete Notebook 03 and implement the project requirements in the companion portfolio specification.

**Pitfall:** A script that exits successfully can still produce an incorrect report. Assert important invariants, test the functions and review the results.

**Check:** Why does data quality depend on intended use? Why should raw data remain unchanged?

**References:** See the [module bibliography and lesson-to-source map](references.md) for verified publication details and topic-specific source links.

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
