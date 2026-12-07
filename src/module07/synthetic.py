"""Deterministic synthetic datasets for validation and robustness teaching."""

from __future__ import annotations

import numpy as np
import pandas as pd


def make_service_panel(n_sites=48, n_months=30, random_state=42):
    """Create repeated monthly demand observations for synthetic sites."""
    if n_sites < 10 or n_months < 12:
        raise ValueError("Use at least 10 sites and 12 months for meaningful validation exercises")
    rng = np.random.default_rng(random_state)
    rows = []
    site_regions = np.arange(n_sites) % 6
    site_effects = rng.normal(0, 0.22, size=n_sites)
    base_households = rng.integers(500, 2600, size=n_sites)
    capacities = rng.integers(50, 220, size=n_sites)
    for month in range(n_months):
        seasonal = np.sin(2 * np.pi * month / 12)
        for site in range(n_sites):
            region = int(site_regions[site])
            rainfall = max(0.0, rng.normal(75 + 22 * seasonal + 4 * region, 18))
            households = max(250, base_households[site] + int(12 * month + rng.normal(0, 45)))
            access = float(np.clip(rng.normal(0.78 - 0.035 * region, 0.12), 0.1, 1.0))
            capacity = max(20, int(capacities[site] + rng.normal(0, 8)))
            log_rate = (
                3.65
                + 0.00032 * (households - 1200)
                + 0.0018 * (rainfall - 75)
                - 0.42 * access
                + 0.0018 * (capacity - 120)
                + 0.008 * month
                + 0.25 * seasonal
                + site_effects[site]
            )
            demand_rate = float(np.clip(np.exp(log_rate), 5, 300))
            requests = int(rng.poisson(demand_rate))
            rows.append({
                "site_id": f"S{site:03d}",
                "region_id": f"R{region:02d}",
                "month_index": month,
                "households": households,
                "rainfall_mm": round(rainfall, 2),
                "road_access_index": round(access, 3),
                "site_capacity": capacity,
                "service_requests": requests,
            })
    return pd.DataFrame(rows)


def make_referral_records(n_samples=2400, n_sites=48, n_months=24, random_state=43):
    """Create synthetic grouped, time-indexed, moderately imbalanced binary outcomes."""
    if n_samples < 200 or n_sites < 10 or n_months < 12:
        raise ValueError("Use at least 200 records, 10 sites and 12 months")
    rng = np.random.default_rng(random_state)
    site_regions = np.arange(n_sites) % 6
    site_effects = rng.normal(0, 0.35, size=n_sites)
    site_indices = rng.integers(0, n_sites, size=n_samples)
    cohort_month = rng.integers(0, n_months, size=n_samples)
    waiting = np.clip(rng.gamma(shape=2.2, scale=5.0, size=n_samples), 0, 45)
    distance = np.clip(rng.gamma(shape=2.0, scale=4.0, size=n_samples), 0.2, 35)
    follow_up = rng.binomial(1, 0.45, size=n_samples)
    complexity = rng.integers(0, 4, size=n_samples)
    language_match = rng.binomial(1, 0.78, size=n_samples)
    workload = np.clip(rng.normal(0.55, 0.18, size=n_samples), 0.05, 1.0)
    region_values = site_regions[site_indices]
    logits = (
        0.20
        - 0.052 * waiting
        - 0.035 * distance
        + 0.72 * follow_up
        - 0.42 * complexity
        + 0.50 * language_match
        - 0.68 * workload
        - 0.006 * cohort_month
        + site_effects[site_indices]
        - 0.025 * region_values
    )
    probabilities = 1 / (1 + np.exp(-logits))
    completed = rng.binomial(1, probabilities)
    return pd.DataFrame({
        "record_id": [f"REF{i:05d}" for i in range(n_samples)],
        "site_id": [f"S{i:03d}" for i in site_indices],
        "region_id": [f"R{i:02d}" for i in region_values],
        "cohort_month": cohort_month,
        "waiting_days": np.round(waiting, 2),
        "travel_distance_km": np.round(distance, 2),
        "follow_up_contact": follow_up,
        "case_complexity": complexity,
        "language_match": language_match,
        "site_workload": np.round(workload, 3),
        "referral_completed": completed,
    })
