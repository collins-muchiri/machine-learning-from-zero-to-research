import pytest

from module03.evaluation import mean_absolute_error, mean_squared_error, r2_score


def test_regression_metrics_match_expected_values():
    target, predictions = [1, 2, 3], [1, 2, 4]
    assert mean_absolute_error(target, predictions) == pytest.approx(1/3)
    assert mean_squared_error(target, predictions) == pytest.approx(1/3)
    assert r2_score(target, predictions) == pytest.approx(0.5)


def test_r2_rejects_constant_target():
    with pytest.raises(ValueError, match="constant"):
        r2_score([2, 2], [2, 2])


def test_metrics_reject_mismatched_shapes():
    with pytest.raises(ValueError, match="matching shapes"):
        mean_squared_error([1, 2], [1])
