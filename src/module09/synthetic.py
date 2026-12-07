"""Deterministic synthetic datasets for ensemble-learning lessons."""

from sklearn.datasets import make_friedman1


def make_ensemble_data(n_samples: int = 800, noise: float = 1.5, random_state: int = 42):
    """Return nonlinear regression data and feature names.

    The Friedman function has nonlinear interactions and irrelevant features,
    making it useful for comparing linear and tree-based estimators.
    """
    if n_samples < 50:
        raise ValueError("n_samples must be at least 50")
    if noise < 0:
        raise ValueError("noise must be non-negative")
    X, y = make_friedman1(
        n_samples=n_samples,
        n_features=10,
        noise=noise,
        random_state=random_state,
    )
    names = [f"feature_{i + 1}" for i in range(X.shape[1])]
    return X, y, names
