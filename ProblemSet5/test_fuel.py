import pytest
from fuel import gauge, convert


def test_invalid_numerator():
    with pytest.raises(ValueError):
        convert("a/4")
    with pytest.raises(ValueError):
        convert("3/2")
    with pytest.raises(ValueError):
        convert("a/3/4")


def test_invalid_denominator():
    with pytest.raises(ValueError):
        convert("1/a")
    with pytest.raises(ZeroDivisionError):
        convert("1/0")


def test_valid_fraction():
    assert convert("1/2") == 50
    assert convert("1/1") == 100


def test_gauge_levels():
    assert gauge(100) == "F"
    assert gauge(50) == "50%"
    assert gauge(99) == "F"
    assert gauge(1) == "E"



