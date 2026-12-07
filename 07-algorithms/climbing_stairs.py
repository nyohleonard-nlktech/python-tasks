"""Count the ways to climb stairs using steps of one or two."""


def climbing_stairs(number):
    """Return the number of ways to climb number stairs."""
    if not isinstance(number, int) or isinstance(number, bool):
        raise TypeError("Number of stairs must be an integer.")
    if number < 0:
        raise ValueError("Number of stairs cannot be negative.")
    if number == 0:
        return 1

    previous, current = 1, 1
    for _ in range(2, number + 1):
        previous, current = current, previous + current
    return current


def get_integer():
    while True:
        try:
            number = int(input("Enter a non-negative number of stairs: "))
            if number >= 0:
                return number
            print("Number of stairs cannot be negative.")
        except ValueError:
            print("Please enter a valid integer.")


def main():
    print("This program counts the ways to climb stairs.")
    number = get_integer()
    print(f"Number of ways to climb {number} stairs: {climbing_stairs(number)}")


if __name__ == "__main__":
    main()
