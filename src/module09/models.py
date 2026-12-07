"""Reusable ensemble model builders."""

from sklearn.ensemble import (
    AdaBoostRegressor,
    BaggingRegressor,
    ExtraTreesRegressor,
    GradientBoostingRegressor,
    RandomForestRegressor,
    StackingRegressor,
)
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.tree import DecisionTreeRegressor


def build_ensemble_regressors(random_state: int = 42, n_estimators: int = 120):
    """Build comparable individual and ensemble regressors.

    Models are returned unfitted. Tune only with training data and keep the
    final test set untouched until the final evaluation.
    """
    if n_estimators < 1:
        raise ValueError("n_estimators must be positive")
    base_estimators = [
        ("linear", LinearRegression()),
        ("forest", RandomForestRegressor(
            n_estimators=n_estimators, min_samples_leaf=2,
            max_features=0.8, random_state=random_state, n_jobs=-1
        )),
        ("boosting", GradientBoostingRegressor(
            n_estimators=n_estimators, learning_rate=0.05,
            max_depth=2, random_state=random_state
        )),
    ]
    return {
        "linear": LinearRegression(),
        "single_tree": DecisionTreeRegressor(max_depth=5, random_state=random_state),
        "bagging": BaggingRegressor(
            estimator=DecisionTreeRegressor(max_depth=None, random_state=random_state),
            n_estimators=n_estimators, max_samples=0.8,
            random_state=random_state, n_jobs=-1
        ),
        "random_forest": RandomForestRegressor(
            n_estimators=n_estimators, min_samples_leaf=2,
            max_features=0.8, random_state=random_state, n_jobs=-1
        ),
        "extra_trees": ExtraTreesRegressor(
            n_estimators=n_estimators, min_samples_leaf=2,
            max_features=0.8, random_state=random_state, n_jobs=-1
        ),
        "adaboost": AdaBoostRegressor(
            estimator=DecisionTreeRegressor(max_depth=3, random_state=random_state),
            n_estimators=n_estimators, learning_rate=0.05,
            random_state=random_state
        ),
        "gradient_boosting": GradientBoostingRegressor(
            n_estimators=n_estimators, learning_rate=0.05,
            max_depth=2, random_state=random_state
        ),
        "stacking": StackingRegressor(
            estimators=base_estimators,
            final_estimator=Ridge(alpha=1.0),
            cv=5,
            n_jobs=-1,
        ),
    }
