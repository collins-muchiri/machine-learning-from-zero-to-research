"""Lightweight sample-distribution comparisons for synthetic numeric data."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray


def _sample_matrix(values: ArrayLike, name: str) -> NDArray[np.float64]:
    samples = np.asarray(values, dtype=float)
    if samples.ndim == 1:
        samples = samples.reshape(-1, 1)
    if samples.ndim != 2 or samples.shape[0] < 2 or samples.shape[1] < 1:
        raise ValueError(f"{name} must contain at least two samples and one feature")
    if np.any(~np.isfinite(samples)):
        raise ValueError(f"{name} must contain only finite values")
    return samples


def _squared_distances(
    left: NDArray[np.float64], right: NDArray[np.float64]
) -> NDArray[np.float64]:
    distances = np.sum(np.square(left[:, None, :] - right[None, :, :]), axis=2)
    return np.maximum(distances, 0.0)


def rbf_mmd_squared(
    real: ArrayLike, generated: ArrayLike, bandwidth: float | None = None
) -> float:
    """Biased squared MMD using a radial-basis-function kernel.

    Use the same feature scaling and bandwidth for comparisons. The statistic
    compares numeric sample distributions; it is not a measure of semantic
    correctness, privacy, fairness or operational usefulness.
    """
    x = _sample_matrix(real, "real")
    y = _sample_matrix(generated, "generated")
    if x.shape[1] != y.shape[1]:
        raise ValueError("real and generated samples must have equal feature dimensions")
    if bandwidth is None:
        combined = np.vstack([x, y])
        distances = _squared_distances(combined, combined)
        upper = distances[np.triu_indices(distances.shape[0], k=1)]
        positive = upper[upper > 0]
        bandwidth = float(np.sqrt(np.median(positive))) if positive.size else 1.0
    if bandwidth <= 0 or not np.isfinite(bandwidth):
        raise ValueError("bandwidth must be finite and positive")
    denominator = 2.0 * bandwidth**2
    k_xx = np.exp(-_squared_distances(x, x) / denominator)
    k_yy = np.exp(-_squared_distances(y, y) / denominator)
    k_xy = np.exp(-_squared_distances(x, y) / denominator)
    value = float(k_xx.mean() + k_yy.mean() - 2.0 * k_xy.mean())
    return max(value, 0.0)


def sliced_wasserstein_distance(
    real: ArrayLike,
    generated: ArrayLike,
    n_projections: int = 64,
    random_state: int | np.random.Generator | None = 0,
) -> float:
    """Approximate sliced 1-Wasserstein distance over random unit directions."""
    x = _sample_matrix(real, "real")
    y = _sample_matrix(generated, "generated")
    if x.shape[1] != y.shape[1]:
        raise ValueError("real and generated samples must have equal feature dimensions")
    if n_projections < 1:
        raise ValueError("n_projections must be positive")
    rng = (
        random_state if isinstance(random_state, np.random.Generator)
        else np.random.default_rng(random_state)
    )
    directions = rng.normal(size=(n_projections, x.shape[1]))
    norms = np.linalg.norm(directions, axis=1, keepdims=True)
    directions = directions / np.maximum(norms, np.finfo(float).eps)
    quantiles = np.linspace(0.0, 1.0, max(x.shape[0], y.shape[0]))
    projected_x = x @ directions.T
    projected_y = y @ directions.T
    distances = []
    for projection in range(n_projections):
        q_x = np.quantile(projected_x[:, projection], quantiles)
        q_y = np.quantile(projected_y[:, projection], quantiles)
        distances.append(float(np.mean(np.abs(q_x - q_y))))
    return float(np.mean(distances))
