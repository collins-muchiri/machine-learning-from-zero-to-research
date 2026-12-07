import numpy as np
import pytest

from module09.metrics import compare_regressors, regression_metrics
from module09.models import build_ensemble_regressors
from module09.synthetic import make_ensemble_data


def test_synthetic_data_is_deterministic_and_has_feature_names():
    X1, y1, names1 = make_ensemble_data(n_samples=100, random_state=7)
    X2, y2, names2 = make_ensemble_data(n_samples=100, random_state=7)
    assert X1.shape == (100, 10)
    assert y1.shape == (100,)
    assert names1 == names2
    assert np.allclose(X1, X2)
    assert np.allclose(y1, y2)


def test_synthetic_data_rejects_invalid_arguments():
    with pytest.raises(ValueError):
        make_ensemble_data(n_samples=20)
    with pytest.raises(ValueError):
        make_ensemble_data(noise=-1)


def test_regression_metrics_are_correct_and_validate_shapes():
    result = regression_metrics([1, 2, 3], [1, 3, 2])
    assert result["mae"] == pytest.approx(2 / 3)
    assert result["rmse"] == pytest.approx(np.sqrt(2 / 3))
    with pytest.raises(ValueError):
        regression_metrics([1, 2], [1])
    with pytest.raises(ValueError):
        regression_metrics([], [])


def test_ensemble_builder_returns_expected_models():
    models = build_ensemble_regressors(n_estimators=5)
    assert {"linear", "single_tree", "bagging", "random_forest", "extra_trees",
            "adaboost", "gradient_boosting", "stacking"} <= set(models)
    with pytest.raises(ValueError):
        build_ensemble_regressors(n_estimators=0)


def test_compare_regressors_returns_metrics_and_fitted_estimators():
    X, y, _ = make_ensemble_data(n_samples=100, random_state=4)
    result, fitted = compare_regressors(
        {"linear": build_ensemble_regressors()["linear"]},
        X[:80], y[:80], X[80:], y[80:]
    )
    assert result.loc[0, "model"] == "linear"
    assert {"mae", "rmse", "r2", "fit_seconds", "predict_seconds"} <= set(result.columns)
    assert "linear" in fitted
