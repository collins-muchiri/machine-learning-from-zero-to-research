"""Small, validated probability and uncertainty utilities for Module 10."""

import math
import numpy as np


def bernoulli_log_likelihood(successes: int, failures: int, probability: float) -> float:
    """Return the Bernoulli log likelihood, omitting the constant combinatorial term.

    Args:
        successes: Number of observed successes (non-negative integer).
        failures: Number of observed failures (non-negative integer).
        probability: Proposed success probability strictly between zero and one.

    Returns:
        The log likelihood for the observed counts at the proposed probability.
    """
    if not isinstance(successes, (int, np.integer)) or not isinstance(failures, (int, np.integer)):
        raise ValueError("successes and failures must be integers")
    if successes < 0 or failures < 0 or successes + failures == 0:
        raise ValueError("counts must be non-negative and have a positive total")
    if not 0 < probability < 1:
        raise ValueError("probability must be strictly between zero and one")
    return float(successes * math.log(probability) + failures * math.log1p(-probability))


def beta_binomial_posterior(a: float, b: float, successes: int, failures: int) -> tuple[float, float, float]:
    """Update a Beta prior with Binomial observations and return parameters and mean."""
    if a <= 0 or b <= 0:
        raise ValueError("Beta prior parameters must be positive")
    if not isinstance(successes, (int, np.integer)) or not isinstance(failures, (int, np.integer)):
        raise ValueError("counts must be integers")
    if successes < 0 or failures < 0:
        raise ValueError("counts must be non-negative")
    post_a, post_b = float(a + successes), float(b + failures)
    return post_a, post_b, post_a / (post_a + post_b)


def brier_score(y_true, probabilities) -> float:
    """Calculate mean squared error for binary probability forecasts."""
    y = np.asarray(y_true, dtype=float)
    p = np.asarray(probabilities, dtype=float)
    if y.ndim != 1 or p.ndim != 1 or y.size == 0 or y.shape != p.shape:
        raise ValueError("inputs must be non-empty one-dimensional arrays of equal length")
    if not np.isin(y, [0.0, 1.0]).all():
        raise ValueError("y_true must contain only zero and one")
    if not np.isfinite(p).all() or ((p < 0) | (p > 1)).any():
        raise ValueError("probabilities must be finite values between zero and one")
    return float(np.mean((p - y) ** 2))


def log_loss_binary(y_true, probabilities, epsilon: float = 1e-15) -> float:
    """Calculate binary log loss with clipping to avoid log(0)."""
    y = np.asarray(y_true, dtype=float)
    p = np.asarray(probabilities, dtype=float)
    if y.ndim != 1 or p.ndim != 1 or y.size == 0 or y.shape != p.shape:
        raise ValueError("inputs must be non-empty one-dimensional arrays of equal length")
    if not np.isin(y, [0.0, 1.0]).all():
        raise ValueError("y_true must contain only zero and one")
    if not np.isfinite(p).all() or ((p < 0) | (p > 1)).any():
        raise ValueError("probabilities must be finite values between zero and one")
    p = np.clip(p, epsilon, 1 - epsilon)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log1p(-p)))


def gaussian_negative_log_likelihood(y_true, mean, standard_deviation) -> float:
    """Return mean Gaussian negative log likelihood for predictive means and scales."""
    y = np.asarray(y_true, dtype=float)
    mu = np.asarray(mean, dtype=float)
    sigma = np.asarray(standard_deviation, dtype=float)
    if y.ndim != 1 or y.size == 0 or y.shape != mu.shape or y.shape != sigma.shape:
        raise ValueError("y_true, mean and standard_deviation must be equal-length vectors")
    if not np.isfinite(y).all() or not np.isfinite(mu).all() or not np.isfinite(sigma).all():
        raise ValueError("inputs must be finite")
    if (sigma <= 0).any():
        raise ValueError("standard deviations must be positive")
    return float(np.mean(0.5 * np.log(2 * np.pi * sigma**2) + 0.5 * ((y - mu) / sigma) ** 2))


def conformal_quantile(calibration_residuals, miscoverage: float = 0.1) -> float:
    """Return the finite-sample split-conformal absolute-residual threshold."""
    residuals = np.asarray(calibration_residuals, dtype=float)
    if residuals.ndim != 1 or residuals.size == 0 or not np.isfinite(residuals).all():
        raise ValueError("calibration_residuals must be a non-empty finite vector")
    if (residuals < 0).any():
        raise ValueError("absolute residuals cannot be negative")
    if not 0 < miscoverage < 1:
        raise ValueError("miscoverage must be strictly between zero and one")
    rank = int(math.ceil((residuals.size + 1) * (1 - miscoverage)))
    if rank > residuals.size:
        # The (n + 1)th order statistic is +infinity. Capping the rank at
        # n would produce a finite interval and invalidate the guarantee.
        return float("inf")
    return float(np.sort(residuals)[rank - 1])


def split_conformal_interval(predictions, calibration_residuals, miscoverage: float = 0.1):
    """Build symmetric split-conformal intervals around supplied point predictions."""
    pred = np.asarray(predictions, dtype=float)
    if pred.ndim != 1 or not np.isfinite(pred).all():
        raise ValueError("predictions must be a finite one-dimensional vector")
    q = conformal_quantile(calibration_residuals, miscoverage)
    return pred - q, pred + q
