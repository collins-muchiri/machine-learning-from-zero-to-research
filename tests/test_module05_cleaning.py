import pandas as pd
import pytest

from module05.cleaning import deduplicate, flag_iqr_outliers, parse_datetime, standardise_categories


def test_standardise_categories_returns_copy_and_applies_mapping():
    source = pd.DataFrame({"category": [" Food ", "HEALTH"]})
    result = standardise_categories(source, "category", mapping={"food": "food assistance"})
    assert result["category"].tolist() == ["food assistance", "health"]
    assert source["category"].tolist() == [" Food ", "HEALTH"]


def test_parse_datetime_flags_invalid_values():
    data = pd.DataFrame({"date": ["2026-01-01", "not-a-date"]})
    result = parse_datetime(data, "date")
    assert result["date"].notna().sum() == 1
    assert result["date"].isna().sum() == 1


def test_flag_iqr_does_not_remove_observations():
    data = pd.DataFrame({"amount": [1, 2, 2, 3, 4, 100]})
    flagged = flag_iqr_outliers(data, "amount")
    assert len(flagged) == len(data)
    assert bool(flagged.iloc[-1]["amount_is_iqr_outlier"])


def test_deduplicate_reports_removed_count():
    data = pd.DataFrame({"id": [1, 1, 2]})
    result, removed = deduplicate(data, subset=["id"])
    assert len(result) == 2
    assert removed == 1
    with pytest.raises(ValueError):
        deduplicate(data, keep="all")
