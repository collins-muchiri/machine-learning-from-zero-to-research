"""Portable readers and writers for common analytical data formats."""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

import pandas as pd
import requests


SUPPORTED_FORMATS = {".csv", ".json", ".jsonl", ".ndjson", ".xlsx", ".parquet"}


def read_table(path: str | Path, *, sheet_name: str | int = 0) -> pd.DataFrame:
    """Read a CSV, JSON, JSON Lines, Excel or Parquet file into a DataFrame."""
    source = Path(path)
    if not source.is_file():
        raise FileNotFoundError(f"Data file does not exist: {source}")
    suffix = source.suffix.lower()
    if suffix not in SUPPORTED_FORMATS:
        raise ValueError(f"Unsupported format {suffix!r}; expected one of {sorted(SUPPORTED_FORMATS)}")
    if suffix == ".csv":
        return pd.read_csv(source)
    if suffix == ".json":
        try:
            return pd.read_json(source)
        except ValueError:
            with source.open(encoding="utf-8") as handle:
                payload: Any = json.load(handle)
            if isinstance(payload, dict) and isinstance(payload.get("data"), list):
                payload = payload["data"]
            if not isinstance(payload, list):
                raise ValueError("JSON must contain a list of records or an object with a data list")
            return pd.DataFrame(payload)
    if suffix in {".jsonl", ".ndjson"}:
        return pd.read_json(source, lines=True)
    if suffix == ".xlsx":
        return pd.read_excel(source, sheet_name=sheet_name)
    return pd.read_parquet(source)


def read_sql_table(
    database: str | Path,
    table_name: str,
    *,
    query: str | None = None,
) -> pd.DataFrame:
    """Read a SQLite table or a caller-supplied SELECT query.

    Table names are quoted as identifiers. For complex queries, pass a SELECT
    statement. Do not pass untrusted SQL from external users.
    """
    if not table_name.strip() and query is None:
        raise ValueError("table_name or query must be provided")
    if query is not None and not query.lstrip().lower().startswith(("select", "with")):
        raise ValueError("query must be a SELECT or WITH query")
    with sqlite3.connect(database) as connection:
        if query is not None:
            return pd.read_sql_query(query, connection)
        safe_name = '"' + table_name.replace('"', '""') + '"'
        return pd.read_sql_query(f"SELECT * FROM {safe_name}", connection)


def write_table(data: pd.DataFrame, path: str | Path, *, index: bool = False) -> Path:
    """Write a DataFrame based on the destination extension."""
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    suffix = destination.suffix.lower()
    if suffix == ".csv":
        data.to_csv(destination, index=index)
    elif suffix == ".json":
        data.to_json(destination, orient="records", indent=2, date_format="iso")
    elif suffix in {".jsonl", ".ndjson"}:
        data.to_json(destination, orient="records", lines=True, date_format="iso")
    elif suffix == ".xlsx":
        data.to_excel(destination, index=index)
    elif suffix == ".parquet":
        data.to_parquet(destination, index=index)
    else:
        raise ValueError(f"Unsupported output format: {suffix!r}")
    return destination


def fetch_json_api(url: str, *, timeout: float = 10.0, params: dict[str, Any] | None = None) -> Any:
    """Fetch JSON from a public API with a bounded timeout and status checks."""
    if not url.startswith(("https://", "http://")):
        raise ValueError("url must use http or https")
    if timeout <= 0 or timeout > 60:
        raise ValueError("timeout must be greater than zero and no more than 60 seconds")
    response = requests.get(url, params=params, timeout=timeout)
    response.raise_for_status()
    try:
        return response.json()
    except requests.exceptions.JSONDecodeError as exc:
        raise ValueError("API response was not valid JSON") from exc
