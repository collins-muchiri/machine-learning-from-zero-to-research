"""Transparent regression and binary-classification metrics."""
from __future__ import annotations

import numpy as np
from sklearn.metrics import (
    accuracy_score,
    brier_score_loss,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    precision_score,
    r2_score,
    recall_score,
)


def _paired_vectors(y_true, y_pred, *, minimum_size=1):
    true = np.asarray(y_true, dtype=float).reshape(-1)
    predicted = np.asarray(y_pred, dtype=float).reshape(-1)
    if true.size != predicted.size or true.size < minimum_size:
        raise ValueError("y_true and y_pred must have equal lengths and enough observations")
    if not np.isfinite(true).all() or not np.isfinite(predicted).all():
        raise ValueError("inputs must contain only finite values")
    return true, predicted


def regression_metrics(y_true, y_pred) -> dict[str, float]:
    """Return MAE, RMSE, R-squared and mean residual (prediction minus truth)."""
    true, predicted = _paired_vectors(y_true, y_pred, minimum_size=2)
    mse = mean_squared_error(true, predicted)
    return {
        "mae": float(mean_absolute_error(true, predicted)),
        "rmse": float(np.sqrt(mse)),
        "r2": float(r2_score(true, predicted)),
        "mean_error": float(np.mean(predicted - true)),
    }


def predictions_from_threshold(probabilities, threshold: float = 0.5) -> np.ndarray:
    """Convert positive-class probabilities into 0/1 decisions."""
    values = np.asarray(probabilities, dtype=float).reshape(-1)
    threshold = float(threshold)
    if values.size == 0 or not np.isfinite(values).all():
        raise ValueError("probabilities must be a non-empty finite vector")
    if ((values < 0) | (values > 1)).any():
        raise ValueError("probabilities must lie between zero and one")
    if not 0 < threshold < 1:
        raise ValueError("threshold must be strictly between zero and one")
    return (values >= threshold).astype(int)


def binary_classification_metrics(y_true, y_pred, y_probability=None) -> dict[str, float]:
    """Return binary metrics with class 1 treated as the positive class.

    The Brier score is included when positive-class probabilities are supplied.
    This introductory function assumes labels are encoded as 0 and 1.
    """
    true, predicted = _paired_vectors(y_true, y_pred, minimum_size=1)
    if not np.isin(true, [0, 1]).all() or not np.isin(predicted, [0, 1]).all():
        raise ValueError("binary labels and predictions must be encoded as 0 and 1")
    true, predicted = true.astype(int), predicted.astype(int)
    tp = int(((true == 1) & (predicted == 1)).sum())
    tn = int(((true == 0) & (predicted == 0)).sum())
    fp = int(((true == 0) & (predicted == 1)).sum())
    fn = int(((true == 1) & (predicted == 0)).sum())
    specificity = tn / (tn + fp) if tn + fp else 0.0
    result = {
        "accuracy": float(accuracy_score(true, predicted)),
        "precision": float(precision_score(true, predicted, zero_division=0)),
        "recall": float(recall_score(true, predicted, zero_division=0)),
        "specificity": float(specificity),
        "f1": float(f1_score(true, predicted, zero_division=0)),
        "true_negative": float(tn),
        "false_positive": float(fp),
        "false_negative": float(fn),
        "true_positive": float(tp),
    }
    if y_probability is not None:
        probability = np.asarray(y_probability, dtype=float).reshape(-1)
        if probability.size != true.size or not np.isfinite(probability).all():
            raise ValueError("y_probability must be finite and match y_true length")
        if ((probability < 0) | (probability > 1)).any():
            raise ValueError("probabilities must lie between zero and one")
        result["brier_score"] = float(brier_score_loss(true, probability))
    return result
