"""Proximal operators and proximal-gradient teaching implementations."""

from collections.abc import Callable

import numpy as np
from numpy.typing import NDArray

from module11.results import (
    OptimizationResult,
    as_float_vector,
    validate_nonnegative_float,
    validate_positive_int,
)

FloatArray = NDArray[np.float64]
Objective = Callable[[FloatArray], float]
Gradient = Callable[[FloatArray], FloatArray]


def soft_threshold(values: object, threshold: float) -> FloatArray:
    """Apply the element-wise proximal operator for threshold times the L1 norm."""
    array = np.asarray(values, dtype=float)
    if not np.isfinite(array).all():
        raise ValueError("values must be finite")
    validate_nonnegative_float(threshold, "threshold")
    return np.asarray(np.sign(array) * np.maximum(np.abs(array) - threshold, 0.0), dtype=float)


def proximal_gradient_descent(
    smooth_objective: Objective,
    smooth_gradient: Gradient,
    initial: object,
    learning_rate: float,
    l1_strength: float,
    max_iter: int = 1000,
    tolerance: float = 1e-8,
) -> OptimizationResult:
    """Minimise smooth_objective(x) + l1_strength * ||x||_1.

    The caller supplies only the smooth objective and its gradient. The
    non-smooth L1 part is handled by the soft-thresholding proximal step.
    """
    x = as_float_vector(initial, "initial")
    if not np.isfinite(learning_rate) or learning_rate <= 0:
        raise ValueError("learning_rate must be finite and positive")
    validate_nonnegative_float(l1_strength, "l1_strength")
    validate_positive_int(max_iter, "max_iter")
    validate_nonnegative_float(tolerance, "tolerance")

    def composite_value(point: FloatArray) -> float:
        value = float(smooth_objective(point)) + l1_strength * float(np.sum(np.abs(point)))
        if not np.isfinite(value):
            raise FloatingPointError("composite objective returned a non-finite value")
        return value

    history = [composite_value(x)]
    norms: list[float] = []
    updates = 0
    success = False
    message = "maximum iterations reached"

    for _ in range(max_iter):
        grad = np.asarray(smooth_gradient(x), dtype=float)
        if grad.shape != x.shape or not np.isfinite(grad).all():
            raise ValueError("smooth gradient must be finite and match parameter shape")
        candidate = soft_threshold(x - learning_rate * grad, learning_rate * l1_strength)
        mapping_norm = float(np.linalg.norm((x - candidate) / learning_rate))
        norms.append(mapping_norm)
        x = candidate
        history.append(composite_value(x))
        updates += 1
        if mapping_norm <= tolerance:
            success = True
            message = "proximal gradient mapping reached tolerance"
            break

    return OptimizationResult(
        x=x,
        fun=history[-1],
        n_iter=updates,
        success=success,
        message=message,
        history=np.asarray(history, dtype=float),
        gradient_norms=np.asarray(norms, dtype=float),
    )
