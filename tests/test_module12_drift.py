import numpy as np
import pandas as pd
import pytest

from module12.drift import feature_drift_report, population_stability_index


def test_psi_is_zero_for_identical_distributions() -> None:
    values = np.arange(100, dtype=float)
    assert population_stability_index(values, values.copy()) == pytest.approx(0.0)


def test_psi_increases_when_numeric_distribution_moves() -> None:
    reference = np.linspace(0, 1, 500)
    current = np.linspace(4, 5, 500)
    assert population_stability_index(reference, current, bins=10) > 0.5


def test_categorical_psi_detects_new_levels_and_missingness() -> None:
    reference = ["north"] * 8 + ["south"] * 2
    current = ["north"] * 2 + ["south"] * 2 + ["west"] * 5 + [None]
    assert population_stability_index(reference, current, feature_type="categorical") > 0
    assert population_stability_index([1, "1"], [1, "1"], feature_type="categorical") == pytest.approx(0)


def test_numeric_psi_rejects_infinite_values_and_bad_configuration() -> None:
    with pytest.raises(ValueError, match="infinity"):
        population_stability_index([1, 2], [1, np.inf])
    with pytest.raises(ValueError, match="bins"):
        population_stability_index([1, 2], [2, 3], bins=1)
    with pytest.raises(ValueError, match="feature_type"):
        population_stability_index([1, 2], [2, 3], feature_type="text")


def test_feature_drift_report_includes_psi_and_missing_rates() -> None:
    reference = pd.DataFrame(
        {"income": [10.0, 11.0, np.nan, 12.0], "region": ["a", "b", "a", "a"]}
    )
    current = pd.DataFrame(
        {"income": [10.0, 30.0, np.nan, np.nan], "region": ["b", "b", "c", "c"]}
    )
    report = feature_drift_report(
        reference,
        current,
        numeric_features=("income",),
        categorical_features=("region",),
    )
    assert report["feature"].tolist() == ["income", "region"]
    assert report.loc[0, "current_missing_rate"] == pytest.approx(0.5)
    assert report["psi"].ge(0).all()
