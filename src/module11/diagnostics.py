"""Numerical gradient checks and optimisation result summaries."""

from collections.abc import Callable

import numpy as np
from numpy.typing import NDArray

from module11.results import OptimizationResult, as_float_vector

FloatArray = NDArray[np.float64]
Objective = Callable[[FloatArray], float]
Gradient = Callable[[FloatArray], FloatArray]


def finite_difference_gradient(
    objective: Objective, point: object, step: float = 1e-6
) -> FloatArray:
    """Estimate a gradient using central finite differences."""
    x = as_float_vector(point, "point")
    if not np.isfinite(step) or step <= 0:
        raise ValueError("step must be finite and positive")
    result = np.empty_like(x)
    for index in range(x.size):
        plus = x.copy()
        minus = x.copy()
        plus[index] += step
        minus[index] -= step
        forward = float(objective(plus))
        backward = float(objective(minus))
        if not np.isfinite(forward) or not np.isfinite(backward):
            raise FloatingPointError("objective returned a non-finite value")
        result[index] = (forward - backward) / (2.0 * step)
    return result


def gradient_check(
    objective: Objective,
    analytical_gradient: Gradient,
    point: object,
    step: float = 1e-6,
) -> float:
    """Return relative error between analytical and central-difference gradients."""
    x = as_float_vector(point, "point")
    analytical = np.asarray(analytical_gradient(x), dtype=float)
    numerical = finite_difference_gradient(objective, x, step=step)
    if analytical.shape != numerical.shape or not np.isfinite(analytical).all():
        raise ValueError("analytical gradient must be finite and match point shape")
    denominator = max(1.0, float(np.linalg.norm(analytical)), float(np.linalg.norm(numerical)))
    return float(np.linalg.norm(analytical - numerical) / denominator)


def convergence_summary(result: OptimizationResult) -> dict[str, float | int | bool | str]:
    """Summarise objective progress and recorded gradient norms."""
    if result.history.size == 0:
        raise ValueError("result history must not be empty")
    initial = float(result.history[0])
    final = float(result.history[-1])
    return {
        "initial_objective": initial,
        "final_objective": final,
        "absolute_improvement": initial - final,
        "n_iter": result.n_iter,
        "final_gradient_norm": (
            float(result.gradient_norms[-1]) if result.gradient_norms.size else float("nan")
        ),
        "success": result.success,
        "message": result.message,
    }
