"""Explicit cleaning transformations that return new DataFrames."""
from __future__ import annotations

import pandas as pd


def standardise_categories(
    data: pd.DataFrame,
    column: str,
    *,
    mapping: dict[str, str] | None = None,
    lowercase: bool = True,
) -> pd.DataFrame:
    """Trim whitespace and standardise text labels using an explicit mapping."""
    if column not in data:
        raise KeyError(column)
    result = data.copy()
    values = result[column].astype("string").str.strip()
    if lowercase:
        values = values.str.lower()
    if mapping:
        normalised = {str(k).strip().lower() if lowercase else str(k).strip(): v for k, v in mapping.items()}
        values = values.replace(normalised)
    result[column] = values
    return result


def parse_datetime(data: pd.DataFrame, column: str, *, errors: str = "coerce") -> pd.DataFrame:
    """Parse a date column; invalid values become NaT when errors='coerce'."""
    if column not in data:
        raise KeyError(column)
    if errors not in {"coerce", "raise", "ignore"}:
        raise ValueError("errors must be coerce, raise or ignore")
    result = data.copy()
    result[column] = pd.to_datetime(result[column], errors=errors, utc=True)
    return result


def flag_iqr_outliers(
    data: pd.DataFrame,
    column: str,
    *,
    multiplier: float = 1.5,
    output_column: str | None = None,
) -> pd.DataFrame:
    """Add a boolean IQR outlier flag; never removes or overwrites observations."""
    if column not in data:
        raise KeyError(column)
    if multiplier <= 0:
        raise ValueError("multiplier must be positive")
    values = pd.to_numeric(data[column], errors="coerce")
    q1, q3 = values.quantile([0.25, 0.75])
    spread = q3 - q1
    lower, upper = q1 - multiplier * spread, q3 + multiplier * spread
    result = data.copy()
    result[output_column or f"{column}_is_iqr_outlier"] = values.lt(lower) | values.gt(upper)
    return result


def deduplicate(
    data: pd.DataFrame,
    *,
    subset: list[str] | None = None,
    keep: str = "first",
) -> tuple[pd.DataFrame, int]:
    """Return a deduplicated copy and the number of removed rows."""
    if keep not in {"first", "last"}:
        raise ValueError("keep must be first or last")
    if subset and not set(subset).issubset(data.columns):
        raise KeyError("subset contains unknown columns")
    result = data.drop_duplicates(subset=subset, keep=keep).copy()
    return result, int(len(data) - len(result))
