# Module 01 mathematical and computational worked examples

## 1. Calculate a rate and guard against invalid inputs

Suppose 126 of 135 records pass a validation check.

\[
r=\frac{126}{135}=0.9333\ldots
\]

The percentage is \(100r=93.33\%\). In Python:

~~~python
valid, total = 126, 135
rate = valid / total
print(f"Valid records: {rate:.2%}")
~~~

A reusable function should reject a total of zero rather than attempting division by zero.

## 2. Mean, variance and standardisation with NumPy

Consider measurements \(x=[2,4,6]\). The population mean is:

\[
\mu=\frac{2+4+6}{3}=4
\]

Population variance is:

\[
\sigma^2=\frac{(2-4)^2+(4-4)^2+(6-4)^2}{3}
=\frac{8}{3}
\]

The population standard deviation is \(\sigma=\sqrt{8/3}\approx1.633\). Standardised values are:

\[
z_i=\frac{x_i-\mu}{\sigma}
\]

~~~python
import numpy as np
x = np.array([2.0, 4.0, 6.0])
z = (x - x.mean()) / x.std(ddof=0)
print(x.mean(), x.var(), x.std(), z)
~~~

Use \`ddof=0\` for population standard deviation and \`ddof=1\` for the sample standard deviation. Choose based on the statistical question.

## 3. Broadcasting across columns

Let:

\[
X=\begin{bmatrix}1&10\\3&20\\5&30\end{bmatrix}
\]

Column means are \([3,20]\). Subtracting this vector from the matrix centres each column:

~~~python
X = np.array([[1, 10], [3, 20], [5, 30]], dtype=float)
column_means = X.mean(axis=0)
centred = X - column_means
print(centred)
~~~

The vector shape is \`(2,)\` and the matrix shape is \`(3, 2)\`. NumPy broadcasts the column means over the three rows.

## 4. pandas group summary

Suppose a DataFrame has a \`county\` column and a numeric \`quantity\` column. The average quantity by county is:

~~~python
summary = (
    df.groupby("county", dropna=False)["quantity"]
      .agg(["count", "mean", "sum"])
      .reset_index()
)
~~~

The count excludes missing quantity values by default. Compare it with total row counts so that missingness is not hidden.

## 5. Missing-value percentage

For a column with 8 missing values among 200 rows:

\[
missing\%=\frac{8}{200}\times100=4\%
\]

In pandas:

~~~python
missing_pct = df.isna().mean().mul(100)
~~~

The boolean result of \`isna()\` is converted to 0/1 when taking the mean, so the result is the fraction missing.

## 6. A simple moving average

For weekly counts \(x=[10,12,14,16]\), a three-period moving average for the final observation uses the previous three values:

\[
MA_3=\frac{12+14+16}{3}=14
\]

~~~python
weekly = pd.Series([10, 12, 14, 16])
moving_average = weekly.rolling(window=3).mean()
~~~

A rolling window is meaningful only after sorting by the time variable and defining how missing periods are handled.

## 7. Build a safe data-quality rule

A measurement field should contain non-negative values. Do not immediately replace negative values with zero; first identify and report them.

~~~python
invalid_mask = df["quantity"] < 0
invalid_rows = df.loc[invalid_mask]
print(f"Invalid quantity rows: {len(invalid_rows)}")
~~~

A validation rule detects a violation. A cleaning rule changes the data. Keep those operations distinct and document any correction.

## Practice

1. Compute the valid percentage when 455 records pass out of 500.
2. For \(x=[3,3,6]\), calculate the population mean, variance and standard deviation.
3. Given a DataFrame with 20 rows and 5 missing values in a column, calculate the missing percentage.
4. Explain why \`X.mean(axis=0)\` and \`X.mean(axis=1)\` return different shapes for a 3-by-2 array.
5. Write a pandas expression that counts records by county.
6. Write a validation rule that flags ages outside an agreed range of 0 to 120.

**Answers:**  
1. \(455/500=0.91=91\%\).  
2. Mean \(=4\); population variance \(=2\); standard deviation \(=\sqrt2\approx1.414\).  
3. \(5/20=25\%\).  
4. Axis 0 reduces rows and returns one value per column; axis 1 reduces columns and returns one value per row.  
5. \`df.groupby("county").size()\`.  
6. \`invalid = ~df["age"].between(0, 120)\` (then inspect missing ages separately).
