"""Causal, row-wise time-series feature construction for Module 12."""

from __future__ import annotations

from collections.abc import Sequence

import pandas as pd


def build_lag_features(
    frame: pd.DataFrame,
    *,
    entity_column: str,
    time_column: str,
    value_columns: Sequence[str],
    lags: Sequence[int] = (1, 2, 7),
    rolling_windows: Sequence[int] = (3, 7),
) -> pd.DataFrame:
    """Add lag and trailing rolling-mean features without using the current row.

    Rows are sorted by entity and timestamp for calculation, then restored to
    their original order. Duplicate entity/timestamp pairs are rejected because
    their causal order cannot be determined from the data alone. Rolling means
    use only rows strictly before the current timestamp.
    """
    if not isinstance(frame, pd.DataFrame):
        raise TypeError("frame must be a pandas DataFrame")
    if frame.empty:
        raise ValueError("frame must contain at least one row")
    if not frame.columns.is_unique:
        raise ValueError("frame must not contain duplicate column names")
    if not entity_column or not time_column or entity_column == time_column:
        raise ValueError("entity_column and time_column must be distinct non-empty names")

    columns = tuple(value_columns)
    if not columns or len(columns) != len(set(columns)):
        raise ValueError("value_columns must contain unique feature names")
    if entity_column in columns or time_column in columns:
        raise ValueError("value_columns must not include the entity or time column")
    required = (entity_column, time_column) + columns
    missing = [column for column in required if column not in frame.columns]
    if missing:
        raise ValueError(f"frame is missing required columns: {missing}")

    lag_values = tuple(lags)
    window_values = tuple(rolling_windows)
    if any(isinstance(value, bool) or not isinstance(value, int) or value < 1 for value in lag_values):
        raise ValueError("lags must contain positive integers")
    if any(
        isinstance(value, bool) or not isinstance(value, int) or value < 1
        for value in window_values
    ):
        raise ValueError("rolling_windows must contain positive integers")
    if len(lag_values) != len(set(lag_values)) or len(window_values) != len(set(window_values)):
        raise ValueError("lags and rolling_windows must not contain duplicates")

    reserved = {"__module12_row_order__", "__module12_sort_time__"}
    if reserved.intersection(frame.columns):
        raise ValueError("frame contains a reserved internal column name")
    generated = {
        *(f"{column}__lag_{lag}" for column in columns for lag in lag_values),
        *(
            f"{column}__rolling_mean_{window}"
            for column in columns
            for window in window_values
        ),
    }
    collisions = sorted(generated.intersection(frame.columns))
    if collisions:
        raise ValueError(f"generated feature names already exist in frame: {collisions}")

    work = frame.copy().reset_index(drop=True)
    work["__module12_row_order__"] = range(len(work))
    work["__module12_sort_time__"] = pd.to_datetime(
        work[time_column], errors="raise", utc=True
    )
    if work[entity_column].isna().any():
        raise ValueError("entity identifiers must not be missing")
    if work["__module12_sort_time__"].isna().any():
        raise ValueError("timestamps must not be missing")

    duplicate_keys = work.duplicated([entity_column, "__module12_sort_time__"], keep=False)
    if duplicate_keys.any():
        raise ValueError("each entity must have at most one row per timestamp")

    for column in columns:
        if not pd.api.types.is_numeric_dtype(work[column]):
            raise TypeError(f"{column!r} must be numeric")
        if work[column].dropna().isin([float("inf"), float("-inf")]).any():
            raise ValueError(f"{column!r} must not contain infinite values")

    work = work.sort_values(
        [entity_column, "__module12_sort_time__", "__module12_row_order__"],
        kind="mergesort",
    )
    grouped = work.groupby(entity_column, sort=False, dropna=False)

    for column in columns:
        values = grouped[column]
        for lag in lag_values:
            work[f"{column}__lag_{lag}"] = values.shift(lag)
        for window in window_values:
            work[f"{column}__rolling_mean_{window}"] = values.transform(
                lambda series, size=window: series.shift(1).rolling(
                    window=size, min_periods=1
                ).mean()
            )

    work = work.sort_values("__module12_row_order__", kind="mergesort")
    result = work.drop(columns=["__module12_row_order__", "__module12_sort_time__"])
    result.index = frame.index
    return result
