import numpy as np
import pandas as pd
import pytest
from sklearn.datasets import make_classification, make_regression
from sklearn.linear_model import LinearRegression, LogisticRegression

from module06.evaluation import compare_classifiers, compare_regressors


def test_compare_regressors_fits_cloned_models_and_returns_metrics():
    x, y = make_regression(n_samples=120, n_features=4, noise=5, random_state=12)
    X = pd.DataFrame(x, columns=["a", "b", "c", "d"])
    X_train, X_test = X.iloc[:90], X.iloc[90:]
    y_train, y_test = y[:90], y[90:]
    estimator = LinearRegression()
    results, fitted = compare_regressors(
        {"linear": estimator}, X_train, y_train, X_test, y_test
    )
    assert results.iloc[0]["model"] == "linear"
    assert results.iloc[0]["rmse"] < 10
    assert "linear" in fitted
    assert not hasattr(estimator, "coef_")


def test_compare_classifiers_returns_probability_metrics():
    x, y = make_classification(n_samples=160, n_features=5, random_state=7)
    X = pd.DataFrame(x)
    X_train, X_test = X.iloc[:120], X.iloc[120:]
    y_train, y_test = y[:120], y[120:]
    results, fitted = compare_classifiers(
        {"logistic": LogisticRegression(max_iter=1000)},
        X_train, y_train, X_test, y_test,
    )
    assert results.iloc[0]["model"] == "logistic"
    assert 0 <= results.iloc[0]["brier_score"] <= 1
    assert fitted["logistic"].predict_proba(X_test).shape == (40, 2)


def test_compare_functions_reject_empty_estimators():
    with pytest.raises(ValueError):
        compare_regressors({}, [[1], [2]], [1, 2], [[3]], [3])
    with pytest.raises(ValueError):
        compare_classifiers({}, [[1], [2]], [0, 1], [[3]], [1])


def test_classifier_comparison_requires_probabilities():
    from sklearn.svm import LinearSVC
    with pytest.raises(TypeError):
        compare_classifiers(
            {"linear_svc": LinearSVC()},
            [[0], [1], [2], [3]], [0, 0, 1, 1], [[0.5], [2.5]], [0, 1],
        )
