"""Compact descriptive profiles for DataFrames."""
from __future__ import annotations

import pandas as pd


def profile_dataframe(data: pd.DataFrame, *, top_categories: int = 5) -> dict:
    """Summarise shape, missingness, distinct values and numeric/categorical columns."""
    if top_categories < 1:
        raise ValueError("top_categories must be positive")
    columns = {}
    for name in data.columns:
        series = data[name]
        record = {
            "dtype": str(series.dtype),
            "missing": int(series.isna().sum()),
            "missing_fraction": float(series.isna().mean()) if len(series) else 0.0,
            "distinct": int(series.nunique(dropna=True)),
        }
        if pd.api.types.is_numeric_dtype(series):
            summary = series.describe()
            record["numeric_summary"] = {str(k): float(v) for k, v in summary.items() if pd.notna(v)}
        else:
            record["top_categories"] = {
                str(k): int(v) for k, v in series.value_counts(dropna=True).head(top_categories).items()
            }
        columns[str(name)] = record
    return {"rows": int(data.shape[0]), "columns": int(data.shape[1]), "column_profiles": columns}
