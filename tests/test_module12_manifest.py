import pytest

from module12.manifest import FeatureDefinition, FeatureManifest


def sample_manifest() -> FeatureManifest:
    return FeatureManifest(
        name="service-demand-features",
        version="1.0.0",
        source_snapshot="synthetic-seed-1201",
        fit_data_cutoff="2026-01-31T23:59:59Z",
        code_revision="abc123",
        features=(
            FeatureDefinition(
                name="demand_lag_1",
                dtype="float64",
                source="daily_demand",
                transformation="grouped shift by one observation",
            ),
            FeatureDefinition(
                name="region_frequency",
                dtype="float64",
                source="region",
                transformation="training-set category frequency",
            ),
        ),
    )


def test_manifest_round_trip_and_stable_fingerprint() -> None:
    manifest = sample_manifest()
    restored = FeatureManifest.from_dict(manifest.to_dict())
    assert restored == manifest
    assert restored.fingerprint == manifest.fingerprint
    assert len(manifest.fingerprint) == 64


def test_manifest_fingerprint_changes_when_contract_changes() -> None:
    first = sample_manifest()
    second = FeatureManifest(
        name=first.name,
        version="1.0.1",
        source_snapshot=first.source_snapshot,
        features=first.features,
        fit_data_cutoff=first.fit_data_cutoff,
        code_revision=first.code_revision,
    )
    assert first.fingerprint != second.fingerprint


def test_manifest_requires_unique_features_and_valid_cutoff() -> None:
    feature = FeatureDefinition("x", "float64", "source", "identity")
    with pytest.raises(ValueError, match="unique"):
        FeatureManifest("features", "1.0", "snapshot", features=(feature, feature))
    with pytest.raises(ValueError, match="ISO-8601"):
        FeatureManifest(
            "features", "1.0", "snapshot", features=(feature,), fit_data_cutoff="yesterday"
        )


def test_manifest_from_dict_rejects_malformed_feature_fields() -> None:
    payload = sample_manifest().to_dict()
    payload["features"] = [{"name": "x", "dtype": None, "source": "source", "transformation": "identity"}]
    with pytest.raises(ValueError, match="fields must be strings"):
        FeatureManifest.from_dict(payload)


def test_feature_definition_requires_non_empty_fields() -> None:
    with pytest.raises(ValueError, match="name"):
        FeatureDefinition("", "float64", "source", "identity")
