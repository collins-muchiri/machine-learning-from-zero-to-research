"""Bootstrap uncertainty and subgroup diagnostics."""

from __future__ import annotations

import numpy as np
import pandas as pd

from .metrics import classification_metrics


def _bootstrap_values(
    y_true,
    metric,
    n_bootstrap,
    confidence_level,
    random_state,
):
    if not isinstance(n_bootstrap, int) or n_bootstrap < 100:
        raise ValueError("n_bootstrap must be an integer of at least 100")
    if not 0 < confidence_level < 1:
        raise ValueError("confidence_level must lie strictly between 0 and 1")
    rng = np.random.default_rng(random_state)
    scores = []
    for _ in range(n_bootstrap):
        indices = rng.integers(0, len(y_true), size=len(y_true))
        try:
            score = float(metric(indices))
        except (ValueError, ZeroDivisionError):
            continue
        if np.isfinite(score):
            scores.append(score)
    if len(scores) < max(50, int(0.5 * n_bootstrap)):
        raise ValueError("Too few valid bootstrap replicates; check sample size and metric")
    alpha = 1.0 - confidence_level
    lower, upper = np.quantile(scores, [alpha / 2, 1 - alpha / 2])
    return float(lower), float(upper), len(scores)


def bootstrap_metric_interval(
    y_true,
    predictions,
    metric,
    n_bootstrap=1000,
    confidence_level=0.95,
    random_state=42,
):
    """Percentile bootstrap interval for a metric computed on paired observations."""
    truth = np.asarray(y_true).reshape(-1)
    pred = np.asarray(predictions).reshape(-1)
    if truth.size == 0 or truth.shape != pred.shape:
        raise ValueError("y_true and predictions must be non-empty arrays of equal length")
    point = float(metric(truth, pred))
    if not np.isfinite(point):
        raise ValueError("metric returned a non-finite point estimate")
    lower, upper, valid = _bootstrap_values(
        truth,
        lambda indices: metric(truth[indices], pred[indices]),
        n_bootstrap,
        confidence_level,
        random_state,
    )
    return {
        "estimate": point,
        "lower": lower,
        "upper": upper,
        "confidence_level": float(confidence_level),
        "valid_replicates": int(valid),
        "requested_replicates": int(n_bootstrap),
    }


def bootstrap_metric_difference(
    y_true,
    predictions_a,
    predictions_b,
    metric,
    n_bootstrap=1000,
    confidence_level=0.95,
    random_state=42,
):
    """Paired bootstrap interval for metric(B) minus metric(A) on the same cases."""
    truth = np.asarray(y_true).reshape(-1)
    pred_a = np.asarray(predictions_a).reshape(-1)
    pred_b = np.asarray(predictions_b).reshape(-1)
    if truth.size == 0 or not (truth.shape == pred_a.shape == pred_b.shape):
        raise ValueError("All arrays must be non-empty and have equal length")
    point = float(metric(truth, pred_b) - metric(truth, pred_a))
    if not np.isfinite(point):
        raise ValueError("Metric difference returned a non-finite point estimate")
    lower, upper, valid = _bootstrap_values(
        truth,
        lambda indices: metric(truth[indices], pred_b[indices])
        - metric(truth[indices], pred_a[indices]),
        n_bootstrap,
        confidence_level,
        random_state,
    )
    return {
        "difference_b_minus_a": point,
        "lower": lower,
        "upper": upper,
        "confidence_level": float(confidence_level),
        "valid_replicates": int(valid),
        "requested_replicates": int(n_bootstrap),
    }


def subgroup_classification_metrics(
    y_true,
    y_probability,
    subgroup,
    threshold=0.5,
    min_group_size=10,
):
    """Compute binary metrics by subgroup with counts; small groups remain visible."""
    truth = np.asarray(y_true).reshape(-1)
    probability = np.asarray(y_probability, dtype=float).reshape(-1)
    labels = np.asarray(subgroup)
    if truth.size == 0 or not (truth.shape == probability.shape == labels.shape):
        raise ValueError("y_true, y_probability and subgroup must be non-empty arrays of equal length")
    if not isinstance(min_group_size, int) or min_group_size < 1:
        raise ValueError("min_group_size must be a positive integer")
    rows = []
    for value in pd.unique(labels):
        mask = labels == value
        count = int(mask.sum())
        status = "below_minimum_group_size" if count < min_group_size else "reported"
        metrics = classification_metrics(truth[mask], probability[mask], threshold=threshold)
        rows.append({
            "subgroup": str(value),
            "n": count,
            "positive_count": int(np.sum(truth[mask])),
            "status": status,
            **{key: metrics[key] for key in [
                "accuracy", "precision", "recall", "specificity", "f1",
                "roc_auc", "average_precision", "brier_score",
            ]},
        })
    return pd.DataFrame(rows)
