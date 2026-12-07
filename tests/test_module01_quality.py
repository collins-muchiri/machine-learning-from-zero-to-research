import json

import pandas as pd
import pytest

from module01.quality import (
    build_quality_report,
    category_violations,
    duplicate_report,
    missingness_report,
    range_violations,
    schema_report,
)


def sample_frame():
    return pd.DataFrame({
        "site_id": ["A", "B", "B", "D"],
        "week": ["2026-W01", "2026-W01", "2026-W01", "2026-W02"],
        "county": ["Nakuru", "Nairobi", "Nakuru", "Nakuru"],
        "quantity": [10, None, -2, 999],
        "status": ["submitted", "partial", "unknown", "submitted"],
    })


def test_schema_report_identifies_missing_and_unexpected_columns():
    result = schema_report(sample_frame(), ["site_id", "week", "quantity", "target"])
    assert result["valid"] is False
    assert result["missing_columns"] == ["target"]
    assert result["unexpected_columns"] == ["county", "status"]


def test_schema_report_valid_when_all_required_columns_exist():
    result = schema_report(sample_frame(), ["site_id", "week"])
    assert result["valid"] is True


def test_missingness_report_counts_and_percentages():
    result = missingness_report(sample_frame()).set_index("column")
    assert result.loc["quantity", "missing"] == 1
    assert result.loc["quantity", "missing_pct"] == 25.0
    assert result.loc["site_id", "missing_pct"] == 0.0


def test_missingness_report_handles_empty_frame():
    result = missingness_report(pd.DataFrame(columns=["a", "b"]))
    assert result["missing_pct"].tolist() == [0.0, 0.0]


def test_duplicate_report_uses_business_key():
    result = duplicate_report(sample_frame(), subset=["site_id", "week"])
    assert result["duplicate_keys"] == 1
    assert result["key_columns"] == ["site_id", "week"]


def test_duplicate_report_rejects_missing_key_column():
    with pytest.raises(KeyError, match="missing"):
        duplicate_report(sample_frame(), subset=["unknown_id"])


def test_range_violations_flags_below_above_and_non_numeric():
    frame = pd.DataFrame({"quantity": [0, 10, -1, 121, "bad", None]})
    result = range_violations(frame, {"quantity": (0, 120)})["quantity"]
    assert result["violation_count"] == 3
    assert result["row_indices"] == ["2", "3", "4"]


def test_range_violations_rejects_inverted_bounds():
    with pytest.raises(ValueError, match="Minimum exceeds"):
        range_violations(pd.DataFrame({"x": [1]}), {"x": (10, 0)})


def test_range_violations_rejects_missing_column():
    with pytest.raises(KeyError, match="missing"):
        range_violations(pd.DataFrame({"x": [1]}), {"y": (0, 2)})


def test_category_violations_flags_unknown_values_but_not_missing():
    frame = pd.DataFrame({"status": ["submitted", "partial", "unknown", None]})
    result = category_violations(frame, {"status": ["submitted", "partial"]})["status"]
    assert result["invalid_count"] == 1
    assert result["invalid_values"] == {"unknown": 1}


def test_category_violations_rejects_missing_column():
    with pytest.raises(KeyError, match="missing"):
        category_violations(pd.DataFrame({"x": [1]}), {"status": ["ok"]})


def test_build_quality_report_is_json_serialisable_and_non_destructive():
    frame = sample_frame()
    before = frame.copy(deep=True)
    report = build_quality_report(
        frame,
        required_columns=["site_id", "week", "county", "quantity", "status"],
        duplicate_key=["site_id", "week"],
        ranges={"quantity": (0, 120)},
        allowed_categories={"status": ["submitted", "partial", "not_submitted"]},
    )
    encoded = json.dumps(report)
    assert report["row_count"] == 4
    assert report["duplicates"]["duplicate_keys"] == 1
    assert report["range_violations"]["quantity"]["violation_count"] == 2
    assert report["category_violations"]["status"]["invalid_count"] == 1
    assert frame.equals(before)
    assert '"row_count": 4' in encoded
