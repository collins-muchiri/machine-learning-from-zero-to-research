import numpy as np
import pytest
from module13.estimators import (
    aipw_ate, cross_fitted_aipw_ate, difference_in_differences,
    difference_in_means, ipw_ate, sharp_rdd_local_linear, wald_iv_late,
)
from module13.simulation import make_confounded_data

def test_difference_in_means_and_binary_validation():
    assert difference_in_means([4, 6, 2, 4], [1, 1, 0, 0]) == pytest.approx(2.0)
    with pytest.raises(ValueError, match="0 and 1"):
        difference_in_means([1, 2], [0, 2])

def test_ipw_recovers_effect_with_oracle_propensities():
    sim = make_confounded_data(12000, seed=9, treatment_effect=2.5)
    assert ipw_ate(sim.outcome, sim.treatment, sim.propensity) == pytest.approx(sim.true_ate, abs=0.12)

def test_aipw_with_oracle_nuisance_predictions():
    sim = make_confounded_data(1000, seed=11, treatment_effect=1.75)
    estimate = aipw_ate(sim.outcome, sim.treatment, sim.propensity, sim.y0, sim.y1)
    assert estimate == pytest.approx(sim.true_ate, abs=1e-10)

def test_cross_fitted_aipw_is_finite_and_close_to_truth():
    sim = make_confounded_data(5000, seed=12, treatment_effect=2.0)
    estimate = cross_fitted_aipw_ate(sim.X, sim.treatment, sim.outcome, n_splits=5)
    assert np.isfinite(estimate)
    assert estimate == pytest.approx(sim.true_ate, abs=0.25)

def test_wald_iv_and_did_known_contrasts():
    z = np.tile([0, 1], 100)
    assert wald_iv_late(3.0 + 2.0*z, z, z) == pytest.approx(2.0)
    did = difference_in_differences(
        [10, 12, 11, 13, 10, 15, 14, 19],
        [0, 0, 0, 0, 1, 1, 1, 1], [0, 0, 1, 1, 0, 0, 1, 1],
    )
    assert did == pytest.approx(3.0)

def test_sharp_rdd_returns_intercept_discontinuity():
    running = np.linspace(-1, 1, 101)
    outcome = 2 + 0.5*running + 4*(running >= 0)
    assert sharp_rdd_local_linear(outcome, running, bandwidth=0.8) == pytest.approx(4.0, abs=1e-10)

def test_invalid_propensity_and_empty_rdd_bandwidth_fail():
    with pytest.raises(ValueError):
        ipw_ate([1, 2], [0, 1], [0, 1])
    with pytest.raises(ValueError):
        sharp_rdd_local_linear([1, 2], [-1, 1], bandwidth=0.2)
