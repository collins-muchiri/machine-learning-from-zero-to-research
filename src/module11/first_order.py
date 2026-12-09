"""First-order optimisation methods for small, transparent teaching examples."""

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
BatchGradient = Callable[[FloatArray, NDArray[np.int64]], FloatArray]


def _checked_objective(objective: Objective, point: FloatArray) -> float:
    value = float(objective(point))
    if not np.isfinite(value):
        raise FloatingPointError("objective returned a non-finite value")
    return value


def _checked_gradient(gradient: Gradient, point: FloatArray) -> FloatArray:
    value = np.asarray(gradient(point), dtype=float)
    if value.shape != point.shape or not np.isfinite(value).all():
        raise ValueError("gradient must be finite and have the same shape as the point")
    return value


def gradient_descent(
    objective: Objective,
    gradient: Gradient,
    initial: object,
    learning_rate: float,
    max_iter: int = 1000,
    tolerance: float = 1e-8,
    schedule: Callable[[int], float] | None = None,
) -> OptimizationResult:
    """Minimise a smooth objective using full-gradient descent.

    The schedule, when supplied, receives a zero-based update number and
    returns the learning rate for that update.
    """
    x = as_float_vector(initial, "initial")
    if not np.isfinite(learning_rate) or learning_rate <= 0:
        raise ValueError("learning_rate must be finite and positive")
    validate_positive_int(max_iter, "max_iter")
    validate_nonnegative_float(tolerance, "tolerance")
    history = [_checked_objective(objective, x)]
    norms: list[float] = []
    success = False
    message = "maximum iterations reached"
    updates = 0

    for step in range(max_iter):
        grad = _checked_gradient(gradient, x)
        grad_norm = float(np.linalg.norm(grad))
        norms.append(grad_norm)
        if grad_norm <= tolerance:
            success = True
            message = "gradient norm reached tolerance"
            break
        rate = float(schedule(step)) if schedule is not None else float(learning_rate)
        if not np.isfinite(rate) or rate <= 0:
            raise ValueError("schedule must return a finite positive learning rate")
        x = x - rate * grad
        history.append(_checked_objective(objective, x))
        updates += 1

    if not success:
        final_gradient = _checked_gradient(gradient, x)
        final_norm = float(np.linalg.norm(final_gradient))
        if final_norm <= tolerance:
            success = True
            message = "gradient norm reached tolerance"

    return OptimizationResult(
        x=x,
        fun=history[-1],
        n_iter=updates,
        success=success,
        message=message,
        history=np.asarray(history, dtype=float),
        gradient_norms=np.asarray(norms, dtype=float),
    )


def momentum_descent(
    objective: Objective,
    gradient: Gradient,
    initial: object,
    learning_rate: float,
    momentum: float = 0.9,
    max_iter: int = 1000,
    tolerance: float = 1e-8,
) -> OptimizationResult:
    """Minimise a smooth objective with the heavy-ball momentum convention.

    Velocity is updated as v = momentum * v + gradient, then x = x - rate * v.
    """
    x = as_float_vector(initial, "initial")
    if not np.isfinite(learning_rate) or learning_rate <= 0:
        raise ValueError("learning_rate must be finite and positive")
    if not np.isfinite(momentum) or not 0 <= momentum < 1:
        raise ValueError("momentum must be in the interval [0, 1)")
    validate_positive_int(max_iter, "max_iter")
    validate_nonnegative_float(tolerance, "tolerance")

    velocity = np.zeros_like(x)
    history = [_checked_objective(objective, x)]
    norms: list[float] = []
    success = False
    message = "maximum iterations reached"
    updates = 0

    for _ in range(max_iter):
        grad = _checked_gradient(gradient, x)
        grad_norm = float(np.linalg.norm(grad))
        norms.append(grad_norm)
        if grad_norm <= tolerance:
            success = True
            message = "gradient norm reached tolerance"
            break
        velocity = momentum * velocity + grad
        x = x - learning_rate * velocity
        history.append(_checked_objective(objective, x))
        updates += 1

    if not success and float(np.linalg.norm(_checked_gradient(gradient, x))) <= tolerance:
        success = True
        message = "gradient norm reached tolerance"

    return OptimizationResult(
        x=x,
        fun=history[-1],
        n_iter=updates,
        success=success,
        message=message,
        history=np.asarray(history, dtype=float),
        gradient_norms=np.asarray(norms, dtype=float),
    )


def mini_batch_gradient_descent(
    objective: Objective,
    batch_gradient: BatchGradient,
    initial: object,
    n_samples: int,
    learning_rate: float,
    batch_size: int,
    epochs: int,
    random_state: int = 0,
    tolerance: float = 0.0,
) -> OptimizationResult:
    """Run shuffled mini-batch gradient descent.

    batch_gradient receives the current parameter vector and an integer array
    of observation indices. It should return the mean batch gradient.
    """
    x = as_float_vector(initial, "initial")
    validate_positive_int(n_samples, "n_samples")
    validate_positive_int(batch_size, "batch_size")
    validate_positive_int(epochs, "epochs")
    validate_nonnegative_float(tolerance, "tolerance")
    if not np.isfinite(learning_rate) or learning_rate <= 0:
        raise ValueError("learning_rate must be finite and positive")
    if isinstance(random_state, bool) or not isinstance(random_state, (int, np.integer)):
        raise ValueError("random_state must be an integer")

    rng = np.random.default_rng(random_state)
    history = [_checked_objective(objective, x)]
    norms: list[float] = []
    updates = 0
    success = False
    message = "all requested epochs completed"

    for _ in range(epochs):
        order = rng.permutation(n_samples)
        for start in range(0, n_samples, batch_size):
            indices = np.asarray(order[start : start + batch_size], dtype=np.int64)
            grad = np.asarray(batch_gradient(x, indices), dtype=float)
            if grad.shape != x.shape or not np.isfinite(grad).all():
                raise ValueError("batch gradient must be finite and match parameter shape")
            grad_norm = float(np.linalg.norm(grad))
            norms.append(grad_norm)
            if tolerance > 0 and grad_norm <= tolerance:
                success = True
                message = "batch gradient norm reached tolerance"
                break
            x = x - learning_rate * grad
            history.append(_checked_objective(objective, x))
            updates += 1
        if success:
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


def adam_descent(
    objective: Objective,
    gradient: Gradient,
    initial: object,
    learning_rate: float = 0.001,
    beta1: float = 0.9,
    beta2: float = 0.999,
    epsilon: float = 1e-8,
    max_iter: int = 1000,
    tolerance: float = 1e-8,
) -> OptimizationResult:
    """Minimise a smooth objective using Adam with bias-corrected moments.

    This teaching implementation uses element-wise first and second moment
    estimates. It follows the Adam update convention described by Kingma and
    Ba (2015). It does not imply a universal convergence guarantee.
    """
    x = as_float_vector(initial, "initial")
    if not np.isfinite(learning_rate) or learning_rate <= 0:
        raise ValueError("learning_rate must be finite and positive")
    if not np.isfinite(beta1) or not 0 <= beta1 < 1:
        raise ValueError("beta1 must be finite and in the interval [0, 1)")
    if not np.isfinite(beta2) or not 0 <= beta2 < 1:
        raise ValueError("beta2 must be finite and in the interval [0, 1)")
    if not np.isfinite(epsilon) or epsilon <= 0:
        raise ValueError("epsilon must be finite and positive")
    validate_positive_int(max_iter, "max_iter")
    validate_nonnegative_float(tolerance, "tolerance")

    first_moment = np.zeros_like(x)
    second_moment = np.zeros_like(x)
    history = [_checked_objective(objective, x)]
    norms: list[float] = []
    success = False
    message = "maximum iterations reached"
    updates = 0

    for step in range(1, max_iter + 1):
        grad = _checked_gradient(gradient, x)
        grad_norm = float(np.linalg.norm(grad))
        norms.append(grad_norm)
        if grad_norm <= tolerance:
            success = True
            message = "gradient norm reached tolerance"
            break

        first_moment = beta1 * first_moment + (1.0 - beta1) * grad
        second_moment = beta2 * second_moment + (1.0 - beta2) * np.square(grad)
        corrected_first = first_moment / (1.0 - beta1**step)
        corrected_second = second_moment / (1.0 - beta2**step)
        x = x - learning_rate * corrected_first / (np.sqrt(corrected_second) + epsilon)
        history.append(_checked_objective(objective, x))
        updates += 1

    if not success and float(np.linalg.norm(_checked_gradient(gradient, x))) <= tolerance:
        success = True
        message = "gradient norm reached tolerance"

    return OptimizationResult(
        x=x,
        fun=history[-1],
        n_iter=updates,
        success=success,
        message=message,
        history=np.asarray(history, dtype=float),
        gradient_norms=np.asarray(norms, dtype=float),
    )
