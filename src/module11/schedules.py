"""Deterministic learning-rate schedules."""

import numpy as np


def _validate_step(step: int) -> None:
    if isinstance(step, bool) or not isinstance(step, (int, np.integer)) or step < 0:
        raise ValueError("step must be a non-negative integer")


def constant_schedule(initial_rate: float, step: int = 0) -> float:
    """Return an unchanged learning rate."""
    _validate_step(step)
    if not np.isfinite(initial_rate) or initial_rate <= 0:
        raise ValueError("initial_rate must be finite and positive")
    return float(initial_rate)


def exponential_decay(initial_rate: float, decay_rate: float, step: int) -> float:
    """Return initial_rate * exp(-decay_rate * step)."""
    _validate_step(step)
    if not np.isfinite(initial_rate) or initial_rate <= 0:
        raise ValueError("initial_rate must be finite and positive")
    if not np.isfinite(decay_rate) or decay_rate < 0:
        raise ValueError("decay_rate must be finite and non-negative")
    return float(initial_rate * np.exp(-decay_rate * step))


def step_decay(initial_rate: float, drop: float, steps_per_drop: int, step: int) -> float:
    """Reduce the learning rate by drop after each full interval."""
    _validate_step(step)
    if not np.isfinite(initial_rate) or initial_rate <= 0:
        raise ValueError("initial_rate must be finite and positive")
    if not np.isfinite(drop) or not 0 < drop <= 1:
        raise ValueError("drop must be in the interval (0, 1]")
    if isinstance(steps_per_drop, bool) or not isinstance(steps_per_drop, int) or steps_per_drop <= 0:
        raise ValueError("steps_per_drop must be a positive integer")
    return float(initial_rate * drop ** (step // steps_per_drop))


def cosine_decay(
    initial_rate: float, minimum_rate: float, step: int, total_steps: int
) -> float:
    """Return a half-cosine decay from initial_rate to minimum_rate."""
    _validate_step(step)
    if isinstance(total_steps, bool) or not isinstance(total_steps, int) or total_steps <= 0:
        raise ValueError("total_steps must be a positive integer")
    if not np.isfinite(initial_rate) or not np.isfinite(minimum_rate):
        raise ValueError("learning rates must be finite")
    if initial_rate <= 0 or minimum_rate < 0 or minimum_rate > initial_rate:
        raise ValueError("rates must satisfy initial_rate > 0 and 0 <= minimum_rate <= initial_rate")
    fraction = min(step, total_steps) / total_steps
    return float(minimum_rate + 0.5 * (initial_rate - minimum_rate) * (1 + np.cos(np.pi * fraction)))


def linear_warmup_cosine(
    peak_rate: float, minimum_rate: float, step: int, warmup_steps: int, total_steps: int
) -> float:
    """Linearly warm up to peak_rate, then apply cosine decay.

    The total number of steps must exceed the warm-up period. At step zero,
    the returned rate is zero; at warmup_steps, it reaches peak_rate.
    """
    _validate_step(step)
    if isinstance(warmup_steps, bool) or not isinstance(warmup_steps, int) or warmup_steps < 0:
        raise ValueError("warmup_steps must be a non-negative integer")
    if isinstance(total_steps, bool) or not isinstance(total_steps, int) or total_steps <= 0:
        raise ValueError("total_steps must be a positive integer")
    if warmup_steps >= total_steps:
        raise ValueError("warmup_steps must be smaller than total_steps")
    if not np.isfinite(peak_rate) or not np.isfinite(minimum_rate):
        raise ValueError("learning rates must be finite")
    if peak_rate <= 0 or minimum_rate < 0 or minimum_rate > peak_rate:
        raise ValueError("rates must satisfy peak_rate > 0 and 0 <= minimum_rate <= peak_rate")
    if warmup_steps > 0 and step < warmup_steps:
        return float(peak_rate * step / warmup_steps)
    decay_steps = total_steps - warmup_steps
    decay_step = max(0, step - warmup_steps)
    return cosine_decay(peak_rate, minimum_rate, decay_step, decay_steps)
