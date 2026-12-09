import numpy as np
import pytest

from module11.second_order import newton_direction, newton_step


def test_newton_step_solves_quadratic_in_one_update() -> None:
    def objective(point: np.ndarray) -> float:
        return float((point[0] - 4.0) ** 2)

    def gradient(point: np.ndarray) -> np.ndarray:
        return np.array([2.0 * (point[0] - 4.0)])

    def hessian(point: np.ndarray) -> np.ndarray:
        return np.array([[2.0]])
    candidate, value, direction = newton_step(
        objective, gradient, hessian, [0.0]
    )
    np.testing.assert_allclose(direction, [4.0])
    np.testing.assert_allclose(candidate, [4.0])
    assert value == pytest.approx(0.0)


def test_newton_direction_rejects_singular_hessian() -> None:
    with pytest.raises(ValueError, match="singular"):
        newton_direction([1.0, 1.0], [[1.0, 0.0], [0.0, 0.0]], [0.0, 0.0])


def test_newton_direction_with_damping() -> None:
    direction = newton_direction([2.0], [[0.0]], [1.0], damping=1.0)
    np.testing.assert_allclose(direction, [-2.0])
