"""Determine whether an integer is even or odd."""


def is_even(number):
    """Return True if number is divisible by two without a remainder."""
    return number % 2 == 0


def main():
    """Read an integer and print its parity."""
    try:
        number = int(input("Enter a whole number: "))
    except ValueError:
        print("Please enter a valid whole number.")
        return

    print("even" if is_even(number) else "odd")


if __name__ == "__main__":
    main()
