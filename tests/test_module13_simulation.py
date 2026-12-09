import numpy as np
import pytest
from module13.simulation import make_confounded_data

def test_simulation_is_reproducible_and_contains_truth():
    first = make_confounded_data(100, seed=3, treatment_effect=1.5)
    second = make_confounded_data(100, seed=3, treatment_effect=1.5)
    np.testing.assert_array_equal(first.X, second.X)
    np.testing.assert_array_equal(first.treatment, second.treatment)
    assert first.true_ate == 1.5
    np.testing.assert_allclose(first.y1 - first.y0, 1.5)

def test_simulation_checks_parameters():
    with pytest.raises(ValueError):
        make_confounded_data(10)
    with pytest.raises(ValueError):
        make_confounded_data(100, confounding_strength=-1)
