import pytest

from module08.synthetic import make_service_profiles, make_two_moons


def test_service_profile_generator_is_deterministic_and_separates_metadata():
    first = make_service_profiles(n_samples=400, contamination=0.05, random_state=11)
    second = make_service_profiles(n_samples=400, contamination=0.05, random_state=11)
    assert first.equals(second)
    assert len(first) == 400
    assert first["reference_profile"].nunique() == 4
    assert first["is_synthetic_anomaly"].sum() == 20
    assert "reference_profile" not in first.drop(
        columns=["record_id", "reference_profile", "is_synthetic_anomaly"]
    ).columns


def test_service_profile_generator_validates_parameters():
    with pytest.raises(ValueError):
        make_service_profiles(n_samples=50)
    with pytest.raises(ValueError):
        make_service_profiles(contamination=0.5)


def test_two_moons_generator_is_deterministic():
    assert make_two_moons(200, random_state=4).equals(
        make_two_moons(200, random_state=4)
    )
