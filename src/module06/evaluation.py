"""Small holdout comparisons for teaching; rigorous validation belongs in Module 07."""
from __future__ import annotations

import pandas as pd
from sklearn.base import clone

from .metrics import binary_classification_metrics, regression_metrics


def compare_regressors(estimators, X_train, y_train, X_test, y_test):
    """Fit cloned regression estimators and return a metric table and fitted models."""
    if not estimators:
        raise ValueError("estimators must be a non-empty mapping")
    rows, fitted = [], {}
    for name, estimator in estimators.items():
        model = clone(estimator)
        model.fit(X_train, y_train)
        prediction = model.predict(X_test)
        rows.append({"model": name, **regression_metrics(y_test, prediction)})
        fitted[name] = model
    result = pd.DataFrame(rows).sort_values("rmse", ascending=True).reset_index(drop=True)
    return result, fitted


def compare_classifiers(estimators, X_train, y_train, X_test, y_test, *, threshold: float = 0.5):
    """Fit cloned binary classifiers and return a metric table and fitted models."""
    if not estimators:
        raise ValueError("estimators must be a non-empty mapping")
    rows, fitted = [], {}
    for name, estimator in estimators.items():
        model = clone(estimator)
        model.fit(X_train, y_train)
        if not hasattr(model, "predict_proba"):
            raise TypeError(f"Estimator {name!r} must expose predict_proba")
        probability = model.predict_proba(X_test)[:, 1]
        prediction = (probability >= threshold).astype(int)
        rows.append({"model": name, **binary_classification_metrics(y_test, prediction, probability)})
        fitted[name] = model
    result = pd.DataFrame(rows).sort_values("f1", ascending=False).reset_index(drop=True)
    return result, fitted
