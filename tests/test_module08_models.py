import numpy as np
import pytest

from module08.models import (
    build_anomaly_detectors,
    build_clusterers,
    fit_anomaly_detectors,
    fit_clusterers,
)
from module08.synthetic import make_service_profiles, make_two_moons


def test_clusterer_build_and_fit_returns_expected_models():
    data = make_service_profiles(n_samples=300, random_state=7)
    features = data.drop(columns=["record_id", "reference_profile", "is_synthetic_anomaly"])
    models = build_clusterers(n_clusters=4, dbscan_eps=0.8, min_samples=6)
    fitted = fit_clusterers(features, models)
    assert set(fitted) == {"kmeans", "agglomerative_ward", "dbscan", "gaussian_mixture"}
    for result in fitted.values():
        assert result["labels"].shape == (len(features),)
        assert np.issubdtype(result["labels"].dtype, np.integer)


def test_clusterer_configuration_validates_inputs():
    with pytest.raises(ValueError):
        build_clusterers(n_clusters=1)
    with pytest.raises(ValueError):
        build_clusterers(dbscan_eps=0)
    with pytest.raises(ValueError):
        build_clusterers(min_samples=1)
    with pytest.raises(ValueError):
        fit_clusterers([[1, np.nan], [2, 3], [4, 5]])


def test_anomaly_detectors_fit_and_return_sklearn_labels():
    data = make_service_profiles(n_samples=300, random_state=8)
    features = data.drop(columns=["record_id", "reference_profile", "is_synthetic_anomaly"])
    result = fit_anomaly_detectors(features, build_anomaly_detectors(contamination=0.05))
    assert set(result["detectors"]) == {"isolation_forest", "local_outlier_factor"}
    for model in result["detectors"].values():
        assert model["labels"].shape == (len(features),)
        assert set(np.unique(model["labels"])).issubset({-1, 1})


def test_anomaly_builder_validates_contamination():
    with pytest.raises(ValueError):
        build_anomaly_detectors(contamination=0)


def test_two_moons_data_shape():
    moons = make_two_moons(n_samples=250, random_state=1)
    assert moons.shape == (250, 3)
    assert moons["reference_shape"].nunique() == 2
