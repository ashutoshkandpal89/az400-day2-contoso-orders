import pytest
from app import calculate_total


def test_calculate_total():
    assert calculate_total(100, 3) == 300


def test_single_item():
    assert calculate_total(50, 1) == 50


def test_zero_price():
    assert calculate_total(0, 2) == 0


def test_invalid_quantity():
    with pytest.raises(ValueError):
        calculate_total(100, 0)


def test_negative_price():
    with pytest.raises(ValueError):
        calculate_total(-100, 1)
