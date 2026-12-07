"""Internal/external clustering metrics and stability diagnostics."""

from __future__ import annotations

from itertools import combinations

import numpy as np
import pandas as pd
from sklearn.metrics import (
    adjusted_rand_score,
    calinski_harabasz_score,
    confusion_matrix,
    davies_bouldin_score,
    normalized_mutual_info_score,
    silhouette_score,
)


def _inputs(X, labels):
    values = np.asarray(X, dtype=float)
    predicted = np.asarray(labels).reshape(-1)
    if values.ndim != 2 or values.shape[0] != predicted.size or values.shape[0] == 0:
        raise ValueError("X must be 2D and have the same non-zero number of rows as labels")
    if not np.isfinite(values).all():
        raise ValueError("X must contain only finite values")
    if pd.isna(predicted).any():
        raise ValueError("labels must not contain missing values")
    return values, predicted


def cluster_validation_metrics(X, labels, reference_labels=None):
    """Return internal metrics and optional external agreement measures.

    DBSCAN noise label -1 is excluded from internal geometric scores but remains
    included in the reported noise rate and external comparison.
    """
    values, predicted = _inputs(X, labels)
    n = len(predicted)
    noise_mask = predicted == -1
    valid = ~noise_mask
    valid_labels = predicted[valid]
    unique_clusters = np.unique(valid_labels)
    n_clusters = len(unique_clusters)
    n_valid = int(valid.sum())
    result = {
        "n_samples": int(n),
        "n_clusters": int(n_clusters),
        "n_noise": int(noise_mask.sum()),
        "noise_fraction": float(noise_mask.mean()),
        "silhouette": np.nan,
        "calinski_harabasz": np.nan,
        "davies_bouldin": np.nan,
    }
    if n_clusters >= 2 and n_valid > n_clusters:
        valid_X = values[valid]
        result["silhouette"] = float(silhouette_score(valid_X, valid_labels))
        result["calinski_harabasz"] = float(calinski_harabasz_score(valid_X, valid_labels))
        result["davies_bouldin"] = float(davies_bouldin_score(valid_X, valid_labels))
    if reference_labels is not None:
        reference = np.asarray(reference_labels).reshape(-1)
        if reference.size != n:
            raise ValueError("reference_labels must have the same length as labels")
        if pd.isna(reference).any():
            raise ValueError("reference_labels must not contain missing values")
        result["adjusted_rand"] = float(adjusted_rand_score(reference, predicted))
        result["normalized_mutual_info"] = float(normalized_mutual_info_score(reference, predicted))
    return result


def cluster_size_summary(labels):
    """Return cluster counts and sample proportions, including DBSCAN noise."""
    predicted = np.asarray(labels).reshape(-1)
    if predicted.size == 0 or pd.isna(predicted).any():
        raise ValueError("labels must be non-empty and contain no missing values")
    counts = pd.Series(predicted).value_counts(sort=False).sort_index()
    rows = []
    for label, count in counts.items():
        rows.append({
            "cluster": int(label) if isinstance(label, (int, np.integer)) else str(label),
            "n": int(count),
            "fraction": float(count / len(predicted)),
            "is_noise": bool(label == -1),
        })
    return pd.DataFrame(rows)


def cluster_stability(label_runs):
    """Compare partitions across runs using pairwise ARI, invariant to label numbering."""
    runs = [np.asarray(labels).reshape(-1) for labels in label_runs]
    if len(runs) < 2:
        raise ValueError("At least two clustering runs are required")
    if any(run.size == 0 for run in runs):
        raise ValueError("Clustering runs must be non-empty")
    if len({run.size for run in runs}) != 1:
        raise ValueError("All clustering runs must contain the same observations")
    scores = [
        float(adjusted_rand_score(runs[i], runs[j]))
        for i, j in combinations(range(len(runs)), 2)
    ]
    return {
        "n_runs": int(len(runs)),
        "n_comparisons": int(len(scores)),
        "mean_pairwise_ari": float(np.mean(scores)),
        "min_pairwise_ari": float(np.min(scores)),
        "max_pairwise_ari": float(np.max(scores)),
        "pairwise_ari": scores,
    }


def anomaly_detection_metrics(y_true_anomaly, detector_labels):
    """Compare 0/1 truth with detector labels where -1 indicates an anomaly."""
    truth = np.asarray(y_true_anomaly).reshape(-1)
    predicted = np.asarray(detector_labels).reshape(-1)
    if truth.size == 0 or truth.shape != predicted.shape:
        raise ValueError("Inputs must be non-empty arrays of equal length")
    if not np.isin(truth, [0, 1, False, True]).all():
        raise ValueError("y_true_anomaly must contain only 0/1 or boolean values")
    if not np.isin(predicted, [-1, 1]).all():
        raise ValueError("detector_labels must use -1 for anomaly and 1 for inlier")
    truth = truth.astype(int)
    flagged = (predicted == -1).astype(int)
    tn, fp, fn, tp = (int(v) for v in confusion_matrix(truth, flagged, labels=[0, 1]).ravel())
    return {
        "n": int(truth.size),
        "tp": tp,
        "fp": fp,
        "tn": tn,
        "fn": fn,
        "precision": float(tp / (tp + fp)) if tp + fp else 0.0,
        "recall": float(tp / (tp + fn)) if tp + fn else 0.0,
        "specificity": float(tn / (tn + fp)) if tn + fp else np.nan,
        "flagged_fraction": float(flagged.mean()),
    }
