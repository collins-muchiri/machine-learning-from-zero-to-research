"""Validation splitters and diagnostics for independent, grouped and ordered data."""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.model_selection import GroupKFold, KFold, StratifiedKFold, TimeSeriesSplit


def build_splitter(
    strategy,
    n_splits=5,
    random_state=42,
    gap=0,
    test_size=None,
):
    """Build a scikit-learn splitter. Spatial blocking uses group strategy with region IDs."""
    if not isinstance(n_splits, int) or n_splits < 2:
        raise ValueError("n_splits must be an integer of at least 2")
    if not isinstance(gap, int) or gap < 0:
        raise ValueError("gap must be a non-negative integer")
    if strategy == "kfold":
        return KFold(n_splits=n_splits, shuffle=True, random_state=random_state)
    if strategy == "stratified":
        return StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=random_state)
    if strategy in {"group", "spatial"}:
        return GroupKFold(n_splits=n_splits)
    if strategy == "time":
        return TimeSeriesSplit(n_splits=n_splits, gap=gap, test_size=test_size)
    raise ValueError("strategy must be one of: kfold, stratified, group, spatial, time")


def assert_group_separation(train_indices, test_indices, groups):
    """Raise if any group appears in both partitions."""
    values = np.asarray(groups)
    train_groups = set(values[np.asarray(train_indices, dtype=int)].tolist())
    test_groups = set(values[np.asarray(test_indices, dtype=int)].tolist())
    overlap = train_groups.intersection(test_groups)
    if overlap:
        raise AssertionError(f"Group leakage detected for {len(overlap)} group(s)")
    return True


def assert_temporal_order(train_indices, test_indices, times):
    """Raise unless every training timestamp strictly precedes every test timestamp."""
    values = np.asarray(times)
    train_times = values[np.asarray(train_indices, dtype=int)]
    test_times = values[np.asarray(test_indices, dtype=int)]
    if train_times.size == 0 or test_times.size == 0:
        raise ValueError("Training and test indices must both be non-empty")
    if np.max(train_times) >= np.min(test_times):
        raise AssertionError("Temporal leakage detected: training time overlaps or follows test time")
    return True


def inspect_splits(splitter, X, y=None, groups=None, times=None):
    """Return one diagnostic row per fold and enforce provided group/time constraints."""
    rows = []
    for fold, (train_idx, test_idx) in enumerate(splitter.split(X, y, groups), start=1):
        train_groups = test_groups = np.nan
        group_overlap = np.nan
        if groups is not None:
            group_values = np.asarray(groups)
            train_set = set(group_values[train_idx].tolist())
            test_set = set(group_values[test_idx].tolist())
            group_overlap = len(train_set.intersection(test_set))
            train_groups = len(train_set)
            test_groups = len(test_set)
            if group_overlap:
                raise AssertionError(f"Fold {fold} contains group overlap")
        train_time_max = test_time_min = np.nan
        if times is not None:
            time_values = np.asarray(times)
            train_time_max = np.max(time_values[train_idx])
            test_time_min = np.min(time_values[test_idx])
            assert_temporal_order(train_idx, test_idx, time_values)
        rows.append({
            "fold": fold,
            "train_size": int(len(train_idx)),
            "test_size": int(len(test_idx)),
            "train_groups": train_groups,
            "test_groups": test_groups,
            "group_overlap": group_overlap,
            "train_time_max": train_time_max,
            "test_time_min": test_time_min,
        })
    return pd.DataFrame(rows)
