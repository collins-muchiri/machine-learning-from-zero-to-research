"""Small benchmark objectives with analytical derivatives."""

import numpy as np
from numpy.typing import NDArray

from module11.results import as_float_vector

FloatArray = NDArray[np.float64]


def _validate_quadratic(
    matrix: object, center: object, point: object
) -> tuple[FloatArray, FloatArray, FloatArray]:
    x = as_float_vector(point, "point")
    q = np.asarray(matrix, dtype=float)
    c = as_float_vector(center, "center")
    if q.shape != (x.size, x.size):
        raise ValueError("matrix must be square and match the point dimension")
    if c.shape != x.shape:
        raise ValueError("center must have the same shape as point")
    if not np.isfinite(q).all() or not np.allclose(q, q.T, atol=1e-12):
        raise ValueError("matrix must be finite and symmetric")
    return x, q, c


def quadratic_objective(point: object, matrix: object, center: object) -> float:
    """Evaluate 0.5 * (x-center).T @ matrix @ (x-center).

    The matrix must be finite and symmetric. For a convex benchmark it should
    also be positive definite; this function does not silently alter it.
    """
    x, q, c = _validate_quadratic(matrix, center, point)
    difference = x - c
    return float(0.5 * difference @ q @ difference)


def quadratic_gradient(point: object, matrix: object, center: object) -> FloatArray:
    """Return the gradient of a symmetric quadratic objective."""
    x, q, c = _validate_quadratic(matrix, center, point)
    return np.asarray(q @ (x - c), dtype=float)


def rosenbrock_objective(point: object) -> float:
    """Evaluate the two-dimensional Rosenbrock benchmark function."""
    x = as_float_vector(point, "point")
    if x.size != 2:
        raise ValueError("Rosenbrock objective requires exactly two parameters")
    first, second = x
    return float(100.0 * (second - first**2) ** 2 + (1.0 - first) ** 2)


def rosenbrock_gradient(point: object) -> FloatArray:
    """Return the analytical gradient of the two-dimensional Rosenbrock function."""
    x = as_float_vector(point, "point")
    if x.size != 2:
        raise ValueError("Rosenbrock gradient requires exactly two parameters")
    first, second = x
    dx = -400.0 * first * (second - first**2) - 2.0 * (1.0 - first)
    dy = 200.0 * (second - first**2)
    return np.array([dx, dy], dtype=float)
