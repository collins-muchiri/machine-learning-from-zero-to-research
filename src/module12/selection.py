"""Training-fitted feature selection helpers for Module 12."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.utils.validation import check_is_fitted


class CorrelationFilter(BaseEstimator, TransformerMixin):
    """Greedily remove redundant numeric columns using training correlations.

    The filter keeps the first column in the original input order and drops a
    later column when its absolute Pearson correlation with any retained column
    is greater than or equal to `threshold`. Missing values are median-imputed
    from the fit data for correlation estimation only; the transform output
    contains the original values for retained columns.
    """

    def __init__(self, threshold: float = 0.95) -> None:
        self.threshold = threshold

    def fit(self, X: pd.DataFrame, y: object = None) -> "CorrelationFilter":
        """Estimate correlations and select a stable subset of columns."""
        if not isinstance(X, pd.DataFrame):
            raise TypeError("X must be a pandas DataFrame")
        if X.empty:
            raise ValueError("X must contain at least one row")
        if not X.columns.is_unique:
            raise ValueError("X must not contain duplicate column names")
        if isinstance(self.threshold, bool) or not isinstance(self.threshold, (int, float)):
            raise ValueError("threshold must be numeric and strictly between zero and one")
        if not 0 < self.threshold < 1:
            raise ValueError("threshold must be strictly between zero and one")
        if not all(pd.api.types.is_numeric_dtype(X[column]) for column in X.columns):
            raise TypeError("CorrelationFilter accepts numeric columns only")

        values = X.astype(float)
        if np.isinf(values.to_numpy()).any():
            raise ValueError("X must not contain infinite values")
        medians = values.median(axis=0).fillna(0.0)
        imputed = values.fillna(medians)
        correlation = imputed.corr().abs().fillna(0.0)

        kept: list[str] = []
        dropped: list[str] = []
        for column in X.columns:
            redundant = any(correlation.loc[column, previous] >= self.threshold for previous in kept)
            if redundant:
                dropped.append(column)
            else:
                kept.append(column)

        self.feature_names_in_ = np.asarray(X.columns, dtype=object)
        self.n_features_in_ = len(X.columns)
        self.support_features_ = tuple(kept)
        self.dropped_features_ = tuple(dropped)
        self.medians_ = medians
        return self

    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        """Select retained columns, preserving their input values and row index."""
        check_is_fitted(self, attributes=["support_features_", "feature_names_in_"])
        if not isinstance(X, pd.DataFrame):
            raise TypeError("X must be a pandas DataFrame")
        missing = [column for column in self.feature_names_in_ if column not in X.columns]
        if missing:
            raise ValueError(f"X is missing fitted columns: {missing}")
        return X.loc[:, list(self.support_features_)].copy()

    def get_feature_names_out(self, input_features: Sequence[str] | None = None) -> np.ndarray:
        """Return the retained feature names in fitted input order."""
        check_is_fitted(self, attributes=["support_features_"])
        if input_features is None:
            return np.asarray(self.support_features_, dtype=object)
        names = tuple(input_features)
        if names != tuple(self.feature_names_in_):
            raise ValueError("input_features must match the fitted feature order")
        return np.asarray(self.support_features_, dtype=object)
