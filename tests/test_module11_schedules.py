import pytest

from module11.schedules import (
    cosine_decay,
    exponential_decay,
    linear_warmup_cosine,
    step_decay,
)


def test_exponential_decay_examples() -> None:
    assert exponential_decay(0.2, 0.1, 0) == pytest.approx(0.2)
    assert exponential_decay(0.2, 0.1, 5) == pytest.approx(0.121306, rel=1e-5)


def test_step_decay_boundaries() -> None:
    assert step_decay(0.1, 0.5, 4, 3) == pytest.approx(0.1)
    assert step_decay(0.1, 0.5, 4, 4) == pytest.approx(0.05)


def test_cosine_decay_endpoints() -> None:
    assert cosine_decay(0.1, 0.01, 0, 10) == pytest.approx(0.1)
    assert cosine_decay(0.1, 0.01, 10, 10) == pytest.approx(0.01)


def test_warmup_then_cosine() -> None:
    assert linear_warmup_cosine(0.1, 0.01, 0, 2, 10) == pytest.approx(0.0)
    assert linear_warmup_cosine(0.1, 0.01, 2, 2, 10) == pytest.approx(0.1)
    assert linear_warmup_cosine(0.1, 0.01, 10, 2, 10) == pytest.approx(0.01)


def test_schedule_rejects_invalid_parameters() -> None:
    with pytest.raises(ValueError):
        exponential_decay(0.1, -0.2, 3)
    with pytest.raises(ValueError):
        cosine_decay(0.1, 0.2, 1, 10)
