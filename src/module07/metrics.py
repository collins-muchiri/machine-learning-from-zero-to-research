"""Decision-aware prediction metrics and probability calibration diagnostics."""

from __future__ import annotations

import numpy as np
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    balanced_accuracy_score,
    brier_score_loss,
    confusion_matrix,
    f1_score,
    log_loss,
    mean_absolute_error,
    mean_squared_error,
    median_absolute_error,
    precision_score,
    r2_score,
    recall_score,
    roc_auc_score,
)


def _finite_pair(y_true, y_pred):
    truth = np.asarray(y_true, dtype=float).reshape(-1)
    pred = np.asarray(y_pred, dtype=float).reshape(-1)
    if truth.size == 0 or truth.shape != pred.shape:
        raise ValueError("y_true and y_pred must be non-empty arrays of equal length")
    if not np.isfinite(truth).all() or not np.isfinite(pred).all():
        raise ValueError("Inputs must contain only finite values")
    return truth, pred


def regression_metrics(y_true, y_pred):
    """Return common regression metrics; all error metrics are non-negative."""
    truth, pred = _finite_pair(y_true, y_pred)
    mse = mean_squared_error(truth, pred)
    return {
        "mae": float(mean_absolute_error(truth, pred)),
        "rmse": float(np.sqrt(mse)),
        "median_absolute_error": float(median_absolute_error(truth, pred)),
        "r2": float(r2_score(truth, pred)),
        "mean_error": float(np.mean(pred - truth)),
    }


def _binary_inputs(y_true, y_probability):
    truth = np.asarray(y_true).reshape(-1)
    probability = np.asarray(y_probability, dtype=float).reshape(-1)
    if truth.size == 0 or truth.shape != probability.shape:
        raise ValueError("y_true and y_probability must be non-empty arrays of equal length")
    if not np.isin(truth, [0, 1]).all():
        raise ValueError("Binary classification labels must be encoded as 0 and 1")
    if not np.isfinite(probability).all():
        raise ValueError("Probabilities must be finite")
    if np.any((probability < 0) | (probability > 1)):
        raise ValueError("Probabilities must lie between 0 and 1")
    return truth.astype(int), probability


def classification_metrics(y_true, y_probability, threshold=0.5):
    """Compute binary metrics at a threshold plus threshold-independent ranking scores."""
    truth, probability = _binary_inputs(y_true, y_probability)
    if not np.isfinite(threshold) or not 0 <= threshold <= 1:
        raise ValueError("threshold must lie between 0 and 1")
    predicted = (probability >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(truth, predicted, labels=[0, 1]).ravel()
    specificity = tn / (tn + fp) if (tn + fp) else np.nan
    has_both_classes = np.unique(truth).size == 2
    return {
        "threshold": float(threshold),
        "n": int(truth.size),
        "positive_count": int(truth.sum()),
        "tp": int(tp),
        "fp": int(fp),
        "tn": int(tn),
        "fn": int(fn),
        "accuracy": float(accuracy_score(truth, predicted)),
        "balanced_accuracy": float(balanced_accuracy_score(truth, predicted)) if has_both_classes else np.nan,
        "precision": float(precision_score(truth, predicted, zero_division=0)),
        "recall": float(recall_score(truth, predicted, zero_division=0)),
        "specificity": float(specificity),
        "f1": float(f1_score(truth, predicted, zero_division=0)),
        "roc_auc": float(roc_auc_score(truth, probability)) if has_both_classes else np.nan,
        "average_precision": float(average_precision_score(truth, probability)) if has_both_classes else np.nan,
        "brier_score": float(brier_score_loss(truth, probability)),
        "log_loss": float(log_loss(truth, probability, labels=[0, 1])),
    }


def calibration_table(y_true, y_probability, n_bins=10):
    """Return equal-width reliability bins with counts, confidence and observed rate."""
    truth, probability = _binary_inputs(y_true, y_probability)
    if not isinstance(n_bins, int) or n_bins < 2:
        raise ValueError("n_bins must be an integer of at least 2")
    edges = np.linspace(0.0, 1.0, n_bins + 1)
    bin_index = np.minimum(np.digitize(probability, edges[1:-1], right=False), n_bins - 1)
    rows = []
    for index in range(n_bins):
        mask = bin_index == index
        rows.append({
            "bin": index,
            "lower": float(edges[index]),
            "upper": float(edges[index + 1]),
            "n": int(mask.sum()),
            "mean_predicted": float(probability[mask].mean()) if mask.any() else np.nan,
            "observed_fraction": float(truth[mask].mean()) if mask.any() else np.nan,
        })
    return rows


def calibration_metrics(y_true, y_probability, n_bins=10):
    """Return proper scores and a clearly labelled binned expected calibration gap."""
    truth, probability = _binary_inputs(y_true, y_probability)
    table = calibration_table(truth, probability, n_bins=n_bins)
    gaps = [
        row["n"] / truth.size * abs(row["mean_predicted"] - row["observed_fraction"])
        for row in table
        if row["n"] > 0
    ]
    return {
        "brier_score": float(brier_score_loss(truth, probability)),
        "log_loss": float(log_loss(truth, probability, labels=[0, 1])),
        "expected_calibration_error": float(sum(gaps)),
    }
