"""Input validation shared by Module 13 estimators."""
from __future__ import annotations
import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]

def as_vector(values: object, name: str, *, binary: bool = False) -> FloatArray:
    """Convert values to a finite, non-empty one-dimensional float array."""
    try:
        result = np.asarray(values, dtype=float)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name} must be numeric") from exc
    if result.ndim != 1 or result.size == 0:
        raise ValueError(f"{name} must be a non-empty one-dimensional array")
    if not np.isfinite(result).all():
        raise ValueError(f"{name} must contain only finite values")
    if binary and not np.isin(result, [0.0, 1.0]).all():
        raise ValueError(f"{name} must contain only 0 and 1")
    return np.array(result, dtype=float, copy=True)

def as_matrix(values: object, name: str = "X") -> FloatArray:
    """Convert a covariate matrix to a finite two-dimensional float array."""
    try:
        result = np.asarray(values, dtype=float)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name} must be numeric") from exc
    if result.ndim != 2 or result.shape[0] == 0 or result.shape[1] == 0:
        raise ValueError(f"{name} must be a non-empty two-dimensional matrix")
    if not np.isfinite(result).all():
        raise ValueError(f"{name} must contain only finite values")
    return np.array(result, dtype=float, copy=True)

def validate_same_length(**arrays: FloatArray) -> None:
    """Raise when one-dimensional inputs do not have equal sample counts."""
    lengths = {name: values.shape[0] for name, values in arrays.items()}
    if len(set(lengths.values())) != 1:
        raise ValueError(f"inputs must have the same number of rows: {lengths}")
