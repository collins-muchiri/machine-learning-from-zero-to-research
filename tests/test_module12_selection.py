import numpy as np
import pandas as pd
import pytest

from module12.selection import CorrelationFilter


def test_correlation_filter_drops_redundant_feature_deterministically() -> None:
    base = np.arange(10, dtype=float)
    frame = pd.DataFrame({
        "base": base,
        "duplicate": base * 2,
        "independent": np.asarray([9, 2, 6, 1, 7, 4, 0, 8, 3, 5], dtype=float),
    })
    selector = CorrelationFilter(threshold=0.99).fit(frame)
    assert selector.support_features_ == ("base", "independent")
    assert selector.dropped_features_ == ("duplicate",)
    assert list(selector.transform(frame).columns) == ["base", "independent"]


def test_correlation_filter_uses_training_statistics_and_preserves_missing_values() -> None:
    train = pd.DataFrame(
        {"first": [1.0, 2.0, np.nan, 4.0], "second": [4.0, 1.0, 3.0, 2.0]}
    )
    selector = CorrelationFilter(threshold=0.99).fit(train)
    transformed = selector.transform(train)
    assert transformed.loc[2, "first"] != transformed.loc[2, "first"]
    assert len(selector.support_features_) == 2


def test_correlation_filter_rejects_invalid_input() -> None:
    with pytest.raises(ValueError, match="threshold"):
        CorrelationFilter(threshold=1.0).fit(pd.DataFrame({"x": [1, 2]}))
    with pytest.raises(TypeError, match="numeric"):
        CorrelationFilter().fit(pd.DataFrame({"x": ["a", "b"]}))
    with pytest.raises(ValueError, match="infinite"):
        CorrelationFilter().fit(pd.DataFrame({"x": [1.0, np.inf]}))
