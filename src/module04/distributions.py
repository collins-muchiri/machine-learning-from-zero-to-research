"""Probability mass and density functions with explicit parameter checks."""
import math
import numpy as np

def _integer(value, name):
    if isinstance(value, bool) or int(value) != value or value < 0:
        raise ValueError(f"{name} must be a non-negative integer")
    return int(value)

def binomial_pmf(k, n, p):
    """P(X=k) for X~Binomial(n,p)."""
    k, n = _integer(k, "k"), _integer(n, "n")
    p = float(p)
    if k > n or not 0 <= p <= 1:
        raise ValueError("require k <= n and 0 <= p <= 1")
    return math.comb(n, k) * p**k * (1-p)**(n-k)

def poisson_pmf(k, rate):
    """P(X=k) for X~Poisson(rate)."""
    k = _integer(k, "k")
    rate = float(rate)
    if not math.isfinite(rate) or rate < 0:
        raise ValueError("rate must be finite and non-negative")
    if rate == 0:
        return 1.0 if k == 0 else 0.0
    return math.exp(-rate + k*math.log(rate) - math.lgamma(k+1))

def normal_pdf(x, mean=0.0, standard_deviation=1.0):
    """Normal probability density; density height is not point probability."""
    x = np.asarray(x, dtype=float)
    mean, sd = float(mean), float(standard_deviation)
    if not np.isfinite(x).all() or not math.isfinite(mean):
        raise ValueError("x and mean must be finite")
    if not math.isfinite(sd) or sd <= 0:
        raise ValueError("standard_deviation must be positive and finite")
    result = np.exp(-0.5*((x-mean)/sd)**2) / (sd*math.sqrt(2*math.pi))
    return float(result) if result.ndim == 0 else result
