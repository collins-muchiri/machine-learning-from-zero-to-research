import numpy as np
import pytest

from module11.objectives import (
    quadratic_gradient,
    quadratic_objective,
    rosenbrock_gradient,
    rosenbrock_objective,
)
from module11.diagnostics import gradient_check


def test_quadratic_value_and_gradient() -> None:
    matrix = np.diag([2.0, 4.0])
    center = np.array([1.0, -1.0])
    point = np.array([2.0, 1.0])
    assert quadratic_objective(point, matrix, center) == pytest.approx(9.0)
    np.testing.assert_allclose(
        quadratic_gradient(point, matrix, center), np.array([2.0, 8.0])
    )


def test_quadratic_rejects_nonsymmetric_matrix() -> None:
    with pytest.raises(ValueError, match="symmetric"):
        quadratic_objective([1.0, 2.0], [[1.0, 2.0], [0.0, 1.0]], [0.0, 0.0])


def test_rosenbrock_minimum_and_gradient() -> None:
    point = np.array([1.0, 1.0])
    assert rosenbrock_objective(point) == pytest.approx(0.0)
    np.testing.assert_allclose(rosenbrock_gradient(point), np.zeros(2), atol=1e-12)


def test_rosenbrock_gradient_matches_finite_differences() -> None:
    error = gradient_check(
        rosenbrock_objective, rosenbrock_gradient, [0.8, 1.2], step=1e-6
    )
    assert error < 1e-6


def test_rosenbrock_rejects_wrong_dimension() -> None:
    with pytest.raises(ValueError, match="exactly two"):
        rosenbrock_objective([1.0])
