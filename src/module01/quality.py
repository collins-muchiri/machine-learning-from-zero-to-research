"""Reusable, non-destructive data-quality checks for tabular data."""

from __future__ import annotations

from typing import Iterable, Mapping

import pandas as pd


def schema_report(frame: pd.DataFrame, required_columns: Iterable[str]) -> dict[str, object]:
    """Report missing and unexpected columns without changing the frame."""
    required = list(required_columns)
    missing = [column for column in required if column not in frame.columns]
    unexpected = [column for column in frame.columns if column not in required]
    return {
        "valid": not missing,
        "required_columns": required,
        "missing_columns": missing,
        "unexpected_columns": unexpected,
    }


def missingness_report(frame: pd.DataFrame) -> pd.DataFrame:
    """Return non-null, missing and missing-percentage counts per column."""
    rows = len(frame)
    result = pd.DataFrame({
        "non_missing": frame.notna().sum(),
        "missing": frame.isna().sum(),
    })
    result["missing_pct"] = result["missing"].div(rows).mul(100).round(2) if rows else 0.0
    result.index.name = "column"
    return result.reset_index()


def duplicate_report(
    frame: pd.DataFrame, subset: Iterable[str] | None = None
) -> dict[str, object]:
    """Count duplicate rows and duplicate business keys without deleting records."""
    key_columns = list(subset) if subset is not None else None
    if key_columns:
        absent = [column for column in key_columns if column not in frame.columns]
        if absent:
            raise KeyError(f"Duplicate key columns are missing: {absent}")
    return {
        "duplicate_rows": int(frame.duplicated().sum()),
        "duplicate_keys": int(frame.duplicated(subset=key_columns).sum()),
        "key_columns": key_columns,
    }


def range_violations(
    frame: pd.DataFrame, rules: Mapping[str, tuple[float, float]]
) -> dict[str, dict[str, object]]:
    """Flag out-of-range and non-numeric non-missing values.

    Missing values are counted separately by missingness_report.
    """
    findings: dict[str, dict[str, object]] = {}
    for column, bounds in rules.items():
        if column not in frame.columns:
            raise KeyError(f"Range-check column is missing: {column}")
        if len(bounds) != 2:
            raise ValueError(f"Bounds for {column} must be a (minimum, maximum) pair")
        lower, upper = bounds
        if lower > upper:
            raise ValueError(f"Minimum exceeds maximum for {column}")
        raw = frame[column]
        numeric = pd.to_numeric(raw, errors="coerce")
        invalid = raw.notna() & (numeric.isna() | ~numeric.between(lower, upper))
        findings[column] = {
            "minimum": lower,
            "maximum": upper,
            "violation_count": int(invalid.sum()),
            "row_indices": [str(index) for index in frame.index[invalid].tolist()],
        }
    return findings


def category_violations(
    frame: pd.DataFrame, allowed: Mapping[str, Iterable[str]]
) -> dict[str, dict[str, object]]:
    """Report non-missing values outside each column's allowed vocabulary."""
    findings: dict[str, dict[str, object]] = {}
    for column, categories in allowed.items():
        if column not in frame.columns:
            raise KeyError(f"Category-check column is missing: {column}")
        valid = set(categories)
        invalid = frame[column].notna() & ~frame[column].isin(valid)
        counts = frame.loc[invalid, column].value_counts(dropna=False)
        findings[column] = {
            "allowed_values": sorted(valid),
            "invalid_count": int(invalid.sum()),
            "invalid_values": {str(key): int(value) for key, value in counts.items()},
            "row_indices": [str(index) for index in frame.index[invalid].tolist()],
        }
    return findings


def build_quality_report(
    frame: pd.DataFrame,
    required_columns: Iterable[str],
    duplicate_key: Iterable[str] | None = None,
    ranges: Mapping[str, tuple[float, float]] | None = None,
    allowed_categories: Mapping[str, Iterable[str]] | None = None,
) -> dict[str, object]:
    """Build a JSON-serialisable profile and validation report."""
    return {
        "row_count": int(frame.shape[0]),
        "column_count": int(frame.shape[1]),
        "columns": [str(column) for column in frame.columns],
        "dtypes": {str(column): str(dtype) for column, dtype in frame.dtypes.items()},
        "schema": schema_report(frame, required_columns),
        "missingness": missingness_report(frame).to_dict(orient="records"),
        "duplicates": duplicate_report(frame, duplicate_key),
        "range_violations": range_violations(frame, ranges or {}),
        "category_violations": category_violations(frame, allowed_categories or {}),
    }
