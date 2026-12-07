"""Build and display a string containing a requested number of meows."""


def meow(number):
    """Return number lines containing the word 'meow'.

    Args:
        number: A non-negative integer specifying the number of lines.

    Raises:
        TypeError: If number is not an integer.
        ValueError: If number is negative.
    """
    if not isinstance(number, int) or isinstance(number, bool):
        raise TypeError("The number of meows must be an integer.")
    if number < 0:
        raise ValueError("The number of meows cannot be negative.")
    return "meow\n" * number


def main():
    """Read a count and display the resulting meows."""
    try:
        count = int(input("How many times should I meow? "))
        print(meow(count), end="")
    except ValueError as error:
        print(f"Invalid number: {error}")


if __name__ == "__main__":
    main()
