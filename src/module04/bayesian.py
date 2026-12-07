"""Conjugate Bayesian updates using rate parameterisation for Gamma."""
import numpy as np

def beta_binomial_update(alpha, beta, successes, trials):
    """Posterior Beta(alpha+successes, beta+failures)."""
    alpha, beta = float(alpha), float(beta)
    if not np.isfinite([alpha, beta]).all() or alpha <= 0 or beta <= 0:
        raise ValueError("beta prior parameters must be positive and finite")
    if isinstance(trials, bool) or int(trials) != trials or trials < 0:
        raise ValueError("trials must be a non-negative integer")
    if isinstance(successes, bool) or int(successes) != successes or not 0 <= successes <= trials:
        raise ValueError("successes must be an integer between zero and trials")
    return alpha + int(successes), beta + int(trials-successes)

def gamma_poisson_update(shape, rate, observations):
    """Posterior Gamma(shape+sum(y), rate+n), with Gamma rate parameterisation."""
    shape, rate = float(shape), float(rate)
    values = np.asarray(observations, dtype=float)
    if not np.isfinite([shape, rate]).all() or shape <= 0 or rate <= 0:
        raise ValueError("Gamma prior shape and rate must be positive and finite")
    if values.ndim != 1 or not np.isfinite(values).all() or (values < 0).any():
        raise ValueError("observations must be a finite non-negative vector")
    if not np.equal(values, np.floor(values)).all():
        raise ValueError("Poisson observations must be integers")
    return shape + float(values.sum()), rate + int(values.size)
