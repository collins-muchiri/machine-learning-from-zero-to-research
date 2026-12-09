"""Pareto dominance and frontier utilities for minimisation objectives."""

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]


def dominates(first: object, second: object, tolerance: float = 0.0) -> bool:
    """Return whether first dominates second when all objectives are minimised."""
    a = np.asarray(first, dtype=float)
    b = np.asarray(second, dtype=float)
    if a.ndim != 1 or b.ndim != 1 or a.size == 0 or a.shape != b.shape:
        raise ValueError("objective vectors must be non-empty and have matching shapes")
    if not np.isfinite(a).all() or not np.isfinite(b).all():
        raise ValueError("objective vectors must be finite")
    if not np.isfinite(tolerance) or tolerance < 0:
        raise ValueError("tolerance must be finite and non-negative")
    no_worse = np.all(a <= b + tolerance)
    strictly_better = np.any(a < b - tolerance)
    return bool(no_worse and strictly_better)


def pareto_mask(objectives: object, tolerance: float = 0.0) -> NDArray[np.bool_]:
    """Return a Boolean mask for non-dominated rows of a minimisation matrix."""
    values = np.asarray(objectives, dtype=float)
    if values.ndim != 2 or values.shape[0] == 0 or values.shape[1] == 0:
        raise ValueError("objectives must be a non-empty two-dimensional matrix")
    if not np.isfinite(values).all():
        raise ValueError("objectives must be finite")
    if not np.isfinite(tolerance) or tolerance < 0:
        raise ValueError("tolerance must be finite and non-negative")

    keep = np.ones(values.shape[0], dtype=bool)
    for candidate in range(values.shape[0]):
        for challenger in range(values.shape[0]):
            if candidate == challenger:
                continue
            if dominates(values[challenger], values[candidate], tolerance=tolerance):
                keep[candidate] = False
                break
    return keep
