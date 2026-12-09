"""Reusable feature engineering and representation utilities for Module 12."""

from module12.drift import feature_drift_report, population_stability_index
from module12.manifest import FeatureDefinition, FeatureManifest
from module12.pipelines import (
    make_model_pipeline,
    make_preprocessor,
    make_text_embedding_pipeline,
)
from module12.schema import FeatureSchema, infer_feature_schema
from module12.selection import CorrelationFilter
from module12.temporal import build_lag_features
from module12.transformers import DateTimeFeatureExtractor, RareCategoryGrouper, TextStatistics

__all__ = [
    "CorrelationFilter",
    "DateTimeFeatureExtractor",
    "FeatureDefinition",
    "FeatureManifest",
    "FeatureSchema",
    "RareCategoryGrouper",
    "TextStatistics",
    "build_lag_features",
    "feature_drift_report",
    "infer_feature_schema",
    "make_model_pipeline",
    "make_preprocessor",
    "make_text_embedding_pipeline",
    "population_stability_index",
]
