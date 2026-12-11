"""Gaussian diffusion schedules and transition calculations."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray


def _validate_betas(betas: ArrayLike) -> NDArray[np.float64]:
    values = np.asarray(betas, dtype=float)
    if values.ndim != 1 or values.size < 2:
        raise ValueError("betas must be a one-dimensional array with at least two steps")
    if np.any(~np.isfinite(values)) or np.any(values <= 0) or np.any(values >= 1):
        raise ValueError("every beta must be finite and strictly between zero and one")
    return values


def linear_beta_schedule(
    num_steps: int, beta_start: float = 1e-4, beta_end: float = 0.02
) -> NDArray[np.float64]:
    """Create a linearly spaced DDPM variance schedule."""
    if num_steps < 2:
        raise ValueError("num_steps must be at least two")
    if not (0 < beta_start <= beta_end < 1):
        raise ValueError("require 0 < beta_start <= beta_end < 1")
    return np.linspace(beta_start, beta_end, num_steps, dtype=float)


def cosine_beta_schedule(
    num_steps: int, offset: float = 0.008, max_beta: float = 0.999
) -> NDArray[np.float64]:
    """Create clipped betas from a cosine cumulative-alpha schedule."""
    if num_steps < 2:
        raise ValueError("num_steps must be at least two")
    if offset < 0 or not np.isfinite(offset) or not (0 < max_beta < 1):
        raise ValueError("offset must be non-negative and max_beta must be in (0, 1)")

    def alpha_bar(time_fraction: float) -> float:
        angle = ((time_fraction + offset) / (1.0 + offset)) * np.pi / 2.0
        return float(np.cos(angle) ** 2)

    values = []
    for step in range(num_steps):
        current = alpha_bar(step / num_steps)
        following = alpha_bar((step + 1) / num_steps)
        values.append(min(1.0 - following / current, max_beta))
    return np.asarray(values, dtype=float)


def _broadcast_coefficients(
    values: NDArray[np.float64], timesteps: ArrayLike, betas: NDArray[np.float64]
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    t = np.asarray(timesteps, dtype=int)
    if values.ndim == 1:
        if t.ndim == 0:
            t = t.reshape(1)
        if t.shape != (1,):
            raise ValueError("a one-dimensional sample requires one scalar timestep")
        needs_squeeze = True
        batch_size = 1
    else:
        needs_squeeze = False
        batch_size = values.shape[0]
        if t.ndim == 0:
            t = np.full(batch_size, int(t), dtype=int)
        if t.shape != (batch_size,):
            raise ValueError("timesteps must be scalar or have one value per batch row")
    if np.any(t < 0) or np.any(t >= betas.size):
        raise ValueError("timestep is outside the beta schedule")
    alpha_bar = np.cumprod(1.0 - betas)
    signal = np.sqrt(alpha_bar[t])
    noise = np.sqrt(1.0 - alpha_bar[t])
    shape = (batch_size,) + (1,) * (values.ndim - 1)
    signal = signal.reshape(shape)
    noise = noise.reshape(shape)
    if needs_squeeze:
        return signal[0], noise[0]
    return signal, noise


def forward_diffusion_sample(
    clean: ArrayLike,
    timesteps: ArrayLike,
    betas: ArrayLike,
    noise: ArrayLike | None = None,
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Sample x_t = sqrt(alpha_bar_t)x_0 + sqrt(1-alpha_bar_t)epsilon."""
    x0 = np.asarray(clean, dtype=float)
    if x0.ndim == 0 or x0.size == 0 or np.any(~np.isfinite(x0)):
        raise ValueError("clean data must be a non-empty finite array")
    schedule = _validate_betas(betas)
    epsilon = (
        np.random.default_rng(0).normal(size=x0.shape)
        if noise is None else np.asarray(noise, dtype=float)
    )
    if epsilon.shape != x0.shape or np.any(~np.isfinite(epsilon)):
        raise ValueError("noise must be finite and have the same shape as clean data")
    signal, noise_scale = _broadcast_coefficients(x0, timesteps, schedule)
    return signal * x0 + noise_scale * epsilon, epsilon


def predict_clean_from_noise(
    noisy: ArrayLike, timesteps: ArrayLike, predicted_noise: ArrayLike, betas: ArrayLike
) -> NDArray[np.float64]:
    """Rearrange the forward marginal to estimate x_0 from x_t and epsilon."""
    x_t = np.asarray(noisy, dtype=float)
    epsilon = np.asarray(predicted_noise, dtype=float)
    if x_t.shape != epsilon.shape or np.any(~np.isfinite(x_t)) or np.any(~np.isfinite(epsilon)):
        raise ValueError("noisy data and predicted noise must be finite and same-shaped")
    schedule = _validate_betas(betas)
    signal, noise_scale = _broadcast_coefficients(x_t, timesteps, schedule)
    return (x_t - noise_scale * epsilon) / signal


def ddpm_reverse_mean(
    noisy: ArrayLike, predicted_noise: ArrayLike, timestep: int, betas: ArrayLike
) -> NDArray[np.float64]:
    """Calculate the DDPM reverse posterior mean for an epsilon prediction."""
    x_t = np.asarray(noisy, dtype=float)
    epsilon = np.asarray(predicted_noise, dtype=float)
    if (
        x_t.shape != epsilon.shape or x_t.ndim == 0
        or np.any(~np.isfinite(x_t)) or np.any(~np.isfinite(epsilon))
    ):
        raise ValueError("noisy data and predicted noise must be finite and same-shaped")
    schedule = _validate_betas(betas)
    if timestep < 0 or timestep >= schedule.size:
        raise ValueError("timestep is outside the beta schedule")
    alphas = 1.0 - schedule
    alpha_bars = np.cumprod(alphas)
    coefficient = schedule[timestep] / np.sqrt(1.0 - alpha_bars[timestep])
    return (x_t - coefficient * epsilon) / np.sqrt(alphas[timestep])


def ddpm_reverse_step(
    noisy: ArrayLike,
    predicted_noise: ArrayLike,
    timestep: int,
    betas: ArrayLike,
    random_state: int | np.random.Generator | None = 0,
) -> NDArray[np.float64]:
    """Draw one ancestral DDPM reverse step using the posterior variance."""
    x_t = np.asarray(noisy, dtype=float)
    schedule = _validate_betas(betas)
    mean = ddpm_reverse_mean(x_t, predicted_noise, timestep, schedule)
    if timestep == 0:
        return mean
    alphas = 1.0 - schedule
    alpha_bars = np.cumprod(alphas)
    previous_alpha_bar = alpha_bars[timestep - 1]
    posterior_variance = (
        schedule[timestep] * (1.0 - previous_alpha_bar) / (1.0 - alpha_bars[timestep])
    )
    rng = (
        random_state if isinstance(random_state, np.random.Generator)
        else np.random.default_rng(random_state)
    )
    return mean + np.sqrt(posterior_variance) * rng.normal(size=x_t.shape)
