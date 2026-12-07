import numpy as np
import pytest

from module03.constraints import project_nonnegative, projected_gradient_descent


def test_projection_enforces_nonnegative_constraint():
    assert np.array_equal(project_nonnegative([-2, 1, 3]), [0, 1, 3])


def test_projected_gradient_descent_respects_feasible_set():
    result = projected_gradient_descent(
        objective=lambda p: (p[0] - 2.0)**2,
        gradient=lambda p: np.array([2.0*(p[0] - 2.0)]),
        initial_parameters=[0.0],
        projection=project_nonnegative,
        learning_rate=0.1,
        iterations=1000,
        tolerance=1e-8,
    )
    assert result["parameters"][0] == pytest.approx(2.0, abs=1e-5)
    assert result["parameters"][0] >= 0


def test_projection_rejects_nonfinite_values():
    with pytest.raises(ValueError, match="finite"):
        project_nonnegative([np.nan])
