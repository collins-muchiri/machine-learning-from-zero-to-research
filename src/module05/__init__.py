"""Data science and scientific computing utilities for Module 05."""
from .io import read_table, read_sql_table, write_table, fetch_json_api
from .provenance import build_manifest, sha256_file, write_manifest
from .validation import audit_dataframe, validate_foreign_key, validate_schema, write_quality_report
from .cleaning import standardise_categories, parse_datetime, flag_iqr_outliers, deduplicate
from .profiling import profile_dataframe
from .transformations import safe_merge, aggregate_table
from .pipeline import run_service_pipeline, reconcile_stock

__all__ = [
    "read_table", "read_sql_table", "write_table", "fetch_json_api",
    "build_manifest", "sha256_file", "write_manifest",
    "audit_dataframe", "validate_foreign_key", "validate_schema", "write_quality_report",
    "standardise_categories", "parse_datetime", "flag_iqr_outliers", "deduplicate",
    "profile_dataframe", "safe_merge", "aggregate_table", "run_service_pipeline", "reconcile_stock",
]
