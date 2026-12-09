"""Deterministic synthetic causal data-generating processes."""
from __future__ import annotations
from dataclasses import dataclass
import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]

@dataclass(frozen=True)
class CausalSimulation:
    """Observed data and known counterfactual outcomes from a simulation.

    X contains pre-treatment covariates. treatment and outcome are observed.
    y0 and y1 are available only because this is simulated data; real
    observational data do not reveal both potential outcomes for a unit.
    """
    X: FloatArray
    treatment: NDArray[np.int64]
    outcome: FloatArray
    propensity: FloatArray
    y0: FloatArray
    y1: FloatArray
    true_ate: float

def _sigmoid(values: FloatArray) -> FloatArray:
    """Numerically stable logistic transform."""
    positive = values >= 0
    result = np.empty_like(values, dtype=float)
    result[positive] = 1.0 / (1.0 + np.exp(-values[positive]))
    exp_values = np.exp(values[~positive])
    result[~positive] = exp_values / (1.0 + exp_values)
    return result

def make_confounded_data(
    n: int = 3000, *, seed: int = 1301, treatment_effect: float = 2.0,
    confounding_strength: float = 1.0,
) -> CausalSimulation:
    """Generate binary-treatment data with a measured common cause.

    A pre-treatment covariate affects treatment assignment and outcome. The
    constant treatment effect is known exactly. The generator is for teaching
    and tests, not a model of any real population.
    """
    if isinstance(n, bool) or not isinstance(n, int) or n < 20:
        raise ValueError("n must be an integer of at least 20")
    if not np.isfinite(treatment_effect):
        raise ValueError("treatment_effect must be finite")
    if not np.isfinite(confounding_strength) or confounding_strength < 0:
        raise ValueError("confounding_strength must be finite and non-negative")
    rng = np.random.default_rng(seed)
    x1, x2 = rng.normal(size=n), rng.normal(size=n)
    X = np.column_stack((x1, x2))
    propensity = _sigmoid(-0.25 + confounding_strength * (0.9 * x1 - 0.65 * x2))
    treatment = rng.binomial(1, propensity).astype(np.int64)
    baseline = 1.2 + 1.1 * x1 - 0.8 * x2 + rng.normal(scale=1.0, size=n)
    y0, y1 = baseline, baseline + treatment_effect
    outcome = np.where(treatment == 1, y1, y0)
    return CausalSimulation(
        X=X.astype(float), treatment=treatment, outcome=outcome.astype(float),
        propensity=propensity.astype(float), y0=y0.astype(float), y1=y1.astype(float),
        true_ate=float(treatment_effect),
    )
