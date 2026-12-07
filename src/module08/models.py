"""Reusable clustering and anomaly detector configurations."""

from __future__ import annotations

import numpy as np
from sklearn.base import clone
from sklearn.cluster import AgglomerativeClustering, DBSCAN, KMeans
from sklearn.ensemble import IsolationForest
from sklearn.mixture import GaussianMixture
from sklearn.neighbors import LocalOutlierFactor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def _numeric_matrix(X):
    values = np.asarray(X, dtype=float)
    if values.ndim != 2 or values.shape[0] < 3 or values.shape[1] < 1:
        raise ValueError("X must be a 2D numeric matrix with at least 3 rows and 1 feature")
    if not np.isfinite(values).all():
        raise ValueError("X must contain only finite numeric values")
    return values


def build_clusterers(
    n_clusters=4,
    dbscan_eps=0.8,
    min_samples=8,
    random_state=42,
):
    """Return scaled K-means, Ward, DBSCAN and Gaussian-mixture pipelines."""
    if not isinstance(n_clusters, int) or n_clusters < 2:
        raise ValueError("n_clusters must be an integer of at least 2")
    if not np.isfinite(dbscan_eps) or dbscan_eps <= 0:
        raise ValueError("dbscan_eps must be positive and finite")
    if not isinstance(min_samples, int) or min_samples < 2:
        raise ValueError("min_samples must be an integer of at least 2")
    return {
        "kmeans": make_pipeline(
            StandardScaler(),
            KMeans(n_clusters=n_clusters, n_init=10, random_state=random_state),
        ),
        "agglomerative_ward": make_pipeline(
            StandardScaler(),
            AgglomerativeClustering(n_clusters=n_clusters, linkage="ward"),
        ),
        "dbscan": make_pipeline(
            StandardScaler(),
            DBSCAN(eps=dbscan_eps, min_samples=min_samples),
        ),
        "gaussian_mixture": make_pipeline(
            StandardScaler(),
            GaussianMixture(
                n_components=n_clusters,
                covariance_type="full",
                n_init=3,
                random_state=random_state,
            ),
        ),
    }


def fit_clusterers(X, estimators=None):
    """Fit named cluster pipelines and return fitted estimators and hard labels."""
    values = _numeric_matrix(X)
    candidates = build_clusterers() if estimators is None else estimators
    results = {}
    for name, candidate in candidates.items():
        fitted = clone(candidate)
        fitted.fit(values)
        clusterer = fitted.steps[-1][1]
        scaled = fitted.steps[0][1].transform(values)
        labels = getattr(clusterer, "labels_", None)
        if labels is None:
            labels = clusterer.predict(scaled)
        results[name] = {
            "estimator": fitted,
            "labels": np.asarray(labels, dtype=int),
        }
    return results


def build_anomaly_detectors(contamination=0.04, random_state=42):
    """Return Isolation Forest and Local Outlier Factor configurations."""
    if not np.isfinite(contamination) or not 0 < contamination <= 0.5:
        raise ValueError("contamination must be in (0, 0.5]")
    return {
        "isolation_forest": IsolationForest(
            n_estimators=200,
            contamination=contamination,
            random_state=random_state,
        ),
        "local_outlier_factor": LocalOutlierFactor(
            n_neighbors=20,
            contamination=contamination,
        ),
    }


def fit_anomaly_detectors(X, detectors=None):
    """Scale features, fit outlier detectors and return labels (-1 anomaly, 1 inlier)."""
    values = _numeric_matrix(X)
    scaler = StandardScaler()
    scaled = scaler.fit_transform(values)
    candidates = build_anomaly_detectors() if detectors is None else detectors
    results = {}
    for name, candidate in candidates.items():
        fitted = clone(candidate)
        labels = fitted.fit_predict(scaled)
        results[name] = {
            "estimator": fitted,
            "labels": np.asarray(labels, dtype=int),
        }
    return {"scaler": scaler, "detectors": results}
