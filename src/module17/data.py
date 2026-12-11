"""Small, deterministic synthetic distributions for teaching experiments."""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray


def sample_two_component_mixture(
    n_samples: int = 500,
    separation: float = 3.0,
    noise_scale: float = 0.35,
    random_state: int | np.random.Generator | None = 0,
) -> NDArray[np.float64]:
    """Sample a two-component 2D Gaussian mixture with equal component weights."""
    if n_samples < 2:
        raise ValueError("n_samples must be at least two")
    if separation <= 0 or not np.isfinite(separation):
        raise ValueError("separation must be finite and positive")
    if noise_scale <= 0 or not np.isfinite(noise_scale):
        raise ValueError("noise_scale must be finite and positive")
    rng = (
        random_state if isinstance(random_state, np.random.Generator)
        else np.random.default_rng(random_state)
    )
    component = rng.integers(0, 2, size=n_samples)
    centers = np.asarray([[-separation / 2.0, 0.0], [separation / 2.0, 0.0]])
    return centers[component] + rng.normal(0.0, noise_scale, size=(n_samples, 2))
