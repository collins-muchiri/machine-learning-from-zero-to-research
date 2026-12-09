import numpy as np
import pytest

from module11.diagnostics import convergence_summary, finite_difference_gradient, gradient_check
from module11.first_order import gradient_descent
from module11.search import best_cv_configuration


def test_finite_difference_gradient_and_gradient_check() -> None:
    def objective(point: np.ndarray) -> float:
        return float(point[0] ** 2 + 3.0 * point[1] ** 2)

    def analytical(point: np.ndarray) -> np.ndarray:
        return np.array([2.0 * point[0], 6.0 * point[1]])
    numerical = finite_difference_gradient(objective, [2.0, -1.0])
    np.testing.assert_allclose(numerical, [4.0, -6.0], atol=1e-6)
    assert gradient_check(objective, analytical, [2.0, -1.0]) < 1e-7


def test_convergence_summary_reports_objective_progress() -> None:
    result = gradient_descent(
        lambda point: float(0.5 * point @ point),
        lambda point: point.copy(),
        [1.0],
        0.2,
        max_iter=200,
    )
    summary = convergence_summary(result)
    assert summary["final_objective"] < summary["initial_objective"]


def test_best_cv_configuration_selects_highest_score() -> None:
    result = best_cv_configuration(
        {
            "params": [{"alpha": 0.1}, {"alpha": 1.0}],
            "mean_test_score": np.array([0.7, 0.8]),
            "std_test_score": np.array([0.02, 0.01]),
        }
    )
    assert result["best_index"] == 1
    assert result["best_params"] == {"alpha": 1.0}
    assert result["mean_test_score"] == pytest.approx(0.8)


def test_best_cv_configuration_can_minimise_score() -> None:
    result = best_cv_configuration(
        {"params": [{"c": 1}, {"c": 2}], "mean_test_score": [0.4, 0.2]},
        maximize=False,
    )
    assert result["best_index"] == 1


def test_best_cv_configuration_rejects_missing_results() -> None:
    with pytest.raises(ValueError, match="include"):
        best_cv_configuration({"params": []})
