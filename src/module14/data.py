"""Deterministic synthetic data for neural-network exercises."""
from __future__ import annotations
import numpy as np
from numpy.typing import NDArray
FloatArray = NDArray[np.float64]
IntArray = NDArray[np.int64]

def make_xor_classification(n_samples: int = 1000, *, noise: float = 0.08, random_state: int = 14) -> tuple[FloatArray, IntArray]:
    """Return a noisy two-feature XOR dataset with approximately balanced classes."""
    if isinstance(n_samples, bool) or not isinstance(n_samples, int) or n_samples < 20:
        raise ValueError("n_samples must be an integer of at least 20")
    if not np.isfinite(noise) or noise < 0:
        raise ValueError("noise must be finite and non-negative")
    rng = np.random.default_rng(random_state)
    X = rng.uniform(-1.0, 1.0, size=(n_samples, 2))
    y = ((X[:, 0] * X[:, 1] + rng.normal(0.0, noise, n_samples)) > 0).astype(np.int64)
    return X.astype(float), y
