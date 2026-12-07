import json
import pytest

from module05.provenance import build_manifest, sha256_file, write_manifest


def test_sha256_and_manifest(tmp_path):
    source = tmp_path / "source.csv"
    source.write_text("a,b\n1,2\n", encoding="utf-8")
    digest = sha256_file(source)
    assert len(digest) == 64
    manifest = build_manifest([source], source_description="synthetic example", licence="CC0-1.0", synthetic=True)
    assert manifest["synthetic"] is True
    assert manifest["files"][0]["sha256"] == digest
    output = write_manifest(manifest, tmp_path / "reports" / "manifest.json")
    assert json.loads(output.read_text())["files"][0]["path"] == str(source)


def test_manifest_requires_description_and_licence(tmp_path):
    source = tmp_path / "x"
    source.write_text("x")
    with pytest.raises(ValueError):
        build_manifest([source], source_description="", licence="CC0")
    with pytest.raises(FileNotFoundError):
        sha256_file(tmp_path / "missing")
