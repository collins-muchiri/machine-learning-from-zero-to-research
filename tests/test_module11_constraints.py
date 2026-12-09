import numpy as np
import pytest

from module11.constraints import (
    feasibility_report,
    max_inequality_violation,
    project_box,
    projected_gradient_descent,
)


def test_project_box_clips_each_coordinate() -> None:
    result = project_box([2.0, -1.0], [0.0, 0.0], [1.0, 2.0])
    np.testing.assert_allclose(result, [1.0, 0.0])


def test_feasibility_report_checks_both_constraint_types() -> None:
    result = feasibility_report([-1.0, 0.0], [1e-10], tolerance=1e-8)
    assert result["feasible"] is True
    result = feasibility_report([0.1], [0.0])
    assert result["feasible"] is False


def test_inequality_violation() -> None:
    assert max_inequality_violation([-1.0, 0.2, -0.1]) == pytest.approx(0.2)


def test_projected_gradient_descent_respects_box_bounds() -> None:
    def objective(point: np.ndarray) -> float:
        return float((point[0] - 2.0) ** 2)

    def gradient(point: np.ndarray) -> np.ndarray:
        return np.array([2.0 * (point[0] - 2.0)])
    result = projected_gradient_descent(
        objective, gradient, [0.0], lower=[0.0], upper=[1.0], learning_rate=0.2
    )
    np.testing.assert_allclose(result.x, [1.0])
    assert result.success
