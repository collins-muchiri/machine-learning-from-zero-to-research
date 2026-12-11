"""Stable scalar objectives used in the generative-modelling lessons."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike


def categorical_nll(
    probabilities: ArrayLike, targets: ArrayLike, epsilon: float = 1e-12
) -> float:
    """Mean negative log probability assigned to the observed class IDs."""
    probs = np.asarray(probabilities, dtype=float)
    labels = np.asarray(targets, dtype=int)
    if probs.ndim != 2 or labels.ndim != 1 or probs.shape[0] != labels.shape[0]:
        raise ValueError("probabilities must be 2D and targets must match its rows")
    if probs.shape[0] == 0 or probs.shape[1] < 2:
        raise ValueError("at least one row and two classes are required")
    if np.any(~np.isfinite(probs)) or np.any(probs < 0):
        raise ValueError("probabilities must be finite and non-negative")
    if not np.allclose(probs.sum(axis=1), 1.0, atol=1e-7):
        raise ValueError("each probability row must sum to one")
    if np.any(labels < 0) or np.any(labels >= probs.shape[1]):
        raise ValueError("target class is outside the probability columns")
    if epsilon <= 0 or epsilon >= 1:
        raise ValueError("epsilon must be between zero and one")
    chosen = probs[np.arange(labels.size), labels]
    return float(-np.log(np.clip(chosen, epsilon, 1.0)).mean())


def vae_elbo(
    reconstruction_log_prob: ArrayLike, kl_divergence: ArrayLike, beta: float = 1.0
) -> float:
    """Return the mean beta-ELBO (larger is better).

    Inputs are per-example reconstruction log probabilities and KL terms.
    The function returns E[log p(x|z)] - beta * KL(q(z|x)||p(z)).
    """
    reconstruction = np.asarray(reconstruction_log_prob, dtype=float)
    kl = np.asarray(kl_divergence, dtype=float)
    if reconstruction.shape != kl.shape or reconstruction.size == 0:
        raise ValueError("reconstruction and KL arrays must have the same non-empty shape")
    if np.any(~np.isfinite(reconstruction)) or np.any(~np.isfinite(kl)) or np.any(kl < 0):
        raise ValueError("inputs must be finite and KL values must be non-negative")
    if beta < 0 or not np.isfinite(beta):
        raise ValueError("beta must be finite and non-negative")
    return float(np.mean(reconstruction - beta * kl))


def _softplus(values: ArrayLike) -> np.ndarray:
    array = np.asarray(values, dtype=float)
    if np.any(~np.isfinite(array)):
        raise ValueError("logits must be finite")
    return np.logaddexp(0.0, array)


def gan_discriminator_loss(real_logits: ArrayLike, fake_logits: ArrayLike) -> float:
    """Binary cross-entropy discriminator loss from real and fake logits."""
    real = np.asarray(real_logits, dtype=float)
    fake = np.asarray(fake_logits, dtype=float)
    if real.size == 0 or fake.size == 0:
        raise ValueError("real and fake logits must be non-empty")
    if real.ndim > 2 or fake.ndim > 2:
        raise ValueError("logits must be scalar, vector or matrix batches")
    return float(np.mean(_softplus(-real)) + np.mean(_softplus(fake)))


def gan_generator_nonsaturating_loss(fake_logits: ArrayLike) -> float:
    """Non-saturating generator loss, softplus(-D(G(z)))."""
    fake = np.asarray(fake_logits, dtype=float)
    if fake.size == 0 or fake.ndim > 2:
        raise ValueError("fake logits must be a non-empty scalar, vector or matrix")
    return float(np.mean(_softplus(-fake)))
