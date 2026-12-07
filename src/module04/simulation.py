"""Reproducible simulation and bootstrap utilities."""
import numpy as np

def monte_carlo_probability(event, draws=10000, seed=42):
    """Estimate an event probability from a boolean function of random draws."""
    if not isinstance(draws, int) or draws <= 0:
        raise ValueError("draws must be a positive integer")
    rng = np.random.default_rng(seed)
    outcomes = np.asarray(event(rng, draws), dtype=bool)
    if outcomes.shape != (draws,):
        raise ValueError("event must return one boolean outcome per draw")
    return float(outcomes.mean())

def sampling_distribution(sample_function, population, repetitions=1000, sample_size=30, seed=42):
    """Return repeated sample statistics; sampling is with replacement."""
    population = np.asarray(population, dtype=float)
    if population.ndim != 1 or population.size == 0 or not np.isfinite(population).all():
        raise ValueError("population must be a non-empty finite vector")
    if not isinstance(repetitions, int) or repetitions <= 0:
        raise ValueError("repetitions must be positive")
    if not isinstance(sample_size, int) or not 1 <= sample_size:
        raise ValueError("sample_size must be positive")
    rng = np.random.default_rng(seed)
    values = []
    for _ in range(repetitions):
        sample = rng.choice(population, size=sample_size, replace=True)
        value = float(sample_function(sample))
        if not np.isfinite(value):
            raise ValueError("sample_function must return finite values")
        values.append(value)
    return np.asarray(values)

def bootstrap_mean(data, repetitions=2000, confidence=0.95, seed=42):
    """Percentile bootstrap interval for a sample mean."""
    data = np.asarray(data, dtype=float)
    if data.ndim != 1 or data.size < 2 or not np.isfinite(data).all():
        raise ValueError("data must contain at least two finite observations")
    if not isinstance(repetitions, int) or repetitions < 100:
        raise ValueError("repetitions must be an integer of at least 100")
    if not 0 < confidence < 1:
        raise ValueError("confidence must be between zero and one")
    rng = np.random.default_rng(seed)
    indices = rng.integers(0, data.size, size=(repetitions, data.size))
    means = data[indices].mean(axis=1)
    alpha = 1-confidence
    return tuple(float(v) for v in np.quantile(means, [alpha/2, 1-alpha/2]))
