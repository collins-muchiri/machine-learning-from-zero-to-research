import numpy as np
import pytest
from module14.data import make_xor_classification

def test_xor_data_is_reproducible_and_balanced():
    X1, y1 = make_xor_classification(1000, random_state=7)
    X2, y2 = make_xor_classification(1000, random_state=7)
    np.testing.assert_array_equal(X1, X2)
    np.testing.assert_array_equal(y1, y2)
    assert X1.shape == (1000, 2)
    assert set(np.unique(y1)) == {0, 1}
    assert 0.4 < y1.mean() < 0.6

def test_xor_data_rejects_invalid_options():
    with pytest.raises(ValueError):
        make_xor_classification(10)
    with pytest.raises(ValueError):
        make_xor_classification(50, noise=-0.1)
