import pytest
from module04.probability import bayes_theorem, conditional_probability, total_probability

def test_conditional_probability():
    assert conditional_probability(0.18, 0.3) == pytest.approx(0.6)

def test_bayes_theorem():
    assert bayes_theorem(0.2, 0.8, 0.4) == pytest.approx(0.4)

def test_total_probability():
    assert total_probability({"a": 0.8, "b": 0.1}, {"a": 0.25, "b": 0.75}) == pytest.approx(0.275)

@pytest.mark.parametrize("args", [(0.4, 0.2), (0.1, 0), (1.2, 1)])
def test_conditional_probability_rejects_invalid_inputs(args):
    with pytest.raises(ValueError):
        conditional_probability(*args)

def test_total_probability_requires_normalised_priors():
    with pytest.raises(ValueError):
        total_probability({"a": 0.2}, {"a": 0.8})
