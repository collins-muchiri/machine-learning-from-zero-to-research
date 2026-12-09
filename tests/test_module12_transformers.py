import numpy as np
import pandas as pd
import pytest

from module12.transformers import DateTimeFeatureExtractor, RareCategoryGrouper, TextStatistics


def test_rare_category_grouper_learns_only_from_fit_data() -> None:
    train = pd.DataFrame({"region": ["north", "north", "south", "east", None]})
    grouper = RareCategoryGrouper(min_frequency=2, columns=("region",)).fit(train)
    test = pd.DataFrame({"region": ["north", "south", "west", None]})
    transformed = grouper.transform(test)
    assert transformed["region"].tolist()[:3] == ["north", "__RARE__", "__UNKNOWN__"]
    assert pd.isna(transformed.loc[3, "region"])


def test_rare_category_grouper_supports_fractional_threshold() -> None:
    frame = pd.DataFrame({"category": ["a", "a", "b", "c"]})
    result = RareCategoryGrouper(min_frequency=0.5).fit_transform(frame)
    assert result["category"].tolist() == ["a", "a", "__RARE__", "__RARE__"]


@pytest.mark.parametrize("minimum", [0, -1, 1.5, True])
def test_rare_category_grouper_rejects_invalid_frequency(minimum) -> None:
    with pytest.raises(ValueError, match="min_frequency"):
        RareCategoryGrouper(min_frequency=minimum).fit(pd.DataFrame({"x": ["a"]}))


def test_datetime_extractor_produces_calendar_and_cyclical_features() -> None:
    frame = pd.DataFrame(
        {"created": ["2026-01-01T00:00:00Z", "2026-01-02T12:00:00Z"]}
    )
    extractor = DateTimeFeatureExtractor(columns=("created",))
    result = extractor.fit_transform(frame)
    assert result.loc[0, "created__year"] == 2026
    assert result.loc[1, "created__hour"] == 12
    assert result.loc[0, "created__dayofweek"] == 3
    assert {"created__month_sin", "created__hour_cos"}.issubset(result.columns)
    assert np.isfinite(result.to_numpy()).all()


def test_datetime_extractor_can_coerce_invalid_timestamps() -> None:
    frame = pd.DataFrame({"created": ["2026-01-01", "not-a-date"]})
    result = DateTimeFeatureExtractor(columns=("created",), errors="coerce").fit_transform(frame)
    assert result.loc[0, "created__month"] == 1
    assert pd.isna(result.loc[1, "created__month"])


def test_datetime_extractor_rejects_missing_columns_and_invalid_error_mode() -> None:
    with pytest.raises(ValueError, match="missing required"):
        DateTimeFeatureExtractor(columns=("date",)).fit(pd.DataFrame({"time": ["2026-01-01"]}))
    with pytest.raises(ValueError, match="errors"):
        DateTimeFeatureExtractor(columns=("date",), errors="ignore").fit(
            pd.DataFrame({"date": ["2026-01-01"]})
        )


def test_text_statistics_handles_missing_and_empty_strings() -> None:
    frame = pd.DataFrame({"notes": ["two words 12", None, ""]})
    result = TextStatistics(columns=("notes",)).fit_transform(frame)
    assert result["notes__characters"].tolist() == [12.0, 0.0, 0.0]
    assert result["notes__words"].tolist() == [3.0, 0.0, 0.0]
    assert result["notes__digits"].tolist() == [2.0, 0.0, 0.0]
    assert result.loc[0, "notes__mean_word_length"] == pytest.approx(10 / 3)


def test_text_statistics_requires_a_dataframe() -> None:
    with pytest.raises(TypeError, match="DataFrame"):
        TextStatistics(columns=("notes",)).fit([["text"]])
