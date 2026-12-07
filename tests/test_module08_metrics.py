import numpy as np
import pytest

from module08.metrics import (
    anomaly_detection_metrics,
    cluster_size_summary,
    cluster_stability,
    cluster_validation_metrics,
)


def test_cluster_validation_internal_and_external_metrics():
    X = np.array([[0.0, 0.1], [0.1, 0.0], [5.0, 5.1], [5.1, 5.0], [2.5, 2.5]])
    labels = np.array([0, 0, 1, 1, -1])
    reference = np.array([0, 0, 1, 1, 0])
    result = cluster_validation_metrics(X, labels, reference_labels=reference)
    assert result["n_clusters"] == 2
    assert result["n_noise"] == 1
    assert result["noise_fraction"] == pytest.approx(0.2)
    assert -1 <= result["silhouette"] <= 1
    assert result["adjusted_rand"] > 0.5
    assert 0 <= result["normalized_mutual_info"] <= 1


def test_cluster_validation_handles_one_cluster_and_checks_shapes():
    X = np.arange(20, dtype=float).reshape(10, 2)
    result = cluster_validation_metrics(X, np.zeros(10))
    assert np.isnan(result["silhouette"])
    with pytest.raises(ValueError):
        cluster_validation_metrics(X, [0, 1])
    with pytest.raises(ValueError):
        cluster_validation_metrics(X, np.zeros(10), reference_labels=[0, 1])


def test_cluster_size_summary_includes_noise_and_sums_to_one():
    result = cluster_size_summary([0, 0, 1, 1, 1, -1])
    assert result["n"].sum() == 6
    assert result["fraction"].sum() == pytest.approx(1.0)
    assert result.loc[result["is_noise"], "n"].iloc[0] == 1


def test_cluster_stability_is_invariant_to_label_permutation():
    first = np.array([0, 0, 1, 1, 2, 2])
    second = np.array([2, 2, 0, 0, 1, 1])
    result = cluster_stability([first, second])
    assert result["mean_pairwise_ari"] == pytest.approx(1.0)


def test_cluster_stability_rejects_invalid_runs():
    with pytest.raises(ValueError):
        cluster_stability([[0, 1]])
    with pytest.raises(ValueError):
        cluster_stability([[0, 1], [0, 1, 2]])


def test_anomaly_metrics_expected_counts():
    result = anomaly_detection_metrics(
        [0, 1, 0, 1, 0],
        [1, -1, -1, 1, 1],
    )
    assert (result["tp"], result["fp"], result["tn"], result["fn"]) == (1, 1, 2, 1)
    assert result["precision"] == pytest.approx(0.5)
    assert result["recall"] == pytest.approx(0.5)
