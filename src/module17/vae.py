"""Diagonal-Gaussian calculations for variational autoencoders."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray


def _finite_array(values: ArrayLike, name: str) -> NDArray[np.float64]:
    array = np.asarray(values, dtype=float)
    if np.any(~np.isfinite(array)):
        raise ValueError(f"{name} must contain only finite values")
    return array


def diagonal_gaussian_kl(
    mean: ArrayLike,
    log_variance: ArrayLike,
    prior_mean: ArrayLike = 0.0,
    prior_log_variance: ArrayLike = 0.0,
) -> NDArray[np.float64]:
    """KL divergence per example for diagonal Gaussian distributions.

    The last axis is the latent dimension. Leading axes identify examples.
    """
    mu = _finite_array(mean, "mean")
    log_var = _finite_array(log_variance, "log_variance")
    prior_mu = _finite_array(prior_mean, "prior_mean")
    prior_log_var = _finite_array(prior_log_variance, "prior_log_variance")
    if mu.shape != log_var.shape or mu.ndim == 0:
        raise ValueError("mean and log_variance must have the same non-scalar shape")
    if np.any(log_var < -60) or np.any(log_var > 60):
        raise ValueError("log_variance values must be between -60 and 60")
    if np.any(prior_log_var < -60) or np.any(prior_log_var > 60):
        raise ValueError("prior_log_variance values must be between -60 and 60")
    variance_ratio = np.exp(log_var - prior_log_var)
    mean_term = np.square(mu - prior_mu) * np.exp(-prior_log_var)
    return 0.5 * np.sum(
        prior_log_var - log_var + variance_ratio + mean_term - 1.0, axis=-1
    )


def diagonal_gaussian_log_prob(
    values: ArrayLike, mean: ArrayLike, log_variance: ArrayLike
) -> NDArray[np.float64]:
    """Log density per example for a diagonal multivariate Gaussian."""
    x = _finite_array(values, "values")
    mu = _finite_array(mean, "mean")
    log_var = _finite_array(log_variance, "log_variance")
    if x.shape != mu.shape or x.shape != log_var.shape or x.ndim == 0:
        raise ValueError("values, mean and log_variance must have the same non-scalar shape")
    if np.any(log_var < -60) or np.any(log_var > 60):
        raise ValueError("log_variance values must be between -60 and 60")
    log_density = -0.5 * (
        np.log(2.0 * np.pi) + log_var + np.square(x - mu) * np.exp(-log_var)
    )
    return np.sum(log_density, axis=-1)


def reparameterize(
    mean: ArrayLike,
    log_variance: ArrayLike,
    random_state: int | np.random.Generator | None = 0,
) -> NDArray[np.float64]:
    """Draw z = mean + exp(0.5 * log_variance) * epsilon."""
    mu = _finite_array(mean, "mean")
    log_var = _finite_array(log_variance, "log_variance")
    if mu.shape != log_var.shape:
        raise ValueError("mean and log_variance must have the same shape")
    if np.any(log_var < -60) or np.any(log_var > 60):
        raise ValueError("log_variance values must be between -60 and 60")
    rng = (
        random_state if isinstance(random_state, np.random.Generator)
        else np.random.default_rng(random_state)
    )
    noise = rng.normal(size=mu.shape)
    return mu + np.exp(0.5 * log_var) * noise
