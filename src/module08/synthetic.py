"""Deterministic synthetic datasets for unsupervised learning lessons."""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.datasets import make_moons


_PROFILE_NAMES = np.array([
    "high_volume_complex",
    "remote_follow_up",
    "routine_local",
    "high_workload_low_completion",
])


def make_service_profiles(n_samples=1200, contamination=0.04, random_state=42):
    """Create overlapping synthetic profiles plus injected anomalies.

    The reference profile and anomaly flag are assessment metadata only. They
    must not be included in the feature matrix used to fit unsupervised models.
    """
    if not isinstance(n_samples, int) or n_samples < 100:
        raise ValueError("n_samples must be an integer of at least 100")
    if not np.isfinite(contamination) or not 0 <= contamination < 0.25:
        raise ValueError("contamination must be in [0, 0.25)")
    rng = np.random.default_rng(random_state)
    centres = np.array([
        [1.3, 0.8, 0.4, -0.4, 1.0, -0.8],
        [-0.5, 0.5, 1.8, 0.5, 0.2, 0.2],
        [-1.2, -0.8, -0.8, 1.0, -1.0, 0.9],
        [0.2, 1.5, 0.3, 0.3, 1.4, -1.2],
    ])
    probabilities = np.array([0.28, 0.25, 0.27, 0.20])
    reference = rng.choice(len(centres), size=n_samples, p=probabilities)
    latent = centres[reference] + rng.normal(0, 0.48, size=(n_samples, centres.shape[1]))

    anomaly_count = int(round(n_samples * contamination))
    anomaly_indices = rng.choice(n_samples, size=anomaly_count, replace=False)
    latent[anomaly_indices] = rng.uniform(-4.0, 4.0, size=(anomaly_count, centres.shape[1]))

    features = pd.DataFrame({
        "monthly_requests": np.maximum(0, 280 + latent[:, 0] * 150),
        "case_complexity_score": np.clip(2.5 + latent[:, 1] * 0.9, 0, 5),
        "travel_distance_km": np.maximum(0.1, 10 + latent[:, 2] * 6),
        "follow_up_rate": np.clip(0.55 + latent[:, 3] * 0.19, 0.01, 0.99),
        "site_workload_index": np.clip(0.55 + latent[:, 4] * 0.18, 0.01, 1.0),
        "completion_rate": np.clip(0.72 + latent[:, 5] * 0.14, 0.01, 0.99),
    })
    result = features.copy()
    result.insert(0, "record_id", [f"SITE-{i:05d}" for i in range(n_samples)])
    result["reference_profile"] = _PROFILE_NAMES[reference]
    result["is_synthetic_anomaly"] = False
    result.loc[anomaly_indices, "is_synthetic_anomaly"] = True
    return result


def make_two_moons(n_samples=800, noise=0.06, random_state=43):
    """Create a two-moons geometry benchmark for shape-assumption lessons."""
    if not isinstance(n_samples, int) or n_samples < 100:
        raise ValueError("n_samples must be an integer of at least 100")
    if not np.isfinite(noise) or noise < 0:
        raise ValueError("noise must be a non-negative finite value")
    X, labels = make_moons(
        n_samples=n_samples,
        noise=noise,
        random_state=random_state,
    )
    return pd.DataFrame({
        "x1": X[:, 0],
        "x2": X[:, 1],
        "reference_shape": labels,
    })
