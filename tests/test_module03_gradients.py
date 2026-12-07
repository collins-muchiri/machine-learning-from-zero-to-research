import numpy as np
import pytest

from module03.gradients import gradient_check, linear_regression_gradients, linear_regression_loss, numerical_gradient


def test_linear_regression_loss_matches_hand_calculation():
    x = np.array([[1.0], [2.0]])
    y = np.array([2.0, 4.0])
    assert linear_regression_loss(x, y, [1.0], 0.0) == pytest.approx(1.25)


def test_linear_regression_gradients_match_expected_values():
    x = np.array([[1.0], [2.0]])
    y = np.array([2.0, 4.0])
    dw, db = linear_regression_gradients(x, y, [1.0], 0.0)
    assert dw == pytest.approx([-2.5])
    assert db == pytest.approx(-1.5)


def test_numerical_gradient_matches_quadratic_gradient():
    fn = lambda p: 3*p[0]**2 + 2*p[0]*p[1] + p[1]**2
    assert np.allclose(numerical_gradient(fn, [1.0, 2.0]), [10.0, 6.0], atol=1e-7)


def test_gradient_check_passes_for_correct_gradient():
    fn = lambda p: float(p @ p)
    result = gradient_check(fn, lambda p: 2*p, [1.0, -3.0])
    assert result["passed"]
    assert result["relative_error"] < result["tolerance"]


def test_gradient_check_detects_incorrect_gradient():
    fn = lambda p: float(p @ p)
    result = gradient_check(fn, lambda p: p, [1.0, -3.0])
    assert not result["passed"]


def test_loss_rejects_incompatible_dimensions():
    with pytest.raises(ValueError, match="incompatible"):
        linear_regression_loss([[1, 2]], [1], [1], 0)
