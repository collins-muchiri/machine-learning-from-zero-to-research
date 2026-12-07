import pytest
from module04.bayesian import beta_binomial_update, gamma_poisson_update

def test_beta_binomial_update():
    assert beta_binomial_update(2, 2, 18, 24) == (20, 8)

def test_gamma_poisson_update_uses_rate_parameterisation():
    assert gamma_poisson_update(2, 1, [3, 4, 2, 5]) == (16.0, 5)

def test_beta_binomial_validation():
    with pytest.raises(ValueError):
        beta_binomial_update(0, 2, 1, 3)
    with pytest.raises(ValueError):
        beta_binomial_update(2, 2, 4, 3)

def test_gamma_poisson_validation():
    with pytest.raises(ValueError):
        gamma_poisson_update(2, 0, [1, 2])
    with pytest.raises(ValueError):
        gamma_poisson_update(2, 1, [1, -1])
