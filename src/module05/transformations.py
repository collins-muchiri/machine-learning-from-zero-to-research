"""Relational joins and grouped aggregations with explicit validation."""
from __future__ import annotations

import pandas as pd


def safe_merge(
    left: pd.DataFrame,
    right: pd.DataFrame,
    *,
    on: str | list[str],
    how: str = "left",
    validate: str = "many_to_one",
    indicator: bool = False,
) -> pd.DataFrame:
    """Merge two tables and enforce pandas relationship validation."""
    keys = [on] if isinstance(on, str) else list(on)
    if not keys or not set(keys).issubset(left.columns) or not set(keys).issubset(right.columns):
        raise KeyError("Join keys must exist in both tables")
    return left.merge(right, on=keys, how=how, validate=validate, indicator=indicator)


def aggregate_table(
    data: pd.DataFrame,
    *,
    group_by: str | list[str],
    metrics: dict[str, tuple[str, str]],
) -> pd.DataFrame:
    """Aggregate named outputs using {output: (source_column, aggregation)}."""
    groups = [group_by] if isinstance(group_by, str) else list(group_by)
    if not groups or not set(groups).issubset(data.columns):
        raise KeyError("Group columns must exist")
    for output, (source, operation) in metrics.items():
        if source not in data:
            raise KeyError(source)
        if operation not in {"sum", "mean", "median", "min", "max", "count"}:
            raise ValueError(f"Unsupported aggregation: {operation}")
    named = {output: pd.NamedAgg(column=source, aggfunc=operation)
             for output, (source, operation) in metrics.items()}
    return data.groupby(groups, dropna=False).agg(**named).reset_index()
