"""Reproducible data pipeline for the synthetic service-record case study."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from .cleaning import deduplicate, parse_datetime, standardise_categories
from .profiling import profile_dataframe
from .transformations import safe_merge
from .validation import audit_dataframe, validate_foreign_key, write_quality_report
from .provenance import build_manifest, write_manifest


def reconcile_stock(data: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Compare reported stock balance with opening + receipts - distributed."""
    required = ["opening_stock", "receipts", "distributed", "closing_stock"]
    missing = [column for column in required if column not in data]
    if missing:
        raise KeyError(f"Missing stock columns: {missing}")
    result = data.copy()
    for column in required:
        result[column] = pd.to_numeric(result[column], errors="coerce")
    complete = result[required].notna().all(axis=1)
    result["expected_closing"] = result["opening_stock"] + result["receipts"] - result["distributed"]
    result["reconciliation_difference"] = result["closing_stock"] - result["expected_closing"]
    result["reconciliation_status"] = "incomplete"
    result.loc[complete & result["reconciliation_difference"].abs().le(1e-9), "reconciliation_status"] = "reconciles"
    result.loc[complete & result["reconciliation_difference"].abs().gt(1e-9), "reconciliation_status"] = "mismatch"
    report = {
        "rows": int(len(result)),
        "complete_rows": int(complete.sum()),
        "incomplete_rows": int((~complete).sum()),
        "mismatch_rows": int(result["reconciliation_status"].eq("mismatch").sum()),
    }
    return result, report


def run_service_pipeline(
    requests_path: str | Path,
    sites_path: str | Path,
    output_dir: str | Path,
    *,
    stock_path: str | Path | None = None,
) -> dict:
    """Clean and join request/site tables, optionally reconcile stock, and write outputs."""
    requests = pd.read_csv(requests_path)
    sites = pd.read_csv(sites_path)
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)

    raw_audit = audit_dataframe(
        requests,
        primary_key="request_id",
        required_columns=["request_id", "site_id", "request_date", "service_type", "quantity_requested", "quantity_delivered"],
        numeric_ranges={"quantity_requested": (0, None), "quantity_delivered": (0, None)},
        allowed_categories={
            "service_type": ["food assistance", "health referral", "shelter support", "cash support"]
        },
    )
    site_audit = audit_dataframe(sites, primary_key="site_id", required_columns=["site_id", "site_name", "county"])
    relationship_audit = validate_foreign_key(requests, sites, child_key="site_id", parent_key="site_id")

    clean, duplicates_removed = deduplicate(requests, subset=["request_id"])
    clean = standardise_categories(clean, "service_type")
    clean = parse_datetime(clean, "request_date")
    sites_clean = deduplicate(sites, subset=["site_id"])[0]
    joined = safe_merge(clean, sites_clean, on="site_id", how="left", validate="many_to_one")
    requested = pd.to_numeric(joined["quantity_requested"], errors="coerce")
    delivered = pd.to_numeric(joined["quantity_delivered"], errors="coerce")
    joined["quantity_delivered_rate"] = delivered.div(requested.where(requested.ne(0)))
    joined["request_month"] = joined["request_date"].dt.strftime("%Y-%m")

    joined.to_csv(output / "clean_service_requests.csv", index=False)
    summary = (
        joined.groupby(["county", "service_type"], dropna=False)
        .agg(request_count=("request_id", "count"),
             quantity_requested=("quantity_requested", "sum"),
             quantity_delivered=("quantity_delivered", "sum"))
        .reset_index()
    )
    summary.to_csv(output / "service_summary.csv", index=False)

    invalid_dates = int(joined["request_date"].isna().sum())
    report = {
        "requests_raw": raw_audit,
        "sites_raw": site_audit,
        "site_relationship": relationship_audit,
        "duplicates_removed": duplicates_removed,
        "invalid_dates_after_parsing": invalid_dates,
        "clean_rows": int(len(joined)),
        "profile": profile_dataframe(joined),
    }
    manifest_paths = [requests_path, sites_path]
    stock_result = None
    stock_report = None
    if stock_path is not None:
        stock_source = pd.read_csv(stock_path)
        stock_result, stock_report = reconcile_stock(stock_source)
        stock_result.to_csv(output / "stock_reconciliation.csv", index=False)
        report["stock_reconciliation"] = stock_report
        manifest_paths.append(stock_path)

    write_quality_report(report, output / "quality_report.json")
    manifest = build_manifest(
        manifest_paths,
        source_description="Deterministic synthetic training datasets for Module 05",
        licence="CC0-1.0; synthetic teaching data",
        synthetic=True,
    )
    write_manifest(manifest, output / "provenance_manifest.json")
    return {
        "data": joined,
        "summary": summary,
        "stock": stock_result,
        "report": report,
        "output_dir": output,
    }
