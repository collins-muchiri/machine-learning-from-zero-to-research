import sqlite3
import pandas as pd
import pytest

from module05.io import fetch_json_api, read_sql_table, read_table, write_table


def test_csv_json_and_jsonl_round_trips(tmp_path):
    original = pd.DataFrame({"site_id": ["A", "B"], "count": [2, 4]})
    csv_path = write_table(original, tmp_path / "data.csv")
    json_path = write_table(original, tmp_path / "data.json")
    jsonl_path = write_table(original, tmp_path / "data.jsonl")
    pd.testing.assert_frame_equal(read_table(csv_path), original)
    pd.testing.assert_frame_equal(read_table(json_path), original)
    pd.testing.assert_frame_equal(read_table(jsonl_path), original)


def test_parquet_round_trip(tmp_path):
    original = pd.DataFrame({"value": [1, 2, 3]})
    path = write_table(original, tmp_path / "data.parquet")
    pd.testing.assert_frame_equal(read_table(path), original)


def test_sqlite_table_and_query(tmp_path):
    database = tmp_path / "data.sqlite"
    with sqlite3.connect(database) as connection:
        pd.DataFrame({"site_id": ["A"], "count": [3]}).to_sql("records", connection, index=False)
    assert read_sql_table(database, "records").iloc[0]["count"] == 3
    assert len(read_sql_table(database, "records", query="SELECT * FROM records")) == 1


def test_reader_rejects_missing_and_unsupported_files(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_table(tmp_path / "missing.csv")
    path = tmp_path / "data.txt"
    path.write_text("not a supported format")
    with pytest.raises(ValueError, match="Unsupported"):
        read_table(path)


def test_api_request_validates_url_and_timeout():
    with pytest.raises(ValueError, match="http"):
        fetch_json_api("ftp://example.com")
    with pytest.raises(ValueError, match="timeout"):
        fetch_json_api("https://example.com", timeout=100)
