"""Dataset provenance and integrity helpers."""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable


def sha256_file(path: str | Path, *, chunk_size: int = 1024 * 1024) -> str:
    """Return the SHA-256 digest of a file without loading it all into memory."""
    source = Path(path)
    if not source.is_file():
        raise FileNotFoundError(source)
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    digest = hashlib.sha256()
    with source.open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_manifest(
    paths: Iterable[str | Path],
    *,
    source_description: str,
    licence: str,
    synthetic: bool = False,
) -> dict:
    """Create a machine-readable source register for a collection of files."""
    if not source_description.strip() or not licence.strip():
        raise ValueError("source_description and licence must be provided")
    files = []
    for item in paths:
        source = Path(item)
        files.append({
            "path": str(source),
            "size_bytes": source.stat().st_size,
            "sha256": sha256_file(source),
        })
    return {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "source_description": source_description,
        "licence": licence,
        "synthetic": bool(synthetic),
        "files": files,
    }


def write_manifest(manifest: dict, output_path: str | Path) -> Path:
    """Write a provenance manifest as formatted JSON."""
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return destination
