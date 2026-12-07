"""Automated checks for beginner-friendly, reusable Python examples."""

import pytest

from bank_account_class import Account
from classify_grade import classify_grade
from decimal_to_base_converter import decimal_to_any_base
from linear_search import linear_search_iterative, linear_search_recursive
from square_number import square


@pytest.mark.parametrize(
    ("number", "expected"),
    [(0, 0), (2, 4), (3, 9), (-4, 16)],
)
def test_square(number, expected):
    assert square(number) == expected


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (100, "A"),
        (90, "A"),
        (89, "B"),
        (80, "B"),
        (79, "C"),
        (70, "C"),
        (69, "D"),
        (60, "D"),
        (59, "F"),
        (0, "F"),
    ],
)
def test_grade_boundaries(score, expected):
    assert classify_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_grade_rejects_out_of_range_scores(score):
    with pytest.raises(ValueError):
        classify_grade(score)


def test_account_deposit_and_withdraw():
    account = Account()
    account.deposit(250)
    account.withdraw(75)
    assert account.balance == 175


@pytest.mark.parametrize("amount", [0, -1])
def test_account_rejects_non_positive_deposits(amount):
    with pytest.raises(ValueError):
        Account().deposit(amount)


def test_account_rejects_withdrawal_above_balance():
    account = Account()
    account.deposit(20)
    with pytest.raises(ValueError, match="Insufficient funds"):
        account.withdraw(21)


@pytest.mark.parametrize(
    ("values", "target", "expected"),
    [
        ([], 5, -1),
        ([10, 20, 30], 10, 0),
        ([10, 20, 30], 30, 2),
        ([5, 7, 7, 9], 7, 1),
        ([1, 2, 3], 8, -1),
    ],
)
def test_iterative_linear_search(values, target, expected):
    assert linear_search_iterative(values, target) == expected


@pytest.mark.parametrize(
    ("values", "target", "expected"),
    [
        ([], 5, -1),
        ([10, 20, 30], 10, 0),
        ([10, 20, 30], 30, 2),
        ([5, 7, 7, 9], 7, 1),
        ([1, 2, 3], 8, -1),
    ],
)
def test_recursive_linear_search(values, target, expected):
    assert linear_search_recursive(values, target) == expected


@pytest.mark.parametrize(
    ("number", "base", "expected"),
    [
        (0, 2, "0"),
        (10, 2, "1010"),
        (255, 16, "FF"),
        (35, 36, "Z"),
        (2026, 10, "2026"),
    ],
)
def test_decimal_to_base(number, base, expected):
    assert decimal_to_any_base(number, base) == expected


@pytest.mark.parametrize(("number", "base"), [(-1, 2), (10, 1), (10, 37)])
def test_decimal_to_base_rejects_invalid_arguments(number, base):
    with pytest.raises(ValueError):
        decimal_to_any_base(number, base)
