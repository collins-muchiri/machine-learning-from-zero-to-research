"""Introductory frequentist inference utilities."""
import numpy as np
from scipy import stats

def mean_confidence_interval(data, confidence=0.95):
    """Two-sided Student-t confidence interval for a population mean."""
    values = np.asarray(data, dtype=float)
    if values.ndim != 1 or values.size < 2 or not np.isfinite(values).all():
        raise ValueError("data must contain at least two finite observations")
    if not 0 < confidence < 1:
        raise ValueError("confidence must be between zero and one")
    mean = float(values.mean())
    se = float(stats.sem(values))
    critical = float(stats.t.ppf((1+confidence)/2, df=values.size-1))
    return mean, mean-critical*se, mean+critical*se

def one_sample_t_test(data, population_mean):
    """Return t statistic and two-sided p-value for a one-sample t-test."""
    values = np.asarray(data, dtype=float)
    if values.ndim != 1 or values.size < 2 or not np.isfinite(values).all():
        raise ValueError("data must contain at least two finite observations")
    if not np.isfinite(population_mean):
        raise ValueError("population_mean must be finite")
    result = stats.ttest_1samp(values, popmean=float(population_mean))
    return float(result.statistic), float(result.pvalue)
