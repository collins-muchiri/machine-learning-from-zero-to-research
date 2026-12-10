import numpy as np
import pytest
from module13.diagnostics import effective_sample_size, overlap_report, standardized_mean_differences
from module13.simulation import make_confounded_data

def test_effective_sample_size_bounds():
    assert effective_sample_size([1, 1, 1, 1]) == pytest.approx(4.0)
    assert effective_sample_size([1, 0, 0, 0]) == pytest.approx(1.0)

def test_overlap_report_contains_arm_specific_diagnostics():
    sim = make_confounded_data(500, seed=8)
    report = overlap_report(sim.propensity, sim.treatment)
    assert 0 < report["propensity_min"] < report["propensity_max"] < 1
    assert 0 < report["treated_ess"] <= report["n_treated"]

def test_weighted_balance_is_returned_per_feature():
    X, a = np.array([[0, 1], [1, 1], [2, 0], [3, 0]], dtype=float), np.array([0, 0, 1, 1])
    smd = standardized_mean_differences(X, a)
    assert smd.shape == (2,)
    assert smd[0] > 0

def test_diagnostics_reject_negative_weights():
    with pytest.raises(ValueError):
        effective_sample_size([1, -1])
    with pytest.raises(ValueError):
        standardized_mean_differences([[0], [1]], [0, 1], weights=[1, -1])
