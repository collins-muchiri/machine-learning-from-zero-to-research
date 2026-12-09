"""Validated scikit-learn-compatible feature transformers for Module 12."""

from __future__ import annotations

import math
from collections import Counter
from typing import Sequence

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.utils.validation import check_is_fitted


def _validate_frame(
    frame: object,
    columns: Sequence[str] | None = None,
) -> tuple[pd.DataFrame, tuple[str, ...]]:
    """Validate a DataFrame and the named columns required by a transformer."""
    if not isinstance(frame, pd.DataFrame):
        raise TypeError("X must be a pandas DataFrame")
    if frame.empty:
        raise ValueError("X must contain at least one row")
    if not frame.columns.is_unique:
        raise ValueError("X must not contain duplicate column names")

    if isinstance(columns, str):
        raise ValueError("columns must be a sequence of names, not a single string")
    selected = tuple(frame.columns if columns is None else columns)
    if not selected:
        raise ValueError("at least one feature column must be selected")
    if len(selected) != len(set(selected)):
        raise ValueError("selected feature columns must be unique")
    missing = [column for column in selected if column not in frame.columns]
    if missing:
        raise ValueError(f"X is missing required columns: {missing}")
    return frame, selected


class RareCategoryGrouper(BaseEstimator, TransformerMixin):
    """Group infrequent training categories and map unseen values explicitly.

    `min_frequency` is either an integer count or a fraction of the training
    rows. Missing values are left missing so a following imputer can handle
    them. Categories are learned only in `fit`.
    """

    def __init__(
        self,
        min_frequency: int | float = 2,
        columns: Sequence[str] | None = None,
        rare_label: str = "__RARE__",
        unknown_label: str = "__UNKNOWN__",
    ) -> None:
        self.min_frequency = min_frequency
        self.columns = columns
        self.rare_label = rare_label
        self.unknown_label = unknown_label

    def _validate_frequency(self) -> None:
        value = self.min_frequency
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("min_frequency must be a positive integer or a fraction in (0, 1]")
        if isinstance(value, int):
            if value < 1:
                raise ValueError("integer min_frequency must be at least one")
        elif not 0 < value <= 1:
            raise ValueError("fractional min_frequency must be in (0, 1]")
        if (
            not isinstance(self.rare_label, str)
            or not isinstance(self.unknown_label, str)
            or not self.rare_label.strip()
            or not self.unknown_label.strip()
            or self.rare_label == self.unknown_label
        ):
            raise ValueError("rare_label and unknown_label must be distinct non-empty strings")

    def fit(self, X: pd.DataFrame, y: object = None) -> "RareCategoryGrouper":
        """Learn common and rare categories from the supplied training rows."""
        self._validate_frequency()
        frame, columns = _validate_frame(X, self.columns)
        threshold = (
            int(self.min_frequency)
            if isinstance(self.min_frequency, int)
            else int(math.ceil(float(self.min_frequency) * len(frame)))
        )

        known: dict[str, set[object]] = {}
        rare: dict[str, set[object]] = {}
        for column in columns:
            non_missing = frame[column].dropna()
            counts = Counter(non_missing.tolist())
            categories = set(counts)
            if self.rare_label in categories or self.unknown_label in categories:
                raise ValueError(
                    f"{column!r} contains a reserved category label; choose different labels"
                )
            known[column] = categories
            rare[column] = {value for value, count in counts.items() if count < threshold}

        self.columns_ = columns
        self.known_categories_ = known
        self.rare_categories_ = rare
        self.feature_names_in_ = np.asarray(frame.columns, dtype=object)
        self.n_features_in_ = len(frame.columns)
        return self

    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        """Apply the training category map without learning from new rows."""
        check_is_fitted(self, attributes=["columns_", "known_categories_", "rare_categories_"])
        frame, _ = _validate_frame(X, self.columns_)
        result = frame.copy()

        for column in self.columns_:
            known = self.known_categories_[column]
            rare = self.rare_categories_[column]

            def map_value(value: object) -> object:
                if pd.isna(value):
                    return value
                if value not in known:
                    return self.unknown_label
                if value in rare:
                    return self.rare_label
                return value

            result[column] = result[column].map(map_value)
        return result

    def get_feature_names_out(self, input_features: Sequence[str] | None = None) -> np.ndarray:
        """Return unchanged input feature names."""
        check_is_fitted(self, attributes=["columns_"])
        names = self.feature_names_in_ if input_features is None else np.asarray(input_features)
        if len(names) != self.n_features_in_:
            raise ValueError("input_features must match the fitted input column count")
        return np.asarray(names, dtype=object)


class DateTimeFeatureExtractor(BaseEstimator, TransformerMixin):
    """Extract calendar and cyclical features using UTC-normalised timestamps.

    Naive timestamps are interpreted as UTC. Convert local wall-clock times to
    an explicit timezone before using this transformer when local calendar
    features are required.
    """

    def __init__(
        self,
        columns: Sequence[str],
        include_year: bool = True,
        include_month: bool = True,
        include_day: bool = True,
        include_dayofweek: bool = True,
        include_hour: bool = True,
        include_cyclical: bool = True,
        errors: str = "raise",
    ) -> None:
        self.columns = columns
        self.include_year = include_year
        self.include_month = include_month
        self.include_day = include_day
        self.include_dayofweek = include_dayofweek
        self.include_hour = include_hour
        self.include_cyclical = include_cyclical
        self.errors = errors

    def fit(self, X: pd.DataFrame, y: object = None) -> "DateTimeFeatureExtractor":
        """Validate the datetime inputs and record the input schema."""
        if self.errors not in {"raise", "coerce"}:
            raise ValueError("errors must be either 'raise' or 'coerce'")
        _, columns = _validate_frame(X, self.columns)
        if not any(
            [
                self.include_year,
                self.include_month,
                self.include_day,
                self.include_dayofweek,
                self.include_hour,
                self.include_cyclical,
            ]
        ):
            raise ValueError("at least one datetime feature must be enabled")
        self.columns_ = columns
        self.feature_names_in_ = np.asarray(X.columns, dtype=object)
        self.n_features_in_ = len(X.columns)
        self.output_features_ = self._make_output_names()
        return self

    def _make_output_names(self) -> tuple[str, ...]:
        names: list[str] = []
        for column in self.columns_:
            if self.include_year:
                names.append(f"{column}__year")
            if self.include_month:
                names.append(f"{column}__month")
            if self.include_day:
                names.append(f"{column}__day")
            if self.include_dayofweek:
                names.append(f"{column}__dayofweek")
            if self.include_hour:
                names.append(f"{column}__hour")
            if self.include_cyclical:
                names.extend(
                    [
                        f"{column}__month_sin",
                        f"{column}__month_cos",
                        f"{column}__dayofweek_sin",
                        f"{column}__dayofweek_cos",
                        f"{column}__hour_sin",
                        f"{column}__hour_cos",
                    ]
                )
        return tuple(names)

    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        """Return engineered numeric columns; invalid values follow `errors`."""
        check_is_fitted(self, attributes=["columns_", "output_features_"])
        frame, _ = _validate_frame(X, self.columns_)
        output: dict[str, pd.Series] = {}

        for column in self.columns_:
            parsed = pd.to_datetime(frame[column], errors=self.errors, utc=True)
            if self.include_year:
                output[f"{column}__year"] = parsed.dt.year.astype(float)
            if self.include_month:
                output[f"{column}__month"] = parsed.dt.month.astype(float)
            if self.include_day:
                output[f"{column}__day"] = parsed.dt.day.astype(float)
            if self.include_dayofweek:
                output[f"{column}__dayofweek"] = parsed.dt.day_of_week.astype(float)
            if self.include_hour:
                output[f"{column}__hour"] = parsed.dt.hour.astype(float)
            if self.include_cyclical:
                month = parsed.dt.month.astype(float)
                weekday = parsed.dt.day_of_week.astype(float)
                hour = parsed.dt.hour.astype(float)
                output[f"{column}__month_sin"] = np.sin(2 * np.pi * (month - 1) / 12)
                output[f"{column}__month_cos"] = np.cos(2 * np.pi * (month - 1) / 12)
                output[f"{column}__dayofweek_sin"] = np.sin(2 * np.pi * weekday / 7)
                output[f"{column}__dayofweek_cos"] = np.cos(2 * np.pi * weekday / 7)
                output[f"{column}__hour_sin"] = np.sin(2 * np.pi * hour / 24)
                output[f"{column}__hour_cos"] = np.cos(2 * np.pi * hour / 24)

        return pd.DataFrame(output, index=frame.index)

    def get_feature_names_out(self, input_features: Sequence[str] | None = None) -> np.ndarray:
        """Return names in the same order produced by `transform`."""
        check_is_fitted(self, attributes=["output_features_"])
        return np.asarray(self.output_features_, dtype=object)


class TextStatistics(BaseEstimator, TransformerMixin):
    """Create small, interpretable text statistics without fitting a vocabulary."""

    def __init__(self, columns: Sequence[str]) -> None:
        self.columns = columns

    def fit(self, X: pd.DataFrame, y: object = None) -> "TextStatistics":
        """Validate the selected text columns and preserve their order."""
        _, columns = _validate_frame(X, self.columns)
        self.columns_ = columns
        self.feature_names_in_ = np.asarray(X.columns, dtype=object)
        self.n_features_in_ = len(X.columns)
        self.output_features_ = tuple(
            f"{column}__{suffix}"
            for column in columns
            for suffix in ("characters", "words", "digits", "mean_word_length")
        )
        return self

    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        """Return character, word, digit and mean word-length counts."""
        check_is_fitted(self, attributes=["columns_", "output_features_"])
        frame, _ = _validate_frame(X, self.columns_)
        output: dict[str, pd.Series] = {}

        for column in self.columns_:
            text = frame[column].fillna("").astype(str)
            words = text.str.findall(r"\b\w+\b")
            output[f"{column}__characters"] = text.str.len().astype(float)
            output[f"{column}__words"] = words.str.len().astype(float)
            output[f"{column}__digits"] = text.str.count(r"\d").astype(float)
            output[f"{column}__mean_word_length"] = words.map(
                lambda tokens: float(np.mean([len(token) for token in tokens])) if tokens else 0.0
            )

        return pd.DataFrame(output, index=frame.index)

    def get_feature_names_out(self, input_features: Sequence[str] | None = None) -> np.ndarray:
        """Return generated text statistic names."""
        check_is_fitted(self, attributes=["output_features_"])
        return np.asarray(self.output_features_, dtype=object)
