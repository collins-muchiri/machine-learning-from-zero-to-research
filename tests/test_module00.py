import pytest

from module00_metrics import classification_metrics, regression_metrics


def test_regression_metrics_known_values():
    result = regression_metrics([10, 12, 8], [9, 14, 7])
    assert result["mae"] == pytest.approx(4 / 3)
    assert result["mse"] == pytest.approx(2)
    assert result["rmse"] == pytest.approx(2 ** 0.5)


def test_regression_metrics_reject_empty_inputs():
    with pytest.raises(ValueError, match="at least one"):
        regression_metrics([], [])


def test_regression_metrics_reject_different_lengths():
    with pytest.raises(ValueError, match="same length"):
        regression_metrics([1, 2], [1])


def test_classification_metrics_known_values():
    result = classification_metrics([1, 1, 0, 0, 1], [1, 0, 0, 0, 1], positive_label=1)
    assert result["tp"] == 2
    assert result["fp"] == 0
    assert result["fn"] == 1
    assert result["tn"] == 2
    assert result["accuracy"] == pytest.approx(0.8)
    assert result["precision"] == pytest.approx(1.0)
    assert result["recall"] == pytest.approx(2 / 3)


def test_classification_metrics_zero_division_returns_zero():
    result = classification_metrics([0, 0, 0], [0, 0, 0], positive_label=1)
    assert result["precision"] == 0
    assert result["recall"] == 0


def test_classification_metrics_rejects_multiclass_data():
    with pytest.raises(ValueError, match="binary labels"):
        classification_metrics([0, 1, 2], [0, 1, 2], positive_label=1)


def test_classification_metrics_requires_positive_label():
    with pytest.raises(ValueError, match="positive_label"):
        classification_metrics([0, 0], [0, 0], positive_label=1)
