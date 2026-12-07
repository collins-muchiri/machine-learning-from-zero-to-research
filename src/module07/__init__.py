"""Evaluation and validation utilities for Module 07."""

from .metrics import calibration_metrics, calibration_table, classification_metrics, regression_metrics
from .robustness import (
    bootstrap_metric_difference,
    bootstrap_metric_interval,
    subgroup_classification_metrics,
)
from .splits import assert_group_separation, assert_temporal_order, build_splitter, inspect_splits
from .synthetic import make_referral_records, make_service_panel

__all__ = [
    "assert_group_separation",
    "assert_temporal_order",
    "bootstrap_metric_difference",
    "bootstrap_metric_interval",
    "build_splitter",
    "calibration_metrics",
    "calibration_table",
    "classification_metrics",
    "inspect_splits",
    "make_referral_records",
    "make_service_panel",
    "regression_metrics",
    "subgroup_classification_metrics",
]
