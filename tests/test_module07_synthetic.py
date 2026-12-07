from module07.synthetic import make_referral_records, make_service_panel


def test_synthetic_generators_are_deterministic_and_have_expected_shapes():
    panel_a = make_service_panel(n_sites=12, n_months=12, random_state=2)
    panel_b = make_service_panel(n_sites=12, n_months=12, random_state=2)
    assert panel_a.equals(panel_b)
    assert len(panel_a) == 144
    assert panel_a["site_id"].nunique() == 12
    assert panel_a["month_index"].nunique() == 12

    referrals_a = make_referral_records(n_samples=300, n_sites=12, random_state=3)
    referrals_b = make_referral_records(n_samples=300, n_sites=12, random_state=3)
    assert referrals_a.equals(referrals_b)
    assert len(referrals_a) == 300
    assert referrals_a["referral_completed"].isin([0, 1]).all()
    prevalence = referrals_a["referral_completed"].mean()
    assert 0.10 < prevalence < 0.50
