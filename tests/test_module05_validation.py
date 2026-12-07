import pandas as pd
import pytest

from module05.validation import audit_dataframe, validate_foreign_key, validate_schema, write_quality_report


def test_schema_reports_missing_and_extra_columns():
    result = validate_schema(pd.DataFrame({"a": [1], "extra": [2]}), required_columns=["a", "b"])
    assert result["valid"] is False
    assert result["missing_columns"] == ["b"]
    with pytest.raises(ValueError):
        validate_schema(pd.DataFrame({"a": [1], "extra": [2]}), required_columns=["a"], allowed_extra_columns=False)


def test_audit_reports_missing_duplicates_ranges_and_categories(tmp_path):
    data = pd.DataFrame({"id": ["x", "x", "z"], "quantity": [1, -2, None], "type": ["known", "odd", None]})
    report = audit_dataframe(
        data, primary_key="id", required_columns=["id", "quantity"],
        numeric_ranges={"quantity": (0, 10)}, allowed_categories={"type": ["known"]},
    )
    assert report["duplicate_primary_key_rows"] == 2
    assert report["missing_by_column"]["quantity"] == 1
    assert report["range_violations"]["quantity"]["count"] == 1
    assert report["category_violations"]["type"]["values"] == ["odd"]
    path = write_quality_report(report, tmp_path / "quality.json")
    assert path.is_file()


def test_foreign_key_reports_null_and_unmatched_values():
    child = pd.DataFrame({"site_id": ["A", "missing", None]})
    parent = pd.DataFrame({"site_id": ["A", "B"]})
    result = validate_foreign_key(child, parent, child_key="site_id", parent_key="site_id")
    assert result["valid"] is False
    assert result["null_child_keys"] == 1
    assert result["unmatched_values"] == ["missing"]
