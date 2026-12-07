"""Regression metrics for the Module 03 capstone."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike


def _paired_vectors(target: ArrayLike, predictions: ArrayLike) -> tuple[np.ndarray, np.ndarray]:
    y = np.asarray(target, dtype=float)
    predicted = np.asarray(predictions, dtype=float)
    if y.ndim != 1 or predicted.ndim != 1 or y.shape != predicted.shape or y.size == 0:
        raise ValueError("target and predictions must be non-empty vectors with matching shapes")
    if not np.isfinite(y).all() or not np.isfinite(predicted).all():
        raise ValueError("target and predictions must contain only finite values")
    return y, predicted


def mean_absolute_error(target: ArrayLike, predictions: ArrayLike) -> float:
    """Return the mean absolute prediction error."""
    y, predicted = _paired_vectors(target, predictions)
    return float(np.mean(np.abs(y - predicted)))


def mean_squared_error(target: ArrayLike, predictions: ArrayLike) -> float:
    """Return the mean squared prediction error."""
    y, predicted = _paired_vectors(target, predictions)
    return float(np.mean((y - predicted) ** 2))


def r2_score(target: ArrayLike, predictions: ArrayLike) -> float:
    """Return the coefficient of determination for non-constant targets."""
    y, predicted = _paired_vectors(target, predictions)
    total = float(np.sum((y - np.mean(y)) ** 2))
    if total == 0:
        raise ValueError("R² is undefined when the target is constant")
    residual = float(np.sum((y - predicted) ** 2))
    return 1.0 - residual / total
