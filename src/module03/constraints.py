"""Projected gradient descent for simple constrained optimisation exercises."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import numpy as np
from numpy.typing import ArrayLike, NDArray


def project_nonnegative(parameters: ArrayLike) -> NDArray[np.float64]:
    """Project a vector onto the non-negative orthant."""
    vector = np.asarray(parameters, dtype=float)
    if vector.ndim != 1 or not np.isfinite(vector).all():
        raise ValueError("parameters must be a finite one-dimensional array")
    return np.maximum(vector, 0.0)


def projected_gradient_descent(objective: Callable[[NDArray[np.float64]], float], gradient: Callable[[NDArray[np.float64]], ArrayLike], initial_parameters: ArrayLike, projection: Callable[[NDArray[np.float64]], ArrayLike], learning_rate: float = 0.01, iterations: int = 1000, tolerance: float = 1e-8) -> dict[str, Any]:
    """Minimise an objective while projecting each update onto a feasible set."""
    parameters = np.asarray(initial_parameters, dtype=float)
    rate, tol = float(learning_rate), float(tolerance)
    if parameters.ndim != 1 or parameters.size == 0 or not np.isfinite(parameters).all():
        raise ValueError("initial_parameters must be a non-empty finite vector")
    if not np.isfinite(rate) or rate <= 0:
        raise ValueError("learning_rate must be a positive finite number")
    if not np.isfinite(tol) or tol < 0:
        raise ValueError("tolerance must be a non-negative finite number")
    if not isinstance(iterations, (int, np.integer)) or isinstance(iterations, bool) or iterations < 1:
        raise ValueError("iterations must be a positive integer")
    parameters = np.asarray(projection(parameters.copy()), dtype=float)
    if parameters.shape != (parameters.size,) or not np.isfinite(parameters).all():
        raise ValueError("projection must return a finite vector of matching shape")

    def evaluate(candidate: NDArray[np.float64]) -> float:
        value = np.asarray(objective(candidate), dtype=float)
        if value.size != 1 or not np.isfinite(value).all():
            raise FloatingPointError("objective must return one finite value")
        return float(value.reshape(-1)[0])

    losses = [evaluate(parameters)]
    gradient_norms: list[float] = []
    completed, converged = 0, False
    for _ in range(int(iterations)):
        grad = np.asarray(gradient(parameters.copy()), dtype=float)
        if grad.shape != parameters.shape or not np.isfinite(grad).all():
            raise ValueError("gradient must be finite and match parameter shape")
        norm = float(np.linalg.norm(grad))
        gradient_norms.append(norm)
        if norm <= tol:
            converged = True
            break
        candidate = np.asarray(projection(parameters - rate * grad), dtype=float)
        if candidate.shape != parameters.shape or not np.isfinite(candidate).all():
            raise ValueError("projection must return a finite vector of matching shape")
        loss = evaluate(candidate)
        if loss > losses[-1] * (1.0 + 1e-12):
            raise FloatingPointError("projected objective increased; reduce the learning rate")
        parameters = candidate
        losses.append(loss)
        completed += 1

    return {
        "parameters": parameters,
        "loss_history": np.asarray(losses, dtype=float),
        "gradient_norm_history": np.asarray(gradient_norms, dtype=float),
        "iterations": completed,
        "converged": converged,
    }
