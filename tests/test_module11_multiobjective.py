import numpy as np
import pytest

from module11.multiobjective import dominates, pareto_mask


def test_dominance_for_minimisation() -> None:
    assert dominates([1.0, 2.0], [2.0, 3.0])
    assert not dominates([1.0, 3.0], [2.0, 2.0])
    assert not dominates([1.0, 2.0], [1.0, 2.0])


def test_pareto_mask_identifies_non_dominated_rows() -> None:
    values = np.array([[8.0, 10.0], [6.0, 35.0], [5.5, 120.0], [9.0, 50.0]])
    np.testing.assert_array_equal(pareto_mask(values), [True, True, True, False])


def test_duplicate_points_remain_non_dominated() -> None:
    np.testing.assert_array_equal(pareto_mask([[1.0, 1.0], [1.0, 1.0]]), [True, True])


def test_pareto_rejects_non_finite_values() -> None:
    with pytest.raises(ValueError, match="finite"):
        pareto_mask([[1.0, np.inf]])
