"""Deterministic synthetic images for computer-vision exercises."""
from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]
IntArray = NDArray[np.int64]


def make_bar_images(
    n_samples: int = 240, *, image_size: int = 16, noise: float = 0.04, random_state: int = 15
) -> tuple[FloatArray, IntArray]:
    """Create grayscale images of vertical or horizontal bars (labels 0 and 1).

    This controlled synthetic dataset is for learning image pipelines only. It is
    not a proxy for satellite imagery, people, buildings or real field conditions.
    """
    if isinstance(n_samples, bool) or not isinstance(n_samples, int) or n_samples < 20:
        raise ValueError("n_samples must be an integer of at least 20")
    if isinstance(image_size, bool) or not isinstance(image_size, int) or image_size < 8:
        raise ValueError("image_size must be an integer of at least 8")
    if not np.isfinite(noise) or noise < 0:
        raise ValueError("noise must be finite and non-negative")
    rng = np.random.default_rng(random_state)
    images = np.zeros((n_samples, image_size, image_size, 1), dtype=float)
    labels = np.arange(n_samples, dtype=np.int64) % 2
    for index, label in enumerate(labels):
        offset = int(rng.integers(-1, 2))
        start = max(1, image_size // 2 - 1 + offset)
        end = min(image_size - 1, start + 2)
        if label == 0:
            images[index, :, start:end, 0] = 1.0
        else:
            images[index, start:end, :, 0] = 1.0
    images += rng.normal(0.0, noise, images.shape)
    return np.clip(images, 0.0, 1.0), labels
