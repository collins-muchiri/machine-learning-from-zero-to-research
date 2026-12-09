"""Reproducibility metadata for versioned feature definitions in Module 12."""

from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass
from datetime import datetime


@dataclass(frozen=True)
class FeatureDefinition:
    """Describe one engineered feature and the rule that produces it."""

    name: str
    dtype: str
    source: str
    transformation: str
    description: str = ""

    def __post_init__(self) -> None:
        for field_name in ("name", "dtype", "source", "transformation"):
            value = getattr(self, field_name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field_name} must be a non-empty string")


@dataclass(frozen=True)
class FeatureManifest:
    """Capture the inputs needed to identify a reproducible feature definition.

    This is a serialisable manifest, not a feature-store server or a substitute
    for retaining the source data and trained preprocessing artifact.
    """

    name: str
    version: str
    source_snapshot: str
    features: tuple[FeatureDefinition, ...]
    fit_data_cutoff: str | None = None
    code_revision: str | None = None

    def __post_init__(self) -> None:
        for field_name in ("name", "version", "source_snapshot"):
            value = getattr(self, field_name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field_name} must be a non-empty string")
        features = tuple(self.features)
        if not features:
            raise ValueError("features must contain at least one FeatureDefinition")
        if not all(isinstance(feature, FeatureDefinition) for feature in features):
            raise TypeError("features must contain FeatureDefinition objects")
        names = [feature.name for feature in features]
        if len(names) != len(set(names)):
            raise ValueError("feature names must be unique")
        if self.fit_data_cutoff is not None:
            if not isinstance(self.fit_data_cutoff, str):
                raise ValueError("fit_data_cutoff must be an ISO-8601 string or None")
            try:
                datetime.fromisoformat(self.fit_data_cutoff.replace("Z", "+00:00"))
            except ValueError as exc:
                raise ValueError("fit_data_cutoff must be a valid ISO-8601 timestamp") from exc
        if self.code_revision is not None and not self.code_revision.strip():
            raise ValueError("code_revision must be non-empty when supplied")
        object.__setattr__(self, "features", features)

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-serialisable manifest with a stable field structure."""
        return {
            "name": self.name,
            "version": self.version,
            "source_snapshot": self.source_snapshot,
            "fit_data_cutoff": self.fit_data_cutoff,
            "code_revision": self.code_revision,
            "features": [asdict(feature) for feature in self.features],
        }

    @classmethod
    def from_dict(cls, payload: dict[str, object]) -> "FeatureManifest":
        """Reconstruct a manifest from the output of `to_dict`."""
        if not isinstance(payload, dict):
            raise TypeError("payload must be a dictionary")
        raw_features = payload.get("features")
        if not isinstance(raw_features, list):
            raise ValueError("payload features must be a list")
        features: list[FeatureDefinition] = []
        for item in raw_features:
            if not isinstance(item, dict):
                raise ValueError("each feature definition must be a dictionary")
            features.append(FeatureDefinition(**item))
        return cls(
            name=payload.get("name"),  # type: ignore[arg-type]
            version=payload.get("version"),  # type: ignore[arg-type]
            source_snapshot=payload.get("source_snapshot"),  # type: ignore[arg-type]
            features=tuple(features),
            fit_data_cutoff=payload.get("fit_data_cutoff"),  # type: ignore[arg-type]
            code_revision=payload.get("code_revision"),  # type: ignore[arg-type]
        )

    @property
    def fingerprint(self) -> str:
        """Return a SHA-256 fingerprint of the canonical manifest content."""
        payload = json.dumps(self.to_dict(), sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()
