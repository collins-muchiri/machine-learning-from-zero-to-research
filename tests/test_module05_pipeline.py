from pathlib import Path

from module05.pipeline import reconcile_stock, run_service_pipeline
import pandas as pd
import pytest


def test_stock_reconciliation_flags_mismatch_and_incomplete():
    data = pd.DataFrame({
        "opening_stock": [20, 10, None],
        "receipts": [5, 5, 3],
        "distributed": [10, 3, 1],
        "closing_stock": [15, 20, 2],
    })
    checked, report = reconcile_stock(data)
    assert report == {"rows": 3, "complete_rows": 2, "incomplete_rows": 1, "mismatch_rows": 1}
    assert checked["reconciliation_status"].tolist() == ["reconciles", "mismatch", "incomplete"]


def test_service_pipeline_writes_reproducible_outputs(tmp_path):
    repository = Path(__file__).resolve().parents[1]
    raw = repository / "data" / "module05" / "raw"
    result = run_service_pipeline(
        raw / "service_requests.csv",
        raw / "sites.csv",
        tmp_path,
        stock_path=raw / "monthly_stock.csv",
    )
    assert len(result["data"]) == 96
    assert result["report"]["duplicates_removed"] == 1
    assert result["report"]["site_relationship"]["unmatched_values"] == ["S999"]
    assert result["report"]["site_relationship"]["null_child_keys"] == 1
    assert result["report"]["stock_reconciliation"]["mismatch_rows"] == 1
    for name in [
        "clean_service_requests.csv",
        "service_summary.csv",
        "stock_reconciliation.csv",
        "quality_report.json",
        "provenance_manifest.json",
    ]:
        assert (tmp_path / name).is_file()


def test_stock_reconciliation_requires_expected_fields():
    with pytest.raises(KeyError):
        reconcile_stock(pd.DataFrame({"opening_stock": [1]}))
