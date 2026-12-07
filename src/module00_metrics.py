"""Dependency-free introductory metrics used in Module 00."""

from math import sqrt
from typing import Hashable, Sequence


def _check_equal_nonempty(actual: Sequence, predicted: Sequence) -> None:
    if len(actual) == 0:
        raise ValueError("actual and predicted must contain at least one value")
    if len(actual) != len(predicted):
        raise ValueError("actual and predicted must have the same length")


def regression_metrics(actual: Sequence[float], predicted: Sequence[float]) -> dict[str, float]:
    """Return MAE, MSE and RMSE for numeric observations and predictions."""
    _check_equal_nonempty(actual, predicted)
    errors = [float(y) - float(y_hat) for y, y_hat in zip(actual, predicted)]
    mae = sum(abs(error) for error in errors) / len(errors)
    mse = sum(error ** 2 for error in errors) / len(errors)
    return {"mae": mae, "mse": mse, "rmse": sqrt(mse)}


def classification_metrics(
    actual: Sequence[Hashable],
    predicted: Sequence[Hashable],
    positive_label: Hashable,
) -> dict[str, float | int]:
    """Return accuracy, precision, recall and binary confusion counts.

    If the positive class is absent from both arrays, precision and recall are
    returned as zero rather than raising an exception.
    """
    _check_equal_nonempty(actual, predicted)
    labels = set(actual) | set(predicted)
    if len(labels) > 2:
        raise ValueError("classification_metrics supports binary labels only")

    tp = sum(y == positive_label and p == positive_label for y, p in zip(actual, predicted))
    fp = sum(y != positive_label and p == positive_label for y, p in zip(actual, predicted))
    fn = sum(y == positive_label and p != positive_label for y, p in zip(actual, predicted))
    tn = sum(y != positive_label and p != positive_label for y, p in zip(actual, predicted))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    return {
        "accuracy": (tp + tn) / len(actual),
        "precision": precision,
        "recall": recall,
        "tp": tp, "fp": fp, "fn": fn, "tn": tn,
    }
