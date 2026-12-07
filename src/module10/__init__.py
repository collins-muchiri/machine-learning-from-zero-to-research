"""Teaching utilities for advanced statistical and probabilistic learning."""

from .probabilistic import (
    beta_binomial_posterior,
    bernoulli_log_likelihood,
    brier_score,
    conformal_quantile,
    gaussian_negative_log_likelihood,
    log_loss_binary,
    split_conformal_interval,
)

__all__ = [
    "beta_binomial_posterior", "bernoulli_log_likelihood", "brier_score",
    "conformal_quantile", "gaussian_negative_log_likelihood",
    "log_loss_binary", "split_conformal_interval",
]
