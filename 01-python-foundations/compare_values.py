"""Compare two whole numbers entered by the user."""


def are_equal(first, second):
    """Return True when the two supplied values are equal."""
    return first == second


def main():
    """Read two integers and report whether they are equal."""
    try:
        first = int(input("What is x? "))
        second = int(input("What is y? "))
    except ValueError:
        print("Please enter valid whole numbers.")
        return

    if are_equal(first, second):
        print("x is equal to y")
    else:
        print("x is not equal to y")


if __name__ == "__main__":
    main()
