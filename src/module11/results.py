"""Shared result structures and input validation for Module 11 utilities."""

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]


@dataclass(frozen=True)
class OptimizationResult:
    """Summary of an iterative optimisation run.

    Attributes:
        x: Final parameter vector.
        fun: Objective value at the final point.
        n_iter: Number of parameter updates completed.
        success: Whether the requested stopping condition was satisfied.
        message: Human-readable termination explanation.
        history: Objective values, including the initial value.
        gradient_norms: Gradient or gradient-mapping norms recorded during updates.
    """

    x: FloatArray
    fun: float
    n_iter: int
    success: bool
    message: str
    history: FloatArray
    gradient_norms: FloatArray


def as_float_vector(values: object, name: str = "values") -> FloatArray:
    """Return a finite one-dimensional float array or raise ValueError."""
    try:
        array = np.asarray(values, dtype=float)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name} must be numeric") from exc
    if array.ndim != 1 or array.size == 0:
        raise ValueError(f"{name} must be a non-empty one-dimensional array")
    if not np.isfinite(array).all():
        raise ValueError(f"{name} must contain only finite values")
    return np.array(array, dtype=float, copy=True)


def validate_positive_int(value: int, name: str) -> None:
    """Validate a positive integer while rejecting booleans."""
    if isinstance(value, bool) or not isinstance(value, (int, np.integer)) or value <= 0:
        raise ValueError(f"{name} must be a positive integer")


def validate_nonnegative_float(value: float, name: str) -> None:
    """Validate a finite non-negative scalar."""
    if not np.isfinite(value) or value < 0:
        raise ValueError(f"{name} must be finite and non-negative")
