import numpy as np
import pytest
from module04.simulation import bootstrap_mean, monte_carlo_probability, sampling_distribution

def test_monte_carlo_is_reproducible_and_close():
    event = lambda rng, n: rng.random(n) < 0.25
    a = monte_carlo_probability(event, draws=50000, seed=7)
    b = monte_carlo_probability(event, draws=50000, seed=7)
    assert a == b
    assert a == pytest.approx(0.25, abs=0.015)

def test_sampling_distribution_shape_and_reproducibility():
    data = np.arange(10)
    a = sampling_distribution(np.mean, data, repetitions=100, sample_size=5, seed=4)
    b = sampling_distribution(np.mean, data, repetitions=100, sample_size=5, seed=4)
    assert a.shape == (100,)
    assert np.array_equal(a, b)

def test_bootstrap_interval_contains_sample_mean():
    interval = bootstrap_mean([1, 2, 3, 4, 5], repetitions=1000, seed=2)
    assert interval[0] < 3 < interval[1]

def test_bootstrap_rejects_invalid_data():
    with pytest.raises(ValueError):
        bootstrap_mean([1])
