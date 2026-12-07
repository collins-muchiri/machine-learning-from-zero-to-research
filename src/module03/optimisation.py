"""Gradient-based optimisation algorithms used in Module 03."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import numpy as np
from numpy.typing import ArrayLike, NDArray

from .gradients import linear_regression_gradients, linear_regression_loss


def _vector(values: ArrayLike, name: str) -> NDArray[np.float64]:
    try:
        result = np.asarray(values, dtype=float)
    except (TypeError, ValueError) as error:
        raise ValueError(f"{name} must contain numeric values") from error
    if result.ndim != 1 or not np.isfinite(result).all():
        raise ValueError(f"{name} must be a finite one-dimensional array")
    return result


def gradient_descent(objective: Callable[[NDArray[np.float64]], float], gradient: Callable[[NDArray[np.float64]], ArrayLike], initial_parameters: ArrayLike, learning_rate: float = 0.01, iterations: int = 1000, tolerance: float = 1e-8) -> dict[str, Any]:
    """Minimise a scalar objective using full-batch gradient descent."""
    parameters = _vector(initial_parameters, "initial_parameters").copy()
    if parameters.size == 0:
        raise ValueError("initial_parameters cannot be empty")
    rate, tol = float(learning_rate), float(tolerance)
    if not np.isfinite(rate) or rate <= 0:
        raise ValueError("learning_rate must be a positive finite number")
    if not np.isfinite(tol) or tol < 0:
        raise ValueError("tolerance must be a non-negative finite number")
    if not isinstance(iterations, (int, np.integer)) or isinstance(iterations, bool) or iterations < 1:
        raise ValueError("iterations must be a positive integer")

    def evaluate(candidate: NDArray[np.float64]) -> float:
        value = np.asarray(objective(candidate), dtype=float)
        if value.size != 1:
            raise ValueError("objective must return a scalar")
        scalar = float(value.reshape(-1)[0])
        if not np.isfinite(scalar):
            raise FloatingPointError("objective returned a non-finite value")
        return scalar

    losses = [evaluate(parameters)]
    gradient_norms: list[float] = []
    converged, stopping_reason, completed = False, "maximum iterations reached", 0
    for iteration in range(int(iterations)):
        grad = _vector(gradient(parameters.copy()), "gradient")
        if grad.shape != parameters.shape:
            raise ValueError("gradient must have the same shape as parameters")
        norm = float(np.linalg.norm(grad))
        if not np.isfinite(norm):
            raise FloatingPointError("gradient norm is not finite")
        gradient_norms.append(norm)
        if norm <= tol:
            converged, stopping_reason = True, "gradient norm reached tolerance"
            break
        candidate = parameters - rate * grad
        candidate_loss = evaluate(candidate)
        if candidate_loss > losses[-1] * (1.0 + 1e-12):
            raise FloatingPointError("objective increased; training diverged or learning rate is too large")
        parameters = candidate
        losses.append(candidate_loss)
        completed = iteration + 1
    return {
        "parameters": parameters,
        "loss_history": np.asarray(losses, dtype=float),
        "gradient_norm_history": np.asarray(gradient_norms, dtype=float),
        "iterations": completed,
        "converged": converged,
        "stopping_reason": stopping_reason,
    }


def linear_regression_gradient_descent(features: ArrayLike, target: ArrayLike, learning_rate: float = 0.05, iterations: int = 2000, initial_weights: ArrayLike | None = None, initial_bias: float = 0.0, tolerance: float = 1e-8) -> dict[str, Any]:
    """Train a multivariable linear regression model with NumPy gradient descent."""
    x = np.asarray(features, dtype=float)
    y = _vector(target, "target")
    if x.ndim != 2 or x.shape[0] != y.size or x.shape[0] == 0 or x.shape[1] == 0:
        raise ValueError("features must be a non-empty matrix aligned with target")
    if not np.isfinite(x).all():
        raise ValueError("features must contain only finite values")
    weights = np.zeros(x.shape[1], dtype=float) if initial_weights is None else _vector(initial_weights, "initial_weights").copy()
    if weights.shape != (x.shape[1],):
        raise ValueError("initial_weights must match the number of features")
    bias = float(initial_bias)
    rate, tol = float(learning_rate), float(tolerance)
    if not np.isfinite(bias):
        raise ValueError("initial_bias must be finite")
    if not np.isfinite(rate) or rate <= 0:
        raise ValueError("learning_rate must be a positive finite number")
    if not np.isfinite(tol) or tol < 0:
        raise ValueError("tolerance must be a non-negative finite number")
    if not isinstance(iterations, (int, np.integer)) or isinstance(iterations, bool) or iterations < 1:
        raise ValueError("iterations must be a positive integer")

    losses = [linear_regression_loss(x, y, weights, bias)]
    gradient_norms: list[float] = []
    converged, stopping_reason, completed = False, "maximum iterations reached", 0
    for iteration in range(int(iterations)):
        weight_gradient, bias_gradient = linear_regression_gradients(x, y, weights, bias)
        norm = float(np.sqrt(weight_gradient @ weight_gradient + bias_gradient**2))
        gradient_norms.append(norm)
        if norm <= tol:
            converged, stopping_reason = True, "gradient norm reached tolerance"
            break
        candidate_weights = weights - rate * weight_gradient
        candidate_bias = bias - rate * bias_gradient
        loss = linear_regression_loss(x, y, candidate_weights, candidate_bias)
        if not np.isfinite(loss):
            raise FloatingPointError("training diverged; reduce the learning rate")
        if loss > losses[-1] * (1.0 + 1e-12):
            raise FloatingPointError("training diverged; reduce the learning rate")
        weights, bias = candidate_weights, candidate_bias
        losses.append(loss)
        completed = iteration + 1
    predictions = x @ weights + bias
    return {
        "weights": weights,
        "bias": bias,
        "predictions": predictions,
        "loss_history": np.asarray(losses, dtype=float),
        "gradient_norm_history": np.asarray(gradient_norms, dtype=float),
        "iterations": completed,
        "converged": converged,
        "stopping_reason": stopping_reason,
    }
