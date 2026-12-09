import numpy as np
import pytest

from module11.first_order import (
    adam_descent,
    gradient_descent,
    mini_batch_gradient_descent,
    momentum_descent,
)


def objective(point: np.ndarray) -> float:
    return float(0.5 * point @ point)


def gradient(point: np.ndarray) -> np.ndarray:
    return point.copy()


def test_gradient_descent_reaches_quadratic_minimum() -> None:
    result = gradient_descent(
        objective, gradient, [2.0, -1.0], learning_rate=0.2, max_iter=500
    )
    assert result.success
    np.testing.assert_allclose(result.x, np.zeros(2), atol=1e-7)
    assert result.fun < 1e-12
    assert result.history.size == result.n_iter + 1


def test_momentum_descent_reaches_quadratic_minimum() -> None:
    result = momentum_descent(
        objective,
        gradient,
        [2.0, -1.0],
        learning_rate=0.1,
        momentum=0.8,
        max_iter=500,
    )
    assert result.success
    np.testing.assert_allclose(result.x, np.zeros(2), atol=1e-6)


def test_mini_batch_descent_is_seed_reproducible() -> None:
    def batch_gradient(point: np.ndarray, indices: np.ndarray) -> np.ndarray:
        assert indices.ndim == 1
        return point.copy()

    first = mini_batch_gradient_descent(
        objective, batch_gradient, [1.0], 5, 0.1, 2, 3, random_state=14
    )
    second = mini_batch_gradient_descent(
        objective, batch_gradient, [1.0], 5, 0.1, 2, 3, random_state=14
    )
    np.testing.assert_allclose(first.x, second.x)
    np.testing.assert_allclose(first.history, second.history)
    assert first.n_iter == 9


def test_gradient_descent_rejects_invalid_learning_rate() -> None:
    with pytest.raises(ValueError, match="learning_rate"):
        gradient_descent(objective, gradient, [1.0], 0.0)


def test_gradient_descent_rejects_invalid_gradient_shape() -> None:
    with pytest.raises(ValueError, match="same shape"):
        gradient_descent(objective, lambda point: np.array([1.0, 2.0]), [1.0], 0.1)


def test_adam_first_update_uses_bias_corrected_moments() -> None:
    result = adam_descent(
        objective, gradient, [2.0], learning_rate=0.1, max_iter=1
    )
    np.testing.assert_allclose(result.x, [1.9], atol=1e-7)
    assert result.n_iter == 1


def test_adam_rejects_invalid_moment_coefficients() -> None:
    with pytest.raises(ValueError, match="beta1"):
        adam_descent(objective, gradient, [1.0], beta1=1.0)
