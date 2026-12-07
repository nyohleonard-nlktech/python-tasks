"""A simple manual test runner for the square() function."""

from square_number import square


def test_square():
    cases = [(2, 4), (3, 9), (-1, 1), (0, 0)]
    for number, expected in cases:
        actual = square(number)
        if actual == expected:
            print(f"PASS: square({number}) == {expected}")
        else:
            print(f"FAIL: square({number}) returned {actual}; expected {expected}")


def main():
    test_square()


if __name__ == "__main__":
    main()
