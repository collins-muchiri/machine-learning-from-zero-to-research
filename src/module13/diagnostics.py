"""Overlap and covariate-balance diagnostics for causal analyses."""
from __future__ import annotations
import numpy as np
from numpy.typing import NDArray
from module13.validation import as_matrix, as_vector, validate_same_length

FloatArray = NDArray[np.float64]

def effective_sample_size(weights: object) -> float:
    """Return (sum of weights squared) / sum of squared weights."""
    w = as_vector(weights, "weights")
    if np.any(w < 0):
        raise ValueError("weights must be non-negative")
    denominator = float(np.square(w).sum())
    if denominator == 0:
        raise ValueError("weights must have a positive sum of squares")
    return float(w.sum() ** 2 / denominator)

def standardized_mean_differences(
    covariates: object, treatment: object, *, weights: object | None = None,
) -> FloatArray:
    """Return one weighted mean difference per covariate.

    The scale is the unweighted pooled within-group standard deviation.
    Zero-variance covariates receive 0 for equal means and signed infinity
    otherwise, so undefined balance is not silently reported as zero.
    """
    X = as_matrix(covariates)
    a = as_vector(treatment, "treatment", binary=True)
    validate_same_length(X=X, treatment=a)
    if not np.any(a == 0) or not np.any(a == 1):
        raise ValueError("both treatment groups must be represented")
    if np.sum(a == 0) < 2 or np.sum(a == 1) < 2:
        raise ValueError("each treatment group needs at least two observations")
    w = np.ones(X.shape[0]) if weights is None else as_vector(weights, "weights")
    validate_same_length(X=X, weights=w)
    if np.any(w < 0):
        raise ValueError("weights must be non-negative")
    x0, x1 = X[a == 0], X[a == 1]
    w0, w1 = w[a == 0], w[a == 1]
    if w0.sum() == 0 or w1.sum() == 0:
        raise ValueError("each group must have a positive total weight")
    result = np.empty(X.shape[1], dtype=float)
    for j in range(X.shape[1]):
        pooled_var = (x0[:, j].var(ddof=1) + x1[:, j].var(ddof=1)) / 2.0
        difference = float(np.average(x1[:, j], weights=w1) - np.average(x0[:, j], weights=w0))
        if np.isclose(pooled_var, 0.0):
            result[j] = 0.0 if np.isclose(difference, 0.0) else np.sign(difference) * np.inf
        else:
            result[j] = difference / np.sqrt(pooled_var)
    return result

def overlap_report(propensity: object, treatment: object, *, clip: float = 0.01) -> dict[str, float]:
    """Summarise propensity overlap and arm-specific IPW effective sample size."""
    e = as_vector(propensity, "propensity")
    a = as_vector(treatment, "treatment", binary=True)
    validate_same_length(propensity=e, treatment=a)
    if np.any((e <= 0) | (e >= 1)):
        raise ValueError("propensity scores must lie strictly between 0 and 1")
    if not 0 < clip < 0.5:
        raise ValueError("clip must be between 0 and 0.5")
    if not np.any(a == 0) or not np.any(a == 1):
        raise ValueError("both treatment groups must be represented")
    e = np.clip(e, clip, 1.0 - clip)
    w1, w0 = 1.0 / e[a == 1], 1.0 / (1.0 - e[a == 0])
    return {
        "propensity_min": float(e.min()), "propensity_max": float(e.max()),
        "treated_ess": effective_sample_size(w1), "control_ess": effective_sample_size(w0),
        "n_treated": float(np.sum(a == 1)), "n_control": float(np.sum(a == 0)),
    }
