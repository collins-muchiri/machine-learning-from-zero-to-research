import pytest
from module04.inference import mean_confidence_interval, one_sample_t_test

def test_mean_confidence_interval_contains_mean():
    mean, low, high = mean_confidence_interval([2, 3, 4, 5, 6])
    assert mean == pytest.approx(4)
    assert low < mean < high

def test_one_sample_t_test():
    statistic, p_value = one_sample_t_test([2, 3, 4, 5, 6], population_mean=0)
    assert statistic > 0
    assert 0 <= p_value <= 1

def test_inference_rejects_too_few_observations():
    with pytest.raises(ValueError):
        mean_confidence_interval([4])
