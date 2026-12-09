"""Simple, interpretable feature-distribution drift diagnostics for Module 12."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import pandas as pd


def _validate_vector(values: object, name: str) -> np.ndarray:
    array = np.asarray(values)
    if array.ndim != 1 or array.size == 0:
        raise ValueError(f"{name} must be a non-empty one-dimensional vector")
    return array


def _psi_from_counts(reference_counts: np.ndarray, current_counts: np.ndarray, epsilon: float) -> float:
    categories = len(reference_counts)
    reference_share = (reference_counts + epsilon) / (
        reference_counts.sum() + epsilon * categories
    )
    current_share = (current_counts + epsilon) / (
        current_counts.sum() + epsilon * categories
    )
    return float(np.sum((current_share - reference_share) * np.log(current_share / reference_share)))


def population_stability_index(
    reference: object,
    current: object,
    *,
    feature_type: str = "numeric",
    bins: int = 10,
    epsilon: float = 1e-6,
) -> float:
    """Calculate population stability index (PSI) using fixed reference bins.

    Numeric bin edges are learned from reference quantiles and then reused for
    current data. Missing values form an additional bucket. Categorical levels
    are represented by type-aware tokens so values such as integer 1 and
    string "1" remain distinct. PSI is a descriptive diagnostic, not a
    hypothesis test or proof that a model has degraded.
    """
    ref = _validate_vector(reference, "reference")
    cur = _validate_vector(current, "current")
    if feature_type not in {"numeric", "categorical"}:
        raise ValueError("feature_type must be 'numeric' or 'categorical'")
    if isinstance(bins, bool) or not isinstance(bins, int) or bins < 2:
        raise ValueError("bins must be an integer of at least two")
    if not np.isfinite(epsilon) or epsilon <= 0:
        raise ValueError("epsilon must be finite and positive")

    if feature_type == "numeric":
        ref_series = pd.to_numeric(pd.Series(ref), errors="raise")
        cur_series = pd.to_numeric(pd.Series(cur), errors="raise")
        ref_numeric = ref_series.to_numpy(dtype=float, na_value=np.nan)
        cur_numeric = cur_series.to_numpy(dtype=float, na_value=np.nan)
        ref_missing = np.isnan(ref_numeric)
        cur_missing = np.isnan(cur_numeric)
        if np.isinf(ref_numeric[~ref_missing]).any() or np.isinf(cur_numeric[~cur_missing]).any():
            raise ValueError("numeric values must not contain infinity")

        observed = ref_numeric[~ref_missing]
        if observed.size:
            quantiles = np.quantile(observed, np.linspace(0.0, 1.0, bins + 1))
            inner_edges = np.unique(quantiles[1:-1])
            edges = np.concatenate(([-np.inf], inner_edges, [np.inf]))
        else:
            edges = np.asarray([-np.inf, np.inf])

        ref_counts = np.histogram(ref_numeric[~ref_missing], bins=edges)[0]
        cur_counts = np.histogram(cur_numeric[~cur_missing], bins=edges)[0]
        ref_counts = np.append(ref_counts, ref_missing.sum())
        cur_counts = np.append(cur_counts, cur_missing.sum())
    else:
        def token(value: object) -> str:
            if pd.isna(value):
                return "__module12_missing__"
            return f"{type(value).__qualname__}:{value!r}"

        ref_tokens = [token(value) for value in ref]
        cur_tokens = [token(value) for value in cur]
        categories = sorted(set(ref_tokens).union(cur_tokens))
        category_index = {category: index for index, category in enumerate(categories)}
        ref_counts = np.zeros(len(categories), dtype=float)
        cur_counts = np.zeros(len(categories), dtype=float)
        for value in ref_tokens:
            ref_counts[category_index[value]] += 1
        for value in cur_tokens:
            cur_counts[category_index[value]] += 1

    return _psi_from_counts(ref_counts.astype(float), cur_counts.astype(float), float(epsilon))


def feature_drift_report(
    reference: pd.DataFrame,
    current: pd.DataFrame,
    *,
    numeric_features: Sequence[str] = (),
    categorical_features: Sequence[str] = (),
    bins: int = 10,
    epsilon: float = 1e-6,
) -> pd.DataFrame:
    """Report PSI and missing-rate changes for declared numeric/categorical features."""
    if not isinstance(reference, pd.DataFrame) or not isinstance(current, pd.DataFrame):
        raise TypeError("reference and current must be pandas DataFrames")
    if reference.empty or current.empty:
        raise ValueError("reference and current must both contain at least one row")
    if not reference.columns.is_unique or not current.columns.is_unique:
        raise ValueError("input frames must not contain duplicate columns")

    numeric = tuple(numeric_features)
    categorical = tuple(categorical_features)
    if set(numeric).intersection(categorical):
        raise ValueError("a feature cannot be both numeric and categorical")
    columns = numeric + categorical
    if not columns or len(columns) != len(set(columns)):
        raise ValueError("provide unique numeric_features or categorical_features")
    missing = [column for column in columns if column not in reference.columns or column not in current.columns]
    if missing:
        raise ValueError(f"features must exist in both frames: {missing}")

    rows: list[dict[str, object]] = []
    for feature_type, features in (("numeric", numeric), ("categorical", categorical)):
        for column in features:
            rows.append(
                {
                    "feature": column,
                    "feature_type": feature_type,
                    "psi": population_stability_index(
                        reference[column].to_numpy(),
                        current[column].to_numpy(),
                        feature_type=feature_type,
                        bins=bins,
                        epsilon=epsilon,
                    ),
                    "reference_missing_rate": float(reference[column].isna().mean()),
                    "current_missing_rate": float(current[column].isna().mean()),
                    "missing_rate_delta": float(
                        current[column].isna().mean() - reference[column].isna().mean()
                    ),
                    "reference_n": len(reference),
                    "current_n": len(current),
                }
            )
    return pd.DataFrame(rows)
