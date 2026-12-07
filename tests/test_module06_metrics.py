import numpy as np
import pytest

from module06.metrics import (
    binary_classification_metrics,
    predictions_from_threshold,
    regression_metrics,
)


def test_regression_metrics_known_values():
    result = regression_metrics([3, 5, 7], [2, 5, 8])
    assert result["mae"] == pytest.approx(2/3)
    assert result["rmse"] == pytest.approx(np.sqrt(2/3))
    assert result["mean_error"] == pytest.approx(0)
    assert -1 <= result["r2"] <= 1


def test_regression_metrics_rejects_invalid_inputs():
    with pytest.raises(ValueError):
        regression_metrics([1], [1])
    with pytest.raises(ValueError):
        regression_metrics([1, 2], [1])
    with pytest.raises(ValueError):
        regression_metrics([1, np.nan], [1, 2])


def test_predictions_from_threshold():
    result = predictions_from_threshold([0.2, 0.5, 0.8], threshold=0.5)
    assert result.tolist() == [0, 1, 1]


def test_threshold_rejects_invalid_probabilities_and_threshold():
    with pytest.raises(ValueError):
        predictions_from_threshold([0.2, 1.1])
    with pytest.raises(ValueError):
        predictions_from_threshold([0.2, np.nan])
    with pytest.raises(ValueError):
        predictions_from_threshold([0.2], threshold=1)


def test_binary_metrics_known_confusion_counts():
    result = binary_classification_metrics(
        [0, 0, 1, 1],
        [0, 1, 1, 0],
        [0.1, 0.6, 0.8, 0.4],
    )
    assert result["true_negative"] == 1
    assert result["false_positive"] == 1
    assert result["false_negative"] == 1
    assert result["true_positive"] == 1
    assert result["accuracy"] == pytest.approx(0.5)
    assert result["precision"] == pytest.approx(0.5)
    assert result["recall"] == pytest.approx(0.5)
    assert result["specificity"] == pytest.approx(0.5)
    assert result["brier_score"] == pytest.approx(0.1925)


def test_binary_metrics_reject_non_binary_labels():
    with pytest.raises(ValueError):
        binary_classification_metrics([0, 2], [0, 1])
    with pytest.raises(ValueError):
        binary_classification_metrics([0, 1], [0, 1], [0.2])
