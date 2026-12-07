import numpy as np
import pytest

from module07.metrics import (
    calibration_metrics,
    calibration_table,
    classification_metrics,
    regression_metrics,
)


def test_regression_metrics_expected_values():
    result = regression_metrics([10, 12, 13, 15], [11, 11, 14, 24])
    assert result["mae"] == pytest.approx(3.0)
    assert result["rmse"] == pytest.approx(np.sqrt(21))
    assert result["mean_error"] == pytest.approx(2.5)


def test_regression_metrics_reject_mismatched_or_nonfinite_inputs():
    with pytest.raises(ValueError):
        regression_metrics([1, 2], [1])
    with pytest.raises(ValueError):
        regression_metrics([1, np.nan], [1, 2])


def test_classification_metrics_confusion_counts_and_scores():
    result = classification_metrics(
        [1, 0, 1, 0, 1, 0],
        [0.9, 0.8, 0.7, 0.2, 0.4, 0.1],
        threshold=0.5,
    )
    assert (result["tp"], result["fp"], result["tn"], result["fn"]) == (2, 1, 2, 1)
    assert result["precision"] == pytest.approx(2 / 3)
    assert result["recall"] == pytest.approx(2 / 3)
    assert result["specificity"] == pytest.approx(2 / 3)
    assert result["roc_auc"] >= 0


def test_classification_metrics_validates_labels_probabilities_and_threshold():
    with pytest.raises(ValueError):
        classification_metrics([0, 2], [0.2, 0.8])
    with pytest.raises(ValueError):
        classification_metrics([0, 1], [0.2, 1.2])
    with pytest.raises(ValueError):
        classification_metrics([0, 1], [0.2, 0.8], threshold=1.1)


def test_classification_metrics_handles_single_class_without_auc():
    result = classification_metrics([0, 0, 0], [0.1, 0.2, 0.3])
    assert np.isnan(result["roc_auc"])
    assert np.isnan(result["average_precision"])


def test_calibration_table_counts_every_case():
    table = calibration_table([0, 1, 1, 0], [0.05, 0.45, 0.75, 0.95], n_bins=4)
    assert sum(row["n"] for row in table) == 4
    assert len(table) == 4


def test_calibration_metrics_are_finite():
    result = calibration_metrics([0, 1, 1, 0], [0.1, 0.8, 0.7, 0.2], n_bins=4)
    assert 0 <= result["brier_score"] <= 1
    assert result["log_loss"] > 0
    assert result["expected_calibration_error"] >= 0
