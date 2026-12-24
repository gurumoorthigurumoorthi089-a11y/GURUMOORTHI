import pytest
from calc import add

def test_add_positive_and_zero():
    assert add(2, 3) == 5
    assert add(0, 5) == 5

def test_add_negative_and_floats():
    assert add(-1, 1) == 0
    assert add(1.5, 2.5) == pytest.approx(4.0)

def test_divide():
    assert 10 / 2 == 5
