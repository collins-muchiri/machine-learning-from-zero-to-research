"""Transparent schema and data-quality checks."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable

import pandas as pd


def validate_schema(
    data: pd.DataFrame,
    *,
    required_columns: Iterable[str],
    allowed_extra_columns: bool = True,
) -> dict:
    """Check required columns and optionally reject unlisted columns."""
    required = list(required_columns)
    missing = [column for column in required if column not in data.columns]
    unexpected = [column for column in data.columns if column not in required]
    if not allowed_extra_columns and unexpected:
        raise ValueError(f"Unexpected columns: {unexpected}")
    return {"valid": not missing, "missing_columns": missing, "unexpected_columns": unexpected}


def validate_foreign_key(
    child: pd.DataFrame,
    parent: pd.DataFrame,
    *,
    child_key: str,
    parent_key: str,
    allow_null: bool = False,
) -> dict:
    """Report child-key values without a corresponding parent record."""
    if child_key not in child or parent_key not in parent:
        raise KeyError("Both key columns must exist")
    values = child[child_key]
    if not allow_null and values.isna().any():
        null_count = int(values.isna().sum())
    else:
        null_count = 0
    unmatched = values.dropna()[~values.dropna().isin(parent[parent_key].dropna())].drop_duplicates()
    return {
        "valid": null_count == 0 and unmatched.empty,
        "null_child_keys": null_count,
        "unmatched_values": unmatched.astype(str).tolist(),
    }


def audit_dataframe(
    data: pd.DataFrame,
    *,
    primary_key: str | None = None,
    required_columns: Iterable[str] = (),
    numeric_ranges: dict[str, tuple[float | None, float | None]] | None = None,
    allowed_categories: dict[str, Iterable] | None = None,
) -> dict:
    """Return a JSON-serialisable quality audit without modifying the source."""
    missing_columns = [c for c in required_columns if c not in data.columns]
    duplicate_rows = int(data.duplicated().sum())
    duplicate_keys = 0
    if primary_key is not None:
        if primary_key not in data:
            missing_columns.append(primary_key)
        else:
            duplicate_keys = int(data[primary_key].duplicated(keep=False).sum())
    missing_by_column = {str(k): int(v) for k, v in data.isna().sum().items()}
    range_violations = {}
    for column, bounds in (numeric_ranges or {}).items():
        if column not in data:
            range_violations[column] = {"missing_column": True, "count": 0}
            continue
        lower, upper = bounds
        numeric = pd.to_numeric(data[column], errors="coerce")
        invalid = numeric.isna() & data[column].notna()
        if lower is not None:
            invalid |= numeric.notna() & (numeric < lower)
        if upper is not None:
            invalid |= numeric.notna() & (numeric > upper)
        range_violations[column] = {"missing_column": False, "count": int(invalid.sum())}
    category_violations = {}
    for column, allowed in (allowed_categories or {}).items():
        if column not in data:
            category_violations[column] = {"missing_column": True, "values": []}
            continue
        allowed_set = set(allowed)
        unexpected = sorted(data.loc[data[column].notna() & ~data[column].isin(allowed_set), column].astype(str).unique().tolist())
        category_violations[column] = {"missing_column": False, "values": unexpected}
    return {
        "rows": int(len(data)),
        "columns": int(len(data.columns)),
        "missing_required_columns": sorted(set(missing_columns)),
        "missing_by_column": missing_by_column,
        "duplicate_rows": duplicate_rows,
        "duplicate_primary_key_rows": duplicate_keys,
        "range_violations": range_violations,
        "category_violations": category_violations,
    }


def write_quality_report(report: dict, output_path: str | Path) -> Path:
    """Persist a quality report as JSON."""
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return destination
