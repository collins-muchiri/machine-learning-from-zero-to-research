"""Evaluation helpers for regression ensembles."""

from time import perf_counter

import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def regression_metrics(y_true, y_pred):
    """Calculate common regression metrics with clear input validation."""
    actual = np.asarray(y_true, dtype=float)
    predicted = np.asarray(y_pred, dtype=float)
    if actual.ndim != 1 or predicted.ndim != 1 or actual.shape != predicted.shape:
        raise ValueError("y_true and y_pred must be one-dimensional arrays of equal length")
    if actual.size == 0 or not np.isfinite(actual).all() or not np.isfinite(predicted).all():
        raise ValueError("inputs must be non-empty and finite")
    return {
        "mae": float(mean_absolute_error(actual, predicted)),
        "rmse": float(np.sqrt(mean_squared_error(actual, predicted))),
        "r2": float(r2_score(actual, predicted)),
    }


def compare_regressors(estimators, X_train, y_train, X_test, y_test):
    """Fit each estimator and return metrics plus fitted models.

    X_test/y_test are used only for the supplied evaluation. Do not use this
    helper repeatedly to tune models on a final holdout set.
    """
    rows, fitted = [], {}
    for name, estimator in estimators.items():
        start = perf_counter()
        estimator.fit(X_train, y_train)
        fit_seconds = perf_counter() - start
        start = perf_counter()
        prediction = estimator.predict(X_test)
        predict_seconds = perf_counter() - start
        rows.append({
            "model": name,
            **regression_metrics(y_test, prediction),
            "fit_seconds": fit_seconds,
            "predict_seconds": predict_seconds,
        })
        fitted[name] = estimator
    return pd.DataFrame(rows).sort_values("rmse").reset_index(drop=True), fitted
