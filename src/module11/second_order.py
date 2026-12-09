"""Second-order optimisation calculations for small teaching problems."""

from collections.abc import Callable

import numpy as np
from numpy.typing import NDArray

from module11.results import as_float_vector, validate_nonnegative_float

FloatArray = NDArray[np.float64]
Gradient = Callable[[FloatArray], FloatArray]
Hessian = Callable[[FloatArray], FloatArray]
Objective = Callable[[FloatArray], float]


def newton_direction(
    gradient: object, hessian: object, point: object, damping: float = 0.0
) -> FloatArray:
    """Solve (H + damping * I) p = -g for a Newton-like direction.

    Damping can improve numerical solvability, but a positive damping value
    alone does not guarantee a descent direction for an indefinite Hessian.
    """
    x = as_float_vector(point, "point")
    grad = np.asarray(gradient, dtype=float)
    hess = np.asarray(hessian, dtype=float)
    validate_nonnegative_float(damping, "damping")
    if grad.shape != x.shape or not np.isfinite(grad).all():
        raise ValueError("gradient must be finite and match point shape")
    if hess.shape != (x.size, x.size) or not np.isfinite(hess).all():
        raise ValueError("hessian must be a finite square matrix matching point shape")
    if not np.allclose(hess, hess.T, atol=1e-10):
        raise ValueError("hessian must be symmetric")
    system = hess + damping * np.eye(x.size)
    try:
        return np.asarray(np.linalg.solve(system, -grad), dtype=float)
    except np.linalg.LinAlgError as exc:
        raise ValueError("damped Hessian system is singular; increase damping or change method") from exc


def newton_step(
    objective: Objective,
    gradient: Gradient,
    hessian: Hessian,
    point: object,
    step_size: float = 1.0,
    damping: float = 0.0,
) -> tuple[FloatArray, float, FloatArray]:
    """Return the next point, objective value and Newton direction."""
    x = as_float_vector(point, "point")
    if not np.isfinite(step_size) or not 0 < step_size <= 1:
        raise ValueError("step_size must be finite and in the interval (0, 1]")
    grad = np.asarray(gradient(x), dtype=float)
    hess = np.asarray(hessian(x), dtype=float)
    direction = newton_direction(grad, hess, x, damping=damping)
    candidate = x + step_size * direction
    value = float(objective(candidate))
    if not np.isfinite(value):
        raise FloatingPointError("objective returned a non-finite value")
    return candidate, value, direction
