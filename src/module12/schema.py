"""Feature schema definitions and DataFrame validation for Module 12."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import pandas as pd
from pandas.api.types import is_bool_dtype, is_datetime64_any_dtype, is_numeric_dtype


@dataclass(frozen=True)
class FeatureSchema:
    """Declare the semantic types expected by a feature pipeline.

    Each column name must occur in exactly one feature group. The order inside
    each group is retained, which makes the generated design matrix stable.
    """

    numeric: tuple[str, ...] = ()
    categorical: tuple[str, ...] = ()
    datetime: tuple[str, ...] = ()
    text: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        raw_groups = {
            "numeric": self.numeric,
            "categorical": self.categorical,
            "datetime": self.datetime,
            "text": self.text,
        }
        groups: dict[str, tuple[str, ...]] = {}
        for group_name, raw_columns in raw_groups.items():
            if isinstance(raw_columns, str):
                raise ValueError(f"{group_name} must be a sequence of column names, not a string")
            try:
                groups[group_name] = tuple(raw_columns)
            except TypeError as exc:
                raise ValueError(f"{group_name} must be a sequence of column names") from exc

        seen: set[str] = set()
        for group_name, columns in groups.items():
            if any(not isinstance(column, str) or not column.strip() for column in columns):
                raise ValueError(f"{group_name} feature names must be non-empty strings")
            if len(columns) != len(set(columns)):
                raise ValueError(f"{group_name} feature names must be unique")
            overlap = seen.intersection(columns)
            if overlap:
                raise ValueError(f"feature columns cannot appear in multiple groups: {sorted(overlap)}")
            seen.update(columns)
            object.__setattr__(self, group_name, columns)

        if not seen:
            raise ValueError("a feature schema must contain at least one feature")

    @property
    def columns(self) -> tuple[str, ...]:
        """Return all declared columns in deterministic group order."""
        return self.numeric + self.categorical + self.datetime + self.text

    def validate_frame(
        self,
        frame: pd.DataFrame,
        *,
        allow_extra_features: bool = True,
    ) -> pd.DataFrame:
        """Validate the input frame and return columns in schema order."""
        if not isinstance(frame, pd.DataFrame):
            raise TypeError("X must be a pandas DataFrame")
        if frame.empty:
            raise ValueError("X must contain at least one row")
        if not frame.columns.is_unique:
            raise ValueError("X must not contain duplicate column names")

        missing = [column for column in self.columns if column not in frame.columns]
        if missing:
            raise ValueError(f"X is missing required feature columns: {missing}")

        extras = [column for column in frame.columns if column not in self.columns]
        if extras and not allow_extra_features:
            raise ValueError(f"X contains undeclared feature columns: {extras}")

        return frame.loc[:, list(self.columns)].copy()

    def to_dict(self) -> dict[str, list[str]]:
        """Return a JSON-serialisable representation of this schema."""
        return {
            "numeric": list(self.numeric),
            "categorical": list(self.categorical),
            "datetime": list(self.datetime),
            "text": list(self.text),
        }


def infer_feature_schema(
    frame: pd.DataFrame,
    *,
    datetime_features: Sequence[str] = (),
    text_features: Sequence[str] = (),
) -> FeatureSchema:
    """Infer basic feature groups while keeping ambiguous text columns explicit.

    Numeric columns are inferred from pandas dtypes. Boolean columns are
    treated as categorical. Datetime dtypes are detected automatically.
    Object and string columns remain categorical unless named in
    `text_features`. This function does not infer semantic meaning.
    """
    if not isinstance(frame, pd.DataFrame):
        raise TypeError("frame must be a pandas DataFrame")
    if frame.empty:
        raise ValueError("frame must contain at least one row")
    if not frame.columns.is_unique:
        raise ValueError("frame must not contain duplicate column names")

    if isinstance(datetime_features, str) or isinstance(text_features, str):
        raise ValueError("explicit feature groups must be sequences of column names, not strings")
    explicit_datetime = tuple(datetime_features)
    explicit_text = tuple(text_features)
    if len(explicit_datetime) != len(set(explicit_datetime)):
        raise ValueError("datetime_features must not contain duplicates")
    if len(explicit_text) != len(set(explicit_text)):
        raise ValueError("text_features must not contain duplicates")
    requested = set(explicit_datetime).union(explicit_text)
    missing = sorted(requested.difference(frame.columns))
    if missing:
        raise ValueError(f"explicit feature columns are missing: {missing}")
    overlap = set(explicit_datetime).intersection(explicit_text)
    if overlap:
        raise ValueError(f"columns cannot be both datetime and text: {sorted(overlap)}")

    numeric: list[str] = []
    categorical: list[str] = []
    datetime: list[str] = []
    text: list[str] = []

    for column in frame.columns:
        series = frame[column]
        if column in explicit_datetime or is_datetime64_any_dtype(series):
            datetime.append(column)
        elif column in explicit_text:
            text.append(column)
        elif is_numeric_dtype(series) and not is_bool_dtype(series):
            numeric.append(column)
        else:
            categorical.append(column)

    return FeatureSchema(
        numeric=tuple(numeric),
        categorical=tuple(categorical),
        datetime=tuple(datetime),
        text=tuple(text),
    )
