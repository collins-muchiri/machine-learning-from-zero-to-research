# Module 01 exercises and worked solutions

Attempt each exercise before reading its solution. Use the notebooks to verify your reasoning.

## Exercise set A: Python fundamentals

**1.** Given \`reported = 240\` and \`valid = 228\`, calculate the validity rate as a percentage.

**2.** Write a conditional statement that prints \`"pass"\` when a score is at least 70 and \`"review"\` otherwise.

**3.** Given a list of site codes, return only unique codes while preserving the original order.

**4.** Write a function \`safe_percentage(part, whole)\` that returns a percentage and raises \`ValueError\` when \`whole <= 0\` or \`part\` is outside \`[0, whole]\`.

### Solutions A

~~~python
reported, valid = 240, 228
print(f"{valid / reported:.1%}")  # 95.0%
~~~

~~~python
score = 73
if score >= 70:
    result = "pass"
else:
    result = "review"
~~~

~~~python
codes = ["A", "B", "A", "C", "B"]
unique_codes = list(dict.fromkeys(codes))
# ["A", "B", "C"]
~~~

~~~python
def safe_percentage(part: float, whole: float) -> float:
    if whole <= 0:
        raise ValueError("whole must be positive")
    if part < 0 or part > whole:
        raise ValueError("part must be between zero and whole")
    return 100 * part / whole
~~~

## Exercise set B: functions and files

**5.** Write a function that counts values in a list without using \`list.count\`.

**6.** Read a JSON file containing a dictionary and print a named field. Explain how you would handle a missing file and malformed JSON.

### Solutions B

~~~python
def frequency_map(values):
    counts = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    return counts
~~~

~~~python
import json
from pathlib import Path

path = Path("data") / "metadata.json"
try:
    metadata = json.loads(path.read_text(encoding="utf-8"))
    print(metadata.get("source", "Not specified"))
except FileNotFoundError:
    print(f"File not found: {path}")
except json.JSONDecodeError as error:
    print(f"Invalid JSON: {error}")
~~~

The exceptions are handled separately because a missing path and malformed file need different corrective actions.

## Exercise set C: NumPy and pandas

**7.** Create a NumPy array from [2, 4, 6, 8]. Compute its mean and standard deviation.

**8.** Given a 4-by-3 array, calculate each column's mean and subtract it from every row.

**9.** A DataFrame has columns \`county\`, \`site_id\` and \`quantity\`. Calculate total quantity by county.

**10.** Remove duplicate records using the composite key (\`site_id\`, \`report_date\`) and report how many records were flagged first.

### Solutions C

~~~python
import numpy as np
values = np.array([2, 4, 6, 8], dtype=float)
print(values.mean())       # 5.0
print(values.std(ddof=0))  # sqrt(5) ~= 2.236
~~~

~~~python
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]], dtype=float)
column_means = matrix.mean(axis=0)
centred = matrix - column_means
~~~

~~~python
county_totals = df.groupby("county", dropna=False)["quantity"].sum()
~~~

~~~python
duplicate_mask = df.duplicated(subset=["site_id", "report_date"], keep="first")
duplicate_count = int(duplicate_mask.sum())
deduplicated = df.loc[~duplicate_mask].copy()
~~~

The final example is only an implementation pattern. In a real audit, confirm that the composite key uniquely identifies the intended reporting event before removing any row.

## Exercise set D: visualisation, debugging and tests

**11.** Choose a chart to inspect the distribution of response times and explain why a line chart may be inappropriate.

**12.** A function fails with \`KeyError: 'county'\`. Give three checks you would perform.

**13.** Write a pytest test that verifies an invalid percentage input raises \`ValueError\`.

### Solutions D

11. Use a histogram or box plot. A line chart suggests a sequence or continuity that may not exist among independent response-time observations.

12. Inspect \`df.columns\`, whitespace/capitalisation in column names, and whether the intended data file was loaded. Also inspect the DataFrame schema before processing.

~~~python
import pytest

def test_safe_percentage_rejects_invalid_part():
    with pytest.raises(ValueError):
        safe_percentage(12, 10)
~~~

## Reflection

Which errors should cause an audit to stop, and which should produce a warning? Explain how that distinction affects a data-quality report used by a human analyst.
