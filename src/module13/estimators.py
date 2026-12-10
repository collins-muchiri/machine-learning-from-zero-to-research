"""Transparent estimators for introductory causal inference exercises."""
from __future__ import annotations
from typing import Any, cast
import numpy as np
from numpy.typing import NDArray
from sklearn.base import clone
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import StratifiedKFold
from module13.validation import as_matrix, as_vector, validate_same_length

FloatArray = NDArray[np.float64]

def difference_in_means(outcome: object, treatment: object) -> float:
    """Return treated-minus-control means; observationally, this is only an association."""
    y = as_vector(outcome, "outcome")
    a = as_vector(treatment, "treatment", binary=True)
    validate_same_length(outcome=y, treatment=a)
    if not np.any(a == 1) or not np.any(a == 0):
        raise ValueError("both treatment groups must be represented")
    return float(y[a == 1].mean() - y[a == 0].mean())

def propensity_scores(covariates: object, treatment: object, *, model: object | None = None) -> FloatArray:
    """Fit P(A=1 | X); covariates must be measured before treatment."""
    X = as_matrix(covariates)
    a = as_vector(treatment, "treatment", binary=True)
    validate_same_length(X=X, treatment=a)
    if np.unique(a).size != 2:
        raise ValueError("treatment must contain both 0 and 1")
    estimator: Any = clone(cast(Any, model)) if model is not None else LogisticRegression(max_iter=1000)
    estimator.fit(X, a.astype(int))
    probabilities = np.asarray(estimator.predict_proba(X), dtype=float)
    classes = np.asarray(estimator.classes_)
    treated_columns = np.flatnonzero(classes == 1)
    if treated_columns.size != 1:
        raise ValueError("the fitted model must expose a class-1 probability")
    return probabilities[:, int(treated_columns[0])]

def _clip_propensity(propensity: object, clip: float) -> FloatArray:
    e = as_vector(propensity, "propensity")
    if not 0 < clip < 0.5:
        raise ValueError("clip must be between 0 and 0.5")
    if np.any((e <= 0) | (e >= 1)):
        raise ValueError("propensity scores must lie strictly between 0 and 1")
    return np.clip(e, clip, 1.0 - clip)

def ipw_ate(outcome: object, treatment: object, propensity: object, *, clip: float = 0.01) -> float:
    """Normalised inverse-probability weighted (Hájek-style) ATE contrast.

    Treated weights are 1/e(X), controls 1/(1-e(X)). Clipping stabilises
    extreme scores but changes the estimator and must be reported. Causal
    interpretation still requires consistency, exchangeability and positivity.
    """
    y, a = as_vector(outcome, "outcome"), as_vector(treatment, "treatment", binary=True)
    e = _clip_propensity(propensity, clip)
    validate_same_length(outcome=y, treatment=a, propensity=e)
    treated, control = a == 1, a == 0
    if not treated.any() or not control.any():
        raise ValueError("both treatment groups must be represented")
    return float(
        np.average(y[treated], weights=1.0 / e[treated])
        - np.average(y[control], weights=1.0 / (1.0 - e[control]))
    )

def aipw_ate(
    outcome: object, treatment: object, propensity: object,
    outcome_if_control: object, outcome_if_treated: object, *, clip: float = 0.01,
) -> float:
    """Calculate the augmented inverse-probability weighted ATE score.

    For flexible nuisance learners, supply out-of-fold predictions. Double
    robustness is conditional on the identifying and regularity assumptions;
    this function does not correct unmeasured confounding or poor overlap.
    """
    y, a = as_vector(outcome, "outcome"), as_vector(treatment, "treatment", binary=True)
    e = _clip_propensity(propensity, clip)
    m0 = as_vector(outcome_if_control, "outcome_if_control")
    m1 = as_vector(outcome_if_treated, "outcome_if_treated")
    validate_same_length(outcome=y, treatment=a, propensity=e, outcome_if_control=m0, outcome_if_treated=m1)
    score = m1 - m0 + a * (y - m1) / e - (1.0 - a) * (y - m0) / (1.0 - e)
    return float(score.mean())

def cross_fitted_aipw_ate(
    covariates: object, treatment: object, outcome: object, *,
    propensity_model: Any | None = None, outcome_model: Any | None = None,
    n_splits: int = 5, clip: float = 0.01, random_state: int = 13,
) -> float:
    """Fit propensity and arm-specific outcome models out of fold, then AIPW.

    Defaults are logistic regression for treatment and linear regression for
    outcome. This transparent baseline is not a universal nuisance-model
    choice; inspect overlap and sensitivity to reasonable alternatives.
    """
    X = as_matrix(covariates)
    a, y = as_vector(treatment, "treatment", binary=True), as_vector(outcome, "outcome")
    validate_same_length(X=X, treatment=a, outcome=y)
    if np.unique(a).size != 2:
        raise ValueError("treatment must contain both 0 and 1")
    if isinstance(n_splits, bool) or not isinstance(n_splits, int) or n_splits < 2:
        raise ValueError("n_splits must be an integer of at least 2")
    if np.bincount(a.astype(int)).min() < n_splits:
        raise ValueError("each treatment arm must contain at least n_splits observations")
    p_model = propensity_model if propensity_model is not None else LogisticRegression(max_iter=1000)
    y_model = outcome_model if outcome_model is not None else LinearRegression()
    e_hat, m0_hat, m1_hat = (np.empty(y.size, dtype=float) for _ in range(3))
    splitter = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=random_state)
    for train_idx, test_idx in splitter.split(X, a.astype(int)):
        X_train, X_test = X[train_idx], X[test_idx]
        a_train, y_train = a[train_idx].astype(int), y[train_idx]
        p = clone(p_model).fit(X_train, a_train)
        treated_col = int(np.flatnonzero(p.classes_ == 1)[0])
        e_hat[test_idx] = p.predict_proba(X_test)[:, treated_col]
        for arm, store in ((0, m0_hat), (1, m1_hat)):
            mask = a_train == arm
            if mask.sum() < 2:
                raise ValueError("each training fold needs at least two observations per arm")
            fitted = clone(y_model).fit(X_train[mask], y_train[mask])
            store[test_idx] = fitted.predict(X_test)
    return aipw_ate(y, a, e_hat, m0_hat, m1_hat, clip=clip)

def wald_iv_late(outcome: object, treatment: object, instrument: object) -> float:
    """Return the binary-instrument Wald LATE ratio for compliers."""
    y = as_vector(outcome, "outcome")
    a = as_vector(treatment, "treatment", binary=True)
    z = as_vector(instrument, "instrument", binary=True)
    validate_same_length(outcome=y, treatment=a, instrument=z)
    if not np.any(z == 1) or not np.any(z == 0):
        raise ValueError("both instrument groups must be represented")
    first_stage = float(a[z == 1].mean() - a[z == 0].mean())
    reduced_form = float(y[z == 1].mean() - y[z == 0].mean())
    if np.isclose(first_stage, 0.0):
        raise ValueError("instrument has no empirical first-stage difference")
    return reduced_form / first_stage

def difference_in_differences(outcome: object, treated_group: object, post_period: object) -> float:
    """Return (treated post - treated pre) - (control post - control pre).

    A causal interpretation requires parallel untreated trends, no anticipation,
    stable composition and no treatment spillovers.
    """
    y = as_vector(outcome, "outcome")
    g = as_vector(treated_group, "treated_group", binary=True)
    post = as_vector(post_period, "post_period", binary=True)
    validate_same_length(outcome=y, treated_group=g, post_period=post)
    cells = {(group, period): y[(g == group) & (post == period)] for group in (0, 1) for period in (0, 1)}
    if any(cell.size == 0 for cell in cells.values()):
        raise ValueError("all four group-by-period cells must contain observations")
    return float(cells[(1, 1)].mean() - cells[(1, 0)].mean() - cells[(0, 1)].mean() + cells[(0, 0)].mean())

def sharp_rdd_local_linear(outcome: object, running_variable: object, *, cutoff: float = 0.0, bandwidth: float) -> float:
    """Estimate a sharp RD jump using triangular-kernel local linear fits.

    The result is the fitted right intercept minus the left intercept. A causal
    interpretation requires continuity at the cutoff and no precise sorting.
    Report bandwidth sensitivity; this teaching function does not calculate
    robust standard errors or an optimal bandwidth.
    """
    y, r = as_vector(outcome, "outcome"), as_vector(running_variable, "running_variable")
    validate_same_length(outcome=y, running_variable=r)
    if not np.isfinite(cutoff):
        raise ValueError("cutoff must be finite")
    if not np.isfinite(bandwidth) or bandwidth <= 0:
        raise ValueError("bandwidth must be finite and positive")
    distance = r - cutoff
    inside = np.abs(distance) < bandwidth
    estimates: list[float] = []
    for side in (-1, 1):
        mask = inside & ((distance < 0) if side == -1 else (distance >= 0))
        if mask.sum() < 3:
            raise ValueError("each side needs at least three observations inside the bandwidth")
        local_x = np.column_stack((np.ones(mask.sum()), distance[mask]))
        weights = 1.0 - np.abs(distance[mask]) / bandwidth
        root_w = np.sqrt(weights)
        coef, *_ = np.linalg.lstsq(local_x * root_w[:, None], y[mask] * root_w, rcond=None)
        estimates.append(float(coef[0]))
    return estimates[1] - estimates[0]
