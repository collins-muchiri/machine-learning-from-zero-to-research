import numpy as np
import pytest
from module04.distributions import binomial_pmf, normal_pdf, poisson_pmf

def test_binomial_pmf_and_normalisation():
    values = [binomial_pmf(k, 10, 0.3) for k in range(11)]
    assert sum(values) == pytest.approx(1.0)
    assert binomial_pmf(3, 10, 0.3) > 0

def test_poisson_pmf_and_zero_rate():
    assert poisson_pmf(0, 0) == 1
    assert poisson_pmf(2, 0) == 0
    assert sum(poisson_pmf(k, 4) for k in range(40)) == pytest.approx(1.0, abs=1e-8)

def test_normal_pdf_scalar_and_vector():
    assert normal_pdf(0) == pytest.approx(1 / np.sqrt(2*np.pi))
    assert normal_pdf(np.array([-1, 0, 1])).shape == (3,)

def test_distribution_validation():
    with pytest.raises(ValueError):
        binomial_pmf(4, 3, 0.5)
    with pytest.raises(ValueError):
        poisson_pmf(1, -1)
    with pytest.raises(ValueError):
        normal_pdf(0, standard_deviation=0)
