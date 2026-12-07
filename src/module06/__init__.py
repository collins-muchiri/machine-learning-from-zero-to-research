"""Supervised learning teaching utilities for Module 06."""
from .metrics import binary_classification_metrics, regression_metrics, predictions_from_threshold
from .models import build_regression_estimators, build_classification_estimators
from .evaluation import compare_regressors, compare_classifiers

__all__ = [
    "binary_classification_metrics", "regression_metrics", "predictions_from_threshold",
    "build_regression_estimators", "build_classification_estimators",
    "compare_regressors", "compare_classifiers",
]
