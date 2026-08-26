import pytest

def test_floating_comparison():
    assert 0.1 + 0.2 == pytest.approx(0.3)

def test_floating_comparison_1():
    assert 0.1 + 0.2 == 0.3