import numpy as np
import pandas as pd
import pytest
from sklearn.linear_model import LogisticRegression

from module12 import FeatureSchema, make_model_pipeline, make_preprocessor, make_text_embedding_pipeline


def sample_frame() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "amount": [10.0, 12.0, np.nan, 18.0, 21.0, 25.0, 30.0, 33.0],
            "region": ["north", "south", "north", "east", "south", "north", "east", "south"],
            "opened": pd.date_range("2026-01-01", periods=8, freq="D").astype(str),
            "note": [
                "urgent document",
                "routine appointment",
                "status update",
                "urgent travel",
                "routine status",
                "document review",
                "travel appointment",
                "routine document",
            ],
        }
    )


def sample_schema() -> FeatureSchema:
    return FeatureSchema(
        numeric=("amount",),
        categorical=("region",),
        datetime=("opened",),
        text=("note",),
    )


def test_preprocessor_handles_mixed_columns_and_unseen_categories() -> None:
    frame = sample_frame()
    preprocessor = make_preprocessor(
        sample_schema(),
        polynomial_degree=2,
        categorical_min_frequency=2,
    )
    training = preprocessor.fit_transform(frame.iloc[:6])
    future = frame.iloc[6:].copy()
    future.loc[6, "region"] = "new-region"
    transformed = preprocessor.transform(future)
    assert training.shape[0] == 6
    assert transformed.shape[0] == 2
    assert training.shape[1] == transformed.shape[1]
    assert preprocessor.named_steps["columns"].get_feature_names_out().size == training.shape[1]
    assert preprocessor.get_feature_names_out().size == training.shape[1]


def test_model_pipeline_fits_and_predicts_from_raw_dataframe() -> None:
    frame = sample_frame()
    target = np.asarray([0, 0, 0, 1, 1, 1, 1, 1])
    model = make_model_pipeline(
        sample_schema(),
        LogisticRegression(max_iter=500),
        categorical_min_frequency=2,
    )
    model.fit(frame, target)
    predictions = model.predict(frame)
    assert predictions.shape == target.shape
    assert set(np.unique(predictions)).issubset({0, 1})


def test_text_embedding_pipeline_returns_dense_unit_vectors() -> None:
    documents = [
        "urgent document review",
        "routine status question",
        "appointment and travel support",
        "urgent travel request",
        "routine appointment update",
    ]
    embedding = make_text_embedding_pipeline(
        max_features=100, n_components=2, random_state=42
    )
    result = embedding.fit_transform(documents)
    assert result.shape == (5, 2)
    np.testing.assert_allclose(np.linalg.norm(result, axis=1), 1.0, atol=1e-6)


def test_preprocessor_rejects_invalid_options() -> None:
    with pytest.raises(ValueError, match="polynomial_degree"):
        make_preprocessor(sample_schema(), polynomial_degree=0)
    with pytest.raises(ValueError, match="text_max_features"):
        make_preprocessor(sample_schema(), text_max_features=0)
    with pytest.raises(TypeError, match="FeatureSchema"):
        make_preprocessor(None)
