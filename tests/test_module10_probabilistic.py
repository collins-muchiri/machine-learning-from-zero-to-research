import numpy as np
import pytest

from module10 import (
    beta_binomial_posterior,
    bernoulli_log_likelihood,
    brier_score,
    conformal_quantile,
    gaussian_negative_log_likelihood,
    log_loss_binary,
    split_conformal_interval,
)


def test_bernoulli_log_likelihood_matches_hand_calculation():
    assert bernoulli_log_likelihood(7, 3, 0.7) == pytest.approx(7*np.log(.7)+3*np.log(.3))


def test_bernoulli_log_likelihood_rejects_invalid_inputs():
    with pytest.raises(ValueError):
        bernoulli_log_likelihood(-1, 3, .5)
    with pytest.raises(ValueError):
        bernoulli_log_likelihood(2, 1, 1.0)


def test_beta_binomial_update():
    a, b, mean = beta_binomial_posterior(2, 2, 7, 3)
    assert (a, b, mean) == pytest.approx((9, 5, 9/14))
    with pytest.raises(ValueError):
        beta_binomial_posterior(0, 2, 1, 1)


def test_binary_probability_scores():
    assert brier_score([1], [.8]) == pytest.approx(.04)
    assert log_loss_binary([1], [.8]) == pytest.approx(-np.log(.8))
    with pytest.raises(ValueError):
        brier_score([1, 0], [.5])
    with pytest.raises(ValueError):
        log_loss_binary([2], [.5])


def test_gaussian_negative_log_likelihood_validates_scale():
    score = gaussian_negative_log_likelihood([0], [0], [1])
    assert score == pytest.approx(.5*np.log(2*np.pi))
    with pytest.raises(ValueError):
        gaussian_negative_log_likelihood([0], [0], [0])


def test_conformal_quantile_and_intervals():
    residuals = [1, 1, 2, 2, 3, 4, 5, 6, 8]
    assert conformal_quantile(residuals, .2) == 6
    lower, upper = split_conformal_interval([20, 30], residuals, .2)
    assert np.allclose(lower, [14, 24])
    assert np.allclose(upper, [26, 36])
    with pytest.raises(ValueError):
        conformal_quantile([], .1)


def test_conformal_quantile_is_infinite_when_required_order_statistic_is_unavailable():
    # With n=2 and alpha=0.1, ceil((n + 1) * (1 - alpha)) = 3 > n.
    residuals = [0.2, 0.5]
    assert np.isposinf(conformal_quantile(residuals, miscoverage=0.1))

    lower, upper = split_conformal_interval([10.0, 20.0], residuals, miscoverage=0.1)
    assert np.isneginf(lower).all()
    assert np.isposinf(upper).all()
