import numpy as np
import pytest

from module03.calculus import derivative, hessian, jacobian, partial_derivative, taylor_approximation


def test_central_derivative_matches_polynomial():
    assert derivative(lambda x: x**3, 2.0) == pytest.approx(12.0, rel=1e-6)


def test_forward_and_backward_derivatives_are_available():
    assert derivative(lambda x: 3*x + 2, 4, method="forward") == pytest.approx(3.0)
    assert derivative(lambda x: 3*x + 2, 4, method="backward") == pytest.approx(3.0)


def test_derivative_rejects_invalid_method_and_step():
    with pytest.raises(ValueError, match="method"):
        derivative(lambda x: x**2, 2, method="sideways")
    with pytest.raises(ValueError, match="step"):
        derivative(lambda x: x**2, 2, step=0)


def test_partial_derivative_matches_analytic_result():
    fn = lambda p: p[0]**2 + 3*p[0]*p[1] + p[1]**2
    assert partial_derivative(fn, [2, 1], 0) == pytest.approx(7.0, rel=1e-6)
    assert partial_derivative(fn, [2, 1], 1) == pytest.approx(8.0, rel=1e-6)


def test_partial_derivative_rejects_bad_index():
    with pytest.raises(ValueError, match="outside"):
        partial_derivative(lambda p: float(p @ p), [1, 2], 2)


def test_jacobian_has_output_by_input_shape_and_values():
    fn = lambda p: np.array([p[0]**2 + p[1], p[0]*p[1]])
    result = jacobian(fn, [2.0, 3.0])
    assert result.shape == (2, 2)
    assert np.allclose(result, [[4, 1], [3, 2]], atol=1e-6)


def test_hessian_matches_quadratic_curvature():
    fn = lambda p: p[0]**2 + 3*p[0]*p[1] + p[1]**2
    assert np.allclose(hessian(fn, [1.0, 2.0]), [[2, 3], [3, 2]], atol=2e-3)


def test_taylor_approximation_first_and_second_order():
    first = taylor_approximation(2.0, [1.0, 2.0], [0.1, 0.2])
    second = taylor_approximation(2.0, [1.0, 2.0], [0.1, 0.2], [[2, 0], [0, 4]])
    assert first == pytest.approx(2.5)
    assert second == pytest.approx(2.59)


def test_taylor_rejects_non_symmetric_hessian():
    with pytest.raises(ValueError, match="symmetric"):
        taylor_approximation(1, [1, 2], [1, 1], [[1, 2], [0, 1]])
