import numpy as np
import pandas as pd
import pytest

from module05.profiling import profile_dataframe
from module05.transformations import aggregate_table, safe_merge


def test_profile_contains_missingness_and_numeric_summary():
    data = pd.DataFrame({"count": [1, 2, np.nan], "category": ["a", "b", "a"]})
    profile = profile_dataframe(data)
    assert profile["rows"] == 3
    assert profile["column_profiles"]["count"]["missing"] == 1
    assert "numeric_summary" in profile["column_profiles"]["count"]
    assert profile["column_profiles"]["category"]["top_categories"]["a"] == 2


def test_safe_merge_enforces_relationship():
    left = pd.DataFrame({"site_id": ["A", "A"], "value": [1, 2]})
    right = pd.DataFrame({"site_id": ["A"], "county": ["X"]})
    result = safe_merge(left, right, on="site_id", validate="many_to_one")
    assert len(result) == 2
    duplicate_parent = pd.concat([right, right], ignore_index=True)
    with pytest.raises(pd.errors.MergeError):
        safe_merge(left, duplicate_parent, on="site_id", validate="many_to_one")


def test_aggregate_table_named_metrics():
    data = pd.DataFrame({"county": ["X", "X", "Y"], "amount": [1, 3, 8]})
    result = aggregate_table(data, group_by="county", metrics={"total": ("amount", "sum"), "average": ("amount", "mean")})
    assert result.set_index("county").loc["X", "total"] == 4
    assert result.set_index("county").loc["Y", "average"] == 8
