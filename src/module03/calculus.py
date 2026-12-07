"""Finite-difference calculus utilities for teaching and verification."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import numpy as np
from numpy.typing import ArrayLike, NDArray


def _scalar_value(function: Callable[[Any], Any], value: Any) -> float:
    """Evaluate a function and require one finite scalar result."""
    result = np.asarray(function(value), dtype=float)
    if result.size != 1:
        raise ValueError("function must return a scalar")
    scalar = float(result.reshape(-1)[0])
    if not np.isfinite(scalar):
        raise ValueError("function must return a finite value")
    return scalar


def derivative(
    function: Callable[[float], float],
    x: float,
    method: str = "central",
    step: float | None = None,
) -> float:
    """Approximate a scalar derivative with forward, backward or central differences."""
    x_value = float(x)
    if not np.isfinite(x_value):
        raise ValueError("x must be finite")
    if method not in {"forward", "backward", "central"}:
        raise ValueError("method must be 'forward', 'backward' or 'central'")
    h = float(step) if step is not None else np.finfo(float).eps ** (1 / 3) * max(1.0, abs(x_value))
    if not np.isfinite(h) or h <= 0:
        raise ValueError("step must be a positive finite number")
    centre = _scalar_value(function, x_value)
    if method == "forward":
        return (_scalar_value(function, x_value + h) - centre) / h
    if method == "backward":
        return (centre - _scalar_value(function, x_value - h)) / h
    return (
        _scalar_value(function, x_value + h)
        - _scalar_value(function, x_value - h)
    ) / (2.0 * h)


def partial_derivative(
    function: Callable[[NDArray[np.float64]], float],
    point: ArrayLike,
    index: int,
    step: float | None = None,
) -> float:
    """Approximate one partial derivative of a scalar function at a vector point."""
    vector = np.asarray(point, dtype=float)
    if vector.ndim != 1 or vector.size == 0 or not np.isfinite(vector).all():
        raise ValueError("point must be a non-empty finite one-dimensional array")
    if not isinstance(index, (int, np.integer)) or isinstance(index, bool):
        raise ValueError("index must be an integer")
    if index < 0 or index >= vector.size:
        raise ValueError("index is outside the point dimensions")
    h = float(step) if step is not None else np.finfo(float).eps ** (1 / 3) * max(1.0, abs(vector[index]))
    if not np.isfinite(h) or h <= 0:
        raise ValueError("step must be a positive finite number")
    offset = np.zeros_like(vector)
    offset[index] = h
    return (
        _scalar_value(function, vector + offset)
        - _scalar_value(function, vector - offset)
    ) / (2.0 * h)


def jacobian(
    function: Callable[[NDArray[np.float64]], ArrayLike],
    point: ArrayLike,
    step: float | None = None,
) -> NDArray[np.float64]:
    """Approximate the Jacobian. Shape is (number of outputs, number of inputs)."""
    vector = np.asarray(point, dtype=float)
    if vector.ndim != 1 or vector.size == 0 or not np.isfinite(vector).all():
        raise ValueError("point must be a non-empty finite one-dimensional array")
    base = np.asarray(function(vector), dtype=float)
    if base.ndim != 1 or base.size == 0 or not np.isfinite(base).all():
        raise ValueError("function must return a non-empty finite vector")
    result = np.empty((base.size, vector.size), dtype=float)
    for column in range(vector.size):
        h = float(step) if step is not None else np.finfo(float).eps ** (1 / 3) * max(1.0, abs(vector[column]))
        if not np.isfinite(h) or h <= 0:
            raise ValueError("step must be a positive finite number")
        offset = np.zeros_like(vector)
        offset[column] = h
        plus = np.asarray(function(vector + offset), dtype=float)
        minus = np.asarray(function(vector - offset), dtype=float)
        if plus.shape != base.shape or minus.shape != base.shape:
            raise ValueError("function output shape must remain constant")
        if not np.isfinite(plus).all() or not np.isfinite(minus).all():
            raise ValueError("function must return finite values")
        result[:, column] = (plus - minus) / (2.0 * h)
    return result


def hessian(
    function: Callable[[NDArray[np.float64]], float],
    point: ArrayLike,
    step: float | None = None,
) -> NDArray[np.float64]:
    """Approximate a scalar function's Hessian using central finite differences."""
    vector = np.asarray(point, dtype=float)
    if vector.ndim != 1 or vector.size == 0 or not np.isfinite(vector).all():
        raise ValueError("point must be a non-empty finite one-dimensional array")
    h = float(step) if step is not None else np.finfo(float).eps ** 0.25
    if not np.isfinite(h) or h <= 0:
        raise ValueError("step must be a positive finite number")
    dimension = vector.size
    result = np.empty((dimension, dimension), dtype=float)
    centre = _scalar_value(function, vector)
    for i in range(dimension):
        ei = np.zeros_like(vector)
        ei[i] = h
        result[i, i] = (
            _scalar_value(function, vector + ei)
            - 2.0 * centre
            + _scalar_value(function, vector - ei)
        ) / (h**2)
        for j in range(i + 1, dimension):
            ej = np.zeros_like(vector)
            ej[j] = h
            value = (
                _scalar_value(function, vector + ei + ej)
                - _scalar_value(function, vector + ei - ej)
                - _scalar_value(function, vector - ei + ej)
                + _scalar_value(function, vector - ei - ej)
            ) / (4.0 * h**2)
            result[i, j] = value
            result[j, i] = value
    return result


def taylor_approximation(
    function_value: float,
    gradient: ArrayLike,
    displacement: ArrayLike,
    hessian_matrix: ArrayLike | None = None,
) -> float:
    """Evaluate a first- or second-order local Taylor approximation."""
    value = float(function_value)
    grad = np.asarray(gradient, dtype=float)
    delta = np.asarray(displacement, dtype=float)
    if grad.ndim != 1 or delta.shape != grad.shape:
        raise ValueError("gradient and displacement must be matching vectors")
    if not np.isfinite(value) or not np.isfinite(grad).all() or not np.isfinite(delta).all():
        raise ValueError("Taylor inputs must be finite")
    approximation = value + float(grad @ delta)
    if hessian_matrix is not None:
        matrix = np.asarray(hessian_matrix, dtype=float)
        if matrix.shape != (grad.size, grad.size) or not np.isfinite(matrix).all():
            raise ValueError("hessian_matrix must be a finite square matrix matching the gradient")
        if not np.allclose(matrix, matrix.T, rtol=1e-8, atol=1e-10):
            raise ValueError("hessian_matrix must be symmetric")
        approximation += 0.5 * float(delta @ matrix @ delta)
    return float(approximation)
