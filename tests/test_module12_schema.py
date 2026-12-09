import pandas as pd
import pytest

from module12.schema import FeatureSchema, infer_feature_schema


def test_feature_schema_validates_and_orders_declared_columns() -> None:
    schema = FeatureSchema(numeric=("age",), categorical=("region",), text=("notes",))
    frame = pd.DataFrame(
        {"notes": ["first"], "unused": [1], "region": ["north"], "age": [20]}
    )
    result = schema.validate_frame(frame)
    assert list(result.columns) == ["age", "region", "notes"]


def test_feature_schema_can_reject_undeclared_columns() -> None:
    schema = FeatureSchema(numeric=("age",))
    frame = pd.DataFrame({"age": [20], "unexpected": [1]})
    with pytest.raises(ValueError, match="undeclared"):
        schema.validate_frame(frame, allow_extra_features=False)


def test_feature_schema_rejects_string_groups_and_duplicate_and_overlapping_names() -> None:
    with pytest.raises(ValueError, match="not a string"):
        FeatureSchema(numeric="amount")
    with pytest.raises(ValueError, match="multiple groups"):
        FeatureSchema(numeric=("age",), categorical=("age",))
    with pytest.raises(ValueError, match="unique"):
        FeatureSchema(numeric=("age", "age"))


def test_feature_schema_reports_missing_columns() -> None:
    schema = FeatureSchema(numeric=("age", "income"))
    with pytest.raises(ValueError, match="missing required"):
        schema.validate_frame(pd.DataFrame({"age": [20]}))


def test_infer_feature_schema_keeps_text_explicit_and_booleans_categorical() -> None:
    frame = pd.DataFrame(
        {
            "amount": [2.0, 3.0],
            "active": [True, False],
            "occurred_at": pd.to_datetime(["2026-01-01", "2026-01-02"]),
            "description": ["late arrival", "on time"],
            "region": ["north", "south"],
        }
    )
    schema = infer_feature_schema(frame, text_features=("description",))
    assert schema.numeric == ("amount",)
    assert schema.categorical == ("active", "region")
    assert schema.datetime == ("occurred_at",)
    assert schema.text == ("description",)


def test_infer_feature_schema_rejects_overlapping_explicit_groups() -> None:
    frame = pd.DataFrame({"notes": ["a"]})
    with pytest.raises(ValueError, match="both datetime and text"):
        infer_feature_schema(frame, datetime_features=("notes",), text_features=("notes",))
