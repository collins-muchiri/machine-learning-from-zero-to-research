import numpy as np
import pytest

from module07.splits import (
    assert_group_separation,
    assert_temporal_order,
    build_splitter,
    inspect_splits,
)
from module07.synthetic import make_service_panel


def test_splitter_strategies_are_available():
    assert build_splitter("kfold", n_splits=3).get_n_splits() == 3
    assert build_splitter("stratified", n_splits=4).get_n_splits() == 4
    assert build_splitter("group", n_splits=5).get_n_splits() == 5
    assert build_splitter("spatial", n_splits=3).get_n_splits() == 3
    assert build_splitter("time", n_splits=4).get_n_splits() == 4


def test_splitter_rejects_unknown_strategy_and_invalid_parameters():
    with pytest.raises(ValueError):
        build_splitter("random-ish")
    with pytest.raises(ValueError):
        build_splitter("group", n_splits=1)
    with pytest.raises(ValueError):
        build_splitter("time", gap=-1)


def test_group_kfold_diagnostics_have_no_group_overlap():
    data = make_service_panel(n_sites=12, n_months=12)
    X = data[["households", "rainfall_mm"]]
    groups = data["site_id"].to_numpy()
    result = inspect_splits(build_splitter("group", n_splits=3), X, groups=groups)
    assert len(result) == 3
    assert (result["group_overlap"] == 0).all()


def test_group_separation_assertion_detects_overlap():
    groups = np.array(["a", "a", "b", "c"])
    assert assert_group_separation([0, 2], [1, 3], groups) is True
    with pytest.raises(AssertionError):
        assert_group_separation([0, 1], [1, 2], groups)


def test_time_split_is_strictly_chronological():
    times = np.repeat(np.arange(12), 4)
    X = np.zeros((len(times), 1))
    result = inspect_splits(build_splitter("time", n_splits=3), X, times=times)
    assert (result["train_time_max"] < result["test_time_min"]).all()
    assert assert_temporal_order([0, 1], [2, 3], [0, 1, 2, 3]) is True


def test_temporal_assertion_detects_overlap():
    with pytest.raises(AssertionError):
        assert_temporal_order([0, 1], [1, 2], [0, 1, 2])
