"""Teaching model collections with scaling applied where it is important."""
from __future__ import annotations

from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.linear_model import ElasticNet, Lasso, LinearRegression, LogisticRegression, Ridge
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor


def build_regression_estimators(random_state: int = 42) -> dict:
    """Return interpretable and nonlinear regression baselines.

    Scaling is fitted inside each regularised model pipeline so it is learned
    only from the training rows passed to fit().
    """
    return {
        "dummy_mean": DummyRegressor(strategy="mean"),
        "ordinary_least_squares": LinearRegression(),
        "ridge": make_pipeline(StandardScaler(), Ridge(alpha=1.0)),
        "lasso": make_pipeline(StandardScaler(), Lasso(alpha=0.04, max_iter=20000)),
        "elastic_net": make_pipeline(StandardScaler(), ElasticNet(alpha=0.04, l1_ratio=0.5, max_iter=20000)),
        "decision_tree": DecisionTreeRegressor(max_depth=5, min_samples_leaf=8, random_state=random_state),
    }


def build_classification_estimators(random_state: int = 42) -> dict:
    """Return binary classification models for a first comparative experiment."""
    return {
        "dummy_prior": DummyClassifier(strategy="prior"),
        "logistic_regression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000, random_state=random_state)),
        "knn": make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=15, weights="distance")),
        "gaussian_naive_bayes": GaussianNB(),
        "decision_tree": DecisionTreeClassifier(max_depth=5, min_samples_leaf=10, random_state=random_state),
        "rbf_svm": make_pipeline(StandardScaler(), SVC(C=1.0, gamma="scale", kernel="rbf", probability=True, random_state=random_state)),
    }
