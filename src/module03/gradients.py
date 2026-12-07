"""Analytical and numerical gradients for optimisation examples."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import numpy as np
from numpy.typing import ArrayLike, NDArray


def _finite_vector(values: ArrayLike, name: str) -> NDArray[np.float64]:
    try:
        vector = np.asarray(values, dtype=float)
    except (TypeError, ValueError) as error:
        raise ValueError(f"{name} must contain numeric values") from error
    if vector.ndim != 1 or not np.isfinite(vector).all():
        raise ValueError(f"{name} must be a finite one-dimensional array")
    return vector


def linear_regression_loss(features: ArrayLike, target: ArrayLike, weights: ArrayLike, bias: float = 0.0) -> float:
    """Return half mean squared error: ||Xw + b - y||² / (2m)."""
    x = np.asarray(features, dtype=float)
    y = _finite_vector(target, "target")
    w = _finite_vector(weights, "weights")
    b = float(bias)
    if x.ndim != 2 or x.shape[0] != y.size or x.shape[1] != w.size:
        raise ValueError("features, target and weights have incompatible shapes")
    if x.shape[0] == 0 or not np.isfinite(x).all() or not np.isfinite(b):
        raise ValueError("features and bias must be finite and features cannot be empty")
    residual = x @ w + b - y
    return 0.5 * float(residual @ residual) / y.size


def linear_regression_gradients(features: ArrayLike, target: ArrayLike, weights: ArrayLike, bias: float = 0.0) -> tuple[NDArray[np.float64], float]:
    """Return analytical gradients for the half-MSE linear regression loss."""
    x = np.asarray(features, dtype=float)
    y = _finite_vector(target, "target")
    w = _finite_vector(weights, "weights")
    b = float(bias)
    if x.ndim != 2 or x.shape[0] != y.size or x.shape[1] != w.size:
        raise ValueError("features, target and weights have incompatible shapes")
    if x.shape[0] == 0 or not np.isfinite(x).all() or not np.isfinite(b):
        raise ValueError("features and bias must be finite and features cannot be empty")
    errors = x @ w + b - y
    return (x.T @ errors) / y.size, float(np.mean(errors))


def numerical_gradient(function: Callable[[NDArray[np.float64]], float], parameters: ArrayLike, step: float = 1e-5) -> NDArray[np.float64]:
    """Estimate a gradient with central finite differences."""
    vector = _finite_vector(parameters, "parameters")
    h = float(step)
    if vector.size == 0:
        raise ValueError("parameters cannot be empty")
    if not np.isfinite(h) or h <= 0:
        raise ValueError("step must be a positive finite number")

    def scalar(candidate: NDArray[np.float64]) -> float:
        value = np.asarray(function(candidate), dtype=float)
        if value.size != 1:
            raise ValueError("function must return a scalar")
        output = float(value.reshape(-1)[0])
        if not np.isfinite(output):
            raise ValueError("function must return a finite value")
        return output

    gradient = np.empty_like(vector)
    for index in range(vector.size):
        offset = np.zeros_like(vector)
        offset[index] = h
        gradient[index] = (scalar(vector + offset) - scalar(vector - offset)) / (2.0 * h)
    return gradient


def gradient_check(function: Callable[[NDArray[np.float64]], float], analytical_gradient: Callable[[NDArray[np.float64]], ArrayLike], parameters: ArrayLike, step: float = 1e-5, tolerance: float = 1e-5) -> dict[str, Any]:
    """Compare an analytical gradient with a central finite-difference estimate."""
    vector = _finite_vector(parameters, "parameters")
    if not np.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("tolerance must be a positive finite number")
    analytical = _finite_vector(analytical_gradient(vector.copy()), "analytical_gradient")
    numerical = numerical_gradient(function, vector, step=step)
    if analytical.shape != numerical.shape:
        raise ValueError("analytical and numerical gradients must have matching shapes")
    difference = analytical - numerical
    absolute_error = float(np.linalg.norm(difference))
    denominator = float(np.linalg.norm(analytical) + np.linalg.norm(numerical))
    relative_error = absolute_error / max(denominator, np.finfo(float).eps)
    return {
        "analytical": analytical,
        "numerical": numerical,
        "absolute_error": absolute_error,
        "relative_error": relative_error,
        "tolerance": float(tolerance),
        "passed": bool(relative_error <= tolerance),
    }
