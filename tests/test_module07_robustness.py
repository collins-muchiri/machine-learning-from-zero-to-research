import numpy as np
import pytest
from sklearn.metrics import mean_absolute_error, roc_auc_score

from module07.robustness import (
    bootstrap_metric_difference,
    bootstrap_metric_interval,
    subgroup_classification_metrics,
)


def test_bootstrap_interval_is_reproducible_and_contains_point_estimate():
    truth = np.arange(1, 31, dtype=float)
    prediction = truth + np.sin(truth)
    first = bootstrap_metric_interval(
        truth, prediction, mean_absolute_error, n_bootstrap=200, random_state=7
    )
    second = bootstrap_metric_interval(
        truth, prediction, mean_absolute_error, n_bootstrap=200, random_state=7
    )
    assert first == second
    assert first["lower"] <= first["estimate"] <= first["upper"]


def test_paired_bootstrap_metric_difference_uses_same_sample_indices():
    truth = np.array([0, 1] * 40)
    prob_a = np.linspace(0.05, 0.95, 80)
    prob_b = np.clip(prob_a + 0.03, 0, 1)
    result = bootstrap_metric_difference(
        truth, prob_a, prob_b, roc_auc_score, n_bootstrap=200, random_state=9
    )
    assert result["lower"] <= result["difference_b_minus_a"] <= result["upper"]


def test_bootstrap_validates_sample_and_interval_settings():
    with pytest.raises(ValueError):
        bootstrap_metric_interval([1, 2], [1], mean_absolute_error)
    with pytest.raises(ValueError):
        bootstrap_metric_interval([1, 2], [1, 2], mean_absolute_error, n_bootstrap=20)


def test_subgroup_metrics_report_counts_and_small_group_status():
    truth = np.array([0, 1, 0, 1, 0, 1, 0, 1])
    probabilities = np.array([0.1, 0.8, 0.2, 0.7, 0.4, 0.6, 0.3, 0.9])
    groups = np.array(["A"] * 6 + ["B"] * 2)
    result = subgroup_classification_metrics(
        truth, probabilities, groups, threshold=0.5, min_group_size=4
    ).set_index("subgroup")
    assert result.loc["A", "n"] == 6
    assert result.loc["A", "status"] == "reported"
    assert result.loc["B", "n"] == 2
    assert result.loc["B", "status"] == "below_minimum_group_size"
