"""Tests for the square() function."""

from square_number import square


def test_square_positive_numbers():
    assert square(2) == 4
    assert square(3) == 9


def test_square_negative_numbers():
    assert square(-2) == 4
    assert square(-3) == 9


def test_square_zero():
    assert square(0) == 0
