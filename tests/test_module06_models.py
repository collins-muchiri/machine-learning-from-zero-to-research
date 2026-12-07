from module06.models import build_classification_estimators, build_regression_estimators
from sklearn.pipeline import Pipeline


def test_regression_factory_has_baseline_and_core_models():
    models = build_regression_estimators()
    assert {"dummy_mean", "ordinary_least_squares", "ridge", "lasso", "elastic_net", "decision_tree"} <= set(models)


def test_classification_factory_has_baseline_and_core_models():
    models = build_classification_estimators()
    assert {
        "dummy_prior", "logistic_regression", "knn",
        "gaussian_naive_bayes", "decision_tree", "rbf_svm",
    } <= set(models)


def test_scale_sensitive_models_use_pipeline():
    regression = build_regression_estimators()
    classification = build_classification_estimators()
    assert isinstance(regression["ridge"], Pipeline)
    assert isinstance(regression["lasso"], Pipeline)
    assert isinstance(classification["logistic_regression"], Pipeline)
    assert isinstance(classification["knn"], Pipeline)
    assert isinstance(classification["rbf_svm"], Pipeline)
