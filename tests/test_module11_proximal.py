import numpy as np
import pytest

from module11.proximal import proximal_gradient_descent, soft_threshold


def test_soft_threshold_positive_negative_and_zero() -> None:
    result = soft_threshold([0.8, -0.8, 0.2], 0.3)
    np.testing.assert_allclose(result, [0.5, -0.5, 0.0])


def test_soft_threshold_rejects_negative_threshold() -> None:
    with pytest.raises(ValueError, match="non-negative"):
        soft_threshold([1.0], -0.1)


def test_proximal_gradient_reduces_composite_objective() -> None:
    def smooth(point: np.ndarray) -> float:
        return float(0.5 * np.sum((point - np.array([2.0, -1.0])) ** 2))

    def grad(point: np.ndarray) -> np.ndarray:
        return point - np.array([2.0, -1.0])

    result = proximal_gradient_descent(
        smooth, grad, [0.0, 0.0], learning_rate=0.2, l1_strength=0.1, max_iter=1000
    )
    assert result.history[-1] <= result.history[0]
    assert np.all(np.isfinite(result.x))
    assert result.x[1] < 0
