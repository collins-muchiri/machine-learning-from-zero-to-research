"""Teaching utilities for Module 09: Ensemble Learning."""

from .metrics import compare_regressors, regression_metrics
from .models import build_ensemble_regressors
from .synthetic import make_ensemble_data

__all__ = ["build_ensemble_regressors", "compare_regressors", "make_ensemble_data", "regression_metrics"]
