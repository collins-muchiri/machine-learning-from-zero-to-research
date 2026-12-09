import numpy as np
import pandas as pd
import pytest

from module12.temporal import build_lag_features


def test_lag_and_rolling_features_use_only_prior_rows_and_restore_order() -> None:
    frame = pd.DataFrame(
        {
            "entity": ["a", "a", "a"],
            "time": ["2026-01-02", "2026-01-01", "2026-01-03"],
            "demand": [20.0, 10.0, 30.0],
        },
        index=[8, 3, 9],
    )
    result = build_lag_features(
        frame,
        entity_column="entity",
        time_column="time",
        value_columns=("demand",),
        lags=(1,),
        rolling_windows=(2,),
    )
    assert result.index.tolist() == [8, 3, 9]
    assert result["demand__lag_1"].iloc[0] == 10.0
    assert np.isnan(result["demand__lag_1"].iloc[1])
    assert result["demand__lag_1"].iloc[2] == 20.0
    assert result["demand__rolling_mean_2"].iloc[2] == 15.0
    assert np.isnan(result["demand__rolling_mean_2"].iloc[1])


def test_lag_features_are_separate_for_each_entity() -> None:
    frame = pd.DataFrame(
        {
            "store": ["a", "b", "a", "b"],
            "time": pd.date_range("2026-01-01", periods=4, freq="D"),
            "sales": [10.0, 50.0, 20.0, 70.0],
        }
    )
    result = build_lag_features(
        frame,
        entity_column="store",
        time_column="time",
        value_columns=("sales",),
        lags=(1,),
        rolling_windows=(),
    )
    assert np.isnan(result.loc[0, "sales__lag_1"])
    assert np.isnan(result.loc[1, "sales__lag_1"])
    assert result.loc[2, "sales__lag_1"] == 10.0
    assert result.loc[3, "sales__lag_1"] == 50.0


def test_lag_features_reject_duplicate_entity_timestamps() -> None:
    frame = pd.DataFrame(
        {"entity": ["a", "a"], "time": ["2026-01-01", "2026-01-01"], "value": [1, 2]}
    )
    with pytest.raises(ValueError, match="one row per timestamp"):
        build_lag_features(
            frame,
            entity_column="entity",
            time_column="time",
            value_columns=("value",),
        )


def test_lag_features_validate_numeric_values_and_positive_lags() -> None:
    frame = pd.DataFrame(
        {"entity": ["a"], "time": ["2026-01-01"], "value": ["not numeric"]}
    )
    with pytest.raises(TypeError, match="numeric"):
        build_lag_features(
            frame,
            entity_column="entity",
            time_column="time",
            value_columns=("value",),
        )
    with pytest.raises(ValueError, match="positive integers"):
        build_lag_features(
            pd.DataFrame({"entity": ["a"], "time": ["2026-01-01"], "value": [1]}),
            entity_column="entity",
            time_column="time",
            value_columns=("value",),
            lags=(0,),
        )
