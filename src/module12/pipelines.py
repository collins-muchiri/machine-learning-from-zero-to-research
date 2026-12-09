"""Leakage-safe preprocessing and representation pipelines for Module 12."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin, clone
from sklearn.compose import ColumnTransformer
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import Normalizer, OneHotEncoder, PolynomialFeatures, StandardScaler
from sklearn.utils.validation import check_is_fitted

from module12.schema import FeatureSchema
from module12.transformers import DateTimeFeatureExtractor, RareCategoryGrouper


def make_preprocessor(
    schema: FeatureSchema,
    *,
    scale_numeric: bool = True,
    polynomial_degree: int = 1,
    categorical_min_frequency: int | float | None = None,
    text_max_features: int = 2_000,
) -> Pipeline:
    """Build a train-fitted preprocessor for heterogeneous tabular features.

    The returned pipeline accepts a DataFrame and fits imputers, scalers,
    category vocabularies and text vocabularies only when `fit` is called.
    Put it inside the final model Pipeline before cross-validation or parameter
    search. Never fit this preprocessor on the full dataset before splitting.
    """
    if not isinstance(schema, FeatureSchema):
        raise TypeError("schema must be a FeatureSchema")
    if isinstance(polynomial_degree, bool) or not isinstance(polynomial_degree, int):
        raise ValueError("polynomial_degree must be an integer")
    if polynomial_degree < 1:
        raise ValueError("polynomial_degree must be at least one")
    if not isinstance(scale_numeric, bool):
        raise ValueError("scale_numeric must be a boolean")
    if isinstance(text_max_features, bool) or not isinstance(text_max_features, int):
        raise ValueError("text_max_features must be a positive integer")
    if text_max_features < 1:
        raise ValueError("text_max_features must be a positive integer")

    branches: list[tuple[str, Any, Any]] = []

    if schema.numeric:
        numeric_steps: list[tuple[str, object]] = [
            ("impute", SimpleImputer(strategy="median", keep_empty_features=True))
        ]
        if scale_numeric:
            numeric_steps.append(("scale", StandardScaler()))
        if polynomial_degree > 1:
            numeric_steps.append(
                ("polynomial", PolynomialFeatures(degree=polynomial_degree, include_bias=False))
            )
            if scale_numeric:
                numeric_steps.append(("scale_expanded", StandardScaler()))
        branches.append(
            ("numeric", Pipeline(numeric_steps), list(schema.numeric))
        )

    if schema.categorical:
        categorical_steps: list[tuple[str, object]] = []
        if categorical_min_frequency is not None:
            categorical_steps.append(
                ("group_rare", RareCategoryGrouper(min_frequency=categorical_min_frequency))
            )
        categorical_steps.extend(
            [
                ("impute", SimpleImputer(strategy="most_frequent", keep_empty_features=True)),
                (
                    "onehot",
                    OneHotEncoder(
                        handle_unknown="ignore",
                        min_frequency=None,
                        sparse_output=True,
                    ),
                ),
            ]
        )
        branches.append(
            ("categorical", Pipeline(categorical_steps), list(schema.categorical))
        )

    if schema.datetime:
        datetime_steps: list[tuple[str, object]] = [
            ("extract", DateTimeFeatureExtractor(columns=schema.datetime, errors="coerce")),
            ("impute", SimpleImputer(strategy="median", keep_empty_features=True)),
            ("scale", StandardScaler()),
        ]
        branches.append(
            ("datetime", Pipeline(datetime_steps), list(schema.datetime))
        )

    for column in schema.text:
        branches.append(
            (
                f"text_{column}",
                TfidfVectorizer(max_features=text_max_features, strip_accents="unicode"),
                column,
            )
        )

    if not branches:
        raise ValueError("schema must define at least one feature group")

    columns = ColumnTransformer(
        transformers=branches,
        remainder="drop",
        sparse_threshold=0.3,
        verbose_feature_names_out=True,
    )
    return Pipeline([("validate", _SchemaValidator(schema)), ("columns", columns)])


def make_model_pipeline(
    schema: FeatureSchema,
    estimator: BaseEstimator,
    *,
    scale_numeric: bool = True,
    polynomial_degree: int = 1,
    categorical_min_frequency: int | float | None = None,
    text_max_features: int = 2_000,
) -> Pipeline:
    """Combine train-fitted preprocessing and a cloned estimator.

    Cloning avoids unexpectedly mutating a caller's estimator instance. The
    full pipeline can be passed directly to cross-validation and search tools.
    """
    if not hasattr(estimator, "fit") or not hasattr(estimator, "predict"):
        raise TypeError("estimator must provide fit and predict methods")
    preprocessor = make_preprocessor(
        schema,
        scale_numeric=scale_numeric,
        polynomial_degree=polynomial_degree,
        categorical_min_frequency=categorical_min_frequency,
        text_max_features=text_max_features,
    )
    return Pipeline(
        [
            ("preprocessing", preprocessor),
            ("model", clone(estimator)),
        ]
    )


def make_text_embedding_pipeline(
    *,
    max_features: int = 5_000,
    n_components: int = 32,
    random_state: int = 42,
) -> Pipeline:
    """Create a deterministic TF-IDF to latent semantic embedding pipeline."""
    for name, value in (("max_features", max_features), ("n_components", n_components)):
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise ValueError(f"{name} must be a positive integer")
    if random_state is not None and (
        isinstance(random_state, bool) or not isinstance(random_state, int)
    ):
        raise ValueError("random_state must be an integer or None")
    return Pipeline(
        [
            ("tfidf", TfidfVectorizer(max_features=max_features, strip_accents="unicode")),
            ("svd", TruncatedSVD(n_components=n_components, random_state=random_state)),
            ("normalise", Normalizer(copy=False)),
        ]
    )


class _SchemaValidator(BaseEstimator, TransformerMixin):
    """Validate DataFrame columns before a ColumnTransformer uses them."""

    def __init__(self, schema: FeatureSchema) -> None:
        self.schema = schema

    def fit(self, X: pd.DataFrame, y: object = None) -> "_SchemaValidator":
        self.schema.validate_frame(X)
        self.feature_names_in_ = X.columns.to_numpy(dtype=object)
        return self

    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        self.schema.validate_frame(X)
        return X

    def get_feature_names_out(
        self,
        input_features: Sequence[str] | None = None,
    ) -> np.ndarray:
        """Expose the original DataFrame column names to downstream pipelines."""
        check_is_fitted(self, attributes=["feature_names_in_"])
        if input_features is not None and tuple(input_features) != tuple(self.feature_names_in_):
            raise ValueError("input_features must match the fitted DataFrame columns")
        return self.feature_names_in_.copy()
