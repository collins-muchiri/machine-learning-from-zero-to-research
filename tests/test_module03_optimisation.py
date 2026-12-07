import numpy as np
import pytest

from module03.optimisation import gradient_descent, linear_regression_gradient_descent


def test_gradient_descent_minimises_one_dimensional_quadratic():
    result = gradient_descent(
        objective=lambda p: (p[0] - 3.0)**2,
        gradient=lambda p: np.array([2.0*(p[0] - 3.0)]),
        initial_parameters=[-4.0],
        learning_rate=0.1,
        iterations=500,
        tolerance=1e-8,
    )
    assert result["parameters"][0] == pytest.approx(3.0, abs=1e-5)
    assert result["loss_history"][-1] < result["loss_history"][0]


def test_linear_regression_gradient_descent_recovers_noiseless_line():
    x = np.arange(10, dtype=float).reshape(-1, 1)
    y = 2.0 + 3.0*x[:, 0]
    result = linear_regression_gradient_descent(x, y, learning_rate=0.01, iterations=5000, tolerance=1e-9)
    assert result["bias"] == pytest.approx(2.0, abs=1e-4)
    assert result["weights"][0] == pytest.approx(3.0, abs=1e-4)
    assert result["loss_history"][-1] < 1e-7


def test_linear_regression_reports_divergence():
    x = np.array([[100.0], [200.0], [300.0]])
    y = np.array([1.0, 2.0, 3.0])
    with pytest.raises(FloatingPointError, match="diverged"):
        linear_regression_gradient_descent(x, y, learning_rate=1e6, iterations=5)


def test_gradient_descent_rejects_invalid_learning_rate():
    with pytest.raises(ValueError, match="learning_rate"):
        gradient_descent(lambda p: float(p @ p), lambda p: 2*p, [1], learning_rate=0)


def test_gradient_descent_rejects_gradient_shape_mismatch():
    with pytest.raises(ValueError, match="same shape"):
        gradient_descent(lambda p: float(p @ p), lambda p: np.ones(2), [1])
