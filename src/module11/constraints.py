"""Projection and feasibility helpers for constrained optimisation."""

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


def project_box(point: object, lower: object, upper: object) -> FloatArray:
    """Project a vector onto coordinate-wise lower and upper bounds."""
    x = as_float_vector(point, "point")
    lo = np.broadcast_to(np.asarray(lower, dtype=float), x.shape)
    hi = np.broadcast_to(np.asarray(upper, dtype=float), x.shape)
    if np.isnan(lo).any() or np.isnan(hi).any():
        raise ValueError("bounds must not contain NaN")
    if np.any(lo > hi):
        raise ValueError("every lower bound must be less than or equal to its upper bound")
    return np.asarray(np.clip(x, lo, hi), dtype=float)


def max_inequality_violation(values: object) -> float:
    """Return max(0, max(g(x))) for constraints expressed as g(x) <= 0."""
    constraints = np.asarray(values, dtype=float)
    if constraints.ndim != 1 or constraints.size == 0 or not np.isfinite(constraints).all():
        raise ValueError("inequality values must be a non-empty finite vector")
    return float(max(0.0, np.max(constraints)))


def feasibility_report(
    inequality_values: object,
    equality_values: object | None = None,
    tolerance: float = 1e-8,
) -> dict[str, float | bool]:
    """Summarise feasibility for g(x) <= 0 and h(x) = 0 constraints."""
    validate_nonnegative_float(tolerance, "tolerance")
    inequality = np.asarray(inequality_values, dtype=float)
    if inequality.ndim != 1 or not np.isfinite(inequality).all():
        raise ValueError("inequality values must be a finite vector")
    inequality_violation = float(max(0.0, np.max(inequality))) if inequality.size else 0.0
    if equality_values is None:
        equality_violation = 0.0
    else:
        equality = np.asarray(equality_values, dtype=float)
        if equality.ndim != 1 or not np.isfinite(equality).all():
            raise ValueError("equality values must be a finite vector")
        equality_violation = float(np.max(np.abs(equality))) if equality.size else 0.0
    return {
        "feasible": bool(
            inequality_violation <= tolerance and equality_violation <= tolerance
        ),
        "max_inequality_violation": inequality_violation,
        "max_equality_violation": equality_violation,
    }


def projected_gradient_descent(
    objective: Objective,
    gradient: Gradient,
    initial: object,
    lower: object,
    upper: object,
    learning_rate: float,
    max_iter: int = 1000,
    tolerance: float = 1e-8,
) -> OptimizationResult:
    """Minimise an objective over box bounds using projected gradient steps."""
    x = project_box(initial, lower, upper)
    if not np.isfinite(learning_rate) or learning_rate <= 0:
        raise ValueError("learning_rate must be finite and positive")
    validate_positive_int(max_iter, "max_iter")
    validate_nonnegative_float(tolerance, "tolerance")

    def value(point: FloatArray) -> float:
        result = float(objective(point))
        if not np.isfinite(result):
            raise FloatingPointError("objective returned a non-finite value")
        return result

    history = [value(x)]
    norms: list[float] = []
    updates = 0
    success = False
    message = "maximum iterations reached"

    for _ in range(max_iter):
        grad = np.asarray(gradient(x), dtype=float)
        if grad.shape != x.shape or not np.isfinite(grad).all():
            raise ValueError("gradient must be finite and match parameter shape")
        candidate = project_box(x - learning_rate * grad, lower, upper)
        mapping_norm = float(np.linalg.norm((x - candidate) / learning_rate))
        norms.append(mapping_norm)
        x = candidate
        history.append(value(x))
        updates += 1
        if mapping_norm <= tolerance:
            success = True
            message = "projected gradient mapping reached tolerance"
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
